# Short 13. Fact: employers pay 6.2% Social Security (up to the wage base) + 1.45% Medicare = 7.65% on top of wages. On $60,000: $4,590.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.62, 0.40, 1.0), motif="waves", trans="wipe", seed=13)
MUSIC_SEED = 23
COVER = [("7.65%", "acc"), ("HIDDEN TAX", "white"), ("ON YOUR JOB", "gold")]
SHORT_HOOK = [("THE TAX ON YOUR JOB", WHITE, 66), ("YOU NEVER SEE", GOLD, 80)]
SHORT = [
    seg("s_number", "If your salary is sixty thousand dollars, your job actually costs your employer more than that.", label="YOUR SALARY", start=0, end=60000, kind="money"),
    seg("s_number", "On top of your pay, your employer sends the government seven point six five percent. Social Security and Medicare. It never shows up on your paycheck.", label="EMPLOYER'S SHARE", start=0, end=7.65, kind="pct", text="7.65%", size=150, col=GOLD),
    seg("s_number", "That's four thousand five hundred ninety dollars a year, taxed before it could ever become your salary. And you pay the same amount again from your own check.", label="EVERY YEAR", start=0, end=4590, kind="money", col=(1.0, 0.33, 0.42), size=130, burst=True),
    seg("s_logo", "Wages carry layers of tax. Investments don't. Follow The Quiet Money."),
]
SFX = [(0, "pop", 1.2), (1, "hit", 1.6), (2, "ching", 1.6)]
