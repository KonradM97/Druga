"""P-kucie-pret-c -> -d: inzynier ma jeden zegarek (bez tego przy planie), kleszcze na scianie maja dwie raczki zamiast raczki i klucza."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
out = cv2.imread(str(F / "P-kucie-pret-c.png")).astype(np.float32); rng = np.random.default_rng(4); K = 6
def box(X, Y, W, H):
    def mask(*ps, soft=.6):
        m = np.zeros((H * K, W * K), np.uint8)
        for p in ps: cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        return (cv2.GaussianBlur(m, (0, 0), soft) if soft else m)[..., None]
    return out[Y:Y + H, X:X + W].copy(), mask
# 1. zegarek: najpierw mur za nadgarstkiem, potem skora miedzy dlonia a przedramieniem
X, Y, W, H = 1100, 300, 90, 80; c, mask = box(X, Y, W, H)
m = mask([(1145, 326), (1158, 326), (1158, 352), (1150, 352), (1145, 338)], soft=.8); mur = out[Y:Y + H, X + 12:X + 12 + W]; c = c * (1 - m) + mur * m
T0, T1, B0, B1 = (np.float32(p) for p in ((1127.2, 341), (1145.2, 334), (1131.6, 354.5), (1152.6, 352)))
src = cv2.GaussianBlur(out, (0, 0), .8); yy, xx = np.mgrid[0:H * K, 0:W * K].astype(np.float32); P = np.stack([(xx + .5) / K + X, (yy + .5) / K + Y], -1)
u = np.full(P.shape[:2], .5, np.float32); v = u.copy()                                        # odwrocenie siatki dwuliniowej
for _ in range(25):
    L, R = T0 + (B0 - T0) * v[..., None], T1 + (B1 - T1) * v[..., None]; d = R - L; u = ((P - L) * d).sum(-1) / (d * d).sum(-1)
    A, B = T0 + (T1 - T0) * u[..., None], B0 + (B1 - B0) * u[..., None]; d = B - A; v = ((P - A) * d).sum(-1) / (d * d).sum(-1)
ins = cv2.resize(((u > 0) & (u < 1) & (v > 0) & (v < 1)).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA); uc = np.clip(u, .06, .9)[..., None]
smp = lambda q: cv2.remap(src, (q - .5).astype(np.float32), None, cv2.INTER_LINEAR)
t, b = smp(T0 + (T1 - T0) * uc + (-.4, -1.2)), smp(B0 + (B1 - B0) * uc + (.4, 1.2)); vv = np.clip(v, 0, 1)[..., None]; vv = vv * vv * (3 - 2 * vv)
skin = cv2.resize(t * (1 - vv) + b * vv, (W, H), interpolation=cv2.INTER_AREA) + cv2.GaussianBlur(rng.normal(0, 3.2, (H, W)), (0, 0), .6)[..., None]
a = cv2.GaussianBlur(ins, (0, 0), .7)[..., None]; out[Y:Y + H, X:X + W] = c * (1 - a) + skin * a
# 2. kleszcze
X, Y, W, H = 1440, 190, 130, 250; c, mask = box(X, Y, W, H)
zdrowe = mask([(1527, 228), (1539, 290), (1543, 338), (1524, 338), (1522, 300)], [(1495, 226), (1507, 226), (1499, 280), (1495, 285)], [(1460, 268), (1477, 268), (1474, 330), (1460, 330)], [(1463, 332), (1473, 332), (1476, 356), (1497, 358), (1496, 428), (1470, 428), (1463, 370)], [(1525, 340), (1550, 340), (1552, 428), (1514, 428), (1515, 362)], soft=0)[..., 0] > .99
ok = zdrowe.astype(np.float32); num, den = np.zeros_like(c), np.zeros((H, W), np.float32)
for s, w in (((9, 1), 1), ((22, 2.5), .02), ((40, 9), 5e-4)): num += w * cv2.GaussianBlur(c * ok[..., None], (0, 0), sigmaX=s[0], sigmaY=s[1]); den += w * cv2.GaussianBlur(ok, (0, 0), sigmaX=s[0], sigmaY=s[1])
t = out[350:425, 1518:1548]; t = t - cv2.GaussianBlur(t, (0, 0), 2.5); t = np.hstack([t, t[:, ::-1]]); t = np.vstack([t, t[::-1]]); wall = num / den[..., None] + np.tile(t, (2, 3, 1))[:H, :W]
m = mask([(1518.5, 209), (1526, 211), (1527, 225), (1523, 262), (1518, 300), (1521, 316), (1523, 335), (1517, 352), (1513, 362), (1513, 400), (1511, 424), (1498, 427), (1500, 400), (1500, 354), (1485, 354), (1475, 338), (1476, 318), (1484, 311), (1490, 305), (1494, 290), (1499, 266), (1508, 232)], soft=.9)
orig = c.copy(); c = c * (1 - m) + wall * m
rm = mask([(1524.5, 207), (1530, 206), (1537, 235), (1546.5, 280), (1554, 322), (1554, 331), (1549, 333), (1545.5, 325), (1537, 285), (1529, 240)], soft=.6)
M = np.float32([[-.85, 0, (1523 - X) * 1.85], [0, 1, 0]]); w = lambda i: cv2.warpAffine(i, M, (W, H), flags=cv2.INTER_LINEAR)
r = w(rm)[..., None]; c = c * (1 - r) + w(orig) * r; out[Y:Y + H, X:X + W] = c
cv2.imwrite(str(F / "P-kucie-pret-d.png"), np.clip(out, 0, 255).round().astype(np.uint8))
