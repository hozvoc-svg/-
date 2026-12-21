"""Cover ua/046 (dossier style): pile of gold bars."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t, 540, 1300); D.dust(c, t)
    m.bars(c, 10.0, 0.0, y0=1500)
D.make_cover(scene, 'УРСР · 1933', '45 ТОНН ЗОЛОТА ЗА ХЛІБ', 'КУДИ ПІШЛО', 'ЦЕ ЗОЛОТО?', 'cover.png', t=0.0)
