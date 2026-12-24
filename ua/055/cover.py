"""Cover ua/055 (dossier style): burning bookshelves — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.shelf(c, 2.0, y=980, h=620, fire=1.0, label='КИЇВ · 24.05.1964')
D.make_cover(scene, 'КИЇВ · 1964', '600 000 КНИГ', 'ХТО ПІДПАЛИВ', 'БІБЛІОТЕКУ?', 'cover.png', t=0.0)
