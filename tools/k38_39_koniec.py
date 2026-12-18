"""Koniec filmu: 38 od GPT (montaz/k38-wazka.mp4 = K38 take-1 z poprawiona wazka) (158,0-164,0, kamera w gore pod szklany dach) -> rozblysk -> wideo 39 od GPT (montaz/Srebrne-wazki.mp4,
4 s, kamera w gore w burzowe niebo) 164,0-168,0 -> stop-klatka z lekkim najazdem do KONIEC. Na niebie napis 'Pomóż utrzymać ludziom ster!'
dekodowany znak po znaku (jak w 20) i kod QR. Bez podpisu. Audio: Ster.wav do konca, potem cisza.
uzycie: k38_39_koniec.py [--bezqr] wyjscie.mp4 [t ... -> png]   (t liczone od 158,0)"""
import cv2, numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, OK
BEZQR='--bezqr' in sys.argv; sys.argv=[a for a in sys.argv if a!='--bezqr']   # wersja publiczna: bez QR (petycja wygasa 31.12), napis nizej
OUT=sys.argv[1]; PROBY=[float(x) for x in sys.argv[2:]]; FPS=24; W,H=2048,1152; OW,OH=1920,1080; T0=158.0
def wczytaj(p):
    c=cv2.VideoCapture(p); F=[]
    while True:
        ok,f=c.read()
        if not ok: return F
        F.append(f)
A=wczytaj('montaz/k38-wazka.mp4'); B=wczytaj('montaz/Srebrne-wazki.mp4')   # 24 i 30 kl./s
TA,TB,KONIEC=6.0,4.0,14.4                 # 38: 0-6, 39: 6-10, stop-klatka 10-14,4 (172,4 s; piosenka konczy sie 168,36)
FL=0.18                                   # rozblysk na styku 38/39 (po FL s z kazdej strony)
FN=ImageFont.truetype(str(R/'fonts/Inter/static/Inter_28pt-Light.ttf'),76)
TXT='Pomóż utrzymać ludziom ster!'
NAP0,DEK=8.0,1.1                          # napis dekoduje sie od 166,0 s
QR0,QRD=9.4,0.6                           # QR od 167,4 s
ALF='aąbcćdeęfghijklłmnńoóprsśtuwyzźż'
_d=ImageDraw.Draw(Image.new('RGB',(1,1))); TW=_d.textlength(TXT,font=FN); TX=(W-TW)/2; TY=470 if BEZQR else 330
q=np.array(Image.open(R/'refs/qr-slow-down-ai-keep-humans-in-control-teamhuman.png').convert('L'))
q=cv2.resize(q,(q.shape[1]*3,q.shape[0]*3),interpolation=cv2.INTER_NEAREST).astype(np.float32)   # moduly 12 px, bez wygladzania
QS=q.shape[0]; QX=(W-QS)//2; QY=420
def gl(t,a,d): return float(np.clip((t-a)/d,0,1))
def miekko(u): return u*u*(3-2*u)
def warstwa(t):
    if t<NAP0: return None
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); x=TX; n=len(TXT)
    for i,ch in enumerate(TXT):
        cw=_d.textlength(ch,font=FN); ti=NAP0+DEK*i/n
        if t>=ti-0.25:
            if t<ti:
                if ch.strip(): d.text((x+cw/2,TY),ALF[int(t*30+i*7)%len(ALF)],font=FN,fill=OK+(255,),anchor='ms')
            else:
                st=max(0.,1-(t-ti)/0.35); d.text((x,TY),ch,font=FN,fill=tuple(int(OK[j]*st+250*(1-st)) for j in range(3))+(255,),anchor='ls')
        x+=cw
    return np.asarray(im).astype(np.float32)/255
def tlo(t):
    if t<TA:
        f=cv2.resize(A[min(int(t*24),len(A)-1)],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        b=miekko(gl(t,TA-FL,FL))
    else:
        tb=min(t-TA,TB-1/30); f=cv2.resize(B[min(int(tb*30),len(B)-1)],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        if t>TA+TB:                                         # stop-klatka z lekkim najazdem
            z=1+0.03*miekko(gl(t,TA+TB,KONIEC-TA-TB)); M=cv2.getRotationMatrix2D((W/2,H*0.4),0,z); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        b=1-miekko(gl(t,TA,FL))
    return f+(250-f)*b*0.92
def kadr(n):
    t=n/FPS; f=tlo(t)
    f*=1-0.3*miekko(gl(t,NAP0-0.6,1.0))                    # niebo lekko ciemnieje pod napis
    L=warstwa(t)
    if L is not None:
        al=L[...,3]; kol=L[...,:3][...,::-1]*255
        glow=cv2.GaussianBlur(al,(0,0),10)[...,None]*.5
        f=f+(np.array(OK[::-1],np.float32)-f)*glow*.35
        f=f*(1-al[...,None])+kol*al[...,None]
    a=0 if BEZQR else miekko(gl(t,QR0,QRD))
    if a>0:
        r=24; y0,y1,x0,x1=QY-r,QY+QS+r,QX-r,QX+QS+r
        f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+250*a
        f[QY:QY+QS,QX:QX+QS]=f[QY:QY+QS,QX:QX+QS]*(1-a)+q[...,None]*a*(250/255)
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
N=int(round(KONIEC*FPS))
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-i','Ster.wav','-map','0:v','-map','1:a','-af','apad','-t',str(KONIEC),'-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
