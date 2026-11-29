import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from engine import *
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 2.0
m.sky(c, t, glow=0.7); m.smoke(c, W / 2, 1300, t); m.flame(c, W / 2, 1700, 520, 260, t); m.steppe(c, 1700)
# stamped secret folder, only a corner of the truth visible
c.save(); c.translate(W / 2, 1150); c.rotate(-0.06)
rrect(c, -380, -260, 760, 520, 10); fill(c, m.PAPER)
for k in range(6):
    rrect(c, -320, -170 + k * 62, 560 - (k % 3) * 90, 40, 4); fill(c, m.INK)
c.restore()
m.stamp(c, W / 2, 1150, 1.0, 'ЦІЛКОМ ТАЄМНО', m.SOV_RED, 74, -0.14)
g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.02, 0.04, 1); g.add_color_stop_rgba(1, 0.02, 0.02, 0.04, 0)
c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
d = ImageDraw.Draw(img); F = '/usr/share/fonts/opentype/inter/'
def ct(txt, y, size, fill):
    f = ImageFont.truetype(F + 'Inter-Black.otf', size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill=(10, 8, 14))
ct('ЩО СТАЛОСЯ', 330, 124, (255, 255, 255))
ct('ПІД ХАРКОВОМ', 470, 124, (255, 178, 56))
ct('У 1972?', 610, 150, (230, 40, 50))
img.save('cover_teaser.png')
