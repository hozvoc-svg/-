"""The Quiet Money, episode 3 ("How the rich borrow against stock, and when it blows up"): new scenes on top of
finance_scenes2 (which already includes every episode-1 and episode-2 scene)."""
from finance_scenes2 import *          # noqa: F401,F403
from finance_scenes2 import SCENES as _BASE


def gauge(c, x, y, r, frac, limit, a=1.0):
    """Half-circle loan-to-value gauge, 0..100%, with a red limit mark."""
    c.set_line_width(34)
    rgba(c, (1, 1, 1), 0.10 * a); c.arc(x, y, r, math.pi, 2 * math.pi); c.stroke()
    col = GREEN if frac < limit * 0.8 else (GOLD if frac < limit else RED)
    rgba(c, col, a); c.arc(x, y, r, math.pi, math.pi + math.pi * min(frac, 1)); c.stroke()
    la = math.pi + math.pi * limit
    line(c, x + (r - 40) * math.cos(la), y + (r - 40) * math.sin(la), x + (r + 40) * math.cos(la), y + (r + 40) * math.sin(la), 8, RED, a)
    big(c, f"{frac * 100:.0f}%", x, y - 30, 110, col, a)
    small(c, "LOAN-TO-VALUE", x, y + 40, 32, DIM, a, bold=True)


def sc_title3(c, t, d, T, a):
    bg(c, T)
    s = pop(t, 0.2, 0.45)
    scaled(c, W / 2, 400, s, lambda: big(c, "BORROW, DON'T SELL", W / 2, 420, 140, WHITE, glow_a=0.25))
    s2 = pop(t, 1.0, 0.45)
    scaled(c, W / 2, 590, s2, lambda: big(c, "...UNTIL IT BLOWS UP", W / 2, 610, 110, RED, glow_a=0.35))
    small(c, "HOW THE RICH BORROW AGAINST STOCK, AND THE RISK NOBODY MENTIONS", W / 2, 750, 38, DIM, ap(t, 1.8), bold=True)
    rich(c, 1560, 980, 1.3, T=T, a=ap(t, 1.2), head_hold=1.0 if t > 2.5 else 0.0)


def sc_ltv(c, t, d, T, a):
    bg(c, T)
    big(c, "HOW MUCH WILL THE BANK LEND?", W / 2, 150, 62, WHITE, ap(t, 0.1))
    frac = 0.5 * ap(t, 0.8, 2.0)
    gauge(c, 620, 720, 330, frac, 0.7, ap(t, 0.3))
    p = ap(t, d * 0.35)
    card(c, 1100, 280, 660, 170, p, border=GREEN)
    small(c, "Portfolio", 1140, 345, 32, DIM, p, align="left")
    big(c, "$1,000,000", 1720, 350, 56, WHITE, p, align="right")
    small(c, "Loan", 1140, 410, 32, DIM, p, align="left")
    big(c, f"${int(500000 * ap(t, 0.8, 2.0)):,}", 1720, 415, 56, GOLD, p, align="right")
    q = ap(t, d * 0.6)
    card(c, 1100, 500, 660, 230, q, border=RED)
    small(c, "Typical limits", 1430, 560, 32, DIM, q, bold=True)
    small(c, "Diversified portfolio: often 50–70%", 1430, 620, 34, WHITE, q)
    small(c, "One single stock: usually much less", 1430, 675, 34, WHITE, q)
    small(c, "Red line = where the margin call starts", 620, 820, 30, RED, ap(t, d * 0.7), bold=True)


def sc_drop(c, t, d, T, a):
    bg(c, T)
    big(c, "WHAT A 30% DROP DOES", W / 2, 150, 62, WHITE, ap(t, 0.1))
    u = ap(t, 1.0, d * 0.55)
    port = 1_000_000 * (1 - 0.3 * u)
    frac = 500_000 / port
    gauge(c, 620, 760, 330, frac, 0.7, 1)
    p = ap(t, 0.4)
    card(c, 1100, 300, 660, 170, p, border=GREEN if frac < 0.7 else RED)
    small(c, "Portfolio", 1140, 365, 32, DIM, p, align="left")
    big(c, f"${int(port):,}", 1720, 370, 56, WHITE if frac < 0.7 else RED, p, align="right")
    small(c, "Loan (unchanged)", 1140, 430, 32, DIM, p, align="left")
    big(c, "$500,000", 1720, 435, 56, GOLD, p, align="right")
    if frac >= 0.7:
        fl = 0.75 + 0.25 * (math.sin(T * 10) > 0)
        card(c, 1100, 540, 660, 240, fl, border=RED)
        big(c, "MARGIN CALL", 1430, 640, 72, RED, fl, glow_a=0.3)
        small(c, "add cash · add shares · or they sell", 1430, 720, 34, WHITE, fl)


