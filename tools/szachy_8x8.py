"""P-szachy-dzis: szachownica 9 rzedow -> 8. Rzedy 1-4 zostaja, pas rzad 5 - tylna rama rysowany od nowa (4 rzedy zamiast 5).
Wymaga: opencv-python-headless, numpy.   python tools/szachy_8x8.py  -> frames/P-szachy-dzis-b.png"""
import pathlib, sys
import cv2, numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "frames/P-szachy-dzis-b.png")
src = cv2.imread(str(ROOT / "frames/P-szachy-dzis.png")).astype(np.float32)
X0, Y0, X1, Y1, S = 840, 520, 1700, 930, 4
W, H = (X1 - X0) * S, (Y1 - Y0) * S
roi = src[Y0:Y1, X0:X1]
big = np.clip(cv2.resize(roi, (W, H), interpolation=cv2.INTER_CUBIC), 0, 255)
P = lambda pts: ((np.array(pts, np.float32) - np.float32([X0, Y0])) * S).astype(np.float32)
rng = np.random.default_rng(7)

def poly(pts, blur=1.2):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(P(pts)).astype(np.int32)], 255)
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), blur * S / 2)
def smooth(prof):                                   # [(y, polszerokosc)] -> gesciej
    ys = np.array([p[0] for p in prof], float); ws = np.array([p[1] for p in prof], float)
    y = np.arange(ys[0], ys[-1] + .01, .25); return y, np.interp(y, ys, ws)
def lathe(cx, prof, blur=.7):
    y, w = smooth(prof); return poly([(cx - a, b) for a, b in zip(w, y)] + [(cx + a, b) for a, b in zip(w[::-1], y[::-1])], blur)
def ball(cy, r, y0=None, y1=None):
    y0 = cy - r if y0 is None else y0; y1 = cy + r if y1 is None else y1
    return [(y, max(0., r * r - (y - cy) ** 2) ** .5) for y in np.arange(y0, y1, .5)]
def base(yc, hw, d):                                # przednia polowa elipsy podstawy
    return [(yc + d * np.sin(a), hw * np.cos(a)) for a in np.linspace(0, np.pi / 2, 14)]
def over(dst, img, m): return dst * (1 - m[..., None]) + img * m[..., None]
def move(a, cx, fy, nx, ny, k=1., interp=cv2.INTER_LINEAR):   # punkt (cx,fy) -> (nx,ny), skala k
    c, f = P([(cx, fy)])[0]; n, g = P([(nx, ny)])[0]
    return cv2.warpAffine(a, np.float32([[k, 0, n - k * c], [0, k, g - k * f]]), (W, H), flags=interp, borderMode=cv2.BORDER_CONSTANT)

# ---------- maski z oryginalu
pawnprof = lambda dy: [(y + dy, w) for y, w in ball(757, 12.3, 744.7, 765.5) + [(766.5, 10.5), (768, 12), (771, 12.3), (773.5, 11), (775.5, 7), (780, 7), (785, 8),
            (789, 9.5), (792, 11.5), (795, 13.5), (797.5, 17), (800, 21), (803, 22.6), (809, 22.8)] + base(810, 22.8, 6.6)]
PAWN = {"a": (961.5, -1.5), "d": (1222, 0.), "g": (1507, 0.), "h": (1595.5, 2.)}
pawnm = {k: lathe(cx, pawnprof(dy)) for k, (cx, dy) in PAWN.items()}
knight = poly([(1117, 789), (1121, 785.5), (1127, 786.5), (1134, 790), (1139, 797), (1147, 803), (1154.5, 808), (1156.5, 814), (1156, 821), (1151, 827), (1146.5, 826),
               (1143, 823.5), (1135, 824), (1140, 831), (1145, 839), (1147.5, 845), (1149.5, 850), (1146, 854), (1136, 857), (1121, 858), (1107, 856), (1100, 852),
               (1099.5, 844), (1103, 838), (1105.5, 828), (1107, 816), (1109, 805), (1112, 796)], .8)
bishop_c4 = np.maximum(lathe(1081, ball(838.5, 4.8) + [(843.5, 3)]), lathe(1081.5, ball(857, 15.7, 842.5, 871.5) + [(873, 9.5), (875, 12), (877, 17), (880, 18.5), (883, 17.5),
               (886, 12), (888, 9), (892, 9), (897, 13)]))
pawn_e4 = lathe(1289.3, ball(861.5, 12.3, 849.2, 870) + [(871, 11), (872, 12.8), (875, 13), (877.5, 11), (879.5, 7.5), (885, 8), (889, 9.5), (893, 12.5)])

