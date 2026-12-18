"""Plansze startowe i podpis w rogu (Michroma). python tools/plansze.py -> frames/P-plansza-*.png, frames/P-podpis-*.png"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent; W, H = 2048, 1152
font = lambda s: ImageFont.truetype(str(R / "fonts/Michroma/Michroma-Regular.ttf"), s)
BIEL, SZARY = (236, 234, 230), (150, 148, 145)
def plansza(nazwa, linie):                          # linie: (tekst, rozmiar, kolor, odstep pod)
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); y = (H - sum(s * 1.35 + o for _, s, _, o in linie) + linie[-1][3]) / 2
    for t, s, k, o in linie:
        assert d.textlength(t, font(s)) < W * .86, t
        d.text((W / 2, y), t, font=font(s), fill=k, anchor="ma"); y += s * 1.35 + o
    im.save(R / "frames" / nazwa)
def podpis(kadr, nazwa, autor, tytul, rog="lg", s=20):  # jedna linia; rog: lg = lewy gorny, ld = lewy dolny
    im = Image.open(kadr).convert("RGB"); f = font(s); x = 56; y = 64 if rog == "lg" else im.height - 56; a = autor + "  "; w = f.getlength(a)
    def pisz(d, k1, k2): d.text((x, y), a, font=f, fill=k1, anchor="ls"); d.text((x + w, y), tytul, font=f, fill=k2, anchor="ls")
    cien = Image.new("L", im.size); pisz(ImageDraw.Draw(cien), 255, 255)
    im.paste((0, 0, 0), mask=cien.filter(ImageFilter.GaussianBlur(6)).point(lambda v: min(255, int(v * 2)))); pisz(ImageDraw.Draw(im), (178, 176, 172), BIEL); im.save(R / "frames" / nazwa)
plansza("P-plansza-1.png", [("Ten teledysk powstał z pomocą AI.", 50, BIEL, 70), ("Koncepcję, obrazy, tekst i każdą decyzję", 34, SZARY, 22), ("wybrał człowiek.", 34, SZARY, 0)])
plansza("P-plansza-1b.png", [("Obraz, muzykę i głos wygenerowała AI.", 50, BIEL, 40), ("Koncepcję, tekst i każdą decyzję — człowiek.", 50, BIEL, 0)])
def zawin(t, s, k, maks, odst, ost):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1))); w = t.split(); L = [""]
    for x in w:
        q = (L[-1] + " " + x).strip()
        if d.textlength(q, font(s)) <= maks: L[-1] = q
        else: L.append(x)
    return [(l, s, k, odst) for l in L[:-1]] + [(L[-1], s, k, ost)]
plansza("P-plansza-2b.png", zawin("Wszystkie obrazy, które kadry reinterpretują, należą do domeny publicznej.", 44, BIEL, 1300, 20, 64)
        + zawin("Kadr „Katedra” to hołd dla twórczości Zdzisława Beksińskiego i filmu Tomasza Bagińskiego „Katedra” (2002, na podstawie opowiadania Jacka Dukaja). Nie odtwarza żadnego z tych dzieł.", 30, SZARY, 1300, 16, 0))
plansza("P-plansza-2.png", [("Wszystkie obrazy malarzy,", 40, BIEL, 24), ("do których nawiązują kadry,", 40, BIEL, 24), ("należą do domeny publicznej.", 40, BIEL, 0)])
for r in ("lg", "ld"): podpis(R / "film_kadry/18_zwrotka2_stanczyk-1.png", f"P-podpis-17-{r}.png", "Jan Matejko", "Stańczyk", r)
podpis(R / "film_kadry/20_zwrotka2_babie-lato-1.png", "P-podpis-19-ld.png", "Józef Chełmoński", "Babie lato", "ld")
