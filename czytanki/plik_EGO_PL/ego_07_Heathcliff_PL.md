# Limbus Company — Heathcliff: E.G.O

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez bonusów Klas Mirroringu).
- **Przebudzenie** = zwykłe użycie karty E.G.O, **Erozja** = forma po przekroczeniu progu SP (jeżeli karta ją ma).
- **Przeciążenie E.G.O** (Przeciążenie Stabilne/Niestabilne) nie ma własnych statystyk: gra uruchamia wtedy umiejętność Erozji za 1,5× zasobów — liczby bierz z sekcji **Erozja**.
- **Wariant inscenizacyjny** = wersja umiejętności z kart wyłącznie do scen („… 연출 전용 EGO 장비”, tabela `Egos-a1c9p3`), **Wymiana umiejętności** = druga umiejętność bojowa karty, którą gra podmienia za Przebudzenie (pole `additionalList` w danych).
- **Ulepszenie** = Uptie E.G.O (1/3/4); tabela pokazuje tylko wiersze, w których coś się zmienia.
- **Wiersz pod tytułem** = typ karty (klasa zagrożenia E.G.O: `ZAYIN`, `TETH`, `HE`, `WAW`, `ALEPH`, zapis grą), jej tag — źródło (nazwa anomalii z `abName`; karty podstawowe bez tagu) i przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N`.
- **Kwestie bojowe** pod nazwą karty = linie E.G.O tej karty z tabel `EGOVoiceDig`, wypowiadane przez Grzesznika w walce: **Aktywacja** przy zwykłym użyciu, **Erozja** po przekroczeniu progu SP, **Wyzwolenie** na wyższych Uptie, **E.G.O w szale** przy Przeciążeniu Niestabilnym. Karta bez linii nie ma tego bloku.
- **Odporności/progi** karty nie są tu pokazywane — karta E.G.O dzieli statystyki z Identity.
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Katalog E.G.O

| Karta                   | Podtytuł                 |
| ----------------------- | ------------------------ |
| Worek na Zwłoki         | Bazowe E.G.O: Heathcliff |
| Słup Telegraficzny      | E.G.O: Heathcliff        |
| AEDD                    | E.G.O: Heathcliff        |
| Pustka Jest Formą       | E.G.O: Heathcliff        |
| Holiday                 | E.G.O: Heathcliff        |
| Więzy                   | E.G.O: Heathcliff        |
| Złowieszcza Kula        | E.G.O: Heathcliff        |
| Przechylona Bezwładność | E.G.O: Heathcliff        |
| Zameldowanie            | E.G.O: Heathcliff        |

## Karty

### Worek na Zwłoki
ZAYIN · Standard

*Bazowe E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ty też… wylądujesz w tym worku!
- **Aktywacja E.G.O:** Muszę… spotkać Catherine. A wszystko, co mi stanie na drodze…
- **Aktywacja E.G.O:** Choćby wszyscy o tobie zapomnieli… odzyskam cię.
- **E.G.O w szale:** Ciebie… i wszystko, co mnie deptało i w końcu oderwało mnie od Cathy…
- **E.G.O w szale:** wpakuję do tego worka… i będę wlókł wszędzie, aż na koniec piekła…
- **E.G.O w szale:** i będę walił z całej siły.

#### Przebudzenie: Worek na Zwłoki

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         13 |         +9 |      1 |           +3 |    1 |
|          3 | Zazdrość | Hit |         15 |         +9 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Przyspieszenie 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 3

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 3  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 2

#### Pasywka: Przekora

Gdy inny sojusznik zabije wroga, na początku następnej tury zyskuje: Wzrost Mocy Ataku 1, Przyspieszenie 1 (maks. 3)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Season 1: Orientation

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Dobra, usmażę cię aż do bebechów!

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         29 |        −12 |      1 |           +3 |    3 |
|          3 | Zazdrość | Penetrate |         33 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Zużywa: Ładunek (licznik 5), by zyskać moc umiejętności +3  
Moneta 1: [Przy trafieniu reszką] Zyskuje: Ładunek (licznik +3)

*Od ulepszenia 3:* [Przy użyciu] Licznik Ładunku rośnie o rezonans Zazdrości  
Zużywa: Ładunek (licznik 5), by zyskać moc umiejętności +3  
Moneta 1: [Przy trafieniu reszką] Zyskuje: Ładunek (licznik +5)

*Od ulepszenia 4:* [Przy użyciu] Licznik Ładunku rośnie o rezonans Zazdrości  
Za każde zużyte 5 licznika Ładunku: moc umiejętności +3 (maks. 12)  
Moneta 1: [Przy trafieniu reszką] Zyskuje: Ładunek (licznik +5)

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         35 |        −21 |      1 |           +3 |    3 |
|          3 | Zazdrość | Penetrate |         39 |        −21 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Zużywa cały licznik Ładunku, by zyskać moc umiejętności +6  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Podatność 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu]Licznik Ładunku rośnie o rezonans Zazdrości  
Zużywa cały licznik Ładunku, by zyskać moc umiejętności +10  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Podatność 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu]Licznik Ładunku rośnie o rezonans Zazdrości  
Zużywa cały licznik Ładunku, by zyskać moc umiejętności +15  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Podatność 3

#### Pasywka: Ryk

Po zabiciu wroga licznik Ładunku +(pełny rezonans Zazdrości w tej turze / 2)

### AEDD
TETH · Skolopendra Porażająca · Season 2: Reminiscence

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Kha, ha, ha! Usmażę cię… razem z sercem!
- **Erozja E.G.O:** Teraz ja cię pomęczę… Komu tu trzeba prądu, co?!

#### Przebudzenie: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         19 |         +7 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 5)  
W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3

*Od ulepszenia 3:* [Przed atakiem] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 7)  
W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3, Podatność na Przygnębienie 1

#### Erozja: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         26 |         −7 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Hit |         29 |         −7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 5)  
W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Zużywa cały licznik Ładunku i zadaje dodatkowe obrażenia od Przygnębienia równe (zużyty licznik Ładunku x 1,5)% zadanych obrażeń (maks. 30%)  
Moneta 1: [Przy trafieniu reszką] Po ataku traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +7)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 7)  
W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Zużywa cały licznik Ładunku i zadaje dodatkowe obrażenia od Przygnębienia równe (zużyty licznik Ładunku x 2,5)% zadanych obrażeń (maks. 50%)  
Moneta 1: [Przy trafieniu reszką] Po ataku traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +10)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 7)  
W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Zużywa cały licznik Ładunku i zadaje dodatkowe obrażenia od Przygnębienia równe (zużyty licznik Ładunku x 2,5)% zadanych obrażeń (maks. 50%)  
Moneta 1: [Po ataku] Zużywa cały licznik Ładunku  
Moneta 1: [Po ataku reszką] Traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +10)

#### Pasywka: Nerwowe Wyładowanie

Po przyjęciu ciosu zużywa 1 licznika Ładunku i odzyskuje HP równe 2,5% maks. HP  
Jeśli po przyjęciu ciosu HP jest poniżej 40%, najpierw licznik Ładunku rośnie o 1, a potem działa leczenie (w ten sposób licznik może wzrosnąć maks. o 10 na turę)

### Pustka Jest Formą
HE · Moja Postać Się Opróżnia · Standard

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Raz, dwa. Z każdym drżeniem ziemi wspominaj swoją karmę.
- **Erozja E.G.O:** Koło przemian obraca się raz. Przepadniesz w mgnieniu oka. Taki jest świat. A świat… to właśnie ja.

#### Przebudzenie: Pustka Jest Formą

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         18 |         +8 |      1 |           −1 |    2 |
|          3 | Żądza  | Hit |         18 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 1  
Moneta 1: [Po ataku] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 12 pkt Poczytalności

*Od ulepszenia 3:* [Przed atakiem] Jeśli Poczytalność wynosi co najmniej 15: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 2  
Moneta 1: [Po ataku] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 17 pkt Poczytalności

*Od ulepszenia 4:* [Przed atakiem] Jeśli Poczytalność wynosi co najmniej 15: waga ataku +2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 2  
Moneta 1: [Po ataku] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 25 pkt Poczytalności

#### Erozja: Pustka Jest Formą

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         33 |        −15 |      1 |           −1 |    2 |
|          3 | Żądza  | Hit |         33 |        −15 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada na 1 innego sojusznika: Spadek Poziomu Obrony 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 2.  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Obrażeń 1.

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli Poczytalność wynosi -15 lub mniej: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada na 1 innego sojusznika: Spadek Poziomu Obrony 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 2.  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Obrażeń 1.  
Moneta 1: [Przy trafieniu reszką] Odzyskuje 4 pkt Poczytalności

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli Poczytalność wynosi -15 lub mniej: waga ataku +2  
Moneta 1: [Przy trafieniu] Nakłada na 1 innego sojusznika: Spadek Poziomu Obrony 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 2.  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Obrażeń 1.  
Moneta 1: [Przy trafieniu reszką] Odzyskuje 4 pkt Poczytalności  
Moneta 1: [Przy trafieniu reszką] Nakłada: Podatność 1

#### Pasywka: Medytacja Zen

Po wyjściu ze stanu przełamania maks. HP rośnie o 15% bazowych maks. HP Tożsamości.  
Następnie odzyskuje HP równe 15% obecnych maks. HP. Jeśli obecne HP jest poniżej 30% obecnych maks. HP, odzyskuje zamiast tego 25%.  
(Maks. 3 razy na etap. Po zakończeniu etapu wzrost maks. HP znika, a obecne HP dopasowuje się do procentu HP z tej chwili.)

### Holiday
ZAYIN · Sandolph · Season 3: Bon Voyage [Cud w Dystrykcie 20]

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ha, będzie z ciebie niezły prezent!
- **Erozja E.G.O:** Szczęśliwe! Dzieci! Zasługują! Na prezenty!

#### Przebudzenie: Holiday

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |         17 |         +8 |      1 |           +0 |    1 |
|          4 | Obżarstwo | Hit |         17 |         +8 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 5)

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu orłem] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 5)  
Moneta 1: [Po zabiciu wroga] Nakłada na następną turę na 2 losowych sojuszników 1 losowy efekt: licznik Oddechu 1, licznik Ładunku 1, Przyspieszenie 1, Wzrost Poziomu Ataku 1 lub Wzrost Poziomu Obrony 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 7)  
Moneta 1: [Po zabiciu wroga] Nakłada na następną turę na 2 losowych sojuszników 1 losowy efekt: licznik Oddechu 2, licznik Ładunku 2, Przyspieszenie 2, Wzrost Poziomu Ataku 2 lub Wzrost Poziomu Obrony 2

#### Erozja: Holiday

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |         25 |        −10 |      1 |           +0 |    1 |
|          3 | Obżarstwo | Hit |         25 |        −10 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najwyższą Poczytalnością  
[Przed atakiem] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 7)

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najwyższą Poczytalnością  
[Przed atakiem] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 7)

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najwyższą Poczytalnością  
Jeśli Poczytalność głównego celu wynosi co najmniej 15: waga ataku +1  
[Przed atakiem] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 7)

#### Pasywka: Nieskończona Nienawiść

Jeśli ma na sobie negatywny status lub efekt, a główny cel ataku lub atakujący ma pozytywny efekt: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia nakładana umiejętnościami i monetami na siebie i wrogów +1, a zyskiwany umiejętnościami i monetami licznik Oddechu i Ładunku +1

### Więzy
WAW · Spętany Król · Season 4: Clear All Cathy

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto ja, przykuty do tego tronu, by władać w samotności…
- **Erozja E.G.O:** Te więzy to bandaże i kajdany… Kiedy ty mnie wreszcie puścisz?!!

#### Przebudzenie: Więzy

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         18 |        +12 |      1 |           +0 |    5 |
|          4 | Przygnębienie | Hit |         18 |        +15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Króla] 1, [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 3:* [Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Króla] 1, [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 4:* [Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Spętanego Króla] 1, [Wzrost Mocy Ataku] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

#### Erozja: Więzy

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         32 |        −14 |      1 |           +0 |    5 |
|          4 | Przygnębienie | Hit |         35 |        −15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Króla] 1, [Wzrost Mocy Ataku] 2  
[Po ataku] Nakłada na następną turę na 2 innych sojuszników (wg kolejności w składzie): [Spętanie] 20, [Wzrost Mocy Ataku] 3  
- Liczba tych sojuszników rośnie o (wyższy z rezonansów Przygnębienia i Pychy - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Króla] 1, [Wzrost Mocy Ataku] 2  
[Po ataku] Nakłada na następną turę na 2 innych sojuszników (wg kolejności w składzie): [Spętanie] 20, [Wzrost Mocy Ataku] 3, [Wzrost Obrażeń od Przygnębienia] 1  
- Liczba tych sojuszników rośnie o (wyższy z rezonansów Przygnębienia i Pychy - 2) (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: [Spętanie] 20, [Przed Oblicze Króla] 1, [Wzrost Mocy Ataku] 3  
[Po ataku] Nakłada na następną turę na 2 innych sojuszników (wg kolejności w składzie): [Spętanie] 20, [Wzrost Mocy Ataku] 3, [Wzrost Obrażeń od Przygnębienia] 2  
- Liczba tych sojuszników rośnie o (wyższy z rezonansów Przygnębienia i Pychy - 2) (maks. 4)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

#### Pasywka: Łańcuchy Więzów

- Na początku walki: jeśli najwyższy rezonans z udziałem umiejętności tej jednostki wynosi co najmniej 4, nakłada na tę jednostkę i wszystkich sojuszników w tym rezonansie: [Wzrost Poziomu Ataku] 3, [Wzrost Poziomu Obrony] 3  
- Jeśli to pełny rezonans, nakłada dodatkowo po 2

### Złowieszcza Kula
TETH · Strzelec Złowieszczej Kuli · Standard

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Uciekaj, ile chcesz, na nic to. Rozproszone kule i tak efektownie rozwalą ci łeb, gdziekolwiek będziesz.
- **Erozja E.G.O:** Jedna kula to za mało… Aż huk wystrzałów i dym pogrzebią wszystkie wspomnienia…!

#### Przebudzenie: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          7 |         +7 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Zyskuje: [Oddech] 1 za każdy punkt efektu [Rozdarte Wspomnienia] (maks. 3)  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 2: Obrażenia kryt. +5% za punkt efektu [Rozdarte Wspomnienia] (maks. 35%)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] 3  
Moneta 2: [Po zabiciu trafieniem krytycznym] Jeśli ma efekt [Amunicja], zyskuje: [Amunicja] 1 (2 razy na walkę)

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Zyskuje: [Oddech] 1 za każdy punkt efektu [Rozdarte Wspomnienia] (maks. 4)  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 2: Obrażenia kryt. +10% za punkt efektu [Rozdarte Wspomnienia] (maks. 70%)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] 3  
Moneta 2: [Po zabiciu trafieniem krytycznym] Jeśli ma efekt [Amunicja], zyskuje: [Amunicja] 1 (2 razy na walkę)

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Zyskuje: [Oddech] 1 za każdy punkt efektu [Rozdarte Wspomnienia] (maks. 7)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +1)  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 2: Obrażenia kryt. +15% za punkt efektu [Rozdarte Wspomnienia] (maks. 105%)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 5  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] 3  
Moneta 2: [Po zabiciu trafieniem krytycznym] Jeśli ma efekt [Amunicja], zyskuje: [Amunicja] 1 (3 razy na walkę)

#### Erozja: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         28 |        −12 |      1 |           +0 |    2 |
|          4 | Pycha  | Penetrate |         30 |        −12 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Obrażenia +2% za punkt efektu [Rozdarte Wspomnienia] (maks. 14%)  
[Przed atakiem] Zyskuje: Oddech 1 za punkt efektu [Rozdarte Wspomnienia] (maks. 3)  
[Przed atakiem] Obrażenia +3% za 5 efektu [Oddech] (maks. 15%)  
[Przed atakiem] Zużywa: [Oddech] 5  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2, [Zatonięcie] 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Jeśli [Rozdarte Wspomnienia] wynosi co najmniej 3: waga ataku +1  
[Przed atakiem] Obrażenia +2% za punkt efektu [Rozdarte Wspomnienia] (maks. 14%)  
[Przed atakiem] Zyskuje: Oddech 1 za punkt efektu [Rozdarte Wspomnienia] (maks. 4)  
[Przed atakiem] Obrażenia +4% za 5 efektu [Oddech] (maks. 20%)  
[Przed atakiem] Zużywa: [Oddech] 5  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3, [Zatonięcie] 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Rozdarte Wspomnienia] (najwyższy rezonans + 1, maks. 7)  
- Pełny rezonans: [Rozdarte Wspomnienia] (najwyższy rezonans + 2)  
[Przed atakiem] Waga ataku +1 za każde 3 punkty efektu [Rozdarte Wspomnienia] (maks. 2)  
[Przed atakiem] Obrażenia +3% za punkt efektu [Rozdarte Wspomnienia] (maks. 21%)  
[Przed atakiem] Zyskuje: Oddech 1 za punkt efektu [Rozdarte Wspomnienia] (maks. 7)  
[Przed atakiem] Obrażenia +5% za 5 efektu [Oddech] (maks. 25%)  
[Przed atakiem] Zużywa: [Oddech] 5  
[Po ataku] Zużywa cały efekt [Rozdarte Wspomnienia]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3, [Zatonięcie] 3

#### Pasywka: Zgnieciony Wisiorek

Jeśli na początku walki najwyższy rezonans wynosi co najmniej 3, zyskuje: [Oddech] 3.

### Przechylona Bezwładność
HE · Nakręcana Wańka-Wstańka Czasu · Standard

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wcale nie straciłem równowagi. Przechyliłem się, żeby mocniej przywalić!
- **Erozja E.G.O:** Mogłeś mi pomóc… zanim się tak rozsypałem…!

#### Przebudzenie: Przechylona Bezwładność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          8 |         +8 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Przed atakiem] [Drżenie] na sobie: licznik +(najwyższy rezonans) (maks. 6, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 1  
- Jeśli najwyższy rezonans to pełny rezonans Lenistwa co najmniej 4, nakłada też na następną turę: [Podatność na Lenistwo] 1

*Od ulepszenia 3:* [Przed atakiem] [Drżenie] na sobie: licznik +(2 + najwyższy rezonans) (maks. 8, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 1  
- Jeśli najwyższy rezonans to pełny rezonans Lenistwa, nakłada też na następną turę: [Podatność na Lenistwo] 1

*Od ulepszenia 4:* [Przed atakiem] [Drżenie] na sobie: licznik +(4 + najwyższy rezonans) (maks. 8, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +3)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 1  
- Jeśli najwyższy rezonans to rezonans Lenistwa co najmniej 3, nakłada też na następną turę: [Podatność na Lenistwo] 1

#### Erozja: Przechylona Bezwładność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |         −8 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] [Drżenie] na sobie: licznik +(2 + najwyższy rezonans) (maks. 8, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 2  
- Jeśli najwyższy rezonans to pełny rezonans Lenistwa co najmniej 4, nakłada też na następną turę: [Podatność na Lenistwo] 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] [Drżenie] na sobie: licznik +(4 + najwyższy rezonans) (maks. 8, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +3)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 2  
- Jeśli najwyższy rezonans to pełny rezonans Lenistwa, nakłada też na następną turę: [Podatność na Lenistwo] 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] [Drżenie] na sobie: licznik +(4 + najwyższy rezonans) (maks. 10, 20 na turę)  
- Rezonans Lenistwa: [Przekształcenie Amplitudy] efektu [Drżenie] na sobie (nowy rodzaj: [Drżenie - Nakręcanie])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Drżenie] 6  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Drżenie] (licznik +4)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
- Przy Wybuchu Drżenia nakłada w tej turze: [Podatność na Lenistwo] 2  
- Jeśli najwyższy rezonans to rezonans Lenistwa co najmniej 3, nakłada też na następną turę: [Podatność na Lenistwo] 2

#### Pasywka: Pęknięty Dzwon

Wrogom, u których [Wybuch Drżenia] nastąpił wskutek efektu umiejętności, monety lub pasywki, nakłada w tej turze: [Podatność] 1 (1 raz na turę na wroga).  
- Nie kumuluje się z E.G.O Giftami nakładającymi przy Wybuchu Drżenia efekt [Podatność]. (Jeśli ten Dar jest ulepszony, najpierw odejmuje się wartość tego efektu)

### Zameldowanie
TETH · Kqe-1j-23 · Season 7: Kumo no ito · oti on akA

*E.G.O: Heathcliff*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Chwila, stój. Ty… zostawiłeś pamiątkę, nie? Nie ruszaj się… zaraz ci wsadzę pamiątkę z wycieczki!!!
- **Erozja E.G.O:** Czy wycieczka po miasteczku przypadła panu… ci do gustu?! Do widzenia, żegnaj. Żegnaj. Żegnaj żegnaj żegnaj żegnaj… Spadaj!!!

#### Przebudzenie: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          4 |         +3 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 1) (maks. 7)  
- Rezonans Zazdrości od 4: zamiast tego +7  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika Ładunku: obrażenia +2% (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-2)

*Od ulepszenia 3:* [Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 1) (maks. 7)  
- Rezonans Zazdrości od 4: zamiast tego +7  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika Ładunku: obrażenia +3% (maks. 45%)  
- Po zużyciu co najmniej 5 punktów licznika [Ładunek]: moc bazowa +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-2)

*Od ulepszenia 4:* Za każde 6 punktów efektu [Oparzenie] głównego celu: moc monety +1 (maks. 3)  
[Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 1) (maks. 7)  
- Rezonans Zazdrości od 4: zamiast tego +7  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika Ładunku: obrażenia +3% (maks. 45%)  
- Po zużyciu co najmniej 5 punktów licznika [Ładunek]: moc bazowa +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-3)

#### Erozja: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          5 |         +3 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje najpierw cel z najwyższym HP  
[Przed atakiem] [Ładunek] z licznikiem poniżej 10: otrzymuje obrażenia równe 10% maks. HP, a [Ładunek]: licznik +10  
(ten efekt nie zabija i nie powoduje przełamania)  
[Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 1) (maks. 8)  
- Rezonans Zazdrości od 5: zamiast tego +8  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika: obrażenia +3% (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: Jeśli cel ma efekt [Mikroczip Meldunkowy]: obrażenia +20%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-2)  
Moneta 3: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje najpierw cel z najwyższym HP  
[Przed atakiem] [Ładunek] z licznikiem poniżej 10: otrzymuje obrażenia równe 10% maks. HP, a [Ładunek]: licznik +10  
(ten efekt nie zabija i nie powoduje przełamania)  
[Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 2) (maks. 8)  
- Rezonans Zazdrości od 5: zamiast tego +8  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika: obrażenia +3% (maks. 55%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: Jeśli cel ma efekt [Mikroczip Meldunkowy]: obrażenia +20%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-2)  
Moneta 3: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje najpierw cel z najwyższym HP  
Za każde 6 punktów efektu [Oparzenie] głównego celu: moc monety +1 (maks. 3)  
[Przed atakiem] [Ładunek] z licznikiem poniżej 10: otrzymuje obrażenia równe 10% maks. HP, a [Ładunek]: licznik +10  
(ten efekt nie zabija i nie powoduje przełamania)  
[Przed atakiem] [Ładunek]: licznik +(najwyższy rezonans + 3) (maks. 10)  
- Rezonans Zazdrości od 5: zamiast tego +10  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek] na sobie. Za punkt zużytego licznika: obrażenia +3% (maks. 60%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: Jeśli cel ma efekt [Mikroczip Meldunkowy]: obrażenia +20%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 3: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1-3)  
Moneta 3: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

#### Pasywka: Okablowanie Obwodu

Po trafieniu wroga umiejętnością nakładającą moc efektu [Oparzenie] lub specjalne Oparzenie albo umiejętnością typu Zazdrość: nakłada na cel dodatkowo moc efektu [Oparzenie] równą połowie liczby monet tej umiejętności  
(z zaokrągleniem w górę, 3 razy na turę)
