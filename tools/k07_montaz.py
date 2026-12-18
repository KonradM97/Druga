"""Kadr 07 do filmu z takes/K07/take-2.mp4 (720p, kamera statyczna): 1) bez dublowanych klatek (co 4. klatka powtorzona, realnie 18 kl./s),
2) tempo wg wezlow take-2.wezly.txt [(czas od 36,30 s utworu, czas ujecia)] z czasow slow od uzytkownika, 3) powolny najazd na twarz w montazu.
uzycie: k07_montaz.py wyjscie.mp4 [najazd, np. 0.10]   (2,9 s, 1920x1080, bez dzwieku)"""
import cv2, numpy as np, subprocess, sys
from scipy.interpolate import PchipInterpolator
WEZ=eval(open('takes/K07/take-2.wezly.txt').read()); m=PchipInterpolator(*zip(*WEZ)); Z=float(sys.argv[2]) if len(sys.argv)>2 else .10
c=cv2.VideoCapture('takes/K07/take-2.mp4'); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
U=[n for n in range(len(F)) if n%4!=2]; T=np.array([(n//4*4+{0:0,1:4/3,3:8/3}[n%4])/24 for n in U]); F=[F[n] for n in U]
H,W=F[0].shape[:2]; OW,OH=1920,1080; CX,CY=500,205                       # najazd na twarz (px w 720p)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[:H,:W].astype(np.float32)
g=[cv2.cvtColor(cv2.convertScaleAbs(f,alpha=2.2),cv2.COLOR_BGR2GRAY) for f in F]
def klatka(t):
    i=int(np.clip(np.searchsorted(T,t,'right')-1,0,len(F)-2)); a=float(np.clip((t-T[i])/(T[i+1]-T[i]),0,1))
    if a<.12: return F[i]
    if a>.88: return F[i+1]
    u=dis.calc(g[i],g[i+1],None); v=dis.calc(g[i+1],g[i],None)
    A=cv2.remap(F[i],xx-a*u[...,0],yy-a*u[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    B=cv2.remap(F[i+1],xx-(1-a)*v[...,0],yy-(1-a)*v[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(A,1-a,B,a,0)
N=round(39.2*24)-round(36.3*24)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
for n in range(N):
    z=1+Z*n/(N-1); s=OW/W*z; f=klatka(float(m(n/24)))
    M=np.float32([[s,0,(OW/W)*CX*(1-z)],[0,s,(OH/H)*CY*(1-z)]]); p.stdin.write(cv2.warpAffine(f,M,(OW,OH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close(); p.wait(); print('klatek',N)
