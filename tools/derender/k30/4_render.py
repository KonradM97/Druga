import cv2, numpy as np
im=cv2.imread('C:/Users/Konrad/AppData/Local/Temp/claude/s/961068079633/scratchpad/k30d/kadr.png'); H,W=im.shape[:2]
q=np.load('mesh.npz');V,T,R=q['V'],q['T'],q['R'];Z=np.load('Z.npy');band=np.load('band.npy');L=np.load('L.npy');F=np.load('F.npy')
m=(L>0).astype(np.uint8)
# tlo bez resztek postaci przy krawedziach
ring=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
ch=np.zeros_like(m); ch[690:,560:1720]=1; 
small=cv2.dilate(m,np.ones((5,5),np.uint8)); ring=np.where(ch>0,small,ring)
bg=cv2.inpaint(im,ring,5,cv2.INPAINT_TELEA)
# normalne na trojkat: dopasowanie plaszczyzny przez wierzcholki cofniete do srodka
Zs=cv2.GaussianBlur(Z,(0,0),2)
P=V[T]; C=P.mean(1,keepdims=True); Pi=C+(P-C)*.75
ii=Pi.round().astype(int); z=Zs[ii[:,:,1].clip(0,H-1),ii[:,:,0].clip(0,W-1)]
A=np.c_[Pi[:,1]-Pi[:,0],z[:,1]-z[:,0]];B=np.c_[Pi[:,2]-Pi[:,0],z[:,2]-z[:,0]]
N=np.cross(A,B); N*=np.sign(N[:,2:3]); N/=np.linalg.norm(N,axis=1,keepdims=True)
Nf=N; l=np.array([.42,-.5,.76]);l/=np.linalg.norm(l); l2=np.array([-.8,.1,.6]);l2/=np.linalg.norm(l2)
sw=.30+.62*np.clip(N@l,0,1)+.14*np.clip(N@l2,0,1)
c=C[:,0].round().astype(int); bd=band[c[:,1].clip(0,H-1),c[:,0].clip(0,W-1)]
sw+=np.where(np.isin(R,(1,4)),.0042,.0016)*np.clip(bd,-45,45)
hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),2),cv2.COLOR_BGR2HSV)[c[:,1].clip(0,H-1),c[:,0].clip(0,W-1)].astype(int)
R[(R==2)&(hsv[:,0]<13)&(hsv[:,1]>150)&(hsv[:,2]>85)&(c[:,0]>440)&(c[:,1]<280)]=5
sw=np.where(R==3,.16+sw*.9,sw)
OKO=[[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246],[263,249,390,373,374,380,381,382,362,398,384,385,386,387,388,466]]
BAZA={1:(205,202,198),2:(112,104,100),3:(186,182,180),4:(186,182,180),5:(60,140,245)}
LIN={1:(96,84,76),2:(205,190,178),3:(84,72,66),4:(84,72,66),5:(20,60,150)}
K=3
def oczy(big,bial,lin,tecz,zr):
    for e,(i0) in zip(OKO,(468,473)):
        pts=((F[e,:2]+.5)*K).round().astype(np.int32)
        mk=np.zeros(big.shape[:2],np.uint8); cv2.fillPoly(mk,[pts],255)
        t=big.copy(); cv2.fillPoly(t,[pts],bial)
        s=(F[i0,:2]+.5)*K; r=np.hypot(*(F[i0+1:i0+5,:2]-F[i0,:2]).T).max()*K
        n=14; a=np.arange(n)*2*np.pi/n; o=lambda q:(s+q*r*np.c_[np.cos(a),np.sin(a)]).round().astype(np.int32)
        for p in o(3.2): cv2.line(t,tuple(s.round().astype(int).tolist()),tuple(p.tolist()),lin,2,cv2.LINE_AA)
        cv2.polylines(t,[o(1.7)],True,lin,2,cv2.LINE_AA)
        cv2.fillPoly(t,[o(1.)],tecz,cv2.LINE_AA)
        for p in o(1.): cv2.line(t,tuple(s.round().astype(int).tolist()),tuple(p.tolist()),lin,2,cv2.LINE_AA)
        cv2.polylines(t,[o(1.)],True,lin,4,cv2.LINE_AA); cv2.fillPoly(t,[o(.42)],zr,cv2.LINE_AA)
        big[mk>0]=t[mk>0]; cv2.polylines(big,[pts],True,lin,5,cv2.LINE_AA)
def rys(tryb):
    big=cv2.resize(bg,(W*K,H*K),interpolation=cv2.INTER_CUBIC)
    Q=((P+.5)*K*16).round().astype(np.int32)
    def war(a,al):  # przezroczystosc linii
        pass
    if tryb=='A':
        for k in(1,4,3,2,5):
            u=cv2.resize((L==k).astype(np.uint8)*255,(W*K,H*K),interpolation=cv2.INTER_CUBIC)>127
            big[u]=[int(x*.5) for x in BAZA[k]]
        for k in(1,4,3,2,5):
            for t in np.where(R==k)[0]:
                f=[int(np.clip(x*sw[t],0,255)) for x in BAZA[k]]
                cv2.fillPoly(big,[Q[t]],f,cv2.LINE_AA,4); cv2.polylines(big,[Q[t]],True,f,2,cv2.LINE_AA,4)
        ln=big.copy()
        for k in(1,4,3,2,5):
            cv2.polylines(ln,list(Q[R==k]),True,LIN[k],3,cv2.LINE_AA,4)
        big=cv2.addWeighted(ln,.72,big,.28,0); oczy(big,(222,220,216),(84,72,66),(120,108,100),(40,32,28))
    else:
        mk=cv2.resize(m*255,(W*K,H*K),interpolation=cv2.INTER_LINEAR)
        mk=cv2.GaussianBlur(mk,(0,0),3)[:,:,None]/255.
        big=(big*(1-.93*mk)+np.array([20,13,10])*.93*mk).astype(np.uint8)
        ln=np.zeros_like(big)
        for k in(1,4,3,2,5):
            kol={1:(235,220,205),2:(60,135,250),3:(250,235,170),4:(250,235,170),5:(60,135,250)}[k]
            for t in np.where(R==k)[0]:
                f=float(np.clip(.28+.85*sw[t],0,1)); cv2.polylines(ln,[Q[t]],True,[int(x*f) for x in kol],3,cv2.LINE_AA,4)
        gl=cv2.GaussianBlur(ln,(0,0),9)
        big=np.clip(big.astype(np.float32)+ln*.9+gl*.45,0,255).astype(np.uint8)
    if tryb=='B': oczy(big,(40,28,20),(255,245,200),(90,70,40),(255,245,200))
    return cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
for t in'AB': cv2.imwrite(f'glitch_{t}.png',rys(t))
# tlo = oryginal co do piksela poza najblizszym otoczeniem postaci
dist=cv2.distanceTransform(1-m,cv2.DIST_L2,5)
for t,(a,b) in {'A':(9,14),'B':(12,34)}.items():
    w=np.clip((b-dist)/(b-a),0,1)[:,:,None]; g=cv2.imread(f'glitch_{t}.png')
    o=np.round(g*w+im*(1-w)).astype(np.uint8); cv2.imwrite(f'glitch_{t}.png',o)
    print(t,'zmienione poza obwodka:',int((np.abs(o.astype(int)-im).max(2)[dist>=b]>0).sum()))
