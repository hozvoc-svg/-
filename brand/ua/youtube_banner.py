"""YouTube channel banner for «Засекречено» (2560x1440, safe area 1546x423 in the middle)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
import importlib.util as _iu
sp = _iu.spec_from_file_location('film001', os.path.join(HERE, '..', '..', 'ua', '001', 'film.py'))
F = _iu.module_from_spec(sp); sp.loader.exec_module(F)
os.chdir(HERE)
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 2560, 1440
SX, SY, SW, SH = (W - 1546) // 2, (H - 423) // 2, 1546, 423
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
g = cairo.RadialGradient(W / 2, H / 2, 0, W / 2, H / 2, 1500)
g.add_color_stop_rgb(0, *F.hx('2A221E')); g.add_color_stop_rgb(1, *F.hx('07060A')); c.set_source(g); c.paint()
# scattered secret papers with redaction bars (background texture)
random.seed(7)
for k in range(16):
    x = random.uniform(-100, W); y = random.uniform(-100, H); r = random.uniform(-0.3, 0.3)
    c.save(); c.translate(x, y); c.rotate(r)
    F.rrect(c, -230, -300, 460, 600, 6); F.fill(c, F.PAPER, 0.06)
    for j in range(8):
        F.rrect(c, -190, -230 + j * 60, random.uniform(150, 360), 30, 4); F.fill(c, F.INK, 0.10)
    c.restore()
# warm glow behind the title
rg = cairo.RadialGradient(W / 2 + 200, H / 2, 0, W / 2 + 200, H / 2, 900)
rg.add_color_stop_rgba(0, *F.EMBER, 0.28); rg.add_color_stop_rgba(1, *F.EMBER, 0); c.set_source(rg); c.paint()
# keyhole emblem on the left of the safe area
kx, ky = SX + 190, H / 2
F.circle(c, kx, ky, 175, F.hx('0A0807'))
c.set_line_width(14); c.set_source_rgb(*F.SOV_RED); c.arc(kx, ky, 175, 0, 2 * math.pi); c.stroke()
gl = cairo.RadialGradient(kx, ky - 20, 0, kx, ky - 20, 160); gl.add_color_stop_rgba(0, *F.FIRE2, 0.5); gl.add_color_stop_rgba(1, *F.FIRE, 0)
c.set_source(gl); c.arc(kx, ky, 170, 0, 2 * math.pi); c.fill()
F.circle(c, kx, ky - 35, 52, F.FIRE2)
c.move_to(kx - 26, ky - 10); c.line_to(kx - 52, ky + 100); c.line_to(kx + 52, ky + 100); c.line_to(kx + 26, ky - 10); c.close_path(); F.fill(c, F.FIRE2)
# rubber stamp title
F.stamp(c, SX + 960, SY + 150, 1.0, 'ЗАСЕКРЕЧЕНО', F.SOV_RED, 138, -0.04, True)
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
img = buf[:, :, [2, 1, 0]].astype(np.float32)
img += np.random.default_rng(3).normal(0, 8, (H, W))[..., None]
img = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(img); fp = '/usr/share/fonts/opentype/inter/'
def t(txt, x, y, size, fill, font='Inter-Black.otf'):
    f = ImageFont.truetype(fp + font, size); w = d.textlength(txt, font=f)
    d.text((x - w / 2, y), txt, font=f, fill=fill, stroke_width=max(3, size // 14), stroke_fill=(8, 6, 8))
t('Реальні історії, які від нас приховували', SX + 940, SY + 270, 60, (240, 230, 210), 'Inter-Bold.otf')
t('ТАЄМНИЦІ   •   КАТАСТРОФИ   •   ЗАБУТА ІСТОРІЯ', SX + 940, SY + 350, 40, (255, 178, 56), 'Inter-Bold.otf')
img.save('youtube_banner.png')
# preview with safe-area guides
p = img.copy(); dd = ImageDraw.Draw(p)
dd.rectangle([SX, SY, SX + SW, SY + SH], outline=(0, 255, 0), width=6)
dd.rectangle([(W - 2560) // 2, (H - 423) // 2, W, (H + 423) // 2], outline=(0, 160, 255), width=3)
p.resize((1280, 720)).save('/tmp/claude-0/-home-user--/95675b9c-ce2d-5b74-8bcb-dc8c365a1eb1/scratchpad/banner_preview.png')
print('ok')
