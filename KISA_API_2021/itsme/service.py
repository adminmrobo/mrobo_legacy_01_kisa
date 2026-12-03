"""IT's Me 서비스: 기록 적재 → 원장 검증 → 교차 확인 → 점수 → 웹 보고서."""
import datetime as dt
import html

from . import data as sample
from .ledger import Ledger, pseudonym
from .openbanking import cross_check, fetch_transactions
from .scoring import features, score


def _ts(day):
    return int(dt.datetime.fromisoformat(day + "T09:00:00+09:00").timestamp())


class ItsMe:
    def __init__(self):
        self.ledger = Ledger(sample.ISSUERS)
        self.bank = {}      # sid → 모의 오픈뱅킹 거래내역
        self.alias = {}     # sid → 화면용 별칭(가상)

    # 기관이 기록을 올린다 (대학 = 출결, 사업장 = 근태)
    def add_record(self, issuer, sid, kind, rec, ts=None):
        if kind not in ("ATTENDANCE", "WORK"):
            raise ValueError("type은 ATTENDANCE 또는 WORK")
        if (kind == "ATTENDANCE") != (issuer == "university"):
            raise PermissionError("출결은 대학, 근태는 사업장만 올릴 수 있습니다.")
        return self.ledger.append(issuer, {"sid": sid, "type": kind, **rec}, ts)

    def load_sample(self):
        for st in sample.generate():
            sid = pseudonym(st["student_no"], sample.SALT)
            self.alias[sid] = st["alias"]
            self.bank[sid] = st["deposits"]
            for a in st["attendance"]:
                self.add_record("university", sid, "ATTENDANCE", a, _ts(a["date"]))
            for w in st["work"]:
                self.add_record("workplace", sid, "WORK", w, _ts(w["date"]))
        return self

    def students(self):
        return [{"sid": s, "alias": a} for s, a in self.alias.items()]

    def payloads(self, sid, kind):
        return [b["payload"] for b in self.ledger.records(sid, kind)]

    def crosscheck(self, sid):
        work = self.payloads(sid, "WORK")
        months = {}
        for w in work:
            if w["status"] == "근무":
                months[w["date"][:7]] = months.get(w["date"][:7], 0) + w["hours"]
        plan = [{"month": m, "hours": h, "hourly_wage": sample.HOURLY_WAGE} for m, h in sorted(months.items())]
        return cross_check(plan, fetch_transactions(self.bank, sid))

    def score(self, sid):
        v = self.ledger.verify()
        if not v["ok"]:
            return {"error": "LEDGER_BROKEN", "verify": v, "message": "원장이 위·변조되어 점수를 낼 수 없습니다."}
        checks = self.crosscheck(sid)
        r = score(features(self.payloads(sid, "ATTENDANCE"), self.payloads(sid, "WORK"), checks))
        r.update({"sid": sid, "alias": self.alias.get(sid, ""), "ledger_head": v["head"]})
        return r

    def report_html(self, sid):
        r = self.score(sid)
        if "error" in r:
            return f"<h1>보고서를 만들 수 없습니다</h1><p>{html.escape(r['message'])}</p>"
        names = {"attendance": "출석률", "punctuality": "정시 출석", "work": "근무 이행률",
                 "wage_match": "급여 일치율", "tenure": "기록 기간"}
        rows = "".join(f"<tr><td>{names[k]}</td><td>{r['features'][k] * 100:.1f}%</td><td>{r['contrib'][k]:.1f}점</td></tr>"
                       for k in names)
        return f"""<!doctype html><meta charset="utf-8"><title>IT's Me 성실도 보고서</title>
<style>body{{font-family:sans-serif;max-width:640px;margin:32px auto;padding:0 16px;line-height:1.7}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #ddd;padding:6px}}.s{{font-size:40px;font-weight:800}}</style>
<h1>IT's Me 성실도 보고서</h1><p>대상: {html.escape(r['alias'])} ({sid})</p>
<p class="s">{r['score']}점 · {r['grade']}등급</p>
<p>예시 금리 할인 폭: {r['rate_discount_pp']}%p</p>
<table><tr><th>항목</th><th>값</th><th>점수 기여</th></tr>{rows}</table>
<p>원장 검증: 통과 · 마지막 해시 <code>{r['ledger_head'][:16]}…</code></p>
<p><small>{html.escape(r['notice'])}</small></p>"""
