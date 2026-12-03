"""로봇저널리즘 기사 작성기.

공시 이벤트(Main DB의 본문)와 시세(Search DB의 메타데이터)를 받아
제목·리드·본문 문단·시세 문단으로 된 증권 기사를 만든다.
당시 'Writing' 프로시저의 템플릿 방식을 그대로 따른다.
"""


def eok(million):
    """백만 원 단위 금액 → '412억원' 꼴 (1억 미만은 '만원')."""
    v = million / 100.0
    if abs(v) >= 1:
        return f"{v:,.0f}억원"
    return f"{million * 100:,.0f}만원"


def pct(now, prev):
    if prev == 0:
        return None
    return (now - prev) / abs(prev) * 100.0


def josa(word, a, b):
    """받침 여부에 따라 조사 선택 (은/는, 이/가, 을/를)."""
    ch = word.replace("(가상)", "")[-1]
    if "가" <= ch <= "힣":
        return a if (ord(ch) - 0xAC00) % 28 else b
    return b


def net_word(now, prev, tone):
    a = f"순이익 {eok(now)}" if now >= 0 else f"순손실 {eok(-now)}"
    b = f"순이익 {eok(prev)}" if prev >= 0 else f"순손실 {eok(-prev)}"
    return f"{a}을 냈다. 전년 동기({b})와 비교하면 실적이 {'개선됐' if tone == '개선' else '부진했'}다."


def _earnings(c, b):
    name = c["name"]
    r, o = pct(b["revenue"], b["revenue_prev"]), pct(b["op_profit"], b["op_profit_prev"])
    if b["op_profit"] < 0 <= b["op_profit_prev"]:
        head = f"{name}, {b['period']} 영업손실 {eok(-b['op_profit'])}… 적자 전환"
        tone = "부진"
    elif b["op_profit"] >= 0 > b["op_profit_prev"]:
        head = f"{name}, {b['period']} 영업이익 {eok(b['op_profit'])}… 흑자 전환"
        tone = "개선"
    else:
        word = "늘어" if o >= 0 else "줄어"
        head = f"{name}, {b['period']} 영업이익 {abs(o):.1f}% {word}… {eok(b['op_profit'])}"
        tone = "개선" if o >= 0 else "부진"
    lead = (f"{name}{josa(name, '은', '는')} {b['period']} 연결 기준 매출 {eok(b['revenue'])}, "
            f"영업{'이익' if b['op_profit'] >= 0 else '손실'} {eok(abs(b['op_profit']))}을 기록했다고 공시했다.")
    body = [f"매출은 지난해 같은 기간({eok(b['revenue_prev'])})보다 {abs(r):.1f}% {'늘었' if r >= 0 else '줄었'}다.",
            net_word(b["net_profit"], b["net_profit_prev"], tone)]
    return head, lead, body


def _supply(c, b):
    ratio = b["amount"] / b["revenue_last_year"] * 100
    head = f"{c['name']}, {eok(b['amount'])} 규모 {b['item']} 공급계약… 매출 대비 {ratio:.1f}%"
    lead = (f"{c['name']}{josa(c['name'], '이', '가')} {b['counterparty']}와 {eok(b['amount'])} 규모의 "
            f"{b['item']} 공급계약을 맺었다고 공시했다.")
    body = [f"계약 금액은 최근 매출액({eok(b['revenue_last_year'])})의 {ratio:.1f}%에 해당한다.",
            f"계약 기간은 {b['start']}부터 {b['end']}까지다."]
    return head, lead, body


def _buyback(c, b):
    head = f"{c['name']}, {eok(b['amount'])} 규모 자사주 {b['shares']:,}주 매입 결정"
    lead = f"{c['name']}{josa(c['name'], '이', '가')} {b['purpose']}를 위해 자기주식 {b['shares']:,}주를 사들이기로 했다고 공시했다."
    body = [f"취득 예정 금액은 {eok(b['amount'])}이며, 취득 기간은 {b['start']}부터 {b['end']}까지다."]
    return head, lead, body


def _rights(c, b):
    head = f"{c['name']}, {eok(b['amount'])} 유상증자 결정… 신주 {b['new_shares']:,}주"
    lead = (f"{c['name']}{josa(c['name'], '이', '가')} {b['use']} 마련을 위해 {eok(b['amount'])} 규모의 "
            f"유상증자를 결정했다고 공시했다.")
    body = [f"신주 {b['new_shares']:,}주를 주당 {b['price']:,}원에 발행하며, 방식은 {b['method']}이다."]
    return head, lead, body


def _holder(c, b):
    head = f"{c['name']}, 최대주주 변경… 지분 {b['stake_after']:.1f}% 확보"
    lead = f"{c['name']}{josa(c['name'], '은', '는')} 최대주주가 {b['before']}에서 {b['after']}로 바뀌었다고 공시했다."
    body = [f"변경 사유는 {b['reason']}이며, 새 최대주주의 지분율은 {b['stake_after']:.1f}%다."]
    return head, lead, body


TEMPLATES = {"EARNINGS": _earnings, "SUPPLY_CONTRACT": _supply, "BUYBACK": _buyback,
             "RIGHTS_OFFERING": _rights, "MAJOR_HOLDER": _holder}


def price_paragraph(company, prices, date):
    """공시 당일 주가 반응 문단 (시세 DB에서)."""
    idx = next((i for i, p in enumerate(prices) if p["date"] == date), None)
    if idx is None or idx == 0:
        return None
    today, prev = prices[idx], prices[idx - 1]
    ch = pct(today["close"], prev["close"])
    vol_avg = sum(p["volume"] for p in prices[max(0, idx - 5):idx]) / max(1, min(5, idx))
    move = "올랐" if ch > 0 else ("내렸" if ch < 0 else "변동 없이 마감했")
    s = f"이날 {company['name']} 주가는 전날보다 {abs(ch):.2f}% {move}다(종가 {today['close']:,}원)."
    if vol_avg and today["volume"] > vol_avg * 2:
        s += f" 거래량은 {today['volume']:,}주로 최근 5거래일 평균의 {today['volume'] / vol_avg:.1f}배였다."
    return s


def write_article(company, disclosure, prices):
    head, lead, body = TEMPLATES[disclosure["type"]](company, disclosure["body"])
    pp = price_paragraph(company, prices, disclosure["date"])
    paragraphs = [lead] + body + ([pp] if pp else [])
    return {
        "headline": head,
        "lead": lead,
        "paragraphs": paragraphs,
        "text": "\n\n".join(paragraphs),
        "byline": "Money-Robo 로봇기자",
        "notice": "이 기사는 공시·시세 데이터로 자동 작성되었습니다. 예시 데이터(가상 기업)입니다.",
    }
