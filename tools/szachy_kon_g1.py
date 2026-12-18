"""P-szachy-dzis-b: usuwa druga, widmowa glowe skoczka g1; odtwarza pole g2, g3 i pionek g2 (z f2).
python tools/szachy_kon_g1.py [wyjscie]  -> frames/P-szachy-dzis-c.png"""
import pathlib, sys
import cv2, numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "frames/P-szachy-dzis-c.png")
src = cv2.imread(str(ROOT / "frames/P-szachy-dzis-b.png")).astype(np.float32)
X0, Y0, X1, Y1, S = 1200, 900, 1560, 1060, 4
W, H = (X1 - X0) * S, (Y1 - Y0) * S
roi = src[Y0:Y1, X0:X1]; big = np.clip(cv2.resize(roi, (W, H), interpolation=cv2.INTER_CUBIC), 0, 255)
P = lambda p: ((np.array(p, np.float32) - np.float32([X0, Y0])) * S).astype(np.float32)
def poly(p, blur=1.2):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(P(p)).astype(np.int32)], 255); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), blur)
over = lambda a, b, m: a * (1 - m[..., None]) + b * m[..., None]
warp = lambda s, d: cv2.warpPerspective(big, cv2.getPerspectiveTransform(P(s), P(d)), (W, H), flags=cv2.INTER_LINEAR)
bg = big.copy()
g3 = [(1442, 926), (1541, 927), (1541, 965.5), (1437, 965)]; g2 = [(1437, 965), (1541, 965.5), (1540, 1005), (1433, 1004)]
bg = over(bg, warp([(1235, 926.5), (1334, 927), (1331, 948), (1229, 948)], g3), poly(g3))
bg = over(bg, warp([(1325, 1005), (1430, 1006), (1426, 1047), (1318, 1046)], g2) * .93, poly(g2))
DX, DY, C = 99.5, -1, 1389.5                         # pionek f2 -> g2
pr = [(944, 8), (946, 10.5), (948.5, 12.8), (951, 12.5), (953, 9), (955, 8.2), (960, 9.3), (964, 11.5), (967, 14.5), (970, 15.5), (972, 18), (975, 22.3), (979, 23.6), (986, 23.8)]
pr += [(986 + 6.6 * np.sin(a), 23.8 * np.cos(a)) for a in np.linspace(0, np.pi / 2, 12)]
pm = poly([(C - w, y) for y, w in pr] + [(C + w, y) for y, w in pr[::-1]], 2)
e = np.zeros((H, W), np.uint8); c = P([(C + DX + 1, 988)])[0]; cv2.ellipse(e, (int(c[0]), int(c[1])), (int(24.5 * S), int(7.6 * S)), 0, 0, 360, 255, -1)
bg = bg * (1 - .55 * cv2.GaussianBlur(e.astype(np.float32) / 255, (0, 0), 1.3 * S))[..., None]
M = np.float32([[1, 0, DX * S], [0, 1, DY * S]]); bg = over(bg, cv2.warpAffine(big, M, (W, H)), cv2.warpAffine(pm, M, (W, H)))
knight = poly([(1456.5, 1000.5), (1457.5, 997.5), (1462, 994), (1469, 989), (1474.5, 984.5), (1480, 980.5), (1483.5, 977.5), (1482, 974.5), (1485.3, 974), (1485, 970.8), (1486.5, 969.6),
               (1488.8, 972), (1490.5, 969), (1492.2, 967.8), (1494, 969.5), (1499, 972.5), (1505, 977), (1511, 982.5), (1516, 989), (1520, 998), (1524, 1012), (1524, 1040), (1468, 1040), (1468, 1012), (1458, 1006)], 2)
zone = poly([(1441, 951), (1500, 951.5), (1503, 966), (1508, 979), (1500, 985), (1470, 1001), (1458, 1002.5), (1441, 1002.5)], 5)
res = over(big, bg, zone * (1 - knight))
f = lambda a: cv2.resize(a, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)
m = f(zone * (1 - knight)); m = np.clip(m * 1.02, 0, 1)[..., None]; w = np.clip(m * 15, 0, 1)
out = src.copy(); out[Y0:Y1, X0:X1] = roi * (1 - w) + f(res) * w + np.random.default_rng(3).normal(0, 1.2, m.shape) * m
cv2.imwrite(OUT, np.clip(out, 0, 255).round().astype(np.uint8)); print("ok")
