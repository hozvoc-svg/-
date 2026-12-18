"""Cover ua/038 (dossier style): the aerial 'photo' of the vehicle graveyard on the desk."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.field(c, 100, 800, 880, 780, t)
D.make_cover(scene, 'ЧОРНОБИЛЬ · РОЗСОХА', 'СОТНІ МАШИН КИНУЛИ В ПОЛІ', 'КУДИ ЗНИК', 'ЦЕЙ МЕТАЛ?', 'cover.png', t=0.0)
