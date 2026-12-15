import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.night(c, 2.0); m.bay(c, 2.0)
c.save(); c.translate(1300, m.WY + 10); c.rotate(0.08); c.translate(-1300, -(m.WY + 10)); m.N.ship(c, 1300, m.WY + 10, 1.0, 2.0, hole=1.0); c.restore()
c.rectangle(0, m.WY + 50, W, H); m.fill(c, m.hx('0E2238'), 0.85)
g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.92); g.add_color_stop_rgba(0.6, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0.05)
c.set_source(g); c.paint()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(4)
def tx(s, y, size, col, x=90, stroke=True): d.text((x, y), s, font=ImageFont.truetype(Fp, size), fill=col, stroke_width=size // 12 if stroke else 0, stroke_fill=(5, 5, 8))
tx('СЕВАСТОПОЛЬ · 1955', 120, 130, (255, 255, 255))
y0, y1 = 330, 520
pts = [(-10, y0)] + [(x, y0 + random.randint(-16, 10)) for x in range(30, 1500, 40)] + [(1500, y0), (1540, (y0 + y1) // 2), (1500, y1)]
pts += [(x, y1 + random.randint(-10, 16)) for x in range(1460, 0, -40)] + [(-10, y1)]
d.polygon(pts, fill=(190, 22, 22)); tx('ЛІНКОР ПЕРЕВЕРНУВСЯ', 365, 106, (255, 255, 255), stroke=False)
tx('ХТО СТУКАВ', 600, 150, (255, 178, 56)); tx('ЗСЕРЕДИНИ?', 790, 150, (255, 178, 56))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png')
