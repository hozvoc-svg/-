# Short 8. Fact: Social Security tax (6.2%) applies only to wages up to $176,100 (2025). A $10M salary reaches that in about 6.4 days of pay.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.30, 0.70), motif="waves", trans="iris", seed=8)
MUSIC_SEED = 18
COVER = [("JAN 7", "acc"), ("CEO STOPS", "white"), ("PAYING THIS TAX", "gold")]
SHORT_HOOK = [("THIS CEO IS DONE", WHITE, 70), ("PAYING THIS TAX BY JAN 7", GOLD, 54)]
SHORT = [
    seg("s_calendar", "A CEO making ten million dollars a year is finished paying one big tax by the first week of January.", month="JANUARY", day=7, tag="DONE FOR THE YEAR"),
    seg("s_number", "It's the Social Security tax. Six point two percent of your paycheck. But it stops at a cap: about a hundred seventy-six thousand dollars of wages.", label="SOCIAL SECURITY CAP", start=0, end=176100, kind="money", sub=["2025"]),
    seg("s_versus", "A nurse making eighty thousand pays it on every dollar, all year. The ten million dollar CEO pays it on under two percent of their pay.", ll="NURSE", lv=100, rl="CEO", rv=1.8, kind="pct"),
    seg("s_logo", "Same tax. Very different bill. Follow The Quiet Money."),
]
SFX = [(0, "hit", 2.2), (1, "pop", 1.0), (2, "ching", 2.0)]
