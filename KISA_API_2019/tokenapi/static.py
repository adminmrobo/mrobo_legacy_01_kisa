"""GitHub Pages용 정적 API 사본: python -m tokenapi build-static → KISA_API_2019/api/v1/..."""
import json
import os

from .store import Store

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _w(rel, obj):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=1))


def build():
    s = Store()
    _w("api/v1/coins.json", {"items": s.coins()})
    _w("api/v1/news.json", {"items": s.news(24)})
    for c in s.series:
        _w(f"api/v1/ohlcv/{c}.json", {"coin": c, "interval": "1h", "items": s.series[c]})
        _w(f"api/v1/indicators/{c}.json", {"concentration": s.concentration(c), "volatility": s.volatility(c)})
        _w(f"api/v1/bulk/{c}.xml", s.bulk_xml(c))
    return len(s.series)
