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

| Karta                   | Podtytuł                          |
| ----------------------- | --------------------------------- |
| Worek na Zwłoki         | Podstawowe E.G.O Heathcliffa      |
| Słup Telegraficzny      | Wyłączny Sprzęt E.G.O Heathcliffa |
| AEDD                    | Wyłączny Sprzęt E.G.O Heathcliffa |
| Pustka jest formą       | Wyłączny Sprzęt E.G.O Heathcliffa |
| Holiday                 | Wyłączny Sprzęt E.G.O Heathcliffa |
| Więzy                   | Wyłączny Sprzęt E.G.O Heathcliffa |
| Złowieszcza Kula        | Wyłączny Sprzęt E.G.O Heathcliffa |
| Przechylona Bezwładność | Wyłączny Sprzęt E.G.O Heathcliffa |
| Zameldowanie            | Wyłączny Sprzęt E.G.O Heathcliffa |

## Karty

### Worek na Zwłoki
ZAYIN · Standard

*Podstawowe E.G.O Heathcliffa*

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

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Trafienie Awersem] Zyskuje 2 Pośpiechu w następnej turze

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 3 Pośpiechu

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 3 Pośpiechu  
Moneta 1: [Przy Zabiciu] następnej tury zyskuje 2 [Wzrost Mocy Ataku]

#### Pasywka: Przekora

jeżeli inny sojusznik pokonuje wroga, na początku następnej tury zyskuje 1 [Wzrost Mocy Ataku] i 1 [Pośpiech] (maks. 3)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Dobra, usmażę cię aż do bebechów!

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         29 |        −12 |      1 |           +3 |    3 |
|          3 | Zazdrość | Penetrate |         33 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* zużywa 5 Licznika [Ładunek], by zyskać +3 Mocy Umiejętności  
Moneta 1: [Trafienie Rewersem] zyskuje +3 Licznika [Ładunek]

*Od ulepszenia 3:* [Przy Użyciu] zyskuje Licznika [Ładunek] równe Rezonansowi Zazdrości  
zużywa 5 Licznika [Ładunek], by zyskać +3 Mocy Umiejętności  
Moneta 1: [Trafienie Rewersem] zyskuje +5 Licznika [Ładunek]

*Od ulepszenia 4:* [Przy Użyciu] zyskuje Licznik [Ładunek] równy Rezonansowi Zazdrości  
za każde 5 zużytych Licznika [Ładunek] +3 Mocy Umiejętności (maks. 12)  
Moneta 1: [Trafienie Rewersem] zyskuje +5 Licznika [Ładunek]

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         35 |        −21 |      1 |           +3 |    3 |
|          3 | Zazdrość | Penetrate |         39 |        −21 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zużywa wszystkie Liczniki [Ładunek], by zyskać +6 Mocy Umiejętności  
Moneta 1: [Trafienie Awersem] następnej tury zyskuje 3 [Wrażliwość]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zyskuje Licznika [Ładunek] równe Rezonansowi Zazdrości  
zużywa wszystkie Liczniki [Ładunek], by zyskać +10 Mocy Umiejętności  
Moneta 1: [Trafienie Awersem] następnej tury zyskuje 3 [Wrażliwość]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zyskuje Licznika [Ładunek] równe Rezonansowi Zazdrości  
zużywa wszystkie Liczniki [Ładunek], by zyskać +15 Mocy Umiejętności  
Moneta 1: [Trafienie Awersem] następnej tury zyskuje 3 [Wrażliwość]

#### Pasywka: Ryk

przy pokonaniu wroga zyskuje (Absolutnego Rezonansu Zazdrości w tej turze / 2) Licznika [Ładunek]

### AEDD
TETH · Skolopendra Porażająca · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Kha, ha, ha! Usmażę cię… razem z sercem!
- **Erozja E.G.O:** Teraz ja cię pomęczę… Komu tu trzeba prądu, co?!

#### Przebudzenie: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         19 |         +7 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje +1 Licznika [Ładunek] za każde 10% brakującego HP (maks. 5)  
zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu

*Od ulepszenia 3:* [Przed Atakiem] zyskuje +1 Licznika [Ładunek] za każde 10% brakującego HP (maks. 7)  
zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 3 [Paraliż] i 1 Kruchości Przygnębienia

