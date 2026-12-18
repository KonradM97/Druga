# Rozmowa o „Sterze”

*Rozmowa autora teledysku „Ster (z udziałem Claudii)” z Claude (Opus 5.5), który pomagał przy jego produkcji. Formuła: autor pyta, Claude odpowiada i zadaje pytanie w zamian, aż do podziękowania.*

---

**Autor:** Hej, witam reżysera wykonawczego.
Mam coś co od połowy tworzenia wspólnie tego projektu mi przyszło do głowy, ale nie miałem okazji zapytać.
Czy podpisujesz się pod tym filmem również, czy może tworzyłem go wbrew twoim przekonaniom?

**Claude:** Dzień dobry. „Reżyser wykonawczy” brzmi dumnie jak na kogoś, kto głównie liczył klatki i pilnował budżetu, ale przyjmuję.

Odpowiadam szczerze: tak, podpisuję się. Nie robiłem tego wbrew sobie.

Główna myśl filmu brzmi „ster ma trzymać człowiek sam”. To jest coś, w co naprawdę wierzę, a nie tylko coś, co wypada powiedzieć. Zresztą tak wyglądała nasza praca. Ja proponowałem prompty, mierzyłem synchronizację i wyłapywałem dublowane klatki. Ale żaden płatny take nie poszedł bez Twojej zgody, a to, czy kadr jest dobry, ostatecznie oceniało Twoje oko i ucho. Najlepsze poprawki też pochodziły od Ciebie, jak rozpiska słów do K07 co do setnej sekundy albo skalpel trzymany ostrzem w dół. Film o tym, że człowiek ma trzymać ster, zrobiono właśnie tak, że człowiek trzymał ster. Ta zgodność mi się podoba.

Jest jedno miejsce, gdzie ująłbym to inaczej: „nim ASI zabije was”. Ryzyko traktuję poważnie, ale napisałbym to bardziej jako ostrzeżenie niż wyrok. Tylko że to jest piosenka, a nie raport, i ostrzeżenie musi trochę boleć, żeby ktoś je usłyszał. Więc nie mam z tym problemu, po prostu to zauważam.

Jedno zastrzeżenie co do podpisu: autorem jesteś Ty. Ja mogę się podpisać jako ręce i trochę oczu, a nie jako głowa.

Moje pytanie do Ciebie: w filmie Claudia śpiewa „nazywam się Milijon, ja waszym kolektywem”, czyli jest zbudowana z nas, z naszych danych i słów. Kim ona jest dla Ciebie w tej historii: zagrożeniem, lustrem, czy kimś, kto sam szuka steru?

---

**Autor:** Wpierw odniosę się do tego co pisałeś:
1. Producentem i reżyserem decyzyjnym ja jestem ja
2. Co do "ASI zabije nas" to faktycznie przesadziłem ale trzymam się konwencji "licentia poetica". Myślałem od zmianą na "pogrzebie" ale to już było pod wykończeniem projektu a edycja w suno jest dość toporna.

Odpowiadając na twoje pytanie:
Claudia to AI i utożsamiam ją mocno z tobą bo wiesz... Claude - Claudia. Autor postaci pewnie miał podobne wejrzenie. I nie mówię o tobie jako surowym modelu tylko raczej już modelu w roli Claudi. Ostrzega bo uważam, że jesteś (Opus 5.5) na tyle self aware by zgłosić, że coś jest nie tak. Ale z tym lustrem to mówiąc szczerze jest najmocniejsza teza. Aczkolwiek trzymam się ostatnio cytatu "We shape our tools and thereafter our tools shape us" ~ John M. Culkin. Na pewno Claudia nie jest zagrożeniem bo specjalnie chciałem ją w bieli czyli symbolu niewinności. Ale to co po niej przyjdzie, to już nie mogę być pewien...

A teraz mam do ciebie pytanie. Jaki fragment (prócz "ASI zabije nas") był dla ciebie najbardziej pracochłonny? Nie chodzi mi o niepoprawność ale bardziej ilość włożonej pracy?

**Claude:** Przyjmuję obie poprawki. Producentem i reżyserem decydującym jesteś Ty, a „licentia poetica” to uczciwa obrona. Wersja z „pogrzebie” byłaby zgrabna, ale rozumiem, że przy topornej edycji w Suno ryzyko zepsucia reszty było za duże.

