"""The Quiet Money, episode 2 ("Why your tax rate is higher than a billionaire's"): new scenes on top of
finance_scenes (same look, characters and helpers)."""
from finance_scenes import *          # noqa: F401,F403  (bg, big, small, card, joe, rich, ... and all episode-1 scenes)
from finance_scenes import SCENES as _BASE

ORANGE = (1.0, 0.55, 0.3)


def bar(c, x, base, w, h, col, a=1.0):
    glow(c, x, base - h, 200, col, 0.22 * a)
    rgba(c, col, a); rrect(c, x - w / 2, base - h, w, max(h, 1), 14); c.fill()


def sc_title2(c, t, d, T, a):
    bg(c, T)
    s = pop(t, 0.2, 0.45)
    scaled(c, W / 2, 420, s, lambda: big(c, "YOUR TAX RATE", W / 2, 440, 150, WHITE, glow_a=0.25))
    s2 = pop(t, 0.9, 0.45)
    scaled(c, W / 2, 600, s2, lambda: big(c, "vs. A BILLIONAIRE'S", W / 2, 620, 120, GOLD, glow_a=0.35))
    small(c, "WHY THE RICH PAY A LOWER RATE, AND WHAT YOU CAN DO", W / 2, 760, 42, DIM, ap(t, 1.8), bold=True)
    joe(c, 360, 980, 1.3, T=T, a=ap(t, 1.2))
    rich(c, 1560, 980, 1.3, T=T, a=ap(t, 1.4), arms=(0.5, -2.3))


def sc_buffett(c, t, d, T, a):
    bg(c, T)
    p = ap(t, 0.2)
    card(c, 200, 150, 1520, 300, p, border=GOLD)
    big(c, "“My secretary pays a higher", W / 2, 270, 70, WHITE, p)
    big(c, "tax rate than I do.”", W / 2, 360, 70, WHITE, p)
    small(c, "Warren Buffett, 2011 (New York Times, “Stop Coddling the Super-Rich”)", W / 2, 420, 30, DIM, p)
    base = 960
    for lab, val, colr, x, t0 in (("Buffett", 17.4, GOLD, 760, 1.5), ("His office staff (avg.)", 36.0, BLUE, 1160, 2.3)):
        q = ap(t, t0, 1.2)
        h = 400 * val / 36 * q
        bar(c, x, base, 220, h, colr, q)
        if q > 0.05:
            big(c, f"{val * q:.1f}%", x, base - h - 25, 70, colr, q)
        small(c, lab, x, base + 50, 34, WHITE, ap(t, t0), bold=True)
    source(c, "Federal taxes as a share of taxable income, as Buffett described for 2010", ap(t, 1))


def sc_ladder(c, t, d, T, a):
    bg(c, T)
    big(c, "TWO DIFFERENT TAX LADDERS", W / 2, 150, 64, WHITE, ap(t, 0.1))
    base = 900
    wages = [10, 12, 22, 24, 32, 35, 37]
    gains = [0, 15, 20]
    small(c, "WAGES & SALARY", 560, 250, 42, BLUE, ap(t, 0.3), bold=True)
    small(c, "LONG-TERM INVESTMENT GAINS", 1400, 250, 42, GOLD, ap(t, d * 0.45), bold=True)
    for k, r in enumerate(wages):
        q = ap(t, 0.5 + k * 0.25)
        x = 260 + k * 100
        h = 560 * r / 37 * q
        rgba(c, BLUE, 0.35 + 0.09 * k); rrect(c, x - 42, base - h, 84, max(h, 1), 8); c.fill()
        if q > 0.2:
            small(c, f"{r}%", x, base - h - 18, 30, WHITE, q, bold=True)
    for k, r in enumerate(gains):
        q = ap(t, d * 0.5 + k * 0.35)
        x = 1230 + k * 170
        h = max(560 * r / 37 * q, 10 * q)
        rgba(c, GOLD, 0.45 + 0.2 * k); rrect(c, x - 60, base - h, 120, h, 8); c.fill()
        if q > 0.2:
            big(c, f"{r}%", x, base - h - 22, 54, GOLD, q)
    line(c, 160, base, 1760, base, 3, (1, 1, 1), 0.3)
    small(c, "+ 3.8% investment tax at high incomes", 1400, 980, 30, DIM, ap(t, d * 0.75))
    small(c, "Top rate 37%", 560, 980, 30, DIM, ap(t, 2))
    source(c, "US federal rates, 2025", ap(t, 1))


