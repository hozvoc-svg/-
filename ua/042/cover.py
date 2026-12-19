"""Cover ua/042 (dossier style): aerial schematic of Sasyk with the dam."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.aerial(c, 100, 860, 880, 760, t, dam=1.0, canal=1.0, white=0.5)
D.make_cover(scene, 'ОДЕЩИНА · 1978', 'ЛИМАН ВІДРІЗАЛИ ВІД МОРЯ', 'ЩО СТАЛОСЯ', 'З ЦІЄЮ ЗЕМЛЕЮ?', 'cover.png', t=0.0)
