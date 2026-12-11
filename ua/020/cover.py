"""Cover ua/020: owner's AI still + headline on a torn red banner (new cover style)."""
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920
img = Image.open(os.path.join(HERE, 'img', '1.jpg')).convert('RGB').resize((W, H), Image.LANCZOS)
sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
for y in range(900): ds.line([(0, y), (W, y)], fill=int(170 * (1 - y / 900)))
img = Image.composite(Image.new('RGB', (W, H), (4, 4, 6)), img, sh)
d = ImageDraw.Draw(img); Fp = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; random.seed(20)
def torn(y0, y1, col):
    pts = [(-10, y0 + random.randint(-8, 8))] + [(x, y0 + random.randint(-14, 10)) for x in range(30, W, 34)] + [(W + 10, y0)]
    pts += [(W + 10, y1)] + [(x, y1 + random.randint(-10, 14)) for x in range(W - 30, 0, -34)] + [(-10, y1)]
    d.polygon(pts, fill=col)
def ct(txt, y, size, fill, stroke=True):
    f = ImageFont.truetype(Fp, size); w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=max(6, size // 12) if stroke else 0, stroke_fill=(5, 5, 8))
ct('ХАРКІВ · 1972', 190, 96, (255, 255, 255))
torn(345, 520, (190, 22, 22)); ct('ЛІТАК «УКРАЇНА»', 375, 100, (255, 255, 255), False)
ct('ЧОМУ ЇХ ПРИБРАЛИ', 590, 96, (255, 178, 56))
ct('НАЗАВЖДИ?', 710, 120, (255, 178, 56))
img.save(os.path.join(HERE, 'cover.png'))
