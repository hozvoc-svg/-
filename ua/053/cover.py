"""Cover ua/053 (dossier style): camp with white flags and open gate — no people harmed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.camp(c, 1.0, y=980, h=620, flags=1.0, gate=1.0, label='КЕНГІР · 1954')
D.make_cover(scene, 'ГУЛАГ · 1954', '40 ДНІВ', 'ХТО ЗАХОПИВ', 'ТАБІР?', 'cover.png', t=0.0)
