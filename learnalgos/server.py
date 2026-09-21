"""Tiny local web server: serves the quiz UI and a JSON API (stdlib only)."""
import json
import mimetypes
import os
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from . import config, quiz

APP_ID = "learn-algorithms"
_NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # work laptops often set HTTP_PROXY


class Handler(BaseHTTPRequestHandler):
    server_version = "LearnAlgorithms/1.0"

    def log_message(self, fmt, *args):
        pass

    def _host_ok(self):
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]").lower()
        return host in ("localhost", "127.0.0.1", "::1")  # blocks DNS-rebinding

    def _send(self, body, ctype, status=200, cache=False):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        if not cache:
            self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, status=200):
        self._send(json.dumps(obj).encode("utf-8"), "application/json; charset=utf-8", status)

    def do_GET(self):
        self.server.last_hit = time.time()
        if not self._host_ok():
            return self._json({"error": "forbidden"}, 403)
        path = urlparse(self.path).path
        if path == "/api/ping":
            return self._json({"app": APP_ID})
        if path == "/api/today":
            return self._json(quiz.today_payload())
        if path == "/api/stats":
            return self._json(quiz.stats())
        name = path.lstrip("/") or "index.html"
        f = (config.WEB_DIR / name).resolve()
        if f.parent != config.WEB_DIR.resolve() or not f.is_file():
            return self._json({"error": "not found"}, 404)
        ctype = mimetypes.guess_type(str(f))[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        self._send(f.read_bytes(), ctype)

    def do_POST(self):
        self.server.last_hit = time.time()
        if not self._host_ok():
            return self._json({"error": "forbidden"}, 403)
        if urlparse(self.path).path != "/api/answer":
            return self._json({"error": "not found"}, 404)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if length > 65536:
                raise ValueError("body too large")
            body = json.loads(self.rfile.read(length) or b"{}")
            quiz.record_answer(str(body["id"]), bool(body["correct"]), body.get("response"))
        except (ValueError, KeyError, TypeError) as e:
            return self._json({"error": str(e)}, 400)
        return self._json(quiz.today_payload())


def ping(port, timeout=1.0):
    try:
        with _NO_PROXY.open("http://127.0.0.1:%d/api/ping" % port, timeout=timeout) as r:
            return json.load(r).get("app") == APP_ID
    except Exception:
        return False


def make_server(port):
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    httpd.last_hit = time.time()
    return httpd


def serve_forever(httpd, idle_minutes=0):
    if idle_minutes:
        def watchdog():
            while True:
                time.sleep(30)
                if time.time() - httpd.last_hit > idle_minutes * 60:
                    httpd.shutdown()
                    return
        threading.Thread(target=watchdog, daemon=True).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


def ensure_running(cfg):
    """Start the server in the background if it isn't up. Returns the quiz URL."""
    port = int(cfg["port"])
    url = "http://localhost:%d/" % port
    if ping(port):
        return url
    exe = sys.executable
    kwargs = {}
    if os.name == "nt":
        pyw = os.path.join(os.path.dirname(exe), "pythonw.exe")
        exe = pyw if os.path.exists(pyw) else exe
        kwargs["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    log = open(config.data_dir() / "server.log", "a")
    subprocess.Popen(
        [exe, str(config.ROOT / "learn.py"), "serve", "--no-open",
         "--port", str(port), "--idle-minutes", str(cfg["idle_minutes"])],
        stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd=str(config.ROOT), **kwargs)
    for _ in range(50):
        if ping(port):
            return url
        time.sleep(0.1)
    raise RuntimeError("quiz server did not start; see %s" % (config.data_dir() / "server.log"))
