# Short 7. Facts: Mark Zuckerberg's base salary has been $1 since 2013; Steve Jobs took $1 a year at Apple; Larry Page and Sergey Brin took $1 salaries at Google.
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.25, 0.92, 1.0), motif="shapes", trans="wipe", seed=7)
MUSIC_SEED = 17
COVER = [("$1", "acc"), ("SALARY", "white"), ("BILLIONS IN STOCK", "gold")]
SHORT_HOOK = [("$1 SALARY.", WHITE, 84), ("BILLIONS IN STOCK.", GOLD, 66)]
SHORT = [
    seg("s_list", "Mark Zuckerberg's salary is one dollar. Steve Jobs took one dollar. Larry Page, one dollar.", rows=[("ZUCKERBERG", "$1"), ("STEVE JOBS", "$1"), ("LARRY PAGE", "$1")]),
    seg("s_versus", "Sounds generous, right? But a salary is the most heavily taxed money there is. Up to thirty-seven percent, plus payroll tax.", ll="SALARY", lv=37, rl="STOCK GROWTH", rv=0, kind="pct", lc=(1.0, 0.33, 0.42)),
    seg("s_number", "Their real pay is stock. And stock that grows isn't taxed until you sell it.", label="TAX ON UNSOLD GROWTH", start=0, end=0, text="$0", col=GREEN, size=170, burst=True),
    seg("s_logo", "Take one dollar in salary, keep billions in shares. Follow for the rest of the playbook."),
]
SFX = [(0, "pop", 0.3), (0, "pop", 1.2), (0, "pop", 2.1), (2, "hit", 0.4)]
