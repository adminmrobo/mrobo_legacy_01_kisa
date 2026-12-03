#!/usr/bin/env python3
"""KISA 핀테크 API 소개 페이지 그림을 OpenAI 이미지 API로 만들어 저장소 자리에 넣는다.

준비
    pip install requests pillow
    export OPENAI_API_KEY=sk-...

사용
    python tools/images/generate_images.py --repo .            # 19장 모두 (이미 있는 파일은 건너뜀)
    python tools/images/generate_images.py --repo . --only 2017-cover 2017-s1
    python tools/images/generate_images.py --repo . --dry-run  # 요청 내용만 보기
    python generate_images.py --repo ... --model gpt-image-2.6-flare --quality medium

동작
    images.json의 공통 지시문 + 장면 지시문을 붙여 /v1/images/edits 로 보내고,
    refs/의 연구실 식구 그림 4장을 참고 그림으로 함께 올린다(캐릭터 모습 맞추기).
    받은 그림은 표지 1600x900 / 장면 1200x800 WebP로 줄이고 용량 상한(220KB/180KB) 안으로 압축해
    --repo 아래 path 자리에 저장한다. 원본 PNG는 out_raw/에 남긴다.
"""
import argparse
import base64
import io
import json
import os
import sys
import time

import requests
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://api.openai.com/v1/images/edits"


def fit_webp(raw, size, max_kb):
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    W, H = size
    s = max(W / im.width, H / im.height)                  # 비율을 맞춰 채운 뒤 가운데 자르기
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    for q in (90, 86, 82, 78, 74, 70, 65, 60):
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= max_kb * 1024:
            break
    return buf.getvalue(), q


def request(item, cfg, args, key):
    prompt = cfg["style"] + "\n\nScene: " + item["prompt"]
    spec = cfg["spec"][item["kind"]]
    data = {"model": args.model or cfg["model"], "prompt": prompt, "size": spec["api_size"],
            "quality": args.quality or cfg["quality"], "output_format": "png", "n": "1"}
    if args.dry_run:
        print(json.dumps({**data, "refs": cfg["refs"]}, ensure_ascii=False, indent=1))
        return None
    files = [("image[]", (os.path.basename(r), open(os.path.join(HERE, r), "rb"), "image/webp")) for r in cfg["refs"]]
    for attempt in range(3):
        r = requests.post(URL, headers={"Authorization": f"Bearer {key}"}, data=data, files=files, timeout=600)
        if r.status_code == 200:
            return base64.b64decode(r.json()["data"][0]["b64_json"])
        print(f"  {r.status_code}: {r.text[:300]}", file=sys.stderr)
        if r.status_code in (429, 500, 502, 503):
            time.sleep(10 * (attempt + 1))
            for _, f in files:
                f[1].seek(0)
            continue
        break
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="mrobo_legacy_01_kisa 저장소 폴더")
    ap.add_argument("--only", nargs="*", help="만들 id만 (예: 2017-cover 2019-s3)")
    ap.add_argument("--model"); ap.add_argument("--quality")
    ap.add_argument("--force", action="store_true", help="이미 있는 그림도 다시 만들기")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = json.load(open(os.path.join(HERE, "images.json"), encoding="utf-8"))
    key = os.environ.get("OPENAI_API_KEY")
    if not key and not args.dry_run:
        sys.exit("OPENAI_API_KEY 환경변수가 필요합니다.")
    os.makedirs(os.path.join(HERE, "out_raw"), exist_ok=True)
    done = 0
    for it in cfg["items"]:
        if args.only and it["id"] not in args.only:
            continue
        dest = os.path.join(args.repo, it["path"])
        if os.path.exists(dest) and not args.force and not args.dry_run:
            print(f"건너뜀 {it['id']} (이미 있음)")
            continue
        print(f"요청 {it['id']} → {it['path']}")
        raw = request(it, cfg, args, key)
        if not raw:
            continue
        open(os.path.join(HERE, "out_raw", it["id"] + ".png"), "wb").write(raw)
        spec = cfg["spec"][it["kind"]]
        webp, q = fit_webp(raw, spec["final"], spec["max_kb"])
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "wb").write(webp)
        print(f"  저장 {dest} ({len(webp) // 1024}KB, 품질 {q})")
        done += 1
    print(f"완료 {done}장")


if __name__ == "__main__":
    main()
