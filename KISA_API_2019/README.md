# KISA_API_2019 — 암호화폐 Token 데이터 API

2019년 KISA 핀테크 API 개발지원사업 「암호화폐 뉴스데이터 분석을 위한 Token 데이터 API 개발」을 **당시 만들어진 소스코드를 바탕으로 다시 구현**했습니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/

| 파일 | 역할 |
|---|---|
| `tokenapi/data.py` | 9개 코인 시간별 OHLCV 시뮬레이션, 상위 500개 주소 보유 분포 |
| `tokenapi/store.py` | 주기 변환(1h·4h·1d), 칸 고르기, XML 대량 내보내기 |
| `tokenapi/indicators.py` | 보유 집중도(HHI·상위 10 비중·지니), 변동성(시간·연율) |
| `tokenapi/newsbot.py` | 시간별 시황 기사, 텔레그램 전송(`TELEGRAM_BOT_TOKEN`·`TELEGRAM_CHAT_ID`) |
| `tokenapi/upbit.py` | 업비트 공개 시세 실연동(선택) |
| `tokenapi/server.py` | HTTP API (`X-API-Key` 또는 `key`) |

```bash
python -m tokenapi serve --port 8019
curl -H "X-API-Key: demo-key-2019" "http://localhost:8019/api/v1/ohlcv?coin=BTC&interval=4h&limit=6"
python -m tokenapi bot
python -m unittest discover -s tests
```

| 요청 | 내용 |
|---|---|
| `GET /api/v1/coins` | 코인 목록 |
| `GET /api/v1/ohlcv?coin=&interval=&limit=&fields=` | 시세 |
| `GET /api/v1/news/latest` · `/api/v1/news?hours=` | 시황 기사 |
| `GET /api/v1/indicators/volatility?coin=&hours=` | 변동성 |
| `GET /api/v1/indicators/concentration?coin=` | 보유 집중도 |
| `GET /api/v1/bulk.xml?coin=&interval=` | XML 대량 데이터 |

시세·보유 분포는 시뮬레이션 예시이며 투자 권유가 아닙니다.
