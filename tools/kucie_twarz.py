"""Oryginalna glowa Claudii (P-kucie-dzis) na P-kucie-pret -> frames/P-kucie-pret-b.png"""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
a, b = (cv2.imread(str(F / f"{n}.png")).astype(np.float32) for n in ("P-kucie-dzis", "P-kucie-pret")); h, w = a.shape[:2]
g = lambda i: cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (0, 0), 1)[200:400, 300:490]
(dx, dy), r = cv2.phaseCorrelate(g(a), g(b), cv2.createHanningWindow((190, 200), cv2.CV_32F)); print("przesuniecie", round(dx, 2), round(dy, 2), round(r, 2))
a = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32([(365, 203), (395, 208), (412, 230), (420, 262), (422, 305), (404, 312), (392, 330), (362, 330), (352, 312), (312, 310), (312, 270), (322, 230), (342, 208)])], 1)
m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]; cv2.imwrite(str(F / "P-kucie-pret-b.png"), np.clip(b * (1 - m) + a * m, 0, 255).round().astype(np.uint8))
