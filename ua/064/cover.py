"""Cover ua/064: dry steppe polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ПІВДЕНЬ УКРАЇНИ · 1921', lambda w, h: m.steppe(c, w, h, 0.5, 1.0))
D.make_cover(scene, 'УКРАЇНА · 1921', 'ПЕРШИЙ ГОЛОД', 'ПРО ЯКИЙ', 'МОВЧАЛИ?', 'cover.png', t=0.0)
