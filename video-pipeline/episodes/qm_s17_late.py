# Short 17. Math: $200/month at 7%/yr (monthly compounding). Start at 25 -> ~$525,000 at 65 (480 months). Start at 35 -> ~$244,000 (360 months).
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.62, 1.0, 0.25), motif="rays", trans="blinds", seed=17)
MUSIC_SEED = 27
COVER = [("$281,000", "acc"), ("THE COST OF", "white"), ("WAITING 10 YEARS", "gold")]
SHORT_HOOK = [("WAIT 10 YEARS,", WHITE, 76), ("LOSE $281,000", GOLD, 76)]
SHORT = [
    seg("s_list", "Two people invest two hundred dollars a month at seven percent. One starts at twenty-five, the other at thirty-five. Both stop at sixty-five.", rows=[("EACH MONTH", "$200"), ("RETURN", "7% A YEAR"), ("START", "25 vs 35")]),
    seg("s_number", "The one who started at twenty-five ends up with about five hundred twenty-five thousand dollars.", label="STARTED AT 25", start=0, end=525000, kind="money", col=GREEN, size=104),
    seg("s_number", "The one who waited ten years? About two hundred forty-four thousand. Less than half.", label="STARTED AT 35", start=0, end=244000, kind="money", col=RED, size=104),
    seg("s_number", "Ten years of waiting cost two hundred eighty-one thousand dollars. Time does most of the work.", label="COST OF WAITING", start=0, end=281000, kind="money", col=GOLD, size=104, burst=True),
    seg("s_logo", "The best day to start was yesterday. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.4), (1, "ching", 1.4), (2, "hit", 1.4), (3, "ching", 1.6)]
