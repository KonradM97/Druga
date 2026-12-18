"""P-nec-mergitur-rufa -> -b: zamiast splaszczonego kola z dwiema piastami jedno okragle kolo sterowe za zeglarzem."""
import pathlib, cv2, numpy as np
F = pathlib.Path(__file__).resolve().parent.parent / "frames"
im = cv2.imread(str(F / "P-nec-mergitur-rufa.png")); X, Y, W, H, K = 1100, 100, 240, 160, 8
c = im[Y:Y + H, X:X + W].astype(np.float32)
def mask(*ps, soft=.45):                                   # wielokaty we wspolrzednych kadru -> maska 0..1
    m = np.zeros((H * K, W * K), np.uint8)
    for p in ps: cv2.fillPoly(m, [np.round((np.float32(p) - (X, Y)) * K).astype(np.int32)], 255)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)
man = [(1203, 154), (1202, 148), (1204, 138), (1212, 133), (1222, 134), (1226, 142), (1225, 150), (1222.5, 156), (1228, 158.5), (1232, 161), (1234, 165), (1240, 166), (1244, 168.5), (1247, 173.5), (1249, 177.5), (1250, 180.5), (1253, 181.5), (1256, 183.5), (1259, 186),
       (1264, 188), (1270, 188), (1274, 187), (1276, 184.5), (1278.5, 182), (1281, 182), (1283.5, 183.5), (1286.5, 188), (1286, 192), (1284, 194), (1281, 196), (1279, 198), (1274, 200), (1268, 201.5), (1260, 202.5), (1256, 201), (1250, 199), (1246, 197), (1241.8, 194.5),
       (1242, 209), (1245, 216), (1247.5, 225), (1248, 238), (1187, 238), (1189, 226), (1190, 216), (1191, 208), (1190.5, 202), (1189.5, 195.5), (1187, 198), (1181, 200), (1176, 202.5), (1171, 204), (1165, 203), (1160, 201), (1155, 199.5), (1151, 196.5), (1150, 194),
       (1147, 194), (1145, 192.5), (1144.5, 188), (1145.5, 185), (1149, 184.5), (1151.5, 183.3), (1155, 186.5), (1160, 188), (1165, 189), (1170, 188), (1175, 184.5), (1180, 180.5), (1183, 178), (1182, 175.5), (1186, 170), (1190, 168), (1197, 166), (1196, 163), (1200, 160.5), (1206, 157)]