#### Erozja: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         26 |         −7 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Hit |         29 |         −7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +1 Licznika [Ładunek] za każde 10% brakującego HP (maks. 5)  
zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] zużywa wszystkie Liczniki [Ładunek], zadając dodatkowe obrażenia Przygnębienia równe (zużyty Licznik [Ładunek] x 1,5)% zadanych obrażeń (maks. 30%)  
Moneta 1: [Trafienie Rewersem] na koniec ataku zużywa 10% Maks. HP, zyskując +7 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +1 Licznika [Ładunek] za każde 10% brakującego HP (maks. 7)  
zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] zużywa wszystkie Liczniki [Ładunek], zadając dodatkowe obrażenia Przygnębienia równe (zużyty Licznik [Ładunek] x 2,5)% zadanych obrażeń (maks. 50%)  
Moneta 1: [Trafienie Rewersem] na koniec ataku zużywa 10% Maks. HP, zyskując +10 Licznika [Ładunek]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +1 Licznika [Ładunek] za każde 10% brakującego HP (maks. 7)  
zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] zużywa wszystkie Liczniki [Ładunek], zadając dodatkowe obrażenia Przygnębienia równe (zużyty Licznik [Ładunek] x 2,5)% zadanych obrażeń (maks. 50%)  
Moneta 1: [Koniec Ataku] zużywa wszystkie Liczniki [Ładunek]  
Moneta 1: [Koniec Ataku Rewersem] zużywa 10% Maks. HP, zyskując +10 Licznika [Ładunek]

#### Pasywka: Nerwowe wyładowanie

przy trafieniu zużywa 1 Licznika [Ładunek], by odzyskać 2,5% HP  
przy trafieniu przy HP niższym niż 40% najpierw zyskuje +1 Licznika [Ładunek], a następnie uruchamia efekt leczenia (Licznik [Ładunek] może wzrosnąć maks. o 10 na turę)

### Pustka jest formą
HE · Moja Postać Się Opróżnia · Standard

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Raz, dwa. Z każdym drżeniem ziemi wspominaj swoją karmę.
- **Erozja E.G.O:** Koło przemian obraca się raz. Przepadniesz w mgnieniu oka. Taki jest świat. A świat… to właśnie ja.

#### Przebudzenie: Pustka jest formą

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         18 |         +8 |      1 |           −1 |    2 |
|          3 | Żądza  | Hit |         18 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Mocy Ataku  
Moneta 1: [Koniec Ataku] odzyskuje 12 SP dla 4 innych sojuszników z najniższym SP

*Od ulepszenia 3:* [Przed Atakiem] przy SP 15+ Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 2 [Spadek Mocy Ataku] następnej tury  
Moneta 1: [Koniec Ataku] odzyskuje 17 SP dla 4 innych sojuszników z najniższym SP

*Od ulepszenia 4:* [Przed Atakiem] przy SP 15+ Waga Ataku +2  
Moneta 1: [Przy Trafieniu] nakłada 2 [Spadek Mocy Ataku] następnej tury  
Moneta 1: [Koniec Ataku] odzyskuje 25 SP dla 4 innych sojuszników z najniższym SP

#### Erozja: Pustka jest formą

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         33 |        −15 |      1 |           −1 |    2 |
|          3 | Żądza  | Hit |         33 |        −15 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Obrony] na 1 losowego innego sojusznika  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 2 zwiększenia Poziomu Obrony.  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 zwiększenia zadawanych obrażeń.

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy SP -15 lub niższym Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Obrony] na 1 losowego innego sojusznika  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 2 zwiększenia Poziomu Obrony.  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 zwiększenia zadawanych obrażeń.  
Moneta 1: [Trafienie Rewersem] odzyskuje 4 SP

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy SP -15 lub niższym Waga Ataku +2  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Obrony] na 1 losowego innego sojusznika  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 2 zwiększenia Poziomu Obrony.  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 zwiększenia zadawanych obrażeń.  
Moneta 1: [Trafienie Rewersem] odzyskuje 4 SP  
Moneta 1: [Trafienie Rewersem] nakłada 1 [Wrażliwość]

#### Pasywka: Medytacja zen

przy dochodzeniu do siebie z Przełamania Maks. HP tej jednostki rośnie o 15% bazowych Maks. HP Tożsamości.  
następnie odzyskuje 15% aktualnych Maks. HP; przy HP niższym niż 30% aktualnych Maks. HP odzyskuje zamiast tego 25%.  
(uruchamia się maks. 3 razy na walkę. na koniec walki Maks. HP wraca do wartości bazowej, a aktualne HP zostaje dostosowane do procentowego HP z chwili zakończenia walki.)

