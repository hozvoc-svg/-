# Short 9. Fact: Warren Buffett, NYT "Stop Coddling the Super-Rich" (Aug 2011): his federal taxes were 17.4% of taxable income; his office staff averaged about 36%.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.55, 0.62, 1.0), motif="rays", trans="blinds", seed=9)
MUSIC_SEED = 19
COVER = [("17% vs 36%", "acc"), ("BUFFETT vs", "white"), ("HIS SECRETARY", "gold")]
SHORT_HOOK = [("HIS SECRETARY", WHITE, 76), ("PAID MORE THAN HIM", GOLD, 64)]
SHORT = [
    seg("s_quote", "In 2011, Warren Buffett, one of the richest people alive, admitted something in the New York Times.", lines=["My secretary pays", "a higher tax rate", "than I do."], who="Warren Buffett · 2011"),
    seg("s_versus", "His federal taxes were about seventeen percent of his taxable income. The people in his office paid around thirty-six percent.", ll="BUFFETT", lv=17.4, rl="HIS STAFF", rv=36, kind="pct", lc=(1.0, 0.80, 0.22)),
    seg("s_number", "Why? His money comes from investments, taxed at lower rates. Their money comes from salaries.", label="THE DIFFERENCE", start=0, end=0, text="WAGES vs GAINS", size=60, col=(1.0, 0.80, 0.22)),
    seg("s_logo", "He even asked to pay more. Follow The Quiet Money for how the system really works."),
]
SFX = [(0, "hit", 0.4), (1, "pop", 1.5), (2, "hit", 0.4)]
