# KISA_API_2017 — Money-Robo 투자비서 API

2017년 KISA 핀테크 API 개발지원사업 「투자자를 위한 맞춤형 투자비서 서비스」를 **당시 만들어진 소스코드를 바탕으로 다시 구현**했습니다.
공시(DART)·시세(KRX) 데이터를 모아 증권 기사로 바꾸는 로봇저널리즘 API입니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/

## 구조 (당시 설계 그대로)

데이터 모니터링 → 크롤링 → 이벤트 추출 → 콘텐츠 생성 → 콘텐츠 배포

| 파일 | 역할 |
|---|---|
| `moneyrobo/data.py` | 예시 데이터: 가상 기업 5곳, 이벤트 공시 7건, 결정론적 일봉 |
| `moneyrobo/pipeline.py` | Search DB(메타데이터)·Main DB(세부 내용), LOD URI, 시세 무결성 검사 |
| `moneyrobo/writer.py` | 이벤트별 기사 틀: 실적·공급계약·자사주·유상증자·최대주주 변경 |
| `moneyrobo/dart.py` | OpenDART 실연동(선택, `DART_API_KEY`) |
| `moneyrobo/server.py` | HTTP API (인증키 `X-API-Key` 또는 `crtfc_key`) |
| `moneyrobo/static.py` | GitHub Pages용 정적 API 사본 `api/v1/` |

## 실행

```bash
python -m moneyrobo articles
python -m moneyrobo serve --port 8017
curl -H "X-API-Key: demo-key-2017" "http://localhost:8017/api/v1/articles?crp_cd=900010"
python -m unittest discover -s tests
```

| 요청 | 내용 |
|---|---|
| `GET /api/v1/companies` | 종목 목록 |
| `GET /api/v1/events` | 기사 이벤트 다섯 가지 |
| `GET /api/v1/disclosures?crp_cd=&date=` | 이벤트 공시 |
| `GET /api/v1/prices/{crp_cd}?days=20` | 일봉 |
| `GET /api/v1/articles?crp_cd=&date=` · `/api/v1/articles/{id}` | 자동 작성 기사 |
| `GET /api/v1/search?q=` | 제목 검색 |
| `GET /lod/{company\|disclosure\|article}/{key}` | LOD 주소로 자원 열기 |

데이터는 가상 기업 예시이며 투자 권유가 아닙니다.
