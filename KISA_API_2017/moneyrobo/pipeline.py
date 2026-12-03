"""데이터 모니터링 → 크롤링 → 이벤트 추출 → 콘텐츠 생성 → 콘텐츠 배포.

당시 설계를 그대로 따라 저장소를 둘로 나눈다.
- Search DB : 크롤링한 정보의 메타데이터(회사, 날짜, 이벤트 종류, URI)
- Main DB   : 세부 내용(공시 본문, 시세, 생성한 기사)
당시에는 MySQL을 썼고, 여기서는 설치 없이 돌도록 SQLite를 쓴다.
모든 자원은 링크드 오픈 데이터(LOD)처럼 KEY와 URI로 저장한다.
"""
import json
import sqlite3

from . import data as sample
from .writer import write_article

BASE_URI = "https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/lod"

SCHEMA = """
CREATE TABLE IF NOT EXISTS search_meta (
  uri TEXT PRIMARY KEY, kind TEXT, crp_cd TEXT, date TEXT, event TEXT, title TEXT);
CREATE TABLE IF NOT EXISTS main_company (crp_cd TEXT PRIMARY KEY, json TEXT);
CREATE TABLE IF NOT EXISTS main_disclosure (rcp_no TEXT PRIMARY KEY, crp_cd TEXT, date TEXT, json TEXT);
CREATE TABLE IF NOT EXISTS main_price (crp_cd TEXT, date TEXT, json TEXT, PRIMARY KEY (crp_cd, date));
CREATE TABLE IF NOT EXISTS main_article (id TEXT PRIMARY KEY, crp_cd TEXT, date TEXT, json TEXT);
"""

EVENT_KO = {"EARNINGS": "실적 발표", "SUPPLY_CONTRACT": "공급계약", "BUYBACK": "자사주 취득",
            "RIGHTS_OFFERING": "유상증자", "MAJOR_HOLDER": "최대주주 변경"}


def uri(kind, key):
    return f"{BASE_URI}/{kind}/{key}"


class Store:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.executescript(SCHEMA)

    # ── 1. 모니터링 + 2. 크롤링 ──
    def crawl(self, companies, disclosures, price_fn):
        """원천(가상 데이터 또는 dart.py)에서 받은 레코드를 무결성 검사 후 저장한다."""
        for c in companies:
            self.db.execute("REPLACE INTO main_company VALUES (?,?)", (c["crp_cd"], json.dumps(c, ensure_ascii=False)))
            self._meta(uri("company", c["crp_cd"]), "company", c["crp_cd"], "", "", c["name"])
            for p in price_fn(c["crp_cd"]):
                check_price(p)
                self.db.execute("REPLACE INTO main_price VALUES (?,?,?)", (c["crp_cd"], p["date"], json.dumps(p)))
        for d in disclosures:
            if d["type"] not in EVENT_KO:
                continue  # 3. 사전에 정의된 이벤트만 추출
            self.db.execute("REPLACE INTO main_disclosure VALUES (?,?,?,?)",
                            (d["rcp_no"], d["crp_cd"], d["date"], json.dumps(d, ensure_ascii=False)))
            self._meta(uri("disclosure", d["rcp_no"]), "disclosure", d["crp_cd"], d["date"], d["type"], d["title"])
        self.db.commit()

    # ── 4. 콘텐츠 생성 ──
    def write_all(self):
        n = 0
        for (dj,) in self.db.execute("SELECT json FROM main_disclosure ORDER BY date").fetchall():
            d = json.loads(dj)
            c = self.company(d["crp_cd"])
            art = write_article(c, d, self.prices(d["crp_cd"]))
            aid = "A" + d["rcp_no"]
            art.update({"id": aid, "uri": uri("article", aid), "crp_cd": d["crp_cd"], "company": c["name"],
                        "date": d["date"], "event": d["type"], "event_ko": EVENT_KO[d["type"]],
                        "source": uri("disclosure", d["rcp_no"])})
            self.db.execute("REPLACE INTO main_article VALUES (?,?,?,?)",
                            (aid, d["crp_cd"], d["date"], json.dumps(art, ensure_ascii=False)))
            self._meta(art["uri"], "article", d["crp_cd"], d["date"], d["type"], art["headline"])
            n += 1
        self.db.commit()
        return n

    def _meta(self, u, kind, crp, date, event, title):
        self.db.execute("REPLACE INTO search_meta VALUES (?,?,?,?,?,?)", (u, kind, crp, date, event, title))

    # ── 5. 배포(API가 읽는 쪽) ──
    def companies(self):
        return [json.loads(j) for (j,) in self.db.execute("SELECT json FROM main_company ORDER BY crp_cd")]

    def company(self, crp_cd):
        r = self.db.execute("SELECT json FROM main_company WHERE crp_cd=?", (crp_cd,)).fetchone()
        return json.loads(r[0]) if r else None

    def prices(self, crp_cd, days=None):
        rows = [json.loads(j) for (j,) in self.db.execute(
            "SELECT json FROM main_price WHERE crp_cd=? ORDER BY date", (crp_cd,))]
        return rows[-days:] if days else rows

    def disclosures(self, crp_cd=None, date=None):
        q, a = "SELECT json FROM main_disclosure WHERE 1=1", []
        if crp_cd:
            q += " AND crp_cd=?"; a.append(crp_cd)
        if date:
            q += " AND date=?"; a.append(date)
        return [json.loads(j) for (j,) in self.db.execute(q + " ORDER BY date DESC", a)]

    def articles(self, crp_cd=None, date=None):
        q, a = "SELECT json FROM main_article WHERE 1=1", []
        if crp_cd:
            q += " AND crp_cd=?"; a.append(crp_cd)
        if date:
            q += " AND date=?"; a.append(date)
        return [json.loads(j) for (j,) in self.db.execute(q + " ORDER BY date DESC", a)]

    def article(self, aid):
        r = self.db.execute("SELECT json FROM main_article WHERE id=?", (aid,)).fetchone()
        return json.loads(r[0]) if r else None

    def search(self, keyword):
        like = f"%{keyword}%"
        return [dict(zip(("uri", "kind", "crp_cd", "date", "event", "title"), r)) for r in self.db.execute(
            "SELECT * FROM search_meta WHERE title LIKE ? ORDER BY date DESC", (like,))]

    def resolve(self, kind, key):
        """LOD URI → 자원."""
        if kind == "company":
            return self.company(key)
        if kind == "article":
            return self.article(key)
        if kind == "disclosure":
            r = self.db.execute("SELECT json FROM main_disclosure WHERE rcp_no=?", (key,)).fetchone()
            return json.loads(r[0]) if r else None
        return None


def check_price(p):
    """무결성 검증: 고가 ≥ 시가·종가 ≥ 저가, 거래량 ≥ 0."""
    if not (p["high"] >= max(p["open"], p["close"]) and p["low"] <= min(p["open"], p["close"]) and p["volume"] >= 0):
        raise ValueError(f"시세 무결성 오류: {p}")


def build_sample_store(path=":memory:"):
    s = Store(path)
    s.crawl(sample.COMPANIES, sample.DISCLOSURES, sample.price_series)
    s.write_all()
    return s
