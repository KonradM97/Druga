"""P-kochanowski-b -> P-kochanowski-c: pierwszy golab leci w lewo jak reszta i ma dwa skrzydla zamiast trzech."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
im = cv2.imread(str(F / "P-kochanowski-b.png")); X, Y, W, H, K = 830, 106, 130, 96, 4
z = lambda p: np.int32([((830 + x / 6 - X) * K, (100 + y / 6 - Y) * K) for x, y in p])     # punkty z podgladu 6x
c = im[Y:Y + H, X:X + W].copy(); b = cv2.resize(c, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
lum = cv2.GaussianBlur(b, (0, 0), 1.5).astype(int).sum(2) / 3
hull = np.zeros(b.shape[:2], np.uint8)
cv2.fillPoly(hull, [z([(80, 112), (300, 105), (395, 250), (400, 335), (560, 250), (680, 205), (682, 240), (560, 372), (515, 392), (460, 420), (420, 480), (300, 520), (220, 540), (135, 520), (132, 440), (235, 430), (190, 330), (110, 210)])], 1)
m = np.where(hull > 0, cv2.GC_PR_BGD, cv2.GC_BGD).astype(np.uint8); m[(hull > 0) & (lum > 158)] = cv2.GC_PR_FGD; m[(hull > 0) & (lum > 185)] = cv2.GC_FGD
for q in ([(440, 338), (478, 338), (517, 376), (512, 388), (488, 380), (470, 384), (440, 380)], [(256, 480), (292, 480), (288, 506), (268, 516), (256, 506)]): cv2.fillPoly(m, [z(q)], cv2.GC_FGD)   # oko z dziobem, nozki
cv2.grabCut(b, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
full = ((m == 1) | (m == 3)).astype(np.uint8)
third = np.zeros_like(full); cv2.fillPoly(third, [z([(245, 100), (305, 100), (398, 250), (392, 352), (374, 350), (322, 290), (262, 238)])], 1)
bird = full * (1 - third); n, lab, st, _ = cv2.connectedComponentsWithStats(bird); bird = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
# niebo pod ptakiem: wypelnienie + faktura z sasiedniego nieba
hole = cv2.dilate(cv2.resize(full, (W, H), interpolation=cv2.INTER_AREA) | cv2.resize(cv2.dilate(full, np.ones((9, 9), np.uint8)), (W, H), interpolation=cv2.INTER_NEAREST), np.ones((3, 3), np.uint8))
sky = cv2.GaussianBlur(cv2.inpaint(c, hole, 7, cv2.INPAINT_TELEA), (0, 0), 1.6).astype(np.float32)
t = im[216:250, 885:990].astype(np.float32); t = t - cv2.GaussianBlur(t, (0, 0), 5); t = np.tile(np.vstack([t, t[::-1]]), (2, 2, 1))[:H, :W]
hs = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), .8)[..., None]; bg = c * (1 - hs) + (sky + t * .9) * hs
a = cv2.GaussianBlur(cv2.erode(bird, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.6)
xs = np.nonzero(bird.any(0))[0]; s = xs[0] + xs[-1] - 7 * K                                        # lustro wokol srodka ptaka
M = np.float32([[-1, 0, s], [0, 1, 0]]); fl = lambda i: cv2.resize(cv2.warpAffine(i, M, (W * K, H * K)), (W, H), interpolation=cv2.INTER_AREA)
pa = fl(a); pc = fl(b.astype(np.float32) * a[..., None]); out = im.copy()
out[Y:Y + H, X:X + W] = np.clip(bg * (1 - pa[..., None]) + pc, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-kochanowski-c.png"), out)
