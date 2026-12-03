"""업비트 공개 시세 API 연동 (선택, 키 필요 없음). 당시 국내 데이터 소스 검증에 썼다.

    python -m tokenapi live --coin BTC --count 24
"""
import json
import urllib.request

URL = "https://api.upbit.com/v1/candles/minutes/60?market=KRW-{sym}&count={n}"


def candles(symbol, count=24):
    req = urllib.request.Request(URL.format(sym=symbol, n=count), headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        rows = json.load(r)
    return [{"time": x["candle_date_time_kst"] + "+09:00", "open": x["opening_price"], "high": x["high_price"],
             "low": x["low_price"], "close": x["trade_price"], "volume": x["candle_acc_trade_volume"]}
            for x in reversed(rows)]
