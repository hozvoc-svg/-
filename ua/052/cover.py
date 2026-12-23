"""Cover ua/052 (dossier style): three redacted case cards — no people harmed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.cards(c, 10.0, 0.0, [('ЛЕСЬ КУРБАС', 'РЕЖИСЕР'), ('МИКОЛА КУЛІШ', 'ДРАМАТУРГ'), ('МИКОЛА ЗЕРОВ', 'ПОЕТ')], y0=920)
D.make_cover(scene, 'СОЛОВКИ · 1937', '290 ЗНИКЛИХ', 'КУДИ ЇХ', 'ВИВЕЗЛИ?', 'cover.png', t=0.0)
