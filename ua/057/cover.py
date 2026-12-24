"""Cover ua/057 (dossier style): Dormition Cathedral polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ЛАВРА · 1941', lambda w, h: (m.ground(c, w, h), m.church(c, w / 2, h * 0.84, 0.7)))
D.make_cover(scene, 'КИЇВ · 1941', 'ВИБУХ У ЛАВРІ', 'ХТО ПІДІРВАВ', 'СОБОР?', 'cover.png', t=0.0)
