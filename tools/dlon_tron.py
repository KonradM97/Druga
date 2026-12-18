"""P-kazanie-b -> -c: dlon pana w futrze chowa sie za oparciem tronu."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"; im = cv2.imread(str(F / "P-kazanie-b.png")); X, Y, W, H, K = 730, 630, 85, 80, 8
c = im[Y:Y + H, X:X + W].astype(np.float32)
def mask(p, soft):
    m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)[..., None]
# dziura w dloni
dz = (mask([(762, 671), (768, 671), (769, 681), (762, 681)], .1)[..., 0] > .4).astype(np.uint8) * 255
h = cv2.inpaint(c.astype(np.uint8), dz, 3, cv2.INPAINT_TELEA).astype(np.float32); s = mask([(762, 671), (768, 671), (769, 681), (762, 681)], .7); h = c * (1 - s) + h * s
# obly koniec dloni: cien ku prawej i ku dolowi
yy, xx = np.mgrid[0:H, 0:W] + .5; xx += X; yy += Y
wid = np.array([(757, 663), (761.5, 665.5), (765, 669), (767.3, 674), (768.2, 679), (768.4, 685)], np.float32); br = np.interp(yy, wid[:, 1], wid[:, 0])
h *= (1 - .42 * np.clip(1 - (br - xx) / 7, 0, 1) ** 1.6 * (yy > 661) * (yy < 684) * (xx > 755) * (xx < br + 2))[..., None]; h *= (1 - .3 * np.clip((yy - 676) / 7, 0, 1) * (yy < 684) * (xx > 744) * (xx < 769))[..., None].astype(np.float32)
# tlo za palcami: ciemna szata z tego samego miejsca, wyzej
tlo = im[Y - 27:Y - 27 + H, X + 4:X + 4 + W].astype(np.float32)
palce = mask([(757.5, 662), (761.5, 665.3), (765, 669), (767.3, 674), (768.2, 679), (768.4, 683.6), (775, 684.2), (782, 685.2), (787, 687), (790, 690), (791.3, 695), (796, 696), (796, 686), (790, 679), (778, 674), (770, 666), (766.5, 660.5)], .55)
fut = mask([(750, 655), (768, 655), (765.5, 664.5), (758, 662.5)], .5); palce *= 1 - fut
zl = im[684:685, 752:762].reshape(-1, 3).astype(np.float32).mean(0)
out = h * (1 - palce) + tlo * palce
m = np.zeros((H * K, W * K), np.uint8); cv2.polylines(m, [np.round((np.float32([(766, 684.2), (775, 684.9), (782, 686), (787, 687.9), (790, 691), (791.3, 696)]) - (X, Y)) * K).astype(np.int32)], False, 255, int(1.1 * K), cv2.LINE_AA)
m = cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), .4)[..., None] * .75; out = out * (1 - m) + zl * m
r = im.copy(); r[Y:Y + H, X:X + W] = np.clip(out, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-kazanie-c.png"), r)