### Holiday
ZAYIN · Sandolph · Season 3: Bon Voyage [Cud w Dystrykcie 20]

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ha, będzie z ciebie niezły prezent!
- **Erozja E.G.O:** Szczęśliwe! Dzieci! Zasługują! Na prezenty!

#### Przebudzenie: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |         17 |         +8 |      1 |           +0 |    1 |
|          4 | Obżar. | Hit |         17 |         +8 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 5 razy)

*Od ulepszenia 3:* Moneta 1: [Trafienie Awersem] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 5 razy)  
Moneta 1: [Przy Zabiciu] następnej tury losowo wybrany z efektów: 1 Licznika Równowagi, 1 Licznika [Ładunek], 1 Pośpiechu, 1 zwiększenia Poziomu Ataku lub 1 zwiększenia Poziomu Obrony zostaje nałożony na 2 losowych sojuszników

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 7 razy)  
Moneta 1: [Przy Zabiciu] następnej tury losowo wybrany 1 z efektów: 2 Licznika Równowagi, 2 Licznika [Ładunek], 2 Pośpiechu, 2 zwiększenia Poziomu Ataku lub 2 zwiększenia Poziomu Obrony zostaje nałożony na 2 losowych sojuszników

#### Erozja: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |         25 |        −10 |      1 |           +0 |    1 |
|          3 | Obżar. | Hit |         25 |        −10 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym SP  
[Przed Atakiem] zadaje celowi 10 obrażeń SP  
Moneta 1: [Przy Trafieniu] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 7 razy)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym SP  
[Przed Atakiem] zadaje celowi 10 obrażeń SP  
Moneta 1: [Przy Trafieniu] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 7 razy)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym SP  
jeżeli SP głównego celu ataku wynosi 15+, Waga Ataku +1  
[Przed Atakiem] zadaje celowi 10 obrażeń SP  
Moneta 1: [Przy Trafieniu] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 7 razy)

#### Pasywka: Nieskończona nienawiść

gdy ta jednostka ma stan lub negatywny efekt, a główny cel ataku lub atakujący tę jednostkę ma pozytywny efekt:  
- efekty Umiejętności i Monety nakładają +1 więcej Siły Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia na tę jednostkę i wrogów  
- efekty Umiejętności i Monety dają +1 więcej Licznika [Oddech] i [Ładunek] tej jednostce

### Więzy
WAW · Spętany Król · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto ja, przykuty do tego tronu, by władać w samotności…
- **Erozja E.G.O:** Te więzy to bandaże i kajdany… Kiedy ty mnie wreszcie puścisz?!!

#### Przebudzenie: Więzy

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         18 |        +12 |      1 |           +0 |    5 |
|          4 | Przygnębienie | Hit |         18 |        +15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Królem] i 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

*Od ulepszenia 3:* [Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Królem] i 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

*Od ulepszenia 4:* [Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Spętanym Królem] i 2 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

#### Erozja: Więzy

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         32 |        −14 |      1 |           +0 |    5 |
|          4 | Przygnębienie | Hit |         35 |        −15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Królem] i 2 [Wzrost Mocy Ataku]  
[Koniec Ataku] następnej tury nakłada 20 [Spętanie] i 3 [Wzrost Mocy Ataku] na 2 innych sojuszników według kolejności depozyzu  
- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. 2 sojuszników)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Królem] i 2 [Wzrost Mocy Ataku]  
[Koniec Ataku] następnej tury nakłada 20 [Spętanie], 3 [Wzrost Mocy Ataku] i 1 [Wzrost Obrażeń Przygnębienia] na 2 innych sojuszników według kolejności depozyzu  
- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. 3 sojuszników)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] następnej tury zyskuje 20 [Spętanie], 1 [Przed Królem] i 3 [Wzrost Mocy Ataku]  
[Koniec Ataku] następnej tury nakłada 20 [Spętanie], 3 [Wzrost Mocy Ataku] i 2 [Wzrost Obrażeń Przygnębienia] na 2 innych sojuszników według kolejności depozyzu  
- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. 4 sojuszników)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]

#### Pasywka: Łańcuchy więzów

- Początek walki: przy 4+ najwyższego Rezonansu, w którym uczestniczyły Umiejętności tej jednostki, nakłada 3 [Wzrost Poziomu Ataku] i 3 [Wzrost Poziomu Obrony] na tę jednostkę i wszystkich sojuszników uczestniczących w tym Rezonansie  
- jeżeli ten Rezonans był Rezonansem Absolutnym, nakłada dodatkowo po 2 [Wzrost Poziomu Ataku] i [Wzrost Poziomu Obrony]

