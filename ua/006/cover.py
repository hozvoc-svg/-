import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.crypt_bg(c, 0.5); m.sarcophagus(c, W / 2, 1300, 1.0, 0.5, glow=0.8)
m.candle(c, 150, 1100, 0.5, 1); m.candle(c, W - 150, 1100, 0.5, 2)
g = cairo.LinearGradient(0, 0, 0, 950); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.7, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 950); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('ЛЕЖИТЬ 140 РОКІВ', 300, 96, (255, 255, 255))
ct('ЯК ЖИВИЙ', 430, 130, (224, 176, 74))
ct('ХТО ЦЕ?', 600, 130, (230, 40, 50))
img.save('cover.png')
