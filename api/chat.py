# -*- coding: utf-8 -*-
"""Vercel serverless function — POST /api/chat"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler

# make the repo-root modules (engine.py, knowledge_base.py) importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402


class handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length).decode("utf-8") if length else "{}"
            data = json.loads(raw)
            query = (data.get("message") or "").strip()
            history = data.get("history") or []
            if not query:
                return self._json(400, {"error": "empty message"})
            reply, mode = engine.answer(query, history)
            self._json(200, {"reply": reply, "mode": mode})
        except Exception as exc:
            self._json(500, {"error": str(exc)})

    def do_GET(self):
        # simple health check
        self._json(200, {"status": "ok", "endpoint": "chat"})
