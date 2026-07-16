const messagesEl = document.getElementById("messages");
const form = document.getElementById("composer");
const input = document.getElementById("input");
const sendBtn = document.getElementById("sendBtn");
const statusBadge = document.getElementById("statusBadge");
const newChatBtn = document.getElementById("newChatBtn");
const recentList = document.getElementById("recentList");
const suggestionTemplate = document.getElementById("suggestionTemplate");
const welcomeTemplate = document.getElementById("welcomeTemplate");
const appEl = document.getElementById("app");
const menuBtn = document.getElementById("menuBtn");
const backdrop = document.getElementById("backdrop");
const sidebarClose = document.getElementById("sidebarClose");

const BOT_AVATAR = '<svg viewBox="0 0 24 24" width="16" height="16"><path fill="currentColor" d="M12 2C7 6 5 9 5 13a7 7 0 0 0 14 0c0-4-2-7-7-11Zm0 17a5 5 0 0 1-5-5c0-1.2.3-2.3.9-3.4C9.3 12 11 13 12 15c0-2.3 1.2-4.4 3.2-6C16.6 10.6 17 12.2 17 14a5 5 0 0 1-5 5Z"/></svg>';
const USER_AVATAR = '<svg viewBox="0 0 24 24" width="15" height="15"><path fill="currentColor" d="M12 12a4 4 0 1 0-4-4 4 4 0 0 0 4 4Zm0 1.8c-3.3 0-7 1.7-7 4.6V20h14v-1.6c0-2.9-3.7-4.6-7-4.6Z"/></svg>';

const STORE_KEY = "nobowear_chats_v1";
// Show the "AI is working" animation for a realistic 1–3 seconds before answering.
function thinkingDelay() { return 1000 + Math.floor(Math.random() * 2000); }

let chats = [];          // [{id, title, messages:[{role,content}], updatedAt}]
let currentId = null;

// ---------------------------------------------------------------- storage
function loadStore() {
  try { chats = JSON.parse(localStorage.getItem(STORE_KEY)) || []; }
  catch (e) { chats = []; }
}
function saveStore() {
  try { localStorage.setItem(STORE_KEY, JSON.stringify(chats)); } catch (e) {}
}
function currentChat() { return chats.find(c => c.id === currentId); }

