"""Kadr zerowy Rejtana: ochroniarze z kadru 2 s w tych samych miejscach; widac ich tylko w szparze przymknietych drzwi.
uzycie: rejtan0_ochrona.py kadr2s.png kadr0s.png wyjscie.png"""
import cv2, numpy as np, sys
a=cv2.imread(sys.argv[1]).astype(np.float32); b=cv2.imread(sys.argv[2]).astype(np.float32)
m=np.zeros(a.shape[:2],np.float32); m[336:762,1742:1771]=1          # szpara miedzy skrzydlami drzwi w kadrze 0 s
m=cv2.GaussianBlur(m,(0,0),1.0)
o=b*(1-m[...,None])+a*.93*m[...,None]                                  # kadr 0 s jest ok. 7% ciemniejszy
cv2.imwrite(sys.argv[3],np.clip(o+.5,0,255).astype(np.uint8))
