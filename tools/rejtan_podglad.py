"""Podglad kadru 10: ujecie K10 take-2 (720p), 0,9-2,9 s w czasie rzeczywistym, potem 2,9-3,9 s rozciagniete do 3,6 s;
w kazdej klatce oryginalny portret Claudii (obraz sie nie rusza). uzycie: rejtan_podglad.py ujecie.mp4 wyjscie.mp4"""
import cv2, numpy as np, sys, subprocess
src,OUT=sys.argv[1],sys.argv[2]; FPS=24; OW,OH=1920,1080
P=cv2.imread('rejtan/10_rejtan_2s.png').astype(np.float32)          # 2048x1152
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
h,w=F[0].shape[:2]; k=w/2048
m=np.zeros((1152,2048),np.float32); m[0:432,1050:1442]=1; m[335:440,975:1092]=0; m[372:440,1132:1258]=0
m=cv2.GaussianBlur(m,(0,0),3)
def portret(f):
    big=cv2.resize(f,(2048,1152),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    # dopasowanie jasnosci portretu do klatki (srednia w obszarze ramy)
    sel=m>.9; g=(big[sel].mean(0)+1)/(P[sel].mean(0)+1)
    o=big*(1-m[...,None])+P*g*m[...,None]
    return cv2.resize(o,(OW,OH),interpolation=cv2.INTER_AREA)
def klatka(t):
    x=t*24; i=int(np.floor(x)); a=x-i; i=min(i,len(F)-2)
    return F[i].astype(np.float32)*(1-a)+F[i+1].astype(np.float32)*a
ts=[0.9+n/FPS for n in range(48)]+[2.9+n/FPS/3.6 for n in range(int(round(3.6*FPS)))]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss','44.7','-t',str(len(ts)/FPS),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for t in ts: ff.stdin.write(np.clip(portret(klatka(t))+.5,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
