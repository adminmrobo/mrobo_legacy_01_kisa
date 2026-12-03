"""시세 저장소 + 주기 변환 + XML 대량 내보내기."""
from xml.sax.saxutils import escape

from . import data as sample
from .indicators import concentration, volatility
from .newsbot import hourly_article

INTERVALS = {"1h": 1, "4h": 4, "1d": 24}
FIELDS = ("open", "high", "low", "close", "volume")


def resample(rows, hours):
    if hours == 1:
        return rows
    out = []
    for i in range(0, len(rows) - len(rows) % hours, hours):
        g = rows[i:i + hours]
        out.append({"time": g[0]["time"], "open": g[0]["open"], "high": max(r["high"] for r in g),
                    "low": min(r["low"] for r in g), "close": g[-1]["close"],
                    "volume": round(sum(r["volume"] for r in g), 4)})
    return out


class Store:
    def __init__(self, series=None, holders=None):
        self.series = series or {s: sample.ohlcv(s) for s in sample.SYMBOLS}
        self.holder = holders or {s: sample.holders(s) for s in sample.SYMBOLS}

    def coins(self):
        return [{"symbol": c["symbol"], "name": c["name"], "last": self.series[c["symbol"]][-1]["close"]}
                for c in sample.COINS]

    def ohlcv(self, coin, interval="1h", limit=24, fields=None):
        if coin not in self.series:
            raise KeyError(coin)
        if interval not in INTERVALS:
            raise ValueError("interval은 1h, 4h, 1d 중 하나")
        rows = resample(self.series[coin], INTERVALS[interval])[-limit:]
        if fields:
            keep = [f for f in fields if f in FIELDS]
            rows = [{"time": r["time"], **{f: r[f] for f in keep}} for r in rows]
        return rows

    def news(self, hours=1):
        n = len(self.series["BTC"])
        return [hourly_article(self.series, i) for i in range(n - 1, n - 1 - hours, -1)]

    def concentration(self, coin):
        return {"coin": coin, **concentration(self.holder[coin])}

    def volatility(self, coin, hours=24):
        closes = [r["close"] for r in self.series[coin][-(hours + 1):]]
        return {"coin": coin, "window_hours": hours, **volatility(closes)}

    def bulk_xml(self, coin, interval="1h"):
        rows = self.ohlcv(coin, interval, limit=10_000)
        out = ['<?xml version="1.0" encoding="UTF-8"?>',
               f'<ohlcv coin="{escape(coin)}" interval="{escape(interval)}" count="{len(rows)}" note="simulated sample">']
        for r in rows:
            out.append("  <row " + " ".join(f'{k}="{escape(str(r[k]))}"' for k in ("time",) + FIELDS) + "/>")
        out.append("</ohlcv>")
        return "\n".join(out)
