"""Thumbnail yt/006 1280x720 — night village polaroid + 3 big words (no people harmed)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from PIL import Image, ImageDraw, ImageFont
D = m.D; c_ = m.cairo
s = c_.ImageSurface(c_.FORMAT_ARGB32, 1920, 1080); c = c_.Context(s)
D.desk(c, 0.0, 1400, 540); m.HT.clear()
m.village(c, 2.0, x=1040, y=150, w=780, h=700, dark=0.4, ring=0.8, label='ЖОВТЕНЬ 1947')
a = m.np.ndarray((1080, 1920, 4), m.np.uint8, s.get_data())[:, :, [2, 1, 0]].astype(m.np.float32)
img = Image.fromarray(D.post(a, 0.0).astype(m.np.uint8)); d = ImageDraw.Draw(img)
fb = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; fm = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'
d.rectangle([70, 110, 860, 200], fill=(8, 8, 8)); d.text((100, 122), "ОПЕРАЦІЯ «ЗАХІД»", font=ImageFont.truetype(fm, 62), fill=(255, 178, 56))
d.text((70, 260), '76 000', font=ImageFont.truetype(fb, 210), fill=(255, 178, 56), stroke_width=12, stroke_fill=(5, 5, 8))
d.text((70, 520), 'ЗА 1 НІЧ', font=ImageFont.truetype(fb, 170), fill=(255, 255, 255), stroke_width=12, stroke_fill=(5, 5, 8))
d.rectangle([70, 740, 960, 780], fill=(190, 30, 26))
d.text((70, 820), 'ХТО ЦЕ СПЛАНУВАВ?', font=ImageFont.truetype(fb, 80), fill=(230, 40, 32), stroke_width=6, stroke_fill=(5, 5, 8))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png')
