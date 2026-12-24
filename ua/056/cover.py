"""Cover ua/056 (dossier style): opera stage turned courtroom — no people harmed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.stage(c, 1.0, y=980, h=620, open_=1.0, label='ХАРКІВ · 1930')
D.make_cover(scene, 'ХАРКІВ · 1930', 'СУД В ОПЕРІ', 'ЗА ЩО СУДИЛИ', '45 ВЧЕНИХ?', 'cover.png', t=0.0)
