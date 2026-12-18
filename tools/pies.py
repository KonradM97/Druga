"""P-thanatos-dzis -> -b: pies bez brazowego plata za uchem; zwykly czarny kark."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"; im = cv2.imread(str(F / "P-thanatos-dzis.png")); X, Y, W, H, K = 1550, 555, 55, 70, 8
c = im[Y:Y + H, X:X + W].astype(np.float32)
def mask(p, soft):
    m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)[..., None]
plat = mask([(1567.5, 570.5), (1573, 570.8), (1576, 573.5), (1580, 581), (1582.5, 590), (1583, 600), (1584, 609.5), (1581.5, 609.5), (1576.8, 601), (1575, 596), (1572.5, 588), (1570, 580), (1568.5, 575)], .6)
sciana = im[Y:Y + H, X + 22:X + 22 + W].astype(np.float32)                                          # tynk tuz obok
kark = mask([(1566, 570.2), (1569.5, 572.8), (1573, 577.5), (1576, 584), (1578.2, 592), (1579.6, 600), (1582.2, 608.5), (1580.8, 607.5), (1577, 601.3), (1574, 597.5), (1571.3, 590), (1569, 582), (1567.3, 575)], .55)

baza = c[35:48, 17:22].reshape(-1, 3).mean(0); n = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 5, (H, W)).astype(np.float32), (0, 0), .8)[..., None]
futro = np.ones_like(c) * baza * .92 + n
a = np.clip(kark * 1.15, 0, 1); p = plat * (1 - a); out = (c * (1 - p) + sciana * p) * (1 - a) + futro * a
r = im.copy(); r[Y:Y + H, X:X + W] = np.clip(out, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-thanatos-dzis-b.png"), r)
