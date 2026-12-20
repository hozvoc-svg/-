"""Cover ua/045 (dossier style): the town plan half under water."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.town(c, t, water=0.5, zone=1.0, y=860, h=860)
D.make_cover(scene, 'НОВОГЕОРГІЇВСЬК · 1959', 'МІСТА НЕМАЄ НА КАРТАХ', 'ЩО ЛИШИЛОСЯ', 'НА ДНІ?', 'cover.png', t=0.0)
