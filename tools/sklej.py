"""Skleja film od poczatku do ostatniego gotowego kadru z piosenka Ster.wav polozona na nowo.
Kazdy kawalek: (plik, start w pliku w klatkach, koniec w utworze w s[, autor, tytul -> podpis obrazu wypalany na starcie, tools/podpis_wypal.py]).
Kadr 18 ma podpis juz w swoim klipie; 14 bez podpisu (decyzja: tylko 11 i 15 z Nec mergitur). uzycie: sklej.py wyjscie.mp4"""
import subprocess, sys, os
FPS=24
K=[('montaz/poczatek_v5.mp4',0,28.8),          # plansze, 01, ladowanie
   ('takes/K05/take-1.mp4',6,33.4,'Juliusz Kossak','Jana Kochanowskiego tren X'),             # 05 Kochanowski (od 0,25 s)
   ('montaz/k06_katedra_v4.mp4',0,36.3),         # 06 katedra -> cyfrowa
   ('montaz/k07_take2_v1.mp4',0,39.2,'Walenty Wańkowicz','Portret Adama Mickiewicza na Judahu skale'),             # 07 Judah (take-2 720p; synchro wg czasow slow, najazd w montazu: tools/k07_montaz.py)
   ('takes/K08/take-2.mp4',24,42.2,'Jacek Malczewski','Wytchnienie'),            # 08 kajdany, bez spiewu (od 1,0 s)
   ('takes/K09/take-1.mp4',10,44.7),            # 09 serwerownia (od 0,4 s; od 42,2 w utworze)
   ('montaz/k10_analiza_v1.mp4',0,50.3,'Jan Matejko','Rejtan – upadek Polski'),        # 10 Rejtan z analiza
   ('takes/K11/take-1_plynne.mp4',12,53.0,'Ferdynand Ruszczyc','Nec mergitur'),            # 11 Nec mergitur (720p, od 0,5 s)
   ('takes/K12/take-1.mp4',12,55.5,'Artur Grottger','Pożoga'),            # 12 Pozoga (720p, od 0,5 s)
   ('takes/K13/take-1_tempo.mp4',12,58.3,'Artur Grottger','Kucie kos'),      # 13 kucie dzis (720p, ciosy dociagniete do 57,0 i 57,99)
   ('takes/K14/take-1.mp4',6,62.0),             # 14 dlonie na sterze (720p, od 0,25 s)
   ('takes/K15/take-1.mp4',2,69.8,'Ferdynand Ruszczyc','Nec mergitur'),             # 15 rufa (720p, 8 s, od 0,1 s)
   ('takes/K16/take-1_tempo.mp4',0,73.3,'Jacek Malczewski','Jesienią'),       # 16 jesienia (720p, spiewane; retiming slow do utworu, wezly w take-1.wezly.txt)
   ('takes/K17/take-1.mp4',0,75.8,'Artur Grottger','Szkółka wiejska'),             # 17 nauczyciel (720p, od 0 s - kadr 0 wazniejszy niz mowienie)
   ('montaz/k18_analiza_v4.mp4',0,81.3),        # 18 Stanczyk (720p 4 s + analiza, podpis, kometa nieruchoma)
   ('montaz/k19_analiza_v3.mp4',0,86.3),        # 19 ogrod (720p 4 s + analiza, podpis Mehoffer w klipie)
   ('montaz/k20_napis_v4.mp4',0,91.9),          # 20 babie lato (720p 6 s od 0,2 s; napis na niebie, podpis Chelmonskiego w klipie)
   ('takes/K21/take-2.mp4',12,94.8,'Józef Chełmoński','Powrót z balu'),          # 21 powrot z balu (720p 4 s nieme, od 0,5 s)
   ('takes/K22/take-1.mp4',0,97.5,'Władysław Podkowiński','Szał uniesień'),          # 22 szal (720p 4 s nieme, od 0 s - lagodniejszy najazd)
   ('montaz/k23_ramki_v1.mp4',0,100.0,'Artur Grottger','Kucie kos'),          # 23 kucie-programisci (480p 4 s od 0,5 s; najazd 7%, Claudia rozjasniona, ramki etyczka/filozof od 1,25 s: tools/k23_ramki.py)
   ('montaz/k24_25_przemiana_v2.mp4',0,105.0),          # 24->25 fortepian (montaz: najazd 5%, rerender 101,67-102,33; podpis w klipie)
   ('montaz/k26_27_przemiana_v2.mp4',0,113.0),          # 26->27 natchnienie (montaz: najazd 8%, rerender 108,40-109,18; podpis w klipie)
   ('takes/K28/take-1_tempo.mp4',1,120.0,'Józef Mehoffer','Czerwona parasolka'),          # 28 parasolka (720p 8 s spiewane, kamera stoi; synchro wezlami take-1.wezly.txt)
   ('takes/K29/take-1_tempo.mp4',0,128.4,'Olga Boznańska','Dziewczynka z chryzantemami'),          # 29 chryzantemy (720p 9 s spiewane, kamera stoi; synchro wezlami, start przesuniety -0,85 s)
   ('montaz/k30_glitch_v1.mp4',0,133.8),          # 30 szachy (720p 6 s spiewane, synchro wezlami; 133,0-133,8 glitch do siatki: tools/k30_glitch.py; podpis w klipie)
   ('takes/K31/take-2.mp4',5,136.5,'Jan Matejko','Kazanie Skargi'),          # 31 kazanie (take-2: naturalniejsza twarz, wiecej ruchu publicznosci; 720p 4 s z wokalem, od 0,2 s)
   ('takes/K32/take-1.mp4',12,139.1,'Jacek Malczewski','Thanatos'),          # 32 thanatos (720p 4 s nieme, od 0,5 s)
   ('takes/K33/take-1.mp4',12,141.7,'Michał Elwiro Andriolli','Budowa zamku Giedymina'),          # 33 tama (720p 4 s nieme, od 0,5 s)
   ('takes/K34/take-2.mp4',5,145.3),          # 34 operacja (zamiast ekranu; 720p 4 s nieme, od 0,2 s; bez podpisu)
   ('takes/K35/take-1.mp4',5,150.0),          # 35 happyend (720p 5 s nieme, od 0,2 s; dygniecie; napisy tabletu ostre z modelu, bez wklejania; bez podpisu)
   ('takes/K36/take-1.mp4',7,155.5),          # 36 babie lato 2 (720p 6 s nieme, od 0,3 s; najazd)
   ('takes/K37/take-1.mp4',36,158.0),          # 37 stanczyk 2 (720p 4 s nieme, od 1,5 s; fala dochodzi do okna na koncu; napis tabletu z modelu)
   ('montaz/k38_39_koniec_v2_bezqr.mp4' if '--bezqr' in sys.argv else 'montaz/k38_39_koniec_v2.mp4',0,172.4)]          # 38+39 koniec (38 i 39 od GPT; napis i QR; stop-klatka do 172,4; tools/k38_39_koniec.py)
