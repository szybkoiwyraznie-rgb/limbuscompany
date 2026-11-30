# -*- coding: utf-8 -*-
# fala4 parts_68: Announcer 6581-6676 (tl_input_68; Walpu10_90008 6581-6583,
# WarpAnnouncer_38 6584-6613, X1P1C1_90005/6/7 6614-6616, XichunWei_36 6617-6648,
# Yesod_16 6649-6676).
# Kanon: pociąg WARP / W Corp. (wzorzec parts_48); Cleanup→Porządkowanie, Cleanup
# Agent→Agent Porządkowy, Human Resources→Departament Zasobów Ludzkich; wskaźnik
# nieregularności/agresywności, jednostka Porządkowania Typu G/R/Y/B; X1P1C1 = bożonarodzeniowa
# bebechowa mowa dzieci z przedszkola (transkreacja: Tysz/Paus/tzeż/połaczą); XichunWei —
# Wei formalny „Moja Pani”, Xichun=Hierarcha Rodziny Hongyuan (Jia Xichun EN 1:1), Daguanyuan/
# Jianghu Journeys/J&J EN 1:1, Baoyu/Outis/Rodion/Heathcliff/Sinclair/Gregor/Ishmael/
# Don Quixote/Faust/Yi Sang/Meursault EN 1:1; Yesod — pedant: Zespół Informacyjny,
# Anomalia (개체), podręcznik, cel tłumienia, Tłumienie; wielogłos „- ” per EN,
# 6613/6646/6648 = break bez „- ”.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_68.json"
LO, HI = 6581, 6676

