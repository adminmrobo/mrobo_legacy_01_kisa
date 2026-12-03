import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["ITSME_QUIET"] = "1"

from itsme.ledger import Ledger, pseudonym  # noqa: E402
from itsme.openbanking import cross_check  # noqa: E402
from itsme.scoring import features, score  # noqa: E402
from itsme.server import make_handler  # noqa: E402
from itsme.service import ItsMe  # noqa: E402


class LedgerTest(unittest.TestCase):
    def test_chain_and_tamper(self):
        lg = Ledger({"u": "k"})
        for i in range(5):
            lg.append("u", {"sid": "S-x", "n": i}, ts=i)
        self.assertTrue(lg.verify()["ok"])
        lg.blocks[2]["payload"]["n"] = 99
        v = lg.verify()
        self.assertEqual((v["ok"], v["broken_at"]), (False, 2))

    def test_rehash_still_caught(self):
        """내용을 고치고 그 블록 해시까지 다시 계산해도, 다음 블록이 품은 앞 해시와 어긋난다."""
        from itsme.ledger import canon, sha256
        lg = Ledger({"u": "k"})
        for i in range(3):
            lg.append("u", {"n": i}, ts=i)
        b = lg.blocks[0]
        b["payload"]["n"] = 7
        b["signature"] = lg.sign("u", b["payload"])
        b["hash"] = sha256(canon({k: v for k, v in b.items() if k != "hash"}))
        self.assertEqual(lg.verify()["broken_at"], 1)

    def test_unknown_issuer(self):
        with self.assertRaises(PermissionError):
            Ledger({"u": "k"}).append("x", {})

    def test_pseudonym(self):
        a = pseudonym("2021000001", "s")
        self.assertTrue(a.startswith("S-") and "2021000001" not in a)


class ScoreTest(unittest.TestCase):
    def test_by_hand(self):
        f = {"attendance": 1, "punctuality": 1, "work": 1, "wage_match": 1, "tenure": 1}
        self.assertEqual(score(f)["score"], 900)
        f = {"attendance": 0.9, "punctuality": 0.8, "work": 0.9, "wage_match": 1, "tenure": 0.5}
        # 300 + 600 × (0.27 + 0.12 + 0.27 + 0.15 + 0.05) = 300 + 600 × 0.86 = 816
        self.assertEqual(score(f)["score"], 816)
        self.assertEqual(score(f)["grade"], "B")

    def test_features(self):
        att = [{"date": "2021-03-02", "status": "출석"}, {"date": "2021-03-03", "status": "지각"},
               {"date": "2021-03-04", "status": "결석"}, {"date": "2021-03-05", "status": "출석"}]
        f = features(att, [], [])
        self.assertAlmostEqual(f["attendance"], 0.75)
        self.assertAlmostEqual(f["punctuality"], 2 / 3)

    def test_crosscheck(self):
        r = cross_check([{"month": "2021-03", "hours": 10, "hourly_wage": 1000}],
                        [{"date": "2021-03-28", "amount": 10050, "kind": "입금"}])
        self.assertTrue(r[0]["match"])


class ServiceTest(unittest.TestCase):
    def setUp(self):
        self.app = ItsMe().load_sample()

    def test_ranking(self):
        s = [self.app.score(x["sid"])["score"] for x in self.app.students()]
        self.assertEqual(s, sorted(s, reverse=True))

    def test_mismatch_month_detected(self):
        sid = self.app.students()[2]["sid"]
        bad = [c["month"] for c in self.app.crosscheck(sid) if not c["match"]]
        self.assertEqual(bad, ["2021-05", "2021-07"])

    def test_broken_ledger_blocks_score(self):
        sid = self.app.students()[0]["sid"]
        self.app.ledger.blocks[0]["payload"]["status"] = "변조"
        self.assertEqual(self.app.score(sid)["error"], "LEDGER_BROKEN")

    def test_issuer_rule(self):
        sid = self.app.students()[0]["sid"]
        with self.assertRaises(PermissionError):
            self.app.add_record("workplace", sid, "ATTENDANCE", {"date": "2021-09-01", "status": "출석"})


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = ItsMe().load_sample()
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(cls.app))
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def call(self, path, body=None, headers=None):
        h = {"X-API-Key": "demo-key-2021", **(headers or {})}
        data = json.dumps(body).encode() if body is not None else None
        if data:
            h["Content-Type"] = "application/json"
        req = urllib.request.Request(self.base + path, data=data, headers=h)
        try:
            with urllib.request.urlopen(req) as r:
                raw = r.read().decode()
                return r.status, json.loads(raw) if raw.startswith("{") else raw
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_flow(self):
        sid = self.call("/api/v1/students")[1]["items"][0]["sid"]
        self.assertEqual(self.call(f"/api/v1/students/{sid}/score")[0], 200)
        self.assertIn("성실도 보고서", self.call(f"/api/v1/students/{sid}/report")[1])
        rec = {"sid": sid, "type": "WORK", "date": "2021-08-30", "hours": 4, "status": "근무"}
        self.assertEqual(self.call("/api/v1/records", rec)[0], 401)
        st, b = self.call("/api/v1/records", rec, {"X-Issuer": "workplace", "X-Issuer-Key": "demo-shop-key"})
        self.assertEqual(st, 201)
        self.assertTrue(self.call("/api/v1/ledger/verify")[1]["ok"])
        bad = dict(rec, type="ATTENDANCE")
        self.assertEqual(self.call("/api/v1/records", bad, {"X-Issuer": "workplace", "X-Issuer-Key": "demo-shop-key"})[0], 403)


if __name__ == "__main__":
    unittest.main()
