# Short 11. Fact (2025): 0% long-term capital gains rate up to $96,700 taxable income (married filing jointly); standard deduction $31,500 (MFJ, OBBBA).
# So a couple with only long-term gains can have about $128,200 of gains and owe $0 federal income tax.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.30, 1.0, 0.55), motif="grid", trans="zoom", seed=11)
MUSIC_SEED = 21
COVER = [("$0 TAX", "acc"), ("ON $128K", "white"), ("OF PROFIT", "gold")]
SHORT_HOOK = [("$128,000 OF PROFIT.", WHITE, 70), ("$0 TAX.", GREEN, 96)]
SHORT = [
    seg("s_number", "A married couple can make about a hundred twenty-eight thousand dollars of investment profit this year and pay zero federal income tax.", label="LONG-TERM GAINS", start=0, end=128200, kind="money", size=104, sub=["2025 · married couple"]),
    seg("s_number", "It's called the zero percent capital gains bracket. Long-term gains are taxed at zero, up to about ninety-six thousand seven hundred dollars of taxable income.", label="TAX RATE ON THOSE GAINS", start=15, end=0, kind="pct", size=170, col=GREEN, burst=True),
    seg("s_arrow", "Add the standard deduction of thirty-one thousand five hundred, and that's over a hundred twenty-eight thousand dollars, tax-free, if gains are your only income.", **{"from": "$96,700", "to": "$128,200", "mid": "+ $31,500 DEDUCTION"}),
    seg("s_logo", "Retirees use this every year. Follow The Quiet Money."),
]
SFX = [(0, "ching", 1.6), (1, "hit", 1.7), (2, "pop", 1.5)]
