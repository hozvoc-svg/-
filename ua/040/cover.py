"""Cover ua/040 (dossier style): census form on the desk."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.form(c, 140, 760, t, filled=1.0)
D.make_cover(scene, 'СРСР · 1937', 'ПЕРЕПИС ЗАСЕКРЕТИЛИ', 'ДЕ ЗНИКЛИ', 'МІЛЬЙОНИ?', 'cover.png', t=0.0)
