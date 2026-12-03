import argparse
import json

from . import dart, server, static
from .pipeline import build_sample_store


def main():
    ap = argparse.ArgumentParser(prog="moneyrobo", description="Money-Robo 투자비서 API (2017)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve", help="API 서버 실행"); s.add_argument("--port", type=int, default=8017); s.add_argument("--db", default=":memory:")
    sub.add_parser("articles", help="예시 데이터로 기사를 만들어 출력")
    sub.add_parser("build-static", help="GitHub Pages용 정적 API 사본 만들기")
    d = sub.add_parser("dart", help="OpenDART에서 그날 이벤트 공시 목록 받기(DART_API_KEY 필요)"); d.add_argument("--date", required=True)
    a = ap.parse_args()
    if a.cmd == "serve":
        server.serve(a.port, a.db)
    elif a.cmd == "articles":
        for art in build_sample_store().articles():
            print(f"[{art['date']}] {art['headline']}\n{art['text']}\n")
    elif a.cmd == "build-static":
        print(f"정적 API: 기사 {static.build()}건")
    elif a.cmd == "dart":
        print(json.dumps(dart.fetch_list(a.date), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
