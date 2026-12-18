"""P-stanczyk-dzis-3 z glowa z P-stanczyk-dzis (twarz wierna oryginalowi); reszta kadru bez zmian.
python tools/stanczyk_twarz.py [wyjscie]  -> frames/P-stanczyk-dzis-4.png"""
import pathlib, sys
import cv2, numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "frames/P-stanczyk-dzis-4.png")
a = cv2.imread(str(ROOT / "frames/P-stanczyk-dzis.png")).astype(np.float32); b = cv2.imread(str(ROOT / "frames/P-stanczyk-dzis-3.png")).astype(np.float32)
h, w = b.shape[:2]
a = cv2.warpAffine(a, np.float32([[1, 0, .9], [0, 1, -.9]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
pts = [(1060, 180), (1068, 145), (1085, 120), (1110, 106), (1140, 100), (1175, 108), (1205, 130), (1225, 165), (1237, 210), (1241, 250), (1235, 280), (1221, 296),
       (1204, 309), (1180, 317.5), (1151, 321.5), (1133, 321.5), (1118, 309), (1104, 296), (1088, 300), (1068, 293), (1058, 270), (1055, 225)]
m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(pts) * 4)], 255)
m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
soft, hard = cv2.GaussianBlur(m, (0, 0), 4), cv2.GaussianBlur(m, (0, 0), 1)
yy = np.clip((np.arange(h, dtype=np.float32)[:, None] - 285) / 15, 0, 1); m = (soft * (1 - yy) + hard * yy)[..., None]   # we wlosach miekko, przy kolnierzu ostro
cv2.imwrite(OUT, np.clip(b * (1 - m) + a * m, 0, 255).round().astype(np.uint8)); print("ok")
