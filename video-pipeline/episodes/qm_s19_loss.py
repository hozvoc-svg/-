# Short 19. Fact: net capital losses can offset capital gains, plus up to $3,000/year of ordinary income ($1,500 MFS); unused losses carry forward indefinitely.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.45, 0.35), motif="waves", trans="iris", seed=19)
MUSIC_SEED = 29
COVER = [("-$3,000", "acc"), ("YOUR LOSS", "white"), ("CUTS YOUR TAX", "gold")]
SHORT_HOOK = [("YOUR LOSING STOCK", WHITE, 70), ("CAN CUT YOUR TAX", GOLD, 70)]
SHORT = [
    seg("s_arrow", "Your stock fell from ten thousand dollars to six thousand. Painful. But that loss can still work for you.", **{"from": "$10K", "to": "$6K", "mid": "DOWN 40%"}),
    seg("s_list", "Sell it, and the loss first cancels out gains you made elsewhere. Then up to three thousand dollars a year comes off your regular income. Anything left rolls into next year.", rows=[("STEP 1", "CANCEL GAINS"), ("STEP 2", "-$3,000 INCOME"), ("STEP 3", "CARRY FORWARD")]),
    seg("s_number", "In the twenty-two percent bracket, a three thousand dollar deduction saves you six hundred sixty dollars.", label="TAX SAVED", start=0, end=660, kind="money", col=GREEN, size=150, burst=True),
    seg("s_logo", "It's called tax-loss harvesting. Follow The Quiet Money."),
]
SFX = [(0, "hit", 1.4), (1, "pop", 1.0), (1, "pop", 2.4), (2, "ching", 1.6)]
