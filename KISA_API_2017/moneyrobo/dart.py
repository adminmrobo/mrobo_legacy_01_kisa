"""금융감독원 전자공시(OpenDART) 실연동 (선택).

당시에는 DART API로 '사전에 정의된 이벤트'가 생기면 크롤링했다. 지금의 OpenDART에서
같은 일을 하려면 인증키를 발급받아 환경변수 DART_API_KEY에 넣고 아래 함수를 쓴다.
저장소 기본값은 가상 데이터이며, 이 모듈은 키가 있을 때만 쓰인다.

    DART_API_KEY=... python -m moneyrobo dart --date 20171101
"""
import json
import os
import urllib.parse
import urllib.request

LIST_URL = "https://opendart.fss.or.kr/api/list.json"

# 공시 제목 → 이벤트 종류 (사전에 정의된 이벤트)
RULES = [("영업(잠정)실적", "EARNINGS"), ("단일판매", "SUPPLY_CONTRACT"), ("자기주식취득결정", "BUYBACK"),
         ("유상증자결정", "RIGHTS_OFFERING"), ("최대주주변경", "MAJOR_HOLDER")]


def classify(title):
    for word, code in RULES:
        if word in title:
            return code
    return None


def fetch_list(date, key=None, page_count=100):
    key = key or os.environ.get("DART_API_KEY")
    if not key:
        raise RuntimeError("DART_API_KEY 환경변수가 필요합니다.")
    q = urllib.parse.urlencode({"crtfc_key": key, "bgn_de": date, "end_de": date, "page_count": page_count})
    with urllib.request.urlopen(f"{LIST_URL}?{q}", timeout=20) as r:
        d = json.load(r)
    if d.get("status") != "000":
        raise RuntimeError(f"OpenDART 오류 {d.get('status')}: {d.get('message')}")
    out = []
    for it in d.get("list", []):
        ev = classify(it.get("report_nm", ""))
        if ev:
            out.append({"rcp_no": it["rcept_no"], "crp_cd": it.get("stock_code") or it["corp_code"],
                        "corp_name": it["corp_name"], "date": it["rcept_dt"], "type": ev, "title": it["report_nm"]})
    return out
