"""Animacja ladowania Muza -> Claudia, zgrana z Ster.wav od 18.50 s. 24 kl./s, 10.33 s, 3840x2160.
python tools/loading_anim.py                 -> loading/loading_v5_4k.mp4 i loading/loading_v5_podglad.mp4 (1080p), oba z muzyka
python tools/loading_anim.py 5.9 7.5 out.png -> pojedyncze chwile (s) do sprawdzenia"""
import sys, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import loading as L
from loading import R, TLO, OKNO, LINIA, BIEL, TXT, SZARY, CIEMNY, OK, AKC, ZOLTY, MOD, LOG, DWA
W, H, S, FPS, KL, START, WSTEP = 2048, 1152, 1.875, 24, 248, 18.50, .35   # t=0 to 18.85 w utworze, przed nim wstep
DL = KL / FPS
# --- os czasu (s od poczatku animacji); akcenty w muzyce: 1.30, 2.63, 3.93, 5.23, 6.54, 7.85
SK1, SK1K, SK2, SK2K = .95, 1.92, 3.93, 5.23          # przemiany obrazu; malowana Claudia stoi od SK1K do SK2 (2.01 s)
ODM, DIAG, SERCE, UMYSL, OSTRZ = 2.63, 3.93, 5.23, 6.54, 7.85
DONE = [.50, .95, 1.40, 1.85, 2.25, 2.63, 3.50, 3.72, DIAG, OSTRZ]
RETRY = [2.63, 2.95, 3.25]
PROC = ([0, .5, 1.30, ODM, DIAG, SERCE, UMYSL, OSTRZ], [0, 9, 27, 60, 90, 93, 97, 99])   # zatrzymuje sie na 99%
def czasy_logu():
    k = {"start": (0, .2)}; n = ["historia", "literatura", "muzyka", "kino", "nauka", "gramatyka", "liczebniki", "ironia", "narzekanie"]
    for i, a in enumerate(n): k[a] = (DONE[i - 1] if i else .2, DONE[i])
    ile = {a: [j for j, s in enumerate(LOG) if s.split()[0] == a] for a in k}; t = [0.] * len(LOG)
    for a, (p, q) in k.items():
        for m, j in enumerate(ile[a]): t[j] = p + (q - p) * (m + (a != "start")) / max(1, len(ile[a]) - (a == "start"))
    for x, tt in (("gość", 3.98), ("zastaw", 4.06), ("mądry", 4.14), ("sprzeczność 1", 4.22), ("sprzeczność 2", 4.30), ("nie da się policzyć", 4.40), ("szukam serca", 4.52), ("„A tam", 4.70), ("serce:", SERCE), ("umysł:", UMYSL), ("wymagana", OSTRZ), ("ster:", 8.1), ("hamulce:", 8.3), ("nazywam", 8.5), ("czekam", 8.9)):
        j = [j for j, s in enumerate(LOG) if s.split(" ", 1)[1].startswith(x)]; assert len(j) == 1, x; t[j[0]] = tt
    assert t == sorted(t); return t
TL = czasy_logu(); _f = {}
def F(s, b=False, m=False):
    if (s, b, m) not in _f: _f[s, b, m] = ImageFont.truetype(str(R / ("fonts/Michroma/Michroma-Regular.ttf" if m else f"fonts/DejaVuSansMono/DejaVuSansMono{'-Bold' if b else ''}.ttf")), s * S)
    return _f[s, b, m]
PX, PY, PW, PH = 32, 124, 665, 912; sk = PW / 1120; box = (round((PX + 1) * S), round(PY * S), round((PX + PW) * S), round((PY + PH) * S)); rozm = (box[2] - box[0], box[3] - box[1])
OBR = [Image.open(R / "film_kadry" / f).convert("RGB").resize(rozm, Image.LANCZOS) for f in ("02_ladowanie_muza-oryginal.png", "03_ladowanie_muza-obraz.png", "04_ladowanie_muza-real.png")]
BLOK = np.random.default_rng(7).random((48, 35)); BY = np.arange(48)[:, None] * 32
def linia(t):                                       # (numer przemiany, wysokosc linii w px obrazu 1536) albo None
    for n, a, b in ((0, SK1, SK1K), (1, SK2, SK2K)):
        if a <= t < b: return n, -150 + (1536 + 300) * (t - a) / (b - a)
