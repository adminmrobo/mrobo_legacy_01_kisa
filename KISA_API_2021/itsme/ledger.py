"""분산원장(해시 체인) 저장소.

당시 설계는 오픈뱅킹 API로 확인한 값을 클레이튼 분산원장에 저장해 위·변조를 막는 것이었다.
여기서는 같은 성질(앞 블록의 해시를 다음 블록이 품어서, 하나라도 고치면 뒤가 모두 어긋남)을
로컬 해시 체인으로 구현한다. 기록을 올린 기관(대학·아르바이트 사업장)은 HMAC 서명을 남긴다.
anchor()가 돌려주는 마지막 해시를 퍼블릭 체인(클레이튼, 지금의 카이아 등)에 적으면 외부 검증도 된다.
"""
import hashlib
import hmac
import json
import time

GENESIS = "0" * 64


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def pseudonym(student_no, salt):
    """학번 등 원래 식별자는 원장에 넣지 않고, 기관만 아는 소금(salt)을 섞은 해시만 쓴다."""
    return "S-" + sha256(salt + ":" + student_no)[:12]


class Ledger:
    def __init__(self, issuer_keys):
        self.blocks = []
        self.keys = dict(issuer_keys)   # 기관 → 서명 키

    def sign(self, issuer, payload):
        return hmac.new(self.keys[issuer].encode(), canon(payload).encode(), hashlib.sha256).hexdigest()

    def append(self, issuer, payload, ts=None):
        if issuer not in self.keys:
            raise PermissionError(f"등록되지 않은 기관: {issuer}")
        prev = self.blocks[-1]["hash"] if self.blocks else GENESIS
        body = {"index": len(self.blocks), "time": ts if ts is not None else int(time.time()), "issuer": issuer,
                "payload": payload, "prev_hash": prev, "signature": self.sign(issuer, payload)}
        body["hash"] = sha256(canon(body))
        self.blocks.append(body)
        return body

    def verify(self):
        """처음부터 끝까지 다시 계산해 어긋난 첫 블록을 찾는다."""
        prev = GENESIS
        for b in self.blocks:
            core = {k: v for k, v in b.items() if k != "hash"}
            if b["prev_hash"] != prev:
                return {"ok": False, "broken_at": b["index"], "reason": "앞 블록 해시 불일치"}
            if sha256(canon(core)) != b["hash"]:
                return {"ok": False, "broken_at": b["index"], "reason": "블록 내용이 바뀜(해시 불일치)"}
            if not hmac.compare_digest(self.sign(b["issuer"], b["payload"]), b["signature"]):
                return {"ok": False, "broken_at": b["index"], "reason": "기관 서명 불일치"}
            prev = b["hash"]
        return {"ok": True, "blocks": len(self.blocks), "head": prev}

    def anchor(self):
        return {"blocks": len(self.blocks), "head": self.blocks[-1]["hash"] if self.blocks else GENESIS}

    def records(self, sid=None, kind=None):
        out = [b for b in self.blocks if (sid is None or b["payload"].get("sid") == sid)
               and (kind is None or b["payload"].get("type") == kind)]
        return out
