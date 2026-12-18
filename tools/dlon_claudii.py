"""P-kucie-programisci -> -c (-b: dlon 5 px w prawo i 7 px nizej): Claudia w cieniu dostaje prawa dlon (z P-nec-mergitur-b), stonowana do kadru."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
src, im = cv2.imread(str(F / "P-nec-mergitur-b.png")), cv2.imread(str(F / "P-kucie-programisci.png"))
X, Y, W, H, K = 380, 640, 90, 155, 8; DX, DY = -115, -30; rng = np.random.default_rng(7)
def mask(p, soft, ox=X, oy=Y):
    m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.round((np.float32(p) - (ox, oy)) * K).astype(np.int32)], 255)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m
obrys = [(411.5, 660), (411.5, 680), (412, 690), (409.5, 700), (407.5, 710), (404, 720), (402.8, 730), (402.6, 740), (401.2, 745), (403.6, 752), (409.5, 760.5), (413.5, 763), (417.3, 769.5), (419.5, 772.2), (422, 771), (424, 776.5), (427, 778.4), (429.8, 776.5), (430.6, 774), (433, 776.3), (435, 773), (433.6, 766), (431.6, 757), (430.6, 748), (431.1, 738), (433.6, 730), (437.5, 722.5), (440.3, 728), (440.3, 738), (439, 745), (441.4, 751.5), (444.5, 754.3), (447, 752.4), (447.6, 743), (448.4, 735), (448.5, 725), (448.4, 715), (445.5, 703), (441, 690), (439.4, 682), (439.4, 660)]
c = src[Y:Y + H, X:X + W].copy(); m = mask(obrys, 0)
# deszcz i zlote nitki na skorze: do zamalowania; piksele spoza dloni tez, zeby brzeg nie lapal jasnej sukni
L = cv2.cvtColor(c, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32); plam = (L - cv2.medianBlur(L.astype(np.uint8), 15) > 13)
nitki = mask([(401, 722), (407, 707), (414, 706), (418, 713), (418, 724), (404, 727)], 0) > .5
luka = mask([(423, 755), (426, 754), (431, 771), (428.5, 772)], 0) > .3
zle = cv2.dilate((plam | (nitki & (L > 95))).astype(np.uint8), np.ones((3, 3), np.uint8)) | luka.astype(np.uint8) | (m < .95).astype(np.uint8)
c = cv2.inpaint(c, zle, 3, cv2.INPAINT_TELEA).astype(np.float32); c[luka] *= .8
# ton: srednia i kontrast wedlug twarzy Claudii w tym kadrze (troche ciemniej, dalej od swiatla)
face = im[285:335, 325:362].reshape(-1, 3).astype(np.float32); g = face.mean(1); face = face[(g > np.percentile(g, 40)) & (g < np.percentile(g, 90))].mean(0); print("twarz BGR", face.round(1))
sk = c[m > .95]; mean = sk.mean(0); lum = c.mean(-1, keepdims=True) / mean.mean()
d = face * .74 * np.clip(lum, .3, 1.7) ** 1.15; x = (np.arange(W) + X)[None, :, None]; d = d * (0.86 + .28 * np.clip((x - 402) / 46, 0, 1))      # poswiata monitorow z prawej
d = cv2.GaussianBlur(d, (0, 0), .7) + cv2.GaussianBlur(rng.normal(0, 2.0, (H, W)), (0, 0), .7)[..., None]
tx, ty = X + DX, Y + DY; t = im[ty:ty + H, tx:tx + W].astype(np.float32)
brzeg = lambda xs: np.interp(xs, [280, 300, 320, 339, 360], [655, 648, 643.5, 642.5, 642])          # dolny brzeg rekawa
xs, ys = np.meshgrid(np.arange(W) + tx, np.arange(H) + ty); pod = ys - brzeg(xs); wid = np.clip((pod + .5) / 2.5, 0, 1)
d *= (.36 + .64 * np.clip((pod - 1) / 17, 0, 1) ** .8)[..., None]                                   # cien rekawa na nadgarstku
a = (cv2.GaussianBlur(m, (0, 0), .8) * wid)[..., None]
cien = cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, -5], [0, 1, 4]]), (W, H)), (0, 0), 4.5) * wid; t = t * (1 - .38 * cien[..., None])
out = im.copy(); out[ty:ty + H, tx:tx + W] = np.clip(t * (1 - a) + d * a, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-kucie-programisci-c.png"), out)
