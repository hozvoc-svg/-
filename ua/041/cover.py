"""Cover ua/041 (dossier style): the blackboard with village names."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.blackboard(c, 90, 820, 900, 800, 10.0)
D.make_cover(scene, 'УКРАЇНА · 1932', 'ЧОРНА ДОШКА', 'ЩО ЧЕКАЛО', 'ЦІ СЕЛА?', 'cover.png', t=0.0)
