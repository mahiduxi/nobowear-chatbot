#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NoboWear Business Law Chatbot — LOCAL dev server.

Runs with ZERO external dependencies (Python standard library only).
    python3 app.py
then open http://localhost:8000 in your browser.

All answering logic lives in engine.py (shared with the Vercel serverless
functions in api/). This file only serves the static web UI from public/ and
exposes /api/chat and /api/info locally.

Environment variables: see engine.py (OPENAI_API_KEY / ANTHROPIC_API_KEY /
LLM_MODEL / WEB_SEARCH) plus PORT (default 8000).
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import engine

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(HERE, "public")
PORT = int(os.environ.get("PORT", "8000"))

CONTENT_TYPES = {
    ".html": "text/html", ".css": "text/css", ".js": "application/javascript",
    ".svg": "image/svg+xml", ".json": "application/json", ".ico": "image/x-icon",
    ".png": "image/png", ".jpg": "image/jpeg",
}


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
        if path == "/api/info":
            return self._send(200, json.dumps(engine.get_info()))
        if path == "/":
            path = "/index.html"
        safe = os.path.normpath(path).lstrip("/")
        file_path = os.path.join(PUBLIC_DIR, safe)
        if os.path.isfile(file_path) and file_path.startswith(PUBLIC_DIR):
            ext = os.path.splitext(file_path)[1]
            with open(file_path, "rb") as f:
                return self._send(200, f.read(), CONTENT_TYPES.get(ext, "text/plain"))
        return self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path.split("?")[0] != "/api/chat":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length).decode("utf-8") if length else "{}"
            data = json.loads(raw)
            query = (data.get("message") or "").strip()
            history = data.get("history") or []
            if not query:
                return self._send(400, json.dumps({"error": "empty message"}))
            reply, mode = engine.answer(query, history)
            return self._send(200, json.dumps({"reply": reply, "mode": mode}))
        except Exception as exc:
            return self._send(500, json.dumps({"error": str(exc)}))


def main():
    info = engine.get_info()
    print("=" * 64)
    print("  NoboWear Business Law Chatbot  (local dev server)")
    print("=" * 64)
    print(f"  Answers     : {'LLM (' + info['llm'] + ')' if info['llm'] else 'Built-in retrieval'}")
    if info["llm"]:
        print(f"  Model       : {info['model']}")
    print(f"  Web search  : {'ON (live internet)' if info['web_search'] else 'OFF'}")
    print(f"  Knowledge   : {info['topics']} legal topics")
    print(f"  URL         : http://localhost:{PORT}")
    print("=" * 64)
    print("  Press Ctrl+C to stop.")
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
