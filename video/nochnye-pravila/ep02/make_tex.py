"""Back side of the note: rule 5."""
import random, sys
sys.path.insert(0, '../ep01')
from PIL import Image, ImageDraw, ImageFont
exec(open('../ep01/make_tex.py').read().split('lines=')[0])   # reuse paper()
im = paper(13).transpose(Image.FLIP_LEFT_RIGHT); d = ImageDraw.Draw(im)
f = ImageFont.truetype(F, 88); s1 = '5. Никогда'; s2 = 'не возвращайся.'
for k, s in enumerate((s1, s2)):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, 460 + k * 130), s, font=f, fill=(120, 8, 8))
im.save('tex/note_back.png'); print('ok')
