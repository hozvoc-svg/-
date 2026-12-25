"""Cover ua/058: Slovo house facade, windows dark — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ХАРКІВ · 1938', lambda w, h: m.house(c, w, h, 1.0, dark=1.0))
D.make_cover(scene, 'БУДИНОК «СЛОВО»', '40 З 63 КВАРТИР', 'ХТО ЗАБРАВ', 'МЕШКАНЦІВ?', 'cover.png', t=0.0)
