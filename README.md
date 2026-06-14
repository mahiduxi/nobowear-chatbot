# NoboWear — Bangladesh Business Law Chatbot

A fully functional, locally-hosted chatbot that answers questions about doing
business in Bangladesh under the five core legal areas from the Business Law
course, plus practical Bangladesh procedures (RJSC registration, trade license,
TIN, VAT, etc.).

**Legal areas covered**
- 📜 Contract Act 1872
- 🛍️ Sale of Goods Act 1930
- 💵 Negotiable Instruments Act 1881
- 🏢 Companies Act 1994
- 🤝 Partnership Act 1932
- 🛡️ Consumer Rights Protection Act 2009 + business licensing basics

---

## ✅ Quick start (zero setup)

You only need **Python 3** (already on macOS). No `pip install`, no internet,
no API key required.

```bash
cd "nobowear-law-chatbot"
python3 app.py
```

Then open **http://localhost:8000** in your browser and start chatting.

To stop the server, press `Ctrl + C`.

> Want a different port? `PORT=9000 python3 app.py`

---

## 💡 Example questions

- "I want to create a company in Bangladesh — how do I register and what documents do I need?"
- "What makes a contract legally valid?"
- "A customer's cheque bounced. What can I do?"
- "Who bears the loss if goods are damaged during delivery?"
- "How do I form and register a partnership?"
- "What licenses does my business need (trade license, TIN, VAT)?"

---

## 🧠 How it works

The chatbot has **two answering modes**:

### 1. Offline retrieval (default)
A built-in search engine (TF-IDF + keyword/intent matching, written in pure
Python) ranks a curated **knowledge base** of Bangladesh business law and returns
the best-matching, well-formatted answer. This works with **no internet and no
API key** — perfect for a classroom demo.

### 2. LLM-enhanced (optional, for more natural conversation)
If you provide an API key, the bot retrieves the most relevant legal context
(curated material **+ live web results**) and asks a language model to write a
precise answer grounded **only** in that context, answering *only the specific
question asked* (Retrieval-Augmented Generation). Set **one** of these before
running:

```bash
# Option A — OpenAI
export OPENAI_API_KEY="sk-..."
python3 app.py

# Option B — Anthropic (Claude)
export ANTHROPIC_API_KEY="sk-ant-..."
python3 app.py

# Optional: pick a specific model
export LLM_MODEL="gpt-4o-mini"      # or claude-3-5-haiku-latest, etc.
```

If the API call fails for any reason, the bot automatically falls back to the
offline mode, so it **always works**.

### 🌐 Live internet search (on by default)
While you ask a question, the bot also runs a live **DuckDuckGo** search (no API
key needed) and attaches current sources under **"🌐 Live from the web."** If
there's no internet it silently skips this and uses the offline knowledge base.

```bash
# turn live web search off if you want a fully offline demo:
WEB_SEARCH=0 python3 app.py
```

### 💬 Chat history
Recent conversations are saved in your browser (localStorage) and listed in the
left sidebar. Click any chat to reopen it, use **+ New chat** to start fresh, or
the **×** to delete a chat.

---

## 📁 Project structure

```
nobowear-law-chatbot/
├── app.py              # Local web server + retrieval engine + optional LLM
├── knowledge_base.py   # All legal content (the chatbot's "brain")
├── README.md
└── static/
    ├── index.html      # Chat UI (NoboWear brand)
    ├── style.css
    └── script.js       # Chat logic + markdown rendering
```

To **add or edit knowledge**, just edit the `KB` list in `knowledge_base.py`
(each topic has a title, keywords and a markdown answer) and restart the server.

---

## ⚖️ Disclaimer

This chatbot provides **educational information** based on the course material
and general Bangladesh legal procedures. It is **not formal legal advice**. For
real transactions, consult a qualified lawyer or the relevant authority (RJSC,
NBR, City Corporation, DNCRP).
