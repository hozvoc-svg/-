"""Cover ua/027: field with x-ray silo and blast door below, torn red banner headline."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky(c, m.hx('6A8AB0'), m.hx('F0D8A0')); m.field(c, 1.0, 1040, True); m.underground(c, 1080); m.silo(c, 300, 1080, 0.85, 1.0, 0.0); m.blast_door(c, 790, 1500, 0.9, 1.0)
g = cairo.LinearGradient(0, 0, 0, 950); g.add_color_stop_rgba(0, 0.01, 0.01, 0.02, 0.97); g.add_color_stop_rgba(0.8, 0.01, 0.01, 0.02, 0.8); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 0)
c.set_source(g); c.rectangle(0, 0, W, 950); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(27)
def torn(y0, y1, col):
    pts = [(-10, y0)] + [(x, y0 + random.randint(-14, 10)) for x in range(30, W, 34)] + [(W + 10, y0), (W + 10, y1)]
    pts += [(x, y1 + random.randint(-10, 14)) for x in range(W - 30, 0, -34)] + [(-10, y1)]
    d.polygon(pts, fill=col)
def ct(txt, y, size, fill, stroke=True):
    f = ImageFont.truetype(Fp, size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12) if stroke else 0, stroke_fill=(5, 5, 8))
ct('КІРОВОГРАДЩИНА', 195, 92, (255, 255, 255))
torn(345, 520, (190, 22, 22)); ct('ЩО ПІД ЦИМ ПОЛЕМ?', 385, 90, (255, 255, 255), False)
ct('КНОПКА, ЯКА МОГЛА', 590, 96, (255, 178, 56))
ct('ПОЧАТИ ВІЙНУ', 715, 112, (255, 178, 56))
img.save('cover.png')
