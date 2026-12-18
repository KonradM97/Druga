"""Dodatkowy palec przy prawej dloni zeglarza: P-nec-mergitur -> -b oraz P-nec-mergitur-dlonie -> -b (ten sam fragment, powiekszony)."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
a, b = (cv2.imread(str(F / f"{n}.png")) for n in ("P-nec-mergitur", "P-nec-mergitur-dlonie")); h, w = a.shape[:2]
X, Y, W, H, K = 930, 550, 170, 110, 10                                                    # punkty: wycinek x10, poczatek (930, 560)
up = cv2.resize(a[Y:Y + H, X:X + W], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32)
P = [(1092, 212), (1128, 236), (1162, 276), (1184, 328), (1194, 385), (1204, 430), (1250, 425), (1335, 352), (1315, 318), (1276, 285), (1266, 212), (1180, 200), (1105, 203)]
m = np.zeros(up.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P) + (0, 100)], 255); m = cv2.GaussianBlur(m, (0, 0), 5)[..., None].astype(np.float32) / 255
cl = cv2.warpAffine(up, np.float32([[1, 0, -85], [0, 1, 165]]), (W * K, H * K), borderMode=cv2.BORDER_REFLECT)   # obrecz kola przedluzona wzdluz sloja
new = cv2.resize(up * (1 - m) + cl * m, (W, H), interpolation=cv2.INTER_AREA); sm = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)[..., None]
A = a.astype(np.float32); s = np.clip(sm * 4, 0, 1); A[Y:Y + H, X:X + W] = A[Y:Y + H, X:X + W] * (1 - s) + new * s; A = np.clip(A, 0, 255).round().astype(np.uint8)
cv2.imwrite(str(F / "P-nec-mergitur-b.png"), A)
# 14 = wycinek 11: znajdz przeksztalcenie i przenies tylko zmieniony fragment
o = cv2.SIFT_create(6000); g = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY); ka, da = o.detectAndCompute(g(a), None); kb, db = o.detectAndCompute(g(b), None)
q = [x for x, y in cv2.BFMatcher().knnMatch(da, db, k=2) if x.distance < .7 * y.distance]
M, inl = cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in q]), np.float32([kb[x.trainIdx].pt for x in q]), ransacReprojThreshold=1.5)
warp = lambda i: cv2.warpAffine(i.astype(np.float32), M, (w, h), flags=cv2.INTER_CUBIC)
wa = warp(a); wA = warp(A); dm = np.zeros((h, w), np.float32); dm[Y:Y + H, X:X + W] = s[..., 0]; dm = np.clip(warp(dm), 0, 1)[..., None]
full = dm > .01; full = full[..., 0]; res = b.astype(np.float32) - wa; print(np.round(M, 3).tolist(), int(inl.sum()), "roznica wycinka", round(float(np.abs(res[full]).mean()), 2))
B = b * (1 - dm) + wA * dm; cv2.imwrite(str(F / "P-nec-mergitur-dlonie-b.png"), np.clip(B, 0, 255).round().astype(np.uint8))