cla = [(1100, 150), (1118, 150), (1120, 160), (1119, 168), (1112, 169), (1111.5, 175), (1122, 176.5), (1125.7, 180), (1126.5, 188), (1127.5, 196), (1127.5, 205), (1130.3, 210), (1131.5, 218), (1133.8, 227), (1134.5, 232), (1137.3, 238), (1137.3, 243), (1100, 246)]
rel = [(1100, 247), (1126, 243.5), (1137, 241.5), (1150, 239.5), (1160, 238.3), (1172, 236.7), (1190, 235.6), (1205, 234.5), (1225, 234.7), (1245, 235.6), (1260, 237.6), (1275, 239.8), (1290, 242.6), (1300, 245.6), (1310, 248), (1316, 242), (1340, 235), (1340, 260), (1100, 260)]
lat = [(1316.5, 100), (1316.5, 190), (1314.3, 198), (1315, 205), (1318.5, 209), (1318.5, 222), (1320, 232), (1315.5, 238), (1315, 247), (1340, 247), (1340, 100)]
fg = np.maximum.reduce([mask(man), mask(cla), mask(rel), mask(lat)])
# --- tlo: czerwony zagiel pod starym kolem
old = mask([(1126, 212), (1126, 200), (1141, 190), (1137, 176), (1139, 168), (1149, 168), (1155, 181), (1183, 173), (1192, 168), (1189, 238), (1126, 246)], [(1240, 190), (1246, 172), (1250, 150), (1261, 150), (1262, 176), (1275, 180), (1279, 168), (1291, 168), (1291, 190), (1298, 196), (1308, 186), (1312, 190), (1306, 204), (1318, 208), (1320, 222), (1318, 250), (1240, 250)], soft=.8)
slup = mask([(1181.5, 160), (1200, 160), (1191, 238), (1182.5, 238)]); old *= 1 - slup          # slup latarni zostaje
gap = mask([(1156, 209), (1144, 223), (1159, 232), (1165, 224)], [(1165, 206), (1179, 204), (1180, 216), (1173, 219)], [(1252, 203), (1265, 204), (1257, 218), (1249, 217)], [(1274, 209), (1265, 225), (1269, 232), (1287, 222)], [(1284, 238), (1294, 233), (1297, 241)], soft=.3) > .95
ok = ((np.maximum(old, fg) < .02) | gap).astype(np.float32); ok[:60] *= .3; num, den = np.zeros_like(c), np.zeros((H, W), np.float32)
for s, wg in ((3, 1), (7, .05), (16, .002), (40, 1e-4)): num += wg * cv2.GaussianBlur(c * ok[..., None], (0, 0), s); den += wg * cv2.GaussianBlur(ok, (0, 0), s)
bg = num / den[..., None]; t = im[108:150, 1238:1300].astype(np.float32); t = np.clip(t - cv2.GaussianBlur(t, (0, 0), 4), -7, 7); t = np.vstack([t, t[::-1]]); t = np.hstack([t, t[:, ::-1]]); bg += np.tile(t, (2, 2, 1))[:H, :W] * .8
B = c * (1 - old[..., None]) + bg * old[..., None]
# --- kolo: srodek tak dobrany, ze dlonie wypadaja na uchwytach pod katem 36 stopni
CX, CY, R, RI = 1215.8, 237.8, 79., 69.5; yy, xx = np.mgrid[0:H * K, 0:W * K].astype(np.float32); xx = (xx + .5) / K + X - CX; yy = (yy + .5) / K + Y - CY
r = np.hypot(xx, yy); th = np.arctan2(-yy, xx); col = np.zeros((H * K, W * K, 3), np.float32); al = np.zeros((H * K, W * K), np.float32)
HI, GO, DK, ED = (np.float32(v) for v in ((75, 172, 255), (10, 58, 138), (12, 24, 50), (30, 92, 185)))
def put(m, v): m = m[..., None]; col[:] = col * (1 - m) + v * m; al[:] = np.maximum(al, m[..., 0])
st = lambda d: np.clip(d * K * .6 + .5, 0, 1)
for k in range(10):
    a = np.radians(36 * k); u = xx * np.cos(a) - yy * np.sin(a); v = xx * np.sin(a) + yy * np.cos(a)   # u wzdluz szprychy, v w poprzek
    hw = np.where(u < RI, 1.9 + .6 * np.cos((u - 45) / 24 * 2 * np.pi) ** 2, np.where(u < 82.5, 2.3, np.where(u < 85, 1.2, 1.4 + 1.2 * np.sin(np.clip((u - 85) / 11, 0, 1) * np.pi * .8))))
    m = st(hw - np.abs(v)) * st(u - 6) * st(96 - u); put(m, DK)
    top = 1 if np.cos(a) >= 0 else -1; put(m * st(.75 - np.abs(v * top + hw - .6)) * .8, ED if k in (0, 5) else HI * .8)   # swiatlo na gornej krawedzi
put(st(RI + 3.2 - r) * st(r - RI), DK); put(st(R - r) * st(r - RI - 3.2), GO)
sw = np.clip(np.sin(th) * .75 + .35, .15, 1); put(st(R + .2 - r) * st(r - R + 1.3) * sw, HI); put(st(.35 - np.abs(r - RI - 3.2)) * .5, GO * .6)
put(st(12 - r), DK)
sl = cv2.resize(np.random.default_rng(7).normal(0, 1, (12, 160)).astype(np.float32), (720, 48), interpolation=cv2.INTER_CUBIC)   # sloje wzdluz obreczy
g = cv2.remap(sl, ((np.degrees(th) + 180) * 2).astype(np.float32) % 719, np.clip((r - 66) * 3, 0, 47).astype(np.float32), cv2.INTER_LINEAR); col *= (1 + .16 * g)[..., None]
a = cv2.resize(al, (W, H), interpolation=cv2.INTER_AREA); C = cv2.resize(col * al[..., None], (W, H), interpolation=cv2.INTER_AREA); a, C = cv2.GaussianBlur(a, (0, 0), .55), cv2.GaussianBlur(C, (0, 0), .55)
C += (np.random.default_rng(8).normal(0, 5, (H, W)) * a)[..., None]
B = B * (1 - a[..., None]) + C * .94 + a[..., None] * np.float32([8, 14, 30]) * .6
B = B * (1 - fg[..., None]) + c * fg[..., None]
out = im.copy(); out[Y:Y + H, X:X + W] = np.clip(B, 0, 255).round().astype(np.uint8); cv2.imwrite(str(F / "P-nec-mergitur-rufa-b.png"), out)
