"""Cover ua/048 (dossier style): night village surrounded by a red ring — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.village(c, 3.0, y=860, ring=1.0, label='ОПЕРАЦІЯ «ЗАХІД»')
D.make_cover(scene, 'ЗАХІДНА УКРАЇНА · 1947', '76 000 ЗА ДОБУ', 'КУДИ ЗНИКЛИ', 'ЦІ ЛЮДИ?', 'cover.png', t=0.0)
