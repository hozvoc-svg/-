# Short 18. Example: employer matches 50% of contributions up to 6% of salary. On $60,000: you put in $3,600, employer adds $1,800 (an instant 50% return).
# 2025 401(k) employee limit: $23,500.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(1.0, 0.30, 0.70), motif="grid", trans="zoom", seed=18)
MUSIC_SEED = 28
COVER = [("+$1,800", "acc"), ("FREE MONEY", "white"), ("MOST PEOPLE SKIP", "gold")]
SHORT_HOOK = [("FREE MONEY", WHITE, 90), ("YOU'RE LEAVING BEHIND", GOLD, 60)]
SHORT = [
    seg("s_number", "Your salary is sixty thousand dollars, and your job offers a 401k match. Fifty percent, up to six percent of your pay.", label="YOUR SALARY", start=0, end=60000, kind="money"),
    seg("s_versus", "Put in six percent, that's thirty-six hundred dollars a year. Your employer adds eighteen hundred on top.", ll="YOU PUT IN", lv=3600, rl="THEY ADD", rv=1800, kind="money"),
    seg("s_number", "That's an instant fifty percent return before the market does anything. And your part goes in before income tax.", label="INSTANT RETURN", start=0, end=50, kind="pct", text="50%", col=GREEN, size=170, burst=True),
    seg("s_logo", "Don't skip the match. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.2), (1, "ching", 1.8), (2, "hit", 1.2)]
PRON = {**PRON, "401k": "four oh one k"}
