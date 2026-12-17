"""Cover ua/037 in the dossier style: same folder-on-desk shot the video opens with."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    D.folder(c, 150, 760, 780, 760, t, num='1986-04', rot=-0.03, open_p=0)
D.make_cover(scene, 'ПРИПʼЯТЬ · 1986', 'МІСТУ НІЧОГО НЕ СКАЗАЛИ', 'ЧОМУ МОВЧАЛИ', '36 ГОДИН?', 'cover.png', t=0.0)