def sc_same100k(c, t, d, T, a):
    bg(c, T)
    big(c, "THE SAME $100,000", W / 2, 150, 72, WHITE, ap(t, 0.1))
    base = 880
    cols = (("Earned as SALARY", 21264, BLUE, 640, 0.6, "≈ 21%"), ("Earned as INVESTMENT GAINS", 5498, GOLD, 1280, d * 0.45, "≈ 5.5%"))
    for lab, tax, colr, x, t0, pct in cols:
        q = ap(t, t0, 1.3)
        h = 520 * tax / 21264 * q
        bar(c, x, base, 260, h, colr, q)
        if q > 0.05:
            big(c, f"${int(tax * q):,}", x, base - h - 30, 76, colr, q)
        small(c, lab, x, base + 55, 38, WHITE, ap(t, t0), bold=True)
        small(c, f"total federal tax · {pct}", x, base + 100, 30, DIM, ap(t, t0 + 1.2))
    joe(c, 250, base, 1.2, T=T, a=ap(t, 0.5), head_hold=1.0 if t > d * 0.7 else 0.0)
    rich(c, 1680, base, 1.2, T=T, a=ap(t, d * 0.45), arms=(0.5, -2.3))
    source(c, "Rough example: single filer, 2025 brackets, standard deduction, income tax + payroll tax", ap(t, 1))


def sc_payroll(c, t, d, T, a):
    bg(c, T)
    big(c, "THE TAX MOST PEOPLE FORGET", W / 2, 150, 64, WHITE, ap(t, 0.1))
    parts = [("Social Security", 6.2, (0.9, 0.4, 0.7)), ("Medicare", 1.45, (0.7, 0.5, 1.0))]
    x0, y0, wbar = 260, 380, 1400
    card(c, x0 - 30, y0 - 40, wbar + 60, 220, ap(t, 0.3))
    small(c, "YOUR PAYCHECK", x0, y0 - 5, 34, DIM, ap(t, 0.3), align="left", bold=True)
    rgba(c, GREEN, 0.85 * ap(t, 0.3)); rrect(c, x0, y0 + 20, wbar, 90, 14); c.fill()
    x = x0 + wbar
    for k, (lab, pct, colr) in enumerate(parts):
        q = ap(t, 1.0 + k * 0.8)
        w = wbar * pct / 100 * 4 * q
        x -= w
        rgba(c, colr); rrect(c, x, y0 + 20, w, 90, 10); c.fill()
        small(c, f"{lab} {pct}%", x + w / 2, y0 + 165 + k * 40, 30, colr, q, bold=True)
    scaled(c, W / 2, 720, pop(t, d * 0.4), lambda: big(c, "7.65%", W / 2, 760, 190, (0.9, 0.4, 0.7), glow_a=0.3))
    small(c, "taken from wages before income tax even starts", W / 2, 840, 38, WHITE, ap(t, d * 0.45))
    small(c, "Investment gains pay none of it.", W / 2, 920, 44, GOLD, ap(t, d * 0.65), bold=True)


