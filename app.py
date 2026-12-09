"""GET /jobs?city=Pune&q=analyst -> JSON, newest first. Run: python app.py"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from jobfeed.feed import load, search

JOBS = load()


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path in ("/", "/health"):
            return self._send(200, {"status": "ok", "try": "/jobs?city=Pune&q=analyst"})
        if url.path.rstrip("/") != "/jobs":
            return self._send(404, {"error": "not found"})
        qs = parse_qs(url.query)
        get = lambda k: (qs.get(k) or [None])[0]
        fresher_only = (get("fresher_only") or "true").lower() not in ("false", "0", "no")
        return self._send(200, search(JOBS, city=get("city"), role_contains=get("q"), fresher_only=fresher_only))

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/jobs")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
