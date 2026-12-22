"""Cover ua/049 (dossier style): wheat field with a watchtower — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.field(c, 1.0, y=860, tower=1.0, label='ЗАКОН 7.08.1932')
D.make_cover(scene, 'УКРАЇНА · 1932', '10 РОКІВ ТАБОРІВ', 'ЗА ЩО', 'НАСПРАВДІ?', 'cover.png', t=0.0)
