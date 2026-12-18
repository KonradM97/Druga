"""Kadr 20 (babie lato): K20 take-1 (720p, 6 s) od 0,2 s, 5,6 s (86,3-91,9). Na niebie 'Daj, ac ja pobrusze, a ty poczywaj'
przerenderowane (dekodowanie znak po znaku) na wers 1, a na 88,9 s na wers 2. Podpis Chelmonskiego wypalany na starcie.
uzycie: babie_lato_napis.py ujecie.mp4 wyjscie.mp4 [t ... -> png]"""
import cv2, numpy as np, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); from loading import R, OK; from podpis_wypal import wypal
src,OUT=sys.argv[1],sys.argv[2]; PROBY=[float(x) for x in sys.argv[3:]]; FPS=24; W,H=2048,1152; OW,OH=1920,1080; T0,DL,OFF=86.3,5.6,0.2
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
FN=ImageFont.truetype(str(R/'fonts/Inter/static/Inter_28pt-Light.ttf'),52)
# slowo do slowa: stare slowo -> grupa nowych slow; kazde nowe slowo dekoduje sie, gdy jest spiewane (poczatki z wokalu, czas utworu)
LINIE=[(180,[('Daj,',[('Ja',86.85)]),('ać',[('załatwię',86.97)]),('ja',[('za',87.08),('ciebie',87.17),('–',87.40)]),
             ('pobruszę,',[('wszystkie',87.50),('nudne',87.82),('sprawy,',88.48)])]),
       (252,[('a',[('A',88.84)]),('ty',[('ty',89.00)]),
             ('poczywaj',[('odpocznij,',89.30),('połóż',89.96),('się',90.30),('i',90.43),('dotknij',90.60),('trawy.',91.17)])])]
L0,DEK,BIEL0=0.10,0.38,0.30          # dekodowanie zaczyna sie 0,1 s przed slowem, trwa 0,38 s, potem 0,3 s powrot do bieli
ALF='aąbcćdeęfghijklłmnńoóprsśtuwyzźż'
_d=ImageDraw.Draw(Image.new('RGB',(1,1))); SP=_d.textlength(' ',font=FN)
def uklad(slowa):   # pozycje x slow wysrodkowanej linii
    w=sum(_d.textlength(x,font=FN) for x in slowa)+SP*(len(slowa)-1); x=(W-w)/2; o=[]
    for s_ in slowa: o.append(x); x+=_d.textlength(s_,font=FN)+SP
    return o
PLAN=[]
for y,gr in LINIE:
    xs_old=uklad([g[0] for g in gr]); nowe=[n for g in gr for n in g[1]]; xs_new=uklad([n[0] for n in nowe]); k=0; G=[]
    for (st,nw),xo in zip(gr,xs_old):
        G.append((st,xo,[(n,T-T0,xs_new[k+j]) for j,(n,T) in enumerate(nw)])); k+=len(nw)
    PLAN.append((y,G))
def rysuj_slowo(d,x,y,txt,t0,t):
    if t<t0-L0: return
    u=(t-(t0-L0))/DEK
    for i,ch in enumerate(txt):
        gotowy=u>=(i+1)/len(txt)
        cw=_d.textlength(ch,font=FN)
        if not gotowy:
            if ch.strip(): d.text((x+cw/2,y),ALF[int(t*30+i*7)%len(ALF)],font=FN,fill=OK+(255,),anchor='ms')
            x+=cw; continue
        else:
            c=ch; tg=t-(t0-L0)-DEK*(i+1)/len(txt); st=max(0.,1-tg/BIEL0)
            k=tuple(int(OK[q]*st+250*(1-st)) for q in range(3))+(int(235+20*st),)
        d.text((x,y),c,font=FN,fill=k,anchor='ls'); x+=cw
def warstwa(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y,G in PLAN:
        for st,xo,nw in G:
            if t<nw[0][1]-L0: d.text((xo,y),st,font=FN,fill=(250,250,246,235),anchor='ls')
            for n,t0,xn in nw: rysuj_slowo(d,xn,y,n,t0,t)
    return np.asarray(im).astype(np.float32)/255
def wejscie(t): return min(1,max(0,(DL-t)/.3))   # od 0 pelny napis (stary tekst widac od poczatku)
def kadr(n):
    t=n/FPS; x=(t+OFF)*24; i=min(int(x),len(F)-2); a=x-i
    f=cv2.resize(F[i].astype(np.float32)*(1-a)+F[i+1].astype(np.float32)*a,(W,H),interpolation=cv2.INTER_CUBIC)
    L=warstwa(t); al=L[...,3]*wejscie(t); kol=L[...,:3][...,::-1]*255
    glow=cv2.GaussianBlur(al,(0,0),9)[...,None]*.55
    f=f+(255-f)*glow*.5                                       # miekka poswiata jak mgielka babiego lata
    f=f*(1-al[...,None]*.92)+kol*al[...,None]*.92
    f=wypal(f,t,'Józef Chełmoński','Babie lato')
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
N=int(round(DL*FPS))
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
