# Short 16. Fact: IRC §121: exclude up to $250,000 ($500,000 married filing jointly) of gain on sale of a main home owned and lived in 2 of the last 5 years.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.80, 0.22), motif="shapes", trans="iris", seed=16)
MUSIC_SEED = 26
COVER = [("$500K", "acc"), ("TAX-FREE", "white"), ("SELL YOUR HOUSE", "gold")]
SHORT_HOOK = [("SELL YOUR HOUSE,", WHITE, 76), ("KEEP $500K TAX-FREE", GOLD, 64)]
SHORT = [
    seg("s_arrow", "A couple bought their home for three hundred thousand dollars. They sell it for eight hundred thousand.", **{"from": "$300K", "to": "$800K", "mid": "YEARS LATER"}),
    seg("s_number", "That's a five hundred thousand dollar profit. And they can owe zero federal tax on all of it.", label="PROFIT", start=0, end=500000, kind="money", col=GREEN, size=104, burst=True),
    seg("s_calendar", "The rule: you must have owned it and lived in it for two of the last five years. Then up to two hundred fifty thousand of gain is tax-free per person. Five hundred thousand for a married couple.", month="2 OF 5 YEARS", day=2, tag="LIVED THERE"),
    seg("s_logo", "One of the biggest tax breaks normal people get. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.5), (1, "ching", 1.6), (2, "hit", 2.2)]
