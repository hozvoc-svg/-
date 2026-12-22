"""Cover ua/051 (dossier style): night village with a red ring — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.village(c, 3.0, y=860, ring=1.0, label='КРИМ · 18.05.1944 · 04:00')
D.make_cover(scene, 'КРИМ · 1944', '180 000 ЗА 3 ДНІ', 'ЧОМУ ПРО ЦЕ', 'МОВЧАЛИ?', 'cover.png', t=0.0)
