import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky_l(c, 1.0, glow=1.0, gx=1350); m.ground(c)
m.fire_rig(c, 1.0, 1350, 700, 300)
F = m.F; F.trefoil(c, 1350, 330, 110, 0.95)
g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.9); g.add_color_stop_rgba(0.6, 0, 0, 0, 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
c.set_source(g); c.paint()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
def tx(s, y, size, col):
    d.text((90, y), s, font=ImageFont.truetype(Fp, size), fill=col, stroke_width=size // 12, stroke_fill=(5, 5, 8))
tx('АТОМНА БОМБА', 200, 150, (255, 255, 255))
tx('ПРОТИ ПОЖЕЖІ', 380, 150, (255, 178, 56))
tx('ЩО ПІШЛО НЕ ТАК?', 600, 120, (230, 40, 50))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png'); img.save('cover_full.png')
