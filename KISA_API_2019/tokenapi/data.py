"""예시 데이터: 9개 암호화폐의 시간 단위 시세(시뮬레이션)와 보유 주소 분포.

당시에는 코인마켓캡(국외, 유료)과 업비트(국내)에서 데이터를 받아 검증했다.
저장소에는 실제 시세를 싣지 않고, 같은 결과가 나오는 시뮬레이션 값을 쓴다.
실제 시세가 필요하면 upbit.py로 업비트 공개 API를 부른다(키 필요 없음).
"""
import datetime as dt
import math
import random

COINS = [
    {"symbol": "BTC", "name": "비트코인", "base": 9_200_000},
    {"symbol": "ETH", "name": "이더리움", "base": 210_000},
    {"symbol": "XRP", "name": "리플", "base": 340},
    {"symbol": "BCH", "name": "비트코인캐시", "base": 290_000},
    {"symbol": "LTC", "name": "라이트코인", "base": 68_000},
    {"symbol": "EOS", "name": "이오스", "base": 3_900},
    {"symbol": "TRX", "name": "트론", "base": 24},
    {"symbol": "ADA", "name": "에이다", "base": 54},
    {"symbol": "XLM", "name": "스텔라루멘", "base": 72},
]
SYMBOLS = [c["symbol"] for c in COINS]
START = dt.datetime(2019, 8, 30, 0, 0)   # 데이터 API 개발 완료일 기준
HOURS = 24 * 7


def tick(price):
    """가격대에 맞는 호가 단위로 반올림."""
    for lim, unit in ((2_000_000, 1000), (1_000_000, 500), (500_000, 100), (100_000, 50), (10_000, 10),
                      (1_000, 5), (100, 1), (10, 0.1)):
        if price >= lim:
            return round(round(price / unit) * unit, 2)
    return round(price, 2)


def ohlcv(symbol, hours=HOURS):
    """시간 단위 시가(OPEN)·고가(HIGH)·저가(LOW)·종가(CLOSE)·거래량(VOLUME)."""
    c = next(x for x in COINS if x["symbol"] == symbol)
    rng = random.Random("token-api-" + symbol)
    vol_h = {"BTC": 0.009, "ETH": 0.011}.get(symbol, 0.014)
    p, rows = c["base"], []
    for h in range(hours):
        t = START + dt.timedelta(hours=h)
        shock = rng.gauss(0, vol_h) + (0.035 if (symbol in ("BTC", "ETH") and h == 101) else 0)
        o = p
        cl = tick(p * math.exp(shock))
        hi = tick(max(o, cl) * (1 + abs(rng.gauss(0, vol_h / 2))))
        lo = tick(min(o, cl) * (1 - abs(rng.gauss(0, vol_h / 2))))
        volume = round(rng.lognormvariate(0, 0.5) * 1e9 / c["base"] * (3 if h == 101 else 1), 4)
        rows.append({"time": t.strftime("%Y-%m-%dT%H:00:00+09:00"), "open": o, "high": hi, "low": lo,
                     "close": cl, "volume": volume})
        p = cl
    return rows


def holders(symbol, n=500):
    """상위 n개 주소의 보유량(파레토 분포 시뮬레이션). 보유 집중도 지표용."""
    rng = random.Random("holders-" + symbol)
    alpha = {"BTC": 1.25, "ETH": 1.1, "XRP": 0.85, "TRX": 0.9}.get(symbol, 1.0)
    return sorted((round(rng.paretovariate(alpha) * 1000, 3) for _ in range(n)), reverse=True)
