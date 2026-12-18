"""(dziala w kazdej rozdzielczosci 16:9; wymiary jak w 2048x1152 skalowane)
Podpis obrazu (autor + tytul, Michroma 20 px, lewy dolny rog jak w plansze.podpis) z animacja wypalenia (<=0,5 s).
wypal(img, t, autor, tytul) -> img; img: float32 BGR 2048x1152 (kadr w rozdzielczosci planszy), t: czas od poczatku kadru [s]."""
import numpy as np, cv2, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=pathlib.Path(__file__).resolve().parent.parent
FONT=str(R/'fonts/Michroma/Michroma-Regular.ttf')
BIEL,SZARY=(236,234,230),(178,176,172)
_cache={}
def _warstwy(autor,tytul,W=2048,H=1152):
    k=(autor,tytul,W,H); sk=W/2048; F=ImageFont.truetype(FONT,round(20*sk))
    if k in _cache: return _cache[k]
    x,y=56*sk,H-56*sk; a=autor+'  '; w=F.getlength(a)
    kol=Image.new('RGB',(W,H)); mas=Image.new('L',(W,H)); dk,dm=ImageDraw.Draw(kol),ImageDraw.Draw(mas)
    for d,k1,k2 in ((dk,SZARY,BIEL),(dm,255,255)): d.text((x,y),a,font=F,fill=k1,anchor='ls'); d.text((x+w,y),tytul,font=F,fill=k2,anchor='ls')
    cien=np.asarray(mas.filter(ImageFilter.GaussianBlur(6*sk)),np.float32)/255; cien=np.minimum(1,cien*2)
    m=np.asarray(mas,np.float32)/255; kolor=np.asarray(kol,np.float32)[...,::-1]
    ys,xs=np.nonzero(cien>0.01); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    _cache[k]=(m,cien,kolor,box); return _cache[k]
def wypal(img,t,autor,tytul,T=0.34,FADE=0.13):
    m,cien,kolor,(x0,y0,x1,y1)=_warstwy(autor,tytul,img.shape[1],img.shape[0])
    X=np.arange(x0,x1,dtype=np.float32)[None,:]
    v=(x1-x0+40)/T; front=x0-20+v*max(0,t)                   # czolo ognia (px), biegnie dalej za tekst, zeby koniec tez ostygl
    wiek=(front-X)/v                                          # ile sekund temu przeszlo
    jest=(wiek>=0).astype(np.float32)
    zar=np.clip(1-wiek/FADE,0,1)*jest                         # 1 tuz za czolem -> 0 po FADE
    sl=np.s_[y0:y1,x0:x1]; o=img.copy(); r=o[sl]
    r*=1-cien[sl][...,None]*jest[...,None]*(1-zar[...,None]*.6)
    goracy=np.array([150,215,255],np.float32); pom=np.array([58,116,232],np.float32)   # BGR: zolto-bialy -> pomarancz
    z=zar[...,None]; ogien=goracy*np.clip(z*2-1,0,1)+pom*np.clip(z*2,0,1)*(1-np.clip(z*2-1,0,1))
    kol=kolor[sl]*(1-z)+ogien*z
    mm=m[sl][...,None]*jest[...,None]; r[:]=r*(1-mm)+kol*mm
    # poswiata przy czole
    if 0<t<T+FADE:
        g=cv2.GaussianBlur(m[sl]*zar,(0,0),4)[...,None]; r+=g*np.array([40,120,255],np.float32)*1.4
        rng=np.random.default_rng(int(t*1000)); fx=front
        for _ in range(6 if fx<x1 else 0):                      # iskierki nad czolem
            px=int(fx-x0+rng.normal(0,4)); py=int(rng.uniform(0,y1-y0))
            if 0<=px<x1-x0 and 0<=py<y1-y0: cv2.circle(r,(px,py),1,(170,220,255),-1)
    o[sl]=np.clip(r,0,255); return o