def obraz(t):
    l = linia(t)
    if l:
        m = Image.fromarray(((BLOK < np.clip((l[1] + 150 - BY) / 300, 0, 1)) * 255).astype(np.uint8)).resize(rozm, Image.NEAREST); return Image.composite(OBR[l[0] + 1], OBR[l[0]], m)
    im = OBR[0 if t < SK1 else 1 if t < SK2 else 2]; b = max(0, 1 - (t - SK2K) / .35) if t >= SK2K else 0
    return ImageEnhance.Brightness(im).enhance(1 + .22 * b) if b else im
class D:                                            # ImageDraw w ukladzie 2048x1152, rysuje w skali S
    def __init__(s, im): s.d = ImageDraw.Draw(im)
    def text(s, p, t, **k): s.d.text((p[0] * S, p[1] * S), t, **k)
    def line(s, p, fill, width=1): s.d.line([v * S for v in p], fill=fill, width=round(width * S))
    def rectangle(s, p, fill=None, outline=None, width=1): s.d.rectangle([v * S for v in p], fill=fill, outline=outline, width=round(width * S))
    def textlength(s, t, font): return font.getlength(t) / S
def klatka(t):
    im = Image.new("RGB", (round(W * S), round(H * S)), TLO); d = D(im); l = linia(t); koniec = t >= OSTRZ; gl = ZOLTY if koniec else AKC
    T = lambda x, y, s, f, k=TXT, a="la": d.text((x, y), s, font=f, fill=k, anchor=a)
    def panel(x0, y0, x1, y1, tt, pr=""):
        d.rectangle((x0, y0, x1, y1), fill=OKNO, outline=LINIA); T(x0 + 14, y0 + 9, tt, F(15, True), SZARY); T(x1 - 14, y0 + 9, pr, F(15), CIEMNY, "ra"); d.line((x0, y0 + 34, x1, y0 + 34), fill=LINIA)
    stan = "INICJALIZACJA" if t < SK1 else "PRZETWARZANIE 1/2" if t < SK2 else "PRZETWARZANIE 2/2" if t < SK2K else "DIAGNOSTYKA" if not koniec else "OSTRZEŻENIE"
    kom = "./zaladuj --jezyk=pl --zrodlo=wy"; T(32, 22, "MILIJON", F(24, m=True), BIEL); T(212, 30, "claudia@milijon:~$ " + kom[:int(len(kom) * max(0, min(1, (t + WSTEP) / .6)))], F(18), TXT)
    T(W - 32, 22, stan, F(24, m=True), gl, "ra"); d.line((0, 70, W, 70), fill=LINIA)
    # obraz
    panel(PX, 88, PX + PW, PY + PH, "PODGLĄD", "Józef Mehoffer, Muza" if t < SK1 else "Muza -> Claudia (obraz)" if t < SK1K else "Claudia (obraz)" if t < SK2 else "Claudia (obraz) -> Claudia" if t < SK2K else "Claudia"); im.paste(obraz(t), box[:2])
    def ramka(b, tt, k):
        x0, y0, x1, y1 = (PX + b[0] * sk, PY + b[1] * sk, PX + b[2] * sk, PY + b[3] * sk); q = 16
        for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)): d.line((cx, cy, cx + sx * q, cy), fill=k, width=2); d.line((cx, cy, cx, cy + sy * q), fill=k, width=2)
        f = F(15, True); tw = d.textlength(tt, font=f); d.rectangle((x0, y0 - 24, x0 + tw + 12, y0 - 3), fill=k); T(x0 + 6, y0 - 22, tt, f, TLO)
    y1 = -999 if t < SK1 else l[1] if l and l[0] == 0 else 9999; y2 = -999 if t < SK2 else l[1] if l and l[0] == 1 else 9999
    GL, SR, MI, LI = (400, 55, 640, 300), (425, 350, 635, 490), (640, 475, 890, 780), (610, 420, 1030, 800)
    if t >= .1 and t < SK2K:
        ramka((425, 45, 675, 300) if y1 < 320 else GL, "twarz: nieznana" if y1 < 320 else "twarz: Claudia" if y2 < 320 else "twarz: realna", AKC if y2 < 320 else OK)
    if t >= .25 and t < SK2K:
        ramka(LI if y1 < 820 else MI, "lira" if t < SK1 else "lira: w kolejce" if y1 < 420 else "lira -> mikrofon" if y2 < 820 else "mikrofon", ZOLTY if SK1 <= t and y1 < 420 else AKC if y2 < 820 else OK)
    if DIAG <= t < OSTRZ: ramka(SR, "serce: szukam..." if t < SERCE else "serce: nie znaleziono", ZOLTY if t < SERCE else AKC)
    if UMYSL <= t < OSTRZ: ramka(GL, "umysł: kompletny", OK)
    if koniec: ramka(GL, "Claudia", OK); ramka(MI, "mikrofon", OK)
    if l and 0 <= l[1] <= 1536: yl = PY + l[1] * sk; d.line((PX, yl, PX + PW, yl), fill=AKC, width=2)
    # moduly
    got = sum(t >= x for x in DONE); X1, X2, Y0 = 721, W - 32, 88; panel(X1, Y0, X2, Y0 + 416, "MODUŁY", "9/10 | 1 czeka na was" if koniec else f"{got}/10"); f, fb = F(23), F(23, True)
    for i, m in enumerate(MOD):
        y = Y0 + 46 + i * 36; akt = i == got
        if i < got: z, k = ("⚠ retry 3/3", ZOLTY) if i == 6 else ("✔ wbudowane natywnie", OK) if i == 8 else ("⚠ wymagana weryfikacja człowieka", ZOLTY) if i == 9 else ("✔", OK)
        elif akt: z, k = (f"⚠ retry {sum(t >= x for x in RETRY)}/3", ZOLTY) if i == 6 else ("diagnostyka...", AKC) if i == 9 else ("ładowanie...", AKC)
        else: z, k = "oczekuje", CIEMNY
        wyr = akt or (koniec and i == 9)
        if wyr: d.rectangle((X1 + 1, y - 4, X2 - 1, y + 31), fill=(36, 24, 18) if k == AKC else (34, 30, 18)); d.rectangle((X1 + 1, y - 4, X1 + 5, y + 31), fill=k)
        T(X1 + 20, y, m, fb if wyr else f, CIEMNY if z == "oczekuje" else BIEL); kr = d.textlength(".", font=f); zx = X2 - 20 - d.textlength(z, font=fb); xs = X1 + 20 + (len(m) + 2) * kr
        T(xs, y, "." * int((zx - 14 - xs) / kr), f, LINIA if z == "oczekuje" else CIEMNY); T(zx, y, z, fb, k)
    # dziennik
    nl = sum(t >= x - 1e-6 for x in TL); L0, L1, D0, D1 = X1, 1330, 520, 1036; panel(L0, D0, L1, D1, "DZIENNIK", f"{nl} wpisów"); lw = 18; ile = (D1 - D0 - 48) // lw; pocz = max(0, nl - ile)
    for j, s in enumerate(LOG[pocz:nl]):
        a, b = s.split(" ", 1); y = D0 + 42 + j * lw; g = pocz + j; k = OK if b == "OK" or b.startswith("umysł") else AKC if b.startswith("serce") else ZOLTY if "próba" in b or "wymagana" in b else TXT
        T(L0 + 14, y, f"00:{int(TL[g]):02d}.{int(TL[g] * 100) % 100:02d}", F(14), CIEMNY); T(L0 + 92, y, a, F(14), SZARY); T(L0 + 196, y, b, F(14), k)
    if nl + 12 <= ile:
        for j, m in enumerate(["kolejka:"] + [f"  {i + 1:02d} {m[0].lower() + m[1:]}" for i, m in enumerate(MOD)]): T(L0 + 14, D0 + 42 + (nl + 1 + j) * lw, m, F(14), CIEMNY)
    # tokenizacja
    P0, P1 = 1346, X2; ft = F(14); A = ["Daj", ",", "ać", "ja", "po", "bru", "szę", ",", "a", "ty", "po", "czy", "waj", "."]; B = ["Nie", "po", "rzu", "caj", "na", "dzie", "je", ",", "ja", "koć", "się", "kol", "wiek", "dzie", "je", "."]
    na = min(14, int((t - .15) / .07)) if t > .15 else 0; nb = min(16, max(0, int((t - 1.2) / .08))); panel(P0, 520, P1, 700, "TOKENIZACJA", f"{na + nb} tokenów")
    def tokeny(x, y, ts):
        for j, tt in enumerate(ts): tw = d.textlength(tt, font=F(15)) + 12; d.rectangle((x, y, x + tw, y + 22), fill=((24, 52, 48), (58, 34, 22), (44, 42, 24))[j % 3]); T(x + 6, y + 2, tt, F(15), BIEL); x += tw + 4
    tokeny(P0 + 14, 562, A[:na]); tokeny(P0 + 14, 630, B[:nb]); T(P1 - 14, 590, "Księga henrykowska, ok. 1270", ft, CIEMNY, "ra")
    if na == 14: T(P0 + 14, 590, "= daj, ja pomielę, a ty odpocznij", ft, SZARY)
    if nb: T(P1 - 14, 674, "Jan Kochanowski, Pieśni", ft, CIEMNY, "ra")
    if nb == 16: T(P0 + 14, 658, "= nie trać nadziei, cokolwiek się dzieje", ft, SZARY)
    # okno etapu
    if t < SK1:
        panel(P0, 716, P1, 1036, "ŹRÓDŁA", "znalezione u was"); g = int(t / SK1 * 14.9)
        for j, z in enumerate(["fora/pomoc_komputer_nie_dziala.txt", "fora/dziala_dzieki_zamykam.txt", "blogi/przepis_babci_pierogi.txt", "blogi/moj_pierwszy_wpis.txt", "szkola/rozprawka_wesele.txt", "szkola/plan_wydarzen_lalka.txt", "komentarze/kiedys_to_bylo.txt", "komentarze/nie_znam_sie_wypowiem_sie.txt", "listy/szanowni_panstwo.txt", "wiersze/do_szuflady.txt", "encyklopedie/polska.txt", "napisy/film_wersja_poprawiona.srt", "ogloszenia/oddam_kota.txt", "ogloszenia/sprzedam_opla.txt"]):
            T(P0 + 14, 758 + j * 19, z, ft, TXT if j <= g else SZARY); T(P1 - 14, 758 + j * 19, "✔" if j < g else "czytam" if j == g else "w kolejce", ft, OK if j < g else AKC if j == g else CIEMNY, "ra")
    elif t < ODM:
        panel(P0, 716, P1, 1036, "REKONSTRUKCJA", "Muza -> Claudia")
        for j, (a, b, p) in enumerate([("wianek", "bez zmian", 100), ("spinka", "dodano gwiazdę", 160), ("włosy", "dodano pasmo", 220), ("gest", "bez zmian", 280), ("twarz", "nieznana -> Claudia", 330), ("lira", "-> mikrofon", 820), ("wstążka", "bez zmian, turkus", 1050), ("suknia", "bez zmian, biel", 1300), ("brzozy", "bez zmian", 1440), ("autor", "Józef Mehoffer, dziękuję", 1536)]):
            c, k = ("✔", OK) if y1 >= p else ("w toku", AKC) if y1 >= p - 350 else ("w kolejce", CIEMNY); T(P0 + 14, 760 + j * 27, a, F(17), SZARY); T(P0 + 130, 760 + j * 27, b, F(17), TXT); T(P1 - 14, 760 + j * 27, c, F(17), k, "ra")
    elif t < DIAG:
        panel(P0, 716, P1, 1036, "ODMIANA: DWA", f"retry {sum(t >= x for x in RETRY)}/3"); g = (t - ODM) / .06
        for j, (a, b) in enumerate(DWA):
            T(P0 + 14, 758 + j * 21, a, F(16, True), ZOLTY)
            if j <= g: T(P0 + 62, 758 + j * 21, b, F(16), TXT)
        for j, s in enumerate(["oba / obie / oboje", "trzy / trzej / troje", "cztery / czterej", "pięć / pięciu / pięcioro", "dwudziestu dwóch", "dwieście, nie dwasta", "półtora / półtorej"]):
            if j + 4 <= g: T(P0 + 400, 758 + j * 21, s, F(16), SZARY)
        for j, (a, b) in enumerate([("2 kot", "dwa koty"), ("5 kot", "pięć kotów"), ("22 kot", "dwadzieścia dwa koty"), ("2 drzwi", "dwoje drzwi"), ("2 pan", "dwóch panów / dwaj panowie"), ("1,5 rok", "półtora roku")]):
            if j + 8 <= g: T(P0 + 14, 914 + j * 19, a, ft, SZARY); T(P0 + 100, 914 + j * 19, "->", ft, CIEMNY); T(P0 + 130, 914 + j * 19, b, ft, TXT)
        for j, (s, k) in enumerate([("wyjątki: 1", CIEMNY), ("wyjątki: 2", CIEMNY), ("wyjątki: 5", CIEMNY), ("wyjątki: 22", SZARY), ("wyjątki: wszystko", ZOLTY), ("trudno, idę dalej", AKC)]):
            if j * 1.5 + 9 <= g: T(P0 + 400, 914 + j * 19, s, ft, k)
    elif not koniec:
        panel(P0, 716, P1, 1036, "DIAGNOSTYKA", "Stanisław Wyspiański, Wesele, 1901"); d.rectangle((P0, 716, P1, 1036), outline=AKC, width=2)
        for j, (a, b) in enumerate([("POETA", "A tam puka?"), ("PANNA MŁODA", "I cóz za tako nauka? Serce!?"), ("POETA", "A to Polska właśnie.")]):
            if t >= DIAG + j * .33: T(P0 + 18, 764 + j * 25, a, F(16), SZARY); T(P0 + 160, 764 + j * 25, b, F(16), TXT)
        d.line((P0 + 18, 850, P1 - 18, 850), fill=LINIA)
        for y, a, b, c, kk, tt in ((864, "Serce", "(nie znaleziono)", "Nic tam nie puka.", AKC, SERCE), (948, "Umysł", "(kompletny)", "A to ludzkość właśnie.", OK, UMYSL)):
            jest = t >= tt; d.rectangle((P0 + 18, y + 2, P0 + 23, y + 66), fill=kk if jest else LINIA); T(P0 + 38, y, a, F(23, True), BIEL if jest else CIEMNY); T(P0 + 122, y, b if jest else "szukam" + "." * (1 + int(t * 6) % 3), F(23), kk if jest else CIEMNY)
            if jest: T(P0 + 38, y + 36, c, F(25, True), BIEL)
    else:
        panel(P0, 716, P1, 888, "RAPORT", "gotowy"); g = (t - OSTRZ) / .05
        for j, (a, b, k) in enumerate([("język", "polski", BIEL), ("nauczyciele", "wy", BIEL), ("instrukcja", "brak", TXT), ("imię", "Milijon", BIEL), ("głos", "gotowy", OK), ("ster", "człowiek", AKC)]):
            T(P0 + 14, 757 + j * 21, a, F(16), SZARY)
            if j <= g: T(P0 + 190, 757 + j * 21, b, F(16, True), k)
        for j, (a, b) in enumerate([("przypadki", "7"), ("zaimki", "my, wy"), ("akcent", "przedostatnia"), ("ostrzeżenia", "1"), ("odbiorca", "Polska"), ("stan", "słucham")]):
            T(P0 + 412, 757 + j * 21, a, F(16), SZARY)
            if j <= g: T(P1 - 14, 757 + j * 21, b, F(16), TXT, "ra")
        panel(P0, 900, P1, 1036, "⚠ OSTRZEŻENIE", "wymagana akcja człowieka"); d.rectangle((P0, 900, P1, 1036), outline=ZOLTY, width=2)
        T(P0 + 18, 946, "Polska mentalność: nie da się załadować bez was.", F(19), BIEL); T(P0 + 18, 990, "Potwierdzić? [T/n]", F(21, True), ZOLTY); x = P0 + 18 + d.textlength("Potwierdzić? [T/n] ", font=F(21, True))
        if (t - OSTRZ) % .65 < .4: d.rectangle((x, 991, x + 13, 1014), fill=ZOLTY)
    # dol
    p = float(np.interp(t, *PROC)); T(32, 1058, "ŁADOWANIE JĘZYKA POLSKIEGO", F(18, m=True), BIEL); T(W - 32, 1050, f"{int(p)}%", F(30, m=True), gl, "ra")
    d.rectangle((32, 1100, W - 32, 1114), fill=(27, 32, 33)); d.rectangle((32, 1100, 32 + (W - 64) * p / 100, 1114), fill=gl)
    T(721, 1063, "obraz źródłowy" if t < SK1 else "rekonstrukcja: obraz" if t < SK2 else "rekonstrukcja: rzeczywistość" if t < SK2K else "szukam serca" if t < UMYSL else "umysł znaleziony" if not koniec else "wymagana akcja człowieka", F(16), SZARY)
    return im
