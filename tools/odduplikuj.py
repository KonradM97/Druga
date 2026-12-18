"""Ujecie z co druga klatka zdublowana (12 kl./s w 24): zostawia unikalne klatki, zdublowane zastepuje klatka posrednia z ruchu optycznego.
uzycie: odduplikuj.py ujecie.mp4 wyjscie.mp4"""
import cv2, numpy as np, subprocess, sys
c=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
H,W=F[0].shape[:2]; g=[cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(320,180)).astype(float) for f in F]
d=[np.abs(g[i+1]-g[i]).mean() for i in range(len(F)-1)]; md=np.median(d)
dup=[i+1 for i in range(len(d)) if d[i]<0.25*md]          # klatka i+1 = prawie kopia i
print('zdublowanych:',len(dup))
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[:H,:W].astype(np.float32)
G=lambda f: cv2.cvtColor(cv2.convertScaleAbs(f,alpha=2.2),cv2.COLOR_BGR2GRAY)
def mid(A,B,a):
    u=dis.calc(G(A),G(B),None); v=dis.calc(G(B),G(A),None)
    x=cv2.remap(A,xx-a*u[...,0],yy-a*u[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    y=cv2.remap(B,xx-(1-a)*v[...,0],yy-(1-a)*v[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(x,1-a,y,a,0)
# os czasu unikalnych klatek: kopia i+1 pokazuje stan z i, wiec ruch miedzy i a i+2 rozkladamy na dwie rowne polowy
O=list(F); S=set(dup)
for k in dup:
    if k+1<len(F) and k+1 not in S: O[k]=mid(F[k-1],F[k+1],0.5)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-preset','slow','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
for f in O: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
