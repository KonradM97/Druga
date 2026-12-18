"""Kadr 18: przenosi komete (= przyszla bomba z 37). Usuwa ja z nieba (inpaint), wycina jako 'swiatlo' (oryginal - tlo),
obraca wokol glowy i dodaje w nowym miejscu. uzycie: kometa18.py glowa_x glowa_y kat_kierunku_ruchu_st wyjscie.png
kat: 0 = w lewo poziomo, dodatni = bardziej w dol (oryginal ok. 30)."""
import cv2, numpy as np, sys
R='C:/Users/Konrad/Claudia/Druga/'
a=cv2.imread(R+'frames/P-stanczyk-dzis-5d.png').astype(np.float32)
X0,Y0,X1,Y1=100,10,330,140                       # obszar komety
roi=a[Y0:Y1,X0:X1]; med=cv2.medianBlur(roi.astype(np.uint8),21).astype(np.float32)
m=((roi.max(2)-med.max(2))>10).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); ys,xs=np.nonzero(l==k)
# pas wzdluz osi komety (lapie tez slaby, rozmyty koniec ogona)
vx,vy,cx,cy=cv2.fitLine(np.c_[xs,ys].astype(np.float32),cv2.DIST_L2,0,.01,.01).ravel()
t=(xs-cx)*vx+(ys-cy)*vy; p0=(cx+vx*(t.min()-25),cy+vy*(t.min()-25)); p1=(cx+vx*(t.max()+60),cy+vy*(t.max()+60))
m=np.zeros_like(m); cv2.line(m,tuple(map(int,p0)),tuple(map(int,p1)),1,34)
tlo=a.copy(); tlo[Y0:Y1,X0:X1]=cv2.inpaint(roi.astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32)
# lekka faktura nieba w miejscu po komecie (szum jak w oryginale)
sz=np.random.default_rng(1).normal(0,1.6,roi.shape).astype(np.float32); tlo[Y0:Y1,X0:X1]+=sz*cv2.GaussianBlur(m.astype(np.float32),(9,9),3)[...,None]
swiatlo=np.zeros_like(a); swiatlo[Y0:Y1,X0:X1]=np.clip(roi-tlo[Y0:Y1,X0:X1],0,None)*cv2.GaussianBlur(m.astype(np.float32),(5,5),1.5)[...,None]
g=swiatlo.max(2); hy,hx=np.unravel_index(np.argmax(cv2.GaussianBlur(g,(9,9),3)),g.shape)   # glowa
ys,xs=np.nonzero(g>8); far=np.argmax((xs-hx)**2+(ys-hy)**2); kat0=np.degrees(np.arctan2(ys[far]-hy,xs[far]-hx))  # kierunek ogona
print('glowa oryginalu',hx,hy,'ogon pod katem',round(kat0,1),'(ruch w lewo-dol o %.1f st.)'%(kat0-180 if kat0>0 else -kat0))
NX,NY,KAT=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3])
obrot=KAT+kat0                                   # ogon ma isc w gore-prawo pod katem KAT; dodatni obrot cv2 = przeciwnie do zegara
M=cv2.getRotationMatrix2D((float(hx),float(hy)),obrot,1.0); M[0,2]+=NX-hx; M[1,2]+=NY-hy
sw=cv2.warpAffine(swiatlo,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC)
# ogon nie wchodzi na wiezowiec ani ramy okna: maska nieba
niebo=np.zeros(a.shape[:2],np.float32); niebo[0:250,105:352]=1; niebo=cv2.GaussianBlur(niebo,(9,9),2)
o=np.clip(tlo+sw*niebo[...,None],0,255).astype(np.uint8); cv2.imwrite(sys.argv[4],o)
print('obrot',round(obrot,1),'zapisano',sys.argv[4])