// ---------------------------------------------------------------- markdown
function escapeHtml(s) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}
function inline(s) {
  return s
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/(^|[^*])\*([^*]+?)\*/g, "$1<em>$2</em>")
    .replace(/(^|[^\w])_([^_]+?)_(?!\w)/g, "$1<em>$2</em>")
    .replace(/`([^`]+?)`/g, "<code>$1</code>")
    .replace(/\[(.+?)\]\((.+?)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
}
function renderMarkdown(md) {
  const lines = md.replace(/\r/g, "").split("\n");
  let html = "", i = 0, listType = null;
  const closeList = () => { if (listType) { html += `</${listType}>`; listType = null; } };
  while (i < lines.length) {
    let line = lines[i];
    if (/^\s*\|.*\|\s*$/.test(line) && i + 1 < lines.length && /^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) {
      closeList();
      const header = line.trim().replace(/^\||\|$/g, "").split("|").map(c => c.trim());
      i += 2;
      let rows = [];
      while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) {
        rows.push(lines[i].trim().replace(/^\||\|$/g, "").split("|").map(c => c.trim()));
        i++;
      }
      html += "<table><thead><tr>" + header.map(h => `<th>${inline(escapeHtml(h))}</th>`).join("") + "</tr></thead><tbody>";
      html += rows.map(r => "<tr>" + r.map(c => `<td>${inline(escapeHtml(c))}</td>`).join("") + "</tr>").join("");
      html += "</tbody></table>";
      continue;
    }
    const esc = escapeHtml(line);
    if (/^###\s+/.test(line)) { closeList(); html += `<h3>${inline(esc.replace(/^###\s+/, ""))}</h3>`; i++; continue; }
    if (/^####\s+/.test(line)) { closeList(); html += `<h4>${inline(esc.replace(/^####\s+/, ""))}</h4>`; i++; continue; }
    if (/^##\s+/.test(line)) { closeList(); html += `<h4>${inline(esc.replace(/^##\s+/, ""))}</h4>`; i++; continue; }
    if (/^>\s?/.test(line)) { closeList(); html += `<blockquote>${inline(esc.replace(/^>\s?/, ""))}</blockquote>`; i++; continue; }
    if (/^\s*[-*]\s+/.test(line)) {
      if (listType !== "ul") { closeList(); html += "<ul>"; listType = "ul"; }
      html += `<li>${inline(esc.replace(/^\s*[-*]\s+/, ""))}</li>`; i++; continue;
    }
    if (/^\s*\d+\.\s+/.test(line)) {
      if (listType !== "ol") { closeList(); html += "<ol>"; listType = "ol"; }
      html += `<li>${inline(esc.replace(/^\s*\d+\.\s+/, ""))}</li>`; i++; continue;
    }
    if (line.trim() === "") { closeList(); i++; continue; }
    closeList();
    html += `<p>${inline(esc)}</p>`; i++;
  }
  closeList();
  return html;
}

// ---------------------------------------------------------------- rendering
function addMessage(role, content) {
  const wrap = document.createElement("div");
  wrap.className = `msg ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.innerHTML = role === "bot" ? BOT_AVATAR : USER_AVATAR;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.innerHTML = renderMarkdown(content);
  wrap.appendChild(avatar);
  wrap.appendChild(bubble);
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return wrap;
}

// progressively reveal the answer like ChatGPT / Claude (typewriter streaming)
function streamMessage(role, content) {
  return new Promise((resolve) => {
    const wrap = document.createElement("div");
    wrap.className = `msg ${role}`;
    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.innerHTML = role === "bot" ? BOT_AVATAR : USER_AVATAR;
    const bubble = document.createElement("div");
    bubble.className = "bubble";
    wrap.appendChild(avatar);
    wrap.appendChild(bubble);
    messagesEl.appendChild(wrap);

    const total = content.length;
    const perTick = Math.max(2, Math.ceil(total / 110)); // ~1.7s regardless of length
    let i = 0;
    const tick = () => {
      i = Math.min(total, i + perTick);
      bubble.innerHTML = renderMarkdown(content.slice(0, i)) + '<span class="stream-cursor"></span>';
      messagesEl.scrollTop = messagesEl.scrollHeight;
      if (i < total) {
        setTimeout(tick, 16);
      } else {
        bubble.innerHTML = renderMarkdown(content); // final render, drop the caret
        messagesEl.scrollTop = messagesEl.scrollHeight;
        resolve();
      }
    };
    tick();
  });
}

function showWelcome() {
  const node = welcomeTemplate.content.cloneNode(true);
  const holder = document.createElement("div");
  holder.id = "welcomeHolder";
  holder.appendChild(node);
  messagesEl.appendChild(holder);
}
function showSuggestions() {
  const node = suggestionTemplate.content.cloneNode(true);
  const holder = document.createElement("div");
  holder.id = "suggestionsHolder";
  holder.appendChild(node);
  messagesEl.appendChild(holder);
  holder.querySelector(".suggestion-chips").addEventListener("click", (e) => {
    const btn = e.target.closest("button");
    if (!btn) return;
    const text = btn.querySelector(".chip-text")?.textContent || btn.textContent;
    send(text.trim());
  });
}
function hideSuggestions() {
  const s = document.getElementById("suggestionsHolder");
  if (s) s.remove();
  const w = document.getElementById("welcomeHolder");
  if (w) w.remove();
}

function showTyping() {
  const wrap = document.createElement("div");
  wrap.className = "msg bot";
  wrap.id = "typing";
  wrap.innerHTML =
    `<div class="avatar">${BOT_AVATAR}</div>
     <div class="bubble"><div class="typing-wrap">
       <div class="typing"><span></span><span></span><span></span></div>
       <span class="typing-label"><span class="gen-shimmer">Searching &amp; generating answer…</span></span>
     </div></div>`;
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}
function removeTyping() {
  const t = document.getElementById("typing");
  if (t) t.remove();
}

// ---------------------------------------------------------------- chat list (sidebar)
function renderRecents() {
  if (chats.length === 0) {
    recentList.innerHTML = `<p class="empty-recents">No conversations yet. Start by asking a question.</p>`;
    return;
  }
  recentList.innerHTML = "";
  [...chats].sort((a, b) => b.updatedAt - a.updatedAt).forEach(chat => {
    const item = document.createElement("div");
    item.className = "recent-item" + (chat.id === currentId ? " active" : "");
    item.innerHTML =
      `<span class="ri-icon">💬</span>
       <span class="ri-title"></span>
       <button class="ri-del" title="Delete chat">×</button>`;
    item.querySelector(".ri-title").textContent = chat.title || "New chat";
    item.addEventListener("click", (e) => {
      if (e.target.classList.contains("ri-del")) return;
      openChat(chat.id);
    });
    item.querySelector(".ri-del").addEventListener("click", (e) => {
      e.stopPropagation();
      deleteChat(chat.id);
    });
    recentList.appendChild(item);
  });
}

function renderMessages() {
  messagesEl.innerHTML = "";
  const chat = currentChat();
  if (!chat || chat.messages.length === 0) {
    showWelcome();
    showSuggestions();
    return;
  }
  chat.messages.forEach(m => addMessage(m.role === "assistant" ? "bot" : "user", m.content));
}

// ---------------------------------------------------------------- mobile drawer
function openSidebar() { appEl.classList.add("sidebar-open"); }
function closeSidebar() { appEl.classList.remove("sidebar-open"); }
function toggleSidebar() { appEl.classList.toggle("sidebar-open"); }

// ---------------------------------------------------------------- chat actions
function newChat() {
  currentId = "c" + Date.now();
  chats.push({ id: currentId, title: "", messages: [], updatedAt: Date.now() });
  saveStore();
  renderRecents();
  renderMessages();
  closeSidebar();
  input.focus();
}
function openChat(id) {
  currentId = id;
  renderRecents();
  renderMessages();
  closeSidebar();
}
function deleteChat(id) {
  chats = chats.filter(c => c.id !== id);
  if (currentId === id) {
    currentId = chats.length ? [...chats].sort((a, b) => b.updatedAt - a.updatedAt)[0].id : null;
    if (!currentId) newChat(); else { saveStore(); renderRecents(); renderMessages(); return; }
  }
  saveStore();
  renderRecents();
}

// ---------------------------------------------------------------- send
async function send(message) {
  message = (message || "").trim();
  if (!message) return;

  let chat = currentChat();
  if (!chat) { newChat(); chat = currentChat(); }
  hideSuggestions();

  // first user message becomes the chat title
  if (!chat.title) chat.title = message.length > 42 ? message.slice(0, 42) + "…" : message;

  addMessage("user", message);
  const historyForApi = chat.messages.slice(); // before adding current
  chat.messages.push({ role: "user", content: message });
  chat.updatedAt = Date.now();
  saveStore();
  renderRecents();

  input.value = "";
  input.style.height = "auto";
  sendBtn.disabled = true;
  showTyping();

  const started = Date.now();
  let reply = "⚠️ Something went wrong.";
  let mode = "online";
  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, history: historyForApi }),
    });
    const data = await res.json();
    reply = data.reply || reply;
    mode = data.mode || mode;
  } catch (e) {
    reply = "⚠️ I couldn't reach the server. Make sure `app.py` is running, then try again.";
  }

  // keep the loading animation visible for a realistic 1–3 seconds
  const delay = thinkingDelay();
  const elapsed = Date.now() - started;
  if (elapsed < delay) {
    await new Promise(r => setTimeout(r, delay - elapsed));
  }

  removeTyping();
  await streamMessage("bot", reply); // typewriter reveal
  chat.messages.push({ role: "assistant", content: reply });
  chat.updatedAt = Date.now();
  saveStore();
  renderRecents();

  if (mode && mode !== "online") {
    statusBadge.innerHTML = `<span class="status-dot"></span> ${mode}`;
  }
  sendBtn.disabled = false;
  input.focus();
}

// ---------------------------------------------------------------- events
form.addEventListener("submit", (e) => { e.preventDefault(); send(input.value); });
input.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(input.value); }
});
input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = Math.min(input.scrollHeight, 160) + "px";
});
newChatBtn.addEventListener("click", newChat);

// mobile drawer
menuBtn.addEventListener("click", toggleSidebar);
backdrop.addEventListener("click", closeSidebar);
sidebarClose.addEventListener("click", closeSidebar);
document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeSidebar(); });

// ---------------------------------------------------------------- init
async function init() {
  loadStore();
  try {
    const info = await fetch("/api/info").then(r => r.json());
    let label = "online";
    if (info.llm) label = "online · " + info.llm;
    statusBadge.innerHTML = `<span class="status-dot"></span> ${label}`;
  } catch (e) {}

  if (chats.length) {
    currentId = [...chats].sort((a, b) => b.updatedAt - a.updatedAt)[0].id;
    renderRecents();
    renderMessages();
  } else {
    newChat();
  }
  input.focus();
}

init();
