"""암호화폐 지표: 보유 집중도(HHI·상위 10 비중·지니)와 가격 변동성.

당시 '암호화폐 보유 집중도 지표'를 개발해 학회·세미나에서 발표했고,
'암호화폐 등 가상 자산의 가격 변동성 측정 방법'을 특허로 출원했다.
여기서는 널리 쓰이는 공식으로 같은 목적의 지표를 계산한다.
"""
import math


def shares(balances):
    t = float(sum(balances))
    return [b / t for b in balances]


def hhi(balances):
    """허핀달-허쉬만 지수: 비중의 제곱합 × 10,000 (0에 가까울수록 고르게, 10,000이면 한 주소가 독점)."""
    return round(sum(s * s for s in shares(balances)) * 10_000, 1)


def top_share(balances, k=10):
    b = sorted(balances, reverse=True)
    return round(sum(b[:k]) / sum(b) * 100, 2)


def gini(balances):
    """지니 계수 (0 = 모두 같음, 1 = 한 곳에 몰림)."""
    x = sorted(balances)
    n, t = len(x), sum(x)
    cum = sum((i + 1) * v for i, v in enumerate(x))
    return round((2 * cum) / (n * t) - (n + 1) / n, 4)


def concentration(balances):
    h = hhi(balances)
    level = "높음" if h >= 2500 else ("보통" if h >= 1500 else "낮음")  # 공정거래 실무에서 쓰는 구간
    return {"addresses": len(balances), "hhi": h, "top10_share_pct": top_share(balances), "gini": gini(balances),
            "level": level}


def log_returns(closes):
    return [math.log(b / a) for a, b in zip(closes, closes[1:])]


def volatility(closes, periods_per_year=24 * 365):
    """시간 단위 로그수익률의 표준편차(시간 변동성)와 연율화 변동성(%)."""
    r = log_returns(closes)
    if len(r) < 2:
        return {"hourly_pct": 0.0, "annualized_pct": 0.0}
    m = sum(r) / len(r)
    sd = math.sqrt(sum((x - m) ** 2 for x in r) / (len(r) - 1))
    return {"hourly_pct": round(sd * 100, 3), "annualized_pct": round(sd * math.sqrt(periods_per_year) * 100, 1)}
