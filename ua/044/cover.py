"""Cover ua/044 (dossier style): police station with broken windows."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    c.save(); c.translate(0, 220); m.station(c, t, cracks=0.6); c.restore()
D.make_cover(scene, 'ДНІПРОДЗЕРЖИНСЬК · 1972', 'МІСТО ПІШЛО НА МІЛІЦІЮ', 'ЧОМУ ПРО ЦЕ', 'МОВЧАЛИ?', 'cover.png', t=0.0)
