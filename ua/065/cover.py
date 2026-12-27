"""Cover ua/065: village polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'УКРАЇНА · 1930', lambda w, h: m.village(c, w, h, 0.0, cx=w * 0.7))
D.make_cover(scene, 'УКРАЇНА · 1930', '4 098 БУНТІВ', 'ПРО ЯКІ', 'МОВЧАЛИ?', 'cover.png', t=0.0)
