# Short 10. Facts: carried interest (a share of fund profits, often 20%) can be taxed as long-term capital gains (20% + 3.8% NIIT) instead of ordinary income (top 37%). Nurse example: 22% bracket + 7.65% payroll.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.65, 1.0, 0.30), motif="grid", trans="zoom", seed=10)
MUSIC_SEED = 20
COVER = [("LESS TAX", "acc"), ("THAN A NURSE?", "white"), ("FUND MANAGERS", "gold")]
SHORT_HOOK = [("FUND MANAGERS PAY", WHITE, 66), ("LESS THAN NURSES?", GOLD, 70)]
SHORT = [
    seg("s_number", "Hedge fund and private equity managers usually get paid a cut of the profits. Often twenty percent.", label="THEIR CUT", start=0, end=20, kind="pct", sub=["of the fund's profits"]),
    seg("s_arrow", "That's their pay for doing their job. But it can be taxed as an investment gain, not as a salary.", **{"from": "37% SALARY", "to": "23.8%", "mid": "CARRIED INTEREST", "col": (0.65, 1.0, 0.30)}),
    seg("s_versus", "Meanwhile, a nurse's extra dollar of overtime can be taxed nearly thirty percent, once you add the payroll tax.", ll="NURSE", lv=29.7, rl="FUND MGR", rv=23.8, kind="pct", lc=(1.0, 0.33, 0.42)),
    seg("s_logo", "It's called the carried interest loophole. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.0), (1, "hit", 1.6), (2, "ching", 2.0)]