# hetman + dlon: GrabCut
def grab():
    x0, y0, x1, y1 = 1200, 525, 1475, 810; im = src[y0:y1, x0:x1].astype(np.uint8); im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    g = np.full(im.shape[:2], cv2.GC_BGD, np.uint8); q = lambda p: np.int32((np.array(p) - (x0, y0)) * 2)
    cv2.fillPoly(g, [q([(1200, 545), (1370, 535), (1415, 550), (1456, 620), (1456, 712), (1444, 712), (1446, 730), (1434, 762), (1443, 775), (1443, 790), (1408, 796), (1375, 790),
                        (1375, 775), (1386, 760), (1372, 722), (1378, 712), (1395, 712), (1396, 703), (1340, 690), (1290, 660), (1200, 660)])], cv2.GC_PR_FGD)
    cv2.fillPoly(g, [q([(1395, 745), (1420, 745), (1427, 757), (1436, 772), (1435, 784), (1408, 789), (1382, 784), (1382, 772), (1390, 757)])], cv2.GC_FGD)
    cv2.fillPoly(g, [q([(1200, 590), (1360, 570), (1400, 580), (1380, 625), (1340, 630), (1200, 630)])], cv2.GC_FGD)
    cv2.circle(g, tuple(int(v) for v in q([(1410, 695)])[0]), 8, cv2.GC_FGD, -1)
    cv2.grabCut(im, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    m = ((g == 1) | (g == 3)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.float32)
    full = np.zeros((H, W), np.float32); m = cv2.resize(m, None, fx=S / 2, fy=S / 2, interpolation=cv2.INTER_LINEAR)
    a, b = (y0 - Y0) * S, (x0 - X0) * S; full[a:a + m.shape[0], b:b + m.shape[1]] = m
    full = cv2.GaussianBlur(full, (0, 0), 3); return np.clip((full - .35) / .5, 0, 1)
hand = grab()
qbase = lathe(1408.7, [(757, 22), (762, 23), (765, 22), (769, 25), (773, 28), (777, 29), (780, 29.3), (784, 29.5)] + base(785, 29.3, 7))
low = np.zeros((H, W), np.float32); low[int((766 - Y0) * S):] = 1
hand = np.where(low > 0, qbase, hand)

# ---------- figury tylnej linii: uzupelnienie symetria tam, gdzie zaslanialy je pionki
def mirror(img, cx):
    c = (cx - X0) * S; return cv2.warpAffine(img, np.float32([[-1, 0, 2 * c], [0, 1, 0]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def repaired(cx, m, side):                          # side=+1: prawa strona dobra
    good = np.zeros((H, W), np.float32); c = int((cx - X0) * S)
    if side > 0: good[:, c:] = 1
    else: good[:, :c] = 1
    low = np.zeros((H, W), np.float32); low[int((735 - Y0) * S):] = 1
    use = cv2.GaussianBlur(np.maximum(good, 1 - low), (0, 0), 4); return over(mirror(big, cx), big, use)
rookm = lathe(981.5, [(689.5, 19), (691, 20), (707, 19.5), (711, 17), (713, 13.5), (722, 13), (732, 14.5), (738, 16.5), (741, 18.5), (744, 19.5), (747, 22.5), (751, 25.5), (755, 26.6),
                      (763, 26.6)] + base(764.5, 26.5, 7.5))
bishm = np.maximum(lathe(1480.8, ball(689.3, 5) + [(694, 4)]), lathe(1480.5, [(693.5, 6), (695, 7.5), (698, 8)] + ball(713, 15.8, 699.5, 724.5) + [(725, 11), (727, 13.5), (730, 14.3),
                 (733, 12), (736, 10.5), (739, 12), (743, 15.5), (747, 20), (751, 24), (756, 25.5), (764, 25)] + base(765.5, 24.6, 7.5)))
low8 = lambda cx, hw, yc, d: lathe(cx, [(742, hw * .72), (746, hw * .85), (751, hw * .97), (755, hw), (yc - 1, hw * .99)] + base(yc, hw * .98, d))
rook_a, bish_f = repaired(981.5, rookm, 1), repaired(1480.5, bishm, -1)
bish_c, queen_d = repaired(1151.2, None, 1), repaired(1233.8, None, 1)

# ---------- czyste tlo
plate = big.copy()
def patch(x0, y0, x1, y1, dx, f=3):                 # kopiuj z (x+dx)
    m = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f); plate[:] = over(plate, np.roll(big, -int(dx * S), 1), m)
patch(1453, 735, 1487, 757, 74, 1.5); patch(1484, 735, 1526, 757, 41, 1.5)   # goniec z g8: rama z prawej strony
patch(1436, 672, 1490, 741, 74, 5); patch(1484, 672, 1512, 741, 50, 5)       # i trawa, az pod dlon, zeby szew schowal sie za palcami
patch(1036, 733, 1078, 757, 40, 2)                  # "duch" na b8
small = cv2.resize(plate, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(np.uint8)
hm = cv2.resize(hand, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA) > .02; hm = cv2.dilate(hm.astype(np.uint8), np.ones((5, 5), np.uint8))
blob = np.zeros_like(hm); cv2.fillPoly(blob, [np.int32(np.array([(1126, 746), (1128, 733), (1137, 718), (1142, 718), (1141, 734), (1138, 746)]) - (X0, Y0))], 1)
inp = cv2.inpaint(small, np.maximum(hm, blob), 5, cv2.INPAINT_TELEA).astype(np.float32); ib = cv2.resize(inp, (W, H), interpolation=cv2.INTER_CUBIC)
plate = over(plate, ib, cv2.GaussianBlur(cv2.resize(np.maximum(hm, blob).astype(np.float32), (W, H)), (0, 0), 2))

# ---------- nowa plansza: rzedy 5-8
near = np.float32([(861, 885), (957, 886), (1051, 887), (1148, 888), (1244, 889), (1343, 889), (1446, 889), (1544, 890), (1645, 890)])
far = np.float32([(957, 754), (1037, 754), (1121, 754), (1200, 754), (1272, 754.5), (1358, 754.5), (1452, 755), (1547, 755), (1642, 755)])
T = [1, .718, .45, .214, 0]                          # linie 4|5, 5|6, 6|7, 7|8, tylna
pt = lambda c, t: far[c] + (near[c] - far[c]) * t
center = lambda c, r: (pt(c, (T[r - 5] + T[r - 4]) / 2) + pt(c + 1, (T[r - 5] + T[r - 4]) / 2)) / 2
LIGHT = [[(908, 824), (993, 824), (975, 852), (886, 852)], [(978, 855), (1069, 855), (1050, 884.5), (958, 884.5)], [(1162, 856), (1253, 856), (1243, 887), (1150, 887)],
         [(1455, 827), (1544, 827), (1543, 854), (1451, 854)], [(1546, 857), (1643, 857), (1643, 888), (1545, 888)]]
DARK = [[(884, 854), (975, 854), (955, 884), (863, 883)], [(1451, 857), (1543, 857), (1543, 888), (1447, 888)], [(1176, 827), (1260, 827), (1254, 853), (1163, 853)],
        [(1344, 891), (1444, 891), (1440, 923), (1338, 923)], [(1148, 890), (1242, 890), (1235, 922), (1136, 922)]]
board = plate.copy(); last = {}
for r in range(5, 9):
    for c in range(8):
        light = (r + c + 1) % 2 == 1; tex = LIGHT if light else DARK
        i = (c * 2 + r * 3) % 5
        if last.get((r - 1, c - 1)) == i or last.get((r - 1, c + 1)) == i: i = (i + 1) % 5
        last[(r, c)] = i; s = P(tex[i]); s = s + (s.mean(0) - s) * np.float32([.035, .07])
        d = P([pt(c, T[r - 4]), pt(c + 1, T[r - 4]), pt(c + 1, T[r - 5]), pt(c, T[r - 5])])
        w = cv2.warpPerspective(big, cv2.getPerspectiveTransform(s, d), (W, H), flags=cv2.INTER_LINEAR)
        g = {5: 1., 6: .98, 7: .95, 8: .9}[r]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(d).astype(np.int32)], 255)
        board = over(board, w * g, cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2))
# cienkie linie miedzy polami, jak w oryginale
ln = np.zeros((H, W), np.uint8)
for t in T[1:]: cv2.polylines(ln, [np.round(P([pt(c, t) for c in range(9)])).astype(np.int32)], False, 255, 2, cv2.LINE_AA)
for c in range(0, 9): cv2.polylines(ln, [np.round(P([pt(c, 0), pt(c, 1)])).astype(np.int32)], False, 255, 2, cv2.LINE_AA)
board *= 1 - .4 * cv2.GaussianBlur(ln.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
surf = np.zeros((H, W), np.uint8); cv2.fillPoly(surf, [np.round(P([far[0], far[8], near[8], near[0]])).astype(np.int32)], 255)
surf = cv2.GaussianBlur(surf.astype(np.float32) / 255, (0, 0), 1.5)

# ---------- figury na nowych miejscach: (obraz, maska, srodek podstawy x, przod y, polowa podstawy)
items = []
def add(img, m, cx, fy, nx=None, ny=None, k=1., hw=23, shadow=True, d=7):
    nx = cx if nx is None else nx; ny = fy if ny is None else ny
    items.append((img if (nx, ny, k) == (cx, fy, 1.) else move(img, cx, fy, nx, ny, k), m if (nx, ny, k) == (cx, fy, 1.) else move(m, cx, fy, nx, ny, k), nx, ny, hw * k, shadow, d))
add(rook_a, rookm, 981.5, 772, hw=27)
add(bish_c, low8(1151.2, 24.8, 765, 8), 1151.2, 773, hw=24)
add(queen_d, low8(1233.8, 28.3, 764.5, 8), 1233.8, 772.5, hw=28)
add(big, low8(1311, 28.7, 763.5, 7.8), 1311, 771.5, hw=28)
add(bish_f, bishm, 1480.5, 773, 1427, 771.5, hw=24)
cut = np.clip((np.arange(H, dtype=np.float32) / S + Y0 - 739) / 4, 0, 1)[:, None]    # h8: gora zostaje oryginalna, podstawa z a8
add(rook_a, rookm * cut, 981.5, 772, 1597.5, 772, hw=27)
DY = 8                                               # hetman f7: o tyle w dol, palce rozciagniete
yy = np.arange(H, dtype=np.float32) / S + Y0; xx = np.arange(W, dtype=np.float32) / S + X0
f = np.clip((yy - 560) / 135, 0, 1); f = f * f * (3 - 2 * f); gx = np.clip((xx - 1230) / 130, 0, 1); gx = gx * gx * (3 - 2 * gx)
my = (np.arange(H, dtype=np.float32)[:, None] - DY * S * f[:, None] * gx[None]).astype(np.float32); mx = np.tile(np.arange(W, dtype=np.float32), (H, 1))
items.append((cv2.remap(big, mx, my, cv2.INTER_LINEAR), cv2.remap(hand, mx, my, cv2.INTER_LINEAR), 1408.7, 800, 29, True, 7))
for col, k in zip("abcdgh", "adddgh"):
    c = "abcdefgh".index(col); cx, dy = PAWN[k]; x, y = center(c, 7)
    x = {"a": 964, "c": 1139}.get(col, x); add(big, pawnm[k], cx, 816.6 + dy, x, y + 7.5)
for c in (2, 5):
    x, y = center(c, 6); add(big, knight, 1124, 858, x + (2 if c == 2 else 9), y + (9 if c == 2 else 12), 1. if c == 2 else .92, hw=24)
x, y = center(4, 5); add(big, pawnm["d"], 1222, 816.6, x + 6, y + 8, 1.04)
sh = np.zeros((H, W), np.float32); con = np.zeros((H, W), np.float32)
for _, _, x, y, hw, s, d in items:
    yc = y - d
    e = np.zeros((H, W), np.uint8); p = P([(x + hw * .85, yc - 2.5)])[0]; cv2.ellipse(e, (int(p[0]), int(p[1])), (int(hw * 1.05 * S), int(6.5 * S)), -4, 0, 360, 255, -1)
    sh = np.maximum(sh, cv2.GaussianBlur(e.astype(np.float32) / 255, (0, 0), 3.2 * S))
    e = np.zeros((H, W), np.uint8); p = P([(x + 1, yc + 1.8)])[0]; cv2.ellipse(e, (int(p[0]), int(p[1])), (int(hw * 1.03 * S), int((d + .8) * S)), 0, 0, 360, 255, -1)
    con = np.maximum(con, cv2.GaussianBlur(e.astype(np.float32) / 255, (0, 0), 1.3 * S))
dark = (1 - .5 * sh * surf) * (1 - .55 * con * surf)
res = board * dark[..., None]
for img, m, *_ in items: res = over(res, img, m)
res = over(res, big, np.maximum(bishop_c4, pawn_e4))

new = cv2.resize(res, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA); old = cv2.resize(big, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)
ch = (np.abs(new - old).max(2) > 2).astype(np.uint8); ch = cv2.dilate(ch, np.ones((3, 3), np.uint8)).astype(np.float32)
ch = cv2.GaussianBlur(ch, (0, 0), .8)[..., None]
out = src.copy(); out[Y0:Y1, X0:X1] = roi * (1 - ch) + (new + rng.normal(0, 1.2, new.shape[:2])[..., None]) * ch
cv2.imwrite(OUT, np.clip(out, 0, 255).round().astype(np.uint8)); print("ok", OUT)
