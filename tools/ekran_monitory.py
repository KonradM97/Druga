"""P-ekran-b (niebieskie ekrany) -> P-ekran-f: wstawia tresc na monitory: film_kadry + Stanczyk-1, THE CONSTANTS, herdr.
Wymaga: opencv-python-headless, numpy, pillow.   python tools/ekran_monitory.py [wyjscie]"""
import pathlib, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "frames/P-ekran-f.png")
WF = "C:/Windows/Fonts/"
ui = lambda s, b=False: ImageFont.truetype(WF + ("seguisb.ttf" if b else "segoeui.ttf"), s)
mono = lambda s: ImageFont.truetype(WF + "consola.ttf", s)

def files():                                        # lewy monitor: menedzer plikow i podglad kadru
    W, H = 1280, 780; im = Image.new("RGB", (W, H), (30, 32, 36)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 26), fill=(16, 17, 20)); sx = 350
    d.rectangle((0, 26, sx, H), fill=(46, 50, 55))
    for i, t in enumerate(["Katalog domowy", "Ostatnio używane", "Ulubione", "Dokumenty", "Muzyka", "Obrazy", "Wideo", "Pobrane"]): d.text((sx - 190, 60 + i * 38), t, font=ui(21), fill=(205, 210, 214))
    d.rounded_rectangle((sx + 20, 34, W - 20, 70), 8, fill=(52, 56, 62)); d.text((sx + 36, 37), "Claudia  /  Druga  /  film_kadry", font=ui(23, True), fill=(240, 240, 240))
    fs = sorted(p for p in (ROOT / "film_kadry").glob("*.png")); k = next(i for i, p in enumerate(fs) if "stanczyk-1" in p.name)
    for i, p in enumerate(fs[k - 3:k + 3]):
        y = 80 + i * 34
        if p == fs[k]: d.rounded_rectangle((sx + 12, y, W - 12, y + 33), 6, fill=(96, 104, 114))
        th = Image.open(p).convert("RGB"); im.paste(ImageOps.fit(th, (46, 26)), (sx + 24, y + 4)); d.text((sx + 84, y + 1), p.name, font=ui(22, p == fs[k]), fill=(238, 238, 238))
    y0 = 290; d.rectangle((sx, y0, W, H), fill=(22, 23, 26)); pic = Image.open(fs[k]).convert("RGB"); h = H - y0 - 8; w = h * 16 // 9
    if w > W - sx: w = W - sx; h = w * 9 // 16
    im.paste(pic.resize((w, h), 3), (sx + (W - sx - w) // 2, y0 + (H - y0 - h) // 2)); return im

def herdr():                                        # prawy monitor: agenci / sesja / stan
    W, H = 1400, 875; bg = (38, 54, 86); im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); ink = (222, 230, 242); dim = (150, 166, 194)
    d.text((24, 12), "herdr", font=ui(32, True), fill=(255, 255, 255))
    for i, (t, c) in enumerate([("Claudia", (217, 119, 87)), ("Druga", (90, 200, 220)), ("kadry", (240, 130, 140)), ("muzyka", (110, 160, 250)), ("montaż", (100, 210, 170))]):
        y = 74 + i * 42
        if i == 1: d.rounded_rectangle((12, y - 3, 236, y + 36), 7, fill=(72, 92, 130))
        d.rounded_rectangle((22, y + 6, 42, y + 26), 4, fill=c); d.text((54, y), t, font=ui(25), fill=ink)
    d.line((12, 320, 236, 320), fill=(80, 98, 132), width=2); d.text((22, 334), "Agenci", font=ui(22, True), fill=dim)
    for i, t in enumerate(["Stańczyk", "szachy", "Judah", "jesień", "happy end", "Reytan", "fortepian", "ogród", "tama"]):
        y = 372 + i * 42; d.ellipse((24, y + 10, 38, y + 24), fill=(90, 220, 140) if i else (240, 190, 80)); d.text((54, y), t, font=ui(24), fill=ink)
    d.rounded_rectangle((250, 58, 1080, H - 20), 10, outline=(150, 200, 250), width=3); d.rounded_rectangle((256, 10, 470, 50), 8, fill=(72, 92, 130)); d.text((272, 12), "Druga · kadry", font=ui(25, True), fill=(255, 255, 255))
    L = [("> Twarz Stańczyka ma być wierna", 1), ("  oryginałowi.", 1), ("", 0), ("● Porównuję oba kadry.", 2), ("  Ta sama poza, inna twarz.", 0), ("", 0), ("● python stanczyk_twarz.py", 3), ("  ok", 0), ("", 0), ("● Kadr 17 podmieniony.", 2), ("  Claudia znów patrzy w pustkę.", 0),
         ("", 0), ("> Szachownica ma 9 pól.", 1), ("", 0), ("● python szachy_8x8.py", 3), ("  rzędy: 9 -> 8", 0), ("  mat szewski: poprawny", 0), ("", 0), ("● Który kadr następny?", 2)]
    for i, (t, c) in enumerate(L): d.text((274, 78 + i * 37), t, font=mono(29), fill=[(204, 214, 230), (255, 255, 255), (150, 235, 180), (140, 200, 255)][c])
    d.line((264, H - 82, 1066, H - 82), fill=(110, 130, 168), width=2); d.text((274, H - 70), "> ", font=mono(30), fill=ink); d.rectangle((306, H - 68, 322, H - 38), fill=(255, 255, 255))
    for b, (n, rows) in enumerate([("kadry", ["38 / 38", "gotowe"]), ("muzyka", ["A3 v3", "gotowe"]), ("montaż", ["czeka", "w kolejce"])]):
        y = 58 + b * 150; d.rounded_rectangle((1098, y, W - 16, y + 136), 10, fill=(58, 76, 112)); d.text((1116, y + 8), n, font=ui(26, True), fill=(255, 255, 255))
        for j, t in enumerate(rows): d.ellipse((1118, y + 60 + j * 36, 1130, y + 72 + j * 36), fill=(90, 220, 140) if b < 2 else (240, 190, 80)); d.text((1142, y + 48 + j * 36), t, font=ui(24), fill=ink)
    m = Image.open(ROOT / "refs/herdr_claudia.png").convert("RGB")     # figurka Claudii z prawdziwego herdr
    mk = Image.new("L", m.size, 0); ImageDraw.Draw(mk).rounded_rectangle((8, 8, 202, 308), 30, fill=255)
    from PIL import ImageFilter
    im.paste(m, (1136, 530), mk.filter(ImageFilter.GaussianBlur(7))); return im

def laptop():                                       # tytul i twarz na cala szerokosc: czytelne takze w 480p
    a = Image.open(ROOT / "refs/the_constants.png").convert("RGB"); im = Image.new("RGB", (1231, 790), (10, 11, 13))
    t = a.crop((80, 18, 532, 94)); im.paste(t.resize((t.width * 100 // t.height, 100), 3), (22, 8))
    im.paste(a.crop((51, 142, 603, 451)).resize((1199, 671), 3), (16, 112)); return im

src = cv2.imread(str(ROOT / "frames/P-ekran-b.png")).astype(np.float32); h, w = src.shape[:2]
key = src[..., 0] - np.maximum(src[..., 1], src[..., 2]); blue = np.median(src[key > 180], 0)
solid = (key > 110).astype(np.uint8)
def edge(pts):                                      # prosta przez punkty krawedzi, odporna na zaslonieta czesc
    v = cv2.fitLine(np.float32(pts), cv2.DIST_HUBER, 0, .01, .01).ravel(); return np.cross([v[2], v[3], 1], [v[2] + v[0], v[3] + v[1], 1])
def quad(box, L, T, R, B):                          # zakresy, z ktorych brane sa krawedzie
    x0, y0, x1, y1 = box; s = np.zeros_like(solid); s[y0:y1, x0:x1] = solid[y0:y1, x0:x1]
    cols = lambda a: [(x, np.nonzero(s[:, x])[0]) for x in range(*a)]; rows = lambda a: [(y, np.nonzero(s[y])[0]) for y in range(*a)]
    t = edge([(x, v[0]) for x, v in cols(T)]); b = edge([(x, v[-1] + 1) for x, v in cols(B)]); l = edge([(v[0], y) for y, v in rows(L)]); r = edge([(v[-1] + 1, y) for y, v in rows(R)])
    X = lambda a, b: (np.cross(a, b) / np.cross(a, b)[2])[:2]; return np.float32([X(l, t), X(r, t), X(r, b), X(l, b)])
Q = [(files(), quad((650, 435, 985, 650), (452, 482), (680, 960), (460, 625), (760, 960)), 1.0),
     (laptop(), quad((1000, 585, 1200, 735), (610, 695), (1035, 1180), (615, 710), (1020, 1170)), 1.05),
     (herdr(), quad((1225, 455, 1545, 720), (475, 650), (1250, 1525), (495, 695), (1245, 1515)), 1.0)]
out = src.copy(); glow = np.zeros_like(src); S = 4
for im, q, g in Q:
    print(np.round(q, 1).tolist()); a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); ih, iw = a.shape[:2]
    x0, y0 = np.floor(q.min(0)).astype(int) - 4; x1, y1 = np.ceil(q.max(0)).astype(int) + 4
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [iw, 0], [iw, ih], [0, ih]]), ((q + (q - q.mean(0)) * .006 - (x0, y0)) * S).astype(np.float32))
    big = cv2.warpPerspective(a, M, ((x1 - x0) * S, (y1 - y0) * S), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    scr = cv2.resize(big, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) * g
    scr = np.clip(scr * .94 + 6, 0, 255)
    al = np.clip((key[y0:y1, x0:x1] - 12) / (key[key > 180].mean() * .9 - 12), 0, 1)
    z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [np.round(q).astype(np.int32)], 1); al = al * cv2.dilate(z, np.ones((5, 5), np.uint8))[y0:y1, x0:x1]; al = al[..., None]
    out[y0:y1, x0:x1] = np.clip(src[y0:y1, x0:x1] - al * blue, 0, 255) * (1 - al) + scr * al
    glow[y0:y1, x0:x1] += scr * al
# niebieski odblask pustych ekranow: klawiatura laptopa i wlosy przy lewym monitorze
def unblue(pts, k, soft):
    z = np.zeros((h, w), np.float32); cv2.fillPoly(z, [np.int32(pts)], 1); z = cv2.GaussianBlur(z, (0, 0), soft)
    ex = np.maximum(out[..., 0] - np.maximum(out[..., 1], out[..., 2]) * 1.12, 0) * z * k; out[..., 0] -= ex; out[..., 1] += ex * .12; out[..., 2] += ex * .1
    g = out.mean(2, keepdims=True) * np.float32([1.06, 1, .97]); z = (z * k * .85)[..., None]; out[:] = out * (1 - z) + g * z
unblue([(1006, 708), (1181, 723), (1172, 752), (1142, 768), (950, 746)], .9, 1.5)
unblue([(690, 500), (752, 500), (752, 632), (722, 632), (722, 560)], .5, 4)
out += cv2.GaussianBlur(glow, (0, 0), 14) * .07     # lekka poswiata
out += np.random.default_rng(5).normal(0, 1.6, (h, w))[..., None] * (glow.max(2, keepdims=True) > 0)
cv2.imwrite(OUT, np.clip(out, 0, 255).round().astype(np.uint8)); print("ok")
