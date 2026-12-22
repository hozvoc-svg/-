# Short 21. Fact: interest on most municipal bonds is exempt from federal income tax (often state tax too for in-state bonds).
# Tax-equivalent yield = muni yield / (1 - bracket): 4% / (1 - 0.24) = 5.26%.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.45, 0.55, 1.0), motif="rays", trans="iris", seed=21)
MUSIC_SEED = 31
COVER = [("4% = 5.3%", "acc"), ("THE BOND", "white"), ("THE IRS CAN'T TOUCH", "gold")]
SHORT_HOOK = [("THE BOND INTEREST", WHITE, 70), ("THE IRS CAN'T TAX", GOLD, 70)]
SHORT = [
    seg("s_versus", "A bank account pays five percent. A city bond pays four. Easy choice? Not so fast.", ll="BANK", lv=5, rl="CITY BOND", rv=4, kind="pct"),
    seg("s_number", "Interest from most city and state bonds is free from federal income tax. The bank interest isn't.", label="FEDERAL TAX ON IT", start=0, end=0, text="$0", col=GREEN, size=170),
    seg("s_number", "In the twenty-four percent bracket, that four percent bond is worth about five point three percent from a taxable account. It wins.", label="TAXABLE EQUIVALENT", start=0, end=5.3, kind="pct", text="5.3%", col=GOLD, size=150, burst=True),
    seg("s_logo", "Compare yields after tax, not before. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.4), (1, "hit", 1.6), (2, "ching", 1.6)]
