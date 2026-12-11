# 25-second style sample: The Quiet Money in the new motion-graphics look (opening of episode 4, step-up in basis).
SCENES_MODULE = "mg_scenes"
AMBIENT = "finance"
CAPTIONS = False
XFADE = 0.001
FADE = 0.001
GAP, TAIL = 0.3, 0.5
KOKORO_VOICE = "am_adam"
MUSIC_SEED = 4
PRON = {"IRS": "I R S", "$999M": "nine hundred ninety-nine million dollars"}

LONG = [
    dict(scene="mg_hook", text=[
        "There's a tax break in America worth hundreds of billions of dollars.",
        "And the only way to use it... is to die.",
    ]),
    dict(scene="mg_growth", text=[
        "Say you buy shares for one million dollars, and over your life they grow to one billion.",
        "If you sold them, you'd owe tax on nine hundred and ninety-nine million dollars of profit.",
    ]),
    dict(scene="mg_stepup", text=[
        "But if you hold them until you die, your heirs inherit them at today's value.",
        "The cost resets to one billion. And the taxable gain on all that growth? Zero.",
    ]),
]
SHORT = []
SFX = [(0, "hit", 0.3), (1, "ching", 6.0), (2, "hit", 9.0)]
