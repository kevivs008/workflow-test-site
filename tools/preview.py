#!/usr/bin/env python3
"""Local preview that behaves like Cloudflare: /page serves page.html, /es/ serves es/index.html, 301s from _redirects,
and a missing URL shows 404.html. Opening the .html files by double-click does NOT work (links start with /).

  python3 tools/preview.py          then open http://localhost:8000
"""
import http.server, os, socketserver, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
REDIR = {}
try:
    for line in open(os.path.join(ROOT, "_redirects"), encoding="utf-8"):
        t = line.split()
        if len(t) >= 2 and not line.startswith("#"):
            REDIR[t[0].rstrip("/") or "/"] = t[1]
except OSError:
    pass

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def send_head(self):
        path = self.path.split("?")[0].split("#")[0]
        key = path.rstrip("/") or "/"
        if key in REDIR:
            self.send_response(301); self.send_header("Location", REDIR[key]); self.end_headers(); return None
        f = os.path.join(ROOT, path.lstrip("/"))
        if os.path.exists(f + ".html") and not path.endswith("/"): self.path = path + ".html"
        elif os.path.isdir(f): self.path = path.rstrip("/") + "/index.html"
        elif not os.path.exists(f):
            body = open(os.path.join(ROOT, "404.html"), "rb").read()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body); return None
        return super().send_head()
    def log_message(self, *a): pass

socketserver.TCPServer.allow_reuse_address = True
print(f"Preview on http://localhost:{PORT}  (Ctrl+C to stop)")
socketserver.TCPServer(("127.0.0.1", PORT), H).serve_forever()
