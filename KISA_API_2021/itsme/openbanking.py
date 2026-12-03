"""오픈뱅킹 거래내역 조회(모의) + 근태 기록과의 교차 확인(Cross-Check).

당시에는 금융권 오픈 API(은행 오픈API·오픈뱅킹)로 수당·보수 지급 이력을 조회했다.
실제 오픈뱅킹은 이용기관 승인과 사용자 동의가 필요하므로, 여기서는 같은 응답 모양의
모의 거래내역을 쓴다. 다른 은행 API로 바꾸려면 fetch_transactions만 갈아 끼우면 된다.
"""


def fetch_transactions(bank, sid):
    """bank: {sid: [거래...]} 형태의 모의 원천. 실제 연동 시 이 함수만 교체."""
    return [t for t in bank.get(sid, []) if t["kind"] == "입금"]


def cross_check(work_months, deposits, tolerance=0.01):
    """월별 근무시간×시급(예상 급여)과 실제 입금액을 맞춰 본다. 1% 안쪽이면 일치."""
    by_month = {}
    for d in deposits:
        by_month[d["date"][:7]] = by_month.get(d["date"][:7], 0) + d["amount"]
    result = []
    for m in work_months:
        expect = m["hours"] * m["hourly_wage"]
        got = by_month.get(m["month"], 0)
        ok = expect > 0 and abs(got - expect) <= expect * tolerance
        result.append({"month": m["month"], "expected": expect, "deposited": got, "match": ok})
    return result
