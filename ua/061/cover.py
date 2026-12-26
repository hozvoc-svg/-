"""Cover ua/061: forest ravine with 3 flagged pits — no people."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
D = m.D
def scene(c, t):
    D.desk(c, t); D.dust(c, t)
    m.polaroid(c, 100, 980, 880, 620, "ДЕМ'ЯНІВ ЛАЗ", lambda w, h: m.forest(c, w, h, 1.0, night=True, pits=1.0, flags=1.0))
D.make_cover(scene, 'СТАНІСЛАВ · 1941', '524 У ЛІСОВОМУ ЯРУ', 'ЧОМУ МОВЧАЛИ', '48 РОКІВ?', 'cover.png', t=0.0)
