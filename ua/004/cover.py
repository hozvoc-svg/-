import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
F = m.F
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
m.sky_morning(c, 1.0, dark=0.8)
for k in range(4): F.house(c, 150 + k * 260, 1520 + (k % 2) * 10, 210, k != 2, 1.0)
m.mud_wave(c, 520, 1.0, base=1560, height=900)
for k in range(18): circle(c, 480 + k * 9, 720 + abs(k - 9) * 14, 12 + (k % 3) * 4, hx('9C8A70'), 0.9)
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 1); g.add_color_stop_rgba(0.6, 0.02, 0.02, 0.03, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(Fp + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(5, 5, 8))
ct('КИЇВ, 1961', 290, 110, (255, 255, 255))
ct('ЦЕ ПРИХОВУВАЛИ', 420, 104, (255, 178, 56))
ct('ДЕСЯТИЛІТТЯМИ', 540, 104, (230, 40, 50))
img.save('cover.png')
