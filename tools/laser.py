"""Plansze wypalane bialym laserem, 0,0-9,5 s, 1920x1080, 24 kl./s.  uzycie: laser.py wyjscie.mp4 [po_kolei|rownolegle]
  po_kolei: jeden laser, linia po linii; rownolegle: kazda linia ma swoj laser, kolejna rusza 0,3 s pozniej"""
import cv2, numpy as np, subprocess, sys
R='C:/Users/Konrad/Claudia/Druga/frames/'; W,H,FPS=1920,1080,24
rng=np.random.default_rng(3); TRYB=sys.argv[2] if len(sys.argv)>2 else 'rownolegle'; ODST=.3
# plansza, poczatek wypalania, koniec wypalania, poczatek gasniecia, koniec
PL=[('P-plansza-1b.png',.25,2.2,3.3,3.7),('P-plansza-2b.png',3.8,6.2,8.9,9.35)]
def przygotuj(plik,t0,t1):
    im=cv2.resize(cv2.imread(R+plik),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); g=im.max(2)
    b=(g>70).astype(np.uint8); rz=np.flatnonzero(b.any(1)); gr=np.split(rz,np.flatnonzero(np.diff(rz)>14)+1)
    sc=[]                                              # droga lasera: litera po literze, po konturze
    for r in gr:
        pas=np.zeros_like(b); pas[r[0]:r[-1]+1]=b[r[0]:r[-1]+1]
        cs,_=cv2.findContours(pas,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
        for c in sorted((c[:,0,:] for c in cs),key=lambda c:(c[:,0].min()+c[:,0].max())/2):
            k=int(np.argmin(c[:,0])); sc.append(np.roll(c,-k,0))
        sc.append(None)
    LIN=[];P=[];w=[]
    for c in sc:
        if c is None:
            LIN.append((np.vstack(P).astype(np.float32),np.cumsum(w).astype(np.float32))); P=[];w=[]; continue
        P.append(c); w+= [1]*len(c); w[-1]+=10
    if TRYB=='po_kolei':                               # jeden laser: linie jedna za druga (z krotkim przeskokiem)
        dl=[c[-1]+90 for _,c in LIN]; st=np.r_[0,np.cumsum(dl)[:-1]]; v=sum(dl)/(t1-t0)
        L=[(Pp,t0+(s0+c)/v) for (Pp,c),s0 in zip(LIN,st)]
    else:                                              # osobny laser na kazda linie, kazdy rusza ODST pozniej
        v=max(c[-1]/(t1-t0-i*ODST) for i,(_,c) in enumerate(LIN))
        L=[(Pp,t0+i*ODST+c/v) for i,(Pp,c) in enumerate(LIN)]
    P=np.vstack([a for a,_ in L]); T=np.concatenate([b for _,b in L])
    zr=np.full((H,W),np.inf,np.float32)                # chwila zaplonu kazdego piksela
    ys,xs=np.nonzero(g>6)
    from scipy.spatial import cKDTree
    zr[ys,xs]=T[cKDTree(P).query(np.c_[xs,ys])[1]]
    return im,g/255,zr,L
S=[(przygotuj(p,a,b),a,b,c,d) for p,a,b,c,d in PL]
isk=[]
def blask(a,s):
    q=max(1,int(s/3)); m=cv2.resize(a,(W//q,H//q),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(m,(0,0),s/q),(W,H),interpolation=cv2.INTER_LINEAR)
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
for n in range(int(9.5*FPS)):
    t=n/FPS; o=np.zeros((H,W,3),np.float32); zar=np.zeros((H,W),np.float32)
    for (im,g,zr,L),a,b,c,d in S:
        if not a-.1<=t<d: continue
        u=t-zr; on=u>=0
        ciep=np.where(on,np.exp(-np.clip(u,0,9)/.30),0).astype(np.float32)
        # stygniecie: lekko migocze, potem rowny kolor planszy; na koncu gasnie od lewej
        x=np.linspace(0,1,W,dtype=np.float32)[None]; zg=np.clip(1-((t-c)/(d-c)*1.6-x*.6),0,1) if t>c else 1.
        o+=im*(np.where(on,1,0)*np.clip(.35+u/.5,0,1)*zg)[:,:,None].astype(np.float32)
        cieplo=g*ciep; zar+=cieplo*1.25
        for P,T in (L if t<=b+.05 else []):
            i1=int(np.searchsorted(T,t)); i0=int(np.searchsorted(T,t-1/FPS)); seg=P[i0:i1]
            if len(seg):
                sl=np.zeros((H,W),np.float32)          # smuga z jednej klatki
                for k in range(1,len(seg)):
                    if np.hypot(*(seg[k]-seg[k-1]))<4: cv2.line(sl,tuple(map(int,seg[k-1])),tuple(map(int,seg[k])),.35+.65*k/len(seg),2,cv2.LINE_AA)
                zar+=sl*.9
                hx,hy=seg[-1]; gl=np.zeros((H,W),np.float32); cv2.circle(gl,(int(hx),int(hy)),5,1.,-1,cv2.LINE_AA)
                zar+=gl*1.3+blask(gl,14)*5*(.85+.3*rng.random())
                for _ in range(9):
                    q=seg[rng.integers(len(seg))]; kat=rng.uniform(-np.pi*.95,-np.pi*.05); v=rng.gamma(2.2,95)
                    isk.append([q[0],q[1],v*np.cos(kat),v*np.sin(kat),rng.uniform(.15,.6),0.])
    for s in isk:
        x0,y0=s[0],s[1]; s[3]+=620/FPS; s[2]*=.95; s[0]+=s[2]/FPS; s[1]+=s[3]/FPS; s[5]+=1/FPS; j=max(0,1-s[5]/s[4])
        cv2.line(zar,(int(x0*8),int(y0*8)),(int(s[0]*8),int(s[1]*8)),float(j**1.3),1,cv2.LINE_AA,3)
    isk=[s for s in isk if s[5]<s[4]]
    if zar.max()>0.004:
        o+=zar[:,:,None]*np.array([255,252,248],np.float32)
        o+=(blask(zar,5)*.75)[:,:,None]*np.array([255,238,222],np.float32)+(blask(zar,26)*.55)[:,:,None]*np.array([255,222,196],np.float32)
    o=255*(1-np.exp(-np.maximum(o,0)/255*1.0))/(1-np.exp(-1.)) if False else np.where(o>200,200+55*(1-np.exp(-(o-200)/55)),o)
    o+=rng.uniform(-.5,.5,(H,W,1)).astype(np.float32)*(o>1)
    ff.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
