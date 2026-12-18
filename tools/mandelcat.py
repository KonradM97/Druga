"""Ikona profilu MandelCat: zbior Mandelbrota obrocony bulwa do gory (bulwa = glowa, kardioida = tulow), czarny na bialym,
z uszami, oczami, wasami i ogonem. Czarno-biala, 2048 px (do przyciecia w kolo). uzycie: mandelcat.py wyjscie.png [negatyw]"""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
N=4096; NEG=len(sys.argv)>2                       # 2x nadprobkowanie -> 2048
R0,R1=-1.80,0.78; CY=(R0+R1)/2; SP=(R1-R0)       # os pionowa obrazu = os rzeczywista (gora = -2)
s=SP/N; y,x=np.mgrid[:N,:N]
c=(R0+y*s)+1j*((x-N/2)*s)
z=np.zeros_like(c); it=np.zeros(c.shape,np.int16); M=np.ones(c.shape,bool)
for k in range(400):
    z[M]=z[M]**2+c[M]; esc=M&(np.abs(z)>2); it[esc]=k; M&=~esc
zbior=M                                          # True = w zbiorze (czarny)
P=lambda re,im:((im/s)+N/2,(re-R0)/s)            # punkt plaszczyzny -> piksel
im=Image.fromarray(np.where(zbior,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
# uszy na glowie (kolo: srodek -1, promien 0.25): wezsze i bardziej pionowe, lekko zaokraglony czubek
for sg in (-1,1):
    def na(a,r): a=np.radians(a); return P(-1-r*np.cos(a), sg*r*np.sin(a))
    d.polygon([na(12,.22),na(36,.47),na(62,.22)],fill=0)
# oczy (biale, migdalowe, z pionowa zrenica)
for sg in (-1,1):
    ex,ey=P(-1.02,sg*.095); rx,ry=.052/s,.034/s
    d.ellipse([ex-rx,ey-ry,ex+rx,ey+ry],fill=255); d.ellipse([ex-.012/s,ey-ry*.9,ex+.012/s,ey+ry*.9],fill=0)
nx,ny=P(-.93,0); d.polygon([(nx-.025/s,ny-.012/s),(nx+.025/s,ny-.012/s),(nx,ny+.02/s)],fill=255)
# wasy: biale na glowie, czarne poza nia (glowa = geometryczne kolo, bez postrzepien)
glowa=np.abs(c+1)<.25
lay=Image.new('L',im.size,0); dl=ImageDraw.Draw(lay)
for sg in (-1,1):
    for k,a in enumerate((-10,0,10)):
        t=np.radians(a); x0,y0=P(-.905+.012*k,sg*.06); x1,y1=P(-.905+.012*k+.40*np.sin(t)*.5,sg*(.06+.40*np.cos(t)))
        dl.line([x0,y0,x1,y1],fill=255,width=int(.008/s))
ar=np.array(im); w=np.array(lay)>0; ar[w&glowa]=255; ar[w&~glowa]=0; im=Image.fromarray(ar); d=ImageDraw.Draw(im)
# ogon: gladki (kolka wzdluz krzywej), wychodzi z prawego dolu tulowia, idzie w bok i zawija sie do gory
u=np.linspace(0,1,900); kat=np.pi*(-.15+1.15*u**1.1); r=.24-.05*u
cx_,cy_=.24,.50                                    # srodek luku (re, im)
for ui,ki,ri in zip(u,kat,r):
    re=cx_+ri*np.cos(ki); imv=cy_+ri*np.sin(ki); x0,y0=P(re,imv); g=(.048-.022*ui)/s/2
    d.ellipse([x0-g,y0-g,x0+g,y0+g],fill=0)
im=im.resize((2048,2048),Image.LANCZOS)
if NEG: im=Image.eval(im,lambda v:255-v)
im.save(sys.argv[1])
