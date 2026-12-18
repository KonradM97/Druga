"""Ogolne dopasowanie tempa ujecia do piosenki (mapa czas okna -> czas ujecia), klatki posrednie z ruchu optycznego.
uzycie: tempo.py ujecie.mp4 wyjscie.mp4 wezly.txt  (wezly: [(czas okna, czas ujecia), ...]; dlugosc = ostatni wezel)"""
import cv2, numpy as np, subprocess, sys
from scipy.interpolate import PchipInterpolator
WEZLY=eval(open(sys.argv[3]).read())
c=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
H,W=F[0].shape[:2]; m=PchipInterpolator(*zip(*WEZLY)); dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
yy,xx=np.mgrid[:H,:W].astype(np.float32); g=[cv2.cvtColor(cv2.convertScaleAbs(f,alpha=2.2),cv2.COLOR_BGR2GRAY) for f in F]; mem={}
def flow(i):
    if i not in mem: mem[i]=(dis.calc(g[i],g[i+1],None),dis.calc(g[i+1],g[i],None))
    return mem[i]
def klatka(t):
    x=min(max(t*24,2),len(F)-1.001); i=int(x); a=x-i
    if a<.03: return F[i]
    if a>.97: return F[i+1]
    u,v=flow(i)
    A=cv2.remap(F[i],xx-a*u[...,0],yy-a*u[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    B=cv2.remap(F[i+1],xx-(1-a)*v[...,0],yy-(1-a)*v[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(A,1-a,B,a,0)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-preset','slow','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
for n in range(int(round(WEZLY[-1][0]*24))): p.stdin.write(klatka(float(m(n/24))).tobytes())
p.stdin.close(); p.wait()
