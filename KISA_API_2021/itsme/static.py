"""GitHub Pages용 정적 사본: python -m itsme build-static → KISA_API_2021/api/v1/..."""
import json
import os

from .service import ItsMe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _w(rel, obj):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=1))


def build():
    app = ItsMe().load_sample()
    _w("api/v1/students.json", {"items": app.students()})
    _w("api/v1/ledger_verify.json", app.ledger.verify())
    for s in app.students():
        sid = s["sid"]
        _w(f"api/v1/students/{sid}/records.json", {"attendance": app.payloads(sid, "ATTENDANCE"),
                                                   "work": app.payloads(sid, "WORK")})
        _w(f"api/v1/students/{sid}/crosscheck.json", {"items": app.crosscheck(sid)})
        _w(f"api/v1/students/{sid}/score.json", app.score(sid))
        _w(f"api/v1/students/{sid}/report.html", app.report_html(sid))
    return len(app.students())
