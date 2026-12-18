"""P-stanczyk-dzis-5c -> -5d: stopka kieliszka kobiety w granatowej sukni w osi czaszy."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
im = cv2.imread(str(F / "P-stanczyk-dzis-5c.png")); X, Y, W, H, K = 1925, 260, 50, 45, 8
c = im[Y:Y + H, X:X + W]; DX = 2.8
def mask(p, soft):
    m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)[..., None]
dlon = mask([(1947, 262), (1948.2, 276.5), (1950.3, 279), (1953, 281.6), (1955.6, 284.4), (1958.2, 288), (1960, 293), (1974, 293), (1974, 262)], .45)
stopka = mask([(1947.6, 277.6), (1950.2, 278.6), (1953, 281.4), (1956, 284.6), (1955.5, 286.2), (1950, 286.4), (1944, 285.6), (1943.6, 283), (1947, 280.6)], .4)
dziura = ((stopka[..., 0] > .12) & (dlon[..., 0] < .6)).astype(np.uint8)
f = c.astype(np.float32)
gora, dol = f[14:17, 17:21].mean((0, 1)), f[28:30, 26:31].mean((0, 1))                       # granat sciany nad stopka i pod nia
t = np.clip((np.arange(H) - 16) / 12, 0, 1)[:, None, None]; sciana = np.repeat(gora * (1 - t) + dol * t, W, 1)
wlosy = mask([(1925, 279), (1938, 279.4), (1941.5, 281.4), (1944.2, 284), (1946.4, 287.5), (1948, 292), (1925, 292)], .5)
a = np.clip(dziura[..., None] * 1., 0, 1).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), .4)[..., None] * (1 - wlosy) * (1 - dlon); tlo = f * (1 - a) + sciana * a
al = np.clip((f - sciana).mean(-1) / 95, 0, 1)[..., None] * stopka * (1 - wlosy * .0)          # krycie szkla
M = np.float32([[1, 0, DX], [0, 1, 0]]); w = lambda i: cv2.warpAffine(i, M, (W, H), flags=cv2.INTER_LINEAR)
al2 = w(al)[..., None] * (1 - dlon); szklo = np.float32([222, 208, 198])
out = im.copy(); out[Y:Y + H, X:X + W] = np.clip(tlo * (1 - al2) + szklo * al2, 0, 255).round().astype(np.uint8)
cv2.imwrite(str(F / "P-stanczyk-dzis-5d.png"), out)
