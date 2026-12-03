import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["MONEYROBO_QUIET"] = "1"

from moneyrobo import dart  # noqa: E402
from moneyrobo.pipeline import build_sample_store, check_price  # noqa: E402
from moneyrobo.server import make_handler  # noqa: E402
from moneyrobo.writer import eok, josa  # noqa: E402


class Pipeline(unittest.TestCase):
    def setUp(self):
        self.s = build_sample_store()

    def test_every_event_becomes_article(self):
        self.assertEqual(len(self.s.articles()), len(self.s.disclosures()))

    def test_article_has_price_reaction(self):
        a = self.s.articles("900010", "2017-11-01")[0]
        self.assertIn("영업이익", a["headline"])
        self.assertTrue(any("주가는 전날보다" in p for p in a["paragraphs"]))

    def test_loss_turn(self):
        a = self.s.articles("900050")[0]
        self.assertIn("적자 전환", a["headline"])
        self.assertIn("순손실", a["text"])

    def test_price_integrity(self):
        for c in self.s.companies():
            for p in self.s.prices(c["crp_cd"]):
                check_price(p)
        with self.assertRaises(ValueError):
            check_price({"open": 10, "close": 12, "high": 11, "low": 9, "volume": 1})

    def test_lod_and_search(self):
        a = self.s.articles()[0]
        self.assertEqual(self.s.resolve("article", a["id"])["headline"], a["headline"])
        self.assertTrue(self.s.search("공급계약"))

    def test_helpers(self):
        self.assertEqual(eok(41230), "412억원")
        self.assertEqual(josa("다온식품(가상)", "이", "가"), "이")
        self.assertEqual(josa("한빛반도체(가상)", "이", "가"), "가")
        self.assertEqual(dart.classify("연결재무제표기준영업(잠정)실적(공정공시)"), "EARNINGS")
        self.assertIsNone(dart.classify("임원ㆍ주요주주특정증권등소유상황보고서"))


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(build_sample_store()))
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path, key="demo-key-2017"):
        req = urllib.request.Request(self.base + path, headers={"X-API-Key": key} if key else {})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_auth(self):
        self.assertEqual(self.get("/api/v1/companies", key=None)[0], 401)
        self.assertEqual(self.get("/api/v1/companies?crtfc_key=demo-key-2017", key=None)[0], 200)

    def test_endpoints(self):
        st, b = self.get("/api/v1/articles?crp_cd=900040")
        self.assertEqual(st, 200)
        self.assertIn("공급계약", b["items"][0]["headline"])
        st, b = self.get("/api/v1/prices/900010?days=5")
        self.assertEqual(len(b["items"]), 5)
        aid = self.get("/api/v1/articles")[1]["items"][0]["id"]
        self.assertEqual(self.get(f"/api/v1/articles/{aid}")[0], 200)
        self.assertEqual(self.get("/api/v1/prices/123456")[0], 404)
        self.assertEqual(self.get("/api/v1/search")[0], 400)
        self.assertEqual(self.get(f"/lod/article/{aid}", key=None)[0], 200)


if __name__ == "__main__":
    unittest.main()
