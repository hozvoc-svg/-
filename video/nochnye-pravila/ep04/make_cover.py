"""Shorts cover 1080x1920 from the figure still + big title."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F = '../fonts/RussoOne.ttf'
im = Image.open('stills/banya_hook2.png').convert('RGB').resize((1080, 1920), Image.LANCZOS)
im = ImageEnhance.Brightness(im).enhance(1.2)
d = ImageDraw.Draw(im)
def t(s, size, y, fill, stroke, sw=10):
    f = ImageFont.truetype(F, size); w = d.textlength(s, font=f)
    if w > 1000: f = ImageFont.truetype(F, int(size * 1000 / w)); w = d.textlength(s, font=f)
    d.text(((1080 - w) / 2, y), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
t('НЕ ПОДАВАЙ', 160, 110, (255, 255, 255), (150, 0, 0))
t('ВЕНИК', 160, 290, (255, 255, 255), (150, 0, 0))
t('ПРАВИЛА БАНИ', 120, 1470, (230, 30, 30), (0, 0, 0))
t('ЧАСТЬ 1', 100, 1640, (255, 255, 255), (0, 0, 0), 8)
im.save('out/cover.png'); print('ok')
