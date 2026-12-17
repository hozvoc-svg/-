"""Cover ua/036: mounds with radiation signs, torn red banner headline."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky(c, m.hx('9AA8B0'), m.hx('E0DCC8'))
c.save(); c.translate(0, 330); m.field(c); [m.mound(c, x, m.GY + 120 + (i % 2) * 40, 1.0, True) for i, x in enumerate([180, 430, 680, 930])]; c.restore()
g = cairo.LinearGradient(0, 0, 0, 950); g.add_color_stop_rgba(0, 0.01, 0.01, 0.02, 0.97); g.add_color_stop_rgba(0.8, 0.01, 0.01, 0.02, 0.8); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 0)
c.set_source(g); c.rectangle(0, 0, W, 950); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(36)
def torn(y0, y1, col):
    pts = [(-10, y0)] + [(x, y0 + random.randint(-14, 10)) for x in range(30, W, 34)] + [(W + 10, y0), (W + 10, y1)]
    pts += [(x, y1 + random.randint(-10, 14)) for x in range(W - 30, 0, -34)] + [(-10, y1)]
    d.polygon(pts, fill=col)
def ct(txt, y, size, fill, stroke=True):
    f = ImageFont.truetype(Fp, size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12) if stroke else 0, stroke_fill=(5, 5, 8))
ct('ЧОРНОБИЛЬ · 1986', 195, 92, (255, 255, 255))
torn(345, 520, (190, 22, 22)); ct('СЕЛО, ЯКОГО НЕМАЄ', 392, 84, (255, 255, 255), False)
ct('ЩО ПІД ЦИМИ', 590, 116, (255, 178, 56))
ct('ПАГОРБАМИ?', 715, 116, (255, 178, 56))
img.save('cover.png')
