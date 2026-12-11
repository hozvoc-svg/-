import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.surface(c, 0.5, 900); m.headframe(c, W / 2, 900, 1.2); m.shaft(c, W / 2, 900, 1600); m.trefoil(c, W / 2, 1600, 110)
g = cairo.LinearGradient(0, 0, 0, 800); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.75, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 800); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('ЩО ПІДІРВАЛИ', 220, 110, (255, 255, 255))
ct('НА ГЛИБИНІ', 360, 110, (255, 178, 56))
ct('903 МЕТРИ?', 500, 130, (242, 194, 48))
img.save('cover.png')
