import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky(c); m.city(c, 1150); m.ground(c, 1150); m.pit(c, 330, 1480, 600, 260, 0.3, 0.8); m.pit(c, 800, 1720, 520, 220, 1.1, 0.8)
g = cairo.LinearGradient(0, 0, 0, 800); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.75, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 800); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct("КАМ'ЯНСЬКЕ", 230, 130, (255, 255, 255))
ct('ЩО ЛЕЖИТЬ', 400, 110, (255, 178, 56))
ct('ПОСЕРЕД МІСТА?', 530, 110, (155, 255, 74))
img.save('cover.png')
