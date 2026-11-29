"""Long-video thumbnail 1280x720: brushing half | washing half + big titles."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='../fonts/Fredoka-Bold.ttf'; V='out/bopi_healthy_habits_songs.mp4'
def grab(t,p): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',V,'-frames:v','1',p],check=True); return Image.open(p).convert('RGB')
def grabs(v,t,p): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',v,'-frames:v','1',p],check=True); return Image.open(p).convert('RGB')
a=grabs('../ep01-brush/shots/W_S3.mp4',2.0,'tmp/th_a.png'); b=grabs('../ep02-wash/shots/W_S3.mp4',2.0,'tmp/th_b.png')
W,H=1280,720
def crop(im,cx):  # take a 640x720-ratio slice centred on cx (fraction)
    w=int(im.height*640/720); x=int(im.width*cx-w/2); x=max(0,min(im.width-w,x))
    return im.crop((x,0,x+w,im.height)).resize((640,720),Image.LANCZOS)
img=Image.new('RGB',(W,H)); img.paste(crop(a,0.48),(0,0)); img.paste(crop(b,0.5),(640,0))
d=ImageDraw.Draw(img)
d.polygon([(628,0),(652,0),(652,720),(628,720)],fill=(255,255,255))
def txt(s,size,xy,fill,stroke,sw=10,anchor='mm'):
    f=ImageFont.truetype(F,size); d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke,anchor=anchor)
txt('BRUSH!',120,(320,95),(255,255,255),(70,110,230))
txt('WASH!',120,(960,95),(255,255,255),(230,70,140))
# bottom badge
f=ImageFont.truetype(F,62); s='HEALTHY HABITS SONGS'
bw=d.textlength(s,font=f)+70; x0=(W-bw)/2
d.rounded_rectangle((x0,600,x0+bw,690),radius=45,fill=(255,150,30),outline=(255,255,255),width=6)
d.text((W/2,646),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(150,60,0),anchor='mm')
img.save('out/thumbnail.png'); img.save('tmp/thumb_preview.jpg',quality=85); print('ok')
