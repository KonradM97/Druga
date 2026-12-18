"""Kadr 06b: ta sama katedra, ale 'cyfrowym tworzywem'.
uzycie: katedra_cyfrowa.py wejscie.png wyjscie.png"""
import cv2, numpy as np, sys
src=cv2.imread(sys.argv[1]).astype(np.float32)/255; H,W=src.shape[:2]
g=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); sat=hsv[...,1]; hue=hsv[...,0]   # hue 0..360
# --- 1. piksele: blok 6 px, kolor z rampy luminancji (granat -> cyjan -> biel), czerwien witrazy -> magenta
B=6
sm=cv2.resize(cv2.resize(src,(W//B,H//B),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)
L=cv2.cvtColor(sm,cv2.COLOR_BGR2GRAY); L=np.clip(L,0,1)**1.15
hs=cv2.resize(cv2.resize(hsv,(W//B,H//B),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)
red=np.clip((hs[...,1]-.5)*3,0,1)*np.clip(1-np.minimum(hs[...,0],360-hs[...,0])/22,0,1)
red=np.clip(red*1.6,0,1)  # czerwone szklo
st=np.array([[0,0,0],[.06,.02,.01],[.35,.16,.02],[.85,.62,.10],[1,.95,.55],[1,1,1]],np.float32)   # BGR: granat..cyjan..biel
xs=np.array([0,.12,.32,.55,.78,1.0])
ramp=np.stack([np.interp(L,xs,st[:,c]) for c in range(3)],-1)
mag=np.stack([np.interp(L,xs,np.array([0,.05,.25,.6,.85,1])*m) for m in (1.0,.25,1.0)],-1)
mag=np.clip(mag*1.1,0,1)
base=ramp*(1-red[...,None]*.85)+mag*red[...,None]*.85
# siatka LED: ciemne szczeliny miedzy pikselami, mocniej w jasnych miejscach
yy,xx=np.mgrid[0:H,0:W]; gap=((xx%B==0)|(yy%B==0)).astype(np.float32)
base*=1-gap[...,None]*(.25+.35*L[...,None])
# --- 2. kontury jako swiecace linie (szkielet z siatki)
bil=cv2.bilateralFilter(cv2.bilateralFilter((src*255).astype(np.uint8),11,70,11),11,70,11)
gb=cv2.cvtColor(bil,cv2.COLOR_BGR2GRAY)
e1=cv2.Canny(gb,70,170)
e2=cv2.resize(cv2.Canny(cv2.resize(gb,(W//2,H//2),interpolation=cv2.INTER_AREA),45,120),(W,H),interpolation=cv2.INTER_NEAREST)
# male kawalki krawedzi (szum kartek) wyrzucamy
def czysc(e,mn):
    n,lab,st_,_=cv2.connectedComponentsWithStats((e>0).astype(np.uint8),8)
    keep=np.zeros(n,bool); keep[1:]=st_[1:,cv2.CC_STAT_AREA]>=mn; return (keep[lab]*255).astype(np.uint8)
e1=czysc(e1,40); e2=czysc(e2,50)
lin=np.maximum(e1,e2).astype(np.float32)/255
lin=cv2.GaussianBlur(lin,(3,3),0)
# medalion z twarza i posadzka: mniej konturow, wiecej pikseli
med=np.zeros((H,W),np.float32); cv2.ellipse(med,(1032,385),(215,240),0,0,360,1,-1); med=cv2.GaussianBlur(med,(0,0),15)
flo=np.clip((yy-940)/30,0,1).astype(np.float32)
lin*=1-.75*np.maximum(med,flo)
cyan=np.array([1,.92,.35],np.float32)
glow=sum(cv2.GaussianBlur(lin,(0,0),s)*w for s,w in ((2,1.2),(7,.8),(20,.5)))
out=base*(.8+.4*med[...,None])+lin[...,None]*cyan*.75+glow[...,None]*cyan*.35
# --- 3. siec pod sklepieniem: oryginalnie najjasniejsze, cieple punkty -> biale-cyjanowe wezly
hot=np.clip((g-.62)*3.5,0,1)*(yy<330)*np.clip((330-yy)/60,0,1)+np.clip((g-.8)*4,0,1)*(yy>=330)
hotg=cv2.GaussianBlur(hot,(0,0),3)+cv2.GaussianBlur(hot,(0,0),12)*.6
out+=hotg[...,None]*np.array([1,.97,.7])*1.1
# --- 4. posadzka: perspektywiczna siatka
hor=935; vp=(1024,860)
fm=np.clip((yy-hor)/40,0,1).astype(np.float32)
d=np.maximum(yy-vp[1],1).astype(np.float32)
zz=6000/d                                   # glebokosc
rows=np.abs(((zz/2.0)+.5)%1-.5)*d/30         # poziome linie co stala glebokosc
xw=(xx-vp[0])/d*60
cols=np.abs(((xw/4)+.5)%1-.5)*4*d/60
grid=np.exp(-(np.minimum(rows,cols)/0.7)**2)*fm*np.clip(1-zz/180,0,1)
gridg=cv2.GaussianBlur(grid,(0,0),2.5)
out+=(grid*.55+gridg*.6)[...,None]*cyan
# --- 5. promienie swiatla -> cyjan (jasne, malo nasycone smugi)
out=np.clip(out,0,None)
# --- 6. skanlinie + lekka aberracja + winieta
out*=1-.10*((yy//2)%2==0)[...,None]
k=2; ab=out.copy(); ab[...,2]=np.roll(out[...,2],k,1); ab[...,0]=np.roll(out[...,0],-k,1); out=ab
r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H*.42)/(H*.75))**2); out*=np.clip(1.15-.45*r**2,0,1)[...,None]
out=1-np.exp(-out*1.6)                      # miekkie przyciecie swiatel
cv2.imwrite(sys.argv[2],np.clip(out*255,0,255).astype(np.uint8))
