"""Kadr 06: najazd na stara katedre, flara na 'cyfrowym', ciecie pod flara na katedre cyfrowa.
uzycie: katedra_anim.py stara.png cyfrowa.png wyjscie.mp4 [ciecie_s=1.54]"""
import cv2, numpy as np, sys, subprocess
A=cv2.imread(sys.argv[1]).astype(np.float32)/255; B=cv2.imread(sys.argv[2]).astype(np.float32)/255
OUT=sys.argv[3]; CUT=float(sys.argv[4]) if len(sys.argv)>4 else 1.54
T0,DUR,FPS=33.4,2.9,24; OW,OH=1920,1080; H,W=A.shape[:2]
C=(1032.,380.)                      # srodek najazdu: twarz w rozecie
SRC=(1032.,300.)                    # zrodlo flary: gora rozety
N=int(np.ceil(DUR*FPS))
def ease(x): return x*x*(3-2*x)
def kadr(img,s):
    # skala wzgledem wypelnienia 1920x1080; najazd zmierza ku C, ale bez wyjscia poza obraz
    k=OW/W*s; cx=W/2+(C[0]-W/2)*min(1,(s-1)/.25*1.0); cy=H/2+(C[1]-H/2)*min(1,(s-1)/.25)
    cx=np.clip(cx,OW/k/2,W-OW/k/2); cy=np.clip(cy,OH/k/2,H-OH/k/2)
    M=np.float32([[k,0,OW/2-k*cx],[0,k,OH/2-k*cy]])
    return cv2.warpAffine(img,M,(OW,OH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT), M
yy,xx=np.mgrid[0:OH,0:OW].astype(np.float32)
def flara(p,a,kol):
    """p=(x,y) zrodlo na ekranie, a=sila, kol=BGR"""
    if a<=0: return 0
    dx,dy=xx-p[0],yy-p[1]; r=np.sqrt(dx*dx+dy*dy)
    core=np.exp(-(r/(60+260*a))**2)*1.4+np.exp(-(r/(500*a+80))**1.2)*.5
    streak=np.exp(-(dy/(6+10*a))**2)*np.exp(-np.abs(dx)/(900*a+100))*1.6        # anamorficzna smuga
    streak+=np.exp(-(dy/(40+60*a))**2)*np.exp(-np.abs(dx)/(600*a+60))*.35
    rays=0
    ang=np.arctan2(dy,dx)
    rays=(np.abs(np.cos(ang*6))**40)*np.exp(-r/(350*a+50))*.6                    # promienie
    f=(core+streak+rays)[...,None]*kol
    # duchy wzdluz linii przez srodek ekranu
    cx,cy=OW/2,OH/2
    for t,rad,w,gk in ((-.4,40,.25,(1,.8,.5)),(-.9,110,.12,(.9,1,.6)),(-1.5,70,.18,(1,.6,.9)),(.5,25,.3,(.7,.9,1))):
        gx,gy=cx+(cx-p[0])*t*-1, cy+(cy-p[1])*t*-1
        rr=np.sqrt((xx-gx)**2+(yy-gy)**2)
        ring=np.exp(-((rr-rad*.8)/(rad*.25))**2)*.5+np.exp(-(rr/rad)**4)*.6
        f=f+(ring*w)[...,None]*np.array(gk,np.float32)*kol
    return f*a
warm=np.array([.55,.8,1.],np.float32); cool=np.array([1.,.92,.55],np.float32)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
    '-ss',str(T0),'-t',str(N/FPS),'-i','Ster.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','slow',
    '-pix_fmt','yuv420p','-c:a','aac','-b:a','320k',OUT],stdin=subprocess.PIPE)
rng=np.random.default_rng(6)
for i in range(N):
    t=i/FPS; s=1+.16*ease(t/DUR)
    img,M=kadr(A if t<CUT else B,s)
    p=M@np.array([SRC[0],SRC[1],1],np.float32)
    # obwiednia flary: narasta 0.35 s przed cieciem, szczyt na cieciu, gasnie 0.5 s
    if t<CUT: a=ease(np.clip((t-(CUT-.38))/.38,0,1))
    else: a=np.exp(-(t-CUT)/.12)
    kol=warm*(1-np.clip((t-CUT+.04)/.12,0,1))+cool*np.clip((t-CUT+.04)/.12,0,1)
    fr=img+flara(p,a,kol)
    fr=fr+a**5*.8                                                                   # biel na szczycie zaslania ciecie
    if 0<=t-CUT<.17:                                                               # krotki cyfrowy przeskok po cieciu
        k=int(14*(1-(t-CUT)/.17)); fr[...,2]=np.roll(fr[...,2],k,1); fr[...,0]=np.roll(fr[...,0],-k,1)
        for _ in range(4):
            y0=rng.integers(0,OH-40); hh=rng.integers(6,30); fr[y0:y0+hh]=np.roll(fr[y0:y0+hh],rng.integers(-60,60),1)
    fr=1-np.exp(-np.clip(fr,0,None)*1.0) if False else np.clip(fr,0,1)
    ff.stdin.write((fr*255+.5).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
