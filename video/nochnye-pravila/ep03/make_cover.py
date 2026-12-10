"""Shorts cover 1080x1920 from the hook still + big title."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F = '../fonts/RussoOne.ttf'
im = Image.open('stills/phone_close.png').convert('RGB').resize((1080, 1920), Image.LANCZOS)
im = ImageEnhance.Brightness(im).enhance(1.15)
d = ImageDraw.Draw(im)
def t(s, size, y, fill, stroke, sw=10):
    f = ImageFont.truetype(F, size); w = d.textlength(s, font=f)
    if w > 1000: f = ImageFont.truetype(F, int(size * 1000 / w)); w = d.textlength(s, font=f)
    d.text(((1080 - w) / 2, y), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
t('ОН БЫЛ ЗА МНОЙ', 150, 120, (255, 255, 255), (150, 0, 0))
t('ЧАСТЬ 3 · ФИНАЛ', 120, 1440, (230, 30, 30), (0, 0, 0))
t('ДОМ ЗА $5', 100, 1620, (255, 255, 255), (0, 0, 0), 8)
im.save('out/cover.png'); print('ok')
