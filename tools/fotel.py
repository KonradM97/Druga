"""P-rejtan-dzis-e2 -> P-rejtan-dzis-e3: przewrocony fotel ma krzyzak z piecioma nogami i kolkami (bez metalowego luku)."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
im = cv2.imread(str(F / "P-rejtan-dzis-e2.png")); X, Y, W, H, K = 750, 770, 300, 320, 6      # wspolrzedne ponizej: wycinek x6
c = im[Y:Y + H, X:X + W].copy(); up = lambda i: cv2.resize(i, (W * K, H * K), interpolation=cv2.INTER_CUBIC)
def poly(*ps, soft=0):
    m = np.zeros((H * K, W * K), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.int32(p)], 255)
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m
dn = lambda m: cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
# 1. luk, gorna czesc preta, petelki przy piascie
luk = [(20, 480), (20, 400), (60, 300), (130, 200), (230, 120), (340, 80), (440, 85), (530, 125), (600, 200), (745, 478), (646, 532), (520, 250), (440, 175), (350, 160), (250, 190), (160, 270), (100, 370), (64, 480)]
hole = poly(luk, [(880, 745), (930, 730), (1010, 755), (1010, 835), (985, 905), (962, 925), (950, 880), (912, 815)], [(775, 945), (800, 885), (830, 895), (820, 925), (790, 955)], [(690, 1110), (695, 1060), (740, 1035), (765, 1050), (735, 1115)],
            [(365, 190), (405, 190), (405, 225), (365, 225)], [(425, 160), (465, 160), (465, 200), (425, 200)])
hm = (dn(hole) > 40).astype(np.uint8); bg = cv2.inpaint(c, hm, 5, cv2.INPAINT_TELEA).astype(np.float32)
hm2 = cv2.dilate(hm, np.ones((3, 3), np.uint8)); l = bg.max(2, keepdims=True); cap = 27.                # ciemna tkanina: bez jasnych smug po luku
d = bg * np.minimum(1, cap / np.maximum(l, 1)); d = d * .4 + d.mean(2, keepdims=True) * .6; sm = cv2.GaussianBlur(hm2.astype(np.float32), (0, 0), .7)[..., None]
bg = np.where(l > cap, bg * (1 - sm) + d * sm, bg)
g = np.random.default_rng(3).normal(0, 1, (H, W)); g = cv2.GaussianBlur(g, (0, 0), .7); g = g / g.std() * 1.6
bg += (g * cv2.GaussianBlur(hm.astype(np.float32), (0, 0), .6))[..., None]
# 2. koniec prawej gornej nogi: nogawka sklonowana z miejsca wyzej
B = up(np.clip(bg, 0, 255).astype(np.uint8)).astype(np.float32)
m = poly([(1238, 375), (1445, 375), (1445, 565), (1345, 565), (1318, 505), (1272, 505), (1238, 490)], soft=5)[..., None] / 255
B = B * (1 - m) + cv2.warpAffine(B, np.float32([[1, 0, -50], [0, 1, 170]]), (W * K, H * K)) * m
# 3. pret o polysku pozostalych nog
m = poly([(646, 532), (745, 478), (948, 895), (880, 945)], soft=6)[..., None] / 255; B = B * (1 + .45 * m)
# 4. kolka: kopia z prawej nogi, obrocona (podstawa lezy na boku)
src = up(c).astype(np.float32)
kol = poly([(1474, 1062), (1500, 1050), (1552, 1072), (1556, 1128), (1600, 1130), (1640, 1168), (1646, 1225), (1615, 1266), (1555, 1282), (1508, 1264), (1482, 1236), (1478, 1195), (1492, 1150), (1480, 1112)], soft=0); kol = cv2.GaussianBlur(cv2.erode(kol, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 3).astype(np.float32) / 255
def kolko(B, x, y, kat, s):
    M = cv2.getRotationMatrix2D((1506, 1092), kat, s); M[:, 2] += (x - 1506, y - 1092)
    a = cv2.warpAffine(kol, M, (W * K, H * K))[..., None]; return B * (1 - a) + cv2.warpAffine(src, M, (W * K, H * K), flags=cv2.INTER_CUBIC) * a
B = kolko(B, 690, 492, 62, .92); B = kolko(B, 1306, 520, 62, .95)
new = cv2.resize(B, (W, H), interpolation=cv2.INTER_AREA)
ch = (np.abs(up(c).astype(np.float32) - B).max(2) > 2).astype(np.uint8) * 255; a = np.clip(cv2.GaussianBlur((dn(cv2.dilate(ch, np.ones((9, 9), np.uint8))) > 60).astype(np.float32), (0, 0), .8), 0, 1)[..., None]
out = im.copy(); out[Y:Y + H, X:X + W] = np.clip(c * (1 - a) + new * a, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-rejtan-dzis-e3.png"), out)
