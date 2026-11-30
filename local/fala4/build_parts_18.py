#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje local/fala4/parts_18.json (seq → PL, literal \\n) z tłumaczeń wpisanych poniżej."""
import json
from pathlib import Path

RAW = {
1743: """Wygląda na to, że potrzeba tu odrobiiiiinki szczęścia.""",
1744: """Mnie odpuszczajcie, okej?""",
1745: """Ktoś inny by nie dał rady, mówię ci.""",
1746: """No przecież ostrzegałam.""",
1748: """Zbyt łatwe, aż nie chce mi się zajmować.""",
1750: """Innych pełno, to czemu koniecznie ja?""",
1751: """Da się.""",
1752: """Nie polecam, ale jak już, to czemu nie.""",
1753: """Piękno tkwi w przezwyciężaniu przeciwności.""",
1754: """Powstało z tego piękne dzieło.""",
1755: """Hm, próbowałam, ale słabo wyszło.""",
1756: """Stowarzyszenie Seven Ryōshū""",
1757: """Coś w tym stylu powinienem dać radę.""",
1759: """…Dobrze, spróbuję.""",
1760: """Jeśli tego panu potrzeba… spróbuję.""",
1761: """Czy to koniecznie muszę być ja?""",
1762: """Ja? Naprawdę? Na pewno się nie uda. Wszystko zepsuję.""",
1763: """D-dałem radę… ale nie wierzę, że następny raz też się uda.""",
1764: """…Wiedziałem, że tak to się skończy.""",
1765: """Blade Lineage Sinclair""",
1766: """Zawód byłby przy takim tempie raczej dziwactwem.""",
1767: """Stowarzyszenie Seven Yi Sang""",
1768: """Zdaje się, że jest to wprost warte spróbowania.""",
1769: """Jeśli uważasz, że ktoś zdoła, być może zdoła.""",
1770: """Czy pogodzisz się z niesatysfakcjonującym wynikiem?""",
1771: """Zdaje się, że stanie się to sprawą próżną.""",
1772: """Zastała mnie wesołość.""",
1773: """Człowiek ma popadać w rozpacz.""",
1775: """…Nie wiadomo, co się tam wydarzy, więc lepiej, żeby poszedł Grzesznik, który boi się mniej.""",
1776: """„Jasne, że trzeba."
Skoro tylko postanowiliśmy sprawdzić dno łodzi, od rufy odbiło się potężne wstrząśnięcie.
„Syreny! Coś wspina się od spodu…"
„Jeśli ktoś wyjdzie i zrzuci je, zanim wejdą na pokład, zminimalizujemy straty."
Ledwie to padło, dwóch Grzeszników zerwało się z miejsc i podeszło do mnie.
„Ja pójdę, Menedżerze!"
„Nie. Ja lepiej nadam się do tego."
Dwóch Grzeszników zaczęło przekomarzać się, kto rozwiąże sprawę skuteczniej.""",
1777: """[{0}] zamarł, gdy jego spojrzenie spotkało się ze spojrzeniem Syreny wspinającej się z wody.
„……."
A może zachwiało nim coś innego niż oczy.
„Czemu stoisz?!"
„Za chwilę wlecą stadami!"
…Najpierw trzeba rozprawić się z tymi, które już się wdrapały.
Powód dowiemy się później.""",
1778: """[{0}] z trudem odbił Syrenę próbującą wspiąć się z wód.""",
1779: """[{0}] w sekundzie po mojej decyzji rzucił się pędem i roztrzaskał głowę Syrenie, która dopiero co przekradała się na łódź.
„Nie można marnować czasu na takie syreny."
Za mówiącym Grzesznikiem odpadło coś o znajomym kształcie.
„……."
To odznaka pracownika LCCB… taka sama, jaką miał Pilot.
…Ciężko mi na sercu, ale trzeba iść dalej.""",
1780: """Sprawdzić dno łodzi""",
1781: """Chyba ktoś będzie musiał dalej trzymać kierunek. Tym razem też w ten sam sposób?""",
1782: """„Jeszcze. Wyjście. Daleko.\"""",
1783: """„…Czy idzie się tędy tylko prosto?"
„A-acz! Chyba właśnie mijałem inną drogę i przegapiłem…"
[{0}], jak się zdaje, kiepsko orientował się w trasie i nie zdołał szybko przekazać kierunku…
„Czat, do walki…!"
Wynik był oczywisty.""",
1784: """„Tutaj prosto!"
„…Teraz! Ster ostro w prawo!"
Dzięki jasnym wskazówkom [{0}] sprawnie płynęliśmy kanałem.
„…Coś te ataki nie mają końca."
Ale Syreny wciąż się wspinają, a końca kanału nie widać.""",
1785: """„Tutaj prosto!"
„…Teraz! Ster ostro w prawo!"
Dzięki jasnym wskazówkom [{0}] sprawnie płynęliśmy kanałem.
„…Dawno, nieprawdaż? Takiego czegoś."
„Bywało. Starbuck przy sterze. Ty i ja, krzyczący do Starbucka…"
„Tak…"
„…Coś te ataki nie mają końca."
Ale Syreny wciąż się wspinają, a końca kanału nie widać.""",
1786: """W prawo czy w lewo""",
1787: """Do samego końca trzeba będzie dobrze wskazywać kierunek.""",
1788: """„Finał. Zaraz. Wyjdziemy. Do następnej przestrzeni."
Wydaje się, że wyjście jest naprawdę blisko.""",
1789: """„…? A! Wodospad…?! T-to znaczy…"
„Hę, heee… n-nie widzę dobrze przed sobą…"
[{0}] chyba robił, co mógł, ale chyba z wyczerpania nie potrafił podawać skutecznych wskazówek.
„Ugh… już prawie widać koniec…!"
Czyż do samego końca nie pozostaje nam nic innego, jak przygotować się do walki.""",
1790: """„Robi się szerzej… O! Wodospad! Trzymać przy powierzchni!"
„Uff… o! Znowu skały! Trzymać lewą… i ostro w prawo!"
Dzięki pewnym wskazówkom [{0}] prześlizgnęliśmy się obok wszystkich nacierających Syren i wydostaliśmy się z kanału.""",
1791: """„Robi się szerzej… O! Wodospad! Trzymać przy powierzchni!"
„Uff… o! Znowu skały! Trzymać lewą… i ostro w prawo!"
Dzięki pewnym wskazówkom [{0}] prześlizgnęliśmy się obok wszystkich nacierających Syren i wydostaliśmy się z kanału.
„…Dawno, nieprawdaż? Takiego czegoś."
„Bywało. Starbuck przy sterze. Ty i ja, krzyczący do Starbucka…"
„Tak…"
Po łodzi wsiąkła krew i olej Syren, których przebyliśmy po drodze.
„Przydadzą się. Te. Do beczki."
Gdy przelewałem do beczki olej rozlewający się po pokładzie, łódź sama dryfowała do następnej przestrzeni.""",
1792: """Który Grzesznik będzie odpowiedni?""",
1793: """Weszliśmy chyba w ciasny kanał.
„…Menedżerze."
Pod powierzchnią widać Syreny.
Syreny przyklejone do ścian także wpatrują się w nas.
„Trudno tu. Sterować. Pilnować. Kierunku. Naraz. Trudno."
Chyba ktoś będzie musiał wybrać drogę i pomóc w nawigacji.""",
1794: """„W pra— nie, w lewo! Chyba lewa jest wolna…"
„…Są trzy drogi. E… to znaczy…"
[{0}], jak się zdaje, słabo orientował się w trasie i nie zdążył przekazać kierunku…"
„Czat, do walki…!"
Wynik był oczywisty.""",
1795: """„W lewo!"
„…Trójdroże? O, wolne na godzinie drugiej!"
Dzięki jasnym wskazówkom [{0}] sprawnie płynęliśmy kanałem.
„…Coś te ataki nie mają końca."
Ale Syreny wciąż się wspinają, a końca kanału nie widać.""",
1796: """„W lewo!"
„…Trójdroże? O, wolne na godzinie drugiej!"
Dzięki jasnym wskazówkom [{0}] sprawnie płynęliśmy kanałem.
„…Dawno, nieprawdaż? Takiego czegoś."
„Bywało. Starbuck przy sterze. Ty i ja, krzyczący do Starbucka…"
„Tak…"
„…Coś te ataki nie mają końca."
Ale Syreny wciąż się wspinają, a końca kanału nie widać.""",
1797: """W prawo czy w lewo""",
1798: """Którego Grzesznika wystawić na czoło, by zrzucać Syreny?""",
1799: """Po pokonaniu Anomalii płynęliśmy przez chwilę bez przeszkód, gdy…
„Ściana…"
…przed nami stanęła ściana o potężnej grubości.
„Za ścianą. Tętnica. Jest."
„Otwiera. Zamyka. Okno. Krótkie. Jeśli Syrena chwyci. Przetnie. Na dwoje."
Gdy tylko skończyła mówić, ściana nagle otworzyła się z potężnym wstrząsem.
„Zrzucać. Syreny. Jeśli zwolnimy. Połowa."
Jakby wyczuły drgania, Syreny, które dotąd czekały cicho, rzuciły się na naszą łódź.""",
1800: """[{0}] wysuwa się na czoło i strzasa Syreny z łodzi.
Ale…
„Chyba jest ich więcej, niż myśleliśmy…?"
„Hej! Pomóż mu!"
„Agh, m-moment…!"
Grzesznicy, czując powagę sytuacji, rzucili się na Syreny, splątawszy się wzajemnie.
Dzięki temu zdołaliśmy jakoś przegonić Syreny i wydostać się, zanim szczelina się zamknie, ale…
„Haa…"
Wszyscy są wyczerpani, a niektórzy chyba odnieśli niespodziewane rany.
…Nie zostaje nic innego, niż płynąć dalej do Tętnicy.""",
1801: """[{0}] wysuwa się na czoło i strzasa Syreny z łodzi.
„Wystarczy, tyle."
„Dobrze, że przeszliśmy cało…"
„Uff, ta ściana drga. Zaraz się zatrzaśnie…"
Zanim zdążono dokończyć, ledwie rufa naszej łodzi minęła ścianę, ta z hukiem się zatrzaskała.
…Płyńmy dalej w stronę Tętnicy.""",
1802: """[{0}] wysuwa się na czoło i strzasa Syreny z łodzi.
„Wystarczy, tyle."
„Dobrze, że przeszliśmy cało…"
„Nie można tracić czujności. Skupcie się."
„Uff, ta ściana drga. Zaraz się zatrzaśnie…"
Zanim zdążono dokończyć, ledwie rufa naszej łodzi minęła ścianę, ta z hukiem się zatrzaskała.
…Płyńmy dalej w stronę Tętnicy.""",
1803: """W stronę Tętnicy""",
1804: """Czy jest… ktoś, kto zetnie ją jednym ruchem?""",
1805: """„Grubsza, niż myślałem…"
I zgodnie z tym słowem — nie przypomina miękkiej i cienkiej Tętnicy, którą można sobie wyobrazić.
Jedno cięcie będzie trudne, a jeśli stracimy tu zbyt wiele czasu, ciężko będzie zdążyć na umówioną zbiórkę.""",
1806: """[{0}] uderzył w Tętnicę z całej siły, ale…
„Tylko rysa…"
Tętnica nawet nie drgnęła.
„A czasu coraz mniej…"
Skonsternowany [{0}] zaczął uderzać w Tętnicę raz za raz, tak gwałtownie, że mogło się to wydawać przesadą.
…Na szczęście zdołaliśmy przeciąć Tętnicę szybciej, niż myślałem, ale [{0}] wygląda na porządnie zmęczonego.
„Wylewa się przerażającą siłą."
Zaledwie zdążyłem pomyśleć, że krew bucha strumieniem, gdy ciasno zatkana droga powoli zaczęła się otwierać.
…Płyńmy do Serca.""",
1807: """[{0}] wyrównał oddech i skupił się…
„Ooo!"
i jednym cięciem rozciął Tętnicę na dobre.
„Wylewa się przerażającą siłą."
Zaledwie zdążyłem pomyśleć, że krew bucha strumieniem, gdy ciasno zatkana droga powoli zaczęła się otwierać.
…Płyńmy do Serca.""",
1808: """Tętnica Moby Dicka""",
1809: """Kto z Grzeszników potrafi dobrze opanować siłę uderzenia?""",
1810: """Stanęliśmy przed skrzynią z godłem Piratów z Podwójnym Haczykiem.
„Wygląda na zabezpieczoną zamkiem."
„Zardzewiała… rozłożenie jej wygląda na kłopot."
„W takich chwilach najlepiej po prostu ją rozbić!"
…Ale sama skrzynia wygląda kruchawo — gdy źle dozujemy siłę, możemy rozbić także zawartość.""",
1811: """„Ojej…"
Czy to dlatego, że siła poszła za daleko, czy że nawet nie próbował dozować…
Skrzynia roztrzaskała się okrutnie, a to, co w niej leżało, zniekształciło się nie do poznania.
Nie zostaje nic innego, niż obejrzeć inne skrzynie…""",
1812: """[{0}] obejrzał skrzynię z każdej strony, po czym jednym powściągniętym uderzeniem rozbił tylko jej wieko.
W środku znalazł się zardzewiały haczyk, brudno opleciony białą błoną i krwią — chyba służył do łapania i zabijania Syren.
Nie wiem, do czego może się to przydać… ale nie zaszkodzi zabrać.
Obejrzymy też pozostałe skrzynie.""",
1813: """Skrzynia z Zaopatrzeniem 1""",
1814: """Który Grzesznik nada się najbardziej?""",
1815: """Ta skrzynia ma na sobie godło LCCB.
Nie wygląda na coś, co da się po prostu rozbić.
„Wygląda na wyrafinowany elektroniczny zamek."
„Nie wygląda, żeby dało się go otworzyć ot tak…"
„Chyba coś mi świta…"
A tak przy okazji — Grzesznik, który używał Tożsamości LCCB, może mieć jakiś trop.""",
1816: """[{0}] pokręcił się przy zamku, ale ten nie zareagował.
„Hm…"
Po kilku próbach skrzynia całkiem się zablokowała.
„Cóż, bywa."
Szkoda, ale nie wygląda na skrzynię, którą da się rozbić. Trzeba ją porzucić.
Nie ma już skrzyń wartych oględzin, więc ruszyliśmy do następnej przestrzeni.""",
1817: """„Chyba tak to szło…"
[{0}] odblokował zamek i otworzył skrzynię.
„Wygląda na magazynek."
I rzeczywiście — w środku leżał magazynek pełen amunicji.
Zatrzymanie go na pewno się gdzieś przyda.
Nie ma już skrzyń wartych oględzin, więc ruszyliśmy do następnej przestrzeni.""",
1818: """[{0}] odblokował zamek i otworzył skrzynię.
„Wygląda na magazynek."
I rzeczywiście — w środku leżał magazynek pełen amunicji.
Zatrzymanie go na pewno się gdzieś przyda.
Nie ma już skrzyń wartych oględzin, więc ruszyliśmy do następnej przestrzeni.""",
1819: """Skrzynia z Zaopatrzeniem 2""",
1820: """Który Grzesznik odczyta te zapiski?""",
1821: """Koniec tych linii, kreślonych płonącym piórem, na pewno nie nastąpi.
A jednak trzeba pisać dalej.
Bo nowe jutro przelewa się bez końca.""",
1822: """Czy nie dało się zagłusić wszystkich płomieni?
W niezręcznej ciszy [{0}] przyjrzał się zapisanym słowom.
@#$!@%!!@%!@%!@%
Wrażenie zaprzeczenia i trwogi wpełzło po całym ciele Grzesznika.
Odruchowy krok w tył zdaje się rzeczą zbyt naturalną.
Czy to odruchowe odrzucenie było błędem?
Księga Proroctw, pełna zapisanych słów, potoczyła się po podłodze.
Leżała na ziemi, rozwinięta na pokaz przed wszystkimi…
I każdy z Grzeszników zdaje się otrząsnąć z niewysłowionego wstrząsu.""",
1823: """Kreśli słowa, a końca brak.""",
1824: """[{0}] zagłusił płonące płomienie i przyjrzał się zapisanym słowom.
@#$!@%!!@%!@%!@%
Grzesznik nie rozumiał ani słowa… ale wkrótce poczuł, że nie ma takiej potrzeby.
[{0}] przyjął te zapiski, jakby po prostu popłynęły do niego.
Głowa ściskała się boleśnie, ale broń w dłoni zdawała się napełniać mocą.
A gdy podniósł wzrok — jeden z łbów tamtej rzeczy wpatrywał się w niego.""",
1825: """Który Grzesznik pozbawi je znaczenia?""",
1826: """Gdy przyjrzeć się bliżej, to chyba rzecz jak klejnot.
Po długim, długim czekaniu…
w końcu się narodził w gnójbie, który to wypluwa i ponownie połyka przy każdym ruchu.
Jeśli więc odbiorę mu klejnot, może straci sens istnienia i runie.""",
1827: """[{0}] wyciąga rękę ku białemu światłu.
Lepka zielona zgniłość wspina się po ręce, żarzący ból, tarzające się larwy — ciało i duch Grzesznika chwieją się coraz bardziej.
…Szukanie czegokolwiek w tej makabrycznej zawiesinie na pewno nie należy do łatwych.
Z [{0}] było podobnie.
Cierpliwość ma gdzieś swoją granicę i w końcu musiał wyrwać rękę niczego nie wskorałszy.
Ani ono, ani [{0}]. Nie zostanie po tym nic prócz ran.""",
1828: """Co to właściwie lśni w tym kipiącym gnójbie?""",
1829: """[{0}] wyciąga rękę ku białemu światłu.
Lepka zielona zgniłość wspina się po ręce, żarzący ból, tarzające się larwy — ciało i duch Grzesznika chwieją się coraz bardziej.
Ale mimo tej okropności [{0}] wydobył klejnot i podniósł go.
!!!
Krótko rozbrzmiał niezrozumiały ryk.
Co prawda zaraz wytworzył sobie w paszczy coś nowego…
Ale to na pewno nie to samo, co poprzednio.""",
1830: """Który Grzesznik zdoła dopłynąć do wraku?""",
1831: """To chyba coś, co dryfowało tu z daleka.
Skąd i jak wpłynęło i utknęło w tym miejscu?
Minęło już tyle czasu, że sam wrak mógł o tym zapomnieć.
Byłoby dobrze, gdyby tylko dzięki temu zagubionemu przedmiotowi dało się powstrzymać atak tej Anomalii.""",
1832: """[{0}] wreszcie dopłynął do wraku.
Może to też zasługa pozostałych Grzeszników, którzy z całych sił ściągali na siebie wzrok Anomalii.
[{0}] ujął wrak i szarpał go tu i tam, po czym raz machnął bronią.
…Ale na falującej wodzie bronią trudno władać.
Wrak był dość twardy, a nawet broń zeszła po nim ukośnie…
Nie dało się nic innego, niż wydać wielki, głuchy odgłos.
I nie trzeba było długo czekać, aż przyciągnięta tym dźwiękiem Anomalia obróciła się ku [{0}] i ruszyła szarżę.""",
1833: """Wśród kołyszących się fal coś się miga.""",
1834: """[{0}] wreszcie dopłynął do wraku.
Może to też zasługa pozostałych Grzeszników, którzy z całych sił ściągali na siebie wzrok Anomalii.
[{0}] ujął wrak i szarpał go tu i tam, po czym raz machnął bronią.
Teraz sterczą na nim tu i tam ostre, kłujące krawędzie.
Jeśli coś wpadnie na ten wrak… nabije się na nie i nie popłynie dalej.""",
1835: """Czy zdoła pokonać przeszłość?""",
1836: """Można by tak rzec.
Ale… czy ostatecznie nie najważniejsze jest to, co ona sama o tym sądzi?
„……."
Jej oddech jest spochopniały. Rozmyśla.
Czym zakończą się jej rozterki? Jaki wniosek wyciągnie?""",
1837: """„……."
Na pytanie Menedżera odpowiedzią jest tylko bezkresna cisza.
Czy nie dokończyła rozmyślań? A może uznała, że te słowa są złe?
Rzeczywiście… na to chyba jeszcze za wcześnie.
By wyciągnąć wniosek.""",
1838: """„…Ach!"
Ciężkawo, ale jakby chcąc strząsnąć rozproszenia… Ishmael zamachała ręką.
„Wciąż ten bełkot… Zaraz ci tę gębę porwę!"
„Dobrze. Rób to."
„Cóż cię powstrzymuje? Jesteś zbyt słaba, by to zrobić? …Hahaha!"
Na wyzwisko Kapitanowej Ishmael rzuciła się z oczami wpadającymi w szał nienawiści.
Chyba nie wywalczyła wniosku… ale przez moment gniew potrafi zastąpić myślenie, nieprawdaż?""",
1839: """Ahab 2""",
1840: """Wstrzymanie werdyktu na chwilę…
…nie jest złym pomysłem.""",
1841: """„<Ishmael.>"
„<To jeszcze nie koniec.>"
„<Za wcześnie, by wyciągać wniosek. Nic jeszcze się nie skończyło.>"
„<A ten wniosek… nikt ci go nie wręczy.>"
„<Ani ja. Ani Ahab.>"
„<Gdy będziesz w stanie myśleć sama, znajdziesz i ten wniosek.>"
„……."
Ishmael nie odpowiada. Zamiast tego zaciska chwyt na broni.""",
1842: """Ahab 3""",
}

parts = {str(k): v.replace("\n", "\\n") for k, v in RAW.items()}
out = Path(__file__).resolve().parent / "parts_18.json"

# set-equality vs tl_input_18
expected = []
for line in (out.parent / "tl_input_18.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        expected.append(line.split("||", 1)[0].strip())
got = set(parts)
exp = set(expected)
assert got == exp, f"ROZBIEG: brak={sorted(exp-got, key=int)[:10]} nadmiar={sorted(got-exp, key=int)[:10]}"

# sanity: no hangul, no literal CR
import re
for k, v in parts.items():
    assert not re.search(r"[\uac00-\ud7af]", v), f"hangul w {k}"
    assert "<!--" not in v and "■" not in v, f"marker w {k}"

out.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_18.json OK: {len(parts)} wpisów (expected {len(exp)})")
