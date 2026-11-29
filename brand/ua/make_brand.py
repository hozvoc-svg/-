"""Brand kit for the Ukrainian channel «Засекречено»: profile photo + highlight covers."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ua', '001'))
import cairo, numpy as np
from PIL import Image
import film as F
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def paper_bg(c, w, h):
    g = cairo.RadialGradient(w / 2, h / 2, 0, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgb(0, *F.hx('2A2420')); g.add_color_stop_rgb(1, *F.hx('0A0807'))
    c.set_source(g); c.paint()

def grain(img, amt=10):
    a = np.asarray(img).astype(np.float32)
    a += np.random.default_rng(2).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def to_img(surf):
    buf = np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, surf.get_data())
    return Image.fromarray(buf[:, :, [2, 1, 0]].copy())

# ---- profile photo: red rubber stamp with a big «З» and a keyhole-like trefoil hint ----
S = 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(surf)
paper_bg(c, S, S)
c.translate(S / 2, S / 2); c.rotate(-0.12)
red = F.SOV_RED
c.set_line_width(34); c.set_source_rgb(*red); c.arc(0, 0, 380, 0, 2 * math.pi); c.stroke()
c.set_line_width(10); c.arc(0, 0, 320, 0, 2 * math.pi); c.stroke()
c.rotate(0.12)
# keyhole with light leaking out = hidden truth
g = cairo.RadialGradient(0, -40, 0, 0, -40, 300); g.add_color_stop_rgba(0, *F.FIRE2, 0.55); g.add_color_stop_rgba(1, *F.FIRE, 0)
c.set_source(g); c.arc(0, -40, 300, 0, 2 * math.pi); c.fill()
F.circle(c, 0, -70, 110, F.hx('0A0807'))
c.move_to(-60, -20); c.line_to(-110, 200); c.line_to(110, 200); c.line_to(60, -20); c.close_path(); F.fill(c, F.hx('0A0807'))
F.circle(c, 0, -70, 78, F.FIRE2)
c.move_to(-38, -30); c.line_to(-75, 165); c.line_to(75, 165); c.line_to(38, -30); c.close_path(); F.fill(c, F.FIRE2)
F.circle(c, 0, -70, 40, F.FIRE, 0.6)
# curved micro text around the ring
txt = 'ЗАСЕКРЕЧЕНО • РЕАЛЬНІ ІСТОРІЇ • ЗАСЕКРЕЧЕНО • РЕАЛЬНІ ІСТОРІЇ • '
F.font(c, 40)
total = sum(c.text_extents(ch).x_advance for ch in txt)
ang = -math.pi / 2 - (total / 352) / 2
for ch in txt:
    adv = c.text_extents(ch).x_advance
    c.save(); c.rotate(ang + adv / 352 / 2); c.translate(0, -352 + 15); c.move_to(-adv / 2, 0)
    c.set_source_rgb(*F.PAPER); c.show_text(ch); c.restore()
    ang += adv / 352
grain(to_img(surf), 12).save('profile_photo.png')

# ---- highlight covers (9:16, icon in the centre circle) ----
def cover(name, draw):
    W, H = 1080, 1920
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    paper_bg(c, W, H)
    c.set_line_width(14); c.set_source_rgb(*F.SOV_RED); c.arc(W / 2, H / 2, 330, 0, 2 * math.pi); c.stroke()
    c.save(); c.translate(W / 2, H / 2); draw(c); c.restore()
    grain(to_img(surf), 10).save(f'highlight_{name}.png')

def d_secrets(c):  # stamped folder
    F.rrect(c, -190, -140, 380, 280, 18); F.fill(c, F.PAPER)
    F.rrect(c, -190, -175, 160, 60, 14); F.fill(c, F.PAPER)
    c.rotate(-0.2); F.font(c, 54); e = c.text_extents('ТАЄМНО')
    c.set_line_width(7); c.set_source_rgb(*F.SOV_RED); F.rrect(c, -e.width / 2 - 20, -45, e.width + 40, 90, 10); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.show_text('ТАЄМНО')
def d_ussr(c): F.trefoil(c, 0, 0, 170, 1.0)
def d_space(c):  # rocket
    c.move_to(0, -230); c.curve_to(90, -120, 90, 60, 60, 150); c.line_to(-60, 150); c.curve_to(-90, 60, -90, -120, 0, -230); F.fill(c, F.PAPER)
    F.circle(c, 0, -60, 40, F.hx('4CC9F0'))
    c.move_to(-60, 60); c.line_to(-130, 170); c.line_to(-60, 150); F.fill(c, F.SOV_RED)
    c.move_to(60, 60); c.line_to(130, 170); c.line_to(60, 150); F.fill(c, F.SOV_RED)
    c.move_to(-40, 150); c.line_to(0, 250); c.line_to(40, 150); F.fill(c, F.FIRE)
def d_ukraine(c):  # embroidery-style rhombus ornament
    def rh(x, y, r, col):
        c.move_to(x, y - r); c.line_to(x + r, y); c.line_to(x, y + r); c.line_to(x - r, y); c.close_path(); F.fill(c, col)
    rh(0, 0, 200, F.SOV_RED); rh(0, 0, 140, F.hx('0A0807')); rh(0, 0, 95, F.SOV_RED); rh(0, 0, 40, F.hx('0A0807'))
    for dx, dy in ((0, -200), (200, 0), (0, 200), (-200, 0)): rh(dx * 1.0, dy * 1.0, 38, F.hx('0A0807'))
def d_disaster(c): F.flame(c, 0, 200, 420, 260, 1.3)
for n, f in [('secrets', d_secrets), ('ussr', d_ussr), ('space', d_space), ('ukraine', d_ukraine), ('disasters', d_disaster)]:
    cover(n, f)
print('ok')
