"""Thumbnail yt/007 1280x720 — exploding cathedral polaroid + big words (no people)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = ['x']
import film as m
from PIL import Image, ImageDraw, ImageFont
D = m.D; c_ = m.cairo
s = c_.ImageSurface(c_.FORMAT_ARGB32, 1920, 1080); c = c_.Context(s)
D.desk(c, 0.0, 1400, 540); m.HT.clear()
m.pol(c, 0.0, 'КИЇВ · 1934–1941', lambda w, h: (m.ground(c, w, h), m.church(c, w / 2, h * 0.82, 0.95, wall=m.BLUE, boom=0.12)), x=1040, y=150, w=780, h=700)
a = m.np.ndarray((1080, 1920, 4), m.np.uint8, s.get_data())[:, :, [2, 1, 0]].astype(m.np.float32)
img = Image.fromarray(D.post(a, 0.0).astype(m.np.uint8)); d = ImageDraw.Draw(img)
fb = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; fm = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'
d.rectangle([70, 110, 760, 200], fill=(8, 8, 8)); d.text((100, 122), "КИЇВ · 1934–1941", font=ImageFont.truetype(fm, 62), fill=(255, 178, 56))
d.text((70, 260), '800 РОКІВ', font=ImageFont.truetype(fb, 170), fill=(255, 178, 56), stroke_width=12, stroke_fill=(5, 5, 8))
d.text((70, 500), 'ЗА 1 ДЕНЬ', font=ImageFont.truetype(fb, 170), fill=(255, 255, 255), stroke_width=12, stroke_fill=(5, 5, 8))
d.rectangle([70, 740, 960, 780], fill=(190, 30, 26))
d.text((70, 820), 'ХТО НИЩИВ ХРАМИ?', font=ImageFont.truetype(fb, 80), fill=(230, 40, 32), stroke_width=6, stroke_fill=(5, 5, 8))
img.resize((1280, 720), Image.LANCZOS).save('thumb.png')
img.resize((1280, 720), Image.LANCZOS).convert('RGB').save('thumb.jpg', quality=90)
