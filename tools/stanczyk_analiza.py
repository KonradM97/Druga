"""Kadr 18 (Stanczyk) z analiza: K18 take-1 (720p, 4 s). 0-2,7 s na zywo (75,8-78,5), potem 2,7-4,0 s ujecia rozciagniete do 2,8 s
(drugi wers 78,5-81,3). Niebo w oknie z kadru (P-stanczyk-dzis-5d bez komety + kometa z kometa18 nieruchoma, jarzaca sie),
podpis obrazu wypalany na starcie, analiza od 2,7 s.  uzycie: stanczyk_analiza.py ujecie.mp4 wyjscie.mp4 [t ... -> png]"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, TLO, BIEL, OK, AKC, ZOLTY; from podpis_wypal import wypal
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]; FPS=24; W,H=2048,1152; OW,OH=1920,1080; T0=75.8
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
def klatka(t):
    x=t*24; i=min(int(np.floor(x)),len(F)-2); a=x-i
    f=F[i].astype(np.float32)*(1-a)+F[i+1].astype(np.float32)*a
    return cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
LIVE,DL=2.7,5.5
TS=[n/FPS for n in range(int(round(LIVE*FPS)))]; k=(4.0-1/FPS-LIVE)/(DL-LIVE)
TS+=[LIVE+(n/FPS)*k for n in range(int(round((DL-LIVE)*FPS)))]
# --- niebo z kometa (jak tools/kometa18.py)
a0=cv2.imread('frames/P-stanczyk-dzis-5d.png').astype(np.float32)
X0,Y0,X1,Y1=100,10,330,140; roi=a0[Y0:Y1,X0:X1]; med=cv2.medianBlur(roi.astype(np.uint8),21).astype(np.float32)
m=((roi.max(2)-med.max(2))>10).astype(np.uint8); n_,l,st,_=cv2.connectedComponentsWithStats(m); kk=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); ys,xs=np.nonzero(l==kk)
vx,vy,cx,cy=cv2.fitLine(np.c_[xs,ys].astype(np.float32),cv2.DIST_L2,0,.01,.01).ravel(); tt=(xs-cx)*vx+(ys-cy)*vy
p0=(cx+vx*(tt.min()-25),cy+vy*(tt.min()-25)); p1=(cx+vx*(tt.max()+60),cy+vy*(tt.max()+60))
m=np.zeros_like(m); cv2.line(m,tuple(map(int,p0)),tuple(map(int,p1)),1,34)
tlo=a0.copy(); tlo[Y0:Y1,X0:X1]=cv2.inpaint(roi.astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32)
sz=np.random.default_rng(1).normal(0,1.6,roi.shape).astype(np.float32); tlo[Y0:Y1,X0:X1]+=sz*cv2.GaussianBlur(m.astype(np.float32),(9,9),3)[...,None]
sw0=np.zeros_like(a0); sw0[Y0:Y1,X0:X1]=np.clip(roi-tlo[Y0:Y1,X0:X1],0,None)*cv2.GaussianBlur(m.astype(np.float32),(5,5),1.5)[...,None]
g=sw0.max(2); hy,hx=np.unravel_index(np.argmax(cv2.GaussianBlur(g,(9,9),3)),g.shape)
yy,xx=np.nonzero(g>8); far=np.argmax((xx-hx)**2+(yy-hy)**2); kat0=np.degrees(np.arctan2(yy[far]-hy,xx[far]-hx))
NX,NY=290.,80.; M=cv2.getRotationMatrix2D((float(hx),float(hy)),45+kat0,1.0); M[0,2]+=NX-hx; M[1,2]+=NY-hy
sw=cv2.warpAffine(sw0,M,(W,H),flags=cv2.INTER_CUBIC)
glowa=np.zeros((H,W),np.float32); cv2.circle(glowa,(int(NX),int(NY)),7,1,-1); glowa=cv2.GaussianBlur(glowa,(0,0),5)
okno=np.zeros((H,W),np.float32); okno[0:250,105:352]=1
SKY=cv2.GaussianBlur(okno,(0,0),3); niebo_k=np.zeros((H,W),np.float32); niebo_k[0:250,105:352]=1; niebo_k=cv2.GaussianBlur(niebo_k,(9,9),2)
def niebo(t):
    d=0.                                                     # kometa stoi - tylko sie jarzy (decyzja uzytkownika)
    Mt=np.float32([[1,0,-d],[0,1,d]])
    jar=1+.12*np.sin(2*np.pi*1.3*t)+.05*np.sin(2*np.pi*3.1*t+1)
    s=cv2.warpAffine(sw*(1+(jar-1)*2*glowa[...,None]),Mt,(W,H),flags=cv2.INTER_LINEAR)*jar
    return tlo+s*niebo_k[...,None], (NX-d,NY+d)
def scal(f,t):
    s,hd=niebo(t); sel=(okno>.5)&(np.arange(H)[:,None]>150)
    gain=(f[sel].mean(0)+1)/(s[sel].mean(0)+1)
    return f*(1-SKY[...,None])+s*gain*SKY[...,None], hd
# --- analiza (czas kadru: 0 = 75,8 s)
A=LIVE
FB=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),26); FM=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono.ttf'),25)
FB2=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),32)
OB=[ # (start, ramka, etykieta, kolor, polozenie etykiety) - kolejnosc wg uzytkownika: P(doom), kometa, muzyk, ludzie, atrybut
 (A+.20,(322,458,572,606),'P(doom)',OK,'g'),
 (A+1.05,None,'kometa: symbol nieszczęścia lub zmian',ZOLTY,'p'),
 (A+1.35,(835,140,1420,640),'muzyk: współczesny błazen',OK,'g'),
 (A+1.65,(1668,196,2040,590),'ludzie: świętują beztrosko',AKC,'gp'),
 (A+1.95,(1478,1012,1684,1102),'atrybut piosenkarki',BIEL,'g')]
PAN=(A+.38,(40,668,860,912))
PTXT=[('P(doom) = ~70%',FB2,ZOLTY),('szacowane prawdopodobieństwo, że sztuczna',FM,BIEL),('inteligencja doprowadzi ludzkość do katastrofy',FM,BIEL),
      ('~70% – Daniel Kokotajlo, były badacz OpenAI, 2024',FM,(170,168,164))]
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def nakladka(img,t,hd):
    if t<A: return img
    ob=[(s,b if b else (int(hd[0])-58,12,356,int(hd[1])+52),tt,k,p) for s,b,tt,k,p in OB]
    u=ease((t-A)/.4); mask=np.full((H,W),1-.42*u,np.float32)
    for s,b,_,_,_ in ob:
        if t>=s: mask[b[1]:b[3],b[0]:b[2]]=np.maximum(mask[b[1]:b[3],b[0]:b[2]],1-.42*u*(1-ease((t-s)/.3)))
    img=img*mask[...,None]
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
            if pol=='gp': lx,ly=x1-TWP-16,y0-36
            elif pol=='d': lx,ly=x0,y1+6
            elif pol=='p': lx,ly=x1+10,y0
            else: lx,ly=x0,y0-36
            d.rectangle((lx,ly,lx+tw+16,ly+33),fill=k); d.text((lx+8,ly+2),txt,font=FB,fill=TLO)
    s0,(x0,y0,x1,y1)=PAN
    if t>=s0:  # panel analizy P(doom), polaczony z ramka tabletu
        p=ease((t-s0)/.15); tb=ob[0][1]
        d.line(((tb[0]+tb[2])/2,tb[3],(tb[0]+tb[2])/2,y0),fill=OK,width=3)
        ov=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ov).rectangle((x0,y0,x0+(x1-x0)*p,y1),fill=TLO+(225,))
        im.paste(ov,(0,0),ov); d=ImageDraw.Draw(im); d.rectangle((x0,y0,x0+(x1-x0)*p,y1),outline=OK,width=3)
        if p>=1:
            d.rectangle((x0,y0,x0+10,y1),fill=OK)
            tot=sum(len(l) for l,_,_ in PTXT); n=int(tot*min(1,(t-s0-.15)/.85)); yy=y0+22
            for l,f,kl in PTXT:
                if n<=0: break
                d.text((x0+34,yy),l[:n],font=f,fill=kl); n-=len(l); yy+=58 if f is FB2 else 46
    return np.asarray(im)[...,::-1].astype(np.float32)
def kadr(n):
    t=n/FPS; f,hd=scal(klatka(TS[n]),t)
    f=nakladka(f,t,hd); f=wypal(f,t,'Jan Matejko','Stańczyk')
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(int(round(t*FPS))))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(len(TS)/FPS),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(len(TS)): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
