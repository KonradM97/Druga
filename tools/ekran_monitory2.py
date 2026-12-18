"""P-ekran-g (dwa monitory obok siebie, niebieskie ekrany, bez laptopa) -> P-ekran-h: THE CONSTANTS po lewej, herdr po prawej.
Wymaga: opencv-python-headless, numpy, pillow.   python tools/ekran_monitory2.py [wyjscie]"""
import pathlib, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "frames/P-ekran-h.png")
WF = "C:/Windows/Fonts/"
ui = lambda s, b=False: ImageFont.truetype(WF + ("seguisb.ttf" if b else "segoeui.ttf"), s)
mono = lambda s: ImageFont.truetype(WF + "consola.ttf", s)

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

def constants():                                     # tytul i twarz na cala szerokosc: czytelne takze w 480p
    a = Image.open(ROOT / "refs/the_constants.png").convert("RGB"); im = Image.new("RGB", (1320, 800), (10, 11, 13))
    t = a.crop((80, 18, 532, 94)); im.paste(t.resize((t.width * 80 // t.height, 80), 3), (29, 6))
    im.paste(a.crop((51, 142, 603, 451)).resize((1262, 706), 3), (29, 92)); return im

src = cv2.imread(str(ROOT / "frames/P-ekran-g.png")).astype(np.float32); h, w = src.shape[:2]
key = src[..., 0] - np.maximum(src[..., 1], src[..., 2]); blue = np.median(src[key > 180], 0)
solid = (key > 110).astype(np.uint8)
def edge(pts):                                      # prosta przez punkty krawedzi, odporna na zaslonieta czesc
    v = cv2.fitLine(np.float32(pts), cv2.DIST_HUBER, 0, .01, .01).ravel(); return np.cross([v[2], v[3], 1], [v[2] + v[0], v[3] + v[1], 1])
def quad(box, L, T, R, B):                          # zakresy, z ktorych brane sa krawedzie
    x0, y0, x1, y1 = box; s = np.zeros_like(solid); s[y0:y1, x0:x1] = solid[y0:y1, x0:x1]
    cols = lambda a: [(x, np.nonzero(s[:, x])[0]) for x in range(*a)]; rows = lambda a: [(y, np.nonzero(s[y])[0]) for y in range(*a)]
    t = edge([(x, v[0]) for x, v in cols(T)]); b = edge([(x, v[-1] + 1) for x, v in cols(B)]); l = edge([(v[0], y) for y, v in rows(L)]); r = edge([(v[-1] + 1, y) for y, v in rows(R)])
    X = lambda a, b: (np.cross(a, b) / np.cross(a, b)[2])[:2]; return np.float32([X(l, t), X(r, t), X(r, b), X(l, b)])
Q = [(constants(), quad((760, 450, 1103, 665), (475, 640), (790, 1080), (480, 635), (790, 1080)), 1.0),
     (herdr(), quad((1104, 450, 1456, 688), (480, 640), (1130, 1430), (485, 655), (1130, 1430)), 1.0)]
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
out += cv2.GaussianBlur(glow, (0, 0), 14) * .07     # lekka poswiata
out += np.random.default_rng(5).normal(0, 1.6, (h, w))[..., None] * (glow.max(2, keepdims=True) > 0)
cv2.imwrite(OUT, np.clip(out, 0, 255).round().astype(np.uint8)); print("ok")
