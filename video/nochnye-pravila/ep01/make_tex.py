"""Paper textures for the note: note_a (rule 4 blacked out), note_b (rule 4 readable through the scribble)."""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='../fonts/Caveat.ttf'
W,H=900,1200
def paper(seed):
    random.seed(seed); im=Image.new('RGB',(W,H),(226,212,178)); d=ImageDraw.Draw(im)
    for _ in range(40):  # stains / fibres
        x,y=random.randint(0,W),random.randint(0,H); r=random.randint(20,140)
        c=random.randint(185,215); d.ellipse((x-r,y-r,x+r,y+r),fill=(c+10,c-5,c-40))
    im=im.filter(ImageFilter.GaussianBlur(25)); d=ImageDraw.Draw(im)
    for _ in range(3000):
        x,y=random.randint(0,W-1),random.randint(0,H-1); g=random.randint(150,200); d.point((x,y),fill=(g,g-15,g-50))
    return im
lines=[('ПРАВИЛА',95),('1. В 3:07 постучат в окно.',62),('    Не смотри.',62),('2. Мой голос за дверью —',62),('    не отвечай. Я в городе.',62),('3. Печь не гаси до утра.',62),('4. Если печь погасла —',62),('    он уже внутри.',62)]
for name,scr in (('note_a',1.0),('note_b',0.35)):
    im=paper(7); d=ImageDraw.Draw(im); y=90
    ink=(25,22,40)
    for i,(s,sz) in enumerate(lines):
        f=ImageFont.truetype(F,sz); x=70 if i else (W-d.textlength(s,font=f))/2
        d.text((x,y),s,font=f,fill=ink); y+=sz*1.45 if i else 150
        if i==5: y4=y
    # scribble over rule 4
    random.seed(3); pts=[]
    for k in range(70):
        pts.append((random.randint(60,840), y4+random.randint(5,190)))
    col=tuple(int(c) for c in ink)
    for a,b in zip(pts,pts[1:]):
        d.line([a,b],fill=col,width=int(10*scr)+2)
    if name=='note_b':  # moonlight: ink of rule 4 shows through
        for i,(s,sz) in enumerate(lines[6:]):
            f=ImageFont.truetype(F,sz+10); d.text((70,y4+i*sz*1.45-4),s,font=f,fill=(150,8,8),stroke_width=1,stroke_fill=(150,8,8))
    im.save(f'tex/{name}.png')
print('ok')
