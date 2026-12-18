"""Kadr zerowy Rejtana: portret Claudii wklejony 1:1 z kadru 10 (portret sie nie rusza).
uzycie: rejtan0_portret.py kadr10.png kadr0.png wyjscie.png"""
import cv2, numpy as np, sys
a=cv2.imread(sys.argv[1]).astype(np.float32); b=cv2.imread(sys.argv[2]).astype(np.float32)
m=np.zeros(a.shape[:2],np.float32); m[0:432,1050:1442]=1
m[335:440,975:1092]=0          # glowa prezesa
m[372:440,1132:1258]=0         # glowa dyrektora
m=cv2.GaussianBlur(m,(0,0),3)
o=b*(1-m[...,None])+a*m[...,None]
cv2.imwrite(sys.argv[3],np.clip(o+.5,0,255).astype(np.uint8))
