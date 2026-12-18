"""Kadr 19 (ogrod) z analiza: K19 take-1 (720p, 4 s). 0-2,2 s na zywo (81,3-83,5), potem 2,2-4,0 s ujecia rozciagniete do 2,8 s
(drugi wers 83,5-86,3). Podpis obrazu wypalany na starcie, analiza od 2,2 s; ramki jablka, postaci i malwy sledzone (matchTemplate).
uzycie: ogrod_analiza.py ujecie.mp4 wyjscie.mp4 [t ... -> png]"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, TLO, BIEL, OK, AKC, ZOLTY; from podpis_wypal import wypal
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]; FPS=24; W,H=2048,1152; OW,OH=1920,1080; T0=81.3
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
SK=W/F[0].shape[1]
LIVE,DL=2.2,5.0
TS=[n/FPS for n in range(int(round(LIVE*FPS)))]; k=((len(F)-1)/FPS-LIVE)/(DL-LIVE)
TS+=[LIVE+(n/FPS)*k for n in range(int(round((DL-LIVE)*FPS)))]
def klatka(t):
    x=t*24; i=min(int(np.floor(x)),len(F)-2); a=x-i
    return cv2.resize(F[i].astype(np.float32)*(1-a)+F[i+1].astype(np.float32)*a,(W,H),interpolation=cv2.INTER_CUBIC)
# --- sledzenie (w pikselach ujecia), start z ramki w 2,2 s
def sledz(box2048,szuk=40):
    i0=int(LIVE*24); x0,y0,x1,y1=[int(v/SK) for v in box2048]; tpl=F[i0][y0:y1,x0:x1]; P={i0:(x0,y0)}
    for kier in (1,-1):
        px,py=x0,y0; i=i0+kier
        while 0<=i<len(F):
            X0,Y0=max(0,px-szuk),max(0,py-szuk); reg=F[i][Y0:py+(y1-y0)+szuk,X0:px+(x1-x0)+szuk]
            r=cv2.matchTemplate(reg,tpl,cv2.TM_CCOEFF_NORMED); _,_,_,(mx,my)=cv2.minMaxLoc(r); px,py=X0+mx,Y0+my; P[i]=(px,py); i+=kier
    ii=np.array(sorted(P)); xy=np.array([P[i] for i in ii],np.float32)
    for j in range(2): xy[:,j]=np.convolve(np.pad(xy[:,j],3,mode='edge'),np.ones(7)/7,'valid')
    w,h=(x1-x0)*SK,(y1-y0)*SK
    def box(t):
        f=t*24; x=np.interp(f,ii,xy[:,0])*SK; y=np.interp(f,ii,xy[:,1])*SK; return (int(x),int(y),int(x+w),int(y+h))
    return box
BJ=sledz((288,104,378,194)); BP=sledz((1325,560,1575,1150),30); BK=sledz((1165,320,1305,705),30)   # czerwien bez lewej malwy; kwiaty = lewa malwa
# --- analiza
A=LIVE
FB=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),26)
OB=[ # (start, ramka(t_ujecia)->box, etykieta, kolor, polozenie)
 (A+.25,BJ,'jabłko: symbol grzechu',AKC,'gp'),
 (A+.70,lambda t:(330,300,1110,1140),'niebieski: symbol sacrum i luksusu',OK,(420,980)),
 (A+1.15,BP,'czerwień: symbol śmiertelności i miłości',ZOLTY,'g'),
 (A+1.60,BK,'kwiaty: przemijanie, kruchość życia',BIEL,'g')]
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def nakladka(img,t,tu):
    if t<A: return img
    ob=[(s,b(tu),tt,k,p) for s,b,tt,k,p in OB]
    u=ease((t-A)/.4); mask=np.full((H,W),1-.42*u,np.float32)
    for s,b,_,_,_ in ob:
        if t>=s:
            x0,y0,x1,y1=[max(0,v) for v in b]; mask[y0:y1,x0:x1]=np.maximum(mask[y0:y1,x0:x1],1-.42*u*(1-ease((t-s)/.3)))
    img=img*cv2.GaussianBlur(mask,(0,0),2)[...,None]
    im=Image.fromarray(np.clip(img[...,::-1]+.5,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    if t<A+.45:
        y=int(H*ease((t-A)/.45)); d.line((0,y,W,y),fill=OK,width=3)
        for q in range(1,14): d.line((0,y-q*3,W,y-q*3),fill=tuple(int(c*(1-q/14)*.35) for c in OK),width=1)
    for s,b,tt,k,pol in ob:
        if t<s: continue
        p=ease((t-s)/.18); x0,y0,x1,y1=b; q=int(26*p)+2
        for cx,cy,sx,sy in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
            d.line((cx,cy,cx+sx*q,cy),fill=k,width=3); d.line((cx,cy,cx,cy+sy*q),fill=k,width=3)
        n=int(len(tt)*min(1,(t-s-.08)/.25)) if t-s>.08 else 0
        if n:
            txt=tt[:n]; tw=d.textlength(txt,font=FB); TWP=d.textlength(tt,font=FB)
            if isinstance(pol,tuple): lx,ly=pol
            elif pol=='gp': lx,ly=x1-TWP-16,y0-36
            else: lx,ly=x0,y0-36
            d.rectangle((lx,ly,lx+tw+16,ly+33),fill=k); d.text((lx+8,ly+2),txt,font=FB,fill=TLO)
    return np.asarray(im)[...,::-1].astype(np.float32)
def kadr(n):
    t=n/FPS; f=klatka(TS[n]); f=nakladka(f,t,TS[n]); f=wypal(f,t,'Józef Mehoffer','Dziwny ogród')
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),len(TS)-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(len(TS)/FPS),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(len(TS)): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
