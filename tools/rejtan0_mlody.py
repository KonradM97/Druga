"""Kadr zerowy Rejtana: z edycji modelem bierzemy tylko mlodego pracownika (jasnoszara marynarka); reszta bez zmian.
uzycie: rejtan0_mlody.py kadr0.png edycja.png wyjscie.png"""
import cv2, numpy as np, sys
b=cv2.imread(sys.argv[1]).astype(np.float32); d=cv2.imread(sys.argv[2]).astype(np.float32)
m=np.zeros(b.shape[:2],np.float32)
m[340:432,428:528]=1                         # glowa mlodego (pod glowa mezczyzny za nim)
m[420:700,392:548]=1                         # tulow
m=cv2.GaussianBlur(m,(0,0),4)
k=np.zeros_like(m); cv2.ellipse(k,(362,466),(50,48),0,0,360,1,-1)   # kobieta z kokiem stoi z przodu: zostaje z kadru 0
m*=1-cv2.GaussianBlur(k,(0,0),3)
o=b*(1-m[...,None])+d*m[...,None]
cv2.imwrite(sys.argv[3],np.clip(o+.5,0,255).astype(np.uint8))
