"""성실도 기반 신용 점수 (교육용 예시 모형).

씬파일러(금융거래 이력이 얇은 대학생·사회초년생)를 위해, 출결·아르바이트 근태처럼
꾸준함을 보여 주는 생활데이터로 점수를 낸다. 가중치는 설명을 위한 예시이며 실제 신용평가가 아니다.

  점수 = 300 + 600 × (0.30·출석률 + 0.15·정시율 + 0.30·근무 이행률 + 0.15·급여 일치율 + 0.10·기록 기간)
"""
WEIGHTS = {"attendance": 0.30, "punctuality": 0.15, "work": 0.30, "wage_match": 0.15, "tenure": 0.10}
GRADES = [(820, "A", 1.5), (740, "B", 1.0), (660, "C", 0.5), (0, "D", 0.0)]


def features(att, work, checks):
    held = [a for a in att]
    present = [a for a in held if a["status"] in ("출석", "지각")]
    on_time = [a for a in held if a["status"] == "출석"]
    shifts = [w for w in work]
    done = [w for w in shifts if w["status"] == "근무"]
    months = sorted({a["date"][:7] for a in held} | {w["date"][:7] for w in shifts})
    return {
        "attendance": len(present) / len(held) if held else 0.0,
        "punctuality": len(on_time) / len(present) if present else 0.0,
        "work": len(done) / len(shifts) if shifts else 0.0,
        "wage_match": sum(c["match"] for c in checks) / len(checks) if checks else 0.0,
        "tenure": min(len(months) / 12.0, 1.0),
    }


def score(f):
    s = 300 + 600 * sum(WEIGHTS[k] * f[k] for k in WEIGHTS)
    s = round(s)
    for cut, grade, disc in GRADES:
        if s >= cut:
            return {"score": s, "grade": grade, "rate_discount_pp": disc,
                    "contrib": {k: round(600 * WEIGHTS[k] * f[k], 1) for k in WEIGHTS},
                    "features": {k: round(v, 4) for k, v in f.items()},
                    "notice": "교육용 예시 모형입니다. 실제 신용평가나 대출 심사 결과가 아닙니다."}
