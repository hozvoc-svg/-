"""Thumbnail yt/008: church of Husyntsi on its island in the Kaniv reservoir (reconstruction) + «МІСТА ПІД ВОДОЮ»."""
import os, sys, math
sys.argv = ['x', 'nop']
import film as F
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = F.W, F.H

def stone_church(c, x, base, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    WL = (0.9, 0.88, 0.82); SH = (0.7, 0.68, 0.64); GR = (0.25, 0.42, 0.36)
    c.rectangle(-170, -190, 340, 190); F.fill(c, WL)          # нава
    c.rectangle(-170, -190, 60, 190); F.fill(c, SH)
    c.rectangle(-70, -300, 140, 110); F.fill(c, WL)            # барабан
    c.move_to(-90, -300); c.curve_to(-90, -400, 90, -400, 90, -300); c.close_path(); F.fill(c, GR)
    c.set_source_rgb(0.95, 0.75, 0.3); c.set_line_width(6); c.move_to(0, -375); c.line_to(0, -450); c.move_to(-20, -425); c.line_to(20, -425); c.stroke()
    c.rectangle(190, -260, 90, 260); F.fill(c, WL)              # дзвіниця
    c.move_to(175, -260); c.line_to(235, -340); c.line_to(295, -260); c.close_path(); F.fill(c, GR)
    for wx in (-130, -40, 50, 120):
        c.move_to(wx, -60); c.line_to(wx, -130); c.arc(wx + 17, -130, 17, math.pi, 0); c.line_to(wx + 34, -60); c.close_path(); F.fill(c, (0.18, 0.2, 0.24))
    c.restore()

def scene(c, t=3.0):
    F.sky(c, t, 1.3); F.water(c, t, 640)
    c.arc(W * 0.9, H * 0.12, 60, 0, 6.283); F.fill(c, F.NIGHT)
    c.move_to(560, 700); c.curve_to(700, 590, 1300, 590, 1440, 700); c.close_path(); F.fill(c, (0.2, 0.22, 0.15))
    stone_church(c, 980, 650, 0.95)
    c.push_group(); c.save(); c.translate(0, 1300); c.scale(1, -0.55); c.translate(0, -650 + 650 * 0)
    stone_church(c, 980, 650, 0.95); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(0.0)
    c.save(); c.translate(0, 650 + 650 * 0.55); c.scale(1, -0.55); stone_church(c, 980, 650, 0.95); c.restore()
    c.rectangle(0, 655, W, 500); c.set_source_rgba(0.07, 0.15, 0.22, 0.72); c.fill()
    F.water(c, t, 655, 0.35)

if __name__ == '__main__':
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); scene(c)
    g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.rectangle(0, 0, W, 420); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, [2, 1, 0]]
    img = Image.fromarray(a.copy()); d = ImageDraw.Draw(img)
    f = ImageFont.truetype(F.FB, 170); txt = 'МІСТА ПІД ВОДОЮ'; w = f.getlength(txt)
    d.text(((W - w) / 2, 70), txt, font=f, fill=(255, 190, 70), stroke_width=10, stroke_fill=(5, 5, 10))
    fs = ImageFont.truetype(F.FS, 38); d.text((40, H - 70), 'РЕКОНСТРУКЦІЯ', font=fs, fill=(235, 235, 235), stroke_width=3, stroke_fill=(0, 0, 0))
    img.save('thumb_full.png'); img.resize((1280, 720), Image.LANCZOS).save('thumb.png')
    img.resize((1280, 720), Image.LANCZOS).convert('RGB').save('thumb.jpg', quality=90)
    print('ok')
