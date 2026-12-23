"""Cover ua/054 (dossier style): drought field + medical certificate stamp — no people harmed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.dryfield(c, 1.0, y=980, h=620, crack=1.0, label='УРСР · 1947')
D.make_cover(scene, 'ПІСЛЯ ВІЙНИ · 1947', '1 150 000', 'ЧОМУ ВОНИ', 'ГОЛОДУВАЛИ?', 'cover.png', t=0.0)
