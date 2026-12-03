"""GitHub Pages용 정적 API 사본 만들기.

서버 없이도 소개 페이지의 '직접 해 보기'가 같은 응답을 읽도록, API 응답을 JSON 파일로 굳힌다.
    python -m moneyrobo build-static   →  KISA_API_2017/api/v1/...
"""
import json
import os

from .pipeline import EVENT_KO, build_sample_store

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _w(rel, obj):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def build():
    s = build_sample_store()
    _w("api/v1/companies.json", {"items": s.companies()})
    _w("api/v1/events.json", {"items": [{"code": k, "name": v} for k, v in EVENT_KO.items()]})
    _w("api/v1/disclosures.json", {"items": s.disclosures()})
    _w("api/v1/articles.json", {"items": s.articles()})
    for c in s.companies():
        _w(f"api/v1/prices/{c['crp_cd']}.json", {"company": c, "items": s.prices(c["crp_cd"], 20)})
        _w(f"api/v1/articles/by_company/{c['crp_cd']}.json", {"items": s.articles(c["crp_cd"])})
    for a in s.articles():
        _w(f"api/v1/articles/{a['id']}.json", a)
    return len(s.articles())
