"""Token 데이터 API 서버 (표준 라이브러리만 사용).

    python -m tokenapi serve --port 8019
    curl -H "X-API-Key: demo-key-2019" "http://localhost:8019/api/v1/ohlcv?coin=BTC&interval=1h&limit=3"
"""
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .store import Store

API_KEYS = set(filter(None, os.environ.get("TOKENAPI_KEYS", "demo-key-2019").split(",")))


def routes(store):
    def one(q, k, d=None):
        return (q.get(k) or [d])[0]

    def coins(m, q):
        return 200, {"items": store.coins()}

    def ohlcv(m, q):
        coin = (one(q, "coin") or "").upper()
        try:
            f = one(q, "fields")
            rows = store.ohlcv(coin, one(q, "interval", "1h"), max(1, min(int(one(q, "limit", 24)), 500)),
                               f.split(",") if f else None)
        except KeyError:
            return 404, {"error": "NOT_FOUND", "message": "coin(코인 기호)을 확인하세요. /api/v1/coins"}
        except ValueError as e:
            return 400, {"error": "BAD_REQUEST", "message": str(e)}
        return 200, {"coin": coin, "interval": one(q, "interval", "1h"), "items": rows}

    def news(m, q):
        return 200, {"items": store.news(max(1, min(int(one(q, "hours", 1)), 24)))}

    def latest(m, q):
        return 200, store.news(1)[0]

    def conc(m, q):
        coin = (one(q, "coin") or "BTC").upper()
        return (200, store.concentration(coin)) if coin in store.holder else (404, {"error": "NOT_FOUND"})

    def vol(m, q):
        coin = (one(q, "coin") or "BTC").upper()
        return (200, store.volatility(coin, max(2, min(int(one(q, "hours", 24)), 160)))) \
            if coin in store.series else (404, {"error": "NOT_FOUND"})

    return [(r"^/api/v1/coins$", coins), (r"^/api/v1/ohlcv$", ohlcv), (r"^/api/v1/news$", news),
            (r"^/api/v1/news/latest$", latest), (r"^/api/v1/indicators/concentration$", conc),
            (r"^/api/v1/indicators/volatility$", vol)]


def make_handler(store):
    table = [(re.compile(p), f) for p, f in routes(store)]

    class H(BaseHTTPRequestHandler):
        server_version = "TokenAPI/2019"

        def _send(self, status, body, ctype="application/json; charset=utf-8"):
            raw = body.encode("utf-8") if isinstance(body, str) else \
                json.dumps(body, ensure_ascii=False, indent=1).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            u = urlparse(self.path)
            q = parse_qs(u.query)
            if u.path in ("/", "/health"):
                return self._send(200, {"service": "Token 데이터 API", "version": "2019-reimpl", "status": "ok"})
            key = self.headers.get("X-API-Key") or (q.get("key") or [None])[0]
            if key not in API_KEYS:
                return self._send(401, {"error": "UNAUTHORIZED", "message": "인증키(X-API-Key 또는 key)가 필요합니다."})
            if u.path == "/api/v1/bulk.xml":
                coin = ((q.get("coin") or ["BTC"])[0]).upper()
                if coin not in store.series:
                    return self._send(404, {"error": "NOT_FOUND"})
                return self._send(200, store.bulk_xml(coin, (q.get("interval") or ["1h"])[0]),
                                  "application/xml; charset=utf-8")
            for rx, fn in table:
                m = rx.match(u.path)
                if m:
                    return self._send(*fn(m.groupdict(), q))
            self._send(404, {"error": "NOT_FOUND", "path": u.path})

        def log_message(self, fmt, *args):
            if os.environ.get("TOKENAPI_QUIET") != "1":
                super().log_message(fmt, *args)

    return H


def serve(port=8019):
    httpd = ThreadingHTTPServer(("0.0.0.0", port), make_handler(Store()))
    print(f"Token 데이터 API → http://localhost:{port}/api/v1/coins  (X-API-Key: {sorted(API_KEYS)[0]})")
    httpd.serve_forever()
