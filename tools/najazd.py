"""Rowny najazd kamery w Pythonie (bez zmian w ruchu postaci) + opcjonalne rozjasnienie miekka elipsa.
uzycie: najazd.py ujecie.mp4 wyjscie.mp4 start_s dlugosc_s audio_od zoom cx cy [ex ey rx ry zysk]
  zoom 0.07 = koncowe zblizenie o 7%; cx,cy = srodek najazdu (0-1); elipsa w ulamkach kadru."""
import cv2, numpy as np, sys, subprocess
a=sys.argv; src,OUT=a[1],a[2]; ST,DL,AU,Z,CX,CY=map(float,a[3:9]); EL=list(map(float,a[9:14])) if len(a)>9 else None
OW,OH,FPS=1920,1080,24
c=cv2.VideoCapture(src); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
h,w=F[0].shape[:2]
if EL:
    yy,xx=np.mgrid[0:h,0:w]; d=((xx/w-EL[0])/EL[2])**2+((yy/h-EL[1])/EL[3])**2
    M=(1+(EL[4]-1)*np.clip(1.2-d,0,1).clip(0,1)**1.5)[...,None]; M=cv2.GaussianBlur(M,(0,0),w*.02)[...,None]
N=int(round(DL*FPS)); s0=int(round(ST*FPS))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(AU),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N):
    f=F[min(s0+n,len(F)-1)].astype(np.float32)
    if EL: f=f*M
    u=n/(N-1); u=u*u*(3-2*u)*.4+u*.6          # prawie liniowo, lekko lagodny start/koniec
    k=1+Z*u; cw,ch=w/k,h/k; x0=min(max(CX*w-cw/2,0),w-cw); y0=min(max(CY*h-ch/2,0),h-ch)
    A=np.float32([[OW/cw,0,-x0*OW/cw],[0,OH/ch,-y0*OH/ch]])
    g=cv2.warpAffine(np.clip(f,0,255),A,(OW,OH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    g=cv2.addWeighted(g,1.25,cv2.GaussianBlur(g,(0,0),1.6),-.25,0)   # lekkie wyostrzenie po skalowaniu 480p
    ff.stdin.write(np.clip(g,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