def sc_crashes(c, t, d, T, a):
    bg(c, T)
    big(c, "BIG DROPS ARE NOT RARE", W / 2, 150, 62, WHITE, ap(t, 0.1))
    small(c, "S&P 500, peak to bottom", W / 2, 215, 34, DIM, ap(t, 0.3))
    rows = (("2007–2009", 57), ("2020", 34), ("2022", 25))
    for k, (yr, v) in enumerate(rows):
        x = 560 + k * 400
        q = ap(t, 0.6 + k * 0.6, 1.0)
        h = 560 * v / 57 * q
        glow(c, x, 300 + h, 200, RED, 0.2 * q)
        rgba(c, RED, 0.9); rrect(c, x - 110, 290, 220, max(h, 1), 14); c.fill()
        if q > 0.05:
            big(c, f"−{v * q:.0f}%", x, 290 + h + 80, 80, RED, q)
        small(c, yr, x, 270, 38, WHITE, ap(t, 0.6 + k * 0.6), bold=True)
    line(c, 300, 290, 1620, 290, 3, (1, 1, 1), 0.3)
    source(c, "Approximate declines of the S&P 500 index", ap(t, 1))


def sc_forced(c, t, d, T, a):
    bg(c, T)
    big(c, "IF YOU CAN'T PAY...", W / 2, 150, 62, WHITE, ap(t, 0.1))
    bank(c, 1500, 900, 1.2)
    rich(c, 380, 900, 1.4, T=T, head_hold=1.0)
    u = ap(t, d * 0.3, 1.6)
    for k in range(4):
        share_cert(c, 1300 - 500 * u + k * 30, 640 - k * 20 + 160 * u, 180, 1 - 0.6 * u, rot=0.1 * k)
    q = ap(t, d * 0.45)
    card(c, 560, 300, 800, 220, q, border=RED)
    big(c, "SOLD AT THE BOTTOM", W / 2, 400, 64, RED, q)
    small(c, "often without asking first", W / 2, 465, 36, WHITE, q)
    stamp(c, "+ CAPITAL GAINS TAX", W / 2, 640, 56, GOLD, (t - d * 0.7) / 0.5)


def sc_story_mcc(c, t, d, T, a):
    bg(c, T)
    small(c, "OCTOBER 2008", W / 2, 150, 44, GOLD, ap(t, 0.1), bold=True)
    big(c, "THE CEO WHO HAD TO SELL", W / 2, 240, 66, WHITE, ap(t, 0.3))
    p = ap(t, 0.8)
    card(c, 240, 330, 1440, 520, p, border=RED)
    rich(c, 480, 780, 1.4, T=T, a=p, head_hold=1.0 if t > d * 0.5 else 0.0)
    small(c, "Aubrey McClendon", 1180, 420, 46, WHITE, p, bold=True)
    small(c, "co-founder & CEO, Chesapeake Energy", 1180, 475, 34, DIM, p)
    q = ap(t, d * 0.35)
    big(c, "31.5M", 1180, 620, 110, RED, q, glow_a=0.3)
    small(c, "shares sold in days to meet margin calls", 1180, 690, 36, WHITE, q)
    small(c, "nearly his entire stake", 1180, 745, 34, GOLD, ap(t, d * 0.55), bold=True)
    source(c, "Chesapeake Energy press release and SEC filings, October 2008", ap(t, 1))


def sc_archegos(c, t, d, T, a):
    bg(c, T)
    small(c, "MARCH 2021", W / 2, 150, 44, GOLD, ap(t, 0.1), bold=True)
    big(c, "ARCHEGOS", W / 2, 260, 110, WHITE, ap(t, 0.3), glow_a=0.2)
    small(c, "a family office making huge bets with borrowed money", W / 2, 330, 36, DIM, ap(t, 0.5))
    stats = (("~$20B", "of stock dumped in days", RED, 0.25), ("$5.5B", "lost by Credit Suisse alone", GOLD, 0.5),
             ("$10B+", "lost by the banks in total", (0.9, 0.4, 0.7), 0.7))
    for k, (v, lab, colr, f0) in enumerate(stats):
        x = 430 + k * 530
        q = pop(t, d * f0)
        scaled(c, x, 600, q, lambda v=v, lab=lab, colr=colr, x=x: (
            card(c, x - 230, 430, 460, 330, 1, border=colr), big(c, v, x, 610, 100, colr), small(c, lab, x, 690, 32, WHITE)))
    source(c, "Credit Suisse report on Archegos (July 2021) and public reporting", ap(t, 1))


