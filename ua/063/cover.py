"""Cover ua/063: Lviv Christmas street with vertep star — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ЛЬВІВ · 31.12.1971', lambda w, h: m.street(c, w, h, 1.3, sx=w / 2))
D.make_cover(scene, 'ЛЬВІВ · 1972', '19 АРЕШТІВ', 'ЧЕРЕЗ ОДНУ', 'КОЛЯДКУ?', 'cover.png', t=0.0)
