import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["TOKENAPI_QUIET"] = "1"

from tokenapi import indicators as ind  # noqa: E402
from tokenapi.newsbot import send_telegram  # noqa: E402
from tokenapi.server import make_handler  # noqa: E402
from tokenapi.store import Store, resample  # noqa: E402


class Indicators(unittest.TestCase):
    def test_hhi_by_hand(self):
        # 비중 50%·30%·20% → 0.25+0.09+0.04 = 0.38 → 3,800
        self.assertEqual(ind.hhi([50, 30, 20]), 3800.0)
        self.assertEqual(ind.concentration([50, 30, 20])["level"], "높음")

    def test_gini(self):
        self.assertAlmostEqual(ind.gini([5, 5, 5, 5]), 0.0)
        self.assertGreater(ind.gini([0, 0, 0, 100]), 0.7)

    def test_volatility(self):
        self.assertEqual(ind.volatility([100, 100, 100])["hourly_pct"], 0.0)
        v = ind.volatility([100, 101, 100, 101, 100])
        self.assertGreater(v["annualized_pct"], v["hourly_pct"])


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.s = Store()

    def test_nine_coins_hourly(self):
        self.assertEqual(len(self.s.coins()), 9)
        rows = self.s.series["BTC"]
        for r in rows:
            self.assertGreaterEqual(r["high"], max(r["open"], r["close"]))
            self.assertLessEqual(r["low"], min(r["open"], r["close"]))

    def test_resample(self):
        rows = self.s.series["ETH"][:24]
        d = resample(rows, 24)[0]
        self.assertEqual(d["open"], rows[0]["open"])
        self.assertEqual(d["close"], rows[-1]["close"])
        self.assertEqual(d["high"], max(r["high"] for r in rows))

    def test_fields(self):
        r = self.s.ohlcv("BTC", "1h", 2, ["open", "close", "nope"])[0]
        self.assertEqual(set(r), {"time", "open", "close"})

    def test_news_24_per_day(self):
        n = self.s.news(24)
        self.assertEqual(len(n), 24)
        self.assertIn("비트코인", n[0]["headline"])

    def test_xml(self):
        root = ET.fromstring(self.s.bulk_xml("XRP"))
        self.assertEqual(int(root.get("count")), len(root))

    def test_telegram_preview(self):
        r = send_telegram(self.s.news(1)[0], token="", chat_id="")
        self.assertFalse(r["sent"])
        self.assertIn("비트코인", r["text"])


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Store()))
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path, key="demo-key-2019"):
        req = urllib.request.Request(self.base + path, headers={"X-API-Key": key} if key else {})
        try:
            with urllib.request.urlopen(req) as r:
                raw = r.read().decode()
                return r.status, (json.loads(raw) if raw.startswith("{") else raw)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_endpoints(self):
        self.assertEqual(self.get("/api/v1/coins", key=None)[0], 401)
        st, b = self.get("/api/v1/ohlcv?coin=btc&interval=4h&limit=3")
        self.assertEqual((st, len(b["items"])), (200, 3))
        self.assertEqual(self.get("/api/v1/ohlcv?coin=BTC&interval=2h")[0], 400)
        self.assertEqual(self.get("/api/v1/ohlcv?coin=DOGE")[0], 404)
        self.assertEqual(self.get("/api/v1/news?hours=3")[1]["items"].__len__(), 3)
        self.assertIn("hhi", self.get("/api/v1/indicators/concentration?coin=ETH")[1])
        st, x = self.get("/api/v1/bulk.xml?coin=BTC")
        self.assertTrue(x.startswith("<?xml"))


if __name__ == "__main__":
    unittest.main()
