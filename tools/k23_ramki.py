"""Kadr 23: jak tools/najazd.py (najazd 7%, rozjasniona Claudia) + w polowie biale ramki na glowach: etyczka, filozof.
Bez spowolnienia i bez animacji analizy (bez skanu/przyciemnienia); ramki sledzone (matchTemplate) w pikselach ujecia.
uzycie: k23_ramki.py ujecie.mp4 wyjscie.mp4 [t ... -> png]"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, TLO, BIEL
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]
ST,DL,AU,Z,CX,CY=0.5,2.5,97.5,0.07,0.5,0.45; EL=(0.075,0.42,0.07,0.3,1.45); OW,OH,FPS=1920,1080,24
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
h,w=F[0].shape[:2]; s0=int(round(ST*FPS)); N=int(round(DL*FPS)); TR=1.25   # ramki od polowy
yy,xx=np.mgrid[0:h,0:w]; d=((xx/w-EL[0])/EL[2])**2+((yy/h-EL[1])/EL[3])**2
M=(1+(EL[4]-1)*np.clip(1.2-d,0,1)**1.5)[...,None]; M=cv2.GaussianBlur(M,(0,0),w*.02)[...,None]
def sledz(box,szuk=14):
    i0=s0+int(TR*FPS); x0,y0,x1,y1=box; tpl=F[i0][y0:y1,x0:x1]; P={i0:(x0,y0)}
    for kier in (1,-1):
        px,py=x0,y0; i=i0+kier
        while 0<=i<len(F):
            X0,Y0=max(0,px-szuk),max(0,py-szuk); reg=F[i][Y0:py+(y1-y0)+szuk,X0:px+(x1-x0)+szuk]
            r=cv2.matchTemplate(reg,tpl,cv2.TM_CCOEFF_NORMED); _,_,_,(mx,my)=cv2.minMaxLoc(r); px,py=X0+mx,Y0+my; P[i]=(px,py); i+=kier
    ii=np.array(sorted(P)); xy=np.array([P[i] for i in ii],np.float32)
    for j in range(2): xy[:,j]=np.convolve(np.pad(xy[:,j],3,mode='edge'),np.ones(7)/7,'valid')
    return lambda i:(np.interp(i,ii,xy[:,0]),np.interp(i,ii,xy[:,1]),x1-x0,y1-y0)
OB=[(sledz((430,48,505,116)),'etyczka'),(sledz((683,132,758,212)),'filozof')]
FB=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),24)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def kadr(n):
    i=min(s0+n,len(F)-1); f=F[i].astype(np.float32)*M
    u=n/(N-1); u=u*u*(3-2*u)*.4+u*.6; k=1+Z*u; cw,ch=w/k,h/k
    x0=min(max(CX*w-cw/2,0),w-cw); y0=min(max(CY*h-ch/2,0),h-ch); sx,sy=OW/cw,OH/ch
    A=np.float32([[sx,0,-x0*sx],[0,sy,-y0*sy]])
    g=cv2.warpAffine(np.clip(f,0,255),A,(OW,OH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    g=cv2.addWeighted(g,1.25,cv2.GaussianBlur(g,(0,0),1.6),-.25,0)
    t=n/FPS
    if t>=TR:
        im=Image.fromarray(np.clip(g[...,::-1],0,255).astype(np.uint8)); dr=ImageDraw.Draw(im); p=ease((t-TR)/.15)
        for fb,tt in OB:
            bx,by,bw,bh=fb(i); X0,Y0=(bx-x0)*sx,(by-y0)*sy; X1,Y1=X0+bw*sx,Y0+bh*sy; q=int(24*p)+2
            for cx,cy,ex,ey in ((X0,Y0,1,1),(X1,Y0,-1,1),(X0,Y1,1,-1),(X1,Y1,-1,-1)):
                dr.line((cx,cy,cx+ex*q,cy),fill=BIEL,width=3); dr.line((cx,cy,cx,cy+ey*q),fill=BIEL,width=3)
            if p>=1:
                tw=dr.textlength(tt,font=FB); lx,ly=X0,Y0-34
                dr.rectangle((lx,ly,lx+tw+14,ly+30),fill=BIEL); dr.text((lx+7,ly+2),tt,font=FB,fill=TLO)
        g=np.asarray(im)[...,::-1]
    return np.clip(g,0,255).astype(np.uint8)
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(AU),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