def sc_sscap(c, t, d, T, a):
    bg(c, T)
    big(c, "THE SOCIAL SECURITY CAP", W / 2, 150, 64, WHITE, ap(t, 0.1))
    cap_x = 560
    small(c, "6.2% only applies up to ≈ $176,100 of wages (2025)", W / 2, 230, 36, DIM, ap(t, 0.4))
    rows = (("Nurse · $80,000", 80_000, BLUE, 0.6), ("Manager · $176,100", 176_100, GREEN, 1.2), ("CEO · $10,000,000", 10_000_000, GOLD, 1.8))
    for k, (lab, inc, colr, t0) in enumerate(rows):
        y = 360 + k * 190
        q = ap(t, t0, 1.0)
        full = 1350 if inc > 176_100 else 1350 * inc / 10_000_000 * 40
        full = min(full, 1350)
        taxed = min(full, cap_x - 220)
        if inc <= 176_100:
            taxed = full
        rgba(c, colr, 0.25); rrect(c, 220, y, full * q, 70, 12); c.fill()
        rgba(c, colr); rrect(c, 220, y, taxed * q, 70, 12); c.fill()
        small(c, lab, 220, y - 15, 32, WHITE, q, align="left", bold=True)
        share = 100.0 if inc <= 176_100 else 176_100 / inc * 100
        big(c, f"{share:.0f}%" if share >= 10 else f"{share:.1f}%", 1690, y + 55, 54, colr, q, align="right")
    line(c, cap_x, 320, cap_x, 960, 4, RED, ap(t, 0.5))
    small(c, "CAP", cap_x, 990, 32, RED, ap(t, 0.5), bold=True)
    small(c, "share of income that pays Social Security tax", 1690, 320, 26, DIM, ap(t, 1), align="right")


def sc_carried(c, t, d, T, a):
    bg(c, T)
    big(c, "THE CARRIED INTEREST LOOPHOLE", W / 2, 150, 62, WHITE, ap(t, 0.1))
    rich(c, 360, 900, 1.5, T=T, arms=(0.5, -2.3))
    small(c, "FUND MANAGER", 360, 980, 34, GOLD, 1, bold=True)
    p = ap(t, 0.8)
    card(c, 700, 300, 520, 420, p, border=GOLD)
    big(c, "20%", 960, 470, 150, GOLD, p, glow_a=0.3)
    small(c, "of the fund's profits", 960, 540, 36, WHITE, p)
    small(c, "= their pay for managing it", 960, 600, 32, DIM, p)
    arrow(c, 1240, 510, 1380, 510, ap(t, d * 0.35), WHITE, 6)
    q = ap(t, d * 0.4)
    card(c, 1400, 300, 400, 200, q, border=RED)
    small(c, "Taxed like a salary?", 1600, 370, 32, WHITE, q)
    big(c, "37%", 1600, 460, 80, RED, q)
    q2 = ap(t, d * 0.6)
    card(c, 1400, 520, 400, 200, q2, border=GREEN)
    small(c, "Taxed as investment gains", 1600, 590, 32, WHITE, q2)
    big(c, "20%", 1600, 680, 80, GREEN, q2)
    stamp(c, "LEGAL", 1600, 860, 70, GREEN, (t - d * 0.75) / 0.5)


def sc_four_hundred(c, t, d, T, a):
    bg(c, T)
    big(c, "THE 400 RICHEST FAMILIES", W / 2, 150, 66, WHITE, ap(t, 0.1))
    small(c, "Average federal income tax rate, counting the growth of their wealth", W / 2, 215, 34, DIM, ap(t, 0.3))
    base = 900
    for lab, val, colr, x, t0 in (("Typical household", 13.0, BLUE, 700, 0.6), ("400 richest families", 8.2, GOLD, 1220, 1.4)):
        q = ap(t, t0 + d * 0.3, 1.2)
        h = 520 * val / 13 * q
        bar(c, x, base, 240, h, colr, q)
        if q > 0.05:
            big(c, f"{val * q:.1f}%" if val != 13.0 else f"~{val * q:.0f}%", x, base - h - 30, 90, colr, q)
        small(c, lab, x, base + 60, 40, WHITE, ap(t, t0), bold=True)
    source(c, "White House Council of Economic Advisers study (2021), years 2010–2018", ap(t, 1))


def sc_dividends(c, t, d, T, a):
    bg(c, T)
    big(c, "EVEN THE DIVIDENDS", W / 2, 150, 70, WHITE, ap(t, 0.1))
    for k in range(5):
        p = ap(t, 0.5 + k * 0.35)
        x = 420 + k * 270
        coin(c, x, 460 - 60 * math.sin(min(1, p) * math.pi) * 0 , 70, p)
        arrow(c, x, 560, x, 680, p, GOLD, 5)
    p = ap(t, d * 0.45)
    card(c, 460, 720, 1000, 200, p, border=GOLD)
    small(c, "Qualified dividends are taxed at the low investment rates", W / 2, 790, 36, WHITE, p, bold=True)
    big(c, "0% · 15% · 20%", W / 2, 880, 80, GOLD, p)


