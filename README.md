# mrobo_legacy_01_kisa — KISA 핀테크 API 3종

(주)M-Robo가 한국인터넷진흥원(KISA) 핀테크 API 개발지원사업에서 **2017·2019·2021년**에 만든 API 세 가지를,
**당시 만들어진 소스코드를 바탕으로 다시 구현한 것**입니다. 세 폴더 모두 실제로 실행되는 API 서버, 시험, 소개 페이지를 갖췄습니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_01_kisa/

| 폴더 | 서비스 | 핵심 | 소개 |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo 투자비서 API | 공시·시세 → 증권 기사 자동 작성 (로봇저널리즘) | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | 암호화폐 Token 데이터 API | 9개 코인 시간별 시세, 변동성·보유 집중도(HHI), 텔레그램 뉴스봇 | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me 신용 분석 API | 출결·근태 생활데이터, 오픈뱅킹 교차 확인, 해시 체인 분산원장, 성실도 점수 | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## 바로 실행

파이썬 3.9 이상, 추가 설치 없음(표준 라이브러리만 사용).

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

각 폴더에서 `python -m unittest discover -s tests`로 시험합니다(GitHub Actions에서도 매 push마다 실행).
`python -m <패키지> build-static`은 소개 페이지가 읽는 정적 API 사본(`api/v1/`)을 다시 만듭니다.

## 데이터와 개인정보

- 저장소의 데이터는 모두 **예시**입니다. 2017은 이름 끝에 `(가상)`이 붙은 가상 기업, 2019는 시뮬레이션 시세, 2021은 가상 학생입니다.
- 실데이터 연동은 선택 모듈로 떼어 두었습니다: OpenDART(`DART_API_KEY`), 업비트 공개 시세, 텔레그램 봇(`TELEGRAM_BOT_TOKEN`).
- 원래 보고서·제안서의 담당자 이름·연락처·사업자 정보, 참여율·인건비·사업비 집행 내역은 싣지 않았습니다. 공개해도 되는 일정과 성과만 소개 페이지에 옮겼습니다.
- 투자 권유나 실제 신용평가가 아닙니다.

소개 페이지는 연구실 식구(박사·조수 하루·주판봇·초파리 연구원)가 안내하는 연구실 해설 형식(ai-lab-explainer-plain 1.6)으로 만들었습니다.

---

글 · 안상선 ([ahnboat.xyz](https://ahnboat.xyz/)) · (주)M-Robo
