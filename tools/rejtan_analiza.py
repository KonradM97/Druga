"""Kadr 10 z analiza obrazu: K10 take-2 (720p), 0,9-2,9 s na zywo, potem 2,9-3,9 s rozciagniete do 3,6 s; oryginalny portret
w kazdej klatce; od 2,0 s (czas kadru) ramki i etykiety jak w ladowaniu, linie inwestor/badacz -> CEO i komunikat.
uzycie: rejtan_analiza.py ujecie.mp4 wyjscie.mp4 [t1 t2 ... -> pojedyncze klatki png do sprawdzenia]"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, TLO, BIEL, OK, AKC, ZOLTY
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]; FPS=24; OW,OH=1920,1080
P=cv2.imread('rejtan/10_rejtan_2s.png').astype(np.float32)
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
m=np.zeros((1152,2048),np.float32); m[0:432,1050:1442]=1; m[335:440,975:1092]=0; m[372:440,1132:1258]=0
m=cv2.GaussianBlur(m,(0,0),3)
def portret(f):
    big=cv2.resize(f,(2048,1152),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    sel=m>.9; g=(big[sel].mean(0)+1)/(P[sel].mean(0)+1)
    return cv2.resize(big*(1-m[...,None])+P*g*m[...,None],(OW,OH),interpolation=cv2.INTER_AREA)
def klatka(t):
    x=t*24; i=int(np.floor(x)); a=x-i; i=min(i,len(F)-2)
    return F[i].astype(np.float32)*(1-a)+F[i+1].astype(np.float32)*a
TS=[0.9+n/FPS for n in range(48)]+[2.9+n/FPS/3.6 for n in range(int(round(3.6*FPS)))]
# --- analiza (czas kadru: 0 = 44,7 s w utworze)
A=2.0
FB=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),24)
FM=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono.ttf'),24)
FB2=ImageFont.truetype(str(R/'fonts/DejaVuSansMono/DejaVuSansMono-Bold.ttf'),28)
OB=[  # (start, ramka, etykieta, kolor)
 (A+.25,(1000,10,1340,398),'Claudia: obiekt kultu',OK),
 (A+.55,(828,312,1092,925),'CEO',BIEL),
 (A+.85,(1518,598,1872,940),'badacz',OK),
 (A+1.15,(402,118,662,302),'inwestor',AKC),
 (A+1.45,(902,930,1162,1076),'źródło wszelkiego zła',AKC)]
L0,L1,KOM=A+1.85,A+2.30,A+2.40
srodek=lambda b:((b[0]+b[2])/2,(b[1]+b[3])/2)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def nakladka(img,t):
    if t<A: return img
    u=ease((t-A)/.4)
    # przyciemnienie poza ramkami, ktore juz sa
    mask=np.full((OH,OW),1-.42*u,np.float32)
    for s,b,_,_ in OB:
        if t>=s: mask[b[1]:b[3],b[0]:b[2]]=np.maximum(mask[b[1]:b[3],b[0]:b[2]],1-.42*u*(1-ease((t-s)/.3)))
    img=img*mask[...,None]
    im=Image.fromarray(np.clip(img[...,::-1]+.5,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    # skan w dol na poczatku
    if t<A+.45:
        y=int(OH*ease((t-A)/.45)); d.line((0,y,OW,y),fill=OK,width=3)
        for k in range(1,14): d.line((0,y-k*3,OW,y-k*3),fill=tuple(int(c*(1-k/14)*.35) for c in OK),width=1)
    ceo_alarm=t>=KOM
    for s,b,tt,k in OB:
        if t<s: continue
        if tt=='CEO' and ceo_alarm: k=ZOLTY if int((t-KOM)*6)%2==0 else BIEL
        p=ease((t-s)/.18); x0,y0,x1,y1=b; q=int(26*p)+2
        for cx,cy,sx,sy in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
            d.line((cx,cy,cx+sx*q,cy),fill=k,width=3); d.line((cx,cy,cx,cy+sy*q),fill=k,width=3)
        n=int(len(tt)*min(1,(t-s-.08)/.25)) if t-s>.08 else 0
        if n:
            txt=tt[:n]; tw=d.textlength(txt,font=FB); TWP=d.textlength(tt,font=FB)
            if tt.startswith('Claudia'): lx,ly=x0-TWP-28,y0          # obok ramy, nie na twarzy portretu
            elif tt.startswith('źródło'): lx,ly=x1+8,y0              # z prawej walizki, nie na butach CEO
            else: lx,ly=x0,y0-34
            d.rectangle((lx,ly,lx+tw+16,ly+31),fill=k); d.text((lx+8,ly+2),txt,font=FB,fill=TLO)
    if t>=L0:   # linie: inwestor -> CEO (pomarancz), badacz -> CEO (turkus)
        p=ease((t-L0)/(L1-L0)); C=srodek(OB[1][1])
        for b,k in ((OB[3][1],AKC),(OB[2][1],OK)):
            S0=srodek(b); E=(S0[0]+(C[0]-S0[0])*p,S0[1]+(C[1]-S0[1])*p)
            L=np.hypot(E[0]-S0[0],E[1]-S0[1]); n=int(L//22)
            for j in range(n+1):   # linia przerywana, plynie ku CEO
                a=(j*22+((t*60)%22))/max(L,1); b2=min(1,a+12/max(L,1))
                if a<1: d.line((S0[0]+(E[0]-S0[0])*a,S0[1]+(E[1]-S0[1])*a,S0[0]+(E[0]-S0[0])*b2,S0[1]+(E[1]-S0[1])*b2),fill=k,width=4)
            d.ellipse((S0[0]-7,S0[1]-7,S0[0]+7,S0[1]+7),fill=k)
            if p>=1: d.ellipse((C[0]-8,C[1]-8,C[0]+8,C[1]+8),outline=ZOLTY,width=3)
    if t>=KOM:  # komunikat
        x0,y0,x1,y1=1310,70,1900,196; p=ease((t-KOM)/.15)
        d.rectangle((x0,y0,x0+(x1-x0)*p,y1),fill=TLO,outline=ZOLTY,width=3)
        if p>=1:
            l1='WYKRYTO PSYCHOMACHIĘ'; l2='dylemat moralny u CEO'
            n=int((len(l1)+len(l2))*min(1,(t-KOM-.15)/.45))
            d.rectangle((x0,y0,x0+40,y1),fill=ZOLTY); d.text((x0+20,(y0+y1)/2),'!',font=FB2,fill=TLO,anchor='mm')
            d.text((x0+60,y0+20),l1[:n],font=FB2,fill=ZOLTY); d.text((x0+60,y0+70),l2[:max(0,n-len(l1))],font=FM,fill=BIEL)
    return np.asarray(im)[...,::-1].astype(np.float32)
def kadr(n): t=n/FPS; return np.clip(nakladka(portret(klatka(TS[n])),t)+.5,0,255).astype(np.uint8)
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(int(round(t*FPS))))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss','44.7','-t',str(len(TS)/FPS),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(len(TS)): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