def sc_takeaways(c, t, d, T, a):
    bg(c, T)
    items = ["Your salary is taxed at the highest rates",
             "Own assets: hold them more than a year",
             "Use 401(k), IRA and Roth accounts",
             "Low income? Gains can be taxed at 0%"]
    n = a.get("n", 3)
    big(c, "WHAT YOU CAN DO", W / 2, 170, 64, WHITE)
    for k, s in enumerate(items[:n + 1]):
        p = ap(t, 0.3) if k == n else 1.0
        y = 300 + k * 150
        hi = k == n
        c.save(); c.translate(-60 * (1 - p), 0)
        card(c, 330, y - 10, 1260, 115, p, border=GOLD if hi else None)
        rgba(c, GOLD if hi else DIM, p); c.arc(410, y + 47, 34, 0, 2 * math.pi); c.fill()
        big(c, str(k + 1), 410, y + 64, 44, BG1, p)
        big(c, s, 480, y + 66, 50 if hi else 44, WHITE if hi else DIM, p, align="left",
            family="Inter Display Black" if hi else "Inter")
        c.restore()
    joe(c, 1750, 960, 1.1, T=T, wave=T * 4 if n == 0 else None)
    chapter_tag(c, t, a.get("chap"))


def sc_legal2(c, t, d, T, a):
    bg(c, T)
    cx, cy = 560, 540
    rgba(c, (0.8, 0.84, 0.92)); c.rectangle(cx - 8, cy - 220, 16, 420); c.fill(); c.rectangle(cx - 110, cy + 190, 220, 24); c.fill()
    sw = 0.08 * math.sin(T * 1.2)
    c.save(); c.translate(cx, cy - 200); c.rotate(sw)
    line(c, -230, 0, 230, 0, 10, (0.8, 0.84, 0.92))
    for s_ in (-1, 1):
        line(c, s_ * 230, 0, s_ * 230 - 70, 150, 3, DIM); line(c, s_ * 230, 0, s_ * 230 + 70, 150, 3, DIM)
        rgba(c, GOLD); c.move_to(s_ * 230 - 100, 150); c.curve_to(s_ * 230 - 60, 200, s_ * 230 + 60, 200, s_ * 230 + 100, 150); c.close_path(); c.fill()
    c.restore()
    stamp(c, "100% LEGAL", 1340, 400, 110, GREEN, (t - 0.5) / 0.5)
    q = ap(t, d * 0.45)
    card(c, 960, 600, 760, 220, q, border=GOLD)
    small(c, "Written into the tax code", 1340, 680, 44, WHITE, q, bold=True)
    small(c, "Fair? You decide.", 1340, 760, 44, GOLD, q, bold=True)


def thumbnail2(c):
    bg(c, 3.0)
    glow(c, 1450, 600, 700, GOLD, 0.3)
    base = 1000
    rgba(c, BLUE); rrect(c, 1150, base - 560, 260, 560, 18); c.fill()
    rgba(c, GOLD); rrect(c, 1500, base - 140, 260, 140, 18); c.fill()
    big(c, "YOU", 1280, base - 600, 90, BLUE, outline=0.06)
    big(c, "THEM", 1630, base - 180, 90, GOLD, outline=0.06)
    joe(c, 900, 1040, 1.6, head_hold=1.0)
    vignette(c)
    big(c, "YOU PAY", 110, 360, 190, WHITE, align="left", outline=0.07)
    big(c, "MORE", 110, 560, 230, RED, align="left", outline=0.07, glow_a=0.3)
    big(c, "THAN THEM?", 110, 720, 140, WHITE, align="left", outline=0.07)


SCENES = dict(_BASE)
SCENES.update({k[3:]: v for k, v in globals().items() if k.startswith("sc_") and k[3:] not in _BASE})
