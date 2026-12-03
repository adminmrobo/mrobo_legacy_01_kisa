"""예시 데이터 (가상 기업).

당시 서비스는 금융감독원 기업공시(DART)와 거래소(KRX) 시세를 크롤링했다.
저장소에 실제 공시·시세를 그대로 싣지 않으려고, 여기서는 이름 끝에 '(가상)'을 붙인
가상 기업 5곳과 결정론적으로 만든 시세를 쓴다. 실제 DART 연동은 dart.py 참고.
"""
import datetime as dt
import random

COMPANIES = [
    {"crp_cd": "900010", "name": "한빛반도체(가상)", "market": "KOSDAQ", "sector": "반도체 장비"},
    {"crp_cd": "900020", "name": "누리바이오(가상)", "market": "KOSDAQ", "sector": "바이오"},
    {"crp_cd": "900030", "name": "다온식품(가상)", "market": "KOSPI", "sector": "음식료"},
    {"crp_cd": "900040", "name": "새솔에너지(가상)", "market": "KOSDAQ", "sector": "2차전지 소재"},
    {"crp_cd": "900050", "name": "가람게임즈(가상)", "market": "KOSDAQ", "sector": "게임"},
]

BASE_PRICE = {"900010": 12450, "900020": 8370, "900030": 45200, "900040": 21800, "900050": 15300}

# 공시 이벤트: 당시 '사전에 정의된 이벤트'(실적 발표, 공급계약, 자사주, 증자, 최대주주 변경)를 본뜸
DISCLOSURES = [
    {"rcp_no": "20171101000101", "crp_cd": "900010", "date": "2017-11-01", "type": "EARNINGS",
     "title": "연결재무제표기준영업(잠정)실적(공정공시)",
     "body": {"period": "2017년 3분기", "revenue": 41230, "revenue_prev": 33510,
              "op_profit": 6120, "op_profit_prev": 4380, "net_profit": 4870, "net_profit_prev": 3920}},
    {"rcp_no": "20171102000202", "crp_cd": "900040", "date": "2017-11-02", "type": "SUPPLY_CONTRACT",
     "title": "단일판매ㆍ공급계약체결",
     "body": {"counterparty": "국내 배터리 제조사", "amount": 18700, "revenue_last_year": 92300,
              "item": "양극재", "start": "2017-11-02", "end": "2018-10-31"}},
    {"rcp_no": "20171103000303", "crp_cd": "900030", "date": "2017-11-03", "type": "BUYBACK",
     "title": "자기주식취득결정",
     "body": {"shares": 150000, "amount": 6780, "purpose": "주주가치 제고", "start": "2017-11-06", "end": "2018-02-05"}},
    {"rcp_no": "20171106000404", "crp_cd": "900020", "date": "2017-11-06", "type": "RIGHTS_OFFERING",
     "title": "유상증자결정",
     "body": {"new_shares": 2400000, "price": 7150, "amount": 17160, "use": "임상 시험 자금", "method": "주주배정 후 실권주 일반공모"}},
    {"rcp_no": "20171107000505", "crp_cd": "900050", "date": "2017-11-07", "type": "EARNINGS",
     "title": "영업(잠정)실적(공정공시)",
     "body": {"period": "2017년 3분기", "revenue": 12880, "revenue_prev": 14920,
              "op_profit": -640, "op_profit_prev": 1210, "net_profit": -910, "net_profit_prev": 870}},
    {"rcp_no": "20171108000606", "crp_cd": "900010", "date": "2017-11-08", "type": "SUPPLY_CONTRACT",
     "title": "단일판매ㆍ공급계약체결",
     "body": {"counterparty": "해외 반도체 제조사", "amount": 9650, "revenue_last_year": 128400,
              "item": "식각 장비", "start": "2017-11-08", "end": "2018-05-31"}},
    {"rcp_no": "20171109000707", "crp_cd": "900030", "date": "2017-11-09", "type": "MAJOR_HOLDER",
     "title": "최대주주변경",
     "body": {"before": "기존 최대주주(법인)", "after": "전략적 투자자(법인)", "stake_after": 31.4, "reason": "주식양수도 계약"}},
]

TRADING_DAYS_START = dt.date(2017, 10, 2)


def trading_days(n=40):
    d, out = TRADING_DAYS_START, []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def price_series(crp_cd, n=40):
    """종목별로 같은 결과가 나오는 가상 일봉(시가·고가·저가·종가·거래량)."""
    rng = random.Random("money-robo-" + crp_cd)
    p = BASE_PRICE[crp_cd]
    rows = []
    event_days = {d["date"]: d for d in DISCLOSURES if d["crp_cd"] == crp_cd}
    for day in trading_days(n):
        drift = rng.gauss(0.0005, 0.018)
        ev = event_days.get(day)
        if ev:  # 공시 당일 반응: 좋은 소식은 오르고 나쁜 소식은 내린다
            drift += {"EARNINGS": 0.06 if ev["body"].get("op_profit", 0) > ev["body"].get("op_profit_prev", 0) else -0.07,
                      "SUPPLY_CONTRACT": 0.045, "BUYBACK": 0.03, "RIGHTS_OFFERING": -0.08, "MAJOR_HOLDER": 0.02}[ev["type"]]
        o = p
        c = max(100, round(p * (1 + drift) / 10) * 10)
        hi = max(o, c) + round(abs(rng.gauss(0, 0.008)) * p / 10) * 10
        lo = min(o, c) - round(abs(rng.gauss(0, 0.008)) * p / 10) * 10
        vol = int(rng.uniform(80_000, 260_000) * (3.5 if ev else 1))
        rows.append({"date": day, "open": o, "high": hi, "low": lo, "close": c, "volume": vol})
        p = c
    return rows
