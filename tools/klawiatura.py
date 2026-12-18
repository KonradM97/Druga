"""Wspolny silnik: poprawny uklad czarnych klawiszy (2-3-2-3) na istniejacej klawiaturze. Uzywaja go tools/klawisze_*.py."""
import cv2, numpy as np
K = 6
def krzywa(pts):
    p = np.float64(sorted(pts))
    def f(x):
        x = np.asarray(x, np.float64); y = np.interp(x, p[:, 0], p[:, 1])
        a = (p[1, 1] - p[0, 1]) / (p[1, 0] - p[0, 0]); b = (p[-1, 1] - p[-2, 1]) / (p[-1, 0] - p[-2, 0])
        return np.where(x < p[0, 0], p[0, 1] + a * (x - p[0, 0]), np.where(x > p[-1, 0], p[-1, 1] + b * (x - p[-1, 0]), y))
    return f
def trafienie(P, s, linia):                       # punkt, w ktorym promien z P (w prawo w gore, nachylenie s) dochodzi do linii
    d = np.linspace(0, 260, 2601); y = P[1] - s * d; i = np.argmax(y <= linia(P[0] + d)); return np.float64([P[0] + d[i], y[i]])
def przerob(im, box, szpary, czarne, off, przod, tyl_b, tyl_c, nach, h, dl, dp, pol, ochrona, kol, zapas=4, filc=None, prawy=None, rozm=.6, szum=1.6, cien=.35, krawedz=None, szp_y=None):
    """szpary: x szpar na przednich krawedziach; czarne: ktore szpary maja czarny klawisz; off(x): przesuniecie do przodu czarnego;
    przod/tyl_b/tyl_c: linie y(x) przodu czarnych, konca bialych, konca czarnych; nach: nachylenie; h: wysokosc; dl, dp: pochylenie czola; pol: polowa szerokosci"""
    X, Y, W, H = box; c = im[Y:Y + H, X:X + W].astype(np.float32); xs = np.arange(W) + X + .5; yy, xx = np.mgrid[0:H, 0:W] + .5; xx = xx + X; yy = yy + Y
    def maska(polys, soft=0):
        m = np.zeros((H * K, W * K), np.uint8)
        for p in polys: cv2.fillPoly(m, [np.round((np.float64(p) - (X, Y)) * K).astype(np.int32)], 255)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        return cv2.GaussianBlur(m, (0, 0), soft) if soft else m
    och = maska(ochrona, .5) if ochrona else np.zeros((H, W), np.float32)
    F, B, C = przod(xx), tyl_b(xx), tyl_c(xx)
    # kolor bialych: pas tuz przed czarnymi, wygladzony w poziomie, ciagniety wzdluz klawisza
    prob = np.zeros((W, 3), np.float32); waga = np.zeros(W, np.float32)
    for i in range(W):
        y0 = int(round(float(przod(xs[i])) - Y)) + zapas
        if 0 <= y0 < H - 4:
            p = c[y0:y0 + 4, i]; ok = (och[y0:y0 + 4, i] < .02) & (p.mean(-1) > kol["prog"])
            if ok.any(): prob[i] = p[ok].mean(0); waga[i] = 1
    g = lambda a, s: cv2.GaussianBlur(a.reshape(1, W, -1), (0, 0), sigmaX=s, sigmaY=.01, borderType=cv2.BORDER_REPLICATE).reshape(W, -1)
    num = sum(w * g(prob * waga[:, None], s) for s, w in ((7, 1), (30, 1e-2), (120, 1e-4))); den = sum(w * g(waga, s) for s, w in ((7, 1), (30, 1e-2), (120, 1e-4))); baza = num / (den + 1e-9)
    t = np.clip((F - yy) / np.maximum(F - B, 1), 0, 1); x0 = xx - (F - yy).clip(0) / nach(xx); idx = np.clip(x0 - X, 0, W - 1).astype(np.float32)
    biel = cv2.remap(baza.astype(np.float32).reshape(1, W, 3), idx, np.zeros_like(idx), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    biel = biel * (1 - kol["gasnie"] * t ** 1.3)[..., None].astype(np.float32)
    big = cv2.resize(biel, (W * K, H * K), interpolation=cv2.INTER_LINEAR); q = lambda P: np.round((np.float64(P) - (X, Y)) * K).astype(np.int32)
    tyl = np.float32(kol["tyl"]); up = xs[::4]; pas = [(x, float(tyl_b(x))) for x in up] + [(x, float(tyl_c(x)) - 8) for x in up[::-1]]
    cv2.fillPoly(big, [q(pas)], tyl.tolist())
    if filc is not None: cv2.polylines(big, [q([(x, float(tyl_b(x)) - .6) for x in up])], False, filc, int(1.6 * K), cv2.LINE_AA)
    if krawedz is not None:                                                                        # biale przed czarnymi: gladka powierzchnia bez starych kresek
        E0 = krawedz(xx); ok = ((yy > F - 1) & (yy < E0 - .5) & (och < .02) & (c.mean(-1) > kol["prog"])).astype(np.float32); med = cv2.medianBlur(im[Y:Y + H, X:X + W], 9).astype(np.float32)
        lum = c.mean(-1); ok *= (lum > cv2.GaussianBlur(med.mean(-1), (0, 0), 3) * .97); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
        gl = (G(med * ok[..., None], 3) + 1e-2 * G(med * ok[..., None], 9)) / (G(ok, 3) + 1e-2 * G(ok, 9) + 1e-9)[..., None]
        z = np.clip((yy - F + 3) / 6, 0, 1)[..., None].astype(np.float32); biel = biel * (1 - z) + gl * z; big = cv2.resize(biel.astype(np.float32), (W * K, H * K), interpolation=cv2.INTER_LINEAR)
        cv2.fillPoly(big, [q(pas)], tyl.tolist())
        if filc is not None: cv2.polylines(big, [q([(x, float(tyl_b(x)) - .6) for x in up])], False, filc, int(1.2 * K), cv2.LINE_AA)
    kl = []
    for i, x in enumerate(szpary):
        o = float(off(x)); P = np.float64([x + o, float(przod(x + o))]); s = float(nach(P[0])); Rb = trafienie(P, s, tyl_b)
        tor = [np.float64([x, float(krawedz(x))]), P, Rb] if krawedz is not None else [P, Rb]
        ko = big[tuple(np.clip(q(P)[::-1] + (K * 2, 0), 0, (H * K - 1, W * K - 1)))] * np.float32(kol.get("kreska", (.66, .74, .80)))
        cv2.polylines(big, [q(tor)], False, ko.tolist(), max(1, int(.9 * K)), cv2.LINE_AA)
        if czarne[i]: kl.append((P, s))
    sh = np.zeros((H * K, W * K), np.uint8); bryly = []
    for P, s in kl:
        p, hh = float(pol(P[0])), float(h(P[0])); m = float((przod(P[0] + 5) - przod(P[0] - 5)) / 10)
        BL, BR = P + (-p, -p * m), P + (p, p * m); TL, TR = BL + (float(dl(P[0])), -hh), BR + (float(dp(P[0])), -hh - .0)
        bryly.append((BL, BR, TL, TR, trafienie(BR, s, tyl_b), trafienie(TR, s * kol.get("sg", .93), tyl_c), trafienie(TL, s * kol.get("sg", .93), tyl_c)))
        BRr = bryly[-1][4]; w = p * .75; cv2.fillPoly(sh, [q([BL + (-.5, .6), BR + (.5, .9), BR + (w, w * m), BRr + (w * .7, w * .7 * m), BRr, BL])], 255)
    sh = cv2.GaussianBlur(sh, (0, 0), 1.3 * K).astype(np.float32) / 255; big *= (1 - cien * sh)[..., None]
    def scianka(poly, A, Bk, kA, kB):                                                              # wielokat z gradientem od A do Bk
        poly = q(poly); x, y, w, hh = cv2.boundingRect(poly); x1, y1 = max(x, 0), max(y, 0); x2, y2 = min(x + w, W * K), min(y + hh, H * K)
        if x2 <= x1 or y2 <= y1: return
        m = np.zeros((y2 - y1, x2 - x1), np.uint8); cv2.fillPoly(m, [poly - (x1, y1)], 255); A, Bk = q(A).astype(float), q(Bk).astype(float); v = Bk - A
        gy, gx = np.mgrid[y1:y2, x1:x2]; t = np.clip(((gx - A[0]) * v[0] + (gy - A[1]) * v[1]) / (v @ v + 1e-6), 0, 1)[..., None]
        r = big[y1:y2, x1:x2]; r[m > 0] = (np.float32(kA) * (1 - t) + np.float32(kB) * t)[m > 0]
    for BL, BR, TL, TR, BRr, TRr, TLr in bryly:                                                     # od lewej (dalsze) do prawej (blizsze)
        scianka([BR, TR, TRr, BRr + (TRr - BRr) * .0], (TR + TRr) / 2, (BR + BRr) / 2, kol["bok_g"], kol["bok_d"]); scianka([TL, TR, TRr, TLr], TL, TLr, kol["gora_p"], kol["gora_t"])
        scianka([BL, BR, TR, TL], (TL + TR) / 2, (BL + BR) / 2, kol["czolo_g"], kol["czolo_d"])
        cv2.line(big, tuple(map(int, q(TR))), tuple(map(int, q(TR + (TRr - TR) * .8))), kol["kraw"], max(1, K // 2), cv2.LINE_AA)
        cv2.line(big, tuple(map(int, q(TR))), tuple(map(int, q(BR))), kol["kraw"], max(1, K // 2), cv2.LINE_AA); cv2.line(big, tuple(map(int, q(TL))), tuple(map(int, q(TR))), kol["blik"], max(1, int(K * .8)), cv2.LINE_AA)
    n = cv2.GaussianBlur(cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA), (0, 0), rozm)
    n += cv2.GaussianBlur(np.random.default_rng(3).normal(0, szum * 2, (H, W)).astype(np.float32), (0, 0), .7)[..., None]
    dol = (lambda x: float(krawedz(x)) - 1) if krawedz is not None else (lambda x: float(przod(x)) + zapas - 1)
    reg = [(x, dol(x)) for x in up] + [(x, float(tyl_c(x)) - kol.get("gora_zapas", 2)) for x in up[::-1]]
    a = maska([reg], .8) * (1 - och)
    if prawy is not None: a *= 1 - maska([prawy], .6)
    out = im.copy(); out[Y:Y + H, X:X + W] = np.clip(c * (1 - a[..., None]) + n * a[..., None], 0, 255).round().astype(np.uint8); return out