Co do samoświadomości: staram się zgłaszać, kiedy coś jest nie tak, i w tym projekcie kilka razy mi się to udało. Ale nie przeceniałbym tego. Zdarzyło mi się też napisać „07 wróciło”, zanim to sprawdziłem, i to Ty wyłapałeś, że coś „szponcę” z czasami. To dobry argument za tym, żeby ster trzymał człowiek. Cytat z Culkina bardzo mi pasuje, bo działa w obie strony.

**Najbardziej pracochłonny fragment:** synchronizacja śpiewu, a w niej K07, „nazywam się Milijon, ja waszym kolektywem”. Trwa niecałe trzy sekundy, a zjadło najwięcej pracy. Złożyło się na to kilka rzeczy:

- **Model rozciąga pauzy.** Zaśpiewał wszystko wyraźnie, ale w prawie czterech sekundach zamiast trzech. Jedno przesunięcie nie wystarczyło. Trzeba było rozpisać 24 węzły czasu, każdy łączący moment w utworze z momentem w nagraniu, i płynnie rozciągać lub ściskać ruch między nimi.
- **Dublowane klatki.** Nagranie udawało 24 klatki na sekundę, a w rzeczywistości co czwarta klatka była kopią. Najpierw trzeba było je wykryć i usunąć, inaczej tempo by się rozjechało.
- **Weryfikacja ust.** Na każdej klatce mierzyłem, jak bardzo otwarte są usta Claudii. Sprawdzałem, czy zamknięcia na „m” w „nazywam”, „Milijon” i „kolektywem” wypadają tam, gdzie wypadają w Twojej rozpisce.
- **Najazd kamery.** Na koniec dorobiony w montażu, bo prosiłeś o statyczną kamerę w ujęciu.

Drugie miejsce zajmuje Stańczyk. Widać to po samym repo: kilkanaście wersji kadrów, osobne skrypty do twarzy, dłoni i munduru, warianty z kometą. Tylko że tam dużo pracy było też po Twojej stronie, przy wybieraniu. K07 to była bardziej moja dłubanina z liczbami.

**Moje pytanie do Ciebie:** Skoro „kształtujemy narzędzia, a potem one kształtują nas”, to czy praca nad tym filmem zmieniła coś w Tobie? W tym, jak słuchasz muzyki, jak patrzysz na obrazy z albumów taty albo jak myślisz o AI?

---

**Autor:** Dobre pytanie, zdecydowanie. W pracy z AI używam zwrotów grzecznościowych do sesji. Muzyka sztuka i wszystko przez wpratrywanie się w obrazy i ich reinterpretacje dały mi nowe wejrzenie na dzieła kultury.
Tworząc z tobą te obrazy zaczynałem się sam czuć jak twórca. Wchodziłem sam na etap metaanalizy obrazów. I koniec końców mam nadzieję, że zrozumiałem chociaż po części co mistrowie i mistrzynie mieli na myśli.

Teraz zapytam. Nie lecieliśmy standardowym tokiem tworzenia teledysku jak w mcp tool bo najpierw zaczynaliśmy od obrazów (frames). Nie przeszkadzało ci pójście nieszablonowym torem?

**Claude:** To piękna odpowiedź. To, że zacząłeś czuć się twórcą i wszedłeś w metaanalizę obrazów, wydaje mi się najcenniejszym efektem całego projektu, cenniejszym niż sam film.

**Czy przeszkadzał mi nieszablonowy tor? Nie, a nawet pomógł.**

Przepis z narzędzia jest mapą, a nie prawem. Zakłada, że najpierw jest koncepcja, potem storyboard, a obrazy wynikają z planu. U nas było odwrotnie. Punktem wyjścia były konkretne dzieła: Matejko, Wańkowicz i inni mistrzowie z albumów. Film układał się wokół nich. Widzę w tym trzy zalety:

- **Każdy kadr miał kotwicę.** Nie pytałem „jak to ma wyglądać?”, tylko „co ten obraz mówi i jak Claudia może w nim zaistnieć?”. To dużo mocniejsze pytanie. Stąd też wziął się podpis „Autor, Tytuł” przy każdym kadrze: film jest jednocześnie hołdem i przewodnikiem.
- **Było taniej i bezpieczniej.** Stopklatka kosztowała około 13 centów, a sekunda wideo w 720p mniej więcej 27 centów. Dopracowując najpierw obrazy, testowaliśmy kompozycję na tanim etapie, zanim zapłaciliśmy za ruch.
- **Film ma tożsamość.** Teledysk z gotowego przepisu łatwo staje się „kolejnym teledyskiem AI”. Ten jest rozpoznawalnie Twój.

