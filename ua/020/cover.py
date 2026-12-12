"""Cover ua/020: vector An-10 at dusk over Kharkiv, torn red banner headline (classic style)."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky(c, m.hx('1E2A44'), m.hx('C9875A')); m.clouds(c, 2.0, 1200, (1, 0.85, 0.7), 0.12)
rnd = np.random.RandomState(4); c.rectangle(0, 1560, W, H); fill(c, hx('0C0E12'))
for i in range(40):
    bx = rnd.rand() * W; bh = 40 + rnd.rand() * 140; c.rectangle(bx, 1560 - bh, 40 + rnd.rand() * 40, bh); fill(c, hx('101318'))
    if rnd.rand() < 0.6: circle(c, bx + 15, 1560 - bh + 20, 4, (1, 0.8, 0.4), 0.8)
m.an10(c, 560, 1240, 1.0, 0.3, name=True)
g = cairo.LinearGradient(0, 0, 0, 950); g.add_color_stop_rgba(0, 0.01, 0.01, 0.02, 0.97); g.add_color_stop_rgba(0.8, 0.01, 0.01, 0.02, 0.8); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 0)
c.set_source(g); c.rectangle(0, 0, W, 950); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(20)
def torn(y0, y1, col):
    pts = [(-10, y0)] + [(x, y0 + random.randint(-14, 10)) for x in range(30, W, 34)] + [(W + 10, y0), (W + 10, y1)]
    pts += [(x, y1 + random.randint(-10, 14)) for x in range(W - 30, 0, -34)] + [(-10, y1)]
    d.polygon(pts, fill=col)
def ct(txt, y, size, fill, stroke=True):
    f = ImageFont.truetype(Fp, size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12) if stroke else 0, stroke_fill=(5, 5, 8))
ct('ХАРКІВ · 1972', 190, 96, (255, 255, 255))
torn(345, 520, (190, 22, 22)); ct('ЛІТАК «УКРАЇНА»', 375, 100, (255, 255, 255), False)
ct('ЧОМУ ЇХ ПРИБРАЛИ', 590, 96, (255, 178, 56))
ct('НАЗАВЖДИ?', 710, 120, (255, 178, 56))
img.save('cover.png')
