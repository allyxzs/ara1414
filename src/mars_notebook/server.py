"""Local HTTP server, 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DEMO, notebook
from .web import PAGE
PORT = 14140
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1414", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, json.dumps(notebook(DEMO)))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/notebook": return self._send(404, json.dumps({"error": "not found"}))
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._send(200, json.dumps(notebook(data)))
        except Exception as exc:
            self._send(400, json.dumps({"error": str(exc)}))
    def log_message(self, *args): pass
def serve():
    print(f"ARA 1414 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