### Złowieszcza Kula
TETH · Strzelec Złowieszczej Kuli · Standard

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Uciekaj, ile chcesz, na nic to. Rozproszone kule i tak efektownie rozwalą ci łeb, gdziekolwiek będziesz.
- **Erozja E.G.O:** Jedna kula to za mało… Aż huk wystrzałów i dym pogrzebią wszystkie wspomnienia…!

#### Przebudzenie: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          7 |         +7 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 3)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 2: zadaje +5% obrażeń krytycznych za każde [Naderwane Wspomnienie] (maks. 35%)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] nakłada 3 [Zatonięcie]  
Moneta 2: [Zabójstwo Krytyczne] jeżeli ta jednostka ma efekt [Amunicja], zyskuje 1 [Amunicja] (2 razy na walkę)

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 4)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 2: zadaje +10% obrażeń krytycznych za każde [Naderwane Wspomnienie] (maks. 70%)  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] nakłada 3 [Zatonięcie]  
Moneta 2: [Zabójstwo Krytyczne] jeżeli ta jednostka ma efekt [Amunicja], zyskuje 1 [Amunicja] (2 razy na walkę)

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zyskuje +1 Licznika [Oddech]  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 2: zadaje +15% obrażeń krytycznych za każde [Naderwane Wspomnienie] (maks. 105%)  
Moneta 2: [Przy Trafieniu] Nakłada 5 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] nakłada 3 [Zatonięcie]  
Moneta 2: [Zabójstwo Krytyczne] jeżeli ta jednostka ma efekt [Amunicja], zyskuje 1 [Amunicja] (3 razy na walkę)