RAW = {
"6581": "Wygrana to tylko kwestia czasu!",
"6582": "No tak, idzie gładko! Chociaż to za wcześnie na radość.",
"6583": "Nie denerwujcie się zbytnio i zróbcie to, jak ćwiczyliśmy. Na pewno tak możemy wygrać!",
"6584": "System obliczeniowy pociągu WARP uznał, że wybrana metoda Porządkowania była zadowalająca. Godna pochwały robota.",
"6585": "Potwierdzono wzorcową strategię Porządkowania. Przesyłamy do Departamentu Zasobów Ludzkich ocenę performansu rozpatrywanego Agenta.",
"6586": "Prawdopodobieństwo stłumienia przemocy powyżej 50%. Wykryto problemy u małego wycinka populacji pasażerów; system obliczeniowy pociągu WARP uznał jednak, że te punkty danych mają znaczenie trywialne. Dziękujemy za służbę.",
"6587": "Wykryto suboptymalny performans Agenta Porządkowego. Prawdopodobieństwo kontroli sytuacji wskazuje jednak wciąż wysoką szansę powodzenia. O ile to szacowanie nie jest skutkiem błędu systemu obliczeniowego, ta sytuacja zostanie Uporządkowana. Gratulacje.",
"6588": "Wykryto stan śpiączki w funkcjach życiowych niektórych Agentów Porządkowych. Prosimy podjąć właściwe środki lub ewakuować ich poza pociąg, by utrzymać regularny harmonogram Porządkowania.",
"6589": "Utrata oznak życiowych u niektórych Agentów Porządkowych. Uwaga: w kabinach serwisowych wagonów nr 2 każdego pociągu WARP znajdują się worki na ciała mieszczące zwłoki Agenta. Prosimy o aktywne korzystanie z tej usługi dla utrzymania wysokiej dokładności odzysku.",
"6590": "Wskaźnik wykrywania nieregularności zidentyfikował jednostkę Porządkowania Typu G. Oznaki życiowe Agentów rosną.",
"6591": "Wskaźnik wykrywania nieregularności zidentyfikował jednostkę Porządkowania Typu R. Agenci proszeni są o sprawdzenie stanu oraz zweryfikowanie, czy w otoczeniu nie pojawia się nieprzyjemny zapach lub dźwięk.",
"6592": "Do całego personelu Zespołu Porządkowego w pociągu: w jednym z wagonów wybuchła rebelia. Prosimy o natychmiastowe wysłanie.",
"6593": "Trwa eskalacja przemocy. Pozostały personel Zespołu Porządkowego, prosimy o zwiększenie starań, by okiełznać sytuację.",
"6594": "Prosimy o uwagę: do końca wyznaczonego okna czasowego Porządkowania pozostało niewiele czasu. Agenci proszeni są o podjęcie rozsądnych i zdecydowanych działań, by ukończyć Porządkowanie przed zejściem z pociągu.",
"6595": "Ostrzeżenie. Wybrana metoda Porządkowania może istotnie obniżyć prawdopodobieństwo Uporządkowania tej sytuacji.",
"6596": "Wskaźnik agresywności wykrył niski potencjał produktywności w metodach Porządkowania Agenta. Zalecane rozważenie alternatywnego podejścia.",
"6597": "Stan awaryjny. Prawdopodobieństwo kontroli sytuacji spadło do 6%. Wykryto dalszy spadek prawdopodobieństwa. Dane dotyczące waszej performansji zostaną przesłane do Departamentu Zasobów Ludzkich. Uwaga: przeżycie niektórych Agentów Porządkowych nie będzie gwarantowane.",
"6598": "Współczynnik powodzenia misji Agenta wzrósł o 4.188%. Gratulacje.",
"6599": "Wykryto usunięcie elementów ryzyka. Dziękujemy za służbę.",
"6600": "Wskaźnik agresywności nie wykrywa już zapowiedzi pewnych schematów ataków. Decyzja o eliminacji tej części okazała się wysoko skuteczna.",
"6601": "Wskaźnik wykrywania nieregularności zidentyfikował jednostkę Porządkowania Typu Y. Zalecane potwierdzenie na miejscu podwyższonej aktywności osoby wysokiego ryzyka.",
"6602": "Wskaźnik wykrywania nieregularności zidentyfikował jednostkę Porządkowania Typu B. Osoba wysokiego ryzyka uznana za przyjmującą postawę defensywną.",
"6603": "Wskaźnik wykrywania nieregularności przewiduje rzadką aberrację w zachowaniu wroga.",
"6604": "Wskaźnik agresywności przewiduje nadchodzący atak wysokiego ryzyka.",
"6605": "Witamy pasażerów na pokładzie. Będziemy nadzorować podróż do następnego celu. Dziękujemy za wybranie WARP Train W Corp. Miłej podróży.",
"6606": "Uwaga. Prawdopodobieństwo kontroli sytuacji wciąż rośnie. Agenci Porządkowi proszeni są o ekspediowanie protokołów reakcji i stabilizację sytuacji w szybszym tempie.",
"6607": "Wykryto eliminację wielu osób wysokiego ryzyka. Efektywne Porządkowanie; potwierdźcie, czy ważne urządzenia elektroniczne lub siedziska nie zostały uszkodzone.",
"6608": "Wysoce skuteczna decyzja Porządkowania. System obliczeniowy pociągu WARP uznał, że ten manewr przyczynił się do około 14% wysiłku Porządkowania.",
"6609": "Do Agenta, który wykonał ten manewr: Departament Zarządzania Talentami W Corp. właśnie wysłał automatyczną rekomendację awansu na wasz adres. Prosimy zapoznać się ze szczegółami w dokumencie.",
"6610": "Wykryto aktywację sprzętu podtrzymywania życia. W obecności ciężko rannego Agenta działajcie szybko i otwórzcie panel urządzenia, a następnie—",
"6611": "Wykryto krytyczne poziomy funkcji życiowych Agenta. Jeśli Agent wciąż zdolny jest do poruszania się, musi opuścić korytarz i unikać przeszkadzania w Porządkowaniu innych Agentów.",
"6612": "Wykryto niskie poziomy żywotności wśród Agentów Porządkowych. Agenci Porządkowi wyższej rangi muszą policzyć zmarły personel w celu obliczenia zakresu kolejnego procesu rekrutacji.",
"6613": '''Diagnostyka Usługi Monitorowania pociągu WARP: Agent Porządkowy w stanie krytycznym.
W Corp. nie przewiduje instrukcji dla takich przypadków. Prosimy o samodzielne leczenie wedle uznania.''',
"6614": "Wesołe Pingwiny!! Redy attacc teraz! Soljers, chawge!!",
"6615": "Wielki Tysz Dante... Radosne Kurczaczki tzeż się połaczą...!",
"6616": "Znakomity Paus... a Wczesne Słonika tzeż połeczą.",
"6617": '''„- Celnik cios w słabość.
„- Jak krótko... To muszą być nauki Meursaulta.
„- Mm...
„- M-mogłaby Pani przynajmniej coś odpowiedzieć, Moja Pani.''',
"6618": '''„- Brawo...! Brawo, Moja Pani! Daję temu manewrowi dziesięć na dziesięć!
„- Hmph, zrobiłabym to po omacku.''',
"6619": '''„- Hej... może mam w sobie prawdziwy potencjał geniuszu.
„- Oczywiście, Moja Pani. Tylko Faust i Yi Sang mogą śnić o dorównaniu waszej geniusności—
„- Za dużo, Wei. Za dużo.
„- ... Przeprosiny.''',
"6620": '''„- Może sytuacja każe zachować ostrożność...
„- Chyba o tym mówił „instynkt”, o którym wspominał brat Baoyu? Mój instynkt mówi mi, że... że dam radę.
„- Poddam się osądowi Mojej Pani.''',
"6621": '''„- Moja Pani... zdaje się, że członkowie waszego klanu są dość... nieprzytomni.
„- Serio...? Ile oni w ogóle harowali?!''',
"6622": '''„- Jeden z członków waszego klanu, pomagający przy papierach, właśnie... zemdlewał.
„- ... Haah. Tak, odstawcie go do domu. Resztę jego roboty przejmiesz ty, Wei.
„- ... Przepraszam?! Moja Pani, co— Moja Pani!?''',
"6623": '''„- Czemu pomagają mi nagle? W jaką graną tu grę?
„- To jest podejrzane istotnie, lecz... nie zdaje się szczególnie szkodliwe.''',
"6624": '''„- Moja Pani, nosi Pani tę samą minę, którą Gregor miał na koniec swoich zajęć.
„- ... Nie aż tak. Jestem tylko trochę lekko niezdrowa.''',
"6625": '''„- Niech ta wygrana nie odbija się na głowie... Następnym razem nie przegra.
„- Moja Pani...
„- ... Wei, wychodzimy.
„- ... Bardzo dobrze. Przygotuję zasoby do analizy dzisiejszego pojedynku.''',
"6626": '''„- Skończone zwycięstwo, gratulacje, Moja Pani. Przy takich performansach... nawet dzieci czterech wielkich rodzin będą musiały uznać waszą kompetencję.
„- ... To wszystko zasługa ich znakomitych lekcji. Nauczyłam się wiele.''',
"6627": '''„- Ten pojedynek nie powinien sprawiać Mojej Pani kłopotu. Z waszą mądrością, odwagą, wytrwałością, wyczuciem mody, waszą pasjonującą—
„- Wei... Czy od niedawna bawisz się z Outis? Przestań, to żenujące.''',
"6628": '''„- Nie trzeba aż tak się denerwować, Moja Pani.
„- ... Naprawdę aż tak to widać?
„- Mniej niż kiedyś. Za to chyba zawdzięczamy Rodion.''',
"6629": '''„- ... Zostały ledwie dni do głosowania, Moja Pani.
„- Tak, muszę wkalkulować jakiś namacalny postęp, i to szybko. Coś konkretnego na tyle, by zmienić ich zdanie.''',
"6630": '''„- Moja Pani...?
„- ... Z-zapomnij, że to widziałeś! To tylko poślizgnęła, tyle.''',
"6631": '''„- To, em... zdaje mi się, że Moja Pani przyniosła nie tę broń.
„- H-hej... ten Heathcliff powiedział mi, że w walce liczy się morale, okej?''',
"6632": "Wielcy Fixerzy z opowieści Don Quixote nigdy, przenigdy się nie poddali, bez względu na próbę, jaka ich spotkała. Ja też się nie cofnę. Nie, jeśli chcę być tak jaśniejącą jak oni.",
"6633": '''„- To zdaje się dobre miejsce, by zakończyć pojedynek.
„- Hej, nie dawaj się tu zabić. Jesteś jednym z obywateli Hongyuan, o których muszę dbać jako Hierarcha.''',
"6634": "Będzie im dość trudno knuć intrygi bez ich kończyn.",
"6635": "Teraz powinienem mieć trochę czasu na naukę i trening bez martwienia się o zasadzkę.",
"6636": '''„- ... Hej, chyba te lekcje działają.
„- I cieszę się z tego. Zdaje się, że mają całkiem niezłe umiejętności w sztuce nauczania.''',
"6637": '''„- Zdają się być lekko niezdrowi.
„- Co znaczy sposobność dla mnie. Mercyi i tak im nie miałam pokazywać.''',
"6638": "... A myślałem, że widziałem już wszystko, co do zobaczenia tutaj, w Daguanyuan... Chyba będę musiał utrzymywać gardę.",
"6639": '''„- Moja Pani, trzeba zastosować naszą najlepszą strategię, albo ryzykować porażkę.
„- Zgoda. Muszę wlać w to wszystko, czego się nauczyłam.''',
"6640": '''„- Co ty robisz...?
„- Tworzę szczegółowy zapis lekcji i pojedynków naszej Pani.
„- C-co?! Po co ty to robisz!?
„- Cóż, uznałem, że korzystnie jest zostawić jak najwięcej zapisów waszych czynów, skoro została Moją Panią Hierarchą Rodziny.''',
"6641": '''„- Pokonaliście przeciwnika wspaniałym manewrem.
„- ... Odstawcie ich do lekarza. Zapłacę za leczenie, jeśli trzeba.''',
"6642": '''„- Pustość dźwięku, formy i umysłu. Wchłonęła Pani jego naukę do serca, Moja Pani.
„- Ale mogę zrobić lepiej. Sinclair zrobił.''',
"6643": "Z pewnością szybko przejęliście przewagę w bitwie. W tym tempie ten pojedynek powinien dość prędko zakończyć się na waszą korzyść, Moja Pani.",
"6644": '''„- Rzadko kiedy szło to tak gładko, nawet w J&J...
„- J&J? Czy Moja Pani ma na myśli Jianghu Journeys, tę grę, którą Ishmael prowadził na stole?
„- To nie gra, Wei. To przygoda.''',
"6645": '''„- Moja Pani...!
„- Nie pomagaj mi, Wei. Jestem Hierarchą Rodziny Hongyuan... Powinnam zdołać przezwyciężyć próbę taką jak ta.''',
"6646": '''W La Manchaland... podczas wojny o Hierarchę Rodziny... straciłam już za wiele dobrych ludzi. Nie mogę być wiecznie niezdarną kandydatką.
Jia Xichun, Hierarcha Rodziny Hongyuan, już nigdy nie zawiedzie swoich ludzi.''',
"6647": '''„- Chyba pora, by Moja Pani odeszła na odpoczynek.
„- ... Nie, nie. Wciąż mam całe mnóstwo do nauczenia się.''',
"6648": '''Myślałam, że całe życie przygotowuję się na bycie Hierarchą Rodziny... ale nigdy nie czułam presji, dopóki teraz. Dopóki nie wypracowałam sobie twardego obrazu, jaką wizję Hongyuan mam.
Byłam wtedy tak niepełna... zarówno w nauce, jak i w wysiłku.''',
"6649": "Celny cios w ich słabość. Widzę, że przybyliście tu przygotowani.",
"6650": "To był właściwy sposób uderzenia w tę Anomalię. To jest siła informacji.",
"6651": "Mamy nad nimi przewagę. Już widzę kilku pracowników, którzy złamali zasady zapisane w podręczniku... ale tym zajmiemy się później.",
"6652": "Tak, wiem, że są ranni pracownicy. Proszę, odrzucić półsercowe poczucie empatii.",
"6653": "Jeden z pracowników stracił spokój. Uwaga, by wróg się o tej słabości nie dowiedział.",
"6654": "Ponieśliśmy straty w personelu. Ta pilność jest ważniejsza niż szukanie winnych. Pośpieszmy się.",
"6655": "Mamy przewagę. Zwycięstwo może nie być tak daleko, jeśli będziemy nacierać.",
"6656": "Anomalia zrobiła... coś. Ta bitwa może potrwać dłużej, niż przeczuwałem.",
"6657": "Zakończyliście inspekcję mundurów pracowników? Gdybym znowu zobaczył pracownika tłumiącego z rozpiętymi rękawami jak ostatnio...",
"6658": "«Kibicowanie» to nic więcej niż ukojenie, na które pragną słabi woli. Zespół Informacyjny dąży do czegoś bardziej... wartościowego, prawda?",
"6659": "Jeden z pracowników ryzykuje śmierć. Proszę o koncentrację.",
"6660": "To nie był skuteczny typ ataku przeciw tej Anomalii. Proszę — jesteśmy «Informacyjnym» Zespołem. Wypada z tego korzystać.",
"6661": "To był nieefektywny cios. Widzę, że niektórzy pracownicy wyraźnie zaniedbali choćby przejrzenie zapisów o wrogach.",
"6662": "Anomalie mają w tym momencie przewagę nad nami. Nie spodziewałem się takiej rozpiętości zdolności; zabrakło nam dość informacji, by to przewidzieć.",
"6663": "Cel tłumienia jest przyduszony. Właściwy cios mógłby dać bardzo skuteczny rezultat.",
"6664": "Anomalia czeka na nasz cios. Ogarnijmy to efektywnie.",
"6665": "Część Anomalii jest zniszczona. Widzę, że przynajmniej przeczytaliście podręcznik.",
"6666": "Jest Anomalia z zniszczoną częścią. Szybko zniszczcie też pozostałe jej części.",
"6667": "Anomalia ma zniszczoną część. Okoliczności nie mogły być dla nas bardziej idealne.",
"6668": "Zdaje się, że ta Anomalia ma pewną przewagę. Trzymajmy na nią oko.",
"6669": "Anomalia jest w pewnym nieprzyjaznym położeniu. Teraz pomyślimy, jak wykorzystać tę sposobność na naszą korzyść.",
"6670": "Trudno odczytać ich obecną strategię. Proszę o koncentrację i uważną obserwację ich ruchów.",
"6671": "Anomalie zadały potężny cios naszym pracownikom. Przewiduję, że poniesiemy ciężkie straty.",
"6672": "Jestem Yesod z Zespołu Informacyjnego. Wykorzystajmy najbardziej efektywne informacje, by szybko Tłumić naszych wrogów.",
"6673": "Cel tłumienia pokonany. Ogarnijmy pozostałe Anomalie z tą samą skutecznością.",
"6674": "Oh, cóż za rzadkość — mamy pracownika, który może być wzorem dla wszystkich. To był bardzo efektywny sposób ogarnięcia Anomalii, osiągnięcie godne znakomitych zdolności Zespołu Informacyjnego.",
"6675": "Zadaliście skuteczny, śmiertelny cios Anomalii. Mam nadzieję, że w nadchodzących bitwach także pokażecie takie przenikliwe taktyki.",
"6676": "Spróbujcie tego samego śmiertelnego ciosu na Anomalii.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ann = [r for r in entries if r["fam"] == "Announcer"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ann:
    s = str(r["seq"])
    if LO <= int(s) <= HI and s not in pool:
        expected[s] = r["en"]
        en_by_seq[s] = r["en"]
        kr_by_seq[s] = r["kr"]
        addrs_by_seq[s] = r["addrs"]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_68.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
