import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.space(c, 0.5); m.earth(c, 0.5); m.station(c, W / 2, 1000, 1.1, 0.5)
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('ПОЛЕТІВ ЗІ СРСР', 260, 104, (255, 255, 255))
ct('ПОВЕРНУВСЯ', 390, 120, (255, 178, 56))
ct('КУДИ?', 530, 150, (230, 40, 50))
img.save('cover.png')
