# Short 15. Fact: HSA = pre-tax/deductible contributions, tax-free growth, tax-free withdrawals for qualified medical expenses; also no FICA via payroll.
# 2025 limits: $4,300 self-only, $8,550 family (requires a high-deductible health plan).
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.25, 0.80, 1.0), motif="grid", trans="blinds", seed=15)
MUSIC_SEED = 25
COVER = [("0 TAXES", "acc"), ("THE ONLY", "white"), ("ACCOUNT LIKE IT", "gold")]
SHORT_HOOK = [("THE ONLY ACCOUNT", WHITE, 72), ("TAXED ZERO TIMES", GOLD, 70)]
SHORT = [
    seg("s_list", "Most accounts give you one tax break. A health savings account gives you three.", rows=[("GOING IN", "TAX-FREE"), ("GROWING", "TAX-FREE"), ("COMING OUT", "TAX-FREE")]),
    seg("s_number", "Money goes in before tax, it can be invested and grow tax-free, and it comes out tax-free for medical bills.", label="TAX, START TO FINISH", start=0, end=0, text="$0", col=GREEN, size=170, burst=True),
    seg("s_versus", "In 2025, you can put in up to forty-three hundred dollars on your own, or eighty-five fifty for a family, if you have a high-deductible health plan.", ll="SINGLE", lv=4300, rl="FAMILY", rv=8550, kind="money"),
    seg("s_logo", "Check if your plan qualifies. Follow The Quiet Money."),
]
SFX = [(0, "pop", 0.4), (0, "pop", 0.9), (0, "pop", 1.3), (1, "hit", 1.6)]
