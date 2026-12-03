"""암호화폐 뉴스봇: 한 시간에 한 번 시황 기사를 만들어 텔레그램 채널로 보낸다.

당시 수요처 언론사의 요청으로 텔레그램 봇 형태로 만들었고(하루 24회, 시간당 1회),
2019-12-01에 서비스를 시작했다.
"""
import json
import os
import urllib.parse
import urllib.request

from .data import COINS
from .indicators import volatility


def won(v):
    if v >= 100_000_000:
        return f"{v / 100_000_000:,.2f}억원"
    if v >= 10_000:
        return f"{v / 10_000:,.1f}만원"
    return f"{v:,.2f}원" if v < 100 else f"{v:,.0f}원"


def josa(word, a, b):
    ch = word[-1]
    if "가" <= ch <= "힣":
        return a if (ord(ch) - 0xAC00) % 28 else b
    return b


def hourly_article(series, at_index=-1):
    """series: {symbol: ohlcv 목록}. at_index 시점(기본 마지막 시간)의 시황 기사."""
    moves = []
    for c in COINS:
        rows = series[c["symbol"]]
        i = at_index % len(rows)
        now, prev = rows[i], rows[i - 1] if i else rows[i]
        day_ago = rows[max(0, i - 24)]
        ch1 = (now["close"] - prev["close"]) / prev["close"] * 100
        ch24 = (now["close"] - day_ago["close"]) / day_ago["close"] * 100
        vol = volatility([r["close"] for r in rows[max(0, i - 24):i + 1]])
        moves.append({"symbol": c["symbol"], "name": c["name"], "close": now["close"], "ch1": round(ch1, 2),
                      "ch24": round(ch24, 2), "vol_annual_pct": vol["annualized_pct"]})
    t = series[COINS[0]["symbol"]][at_index % len(series[COINS[0]["symbol"]])]["time"]
    btc = moves[0]
    up = sorted(moves, key=lambda m: -m["ch1"])
    word = "올라" if btc["ch1"] > 0 else ("내려" if btc["ch1"] < 0 else "제자리")
    head = f"비트코인 1시간 새 {abs(btc['ch1']):.2f}% {word}… {won(btc['close'])}" if word != "제자리" else \
        f"비트코인 1시간째 보합… {won(btc['close'])}"
    lines = [f"{t[:13].replace('T', ' ')}시 기준 비트코인(BTC)은 {won(btc['close'])}에 거래되고 있다. "
             f"한 시간 전보다 {btc['ch1']:+.2f}%, 하루 전보다 {btc['ch24']:+.2f}% 움직였다.",
             f"9개 주요 코인 가운데 상승률 1위는 {up[0]['name']}({up[0]['ch1']:+.2f}%), "
             f"가장 많이 내린 코인은 {up[-1]['name']}({up[-1]['ch1']:+.2f}%)이다."]
    hot = [m for m in moves if abs(m["ch1"]) >= 2]
    if hot:
        lines.append("1시간 새 2% 넘게 움직인 코인: " + ", ".join(f"{m['name']} {m['ch1']:+.2f}%" for m in hot) + ".")
    calm = min(moves, key=lambda m: m["vol_annual_pct"])
    lines.append(f"최근 24시간 변동성이 가장 낮은 코인은 {calm['name']}{josa(calm['name'], '으로', '로')} "
                 f"연율 {calm['vol_annual_pct']:.1f}% 수준이다.")
    return {"time": t, "headline": head, "paragraphs": lines, "text": "\n".join(lines), "table": moves,
            "byline": "Money-Robo 코인봇", "notice": "자동 작성 기사 · 시뮬레이션 시세(예시)이며 투자 권유가 아닙니다."}


def telegram_text(article):
    return f"*{article['headline']}*\n\n{article['text']}\n\n_{article['notice']}_"


def send_telegram(article, token=None, chat_id=None):
    """환경변수 TELEGRAM_BOT_TOKEN·TELEGRAM_CHAT_ID가 있으면 실제로 보낸다. 없으면 보낼 내용만 돌려준다."""
    token = token or os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = chat_id or os.environ.get("TELEGRAM_CHAT_ID")
    text = telegram_text(article)
    if not (token and chat_id):
        return {"sent": False, "reason": "TELEGRAM_BOT_TOKEN/TELEGRAM_CHAT_ID 없음 (미리보기만)", "text": text}
    body = urllib.parse.urlencode({"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}).encode()
    with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", body, timeout=20) as r:
        return {"sent": True, "response": json.load(r)}
