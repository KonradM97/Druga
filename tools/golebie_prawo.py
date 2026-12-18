"""Kadr 05: 8 golebi i 3 luzne piora odbite w lustrze, kazde wokol wlasnego srodka -> leca w prawo.
Prostokaty ustawione recznie; w kazdym ptak wyciety GrabCutem, niebo pod nim zamalowane.
uzycie: golebie_prawo.py wejscie.png wyjscie.png [podglad.png] [--zostaw 0]   (--zostaw N: tylko ptak N, reszta zamalowana niebem)"""
import cv2, numpy as np, sys
ZOST=int(sys.argv[sys.argv.index('--zostaw')+1]) if '--zostaw' in sys.argv else None
if ZOST is not None: i=sys.argv.index('--zostaw'); del sys.argv[i:i+2]
BOX=[(840,122,933,188),(931,174,993,215),(995,190,1066,251),(1081,222,1140,275),(1157,266,1231,296),(1257,272,1316,324),
     (1336,312,1376,348),(1380,342,1420,365),(1202,227,1238,249),(1067,295,1104,314),(1222,330,1258,353)]
a=cv2.imread(sys.argv[1]); A=a.astype(np.float32); H,W=a.shape[:2]; K=4; P=6
dz=np.zeros((H,W),np.uint8); pt=[]
for x0,y0,x1,y1 in BOX:
    xa,ya,xb,yb=x0-P,y0-P,x1+P,y1+P; c=a[ya:yb,xa:xb]
    b=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)
    sky=np.median(np.r_[c[:2].reshape(-1,3),c[-2:].reshape(-1,3),c[:,:2].reshape(-1,3),c[:,-2:].reshape(-1,3)],0)
    jas=cv2.GaussianBlur(b,(0,0),1).astype(np.float32).mean(2)-sky.mean()
    mk=np.full(b.shape[:2],cv2.GC_PR_BGD,np.uint8); mk[:P*K//2]=mk[-P*K//2:]=cv2.GC_BGD; mk[:,:P*K//2]=mk[:,-P*K//2:]=cv2.GC_BGD
    mk[(jas>12)&(mk!=cv2.GC_BGD)]=cv2.GC_PR_FGD; mk[(jas>30)&(mk!=cv2.GC_BGD)]=cv2.GC_FGD
    cv2.grabCut(b,mk,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=((mk==1)|(mk==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(f)
    keep=np.zeros_like(f)
    for j in range(1,n):
        if s[j,4]>=60: keep[l==j]=1
    al=cv2.resize(cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.8),(xb-xa,yb-ya),interpolation=cv2.INTER_AREA)
    xs=np.nonzero(al.max(0)>.3)[0]; pt.append((xa,ya,xb,yb,al,float(xs[0]+xs[-1])))
    dz[ya:yb,xa:xb]|=cv2.dilate((al>.03).astype(np.uint8),np.ones((11,11),np.uint8))   # z nozkami starego ptaka
X0,Y0,X1,Y1=800,90,1450,400; c=a[Y0:Y1,X0:X1]; d=dz[Y0:Y1,X0:X1]
nb=cv2.GaussianBlur(cv2.inpaint(c,d,11,cv2.INPAINT_TELEA).astype(np.float32),(0,0),1.5)
C=c.astype(np.float32); tx=C-cv2.GaussianBlur(C,(0,0),3); ok=1-cv2.dilate(d,np.ones((11,11),np.uint8)).astype(np.float32)
for dy,dx in ((0,37),(29,-31),(-33,11)):              # faktura nieba z sasiedztwa
    nb+=np.roll(tx*ok[...,None],(dy,dx),(0,1))*.33*(d[...,None]>0)
ds=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.)[...,None]; A[Y0:Y1,X0:X1]=C*(1-ds)+nb*ds
for k_,(xa,ya,xb,yb,al,sx) in enumerate(pt):              # lustro wokol srodka samego ptaka
    if ZOST is not None and k_!=ZOST: continue
    M=np.float32([[-1,0,sx],[0,1,0]]); w,h=xb-xa,yb-ya
    F=cv2.warpAffine(a[ya:yb,xa:xb].astype(np.float32),M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); A_=cv2.warpAffine(al,M,(w,h))[...,None]
    A[ya:yb,xa:xb]=A[ya:yb,xa:xb]*(1-A_)+F*A_
o=np.clip(A,0,255).round().astype(np.uint8); cv2.imwrite(sys.argv[2],o)
if len(sys.argv)>3:
    v=a.copy()
    for xa,ya,xb,yb,al,sx in pt: r=v[ya:yb,xa:xb]; r[al>.5]=(0,0,255); cv2.rectangle(v,(xa,ya),(xb,yb),(255,255,0),1)
    cv2.imwrite(sys.argv[3],np.vstack([v[Y0:Y1,X0:X1],o[Y0:Y1,X0:X1]]))
