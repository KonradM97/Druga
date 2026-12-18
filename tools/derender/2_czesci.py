import cv2, numpy as np
im=cv2.imread('C:/Users/Konrad/Claudia/Druga/frames/P-szachy-dzis-c.png'); H,W=im.shape[:2]
M=np.load('Mseg.npy'); F=np.load('F.npy')
m=(M>.5).astype(np.uint8)
hsv=cv2.cvtColor(cv2.bilateralFilter(im,9,40,7),cv2.COLOR_BGR2HSV); h,s,v=[hsv[:,:,i].astype(int) for i in range(3)]
yy,xx=np.mgrid[:H,:W]
L=np.zeros((H,W),np.uint8)
D=np.load('D.npy')
print('D', [(x,y,round(float(D[y,x]),2)) for x,y in [(100,300),(130,300),(150,300),(180,300),(220,380),(400,50),(690,300),(730,300),(700,100),(300,20),(230,20),(260,470)]])
gl=(D>4.6)&(yy<462)&(xx>120)&(xx<735)
n,lab,stt,_=cv2.connectedComponentsWithStats(gl.astype(np.uint8)); gl=lab==lab[60,400]
m=((m>0)|gl).astype(np.uint8)
L[m>0]=1
glowa=gl
# gwiazdka
st=np.zeros((H,W),np.uint8); cv2.rectangle(st,(628,122),(672,188),1,-1)
gw=(st>0)&(s>120)&(v>120)
gw=cv2.morphologyEx(gw.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
# skora glowy: wielokat (twarz+ucho+szyja) i jasnosc
P=np.zeros((H,W),np.uint8); cv2.fillPoly(P,[np.array([(292,215),(330,205),(400,215),(440,225),(500,222),(512,190),(520,120),(540,100),(580,160),(610,215),(628,240),(628,350),(600,420),(560,470),(520,500),(330,500),(330,440),(345,420),(330,330),(300,290)])],1)
sk=(P>0)&(v>62)&(s>60)
pom=(h<11)&(s>185)&(v>110)&(yy<245)&(xx>515)
sk&=~pom
sk=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
n,lab,stt,_=cv2.connectedComponentsWithStats(sk); sk=lab==1+np.argmax(stt[1:,4])
# golf: jasny, malo nasycony
gol=(m>0)&(s<75)&(v>95)&(yy>430)
gol=cv2.morphologyEx(gol.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))>0
L[glowa]=2; L[glowa&gol]=1; L[(m>0)&sk&~gol&(yy<505)]=3
dl=(m>0)&(((xx>1140)&(yy<760))|((xx>552)&(yy>1000)))&(s>78)
dl=cv2.morphologyEx(dl.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))>0
L[dl&(m>0)]=4
L[gw]=5
# sprzatanie drobnych wysp
for k in (1,2,3,4):
    n,lab,stt,_=cv2.connectedComponentsWithStats((L==k).astype(np.uint8))
    for i in range(1,n):
        if stt[i,4]<(1500 if k!=4 else 600):
            a=lab==i; r=cv2.dilate(a.astype(np.uint8),np.ones((5,5),np.uint8))>0
            o=L[r&~a]; L[a]=np.bincount(o).argmax()
sw=(L==1)
ok=(v>44)&(s<152)
ok=cv2.morphologyEx(ok.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
ok=cv2.morphologyEx(ok,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
wedge=(xx>505)&(yy>770)&(yy<1010)&((v<46)|(s>155))|((xx>940)&(xx<1015)&(yy>680)&((v<84)&(s>125)))
L[sw&(~ok|wedge)]=0
n,lab,stt,_=cv2.connectedComponentsWithStats((L==1).astype(np.uint8)); L[(L==1)&(lab!=1+np.argmax(stt[1:,4]))]=0
cv2.circle(L,(1410,703),8,0,-1)
L=cv2.medianBlur(L,9)
np.save("L.npy",L)
c=np.array([(0,0,0),(200,200,200),(160,60,160),(60,160,255),(60,255,90),(0,0,255)],np.uint8)[L]
o=cv2.addWeighted(im,.5,c,.5,0)
cv2.imwrite('db.png',np.hstack([o[0:620,60:760],cv2.resize(o[520:780,1100:1480],(906,620))]))
cv2.imwrite('db2.png',o[::2,::2])
