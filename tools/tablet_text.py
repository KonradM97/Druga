import math, numpy as np
from PIL import Image, ImageDraw, ImageFont
src='C:/Users/konra/Claudia/Druga/frames/P-happyend.png'
out='C:/Users/konra/Claudia/Druga/frames/P-happyend-b.png'
im=Image.open(src).convert('RGB'); a=np.array(im).astype(float)
quad=[(640,830),(839,811),(834,872),(638,889)]
mask=Image.new('L',im.size,0); ImageDraw.Draw(mask).polygon(quad,fill=255)
m=np.array(mask)>0
R,G,B=a[...,0],a[...,1],a[...,2]
XX0=np.mgrid[0:a.shape[0],0:a.shape[1]][1]
skin=(R-B>45)&(R>120)&(R-G>20)&(XX0<662)
lum=a.mean(2)
sat=a.max(2)-a.min(2)
bright=m&(lum>175)&(sat<22)&~skin
ys,xs=np.nonzero(bright)
# fit plane per channel for gentle gradient
A=np.c_[xs,ys,np.ones_like(xs)]
fill=np.zeros_like(a)
H,W=lum.shape; YY,XX=np.mgrid[0:H,0:W]
for c in range(3):
    coef,*_=np.linalg.lstsq(A,a[ys,xs,c],rcond=None)
    fill[...,c]=coef[0]*XX+coef[1]*YY+coef[2]
paint=m&~skin
# soft edge
from PIL import ImageFilter
pm=Image.fromarray((paint*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
pm=np.array(pm)/255.0; pm[skin]=0
a=a*(1-pm[...,None])+fill*pm[...,None]
# noise to match grain
a+=np.random.normal(0,1.5,a.shape)*pm[...,None]
im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
# text
S=4
font=ImageFont.truetype('C:/Windows/Fonts/segoeuisb.ttf' if __import__('os').path.exists('C:/Windows/Fonts/segoeuisb.ttf') else 'C:/Windows/Fonts/seguisb.ttf',15*S)
emo=ImageFont.truetype('C:/Windows/Fonts/seguiemj.ttf',14*S)
lines=[('etyka',True),('moralność',True),('P(doom) = 0%',False)]
font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',13*S)
emo=ImageFont.truetype('C:/Windows/Fonts/seguiemj.ttf',12*S)
cw,ch=190*S,60*S
can=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(can)
for i,(t,chk) in enumerate(lines):
    y=(10+i*19)*S
    d.text((4*S,y),t,font=font,fill=(45,48,52,255),anchor='lm')
    if chk:
        w=d.textlength(t,font=font)
        d.text((4*S+w+5*S,y+2*S),'\u2705',font=emo,embedded_color=True,anchor='lm')
ang=math.degrees(math.atan2(829-811,839-647))
can=can.rotate(ang,resample=Image.BICUBIC,expand=True)
can=can.resize((can.width//S,can.height//S),Image.LANCZOS)
im.paste(can,(650,814),can)
im.save(out)
im.crop((600,670,900,920)).resize((900,750),Image.LANCZOS).save('C:/Users/konra/AppData/Local/Temp/claude/s/689828970425/scratchpad/tab_b.png')
print('ok',ang)
