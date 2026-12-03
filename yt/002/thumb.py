import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.Y.sky_l(c, 1.0, glow=0.9, gx=1450); m.Y.ground(c)
m.Y.fire_rig(c, 1.0, 1450, 620, 280)
m.F.trefoil(c, 1720, 200, 100, 0.9, col=hx('7CFF6B'))
g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.92); g.add_color_stop_rgba(0.6, 0, 0, 0, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
c.set_source(g); c.paint()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
def tx(s, y, size, col): d.text((90, y), s, font=ImageFont.truetype(Fp, size), fill=col, stroke_width=size // 12, stroke_fill=(5, 5, 8))
tx('6 КАТАСТРОФ', 170, 170, (255, 255, 255))
tx('ЯКІ ПРИХОВАЛИ', 380, 130, (255, 178, 56))
tx('В УКРАЇНІ', 560, 130, (230, 40, 50))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png')
