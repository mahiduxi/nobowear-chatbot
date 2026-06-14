#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NoboWear Business Law Chatbot — local server.

Runs with ZERO external dependencies (Python standard library only).
    python3 app.py
then open http://localhost:8000 in your browser.

Answering pipeline:
  1. Route the question to the most relevant curated knowledge-base topic
     (TF-IDF + length normalisation + keyword/intent matching).
  2. Optionally fetch LIVE results from the internet (DuckDuckGo) so the bot
     can pull current data while the user is asking.
  3. If an LLM API key is configured, synthesise a precise answer from the
     curated context + live results (RAG). Otherwise return the curated topic
     answer, with a relevance gate so off-topic questions don't get a random
     dump, plus a compact "live from the web" section.

Environment variables (all optional):
    OPENAI_API_KEY / ANTHROPIC_API_KEY -> enable LLM-written answers
    LLM_MODEL        -> override the model name
    WEB_SEARCH       -> "0" to disable live internet search (default on)
    PORT             -> override the port (default 8000)
"""

import json
import math
import os
import re
import ssl
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from knowledge_base import KB, FLOWS

# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------
HERE = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(HERE, "static")
PORT = int(os.environ.get("PORT", "8000"))

OPENAI_KEY = os.environ.get("OPENAI_API_KEY", "").strip()
ANTHROPIC_KEY = os.environ.get("ANTHROPIC_API_KEY", "").strip()
LLM_MODEL = os.environ.get("LLM_MODEL", "").strip()
WEB_SEARCH_ENABLED = os.environ.get("WEB_SEARCH", "1").strip() not in ("0", "false", "no", "")

if ANTHROPIC_KEY:
    LLM_PROVIDER = "anthropic"
    LLM_MODEL = LLM_MODEL or "claude-3-5-haiku-latest"
elif OPENAI_KEY:
    LLM_PROVIDER = "openai"
    LLM_MODEL = LLM_MODEL or "gpt-4o-mini"
else:
    LLM_PROVIDER = None

# Below this routing score, we treat the match as weak (avoid irrelevant dumps).
CONFIDENCE_MIN = 12.0
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"


# --------------------------------------------------------------------------
# Lightweight retrieval engine  (TF-IDF + keyword boosting, pure Python)
# --------------------------------------------------------------------------
STOPWORDS = set("""a an the is are am was were be been being do does did doing have has had
having i you he she it we they me my your his her our their this that these those of to in
on at for with about as by from into over under and or but if then so not no can could will
would shall should may might must want need how what which who whom whose when where why
me i'm i want to my please tell explain give describe""".split())

WORD_RE = re.compile(r"[a-z0-9]+")


