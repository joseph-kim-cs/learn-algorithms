"""Tiny local web server: serves the quiz UI and a JSON API (stdlib only)."""
import hashlib
import json
import mimetypes
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import config, lessons, quiz

APP_ID = "learn-algorithms"
# Fingerprint of the running code, so a server left over from before an update is replaced.
VERSION = hashlib.sha1(b"".join(
    p.read_bytes() for p in sorted((config.ROOT / "learnalgos").rglob("*.py")))).hexdigest()[:12]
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
            return self._json({"app": APP_ID, "version": VERSION})
        if path == "/api/today":
            return self._json(quiz.today_payload())
        if path == "/api/lesson":
            slug = parse_qs(urlparse(self.path).query).get("slug", [""])[0]
            every = lessons.all_lessons()
            if slug not in every:
                return self._json({"error": "no such lesson"}, 404)
            return self._json(lessons.payload(slug, every))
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
        path = urlparse(self.path).path
        # Other websites can't send a custom header or a JSON body to localhost without
        # a CORS preflight, which this server never approves.
        if path == "/api/shutdown" and self.headers.get("X-Learn-Algorithms"):
            self._json({"ok": True})
            return threading.Thread(target=self.server.shutdown, daemon=True).start()
        if path != "/api/answer":
            return self._json({"error": "not found"}, 404)
        if self.headers.get_content_type() != "application/json":
            return self._json({"error": "expected application/json"}, 415)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if length > 65536:
                raise ValueError("body too large")
            body = json.loads(self.rfile.read(length) or b"{}")
            quiz.record_answer(str(body["id"]), bool(body["correct"]), body.get("response"))
        except (ValueError, KeyError, TypeError) as e:
            return self._json({"error": str(e)}, 400)
        return self._json(quiz.today_payload())


def _probe(port, timeout=1.0):
    """The /api/ping reply if our app is on this port, else None."""
    try:
        with _NO_PROXY.open("http://127.0.0.1:%d/api/ping" % port, timeout=timeout) as r:
            reply = json.load(r)
        return reply if reply.get("app") == APP_ID else None
    except Exception:
        return None


def ping(port, timeout=1.0):
    return _probe(port, timeout) is not None


def _stop(port):
    """Ask an outdated server to exit. Returns True once the port is free of it."""
    req = urllib.request.Request("http://127.0.0.1:%d/api/shutdown" % port, data=b"",
                                 headers={"X-Learn-Algorithms": "1"}, method="POST")
    try:
        _NO_PROXY.open(req, timeout=2).close()
    except Exception:
        return False  # too old to know how; it will idle out on its own
    for _ in range(30):
        if not ping(port):
            return True
        time.sleep(0.1)
    return False


def _port_busy(port):
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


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
    """Make sure an up-to-date server is running. Returns the quiz URL."""
    first = int(cfg["port"])
    for port in range(first, first + 10):
        reply = _probe(port)
        if reply and reply.get("version") == VERSION:
            return "http://localhost:%d/" % port
        if (reply and _stop(port)) or not _port_busy(port):
            _spawn(port, cfg)
            return "http://localhost:%d/" % port
    raise RuntimeError("no free port between %d and %d" % (first, first + 9))


def _spawn(port, cfg):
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
            return
        time.sleep(0.1)
    raise RuntimeError("quiz server did not start; see %s" % (config.data_dir() / "server.log"))
