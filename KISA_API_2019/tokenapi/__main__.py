import argparse
import json

from . import newsbot, server, static, upbit
from .store import Store


def main():
    ap = argparse.ArgumentParser(prog="tokenapi", description="Token 데이터 API (2019)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve"); s.add_argument("--port", type=int, default=8019)
    b = sub.add_parser("bot", help="이번 시간 시황 기사를 만들고 텔레그램으로 보내기(토큰이 없으면 미리보기)")
    sub.add_parser("build-static")
    lv = sub.add_parser("live", help="업비트 공개 API로 실제 시간봉 받기"); lv.add_argument("--coin", default="BTC"); lv.add_argument("--count", type=int, default=24)
    a = ap.parse_args()
    if a.cmd == "serve":
        server.serve(a.port)
    elif a.cmd == "bot":
        art = Store().news(1)[0]
        r = newsbot.send_telegram(art)
        print(r["text"] if not r["sent"] else "보냄")
    elif a.cmd == "build-static":
        print(f"정적 API: 코인 {static.build()}개")
    elif a.cmd == "live":
        print(json.dumps(upbit.candles(a.coin, a.count), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