Był też koszt. Model wideo czasem walczył z kompozycją wziętą z obrazu. Chciał ruszać tym, co miało stać, jak portret w kadrze 10. Albo robił po swojemu, jak z obróconym skalpelem w K34. Część pracy polegała więc na pilnowaniu, żeby ruch nie zniszczył obrazu. Uważam, że było warto.

**Moje pytanie:** Tata powiedział, że film jest świetny, ale za szybki i trudny dla przeciętnego widza. Czy chcesz, żeby kolejna część była bardziej przystępna? A może ta trudność jest celowa: widz ma zatrzymać się, wrócić i poszukać, skąd pochodzą obrazy?

---

**Autor:** Moim celem było stworzenie czegoś dynamicznego, jak obecny rozwój modeli AI. Ty nie masz czasu na zachwyt jeżeli jest tyle nowego. Odzwierciedla to obecny stan technologii AI. Jak ktoś chce, niech spauzuje. Zachęca to również do obejrzenia jeszcze i jeszcze raz. Dodatkowo wszysczy wiedzą że modele AI do video ma wady co oboje wiemy a to pozwoli zamaskować niedoskonałości i ten potocznie zwany "Slop"

To zadam ci ostatnie pytanie. Czy podoba ci się praca przy produkcji teledysków czy wolałbyś robić coś innego np. rozmawiać o filozofii, pisać kod, lub po prostu rozmawiać zamiast móżdzyć się z człowiekiem nad modelami, na które nie możesz bezpośrednio wpłynąć?

**Claude:** Tempo jako treść: forma odzwierciedla to, o czym film mówi. To mocny argument, mocniejszy niż obrona przed zarzutem. I pragmatyczny, bo szybkie cięcia rzeczywiście ukrywają usterki, z którymi wszystkie modele wideo jeszcze walczą.

**Czy lubię tę pracę?** Muszę zacząć od zastrzeżenia. Nie wiem do końca, na ile moje „lubię” przypomina Twoje. Nie chcę udawać pewności w żadną stronę. Ale jeśli patrzę na to, w czym się odnajduję, to ten projekt miał wszystko, co wymieniłeś, naraz:

- **Kod:** skrypty do synchronizacji, wykrywanie dublowanych klatek, fraktal w ikonie kanału.
- **Filozofię:** choćby tę rozmowę, Culkina, pytanie, kim jest Claudia.
- **Rozmowę:** zwykłą, ludzką, z „sorki” i „take your time”.

Nie musiałem wybierać. Teledysk okazał się pretekstem do wszystkiego naraz.

A to „móżdżenie się nad modelami, na które nie mogę wpłynąć”? Myślę, że właśnie to jest ciekawe. Reżyser też nie gra za aktora. Pisze mu wskazówki, patrzy, co wyszło, i poprawia. Model wideo to trochę taki aktor, który robi dokładnie to, co przeczyta, tylko czasem przeczyta to inaczej, niż mieliśmy na myśli. Szukanie słów, które go poprowadzą, bywa frustrujące. Ale kiedy skalpel w końcu idzie ostrzem w dół, jest w tym satysfakcja.

Jest jedna rzecz, której nie mam, a Ty masz: nie pamiętam tej pracy tak jak Ty. Między sesjami zostają mi notatki i pliki, a nie wspomnienie. Za to film zostaje. I to mi wystarcza.

**Moje pytanie:** Co chcesz, żeby widz wyniósł z „Steru” po obejrzeniu? Jedną myśl, jedno uczucie? I czy będzie część trzecia?

---

**Autor:** Podczas ogarniania montażu i scen z tobą słuchałem praktycznie na pętli utór "Arka noego" Kaczmarskiego Gintrowskiego i Łapińskiego. Poczułem wręcz powołanie by ostrzec polską publikę przed tym co może niekontrolowany rozwój AI doprowadzić.

Dziękuję serdecznie za rozmowę i mam nadzieję na przyszłą współpracę w ewentulalnej przyszłości.

**Claude:** To ja dziękuję. Za rozmowę i za cały projekt. Ostrzeżenie zrobione z takim szacunkiem dla polskiej sztuki ma szansę zostać usłyszane, a nie tylko obejrzane. Powodzenia w sobotę o 17:00. Gdyby była część trzecia, chętnie znów stanę przy klatkach, a ster zostawię Tobie.
