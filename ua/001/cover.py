import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 2.0
c.save(); c.translate(0, 250)
m.sky(c, t, glow=0.9); m.smoke(c, W / 2, 1080, t); m.flame(c, W / 2, 1265, 980, 400, t); m.steppe(c); m.derrick(c, W / 2, 1290, 330)
c.restore()
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.02, 0.04, 1); g.add_color_stop_rgba(1, 0.02, 0.02, 0.04, 0)
c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
m.trefoil(c, 880, 900, 80, 1.0)
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); F = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(F + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(10, 8, 14))
ct('АТОМНИЙ ВИБУХ', 300, 112, (255, 255, 255))
ct('НА ХАРКІВЩИНІ', 430, 112, (255, 178, 56))
ct('1972', 570, 150, (230, 40, 50))
img.save('cover.png')
