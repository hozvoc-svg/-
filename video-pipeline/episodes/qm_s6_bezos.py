# Short 6 (voice A/B test: Kokoro Adam). Fact: ProPublica (2021) — in 2011 Jeff Bezos, worth about $18 billion, paid $0 federal income tax and claimed a $4,000 child tax credit.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.55, 0.20), motif="grid", trans="blinds", seed=6)
MUSIC_SEED = 16
COVER = [("$0 TAX", "white"), ("+$4,000", "acc"), ("TAX CREDIT", "gold")]
SHORT_HOOK = [("A BILLIONAIRE GOT", WHITE, 64), ("A $4,000 TAX CREDIT", GOLD, 70)]
SHORT = [
    seg("s_number", "In 2011, Jeff Bezos was worth about eighteen billion dollars.", label="BEZOS · 2011", start=0, end=18e9, kind="money", count=1.6, sub=["net worth"]),
    seg("s_number", "That year, he paid zero dollars in federal income tax.", label="FEDERAL INCOME TAX", start=0, end=0, text="$0", col=GREEN, size=170, burst=True),
    seg("s_number", "And he still claimed a four thousand dollar tax credit, for his children.", label="CHILD TAX CREDIT", start=0, end=4000, kind="money", col=GOLD, burst=True, sub=["meant for families", "who need the help"]),
    seg("s_number", "How? On paper, his investment losses and deductions wiped out his income. His wealth, mostly Amazon stock, was never taxed at all.", label="HIS AMAZON STOCK GROWTH", start=0, end=0, text="NEVER TAXED", size=76, col=(1.0, 0.55, 0.20)),
    seg("s_logo", "All legal. Follow The Quiet Money for how the rest of the playbook works."),
]
SFX = [(0, "pop", 0.4), (1, "hit", 0.3), (2, "ching", 1.5)]
