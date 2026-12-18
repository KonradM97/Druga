# Replace the whole tablet screen in P-happyend with three lines of text (no emoji).
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src='C:/Users/konra/Claudia/Druga/frames/P-happyend.png'
out='C:/Users/konra/Claudia/Druga/frames/P-happyend-c.png'
im=Image.open(src).convert('RGB'); a=np.array(im).astype(float)
H,W=a.shape[:2]; YY,XX=np.mgrid[0:H,0:W]
TL,TR,BR,BL=(660,713),(875,698),(838,873),(634,896)   # screen corners (orig px)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon([TL,TR,BR,BL],fill=255)
m=np.array(mask)>0
mask2=Image.new('L',(W,H),0); ImageDraw.Draw(mask2).polygon([(TL[0]-7,TL[1]-2),(TR[0]+1,TR[1]-2),(BR[0]+1,BR[1]+1),(BL[0]-8,BL[1]+2)],fill=255)
m2=np.array(mask2)>0
R,G,B=a[...,0],a[...,1],a[...,2]
skin=(R-B>45)&(R>120)&(R-G>20)&(XX<665)
sat=a.max(2)-a.min(2); lum=a.mean(2)
bg=m&(lum>175)&(sat<22)&~skin
ys,xs=np.nonzero(bg); A=np.c_[xs,ys,np.ones_like(xs)]
fill=np.zeros_like(a)
for c in range(3):
    coef,*_=np.linalg.lstsq(A,a[ys,xs,c],rcond=None); fill[...,c]=coef[0]*XX+coef[1]*YY+coef[2]
paint=(m|(m2&(lum>150)))&~skin
pm=Image.fromarray(((paint)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
pm=np.array(pm)/255.0; pm[skin]=0
a=a*(1-pm[...,None])+(fill+np.random.normal(0,1.5,a.shape))*pm[...,None]
im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
# text canvas in screen space, mapped onto the parallelogram TL-TR-BL
S=4; cw,ch=220*S,180*S
can=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(can)
font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',27*S)
chk=ImageFont.truetype('C:/Windows/Fonts/seguisym.ttf',26*S)
ink=(40,44,50,255); green=(34,160,70,255)
lines=[('etyka',True),('moralność',True),('P(doom) = 0%',False)]
for i,(t,c) in enumerate(lines):
    y=(42+i*48)*S; x=22*S
    d.text((x,y),t,font=font,fill=ink,anchor='lm')
    if c: d.text((x+d.textlength(t,font=font)+9*S,y+2*S),'\u2714',font=chk,fill=green,anchor='lm')
# forward affine: (u,v) canvas -> image ; PIL needs inverse
u=np.array([TR[0]-TL[0],TR[1]-TL[1]])/cw; v=np.array([BL[0]-TL[0],BL[1]-TL[1]])/ch
M=np.array([[u[0],v[0],TL[0]],[u[1],v[1],TL[1]],[0,0,1]]); Mi=np.linalg.inv(M)
# render at 4x in a local box, then downsample (anti-aliased)
x0,y0,bw,bh=610,680,290,230
T=np.array([[1/S,0,x0],[0,1/S,y0],[0,0,1]])   # big-local -> image
Mi2=np.linalg.inv(T) ; Mb=np.linalg.inv(Mi2@M)  # image<-canvas then local
big=can.transform((bw*S,bh*S),Image.AFFINE,tuple(Mb[:2].ravel()),resample=Image.BICUBIC)
small=big.resize((bw,bh),Image.LANCZOS)
im.paste(small,(x0,y0),small)
im.save(out)
im.crop((600,670,900,920)).resize((900,750),Image.LANCZOS).save('C:/Users/konra/AppData/Local/Temp/claude/s/689828970425/scratchpad/tab_c.png')
print('ok')
