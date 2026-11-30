import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
F = m.F
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.roof_bg(c, 0.5, 1.3)
m.rover(c, 800, 1600, 0.8, 0.5, sparks=0.8, dead=True)
for k, x in enumerate((170, 420)): m.soldier(c, x, 1660, 0.75, k, 0.3)
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.6, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('ЧОРНОБИЛЬ, 1986', 290, 100, (255, 255, 255))
ct('РОБОТИ ЗЛАМАЛИСЯ.', 425, 80, (255, 178, 56))
ct('ХТО ПІШОВ ЗАМІСТЬ', 530, 92, (124, 255, 107))
ct('НИХ?', 640, 120, (230, 40, 50))
img.save('cover.png')