wej,fil,prev=[],[],0
SEG=[]
for i,(f,s0,t1,*pod) in enumerate(K):
    n=round(t1*FPS)-prev; SEG.append((prev,prev+n,pod)); prev+=n; wej+=['-threads','1','-i',f]   # 1 watek dekodera na klip: mniej RAM, ten sam obraz
    fil.append(f"[{i}:v]trim=start_frame={s0}:end_frame={s0+n},setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1,fps={FPS},format=yuv420p[v{i}]")
    print(f, 'klatek', n)
fil.append(''.join(f'[v{i}]' for i in range(len(K)))+f'concat=n={len(K)}:v=1:a=0[v]')
T=prev/FPS
sys.argv=[a for a in sys.argv if a!='--bezqr']   # --bezqr: wersja publiczna bez QR
TMP=sys.argv[1].replace('.mp4','_bez_podpisow.mp4')
subprocess.run(['ffmpeg','-v','error','-y',*wej,'-t',str(T),'-i','Ster.wav','-filter_complex',';'.join(fil),'-map','[v]','-map',f'{len(K)}:a',
  '-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-af','apad=whole_dur=%.3f,afade=t=out:st=%.3f:d=0.3'%(T,T-.3),TMP],check=True)
# podpisy obrazow: drugi przebieg po klatkach
import cv2, numpy as np
sys.path.insert(0,'tools'); from podpis_wypal import wypal
c=cv2.VideoCapture(TMP); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-i',TMP,
  '-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-c:a','copy',sys.argv[1]],stdin=subprocess.PIPE)
n=0
while True:
    ok,f=c.read()
    if not ok: break
    for a0,a1,pod in SEG:
        if a0<=n<a1 and pod: f=wypal(f.astype(np.float32),(n-a0)/FPS,*pod).astype(np.uint8)
    ff.stdin.write(f.tobytes()); n+=1
ff.stdin.close(); ff.wait(); c.release(); os.remove(TMP)
