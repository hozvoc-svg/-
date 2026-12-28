"""Cover ua/066: cathedral + bell tower polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ПОЛТАВА · 1934', lambda w, h: m.scene(c, w, h, 0.0, boom=0.2))
D.make_cover(scene, 'ПОЛТАВА · 1934', 'СОБОР ПІДІРВАЛИ', 'А ДЗВІНИЦЮ', 'ЗАЛИШИЛИ?', 'cover.png', t=0.0)
