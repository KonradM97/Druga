"""Nowy mundur (P-stanczyk-dzis-5, -6) + oryginalne glowy (P-stanczyk-dzis, -2).
python tools/stanczyk_mundur_twarz.py  -> frames/P-stanczyk-dzis-5b.png (kadr 17), -6b.png (kadr 36)"""
import pathlib, sys
import cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"; OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else F
HAIR = [(1221, 283), (1234, 272), (1239, 250), (1235, 210), (1223, 165), (1203, 130), (1175, 108), (1140, 101), (1110, 107), (1086, 121), (1069, 146), (1061, 180), (1056, 225), (1059, 270), (1068, 290), (1086, 297), (1103, 294), (1117, 307)]
JAW = {"5": [(1131, 320), (1141, 322.5), (1153, 321), (1166, 312), (1177, 303), (1190, 297), (1205, 290)], "6": [(1131, 317), (1141, 320.5), (1153, 318.5), (1165, 310), (1175, 301), (1190, 295), (1205, 287)]}
for a, n, dx, dy in (("P-stanczyk-dzis", "5", 1.5, -1.2), ("P-stanczyk-dzis-2", "6", .1, .7)):
    old, new = (cv2.imread(str(F / f)).astype(np.float32) for f in (a + ".png", f"P-stanczyk-dzis-{n}.png")); h, w = new.shape[:2]
    old = cv2.warpAffine(old, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(HAIR + JAW[n]) * 4)], 255); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    y = np.clip((np.arange(h, dtype=np.float32)[:, None] - 278) / 14, 0, 1); m = (cv2.GaussianBlur(m, (0, 0), 4) * (1 - y) + cv2.GaussianBlur(m, (0, 0), 1.2) * y)[..., None]
    cv2.imwrite(str(OUT / f"P-stanczyk-dzis-{n}b.png"), np.clip(new * (1 - m) + old * m, 0, 255).round().astype(np.uint8))
print("ok")
