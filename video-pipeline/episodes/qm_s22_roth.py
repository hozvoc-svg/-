# Short 22. Math: $7,000/yr (2025 IRA limit, under 50) for 30 years at 7%/yr (end-of-year deposits) -> ~$661,000; contributions $210,000; growth ~$451,000.
# Roth IRA: qualified withdrawals (age 59½ and 5-year rule) are tax-free; income limits apply to direct contributions.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.72, 0.10), motif="waves", trans="zoom", seed=22)
MUSIC_SEED = 32
COVER = [("$451,000", "acc"), ("NEVER TAXED", "white"), ("ROTH IRA", "gold")]
SHORT_HOOK = [("$451,000 OF GROWTH", WHITE, 66), ("TAXED AT ZERO", GOLD, 80)]
SHORT = [
    seg("s_number", "Put seven thousand dollars a year into a Roth IRA. That's the 2025 limit if you're under fifty.", label="EVERY YEAR", start=0, end=7000, kind="money", col=GOLD, size=150),
    seg("s_versus", "After thirty years at seven percent, you've put in two hundred ten thousand. The account holds about six hundred sixty-one thousand.", ll="YOU PUT IN", lv=210000, rl="YOU HAVE", rv=661000, kind="k"),
    seg("s_number", "That's four hundred fifty-one thousand dollars of growth. In a Roth, after fifty-nine and a half, you pull it out tax-free.", label="TAX ON THE GROWTH", start=0, end=0, text="$0", col=GREEN, size=170, burst=True),
    seg("s_logo", "Pay tax on the seed, not the harvest. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.2), (1, "hit", 1.8), (2, "ching", 1.6)]