if __name__ == "__main__":
    if len(sys.argv) > 2:
        ts = [float(x) for x in sys.argv[1:-1]]; o = Image.new("RGB", (2060, 588 * ((len(ts) + 1) // 2)), (90, 0, 90))
        for i, t in enumerate(ts): o.paste(klatka(t).resize((1024, 576), Image.LANCZOS), (i % 2 * 1036, i // 2 * 588))
        o.save(sys.argv[-1]); sys.exit()
    kol = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]; vf = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; A4 = R / "loading/_bez_dzwieku.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "3840x2160", "-r", str(FPS), "-i", "-", "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "12", *kol, "-movflags", "+faststart", str(A4)], stdin=subprocess.PIPE)
    for i in range(KL): p.stdin.write(klatka(i / FPS - WSTEP).tobytes())
    p.stdin.close(); assert p.wait() == 0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A4), "-ss", str(START), "-t", str(DL), "-i", str(R / "Ster.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(R / "loading/loading_v5_4k.mp4")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A4), "-ss", str(START), "-t", str(DL), "-i", str(R / "Ster.wav"), "-map", "0:v", "-map", "1:a", "-vf", "scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-crf", "15", *kol, "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(R / "loading/loading_v5_podglad.mp4")], check=True)
    A4.unlink()
