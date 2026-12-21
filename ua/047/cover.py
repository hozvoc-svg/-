"""Cover ua/047 (dossier style): night forest with fence and tower — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.forest(c, 2.0, y=860, fence=1.0, tower=1.0)
D.make_cover(scene, 'КИЇВ · 1937', 'СПЕЦОБ\'ЄКТ У ЛІСІ', 'ЩО ХОВАЛИ', 'ЗА ПАРКАНОМ?', 'cover.png', t=0.0)
