# KISA_API_2021 — IT's Me 분산원장 신용 분석 API

2021년 KISA 핀테크 개발 지원사업 「분산원장을 활용한 대학생 생활데이터를 이용한 신용 분석 서비스 : IT's Me」를 **당시 만들어진 소스코드를 바탕으로 다시 구현**했습니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/

| 파일 | 역할 |
|---|---|
| `itsme/data.py` | 가상 대학생 3명의 한 학기 출결·아르바이트 근태·급여 입금 |
| `itsme/ledger.py` | 해시 체인 분산원장, 기관 HMAC 서명, 가명 처리, 검증·anchor |
| `itsme/openbanking.py` | 모의 오픈뱅킹 거래내역, 근무시간×시급 교차 확인(허용 1%) |
| `itsme/scoring.py` | 성실도 점수(교육용 예시 가중합), 등급·예시 금리 할인 |
| `itsme/service.py` | 적재 → 검증 → 교차 확인 → 점수 → 웹 보고서 |
| `itsme/server.py` | HTTP API (조회 `X-API-Key`, 기록 올리기 `X-Issuer`·`X-Issuer-Key`) |

```bash
python -m itsme scores
python -m itsme tamper-demo
python -m itsme serve --port 8021
curl -H "X-API-Key: demo-key-2021" http://localhost:8021/api/v1/students
python -m unittest discover -s tests
```

당시에는 클레이튼 분산원장 API와 은행 오픈API에 연동했습니다. 다시 구현에서는 같은 성질의 로컬 해시 체인과 같은 응답 모양의 모의 오픈뱅킹을 쓰며,
`ledger.anchor()`의 마지막 해시를 퍼블릭 체인에 기록하면 외부 검증으로 넓힐 수 있습니다.

학생·기록·점수는 모두 가상 예시이며 실제 신용평가가 아닙니다.
