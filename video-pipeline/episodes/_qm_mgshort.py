# Shared settings for The Quiet Money motion-graphics Shorts (scenes in mg_shorts.py).
SCENES_MODULE = "mg_shorts"
AMBIENT = "finance"
MUSIC_VOL = 0.34
XFADE = 0.001
FADE = 0.001
GAP, TAIL = 0.14, 0.28
CAPTION_STYLE = "punch"
VERTICAL_FILL = True
CAPTION_Y = 0.84
CAPTION_PX = 76
KOKORO_VOICE = "am_adam"
PRON = {"IRS": "I R S", "CEO": "C E O", "IRA": "I R A", "%": " percent"}
LONG = []
GOLD, WHITE, RED, GREEN = (1.0, 0.80, 0.22), (1, 1, 1), (1.0, 0.33, 0.42), (0.30, 1.0, 0.62)


def seg(scene, narration, **args):
    return dict(scene=scene, args=dict(vx=0.5, **args), text=narration if isinstance(narration, list) else [narration])
