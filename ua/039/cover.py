"""Cover ua/039 (dossier style): Khreshchatyk polaroid on the desk, before the blasts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.street(c, 100, 820, 880, 760, t)
D.make_cover(scene, 'КИЇВ · ВЕРЕСЕНЬ 1941', 'ЦЕНТР МІСТА ЗАМІНУВАЛИ', 'ХТО ПІДІРВАВ', 'ХРЕЩАТИК?', 'cover.png', t=0.0)
