"""Smuklejsze dlonie i nadgarstki w P-stanczyk-dzis-5b / -6b; usuwa resztki starego stroju przy pasie.
python tools/stanczyk_dlonie.py [katalog]  -> frames/P-stanczyk-dzis-5c.png (kadr 17), -6d.png (kadr 36)"""
import pathlib, sys
import cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"; OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else F
K = .76                                             # ile zostaje z grubosci
CFG = {"5": dict(c=[(930, 555), (980, 563), (1020, 577), (1060, 581), (1110, 578), (1160, 574), (1200, 563), (1240, 555)], r=[(930, 22), (980, 22), (1020, 33), (1060, 36), (1110, 33), (1160, 25), (1200, 22), (1240, 22)],
                 skin=[(1098, 545), (1120, 549), (1172, 557), (1150, 561), (1114, 563), (1112, 557), (1100, 552)], gold=None),
       "6": dict(c=[(930, 545), (980, 552), (1020, 567), (1060, 572), (1110, 569), (1160, 565), (1200, 554), (1240, 547)], r=[(930, 22), (980, 22), (1020, 33), (1060, 36), (1110, 33), (1160, 25), (1200, 22), (1240, 22)],
                 skin=[(1098, 537), (1120, 541), (1152, 546), (1135, 548), (1113, 549), (1108, 543)], gold=[(938, 609), (962, 596), (978, 586), (989, 581), (999, 585.5), (1010, 587.5), (1020, 589), (1015, 592), (1002, 598), (986, 604), (978, 614), (966, 617), (945, 613)])}
def mask(shape, p, s):
    m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [np.int32(p)], 255); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)
for n, g in CFG.items():
    im = cv2.imread(str(F / f"P-stanczyk-dzis-{n}b.png")).astype(np.float32); h, w = im.shape[:2]; src = im.copy()
    for key in ("skin", "gold"):                    # resztki -> biala satyna
        if not g[key]: continue
        m = mask((h, w), g[key], 1.1); ref = np.median(src[612:622, 1000:1036].reshape(-1, 3), 0); t = ref / ref.mean()      # kolor satyny w tym samym swietle
        lum = cv2.GaussianBlur(src.mean(2), (0, 0), 1.5 if key == "skin" else 2.5)
        if key == "gold": u = np.clip((np.arange(h)[:, None] - np.interp(np.arange(w), [938, 962, 985, 1000, 1019], [609, 596, 582, 580, 582])) / 16, 0, 1); lum = ref.mean() * (.42 + .4 * u) + (lum - 90) * .12
        else: lum = lum * .5 + ref.mean() * .3
        a = m[..., None]; im = (im * (1 - a) + lum[..., None] * t * a).astype(np.float32)
    x = np.arange(w, dtype=np.float32); c = np.interp(x, *zip(*g["c"])); r = np.interp(x, *zip(*g["r"])); s = lambda a, b: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
    fade = s(945, 985) * (1 - s(1185, 1228)); k = 1 - (1 - K) * fade
    c, r, k = (cv2.GaussianBlur(v.astype(np.float32).reshape(1, -1), (0, 0), 7).ravel() for v in (c, r, k))
    y = np.arange(h, dtype=np.float32)[:, None]; d = y - c; ad = np.abs(d); ri = r * k; R = r * 2.1            # w srodku sciskamy, dalej lagodnie wracamy do zera
    far = r + (ad - ri) * (R - r) / (R - ri); e = np.where(ad < ri, ad / k, np.where(ad < R, far, ad))
    e = cv2.GaussianBlur(e.astype(np.float32), (0, 0), 1.5) ; my = np.where(ad < R + 6, c + np.sign(d) * np.where(ad < 4, ad / k, e), y).astype(np.float32); mx = np.tile(x, (h, 1)).astype(np.float32)
    up = cv2.remap(im, mx, my, cv2.INTER_CUBIC)
    ycc = cv2.cvtColor(np.clip(up, 0, 255).astype(np.uint8), cv2.COLOR_BGR2YCrCb).astype(np.float32); zone = mask((h, w), [(940, 520), (1240, 520), (1240, 600), (1120, 604), (1040, 612), (1000, 600), (940, 580)], 4)
    sk = np.clip((ycc[..., 1] - 137) / 7, 0, 1) * np.clip((ycc[..., 0] - 38) / 20, 0, 1) * zone; sk = cv2.GaussianBlur(sk, (0, 0), 1)[..., None]      # skora
    sm = cv2.bilateralFilter(np.clip(up, 0, 255), 9, 16, 4); sm = sm * 1.1 + np.float32([5, 3, 0]); up = up * (1 - sk * .85) + sm * sk * .85
    ch = (np.abs(up - src).max(2) > 1.5).astype(np.uint8); ch = cv2.GaussianBlur(cv2.dilate(ch, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1)[..., None]
    up += np.random.default_rng(2).normal(0, 1.3, (h, w))[..., None] * sk
    cv2.imwrite(str(OUT / ("P-stanczyk-dzis-" + {"5": "5c", "6": "6d"}[n] + ".png")), np.clip(src * (1 - ch) + up * ch, 0, 255).round().astype(np.uint8))
print("ok")
