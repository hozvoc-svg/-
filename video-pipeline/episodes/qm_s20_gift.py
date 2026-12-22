# Short 20. Fact (2025): annual gift tax exclusion $19,000 per recipient per giver; a married couple can give $38,000 to each person with no gift tax and no use of lifetime exemption ($13.99M per person in 2025).
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.20, 0.95, 0.85), motif="shapes", trans="wipe", seed=20)
MUSIC_SEED = 30
COVER = [("$38,000", "acc"), ("PER CHILD", "white"), ("ZERO GIFT TAX", "gold")]
SHORT_HOOK = [("GIVE $38,000", WHITE, 82), ("AND PAY ZERO TAX", GOLD, 70)]
SHORT = [
    seg("s_number", "In 2025, you can give anyone up to nineteen thousand dollars a year, and no gift tax applies. You don't even have to file a form.", label="PER PERSON, PER YEAR", start=0, end=19000, kind="money", col=GOLD, size=130),
    seg("s_versus", "Married? You each get your own limit. That's thirty-eight thousand to each child, every single year.", ll="YOU", lv=19000, rl="SPOUSE", rv=19000, kind="money"),
    seg("s_number", "Three kids, ten years: over a million dollars moved, with no gift tax. Wealthy families use this every January.", label="3 KIDS × 10 YEARS", start=0, end=1140000, kind="m1", col=GREEN, size=120, burst=True),
    seg("s_logo", "Small gifts, every year, add up. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.2), (1, "ching", 1.6), (2, "hit", 1.4)]
