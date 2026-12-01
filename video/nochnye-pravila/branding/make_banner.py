"""YouTube banner 2560x1440. Text sits inside the 1546x423 safe area (visible on every device)."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np
F = 'fonts/RussoOne.ttf'
src = Image.open('ep01/stills/W_house_ext.png').convert('RGB')
W, H = 2560, 1440
im = src.resize((W, int(src.height * W / src.width)), Image.LANCZOS)
if im.height < H: im = src.resize((int(src.width * H / src.height), H), Image.LANCZOS)
x0 = (im.width - W) // 2; y0 = (im.height - H) // 2; im = im.crop((x0, y0, x0 + W, y0 + H))
im = ImageEnhance.Brightness(im).enhance(0.8)
# darken the middle band behind the text
f = np.asarray(im, np.float32); yy = np.arange(H)[:, None, None]
band = np.exp(-((yy - H / 2) / 260) ** 2) * 0.55; f *= (1 - band)
im = Image.fromarray(f.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
def text(s, size, cy, fill, stroke, sw):
    fo = ImageFont.truetype(F, size); w = d.textlength(s, font=fo)
    d.text(((W - w) / 2, cy - size * 0.6), s, font=fo, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return w
# logo: НОЧНЫЕ (white) ПРАВИЛА (red)
fo = ImageFont.truetype(F, 128); a = 'НОЧНЫЕ '; b = 'ПРАВИЛА'
wa, wb = d.textlength(a, font=fo), d.textlength(b, font=fo); x = (W - wa - wb) / 2; y = H / 2 - 175
d.text((x, y), a, font=fo, fill=(245, 245, 245), stroke_width=8, stroke_fill=(0, 0, 0))
d.text((x + wa, y), b, font=fo, fill=(225, 25, 25), stroke_width=8, stroke_fill=(0, 0, 0))
text('Нарушишь правило — не доживёшь до утра', 52, H / 2 + 55, (235, 235, 235), (0, 0, 0), 5)
text('НОВЫЕ ИСТОРИИ КАЖДЫЙ ДЕНЬ В 19:00 МСК', 40, H / 2 + 130, (225, 40, 40), (0, 0, 0), 4)
im.save('branding/banner.png')
# preview of what phones show (safe area) for QA
im.crop(((W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2)).save('branding/banner_safe_preview.jpg')
print('ok')
