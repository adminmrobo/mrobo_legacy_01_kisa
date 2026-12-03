import argparse
import json

from . import server, static
from .service import ItsMe


def main():
    ap = argparse.ArgumentParser(prog="itsme", description="IT's Me 분산원장 신용 분석 API (2021)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve"); s.add_argument("--port", type=int, default=8021)
    sub.add_parser("scores", help="예시 학생 3명의 점수 출력")
    sub.add_parser("tamper-demo", help="원장 한 칸을 고치면 검증이 어떻게 깨지는지 보기")
    sub.add_parser("build-static")
    a = ap.parse_args()
    if a.cmd == "serve":
        server.serve(a.port)
    elif a.cmd == "scores":
        app = ItsMe().load_sample()
        for st in app.students():
            r = app.score(st["sid"])
            print(st["alias"], st["sid"], r["score"], r["grade"], r["features"])
    elif a.cmd == "tamper-demo":
        app = ItsMe().load_sample()
        print("고치기 전:", app.ledger.verify())
        pl = app.ledger.blocks[10]["payload"]
        before = pl["status"]
        pl["status"] = "출석" if before != "출석" else "결석"
        print(f"10번 블록 출결을 '{before}' → '{pl['status']}'(으)로 고친 뒤:", json.dumps(app.ledger.verify(), ensure_ascii=False))
    elif a.cmd == "build-static":
        print(f"정적 사본: 학생 {static.build()}명")


if __name__ == "__main__":
    main()
