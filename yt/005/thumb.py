"""Thumbnail yt/005 1280x720 — dossier desk, folder, 3 big words."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as m
from PIL import Image, ImageDraw, ImageFont
D = m.D; c_ = m.cairo
s = c_.ImageSurface(c_.FORMAT_ARGB32, 1920, 1080); c = c_.Context(s)
D.desk(c, 0.0, 1300, 540); m.HT.clear()
D.folder(c, 1150, 260, 640, 700, 0.0, num='1986-04', rot=0.04, open_p=0)
a = m.np.ndarray((1080, 1920, 4), m.np.uint8, s.get_data())[:, :, [2, 1, 0]].astype(m.np.float32)
img = Image.fromarray(D.post(a, 0.0).astype(m.np.uint8)); d = ImageDraw.Draw(img)
fb = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; fm = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'
d.rectangle([80, 110, 820, 200], fill=(8, 8, 8)); d.text((110, 122), "ПРИПʼЯТЬ · 1986", font=ImageFont.truetype(fm, 62), fill=(255, 178, 56))
d.text((80, 260), '36 ГОДИН', font=ImageFont.truetype(fb, 190), fill=(255, 178, 56), stroke_width=12, stroke_fill=(5, 5, 8))
d.text((80, 500), 'МОВЧАННЯ', font=ImageFont.truetype(fb, 170), fill=(255, 255, 255), stroke_width=12, stroke_fill=(5, 5, 8))
d.rectangle([80, 720, 1000, 760], fill=(190, 30, 26))
d.text((80, 800), 'ЧОМУ МІСТУ НЕ СКАЗАЛИ?', font=ImageFont.truetype(fb, 72), fill=(230, 40, 32), stroke_width=6, stroke_fill=(5, 5, 8))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png'); img.resize((1280, 720)).convert('RGB').save('thumb.jpg', quality=90)
