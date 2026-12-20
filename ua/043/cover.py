"""Cover ua/043 (dossier style): the Kalush pit with brine."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.pit(c, 100, 860, 880, 760, t, depth=1.0, brine=0.6)
D.make_cover(scene, 'КАЛУШ · 1967', 'ЄДИНИЙ ТАКИЙ У СВІТІ', 'ЩО ПІДНІМАЄТЬСЯ', 'В ЦЬОМУ КАР\'ЄРІ?', 'cover.png', t=0.0)