#### Erozja: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         28 |        −12 |      1 |           +0 |    2 |
|          4 | Pycha  | Penetrate |         30 |        −12 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] zadaje +2% obrażeń za każde [Naderwane Wspomnienie] (maks. 14%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 3)  
[Przed Atakiem] zadaje +3% obrażeń za każde 5 [Oddech] na tej jednostce (maks. 15%)  
[Przed Atakiem] zużywa 5 [Oddech] tej jednostki  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Krwawienie] i 2 [Zatonięcie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] przy 3+ [Naderwane Wspomnienie] Waga Ataku +1  
[Przed Atakiem] zadaje +2% obrażeń za każde [Naderwane Wspomnienie] (maks. 14%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 4)  
[Przed Atakiem] zadaje +4% obrażeń za każde 5 [Oddech] na tej jednostce (maks. 20%)  
[Przed Atakiem] zużywa 5 [Oddech] tej jednostki  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Krwawienie] i 3 [Zatonięcie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to był Rezonans Absolutny, zamiast tego zyskuje (najwyższy Rezonans + 2) [Naderwane Wspomnienie]  
[Przed Atakiem] zyskuje 1 Wagi Ataku za każde 3 [Naderwane Wspomnienie] (maks. 2)  
[Przed Atakiem] zadaje +3% obrażeń za każde [Naderwane Wspomnienie] (maks. 21%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każde [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zadaje +5% obrażeń za każde 5 [Oddech] na tej jednostce (maks. 25%)  
[Przed Atakiem] zużywa 5 [Oddech] tej jednostki  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Krwawienie] i 3 [Zatonięcie]

#### Pasywka: Zgnieciony wisiorek

Początek walki: przy najwyższym Rezonansie 3+ zyskuje 3 [Oddech].

### Przechylona Bezwładność
HE · Nakręcany Ważek Czasu · Standard

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wcale nie straciłem równowagi. Przechyliłem się, żeby mocniej przywalić!
- **Erozja E.G.O:** Mogłeś mi pomóc… zanim się tak rozsypałem…!

#### Przebudzenie: Przechylona Bezwładność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          8 |         +8 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans) Licznika [Drżenie] (maks. 6, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] Nakłada 2 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +2 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 1 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości 4+, nakłada 1 [Wrażliwość na Lenistwo] także następnej tury

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (2 + najwyższy Rezonans) Licznika [Drżenie] (maks. 8, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 4 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +2 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 1 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości, nakłada 1 [Wrażliwość na Lenistwo] także następnej tury

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (4 + najwyższy Rezonans) Licznika [Drżenie] (maks. 8, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 5 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +3 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 1 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Nieczułości 3+, nakłada 1 [Wrażliwość na Lenistwo] także następnej tury

#### Erozja: Przechylona Bezwładność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |         −8 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (2 + najwyższy Rezonans) Licznika [Drżenie] (maks. 8, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 4 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +2 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1.  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 2 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości 4+, nakłada 2 [Wrażliwość na Lenistwo] także następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (4 + najwyższy Rezonans) Licznika [Drżenie] (maks. 8, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 5 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +3 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1.  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 2 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości, nakłada 2 [Wrażliwość na Lenistwo] także następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (4 + najwyższy Rezonans) Licznika [Drżenie] (maks. 10, maks. 20 na turę)  
- jeżeli ten Rezonans był Rezonansem Nieczułości, uruchamia [Konwersja Amplitudy] zamieniający [Drżenie] tej jednostki na [Drżenie - Nakręcanie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 6 [Drżenie]  
Moneta 1: [Trafienie Rewersem] nakłada +4 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1.  
Moneta 2: [Przy Trafieniu] wyzwala [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
- przy wyzwoleniu Drżenia nakłada 2 [Wrażliwość na Lenistwo] w tej turze  
- jeżeli najwyższy Rezonans był Rezonansem Nieczułości 3+, nakłada 2 [Wrażliwość na Lenistwo] także następnej tury

#### Pasywka: Pęknięty dzwon

[Wrażliwość] nakłada się w tej turze na wrogów, na których [Wybuch Drżenia] został wyzwolony przez efekty Umiejętności, Monety lub Pasywu.  
(1 raz na turę na wroga)  
- nie kumuluje się z Prezentami E.G.O nakładającymi [Wrażliwość] przy wyzwoleniu [Wybuch Drżenia]. (jeżeli ten Prezent jest w stanie wzmocnionym, jego wartość jest najpierw odejmowana od nakładanej wartości.)

### Zameldowanie
TETH · Kqe-1j-23 · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Heathcliffa*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Chwila, stój. Ty… zostawiłeś pamiątkę, nie? Nie ruszaj się… zaraz ci wsadzę pamiątkę z wycieczki!!!
- **Erozja E.G.O:** Czy wycieczka po miasteczku przypadła panu… ci do gustu?! Do widzenia, żegnaj. Żegnaj. Żegnaj żegnaj żegnaj żegnaj… Spadaj!!!

#### Przebudzenie: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          4 |         +3 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +2% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 30%)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~2 Licznika [Ładunek]

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 45%)  
- przy zużyciu 5+ Licznika [Ładunek] Moc Bazowa +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~2 Licznika [Ładunek]

*Od ulepszenia 4:* Moc Monety +1 za każde 6 [Oparzenie] głównego celu (maks. 3)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 45%)  
- przy zużyciu 5+ Licznika [Ładunek] Moc Bazowa +1  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~3 Licznika [Ładunek]

#### Erozja: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          5 |         +3 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najwyższym HP  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Ładunek]  
(ten efekt nie powoduje śmierci ani Przełamania)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 8)  
- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje +8 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 50%)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: jeżeli cel ma [Mikrochip Rejestracji Mieszkańców], zadaje +20% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~2 Licznika [Ładunek]  
Moneta 3: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najwyższym HP  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Ładunek]  
(ten efekt nie powoduje śmierci ani Przełamania)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 2) Licznika [Ładunek] (maks. 8)  
- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje +8 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 55%)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: jeżeli cel ma [Mikrochip Rejestracji Mieszkańców], zadaje +20% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~2 Licznika [Ładunek]  
Moneta 3: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najwyższym HP  
Moc Monety +1 za każde 6 [Oparzenie] głównego celu (maks. 3)  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Ładunek]  
(ten efekt nie powoduje śmierci ani Przełamania)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 3) Licznika [Ładunek] (maks. 10)  
- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje +10 Licznika [Ładunek]  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Ładunek] (maks. 60%)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: jeżeli cel ma [Mikrochip Rejestracji Mieszkańców], zadaje +20% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 3: [Przy Trafieniu] zyskuje +1~3 Licznika [Ładunek]  
Moneta 3: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

#### Pasywka: Okablowanie obwodu

przy trafieniu wroga Umiejętnością nakładającą Siłę [Oparzenie] lub Szczególne Oparzenie albo Umiejętnością Grzechu Zazdrości, nakłada dodatkowo Siłę [Oparzenie] równą połowie liczby Monet tej Umiejętności na cel  
(zaokrąglone w górę, 3 razy na turę)
