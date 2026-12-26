"""Cover ua/062: St Nicholas cathedral polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ПЕЧЕРСЬК · 1934', lambda w, h: (m.ground(c, w, h), m.church(c, w / 2, h * 0.84, 0.7)))
D.make_cover(scene, 'КИЇВ · 1934', 'СОБОР МАЗЕПИ', 'КУДИ ЗНИК', 'ЗА ОДИН РІК?', 'cover.png', t=0.0)