def sc_rates(c, t, d, T, a):
    bg(c, T)
    big(c, "BORROWING GOT EXPENSIVE", W / 2, 150, 62, WHITE, ap(t, 0.1))
    x0, x1, base = 300, 1620, 860
    pts = [(2015, 0.25), (2016, 0.5), (2017, 1.25), (2018, 2.4), (2019, 1.75), (2020, 0.1), (2021, 0.1),
           (2022, 4.4), (2023, 5.4), (2024, 4.4), (2025, 3.7)]
    p = ap(t, 0.5, d * 0.6)
    m = max(2, int(len(pts) * p) + 1)
    c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); rgba(c, GOLD)
    for k, (yr, v) in enumerate(pts[:m]):
        x = x0 + (x1 - x0) * k / (len(pts) - 1)
        y = base - v / 5.5 * 520
        (c.move_to if k == 0 else c.line_to)(x, y)
    c.stroke()
    for k, (yr, v) in enumerate(pts):
        if k % 2 == 0 or yr == 2023:
            x = x0 + (x1 - x0) * k / (len(pts) - 1)
            small(c, str(yr), x, base + 50, 28, DIM, ap(t, 0.4))
    line(c, x0, base, x1, base, 3, (1, 1, 1), 0.3)
    q = ap(t, d * 0.65)
    card(c, 260, 230, 720, 120, q, border=GOLD)
    small(c, "US Fed rate: near 0% → over 5% in under two years", 620, 300, 32, WHITE, q, bold=True)
    source(c, "Federal funds target rate, approximate year-end levels", ap(t, 1))


def sc_safe_vs_risky(c, t, d, T, a):
    bg(c, T)
    big(c, "WHY BILLIONAIRES USUALLY SURVIVE", W / 2, 150, 60, WHITE, ap(t, 0.1))
    for k, (lab, frac, colr, x, t0) in enumerate((("BILLIONAIRE", 0.03, GREEN, 560, 0.5), ("REGULAR INVESTOR", 0.6, RED, 1360, d * 0.45))):
        p = ap(t, t0)
        card(c, x - 340, 260, 680, 640, p, border=colr)
        small(c, lab, x, 330, 40, colr, p, bold=True)
        gauge(c, x, 680, 230, frac * ap(t, t0, 1.5), 0.7, p)
        small(c, "borrows a tiny slice" if k == 0 else "borrows close to the limit", x, 790, 34, WHITE, p)
        small(c, "+ cash, + many assets" if k == 0 else "+ one stock, no cushion", x, 845, 32, DIM, p)


def sc_takeaways3(c, t, d, T, a):
    bg(c, T)
    items = ["A loan isn't income, but it isn't free money",
             "Keep the loan small: far from the limit",
             "Never borrow against just one stock",
             "Keep cash for when markets fall"]
    n = a.get("n", 3)
    big(c, "IF YOU EVER BORROW AGAINST INVESTMENTS", W / 2, 170, 54, WHITE)
    for k, s in enumerate(items[:n + 1]):
        p = ap(t, 0.3) if k == n else 1.0
        y = 300 + k * 150
        hi = k == n
        c.save(); c.translate(-60 * (1 - p), 0)
        card(c, 300, y - 10, 1320, 115, p, border=GOLD if hi else None)
        rgba(c, GOLD if hi else DIM, p); c.arc(380, y + 47, 34, 0, 2 * math.pi); c.fill()
        big(c, str(k + 1), 380, y + 64, 44, BG1, p)
        big(c, s, 450, y + 66, 48 if hi else 42, WHITE if hi else DIM, p, align="left",
            family="Inter Display Black" if hi else "Inter")
        c.restore()
    joe(c, 1760, 960, 1.1, T=T, wave=T * 4 if n == 0 else None)
    chapter_tag(c, t, a.get("chap"))


def thumbnail3(c):
    bg(c, 3.0)
    glow(c, 1400, 560, 700, RED, 0.25)
    gauge(c, 1420, 760, 300, 0.92, 0.7, 1)
    rich(c, 1750, 1040, 1.4, head_hold=1.0)
    vignette(c)
    big(c, "BORROWED", 100, 330, 170, WHITE, align="left", outline=0.07)
    big(c, "BILLIONS.", 100, 510, 170, GOLD, align="left", outline=0.07, glow_a=0.3)
    rgba(c, RED); rrect(c, 90, 580, 820, 150, 22); c.fill()
    big(c, "THEN THIS", 500, 690, 120, WHITE)


SCENES = dict(_BASE)
SCENES.update({k[3:]: v for k, v in globals().items() if k.startswith("sc_") and k[3:] not in _BASE})
