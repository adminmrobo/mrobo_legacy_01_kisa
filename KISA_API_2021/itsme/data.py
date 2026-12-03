"""예시 데이터: 가상 대학생 3명의 한 학기 출결과 아르바이트 근태, 급여 입금(모의 오픈뱅킹).

실제 학생·사업장 정보는 없다. 학번은 원장에 들어가기 전에 가명(해시)으로 바뀐다.
"""
import datetime as dt
import random

HOURLY_WAGE = 8720          # 2021년 최저시급(원)
SALT = "itsme-demo-salt"   # 실제 운영에서는 기관만 아는 비밀 값
ISSUERS = {"university": "demo-univ-key", "workplace": "demo-shop-key"}

PROFILES = [  # (학번, 별칭, 출석 확률, 지각 확률, 근무 이행 확률, 급여 누락 월)
    ("2021000001", "꾸준한 학생", 0.98, 0.03, 0.98, []),
    ("2021000002", "보통 학생", 0.90, 0.12, 0.90, []),
    ("2021000003", "들쭉날쭉 학생", 0.74, 0.25, 0.72, ["2021-05", "2021-07"]),
]


def days(start, end, weekdays):
    d = start
    while d <= end:
        if d.weekday() in weekdays:
            yield d
        d += dt.timedelta(days=1)


def generate():
    """학생마다 출결(ATTENDANCE)·근태(WORK) 레코드와 월별 급여 입금을 만든다."""
    out = []
    for no, alias, p_att, p_late, p_work, missing in PROFILES:
        rng = random.Random("itsme-" + no)
        att, work = [], []
        for d in days(dt.date(2021, 3, 2), dt.date(2021, 6, 18), {0, 2, 4}):       # 월·수·금 강의
            r = rng.random()
            status = "결석" if r > p_att else ("지각" if rng.random() < p_late else "출석")
            att.append({"date": d.isoformat(), "course": ["재무관리", "통계학", "경영정보"][d.weekday() // 2],
                        "status": status, "method": "비콘 전자출결"})
        for d in days(dt.date(2021, 3, 6), dt.date(2021, 8, 29), {5, 6}):          # 토·일 아르바이트 4시간
            work.append({"date": d.isoformat(), "hours": 4, "status": "근무" if rng.random() < p_work else "결근",
                         "method": "출퇴근 기록기"})
        deposits = []
        for m in sorted({w["date"][:7] for w in work}):
            hours = sum(w["hours"] for w in work if w["date"].startswith(m) and w["status"] == "근무")
            amount = hours * HOURLY_WAGE
            if m in missing:
                amount = round(amount * 0.6)  # 입금 금액이 근무 기록과 어긋나는 달
            deposits.append({"date": m + "-28", "kind": "입금", "amount": amount, "memo": "급여(아르바이트)"})
        out.append({"student_no": no, "alias": alias, "attendance": att, "work": work, "deposits": deposits})
    return out
