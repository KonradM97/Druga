"""Kadr 05: srodkowe okno dworku przerysowane wg trzeciego okna (prosto na wprost, bez mieszanej perspektywy). Ksiazka zostaje z przodu."""
import cv2, numpy as np, sys
src,out=sys.argv[1:3]; a=cv2.imread(src).astype(np.float32)
D=(1299,505,1379,647)                              # srodkowe okno: otwor z ramami (bez opaski i gzymsu)
Z=(1647,510,1771,684)                              # wzor: trzecie okno
zw=a[Z[1]:Z[3],Z[0]:Z[2]].copy(); b,g,r=zw[...,0],zw[...,1],zw[...,2]
li=((g>r*1.0)&(g>b*1.15)).astype(np.uint8)          # listki z trzeciego okna nie przechodza
li=cv2.dilate(li,np.ones((5,5),np.uint8)); print('listki px',int(li.sum()))
zw=cv2.inpaint(np.clip(zw,0,255).astype(np.uint8),li,4,cv2.INPAINT_TELEA).astype(np.float32)
zw[0:62,106:124]=zw[0:62,0:18][:,::-1]             # prawy pion ramy z listkiem = lustro lewego pionu
wz=cv2.resize(zw,(D[2]-D[0],D[3]-D[1]),interpolation=cv2.INTER_AREA)
st=a[D[1]:D[3],D[0]:D[2]]
wz=(wz-wz.mean((0,1)))/wz.std((0,1))*st.std((0,1))*.95+st.mean((0,1))   # kolor i jasnosc jak w srodkowym
m=np.ones(st.shape[:2],np.float32)
yy,xx=np.mgrid[D[1]:D[3],D[0]:D[2]]
m[(xx<=1337)&(yy>=596)]=0                          # ksiazka z przodu
m=cv2.GaussianBlur(cv2.copyMakeBorder(m[1:-1,1:-1],1,1,1,1,cv2.BORDER_CONSTANT,value=0),(0,0),1.0)
# plamy slonca z oryginalu (cien lisci) zostaja delikatnie
sw=cv2.GaussianBlur(st.mean(2),(0,0),6); sw=(sw-sw.mean())/max(sw.std(),1)
wz=wz*(1+.04*sw[...,None])
a[D[1]:D[3],D[0]:D[2]]=wz*m[...,None]+st*(1-m[...,None])
cv2.imwrite(out,np.clip(a,0,255).astype(np.uint8))
