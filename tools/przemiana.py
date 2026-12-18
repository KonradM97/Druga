"""Montaz pary obraz -> obraz dzis (24->25, 26->27): lekki najazd przez caly czas, przemiana 'rerender' jak w poczatku
(pomaranczowa linia jedzie z gory na dol, nad nia bloki 32 px losowo przeskakuja na nowy obraz), podpis obrazu wypalany na starcie.
uzycie: przemiana.py stary.png nowy.png wyjscie.mp4 T0 DL przem_od przem_dl zoom autor tytul [t ... -> png]  (czasy w utworze)"""
import cv2, numpy as np, sys, subprocess
sys.path.insert(0,'tools'); from loading import AKC; from podpis_wypal import wypal
a=sys.argv; A=cv2.imread(a[1]).astype(np.float32); B=cv2.imread(a[2]).astype(np.float32); OUT=a[3]
T0,DL,P0,PD,Z=map(float,a[4:9]); AUT,TYT=a[9],a[10]; PROBY=[float(x) for x in a[11:]]
W,H=2048,1152; OW,OH,FPS=1920,1080,24; BL=32; PAS=300
A=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA); B=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA)
LOS=np.random.default_rng(7).random((H//BL,W//BL)); BY=(np.arange(H//BL)*BL)[:,None]
def obraz(t):
    u=(t-P0)/PD
    if u<=0: return A.copy(),None
    if u>=1: return B.copy(),None
    y=-PAS/2+(H+PAS)*u
    m=(LOS<np.clip((y+PAS/2-BY)/PAS,0,1)).astype(np.float32)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST)[...,None]
    return A*(1-m)+B*m,y
def kadr(n):
    t=n/FPS; f,y=obraz(T0+t)
    if y is not None:                       # linia skanu z gasnaca poswiata nad nia
        yi=int(y)
        for q in range(14):
            r=yi-q*3
            if 0<=r<H: f[r]=f[r]*(1-.35*(1-q/14))+np.array(AKC[::-1],np.float32)*.35*(1-q/14)
        for r in range(yi-1,yi+2):
            if 0<=r<H: f[r]=np.array(AKC[::-1],np.float32)
    u=t/DL; u=u*u*(3-2*u)*.3+u*.7; k=1+Z*u; cw,ch=W/k,H/k; x0,y0=(W-cw)/2,(H-ch)/2
    M=np.float32([[W/cw,0,-x0*W/cw],[0,H/ch,-y0*H/ch]])
    f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC)
    f=wypal(f,t,AUT,TYT)
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
N=int(round(DL*FPS))
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round((t-T0)*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
