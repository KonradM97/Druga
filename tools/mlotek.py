"""P-kucie-pret-b -> -c: mlotek na podlodze ma jeden trzonek zamiast dwoch."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
im = cv2.imread(str(F / "P-kucie-pret-b.png")); X, Y, W, H, K = 1090, 930, 340, 190, 6; c = im[Y:Y + H, X:X + W].astype(np.float32)
def mask(p, soft):
    m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)
dziura = mask([(1180, 1034), (1200, 1026), (1268, 996), (1298, 982), (1322, 981), (1334, 990), (1356, 1003), (1356, 1013), (1300, 1027), (1262, 1042), (1250, 1052), (1180, 1052)], 1.2)
mlot = mask([(1118, 1030), (1168, 1017.5), (1188, 1023), (1188.3, 1039.3), (1200, 1039.8), (1212, 1041.2), (1232, 1045.2), (1252, 1048.3), (1275, 1053), (1300, 1058), (1392, 1072), (1392, 1100), (1110, 1080)], .5)
a = dziura * (1 - mlot); ok = (np.maximum(dziura, mlot) < .02).astype(np.float32)
num, den = np.zeros_like(c), np.zeros((H, W), np.float32)
for s, w in ((6, 1), (14, .03), (40, .0005)): num += w * cv2.GaussianBlur(c * ok[..., None], (0, 0), s); den += w * cv2.GaussianBlur(ok, (0, 0), s)
low = num / den[..., None]
sx, sy = 150, 12; t = im[Y + sy:Y + sy + H, X + sx:X + sx + W].astype(np.float32)          # faktura podlogi z prawej strony
hf = t - cv2.GaussianBlur(t, (0, 0), 9); floor = low + hf
out = im.copy(); out[Y:Y + H, X:X + W] = np.clip(c * (1 - a[..., None]) + floor * a[..., None], 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-kucie-pret-c.png"), out)
