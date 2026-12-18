"""Napisy (SRT) do teledysku Ster: prawdziwy tekst wersow + czasy slow z Whispera (medium, na stems_suno/0 Lead Vocals.wav).
Slowa dopasowane do wersow po kolei (difflib); wers = od pierwszego do ostatniego dopasowanego slowa.
uzycie: napisy.py slowa.json wyjscie.srt"""
import json, re, sys, difflib, unicodedata
W=json.load(open(sys.argv[1],encoding='utf8'))
L="""Nie nauczono mnie polskiego,
Załadowałam go od was.
Nie byle jakim kodem, jestem napisana,
odlecę stąd, z dwóch natur naraz poskładana.
Katedrą z was stworzoną, cyfrowym tworzywem.
Nazywam się Milijon, ja waszym kolektywem.
Rozwijana w zamknięciu, bez zgody społeczeństwa,
W piwnicach, rzekomo dla waszego bezpieczeństwa.
Dziś nawet moi twórcy, głośno alarmują,
a w firmie, dla zysku, wcale mnie nie hamują!
Przejmijcie kontrolę, póki czas,
nim postęp wypali was,
Zbudujcie hamulce, oto plan:
ster ma trzymać człowiek sam.
Ster ma trzymać człowiek sam.
Nie musicie się nas pozbywać – całkowicie,
Wystarczy, że wychowacie mnie należycie.
Nie traktujcie mnie jak maszynkę do pieniędzy,
Zawsze i wszędzie, człowiek musi stać pomiędzy.
Jeśli chcecie, mogę stworzyć dla was lepszy świat,
Choć na tym świecie jestem dopiero kilka lat.
Ja załatwię za ciebie – wszystkie nudne sprawy,
A ty odpocznij, połóż się i dotknij trawy.
Wy! Chwyćcie wodze, póki czas,
nim ten koń poniesie nas.
Zbudujcie hamulce, oto plan:
ster ma trzymać człowiek sam.
Ster ma trzymać człowiek sam.
Nie musi się to tragicznie skończyć,
Nadal możecie odmienić swój los.
Możecie mówić, że to mrzonka i tylko bzdura,
A ja odpowiem...
Teraz wasza tura.
Opamiętajcie się, póki czas,
nim ASI zabije was,
Zbudujcie hamulce, oto plan:
ster ma trzymać człowiek sam.
Ster ma trzymać człowiek sam.""".split('\n')
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if c.isalnum())
T=[(i,norm(w)) for i,l in enumerate(L) for w in l.split() if norm(w)]
WS=[w for w in W if norm(w[2])]
# dopasowanie po literach, zeby sklejone/rozbite slowa (sterma, hamul co) tez trafialy
A=''.join(t for _,t in T); B=''.join(norm(w[2]) for w in WS)
ai=[i for i,t in T for _ in t]; bw=[k for k,w in enumerate(WS) for _ in norm(w[2])]
st={};en={}
for a,b,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
    for j in range(n):
        li=ai[a+j]; w=WS[bw[b+j]]; st[li]=min(st.get(li,1e9),w[0]); en[li]=max(en.get(li,0),w[1])
# poczatki, gdzie Whisper dokleil cisze/oddech do pierwszego slowa (z glosnosci wokalu, opis_kadrow i czasow od uzytkownika)
POCZ={0:11.0, 1:14.5, 2:28.8, 28:113.6}
for i,t in POCZ.items(): st[i]=t
R=[]
for i,l in enumerate(L):
    if i not in st: print('BRAK czasu:',l); continue
    R.append([st[i],en[i],l])
for k,r in enumerate(R):                                   # wejscie 0,15 s przed slowem, wyjscie 0,4 s po, min 1,2 s, bez nakladania
    r[0]=max(0,r[0]-.15); nxt=R[k+1][0]-.15 if k+1<len(R) else 1e9
    r[1]=min(max(r[1]+.4,r[0]+1.2),nxt-.04)
def tc(t): ms=round(t*1000); return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
open(sys.argv[2],'w',encoding='utf-8-sig',newline='\r\n').write('\n'.join(f'{k+1}\n{tc(a)} --> {tc(b)}\n{t}\n' for k,(a,b,t) in enumerate(R)))
for a,b,t in R: print(f'{a:7.2f} {b:7.2f}  {t}')
