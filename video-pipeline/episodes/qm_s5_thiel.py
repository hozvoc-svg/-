# Short 5 (voice A/B test: ElevenLabs Eric). Fact: ProPublica (June 2021) — Peter Thiel's Roth IRA grew from under $2,000 (1999) to about $5 billion (2019).
from episodes._qm_mgshort import *
import mg_shorts
mg_shorts.THEME.update(acc=(0.65, 1.0, 0.3), motif="rays", trans="zoom", seed=5)
KOKORO_VOICE = None
EL_VOICE = "cjVigY5qzO86Huf0OWal"
EL_MODEL = "eleven_v3"
EL_SETTINGS = dict(stability=0.5, similarity_boost=0.8)
MUSIC_SEED = 15
COVER = [("$2K → $5B", "acc"), ("TAX-FREE", "white"), ("PETER THIEL'S IRA", "gold")]
SHORT_HOOK = [("$2,000 → $5 BILLION", WHITE, 66), ("TAX-FREE", GOLD, 84)]
SHORT = [
    seg("s_arrow", "One billionaire turned two thousand dollars into five billion. And he may never pay a cent of tax on it.", **{"from": "$2,000", "to": "$5 BILLION", "mid": "IN A ROTH IRA"}),
    seg("s_number", "Peter Thiel put less than two thousand dollars into a Roth IRA in 1999.", label="1999", start=0, end=2000, kind="money", sub=["Roth IRA", "a normal retirement account"]),
    seg("s_number", "He filled it with shares of startups before they took off. By 2019, it was worth about five billion dollars.", label="2019", start=2000, end=5e9, kind="money", count=2.0, col=GREEN, burst=True, sub=["inside the same account"]),
    seg("s_number", "And money in a Roth IRA grows tax free, and comes out tax free in retirement.", label="TAX OWED", start=0, end=0, text="$0", col=GREEN, size=170, burst=True, sub=["on all of it"]),
    seg("s_logo", "The same account is open to you. Follow The Quiet Money for the full playbook."),
]
SFX = [(0, "hit", 0.2), (2, "ching", 2.2), (3, "hit", 0.4)]
