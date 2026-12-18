# kadr 30 (ostatnia klatka K30 take-1_tempo, 4,58 s): podzial postaci na czesci 1 golf, 2 wlosy, 3 twarz, 4 dlonie, 5 gwiazdka
import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
S='C:/Users/Konrad/AppData/Local/Temp/claude/s/961068079633/scratchpad/'
im=cv2.imread(S+'k30d/kadr.png'); H,W=im.shape[:2]
M=np.load('Mseg.npy'); F=np.load('F.npy')
I=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
hl=vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_buffer=open(S+'modele/hand.task','rb').read()),num_hands=2,min_hand_detection_confidence=.2)).detect(I)
hsv=cv2.cvtColor(cv2.bilateralFilter(im,9,40,7),cv2.COLOR_BGR2HSV); h,s,v=[hsv[:,:,i].astype(int) for i in range(3)]
yy,xx=np.mgrid[:H,:W]
m=M>.5
# dlonie: otoczka punktow dloni, poszerzona, kolor skory
dl=np.zeros((H,W),np.uint8)
for hd in hl.hand_landmarks:
    P=np.array([[p.x*W,p.y*H] for p in hd],np.int32); cv2.fillConvexPoly(dl,cv2.convexHull(P),1)
    for a,b in [(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),(9,10),(10,11),(11,12),(13,14),(14,15),(15,16),(0,17),(17,18),(18,19),(19,20)]: cv2.line(dl,tuple(P[a]),tuple(P[b]),1,26)
dl=cv2.dilate(dl,np.ones((25,25),np.uint8))>0
skora=(v>105)&(s>45)&(s<175)&(h<22)
dlon=dl&skora
dlon=cv2.morphologyEx(dlon.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
golf=(s<80)&(v>55)
golf=cv2.morphologyEx(golf.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))>0
# stol z maski wycinamy: ponizej 700 zostaje tylko golf i dlonie
m=m&~((yy>700)&~golf&~dlon)|dlon
# twarz: otoczka punktow twarzy
tw=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(tw,cv2.convexHull(F[:468,:2].astype(np.int32)),1)
gl=m&(yy<560)&~golf
twarz=((tw>0)|((yy>380)&(yy<560)&(xx>330)&(xx<640)&(v>90)&(s>40)&(h<22)))&(v>62)&~((h<11)&(s>185)&(v>110))   # z szyja
twarz=cv2.morphologyEx(twarz.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))>0
st=np.zeros((H,W),np.uint8); cv2.rectangle(st,(600,100),(700,200),1,-1); gw=(st>0)&(s>120)&(v>120)&(h<25)
gw=cv2.morphologyEx(gw.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0
L=np.zeros((H,W),np.uint8); L[m]=1; L[gl]=2; L[gl&twarz]=3; L[dlon]=4; L[gw]=5
for k in (1,2,3,4):
    n,lab,stt,_=cv2.connectedComponentsWithStats((L==k).astype(np.uint8))
    for i in range(1,n):
        if stt[i,4]<(1500 if k!=4 else 600):
            a=lab==i; r=cv2.dilate(a.astype(np.uint8),np.ones((5,5),np.uint8))>0
            o=L[r&~a]; L[a]=np.bincount(o).argmax()
L=cv2.medianBlur(L,9)
np.save("L.npy",L)
c=np.array([(0,0,0),(200,200,200),(160,60,160),(60,160,255),(60,255,90),(0,0,255)],np.uint8)[L]
cv2.imwrite('db2.png',cv2.addWeighted(im,.5,c,.5,0)[::2,::2])
print('dlonie',len(hl.hand_landmarks),[int((L==k).sum()) for k in range(6)])
