# Short 12. Fact (2025): gains on assets held one year or less are taxed as ordinary income; held more than one year -> 0/15/20%.
# Example: someone in the 24% bracket with a $50,000 gain: $12,000 short-term vs $7,500 long-term (15%).
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.56, 0.16), motif="shapes", trans="iris", seed=12)
MUSIC_SEED = 22
COVER = [("$4,500", "acc"), ("FOR WAITING", "white"), ("2 DAYS", "gold")]
SHORT_HOOK = [("WAIT TWO DAYS,", WHITE, 76), ("SAVE $4,500", GOLD, 84)]
SHORT = [
    seg("s_calendar", "You bought a stock and it's up fifty thousand dollars. Today is day three hundred sixty-four. Should you sell?", month="DAY", day=364, tag="SELL NOW?"),
    seg("s_versus", "Sell today, and that profit is taxed like your salary. In the twenty-four percent bracket, that's twelve thousand dollars. Wait past one year, and it's fifteen percent.", ll="DAY 364", lv=12000, rl="DAY 366", rv=7500, kind="money", lc=(1.0, 0.33, 0.42)),
    seg("s_number", "Same stock, same profit. Waiting two more days saves you four thousand five hundred dollars.", label="YOU KEEP", start=0, end=4500, kind="money", col=GREEN, size=130, burst=True),
    seg("s_logo", "The calendar is a tax tool. Follow The Quiet Money."),
]
SFX = [(0, "pop", 2.0), (1, "hit", 1.6), (2, "ching", 1.6)]
