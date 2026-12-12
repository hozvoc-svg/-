# The Quiet Money Short: "The Death Loophole" — new motion-graphics style (mg_ep4 vertical scenes).
SCENES_MODULE = "mg_ep4"
AMBIENT = "finance"
MUSIC_VOL = 0.34
MUSIC_SEED = 6
XFADE = 0.001
FADE = 0.001
GAP, TAIL = 0.16, 0.3
CAPTION_STYLE = "punch"
VERTICAL_FILL = True
CAPTION_Y = 0.86
CAPTION_PX = 76
KOKORO_VOICE = "am_adam"
PRON = {"IRS": "I R S"}
SHORT_HOOK = []
LONG = []
SHORT = [dict(scene=s, args=dict(vx=0.5), text=t) for s, t in (
    ("dv_hook", ["The biggest tax break in America only works when you die."]),
    ("dv_growth", ["Buy a stock for one million dollars, and it grows to a billion. Sell it, and you owe tax on nine hundred ninety-nine million."]),
    ("dv_reset", ["But hold it until death, and your heirs inherit it at the new value. The gain just disappears."]),
    ("dv_house", ["It works for a family home too. Inherit it, and the tax on decades of growth is gone."]),
    ("dv_logo", ["It's called the step-up in basis. Full breakdown on the channel."]),
)]
SFX = [(0, "hit", 0.2), (1, "ching", 5.0), (2, "hit", 2.5), (3, "pop", 2.0)]
