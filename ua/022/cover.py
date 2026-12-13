"""Cover ua/022: Kurenivka street with mud wall coming, torn red banner headline."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky(c, m.hx('3A3A40'), m.hx('7A7468')); c.rectangle(0, 1500, W, H); fill(c, hx('2A2826'))
m.houses(c, -20, 1500, 2.0, 7, hx('3A342C'), seed=8); m.tram(c, 760, 1560, 0.8)
m.wave(c, 2.0, 0.45)
g = cairo.LinearGradient(0, 0, 0, 950); g.add_color_stop_rgba(0, 0.01, 0.01, 0.02, 0.97); g.add_color_stop_rgba(0.8, 0.01, 0.01, 0.02, 0.8); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 0)
c.set_source(g); c.rectangle(0, 0, W, 950); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(22)
def torn(y0, y1, col):
    pts = [(-10, y0)] + [(x, y0 + random.randint(-14, 10)) for x in range(30, W, 34)] + [(W + 10, y0), (W + 10, y1)]
    pts += [(x, y1 + random.randint(-10, 14)) for x in range(W - 30, 0, -34)] + [(-10, y1)]
    d.polygon(pts, fill=col)
def ct(txt, y, size, fill, stroke=True):
    f = ImageFont.truetype(Fp, size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12) if stroke else 0, stroke_fill=(5, 5, 8))
ct('КИЇВ · 1961', 190, 104, (255, 255, 255))
torn(345, 520, (190, 22, 22)); ct('ДАМБА В БАБИНОМУ ЯРУ', 385, 74, (255, 255, 255), False)
ct('ЩО ПРИХОВАЛИ', 590, 108, (255, 178, 56))
ct('ВІД КИЯН?', 715, 120, (255, 178, 56))
img.save('cover.png')
