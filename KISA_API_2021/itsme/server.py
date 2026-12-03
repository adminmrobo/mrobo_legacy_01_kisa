"""IT's Me API 서버 (표준 라이브러리만 사용).

    python -m itsme serve --port 8021
    curl -H "X-API-Key: demo-key-2021" http://localhost:8021/api/v1/students

조회는 X-API-Key, 기록 올리기(POST)는 기관 키 X-Issuer + X-Issuer-Key가 필요하다.
"""
import hmac
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from . import data as sample
from .service import ItsMe

API_KEYS = set(filter(None, os.environ.get("ITSME_API_KEYS", "demo-key-2021").split(",")))


def make_handler(app):
    class H(BaseHTTPRequestHandler):
        server_version = "ItsMe/2021"

        def _send(self, status, body, ctype="application/json; charset=utf-8"):
            raw = body.encode() if isinstance(body, str) else json.dumps(body, ensure_ascii=False, indent=1).encode()
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _auth(self):
            return self.headers.get("X-API-Key") in API_KEYS

        def do_GET(self):
            p = urlparse(self.path).path
            if p in ("/", "/health"):
                return self._send(200, {"service": "IT's Me API", "version": "2021-reimpl", "status": "ok"})
            if not self._auth():
                return self._send(401, {"error": "UNAUTHORIZED"})
            if p == "/api/v1/students":
                return self._send(200, {"items": app.students()})
            if p == "/api/v1/ledger":
                return self._send(200, {"items": app.ledger.blocks[-50:], "total": len(app.ledger.blocks)})
            if p == "/api/v1/ledger/verify":
                return self._send(200, app.ledger.verify())
            if p == "/api/v1/ledger/anchor":
                return self._send(200, app.ledger.anchor())
            m = re.match(r"^/api/v1/students/(S-[0-9a-f]{12})/(records|crosscheck|score|report)$", p)
            if m:
                sid, what = m.groups()
                if sid not in app.alias:
                    return self._send(404, {"error": "NOT_FOUND"})
                if what == "records":
                    return self._send(200, {"attendance": app.payloads(sid, "ATTENDANCE"),
                                            "work": app.payloads(sid, "WORK")})
                if what == "crosscheck":
                    return self._send(200, {"items": app.crosscheck(sid)})
                if what == "score":
                    r = app.score(sid)
                    return self._send(409 if "error" in r else 200, r)
                return self._send(200, app.report_html(sid), "text/html; charset=utf-8")
            self._send(404, {"error": "NOT_FOUND", "path": p})

        def do_POST(self):
            p = urlparse(self.path).path
            if p != "/api/v1/records":
                return self._send(404, {"error": "NOT_FOUND"})
            issuer, key = self.headers.get("X-Issuer", ""), self.headers.get("X-Issuer-Key", "")
            if issuer not in sample.ISSUERS or not hmac.compare_digest(sample.ISSUERS[issuer], key):
                return self._send(401, {"error": "UNAUTHORIZED", "message": "기관 키가 필요합니다."})
            try:
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                sid, kind = body.pop("sid"), body.pop("type")
                if sid not in app.alias:
                    return self._send(404, {"error": "NOT_FOUND", "message": "등록된 가명 ID가 아닙니다."})
                blk = app.add_record(issuer, sid, kind, body)
            except PermissionError as e:
                return self._send(403, {"error": "FORBIDDEN", "message": str(e)})
            except (KeyError, ValueError) as e:
                return self._send(400, {"error": "BAD_REQUEST", "message": str(e)})
            self._send(201, blk)

        def log_message(self, fmt, *args):
            if os.environ.get("ITSME_QUIET") != "1":
                super().log_message(fmt, *args)

    return H


def serve(port=8021):
    app = ItsMe().load_sample()
    httpd = ThreadingHTTPServer(("0.0.0.0", port), make_handler(app))
    print(f"IT's Me API → http://localhost:{port}/api/v1/students  (X-API-Key: {sorted(API_KEYS)[0]})")
    httpd.serve_forever()
