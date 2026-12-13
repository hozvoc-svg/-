"""The torn-off bottom of grandpa's note (rule 3), torn top edge -> tex/scrap.png (RGBA)."""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '../fonts/Caveat.ttf'; W, H = 900, 520
random.seed(9); im = Image.new('RGB', (W, H), (214, 196, 158)); d = ImageDraw.Draw(im)
for _ in range(25):
    x, y = random.randint(0, W), random.randint(0, H); r = random.randint(20, 120); c = random.randint(170, 205)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(c + 10, c - 8, c - 45))
im = im.filter(ImageFilter.GaussianBlur(22)); d = ImageDraw.Draw(im)
for _ in range(1800):
    x, y = random.randint(0, W - 1), random.randint(0, H - 1); g = random.randint(140, 195); d.point((x, y), fill=(g, g - 15, g - 50))
# damp stain from the bucket
d.ellipse((520, 260, 980, 640), fill=(150, 125, 90))
im = im.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(im)
ink = (28, 24, 40)
for i, s in enumerate(('    это не я.', 'Молчи и иди', '    к двери спиной.')):
    f = ImageFont.truetype(F, 74 if i else 74); d.text((70, 70 + i * 120), s, font=f, fill=ink)
mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
pts = [(0, H), (W, H)]; x = W
while x > 0:
    pts.append((x, 30 + random.randint(-25, 25))); x -= random.randint(18, 45)
pts.append((0, 30)); md.polygon(pts, fill=255)
im.putalpha(mask); im.save('tex/scrap.png'); print('ok')
