"""Money-Robo 투자비서 API 서버 (표준 라이브러리만 사용).

    python -m moneyrobo serve --port 8017
    curl -H "X-API-Key: demo-key-2017" http://localhost:8017/api/v1/articles?crp_cd=900010

인증: 헤더 X-API-Key 또는 쿼리 crtfc_key (당시 'User Key 테스트'와 같은 방식).
키 목록은 환경변수 MONEYROBO_API_KEYS(쉼표 구분), 없으면 demo-key-2017.
"""
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .pipeline import EVENT_KO, build_sample_store

API_KEYS = set(filter(None, os.environ.get("MONEYROBO_API_KEYS", "demo-key-2017").split(",")))


def routes(store):
    """(정규식, 처리 함수) 목록. 함수는 (match, query) → (status, body)."""
    def one(q, k):
        return (q.get(k) or [None])[0]

    def companies(m, q):
        return 200, {"items": store.companies()}

    def prices(m, q):
        c = store.company(m["crp"])
        if not c:
            return 404, {"error": "NOT_FOUND", "message": "종목번호(crp_cd)를 확인하세요."}
        days = int(one(q, "days") or 20)
        return 200, {"company": c, "items": store.prices(m["crp"], max(1, min(days, 250)))}

    def disclosures(m, q):
        return 200, {"items": store.disclosures(one(q, "crp_cd"), one(q, "date"))}

    def articles(m, q):
        return 200, {"items": store.articles(one(q, "crp_cd"), one(q, "date"))}

    def article(m, q):
        a = store.article(m["id"])
        return (200, a) if a else (404, {"error": "NOT_FOUND"})

    def search(m, q):
        kw = one(q, "q") or ""
        if not kw:
            return 400, {"error": "BAD_REQUEST", "message": "q(검색어)를 넣으세요."}
        return 200, {"items": store.search(kw)}

    def events(m, q):
        return 200, {"items": [{"code": k, "name": v} for k, v in EVENT_KO.items()]}

    def lod(m, q):
        r = store.resolve(m["kind"], m["key"])
        return (200, r) if r else (404, {"error": "NOT_FOUND"})

    return [
        (r"^/api/v1/companies$", companies),
        (r"^/api/v1/events$", events),
        (r"^/api/v1/prices/(?P<crp>\d{6})$", prices),
        (r"^/api/v1/disclosures$", disclosures),
        (r"^/api/v1/articles$", articles),
        (r"^/api/v1/articles/(?P<id>A\d+)$", article),
        (r"^/api/v1/search$", search),
        (r"^/lod/(?P<kind>company|disclosure|article)/(?P<key>[\w]+)$", lod),
    ]


def make_handler(store):
    table = [(re.compile(p), f) for p, f in routes(store)]

    class H(BaseHTTPRequestHandler):
        server_version = "MoneyRobo/2017"

        def _send(self, status, body):
            raw = json.dumps(body, ensure_ascii=False, indent=1).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            u = urlparse(self.path)
            q = parse_qs(u.query)
            if u.path in ("/", "/health"):
                return self._send(200, {"service": "Money-Robo 투자비서 API", "version": "2017-reimpl", "status": "ok"})
            key = self.headers.get("X-API-Key") or (q.get("crtfc_key") or [None])[0]
            if u.path.startswith("/api/") and key not in API_KEYS:
                return self._send(401, {"error": "UNAUTHORIZED", "message": "인증키(X-API-Key 또는 crtfc_key)가 필요합니다."})
            for rx, fn in table:
                m = rx.match(u.path)
                if m:
                    status, body = fn(m.groupdict(), q)
                    return self._send(status, body)
            self._send(404, {"error": "NOT_FOUND", "path": u.path})

        def log_message(self, fmt, *args):
            if os.environ.get("MONEYROBO_QUIET") != "1":
                super().log_message(fmt, *args)

    return H


def serve(port=8017, db=":memory:"):
    store = build_sample_store(db)
    httpd = ThreadingHTTPServer(("0.0.0.0", port), make_handler(store))
    print(f"Money-Robo API → http://localhost:{port}/api/v1/articles  (X-API-Key: {sorted(API_KEYS)[0]})")
    httpd.serve_forever()
