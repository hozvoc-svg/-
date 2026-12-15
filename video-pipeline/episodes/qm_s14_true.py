# Short 14. Fact: ProPublica "The Secret IRS Files" (June 2021): 25 richest Americans' wealth grew $401B (2014-2018); they paid $13.6B in federal income tax; "true tax rate" 3.4%.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.33, 0.42), motif="rays", trans="zoom", seed=14)
MUSIC_SEED = 24
COVER = [("3.4%", "acc"), ("25 RICHEST", "white"), ("AMERICANS' TAX", "gold")]
SHORT_HOOK = [("THE 25 RICHEST AMERICANS", WHITE, 58), ("PAID 3.4%", GOLD, 96)]
SHORT = [
    seg("s_number", "From 2014 to 2018, the twenty-five richest Americans got four hundred and one billion dollars richer.", label="WEALTH GROWTH", start=0, end=401e9, kind="money"),
    seg("s_number", "Their federal income tax over those five years? About thirteen point six billion.", label="TAX PAID", start=0, end=13.6e9, kind="money", col=GOLD),
    seg("s_versus", "That's a true tax rate of three point four percent. A typical worker pays far more of their income.", ll="TOP 25", lv=3.4, rl="NURSE", rv=19, kind="pct", lc=GOLD),
    seg("s_logo", "Growth isn't income until you sell. Follow The Quiet Money."),
]
SFX = [(0, "ching", 1.6), (1, "pop", 1.6), (2, "hit", 1.8)]
