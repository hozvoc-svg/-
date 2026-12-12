"""Banya rules note (grandpa's handwriting), bottom torn off where rule 3 was -> tex/banya_note.png (RGBA)."""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '../fonts/Caveat.ttf'; W, H = 900, 1200
random.seed(4); im = Image.new('RGB', (W, H), (222, 206, 170)); d = ImageDraw.Draw(im)
for _ in range(45):
    x, y = random.randint(0, W), random.randint(0, H); r = random.randint(20, 150); c = random.randint(180, 212)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(c + 10, c - 8, c - 45))
im = im.filter(ImageFilter.GaussianBlur(25)); d = ImageDraw.Draw(im)
for _ in range(3500):
    x, y = random.randint(0, W - 1), random.randint(0, H - 1); g = random.randint(140, 195); d.point((x, y), fill=(g, g - 15, g - 50))
ink = (28, 24, 40)
lines = [('ПРАВИЛА БАНИ', 92), ('1. Оставь ведро воды', 64), ('    и веник. Это не для тебя.', 64),
         ('2. На верхнюю полку', 64), ('    не садись. Она занята.', 64), ('3. Если позовёт моим', 64), ('    голосом —', 64)]
y = 90
for i, (s, sz) in enumerate(lines):
    f = ImageFont.truetype(F, sz); x = 70 if i else (W - d.textlength(s, font=f)) / 2
    d.text((x, y), s, font=f, fill=ink); y += sz * 1.45 if i else 150
# torn edge: cuts right through rule 3, only the tops of its letters stay
mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
pts = [(0, 0), (W, 0)]; yt = 790; x = W
while x > 0:
    pts.append((x, yt + random.randint(-28, 28))); x -= random.randint(18, 45)
pts.append((0, yt)); md.polygon(pts, fill=255)
# rusty nail hole at top
d.ellipse((W / 2 - 14, 30, W / 2 + 14, 58), fill=(60, 35, 20))
im.putalpha(mask); im.save('tex/banya_note.png'); print('ok')