def stem(w):
    """Very light suffix stripper so word variants match (consistent on both
    query and documents): dishonoured->dishonour, contracts->contract,
    registered->register, selling->sell."""
    for suf in ("ing", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def tokenize(text):
    return [stem(w) for w in WORD_RE.findall(text.lower())
            if w not in STOPWORDS and len(w) > 1]


def entry_full(e):
    """The complete answer text for an entry, whether it stores a full `answer`
    or just faceted `summary` + `why` fields."""
    if e.get("answer"):
        return e["answer"]
    parts = []
    if e.get("summary"):
        parts.append(e["summary"])
    if e.get("why"):
        parts.append("**Why it matters for your business:**\n" + "\n".join("- " + w for w in e["why"]))
    return "\n\n".join(parts)


def build_index():
    """Pre-compute the searchable text and IDF weights for every KB entry."""
    docs = []
    for entry in KB:
        searchable = " ".join([
            entry["title"] * 3,
            " ".join(entry.get("keywords", [])) * 3,
            entry["act"] * 2,
            entry.get("summary", "") * 2,
            " ".join(entry.get("why", [])),
            entry_full(entry),
        ])
        docs.append({"entry": entry, "tokens": tokenize(searchable)})

    df = {}
    for d in docs:
        for t in set(d["tokens"]):
            df[t] = df.get(t, 0) + 1
    n = len(docs)
    idf = {t: math.log((n + 1) / (c + 1)) + 1 for t, c in df.items()}

    for d in docs:
        tf = {}
        for t in d["tokens"]:
            tf[t] = tf.get(t, 0) + 1
        d["tf"] = tf
    return docs, idf


DOCS, IDF = build_index()
TOPIC_BY_ID = {e["id"]: e for e in KB}


def score_entries(query):
    q_tokens = tokenize(query)
    if not q_tokens:
        return []
    q_set = set(q_tokens)
    results = []
    for d in DOCS:
        tfidf = 0.0
        for t in q_set:
            if t in d["tf"]:
                tfidf += d["tf"][t] * IDF.get(t, 1.0)
        score = tfidf / math.sqrt(len(d["tokens"]) or 1) * 10.0
        ql = query.lower()
        kw_hit = False
        for kw in d["entry"].get("keywords", []):
            if kw in ql:
                score += 4.0 * len(kw.split())
                kw_hit = True
        # Act-level overview topics should only dominate for genuinely act-level
        # questions ("what is the X act", "why use the X act"). Otherwise let the
        # specific topic (e.g. essentials, consideration) win.
        if d["entry"]["id"].endswith("-overview") and not kw_hit:
            if not re.search(r"\b(act|law)\b", ql):
                score *= 0.4
        # When the user explicitly asks about NoboWear, prefer the company-specific
        # topics over the generic legal ones.
        if "nobowear" in ql and (d["entry"]["id"].startswith("nobowear")
                                 or d["entry"]["act"].startswith("NoboWear")):
            score *= 1.6
        if score > 0:
            results.append((score, d["entry"]))
    results.sort(key=lambda x: x[0], reverse=True)
    return results


def detect_flow(query):
    ql = query.lower()
    best, best_hits = None, 0
    for flow in FLOWS:
        hits = sum(len(kw.split()) for kw in flow["keywords"] if kw in ql)
        if hits > best_hits:
            best_hits, best = hits, flow
    return best if best_hits >= 2 else None


def retrieve(query, k=3):
    flow = detect_flow(query)
    ranked = score_entries(query)
    entries = [e for _, e in ranked[:k]]
    return flow, entries, ranked


# --------------------------------------------------------------------------
# Live internet search (DuckDuckGo, no API key needed)
# --------------------------------------------------------------------------
def _strip_tags(s):
    return re.sub(r"<.*?>", "", s).replace("&amp;", "&").replace("&#x27;", "'").replace("&quot;", '"').strip()


def _decode_ddg(href):
    if href.startswith("//"):
        href = "https:" + href
    m = re.search(r"[?&]uddg=([^&]+)", href)
    if m:
        return urllib.parse.unquote(m.group(1))
    return href


def web_search(query, max_results=3):
    """Return a list of {title, url, snippet} from a live DuckDuckGo search.
    Uses standard TLS verification. Returns [] on any failure (e.g. no
    internet) so the chatbot keeps working offline."""
    if not WEB_SEARCH_ENABLED:
        return []
    try:
        ctx = ssl.create_default_context()  # proper certificate verification
        url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(query + " Bangladesh law")
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        html = urllib.request.urlopen(req, timeout=12, context=ctx).read().decode("utf-8", "ignore")
        results = []
        for m in re.finditer(r'result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
            url2 = _decode_ddg(m.group(1))
            title = _strip_tags(m.group(2))
            if title and url2.startswith("http"):
                results.append({"title": title, "url": url2, "snippet": ""})
            if len(results) >= max_results:
                break
        snippets = re.findall(r'result__snippet"[^>]*>(.*?)</a>', html, re.S)
        for i, s in enumerate(snippets[:len(results)]):
            results[i]["snippet"] = _strip_tags(s)[:240]
        return results
    except Exception as exc:
        print(f"[web_search unavailable] {exc}")
        return []


def render_web_section(results):
    if not results:
        return ""
    lines = ["\n\n**🌐 Live from the web:**"]
    for r in results:
        snip = f" — {r['snippet']}" if r.get("snippet") else ""
        lines.append(f"- [{r['title']}]({r['url']}){snip}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Intent detection — answer the SPECIFIC kind of question that was asked,
# so the reply length is proportional to the question.
# --------------------------------------------------------------------------
def detect_intent(query):
    ql = " " + query.lower().strip() + " "

    def has(*subs):
        return any(s in ql for s in subs)

    if has("in detail", "detailed", "full breakdown", "everything about", "elaborate",
           "comprehensive", "tell me all", "explain fully", "full detail", "in depth"):
        return "detail"
    if ql.strip().startswith("why") or has(" why ", "reason for", "reasons", "advantage",
            "benefit", "importance", "purpose of", " use of ", "should i use", "should we use",
            "need for", "what is the use", "why use", "why should", "why do we"):
        return "why"
    if has("document", "documents", "papers", "paperwork", "checklist", "what do i need",
           "what will i need", "what is needed", "what's needed", "forms needed", "which documents",
           "what licenses", "licenses", "license", "permits"):
        return "docs"
    if has("how to", "how do", "how can", "how is", "how does", "steps to", "step by step",
           "process of", "procedure", "how would", "register", "incorporate", " set up ",
           "open a ", "apply for", "start a ", "form a "):
        return "how"
    if has("types of", "kinds of", "list of", "what are the", "essentials", "elements of",
           "requirements", "features of", "conditions for", "rules regarding", "rights of",
           "duties of", "what makes", "name the"):
        return "list"
    if has("difference between", "differ", " vs ", "versus", "compare", "distinction"):
        return "diff"
    if has("what is", "what's", "what are", "define", "definition of", "meaning of",
           "what does", " mean ", "who is", "who can"):
        return "define"
    return "general"


def _strip_md_header(line):
    return re.sub(r"^#+\s*", "", line).strip()


def get_summary(entry):
    """Short 'what is' definition: explicit `summary`, else the first paragraph."""
    if entry.get("summary"):
        return entry["summary"]
    block = entry_full(entry).strip().split("\n\n")[0].strip()
    block = _strip_md_header(block)
    if len(block) > 420:  # keep it short — cut at a sentence boundary
        cut = block.rfind(". ", 0, 420)
        block = block[: cut + 1] if cut > 120 else block[:420] + "…"
    return block


def get_why(entry):
    """Reasons / importance as bullet lines."""
    if entry.get("why"):
        return [f"- {w}" for w in entry["why"]]
    return None


def first_bullets(answer, limit=8):
    lines = answer.split("\n")
    out, started = [], False
    for ln in lines:
        if re.match(r"^\s*[-*]\s+", ln):
            out.append("- " + re.sub(r"^\s*[-*]\s+", "", ln).strip())
            started = True
        elif started and ln.strip() == "":
            break
        elif started:
            break
    return out[:limit]


def first_numbered(answer, limit=12):
    lines = answer.split("\n")
    out, started = [], False
    for ln in lines:
        if re.match(r"^\s*\d+\.\s+", ln):
            out.append(re.sub(r"^\s*\d+\.\s+", "", ln).strip())
            started = True
        elif started and ln.strip() == "":
            break
        elif started:
            break
    return out[:limit]


# --------------------------------------------------------------------------
# Answer composition (offline / retrieval mode)
# --------------------------------------------------------------------------
GREETINGS = {"hi", "hello", "hey", "salam", "assalamualaikum", "yo", "hola", "good morning",
             "good afternoon", "good evening", "start"}

WELCOME = (
    "👋 **Assalamu Alaikum & welcome!** I'm the **NoboWear Business Law Assistant**.\n\n"
    "Ask me a specific question about doing business in Bangladesh under the "
    "**Contract Act 1872**, **Sale of Goods Act 1930**, **Negotiable Instruments Act 1881**, "
    "**Companies Act 1994** or **Partnership Act 1932** — and I'll answer just that, with the "
    "relevant section and documents."
)


def render_docs(docs):
    if not docs:
        return ""
    return "\n".join(["\n\n**📄 Documents / checklist:**"] + [f"- {d}" for d in docs])


def _disclaimer(act):
    return f"\n\n_⚖️ Based on the {act} — educational information, not formal legal advice._"


def compose_offline_answer(query, web):
    ql = query.strip().lower()
    if not ql:
        return WELCOME
    if ql in GREETINGS or ql in {"help", "menu", "what can you do", "options"}:
        return WELCOME

    intent = detect_intent(query)
    flow, entries, ranked = retrieve(query, k=3)
    top_score = ranked[0][0] if ranked else 0.0

    # --- Procedural flow: a "how / documents / detail" style question ---
    # (a definition or "why" question never triggers a flow, so this stays scoped)
    if flow and intent in ("how", "docs", "detail", "general"):
        primary = TOPIC_BY_ID[flow["primary_topic"]]
        if intent == "docs":
            # answer ONLY the documents the user asked about
            body = render_docs(primary["docs"]).lstrip("\n") if primary.get("docs") else entry_full(primary)
            parts = [f"### {primary['title']}", "", body, render_web_section(web), _disclaimer(primary["act"])]
            return "\n".join(p for p in parts if p)
        parts = [f"### {primary['title']}", "", entry_full(primary)]
        if primary.get("docs") and intent in ("how", "detail"):
            parts.append(render_docs(primary["docs"]))
        also = [a for a in flow.get("also_see", []) if a in TOPIC_BY_ID]
        if also and intent in ("how", "detail"):
            parts.append("\n\n**🔎 Related:** " + ", ".join(f"*{TOPIC_BY_ID[a]['title']}*" for a in also[:3]))
        parts.append(render_web_section(web))
        parts.append(_disclaimer(primary["act"]))
        return "\n".join(p for p in parts if p)

    # --- Strong single-topic match: answer the SPECIFIC kind of question ---
    if entries and top_score >= CONFIDENCE_MIN:
        top = entries[0]
        full = entry_full(top)
        header = f"### {top['title']}"
        body = None

        if intent == "define":
            body = get_summary(top)

        elif intent == "why":
            why = get_why(top)
            if why:
                body = "**Why it matters:**\n" + "\n".join(why)
            else:
                bl = first_bullets(full, 6)
                body = (get_summary(top) + ("\n\n" + "\n".join(bl) if bl else ""))

        elif intent == "list":
            num = first_numbered(full)
            bl = first_bullets(full)
            if num:
                body = "\n".join(f"{i+1}. {x}" for i, x in enumerate(num))
            elif bl:
                body = "\n".join(bl)
            else:
                body = get_summary(top)

        elif intent == "docs":
            if top.get("docs"):
                body = render_docs(top["docs"]).lstrip("\n")
            else:
                bl = first_bullets(full, 8)
                body = ("\n".join(bl) if bl else get_summary(top))

        elif intent == "how":
            num = first_numbered(full)
            if num:
                body = "\n".join(f"{i+1}. {x}" for i, x in enumerate(num))
                if top.get("docs"):
                    body += "\n" + render_docs(top["docs"])
            else:
                body = full  # procedural content lives in the full answer

        elif intent == "detail":
            body = full
            if top.get("docs"):
                body += render_docs(top["docs"])

        else:  # general / ambiguous -> concise: definition + a few key points
            bl = first_bullets(full, 3) or [f"- {w}" for w in (top.get("why") or [])[:3]]
            body = get_summary(top)
            if bl:
                body += "\n\n" + "\n".join(bl)
            body += "\n\n_Ask “explain in detail” for the full breakdown._"

        parts = [header, "", body, render_web_section(web), _disclaimer(top["act"])]
        return "\n".join(p for p in parts if p)

    # --- Weak/irrelevant match: don't dump a random topic ---
    if web:
        parts = [
            "I don't have that exact topic in my Bangladesh business-law knowledge base, "
            "but here is what I found live on the web:",
            render_web_section(web),
            "\n\n_⚖️ Web results are for general reference — verify with an official source or a lawyer._",
        ]
        return "\n".join(parts)

    return (
        "I'm not certain about that one. I focus on **Bangladesh business law** — the "
        "Contract Act 1872, Sale of Goods Act 1930, Negotiable Instruments Act 1881, "
        "Companies Act 1994 and Partnership Act 1932.\n\n"
        "Try asking something specific, e.g. *\"How do I register a private limited company?\"*, "
        "*\"What makes a contract valid?\"*, or *\"What happens if a cheque bounces?\"*"
    )


# --------------------------------------------------------------------------
# LLM-enhanced answer (optional) — strict, answers only what is asked
# --------------------------------------------------------------------------
SYSTEM_PROMPT = (
    "You are the NoboWear Business Law Assistant, an expert on doing business in "
    "Bangladesh (Contract Act 1872, Sale of Goods Act 1930, Negotiable Instruments "
    "Act 1881, Companies Act 1994, Partnership Act 1932, plus RJSC, trade license, "
    "TIN, VAT).\n"
    "RULES:\n"
    "1. Answer ONLY the specific question the user asked — be direct and concise; do "
    "not pad with unrelated background. Match the answer length to the question: a "
    "'what is X' question gets a 1–3 sentence definition; a 'why use X' question gets "
    "just the key reasons as a short list; give a full breakdown ONLY if the user asks "
    "for detail/steps/documents.\n"
    "2. Ground your answer in the provided CONTEXT (curated course material + any live "
    "web results). Prefer the curated material for legal rules; use web results for "
    "current/live facts and cite their links.\n"
    "3. If the context does not contain the answer, say so plainly and suggest a "
    "related question — do not invent.\n"
    "4. Mention the relevant Act/section. Use clean markdown (headings, bold, lists, "
    "tables) only where it helps.\n"
    "5. End with one line: educational information, not formal legal advice."
)


def build_context(query, web):
    flow, entries, ranked = retrieve(query, k=4)
    chunks, seen = [], set()
    if flow:
        for tid in [flow["primary_topic"]] + flow.get("also_see", []):
            t = TOPIC_BY_ID.get(tid)
            if t and t["id"] not in seen:
                seen.add(t["id"]); chunks.append(t)
    for e in entries:
        if e["id"] not in seen:
            seen.add(e["id"]); chunks.append(e)

    parts = []
    for c in chunks[:5]:
        block = f"[{c['act']}] {c['title']}\n{entry_full(c)}"
        if c.get("docs"):
            block += "\nDocuments/checklist: " + "; ".join(c["docs"])
        parts.append(block)
    ctx = "=== CURATED COURSE KNOWLEDGE ===\n\n" + "\n\n---\n\n".join(parts)
    if web:
        webtxt = "\n".join(f"- {r['title']}: {r.get('snippet','')} ({r['url']})" for r in web)
        ctx += "\n\n=== LIVE WEB RESULTS ===\n" + webtxt
    return ctx


def call_openai(query, context, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for turn in history[-6:]:
        messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append({"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION: {query}"})
    payload = json.dumps({"model": LLM_MODEL, "messages": messages, "temperature": 0.2}).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions", data=payload,
        headers={"Authorization": f"Bearer {OPENAI_KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"]


def call_anthropic(query, context, history):
    messages = []
    for turn in history[-6:]:
        messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append({"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION: {query}"})
    payload = json.dumps({
        "model": LLM_MODEL, "max_tokens": 1200,
        "system": SYSTEM_PROMPT, "messages": messages}).encode()
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages", data=payload,
        headers={"x-api-key": ANTHROPIC_KEY, "anthropic-version": "2023-06-01",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return "".join(b.get("text", "") for b in data.get("content", []))


def answer(query, history):
    """Main entry: retrieve -> (web) -> LLM or offline compose."""
    q = query.strip().lower()
    if q in GREETINGS or q in {"help", "menu"}:
        return WELCOME, "online"

    # live web search (covers the loading animation time; safe to fail).
    # Skip it for NoboWear-specific questions — the company is internal to this
    # project, so public web results would just be noise.
    web = [] if "nobowear" in q else web_search(query)

    if LLM_PROVIDER:
        try:
            context = build_context(query, web)
            text = (call_anthropic if LLM_PROVIDER == "anthropic" else call_openai)(query, context, history)
            if text and text.strip():
                return text.strip(), f"online · {LLM_PROVIDER}"
        except Exception as exc:
            print(f"[LLM error -> offline] {exc}")
    return compose_offline_answer(query, web), "online"


# --------------------------------------------------------------------------
# HTTP server
# --------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        return

    def _send(self, code, body, content_type="application/json"):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            path = "/index.html"
        if path == "/api/info":
            return self._send(200, json.dumps({
                "status": "online",
                "llm": LLM_PROVIDER,
                "model": LLM_MODEL if LLM_PROVIDER else None,
                "web_search": WEB_SEARCH_ENABLED,
                "topics": len(KB),
            }))
        safe = os.path.normpath(path).lstrip("/")
        file_path = os.path.join(STATIC_DIR, safe)
        if os.path.isfile(file_path) and file_path.startswith(STATIC_DIR):
            ctype = "text/html"
            if file_path.endswith(".css"):
                ctype = "text/css"
            elif file_path.endswith(".js"):
                ctype = "application/javascript"
            elif file_path.endswith(".svg"):
                ctype = "image/svg+xml"
            with open(file_path, "rb") as f:
                return self._send(200, f.read(), ctype)
        return self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path.split("?")[0] != "/api/chat":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8") if length else "{}"
            data = json.loads(raw)
            query = (data.get("message") or "").strip()
            history = data.get("history") or []
            if not query:
                return self._send(400, json.dumps({"error": "empty message"}))
            reply, mode = answer(query, history)
            return self._send(200, json.dumps({"reply": reply, "mode": mode}))
        except Exception as exc:
            return self._send(500, json.dumps({"error": str(exc)}))


def main():
    print("=" * 64)
    print("  NoboWear Business Law Chatbot")
    print("=" * 64)
    print(f"  Answers     : {'LLM (' + LLM_PROVIDER + ')' if LLM_PROVIDER else 'Built-in retrieval'}")
    if LLM_PROVIDER:
        print(f"  Model       : {LLM_MODEL}")
    print(f"  Web search  : {'ON (live internet)' if WEB_SEARCH_ENABLED else 'OFF'}")
    print(f"  Knowledge   : {len(KB)} legal topics + {len(FLOWS)} guided flows")
    print(f"  URL         : http://localhost:{PORT}")
    print("=" * 64)
    print("  Press Ctrl+C to stop.")
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
