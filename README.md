**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# mrobo_legacy_01_kisa — KISA 핀테크 API 3종

(주)M-Robo가 한국인터넷진흥원(KISA) 핀테크 API 개발지원사업에서 **2017·2019·2021년**에 만든 API 세 가지를,
**당시 만들어진 소스코드를 바탕으로 다시 구현한 것**입니다. 세 폴더 모두 실제로 실행되는 API 서버, 시험, 소개 페이지를 갖췄습니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_01_kisa/

| 폴더 | 서비스 | 핵심 | 소개 |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo 투자비서 API | 공시·시세 → 증권 기사 자동 작성 (로봇저널리즘) | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | 암호화폐 Token 데이터 API | 9개 코인 시간별 시세, 변동성·보유 집중도(HHI), 텔레그램 뉴스봇 | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me 신용 분석 API | 출결·근태 생활데이터, 오픈뱅킹 교차 확인, 해시 체인 분산원장, 성실도 점수 | [열기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# mrobo_legacy_01_kisa — KISA Fintech API Trio

M-Robo Inc. built three APIs under the Korea Internet & Security Agency (KISA) Fintech API Development Support Program in **2017, 2019, and 2021**,
this project **rebuilds them from the source code created at the time**. Each of the three folders has a working API server, tests, and an introduction page.

Introduction page: https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html

| Folder | Service | Core | Introduction |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo Investment Assistant API | Disclosures and prices → automatic securities news writing (robo-journalism) | [Open](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | Cryptocurrency Token Data API | Hourly prices for 9 coins, volatility and holding concentration (HHI), Telegram news bot | [Open](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me Credit Analysis API | Attendance and work life data, open-banking cross-check, hash-chain distributed ledger, sincerity score | [Open](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## Language

This series is available in the original Korean and six translated versions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Automatic switch: on your first visit to a Korean page, if your browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Appending `?lang=en` to the address opens that language directly.
- Language version files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View here](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## Run now

Python 3.9 or later. No extra installation needed (uses only the standard library).

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

Run the tests in each folder with `python -m unittest discover -s tests` (also run on every push via GitHub Actions).
`python -m <패키지> build-static`은 소개 페이지가 읽는 정적 API 사본(`api/v1/`)을 다시 만듭니다.

## Data and personal information

- All data in this repository are **examples**: 2017 is a fictional company with `(fictional)` in its name, 2019 is a simulated price series, and 2021 is fictional students.
- Live data connections are split into optional modules: OpenDART (`DART_API_KEY`), public Upbit price data, and a Telegram bot (`TELEGRAM_BOT_TOKEN`).
- The original report and proposal contact names, phone numbers, business registration details, participation rates, labor costs, and budget execution records are not included. Only the schedule and results that can be made public have been moved to the introduction page.
- This is not investment advice or an actual credit rating.

The introduction page is built in the lab-explainer format (ai-lab-explainer-plain 1.6), guided by the lab members: the Doctor, assistant Haru, AbaBot, and the Fruit Fly Researcher.

---

Written by Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · M-Robo Co., Ltd.

---

<a id="zh"></a>

# mrobo_legacy_01_kisa — KISA 金融科技 API 三件套

（株）M-Robo 在韩国互联网振兴院（KISA）金融科技 API 开发支持项目中，于 **2017·2019·2021 年** 制作的三套 API，
**依据当时制作的源代码重新实现**。三个文件夹均配有可实际运行的 API 服务器、测试与介绍页面。

介绍页面：https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html

| 文件夹 | 服务 | 核心 | 介绍 |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo 投资秘书 API | 公告·行情 → 自动撰写证券新闻（机器人新闻） | [打开](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | 加密货币 Token 数据 API | 9 个币种逐时行情、波动率·持仓集中度（HHI）、Telegram 新闻机器人 | [打开](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me 信用分析 API | 出勤·考勤生活数据、开放银行交叉验证、哈希链分布式账本、诚信分数 | [打开](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## 语言

本系列提供韩文原版与 6 种外语版。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，则会切换到对应语言版。直接打开译文地址时则保持原样。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html` 的形式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## 立即运行

Python 3.9 及以上，无需额外安装（仅使用标准库）。

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

在各文件夹中运行 `python -m unittest discover -s tests` 进行测试（GitHub Actions 也会在每次 push 时运行）。
`python -m <패키지> build-static`会重新生成介绍页面读取的静态 API 副本（`api/v1/`）。

## 数据与个人信息

- 仓库中的数据均为**示例**。2017 为名称末尾标注 `(虚拟)` 的虚拟企业，2019 为模拟行情，2021 为虚拟学生。
- 真实数据对接已拆分为可选模块：OpenDART（`DART_API_KEY`）、Upbit 公开行情、Telegram 机器人（`TELEGRAM_BOT_TOKEN`）。
- 未收录原始报告和提案中的负责人姓名、联系方式、营业执照信息，以及参与率、人工成本、项目经费执行明细。仅在介绍页面中收录可以公开的日程与成果。
- 这不是投资建议，也不是实际的信用评级。

介绍页面采用实验室解说形式（ai-lab-explainer-plain 1.6），由实验室成员（博士、助手 Haru、算盘宝、果蝇研究员）进行讲解。

---

撰稿 · Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · M-Robo Co., Ltd.

---

<a id="ja"></a>

# mrobo_legacy_01_kisa — KISA フィンテック API 3 種

(株)M-Robo が韓国インターネット振興院（KISA）のフィンテック API 開発支援事業で **2017・2019・2021 年**に作った API 三種を、
**当時作られたソースコードをもとに再実装したもの**です。三つのフォルダとも、実際に動く API サーバー、試験、紹介ページを備えています。

紹介ページ：https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html

| フォルダ | サービス | 要点 | 紹介 |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo 投資秘書 API | 開示・株価 → 証券記事の自動作成（ロボットジャーナリズム） | [開く](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | 暗号資産 Token データ API | 9 コインの時間別株価、ボラティリティ・保有集中度（HHI）、Telegram ニュースボット | [開く](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me 信用分析 API | 出欠・勤怠の生活データ、オープンバンキングの突き合わせ、ハッシュチェーンの分散台帳、誠実度スコア | [開く](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## 言語

このシリーズは韓国語の原文と、外国語版 6 言語で読めます。

- 選び方：画面上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイル名は `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## すぐ実行

Python 3.9以上。追加インストールは不要です（標準ライブラリのみ使用）。

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

各フォルダで `python -m unittest discover -s tests` を実行してテストします（GitHub Actionsでも push のたびに実行されます）。
`python -m <패키지> build-static`は、紹介ページが読む静的APIのコピー（`api/v1/`）を作り直します。

## データと個人情報

- リポジトリのデータはすべて**例示**です。2017は名前の末尾に `(仮)` が付いた仮想企業、2019はシミュレーションの相場、2021は仮想の学生です。
- 実データとの連携は選択モジュールとして分けてあります：OpenDART（`DART_API_KEY`）、Upbitの公開相場、Telegramボット（`TELEGRAM_BOT_TOKEN`）。
- 元の報告書・提案書にあった担当者の氏名・連絡先・事業者情報、参加率・人件費・事業費の執行内訳は載せていません。公開して良い日程と成果だけを紹介ページに移しました。
- 投資の勧誘や実際の信用格付けではありません。

紹介ページは、研究室の仲間（博士・助手のハル・アバボット・ショウジョウバエ研究員）が案内する研究室解説の形式（ai-lab-explainer-plain 1.6）で作りました。

---

文 · 安尚宣（Ahn Sangsun、[ahnboat.xyz](https://ahnboat.xyz/)） · (株)M-Robo

---

<a id="uz"></a>

# mrobo_legacy_01_kisa — KISA fintech API'lari 3 ta

(MChK) M-Robo ning Koreya Internet xavfsizlik agentligi (KISA) fintech API ishlab chiqish dasturida **2017, 2019 va 2021 yillarda** yaratgan uchta API'si,
**o'sha paytdagi manba kodi asosida qayta amalga oshirilgani**. Uchala jild ham ishlaydigan API serveri, sinovlar va tanishtiruv sahifasiga ega.

Tanishtiruv sahifasi: https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html

| Jild | Xizmat | Asosiy | Tanishtiruv |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Money-Robo investor yordamchisi API | Oshkor qilish · narx → fond xabari avtomatik yozish (robot jurnalistika) | [Ochish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | Kriptovalyuta Token ma'lumotlari API | 9 ta tanganing soatlik narxi, volatillik va ulush ko'rsatkichi (HHI), Telegram yangilik boti | [Ochish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | IT's Me kredit tahlil API | Davomat va ish yozuvlari, ochiq bank o'zaro tekshiruvi, xesh zanjiri taqsimlangan reestri, ishonchlilik bali | [Ochish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasidan yoki pastki o'ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manziliga to'g'ridan-to'g'ri kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Til nusxasi fayli `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Tezda koʻrish](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## Darhol ishga tushirish

Python 3.9 yoki undan yuqori, qoʻshimcha oʻrnatish talab etilmaydi (faqat standart kutubxona).

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

Har bir papkada `python -m unittest discover -s tests` buyrugʻi bilan sinovdan oʻtkaziladi (GitHub Actions orqali har bir push’da ham ishga tushadi).
`python -m <패키지> build-static`은 소개 페이지가 읽는 정적 API 사본(`api/v1/`)을 다시 만듭니다.

## Maʼlumotlar va shaxsiy maxfiylik

- Repozitoriydagi barcha maʼlumotlar **namunaviy**dir: 2017 — nomi oxirida `(virtual)` qoʻshilgan virtual korxona, 2019 — simulyatsiya qilingan narxlar, 2021 — virtual talabalar.
- Haqiqiy maʼlumotlar bilan ulanish tanlovli modul sifatida ajratilgan: OpenDART (`DART_API_KEY`), Upbit ochiq narxlari, Telegram bot (`TELEGRAM_BOT_TOKEN`).
- Asl hisobot va takliflardagi masʼul shaxslarning ismi, aloqa maʼlumotlari, biznes roʻyxat maʼlumotlari, ishtirok etish koeffitsiyentlari, mehnat haqi va xarajatlar taqsimoti kiritilmagan. Tanishtiruv sahifasiga faqat ochiq e’lon qilish mumkin boʻlgan jadval va natijalar joylashtirilgan.
- Bu investitsiya tavsiyasi yoki haqiqiy kredit reytingi emas.

Tanishtiruv sahifasi laboratoriya aʼzolari (doktor, yordamchi Haru, AbaBot, meva pashshasi tadqiqotchisi) yoʻl-yoʻriq beradigan laboratoriya izohi shaklida (ai-lab-explainer-plain 1.6) tayyorlangan.

---

Muallif: Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · (chj) M-Robo

---

<a id="ru"></a>

# mrobo_legacy_01_kisa — API финтех KISA ×3

Три API, созданные M-Robo Inc. в рамках программы поддержки разработки финтех-API Корейского агентства интернета и безопасности (KISA) в **2017, 2019 и 2021 годах**,
**переработаны на основе тогдашнего исходного кода**. В каждой из трёх папок есть реально работающий API-сервер, тесты и страница с описанием.

Страница с описанием: https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html

| Папка | Сервис | Суть | Описание |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | Инвест-помощник Money-Robo API | Раскрытия и котировки → автоматическое написание биржевых новостей (роботизированная журналистика) | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | API данных криптотокенов Token | Почасовые котировки 9 монет, волатильность и концентрация владения (HHI), Telegram-бот с новостями | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | API кредитного анализа IT's Me | Данные жизни по посещаемости и работе, перекрёстная проверка через открытый банкинг, распределённая книга на хеш-цепочке, балл добросовестности | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## Язык

Эта серия доступна на корейском оригинале и 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или кнопку 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница перейдёт на эту языковую версию. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте в адрес, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## Сразу запустить

Python 3.9 или новее, дополнительная установка не нужна (только стандартная библиотека).

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

Тесты запускаются командой `python -m unittest discover -s tests` в каждой папке (также выполняются в GitHub Actions при каждом push).
`python -m <패키지> build-static` заново создаёт статическую копию API (`api/v1/`), которую читает страница описания проекта.

## Данные и персональная информация

- 저장소의 데이터는 모두 **예시**입니다. 2017은 이름 끝에 `(가상)`이 붙은 가상 기업, 2019는 시뮬레이션 시세, 2021은 가상 학생입니다.
- Подключение реальных данных вынесено в необязательные модули: OpenDART (`DART_API_KEY`), открытые котировки Upbit, Telegram-бот (`TELEGRAM_BOT_TOKEN`).
- Имена, контакты и реквизиты ответственных лиц из исходных отчётов и предложений, а также доли участия, расценки на персонал и расходы по проекту не включены. На страницу-введение перенесены только сроки и результаты, которые можно публиковать.
- Это не инвестиционная рекомендация и не реальная кредитная оценка.

Страница-введение создана в формате объяснения лаборатории (ai-lab-explainer-plain 1.6), где её ведут члены лаборатории: доктор, ассистент Хару, АбаБот и исследователь-дрозофила.

---

Текст · Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · M-Robo Co., Ltd.

---

<a id="vi"></a>

# mrobo_legacy_01_kisa — Ba API fintech KISA

Ba API mà M-Robo Co., Ltd. đã phát triển trong dự án hỗ trợ phát triển API Fintech của Korea Internet & Security Agency (KISA) vào **các năm 2017, 2019 và 2021**,
**được tái hiện dựa trên mã nguồn đã tạo ra lúc đó**. Cả ba thư mục đều có máy chủ API chạy thực tế, kiểm thử và trang giới thiệu.

Trang giới thiệu: https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html

| Thư mục | Dịch vụ | Điểm chính | Giới thiệu |
|---|---|---|---|
| [`KISA_API_2017`](KISA_API_2017/) | API Trợ lý đầu tư Money-Robo | Công bố·giá → tự động viết bài tin chứng khoán (robot báo chí) | [Mở](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2017/) |
| [`KISA_API_2019`](KISA_API_2019/) | API dữ liệu Token tiền mã hóa | Giá theo giờ của 9 coin, biến động·tập trung nắm giữ (HHI), bot tin tức Telegram | [Mở](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2019/) |
| [`KISA_API_2021`](KISA_API_2021/) | API phân tích tín dụng IT's Me | Dữ liệu sinh hoạt điểm danh·chấm công, đối chiếu chéo Open Banking, sổ phân tán chuỗi băm, điểm chuyên cần | [Mở](https://adminmrobo.github.io/mrobo_legacy_01_kisa/KISA_API_2021/) |

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 phía dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_01_kisa/index.vi.html) |
<!-- /i18n:langtable -->

## Chạy ngay

Python 3.9 trở lên, không cần cài thêm (chỉ dùng thư viện chuẩn).

```bash
cd KISA_API_2017 && python -m moneyrobo serve --port 8017   # X-API-Key: demo-key-2017
cd KISA_API_2019 && python -m tokenapi  serve --port 8019   # X-API-Key: demo-key-2019
cd KISA_API_2021 && python -m itsme     serve --port 8021   # X-API-Key: demo-key-2021
```

Chạy kiểm thử trong từng thư mục bằng `python -m unittest discover -s tests` (GitHub Actions cũng chạy mỗi lần push).
`python -m <패키지> build-static`은 소개 페이지가 읽는 정적 API 사본(`api/v1/`)을 다시 만듭니다.

## Dữ liệu và quyền riêng tư

- Toàn bộ dữ liệu trong kho lưu trữ đều là **ví dụ**. Năm 2017 là doanh nghiệp giả định có `(giả định)` ở cuối tên, năm 2019 là giá thị trường mô phỏng, năm 2021 là học sinh giả định.
- Phần kết nối dữ liệu thật được tách thành mô-đun tùy chọn: OpenDART (`DART_API_KEY`), giá công khai của Upbit, bot Telegram (`TELEGRAM_BOT_TOKEN`).
- Không đưa vào tên, liên hệ, thông tin doanh nghiệp của người phụ trách, tỷ lệ tham gia, chi phí nhân công hay chi tiết giải ngân ngân sách của báo cáo và đề xuất gốc. Trang giới thiệu chỉ đưa lên lịch trình và kết quả có thể công khai.
- Đây không phải lời khuyên đầu tư hay đánh giá tín dụng thực tế.

Trang giới thiệu được làm theo hình thức giải thích phòng thí nghiệm (ai-lab-explainer-plain 1.6), do các thành viên của phòng thí nghiệm (Tiến sĩ, trợ lý Haru, AbaBot, Nhà nghiên cứu Ruồi giấm) dẫn dắt.

---

Written by Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · (Ltd.) M-Robo
