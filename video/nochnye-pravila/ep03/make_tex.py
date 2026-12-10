"""Phone screen textures: the night video (REC 03:07) and the stopped recording."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F = '../fonts/RussoOne.ttf'; W, H = 540, 1170
src = Image.open('../ep01/stills/behind.png').convert('RGB')
sw, sh = src.size; ch = int(sw * H / W)
v = src.crop((0, (sh - ch) // 3, sw, (sh - ch) // 3 + ch)).resize((W, H), Image.LANCZOS)
v = ImageEnhance.Brightness(v).enhance(2.6); v = ImageEnhance.Color(v).enhance(0.3)
d = ImageDraw.Draw(v); f = ImageFont.truetype(F, 44); fs = ImageFont.truetype(F, 34)
d.ellipse((30, 52, 58, 80), fill=(235, 30, 30)); d.text((70, 46), 'REC', font=f, fill=(255, 255, 255))
d.text((W - 190, 50), '03:07', font=f, fill=(255, 255, 255))
d.rectangle((0, H - 60, W, H), fill=(0, 0, 0)); d.rectangle((0, H - 60, int(W * 0.62), H - 52), fill=(235, 30, 30))
v.save('tex/screen_rec.png')
b = Image.new('RGB', (W, H), (8, 8, 10)); d = ImageDraw.Draw(b)
d.rectangle((W // 2 - 40, 420, W // 2 + 40, 500), fill=(235, 30, 30))
for k, s in enumerate(('ЗАПИСЬ', 'ОСТАНОВЛЕНА')):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, 560 + k * 62), s, font=f, fill=(230, 230, 230))
w = d.textlength('03:07', font=fs); d.text(((W - w) / 2, 720), '03:07', font=fs, fill=(150, 150, 150))
b.save('tex/screen_off.png'); print('ok')
