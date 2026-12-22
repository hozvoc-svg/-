"""Cover ua/050 (dossier style): the golden-domed cathedral in a polaroid — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 860, 880, 760, 'КИЇВ · 14.08.1937', lambda w, h: (m.ground(c, w, h), m.church(c, w / 2, h * 0.82, 0.8)))
D.make_cover(scene, 'КИЇВ · 1937', '800 РОКІВ — І МИТЬ', 'ЩО СТАЛОСЯ', 'З СОБОРОМ?', 'cover.png', t=0.0)
