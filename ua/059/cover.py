"""Cover ua/059: city park with carousel — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, 'ВІННИЦЯ · ПАРК', lambda w, h: m.scene(c, w, h, 1.0, night=True, park=1, spin=0.5))
D.make_cover(scene, 'ВІННИЦЯ · 1937', 'ТАЄМНИЦЯ ПАРКУ', 'ЩО ПІД', 'ТАНЦМАЙДАНЧИКОМ?', 'cover.png', t=0.0)
