import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.seaside(c, 0.5)
for k, col in enumerate([m.RED, hx('E8B020'), hx('2A8A5A'), m.RED]): m.umbrella(c, 150 + k * 260, 1500 + (k % 2) * 60, col)
m.barrier(c, 120, 1060, 1.0)
g = cairo.LinearGradient(0, 0, 0, 800); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.75, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 800); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('ОДЕСА 1970', 230, 140, (255, 255, 255))
ct('ЧОМУ МІСТО', 410, 110, (255, 178, 56))
ct('ЗАЧИНИЛИ?', 540, 120, (230, 40, 50))
img.save('cover.png')
