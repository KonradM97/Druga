"""Kadry 38+39: K38 take (10 s, od klatki 38 do 39) na 158,0-168,4 (ostatnie 0,4 s stop-klatka). Na koncowce przyciemnienie,
napis 'Pomóż utrzymać ludziom ster!' dekodowany znak po znaku (jak w 20) i kod QR do petycji. Bez podpisu.
uzycie: k39_napis.py ujecie.mp4 wyjscie.mp4 [t ... -> png]"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, OK
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]; FPS=24; W,H=2048,1152; OW,OH=1920,1080; T0,DL=158.0,10.4
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
FN=ImageFont.truetype(str(R/'fonts/Inter/static/Inter_28pt-Light.ttf'),76)
TXT='Pomóż utrzymać ludziom ster!'
NAP0,DEK=5.6,1.1            # start dekodowania (s ujecia) i czas na caly napis
QR0,QRD=6.9,0.6             # wejscie QR
CIEN0,CIEND,CIEN=5.2,1.0,0.45
ALF='aąbcćdeęfghijklłmnńoóprsśtuwyzźż'
_d=ImageDraw.Draw(Image.new('RGB',(1,1))); TW=_d.textlength(TXT,font=FN); TX=(W-TW)/2; TY=360
q=np.array(Image.open(R/'refs/qr-slow-down-ai-keep-humans-in-control-teamhuman.png').convert('L'))
q=cv2.resize(q,(q.shape[1]*3,q.shape[0]*3),interpolation=cv2.INTER_NEAREST).astype(np.float32)   # 444 px, moduly 12 px, bez wygladzania
QS=q.shape[0]; QX=(W-QS)//2; QY=440
def gl(t,a,d): return float(np.clip((t-a)/d,0,1))
def warstwa(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); x=TX; n=len(TXT)
    if t<NAP0: return np.zeros((H,W,4),np.float32)
    u=(t-NAP0)/DEK
    for i,ch in enumerate(TXT):
        cw=_d.textlength(ch,font=FN); ti=NAP0+DEK*i/n
        if t<ti-0.25: x+=cw; continue
        if t<ti:
            if ch.strip(): d.text((x+cw/2,TY),ALF[int(t*30+i*7)%len(ALF)],font=FN,fill=OK+(255,),anchor='ms')
        else:
            st=max(0.,1-(t-ti)/0.35); k=tuple(int(OK[j]*st+250*(1-st)) for j in range(3))+(255,)
            d.text((x,TY),ch,font=FN,fill=k,anchor='ls')
        x+=cw
    return np.asarray(im).astype(np.float32)/255
def kadr(n):
    t=n/FPS; i=min(n,len(F)-1)
    f=cv2.resize(F[i],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    f*=1-CIEN*gl(t,CIEN0,CIEND)
    L=warstwa(t); al=L[...,3]; kol=L[...,:3][...,::-1]*255
    glow=cv2.GaussianBlur(al,(0,0),10)[...,None]*.5
    f=f+(np.array(OK[::-1],np.float32)-f)*glow*.35
    f=f*(1-al[...,None])+kol*al[...,None]
    a=gl(t,QR0,QRD)
    if a>0:
        ramka=24; y0,y1,x0,x1=QY-ramka,QY+QS+ramka,QX-ramka,QX+QS+ramka
        f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+250*a                     # biale tlo z marginesem ciszy
        f[QY:QY+QS,QX:QX+QS]=f[QY:QY+QS,QX:QX+QS]*(1-a)+q[...,None]*a*(250/255)
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
N=int(round(DL*FPS))
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
