import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.field(c, 0.5, sky_top=hx('8A6A4A'), sky_bot=hx('E8C08A')); m.mushroom(c, W / 2, 1400, 0.75, 0.5); m.trenches(c, 0.5, rows=2, y0=1550)
g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.75, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 760); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('АТОМНА БОМБА', 240, 120, (255, 255, 255))
ct('ПОРУЧ ІЗ ВЛАСНИМИ', 390, 86, (255, 178, 56))
ct('СОЛДАТАМИ?', 510, 120, (230, 40, 50))
img.save('cover.png')
