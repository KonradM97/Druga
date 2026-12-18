import cv2, numpy as np
from scipy.spatial import Delaunay, cKDTree
rng=np.random.default_rng(7)
im=cv2.imread('C:/Users/Konrad/AppData/Local/Temp/claude/s/961068079633/scratchpad/k30d/kadr.png'); H,W=im.shape[:2]
L=np.load('L.npy'); D=np.load('D.npy').astype(np.float32); F=np.load('F.npy')
# --- glebia w pikselach (z ku widzowi rosnie), wygladzana tylko wewnatrz postaci
m=(L>0).astype(np.float32)
def gm(a,s): return cv2.GaussianBlur(a*m,(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-3)
Z=cv2.bilateralFilter(gm(D,2.5),-1,.35,5)*95
# siatka twarzy: glebia z punktow twarzy
tri=Delaunay(F[:468,:2]); 
from scipy.interpolate import LinearNDInterpolator, CloughTocher2DInterpolator
yy,xx=np.mgrid[:H,:W]
zf=np.full((H,W),np.nan,np.float32); x0,x1,y0,y1=300,660,120,520
zf[y0:y1,x0:x1]=CloughTocher2DInterpolator(tri,-F[:468,2])(xx[y0:y1,x0:x1],yy[y0:y1,x0:x1])
ff=(L==3)&np.isfinite(zf)
zf=cv2.GaussianBlur(np.nan_to_num(zf),(0,0),2.5)*np.where(np.isfinite(zf),.8,np.nan).astype(np.float32); zf2=zf+np.median((Z-zf)[ff])
a=cv2.distanceTransform((np.isfinite(zf)).astype(np.uint8),cv2.DIST_L2,5); a=np.clip(a/18,0,1)*(L==3)
Z=np.where(a>0,np.nan_to_num(zf2)*a+Z*(1-a),Z).astype(np.float32)
gx=cv2.Sobel(Z,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(Z,cv2.CV_32F,0,1,ksize=3)/8
sl=np.sqrt(1+np.minimum(gx**2+gy**2,9))
# faldy z jasnosci obrazu
lum=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
band=gm(lum,3)-gm(lum,28)
kraw=(np.hypot(gx,gy)>2.2)&(cv2.erode((L>0).astype(np.uint8),np.ones((9,9),np.uint8))>0)
BOK={1:23,2:21,3:15,4:12,5:9}
V=[];T=[];R=[]; nv=0
def probki(c,k):
    c=c[:,0,:].astype(float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))]
    n=max(3,int(round(d[-1]/k))); t=np.linspace(0,d[-1],n,endpoint=False); cc=np.r_[c,c[:1]]
    return np.c_[np.interp(t,d,cc[:,0]),np.interp(t,d,cc[:,1])]
for k,b in BOK.items():
    r=(L==k).astype(np.uint8)
    if k==5: r=cv2.dilate(r,np.ones((3,3),np.uint8))
    cs,_=cv2.findContours(r,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    fix=np.vstack([probki(c,b*.8) for c in cs if len(c)>30])
    if k==3: 
        q=F[:468,:2]; i=q.round().astype(int); fix=np.vstack([fix,q[(r[i[:,1].clip(0,H-1),i[:,0].clip(0,W-1)]>0)]])
    if k in(1,2,4):   # zalamania glebi (przedramie na tle tulowia, palce)
        e=np.argwhere(kraw&(r>0))[:,::-1]; e=e[rng.permutation(len(e))].astype(float); w=[]
        tak=cKDTree(fix)
        e=e[tak.query(e)[0]>b*.5] if len(e) else e
        while len(e): w.append(e[0]); e=e[np.hypot(*(e-e[0]).T)>b*.75]
        if w: fix=np.vstack([fix,w])
    # luzne punkty: losowanie wg gestosci + wygladzanie (Lloyd)
    di=cv2.distanceTransform(r,cv2.DIST_L2,5)
    g=sl*(1+.9*np.clip(np.abs(band)/22,0,1)*(k==1)); ok=(di>b*.45)
    pole=float((g*ok).sum()); n=int(pole/(b*b*.80))
    if k==3: n=int(n*.35)
    yx=np.argwhere(ok); p=g[ok]/g[ok].sum()
    fr=yx[rng.choice(len(yx),max(n,4),p=p,replace=False)][:,::-1].astype(float)
    pr=yx[rng.choice(len(yx),min(len(yx),n*90),p=p)][:,::-1].astype(float)
    for _ in range(25):
        idx=cKDTree(np.vstack([fix,fr])).query(pr)[1]-len(fix); o=idx>=0
        c=np.bincount(idx[o],minlength=len(fr)); 
        for a_ in(0,1): 
            sm=np.bincount(idx[o],pr[o,a_],len(fr)); fr[:,a_]=np.where(c>0,sm/np.maximum(c,1),fr[:,a_])
    fr=fr[cKDTree(fix).query(fr)[0]>b*.4]
    P=np.vstack([fix,fr]); t=Delaunay(P).simplices
    # trojkaty w obrebie czesci
    S=np.stack([P[t].mean(1)]+[P[t][:,[i,(i+1)%3]].mean(1) for i in range(3)],1).round().astype(int)
    r2=r if k==5 else cv2.dilate(r,np.ones((3,3),np.uint8))
    inn=r2[S[:,:,1].clip(0,H-1),S[:,:,0].clip(0,W-1)]
    t=t[(inn.sum(1)>=(4 if k==5 else 3))]
    V.append(P);T.append(t+nv);R+= [k]*len(t); nv+=len(P)
    print(k,len(P),len(t))
V=np.vstack(V);T=np.vstack(T);R=np.array(R)
np.savez('mesh.npz',V=V,T=T,R=R); np.save('Z.npy',Z); np.save('band.npy',band)
