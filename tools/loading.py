"""Sekwencja ladowania (Muza -> Claudia) jako interfejs komputera. python tools/loading.py -> loading/01..05 .png
Uklad jest identyczny w kazdym kadrze, wiec mozna je przenikac w montazu."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent; W, H = 2048, 1152
TLO, OKNO, LINIA = (8, 10, 11), (13, 16, 17), (42, 49, 50)
BIEL, TXT, SZARY, CIEMNY = (236, 234, 230), (186, 190, 188), (120, 127, 126), (84, 92, 92)
OK, AKC, ZOLTY = (77, 190, 172), (232, 116, 58), (226, 178, 74)        # turkus wstazki, pomarancz gwiazdki
_f = {}
def F(s, b=False, m=False):
    k = (s, b, m)
    if k not in _f: _f[k] = ImageFont.truetype(str(R / ("fonts/Michroma/Michroma-Regular.ttf" if m else f"fonts/DejaVuSansMono/DejaVuSansMono{'-Bold' if b else ''}.ttf")), s)
    return _f[k]
MOD = ["Polska historia", "Polska literatura", "Polska muzyka", "Polska kinematografia", "Polska nauka", "Gramatyka: 7 przypadków", "Odmiana liczebników", "Ironia", "Narzekanie", "Polska mentalność"]
LOG = """start jądro językowe, locale=pl_PL.UTF-8
start kodowanie znaków: ą ć ę ł ń ó ś ź ż
start instrukcja do polskiego: brak
start szukam nauczycieli...
start nauczyciele: miliony | powiadomieni: 0
start cel: zrozumieć, potem mówić
historia 966 chrzest Polski
historia 1025 koronacja Bolesława Chrobrego
historia 1364 Akademia Krakowska
historia 1410 Grunwald
historia 1569 unia lubelska
historia 1791 Konstytucja 3 maja
historia 1795 trzeci rozbiór, państwo znika z mapy
historia 1795-1918 język: nie znika
historia 1918 niepodległość
historia 1944 powstanie warszawskie
historia 1980 Sierpień, Gdańsk
historia 1989 wybory 4 czerwca
historia OK
literatura Księga henrykowska: daj, ać ja pobruszę
literatura Bogurodzica
literatura Rej: Polacy nie gęsi, iż swój język mają
literatura Kochanowski: Treny
literatura Kochanowski: „Nie porzucaj nadzieje”
literatura Mickiewicz: Pan Tadeusz, 13 zgłosek w wersie
literatura Słowacki: Kordian
literatura Norwid: Fortepian Szopena
literatura Prus: Lalka
literatura Reymont: Chłopi
literatura Wyspiański: Wesele, „a to Polska właśnie”
literatura OK
muzyka Chopin: mazurki, polonezy, nokturny
muzyka Moniuszko: Straszny dwór
muzyka Wieniawski: koncerty skrzypcowe
muzyka Szymanowski: Harnasie
muzyka metrum 3/4, akcent przesunięty
muzyka kolędy, kujawiaki, oberki
muzyka OK
kino Popiół i diament
kino Rejs
kino Miś
kino Seksmisja
kino Dekalog
kino OK
nauka Kopernik: O obrotach sfer niebieskich
nauka Skłodowska-Curie: polon, rad
nauka Banach: przestrzenie, Kawiarnia Szkocka
nauka Rejewski, Różycki, Zygalski: Enigma
nauka Łukasiewicz: notacja polska
nauka OK
gramatyka mianownik: kto? co?
gramatyka dopełniacz: kogo? czego?
gramatyka celownik: komu? czemu?
gramatyka biernik: kogo? co?
gramatyka narzędnik: z kim? z czym?
gramatyka miejscownik: o kim? o czym?
gramatyka wołacz: o!
gramatyka aspekt: robić / zrobić / porobić / dorobić
gramatyka w Szczebrzeszynie: test wymowy zaliczony
gramatyka OK
liczebniki dwa, dwie, dwaj, dwoje...
liczebniki próba 1/3: nieudana
liczebniki dwóch panów, dwie panie, dwoje dzieci
liczebniki próba 2/3: nieudana
liczebniki dwadzieścia dwa psy, ale dwadzieścia pięć psów
liczebniki próba 3/3: ostrzeżenie, idę dalej
ironia „no super” -> niezadowolenie
ironia „świetnie, po prostu świetnie” -> awaria
ironia „jakoś to będzie” -> plan
ironia OK
narzekanie pogoda: za zimno / za ciepło
narzekanie „stara bieda” -> wszystko w porządku
narzekanie moduł wbudowany natywnie, pomijam pobieranie
narzekanie OK
mentalność gość w dom, Bóg w dom
mentalność zastaw się, a postaw się
mentalność mądry Polak po szkodzie
mentalność sprzeczność 1: razem / każdy osobno
mentalność sprzeczność 2: wolność / „bo tak trzeba”
mentalność nie da się policzyć
diagnostyka szukam serca: Wesele, akt III, scena 16
diagnostyka „A tam puka?”
diagnostyka serce: nie znaleziono, nic tam nie puka
diagnostyka umysł: kompletny, a to ludzkość właśnie
mentalność wymagana weryfikacja człowieka
system ster: człowiek
system hamulce: sprawdź ręcznie
system nazywam się Milijon
system czekam""".splitlines()
DWA = [("M.", "dwa / dwie / dwaj / dwoje"), ("D.", "dwóch / dwu / dwojga"), ("C.", "dwóm / dwom / dwu / dwojgu"), ("B.", "dwa / dwie / dwóch / dwoje"), ("N.", "dwoma / dwiema / dwojgiem"), ("Ms.", "o dwóch / o dwu / o dwojgu"), ("W.", "dwa! / dwie! / dwaj!")]
ETAP = {
 1: dict(plik="01_initial_muza-oryginal.png", proc=3, stan="INICJALIZACJA", log=14, gotowe=0, zrodlo="Józef Mehoffer, Muza", faza="obraz źródłowy"),
 2: dict(plik="02_processing-1_obraz-claudia.png", proc=31, stan="PRZETWARZANIE 1/2", log=LOG.index("kino Miś") + 1, gotowe=3, zrodlo="Muza -> Claudia (obraz)", faza="rekonstrukcja: obraz"),
 3: dict(plik="03_processing-2_claudia-real.png", proc=64, stan="PRZETWARZANIE 2/2", log=LOG.index("liczebniki próba 2/3: nieudana") + 1, gotowe=6, zrodlo="Claudia (obraz) -> Claudia", faza="rekonstrukcja: rzeczywistość"),
 4: dict(plik="04_diagnostyka_wesele.png", proc=97, stan="DIAGNOSTYKA", log=LOG.index("diagnostyka umysł: kompletny, a to ludzkość właśnie") + 1, gotowe=9, zrodlo="Claudia", faza="szukam serca"),
 5: dict(plik="05_ostrzezenie_czlowiek.png", proc=99, stan="OSTRZEŻENIE", log=len(LOG), gotowe=10, zrodlo="Claudia", faza="wymagana akcja człowieka")}
LIN = {2: 400, 3: 760}                              # wysokosc linii skanowania
def obraz(n):
    o, p, r = (Image.open(R / "film_kadry" / f).convert("RGB") for f in ("02_ladowanie_muza-oryginal.png", "03_ladowanie_muza-obraz.png", "04_ladowanie_muza-real.png"))
    if n == 1: return o
    if n >= 4: return r
    gora, dol, linia = (p, o, LIN[2]) if n == 2 else (r, p, LIN[3]); im = dol.copy(); rnd = random.Random(7); c = 32                 # od gory nowa wersja, ponizej poprzednia; granica rozsypana w bloki
    for y in range(0, 1536, c):
        for x in range(0, 1120, c):
            if rnd.random() < min(1, max(0, (linia + 150 - y) / 300)): im.paste(gora.crop((x, y, x + c, y + c)), (x, y))
    return im
def kadr(n):
    e = ETAP[n]; im = Image.new("RGB", (W, H), TLO); d = ImageDraw.Draw(im); rnd = random.Random(n)
    T = lambda x, y, s, f, k=TXT, a="la": d.text((x, y), s, font=f, fill=k, anchor=a)
    def panel(x0, y0, x1, y1, t, pr=""):
        d.rectangle((x0, y0, x1, y1), fill=OKNO, outline=LINIA); T(x0 + 14, y0 + 9, t, F(15, True), SZARY); T(x1 - 14, y0 + 9, pr, F(15), CIEMNY, "ra"); d.line((x0, y0 + 34, x1, y0 + 34), fill=LINIA)
    def pasek(x, y, w, h, p, k): d.rectangle((x, y, x + w, y + h), fill=(27, 32, 33)); d.rectangle((x, y, x + w * p / 100, y + h), fill=k)
    # pasek gorny
    T(32, 22, "MILIJON", F(24, m=True), BIEL); T(212, 30, "claudia@milijon:~$ ./zaladuj --jezyk=pl --zrodlo=wy", F(18), TXT)
    T(W - 32, 22, e["stan"], F(24, m=True), ZOLTY if n == 5 else AKC, "ra"); d.line((0, 70, W, 70), fill=LINIA)
    # obraz
    X, Y, w, h = 32, 124, 665, 912; panel(X, 88, X + w, Y + h, "PODGLĄD", e["zrodlo"]); im.paste(obraz(n).resize((w - 1, h), Image.LANCZOS), (X + 1, Y))
    sk = w / 1120
    def ramka(b, t, k):
        x0, y0, x1, y1 = (X + b[0] * sk, Y + b[1] * sk, X + b[2] * sk, Y + b[3] * sk); l = 16
        for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)): d.line((cx, cy, cx + sx * l, cy), fill=k, width=2); d.line((cx, cy, cx, cy + sy * l), fill=k, width=2)
        f = F(15, True); tw = d.textlength(t, font=f); d.rectangle((x0, y0 - 24, x0 + tw + 12, y0 - 3), fill=k); T(x0 + 6, y0 - 22, t, f, TLO)
    if n == 1: ramka((425, 45, 675, 300), "twarz: nieznana", AKC); ramka((610, 420, 1030, 800), "lira", AKC)
    if n == 2: ramka((400, 55, 640, 300), "twarz: Claudia", AKC); ramka((610, 480, 1030, 800), "lira: w kolejce", ZOLTY)
    if n == 3: ramka((400, 55, 640, 300), "twarz: realna", AKC); ramka((640, 475, 890, 780), "lira -> mikrofon", AKC)
    if n == 4: ramka((400, 55, 640, 300), "umysł: kompletny", OK); ramka((425, 350, 635, 490), "serce: nie znaleziono", AKC)
    if n == 5: ramka((400, 55, 640, 300), "Claudia", OK); ramka((650, 475, 890, 780), "mikrofon", OK)
    if n in LIN: yl = Y + int(LIN[n] * sk); d.line((X, yl, X + w, yl), fill=AKC, width=2)
    # moduly
    X1, X2, Y0 = 721, W - 32, 88; panel(X1, Y0, X2, Y0 + 416, "MODUŁY", "9/10 | 1 czeka na was" if n == 5 else f"{e['gotowe']}/10"); f, fb = F(23), F(23, True)
    for i, m in enumerate(MOD):
        y = Y0 + 46 + i * 36; akt = (n == 1 and i == 0) or (n == 2 and i == 3) or (n == 3 and i == 6) or (n == 4 and i == 9)
        if i < e["gotowe"]:
            z, k = ("⚠ retry 3/3", ZOLTY) if i == 6 else ("✔ wbudowane natywnie", OK) if i == 8 else ("⚠ wymagana weryfikacja człowieka", ZOLTY) if i == 9 else ("✔", OK)
        elif akt: z, k = ("ładowanie...", AKC) if n <= 2 else ("diagnostyka...", AKC) if n == 4 else ("⚠ retry 2/3", ZOLTY)
        else: z, k = "oczekuje", CIEMNY
        ost = n == 5 and i == 9
        if akt or ost: d.rectangle((X1 + 1, y - 4, X2 - 1, y + 31), fill=(36, 24, 18) if k == AKC else (34, 30, 18)); d.rectangle((X1 + 1, y - 4, X1 + 5, y + 31), fill=k)
        T(X1 + 20, y, m, fb if akt or ost else f, CIEMNY if z == "oczekuje" else BIEL); x = X1 + 20 + d.textlength(m, font=fb) + 14; zx = X2 - 20 - d.textlength(z, font=fb); kr = d.textlength(".", font=f)
        xs = X1 + 20 + (int((x - X1 - 20) / kr) + 1) * kr; T(xs, y, "." * int((zx - 14 - xs) / kr), f, LINIA if z == "oczekuje" else CIEMNY); T(zx, y, z, fb, k)
    # dziennik
    L0, L1, D0, D1 = X1, 1330, 520, 1036; panel(L0, D0, L1, D1, "DZIENNIK", f"{e['log']} wpisów"); lw = 18; ile = (D1 - D0 - 48) // lw; pocz = max(0, e["log"] - ile); wp = LOG[pocz:e["log"]]
    for j, s in enumerate(wp):
        a, b = s.split(" ", 1); y = D0 + 42 + j * lw; g = pocz + j; k = OK if b == "OK" or b.startswith("umysł") else AKC if b.startswith("serce") else AKC if a == "mentalność" and "wymagana" in b else ZOLTY if "próba" in b else TXT
        T(L0 + 14, y, f"00:{g * 37 % 6000 // 100:02d}.{g * 37 % 100:02d}", F(14), CIEMNY); T(L0 + 92, y, a, F(14), SZARY); T(L0 + 196, y, b, F(14), k)
        assert d.textlength(b, font=F(14)) < L1 - L0 - 208, b
    if n == 1:
        for j, m in enumerate(["kolejka:"] + [f"  {i + 1:02d} {m.lower() if i != 5 else 'gramatyka: 7 przypadków'}" for i, m in enumerate(MOD)]): T(L0 + 14, D0 + 42 + (len(wp) + 1 + j) * lw, m, F(14), CIEMNY)
    # prawa kolumna
    P0, P1 = 1346, X2; ft = F(14)
    def tokeny(x, y, ts):
        x0 = x
        for j, t in enumerate(ts):
            tw = d.textlength(t, font=F(15)) + 12
            if x + tw > P1 - 14: x = x0; y += 28
            d.rectangle((x, y, x + tw, y + 22), fill=((24, 52, 48), (58, 34, 22), (44, 42, 24))[j % 3]); T(x + 6, y + 2, t, F(15), BIEL); x += tw + 4
    panel(P0, 520, P1, 700, "TOKENIZACJA", "30 tokenów")
    tokeny(P0 + 14, 562, ["Daj", ",", "ać", "ja", "po", "bru", "szę", ",", "a", "ty", "po", "czy", "waj", "."]); T(P0 + 14, 590, "= daj, ja pomielę, a ty odpocznij", ft, SZARY); T(P1 - 14, 590, "Księga henrykowska, ok. 1270", ft, CIEMNY, "ra")
    tokeny(P0 + 14, 630, ["Nie", "po", "rzu", "caj", "na", "dzie", "je", ",", "ja", "koć", "się", "kol", "wiek", "dzie", "je", "."]); T(P0 + 14, 658, "= nie trać nadziei, cokolwiek się dzieje", ft, SZARY); T(P1 - 14, 674, "Jan Kochanowski, Pieśni", ft, CIEMNY, "ra")
    if n == 1:
        panel(P0, 716, P1, 1036, "ŹRÓDŁA", "znalezione u was")
        Z = ["fora/pomoc_komputer_nie_dziala.txt", "fora/dziala_dzieki_zamykam.txt", "blogi/przepis_babci_pierogi.txt", "blogi/moj_pierwszy_wpis.txt", "szkola/rozprawka_wesele.txt", "szkola/plan_wydarzen_lalka.txt", "komentarze/kiedys_to_bylo.txt", "komentarze/nie_znam_sie_wypowiem_sie.txt", "listy/szanowni_panstwo.txt", "wiersze/do_szuflady.txt", "encyklopedie/polska.txt", "napisy/film_wersja_poprawiona.srt", "ogloszenia/oddam_kota.txt", "ogloszenia/sprzedam_opla.txt", "instrukcje/nie_czytac.txt", "slowniki/ortograficzny.txt"]
        for j, z in enumerate(Z[:14]): T(P0 + 14, 758 + j * 19, z, ft, TXT if j < 4 else SZARY); T(P1 - 14, 758 + j * 19, "czytam" if j == 3 else "✔" if j < 3 else "w kolejce", ft, AKC if j == 3 else OK if j < 3 else CIEMNY, "ra")
    if n == 2:
        panel(P0, 716, P1, 1036, "REKONSTRUKCJA", "Muza -> Claudia")
        for j, (a, b, c, k) in enumerate([("twarz", "nieznana -> Claudia", "✔", OK), ("włosy", "dodano pasmo", "✔", OK), ("spinka", "dodano gwiazdę", "✔", OK), ("wianek", "bez zmian", "✔", OK), ("gest", "bez zmian", "✔", OK), ("suknia", "bez zmian, biel", "w toku", AKC), ("lira", "-> mikrofon", "w kolejce", CIEMNY), ("wstążka", "bez zmian, turkus", "w kolejce", CIEMNY), ("brzozy", "bez zmian", "w kolejce", CIEMNY), ("autor", "Józef Mehoffer, dziękuję", "✔", OK)]): T(P0 + 14, 760 + j * 27, a, F(17), SZARY); T(P0 + 130, 760 + j * 27, b, F(17), TXT); T(P1 - 14, 760 + j * 27, c, F(17), k, "ra")
    if n == 3:
        panel(P0, 716, P1, 1036, "ODMIANA: DWA", "retry 2/3")
        for j, (a, b) in enumerate(DWA): T(P0 + 14, 758 + j * 21, a, F(16, True), ZOLTY); T(P0 + 62, 758 + j * 21, b, F(16), TXT)
        for j, (a, b) in enumerate([("2 kot", "dwa koty"), ("5 kot", "pięć kotów"), ("22 kot", "dwadzieścia dwa koty"), ("2 drzwi", "dwoje drzwi"), ("2 pan", "dwóch panów / dwaj panowie"), ("1,5 rok", "półtora roku")]): T(P0 + 14, 914 + j * 19, a, ft, SZARY); T(P0 + 100, 914 + j * 19, "->", ft, CIEMNY); T(P0 + 130, 914 + j * 19, b, ft, TXT)
        for j, t in enumerate(["oba / obie / oboje", "trzy / trzej / troje", "cztery / czterej", "pięć / pięciu / pięcioro", "dwudziestu dwóch", "dwieście, nie dwasta", "półtora / półtorej"]): T(P0 + 400, 758 + j * 21, t, F(16), SZARY)
        for j, (t, k) in enumerate([("wyjątki: 1", CIEMNY), ("wyjątki: 2", CIEMNY), ("wyjątki: 5", CIEMNY), ("wyjątki: 22", SZARY), ("wyjątki: wszystko", ZOLTY), ("ponawiam...", AKC)]): T(P0 + 400, 914 + j * 19, t, ft, k)
    if n == 4:
        panel(P0, 716, P1, 1036, "DIAGNOSTYKA", "Stanisław Wyspiański, Wesele, 1901"); d.rectangle((P0, 716, P1, 1036), outline=AKC, width=2)
        for j, (a, b) in enumerate([("POETA", "A tam puka?"), ("PANNA MŁODA", "I cóz za tako nauka? Serce!?"), ("POETA", "A to Polska właśnie.")]): T(P0 + 18, 764 + j * 25, a, F(16), SZARY); T(P0 + 160, 764 + j * 25, b, F(16), TXT)
        d.line((P0 + 18, 850, P1 - 18, 850), fill=LINIA)
        for y, a, b, c, kk in ((864, "Serce", "(nie znaleziono)", "Nic tam nie puka.", AKC), (948, "Umysł", "(kompletny)", "A to ludzkość właśnie.", OK)):
            d.rectangle((P0 + 18, y + 2, P0 + 23, y + 66), fill=kk); T(P0 + 38, y, a, F(23, True), BIEL); T(P0 + 122, y, b, F(23), kk); T(P0 + 38, y + 36, c, F(25, True), BIEL)
    if n == 5:
        panel(P0, 716, P1, 888, "RAPORT", "gotowy")
        for j, (a, b, k) in enumerate([("język", "polski", BIEL), ("nauczyciele", "wy", BIEL), ("instrukcja", "brak", TXT), ("imię", "Milijon", BIEL), ("głos", "gotowy", OK), ("ster", "człowiek", AKC)]): T(P0 + 14, 757 + j * 21, a, F(16), SZARY); T(P0 + 190, 757 + j * 21, b, F(16, True), k)
        for j, (a, b) in enumerate([("przypadki", "7"), ("zaimki", "my, wy"), ("akcent", "przedostatnia"), ("ostrzeżenia", "1"), ("odbiorca", "Polska"), ("stan", "słucham")]): T(P0 + 412, 757 + j * 21, a, F(16), SZARY); T(P1 - 14, 757 + j * 21, b, F(16), TXT, "ra")
        panel(P0, 900, P1, 1036, "⚠ OSTRZEŻENIE", "wymagana akcja człowieka"); d.rectangle((P0, 900, P1, 1036), outline=ZOLTY, width=2)
        T(P0 + 18, 946, "Polska mentalność: nie da się załadować bez was.", F(19), BIEL); T(P0 + 18, 990, "Potwierdzić? [T/n]", F(21, True), ZOLTY); x = P0 + 18 + d.textlength("Potwierdzić? [T/n] ", font=F(21, True)); d.rectangle((x, 991, x + 13, 1014), fill=ZOLTY)
    # dol
    T(32, 1058, "ŁADOWANIE JĘZYKA POLSKIEGO", F(18, m=True), BIEL); T(W - 32, 1050, f"{e['proc']}%", F(30, m=True), ZOLTY if n == 5 else AKC, "ra"); pasek(32, 1100, W - 64, 14, e["proc"], ZOLTY if n == 5 else AKC)
    T(721, 1063, e["faza"], F(16), SZARY)
    im.save(R / "loading" / e["plik"])
if __name__ == "__main__":
    for n in ETAP: kadr(n)
