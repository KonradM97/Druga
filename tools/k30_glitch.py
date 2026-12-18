"""Kadr 30 (szachy): 128,4-133,0 na zywo (K30 take-1_tempo), 133,0-133,8 glitch: Claudia 'derenderuje sie' do siatki 3D (wersja B).
Siatka: frames/P-szachy-siatka-k30.png (tools/derender/k30 z ostatniej klatki), maska postaci build/k30/L.npy. Podpis wypalany na starcie.
uzycie: k30_glitch.py wyjscie.mp4 [t ... -> png]  (t w sekundach kadru)"""
import cv2, numpy as np, sys, subprocess
sys.path.insert(0,'tools'); from loading import OK, AKC; from podpis_wypal import wypal
OUT=sys.argv[1]; PROBY=[float(x) for x in sys.argv[2:]]
W,H=2048,1152; OW,OH,FPS=1920,1080,24; T0,DL,LIVE=128.4,5.4,4.6
c=cv2.VideoCapture('takes/K30/take-1_tempo.mp4'); F=[]
while len(F)<int(round(LIVE*FPS)):
    ok,f=c.read()
    if not ok: break
    F.append(f)
A=cv2.imread('frames/P-szachy-k30-ostatnia.png').astype(np.float32); B=cv2.imread('frames/P-szachy-siatka-k30.png').astype(np.float32)
L=np.load('build/k30/L.npy'); m=cv2.dilate((L>0).astype(np.uint8),np.ones((41,41),np.uint8)).astype(np.float32)
m=cv2.GaussianBlur(m,(0,0),6)[...,None]
rng=np.random.default_rng(3)
def przesun(img,t,sila):
    """poziome przesuniecia pasow + rozjazd RGB, tylko w obszarze postaci"""
    o=img.copy(); r=np.random.default_rng(int(t*1000))
    for _ in range(int(14*sila)):
        y0=r.integers(0,H-40); h=r.integers(6,60); dx=int(r.normal(0,70*sila))
        o[y0:y0+h]=np.roll(img[y0:y0+h],dx,axis=1)
    s=int(10*sila); rgb=o.copy(); rgb[...,2]=np.roll(o[...,2],s,1); rgb[...,0]=np.roll(o[...,0],-s,1)
    return img*(1-m)+rgb*m
def kadr(n):
    t=n/FPS
    if n<len(F): f=cv2.resize(F[n],(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    else:
        g=t-LIVE                                         # 0..0,8
        if g<.17:                                        # zaklocenia na zywym obrazie
            f=przesun(A,t,.4+2.5*g)
            if int(g*FPS)%2: f=f*(1-m*.35)+B*m*.35       # przeblysk siatki
        elif g<.5:                                       # skan z gory na dol: nad linia siatka, w pasie glitch
            u=(g-.17)/.33; y=-80+(H+160)*u; yy=np.arange(H)[:,None,None]
            w=np.clip((y-yy)/80,0,1); base=A*(1-w)+B*w
            f=przesun(base,t,.9)*(np.abs(yy-y)<120)+base*(np.abs(yy-y)>=120)
            r=int(y)
            for q in range(12):
                rr=r-q*3
                if 0<=rr<H: f[rr]=f[rr]*(1-.35*(1-q/12)*m[rr])+np.array(OK[::-1],np.float32)*.35*(1-q/12)*m[rr]
        else:                                            # siatka, lekkie migotanie i pulsowanie linii
            k=1+.18*np.sin((g-.5)*40)*np.exp(-(g-.5)*5)
            f=A*(1-m)+np.clip(B*k,0,255)*m
            if g<.58: f=przesun(f,t,.5)
    f=wypal(f,t,'Sofonisba Anguissola','Gra w szachy')
    return cv2.resize(np.clip(f,0,255),(OW,OH),interpolation=cv2.INTER_AREA).astype(np.uint8)
N=int(round(DL*FPS))
if PROBY:
    for t in PROBY: cv2.imwrite(OUT.replace('.mp4',f'_{t:.2f}.png'),kadr(min(int(round(t*FPS)),N-1)))
    sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
  '-ss',str(T0),'-t',str(DL),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
for n in range(N): ff.stdin.write(kadr(n).tobytes())
ff.stdin.close(); ff.wait()
