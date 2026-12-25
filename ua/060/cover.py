"""Cover ua/060: border scheme with returning dots — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    c.save(); c.translate(0, 380); m.border(c, 3.0, 0.0); c.restore()
D.make_cover(scene, 'УКРАЇНА · 1933', 'ВИЇЗД ЗАБОРОНЕНО', 'ЧОМУ НЕ ВИПУСКАЛИ', 'СЕЛЯН?', 'cover.png', t=0.0)
