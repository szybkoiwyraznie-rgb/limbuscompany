# Limbus Company — Rodion: E.G.O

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

| Karta                    | Podtytuł                     |
| ------------------------ | ---------------------------- |
| To, co Rzucone           | Podstawowe E.G.O Rodion      |
| Płomień Czwartej Zapałki | Wyłączny Sprzęt E.G.O Rodion |
| Lodowa Goleń             | Wyłączny Sprzęt E.G.O Rodion |
| Wrząca Korozja           | Wyłączny Sprzęt E.G.O Rodion |
| Egzekucja                | Wyłączny Sprzęt E.G.O Rodion |
| Krwawe Pożądanie         | Wyłączny Sprzęt E.G.O Rodion |
| Gwóźdź Klątwy            | Wyłączny Sprzęt E.G.O Rodion |
| Wyznaczony Sąd           | Wyłączny Sprzęt E.G.O Rodion |
| W Łunę Zachodu           | Wyłączny Sprzęt E.G.O Rodion |
| Lustrzany Dotyk          | Wyłączny Sprzęt E.G.O Rodion |

## Karty

### To, co Rzucone
ZAYIN · Standard

*Podstawowe E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie mogłam wszystkiego cofnąć…

#### Przebudzenie: To, co Rzucone

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         10 |        +13 |      1 |           +0 |    1 |
|          3 | Pycha  | Slash |         15 |        +13 |      1 |           +0 |    1 |

*Od ulepszenia 1:* jeżeli cel ma 50%+ HP, zadaje +10% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 2 Krwawienia

*Od ulepszenia 3:* jeżeli cel ma 50%+ HP, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 4 Krwawienia

*Od ulepszenia 4:* jeżeli cel ma 50%+ HP, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 4 Krwawienia  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje +2 wydajności odzysku SP  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje -2 wydajności utraty SP

#### Pasywka: Zerwanie

+1 [Wydajność Leczenia Poczytalności], -1 [Wydajność Spadku Poczytalności]

### Płomień Czwartej Zapałki
HE · Spopielona Dziewczynka · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gdyby gorący płomień mógł roztopić serce…
- **Erozja E.G.O:** Na węgiel… na węgiel…

#### Przebudzenie: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         33 |        −18 |      1 |           +3 |    1 |
|          3 | Gniew  | Slash |         38 |        −18 |      1 |           +3 |    1 |
|          4 | Gniew  | Slash |         38 |        −18 |      1 |           +3 |    3 |
|          5 | Gniew  | Slash |         38 |        −13 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 3 Kruchości Gniewu

*Od ulepszenia 5:* zadaje +5% obrażeń za każdy 1 najwyższego Rezonansu (maks. 30%)  
[Koniec Ataku] następnej tury zyskuje 1 [Wzrost Mocy Gniewu] i 1 [Wzrost Obrażeń Gniewu]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] [Oparzenie] 6 Oparzenia  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 3 [Wrażliwość na Gniew]

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         28 |        −18 |      1 |           +3 |    3 |
|          3 | Gniew  | Slash |         33 |        −18 |      1 |           +3 |    3 |
|          4 | Gniew  | Slash |         33 |        −18 |      1 |           +3 |    5 |
|          5 | Gniew  | Slash |         38 |        −18 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 3 Kruchości Gniewu

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +5% obrażeń za każdy 1 najwyższego Rezonansu (maks. 30%)  
[Przegrane Starcie] Moc Bazowa -18  
[Koniec Ataku] następnej tury zyskuje 2 [Wzrost Mocy Gniewu] i 1 [Wzrost Obrażeń Gniewu]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] [Oparzenie] 10 Oparzenia  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 3 [Wrażliwość na Gniew]

#### Pasywka: Iskra płomienia

po pokonaniu wroga z [Oparzenie] odzyskuje HP równe (Rezonansowi Absolutnemu Gniewu)% Maks. HP

#### Pasywka: Iskra płomienia (wersja rozszerzona)

*Skrót: nakłada [Wrażliwość na Gniew] odzyskuje HP po spełnieniu warunków*

na początku Walki jeżeli został aktywowany Rezonans Absolutny Gniewu, przy wygranej Walce nakłada 1 [Wrażliwość na Gniew] na główny cel (1 raz na turę)  
  
po pokonaniu wroga z [Oparzenie] odzyskuje HP równe (Rezonansowi Gniewu)% Maks. HP (maks. 12%)

### Lodowa Goleń
TETH · Baba Jaga · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W końcu nie można ciągle marznąć.
- **Erozja E.G.O:** Jak zamarzniesz… to już nic nie boli.

#### Przebudzenie: Lodowa Goleń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         13 |        +15 |      1 |           +1 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +15 |      1 |           +1 |    3 |

*Od ulepszenia 1:* jeżeli HP celu wynosi 50% lub więcej, zadaje +10% obrażeń  
Moneta 1: [Trafienie Awersem] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Zatonięcia

*Od ulepszenia 3:* jeżeli HP celu wynosi 50% lub więcej, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika Zatonięcia

*Od ulepszenia 4:* jeżeli HP celu wynosi 50% lub więcej, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
[Przy Trafieniu] nakłada +5 Licznika [Zatonięcie]

#### Erozja: Lodowa Goleń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         17 |         +6 |      1 |           +1 |    1 |
|          3 | Przygnębienie | Hit |         21 |         +6 |      1 |           +1 |    1 |
|          4 | Przygnębienie | Hit |         21 |         +6 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
jeżeli HP celu wynosi 50% lub więcej, +10% obrażeń  
Moneta 1: [Trafienie Awersem] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada +4 Licznika Zatonięcia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
jeżeli HP celu wynosi 50% lub więcej, +30% obrażeń  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] nakłada +6 Licznika [Zatonięcie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
jeżeli HP celu wynosi 50% lub więcej, +30% obrażeń  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] nakłada 10 [Zatonięcie]  
[Przy Trafieniu] nakłada +8 Licznika [Zatonięcie]

#### Pasywka: Chłód

przy trafieniu wroga, na którego nałożono 5+ [Zatonięcie], następnej tury nakłada 1 [Spętanie] i 1 [Spadek Mocy Ataku]  
(3 razy na wroga)

### Wrząca Korozja
TETH · Wędrowna Perła · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mocno się klei… nie ma szans, żebyś uniknął!
- **Erozja E.G.O:** Hmm… Fe, niedobre. Szkoda nawet robić z tego perłę!

#### Przebudzenie: Wrząca Korozja

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |         20 |         +5 |      1 |           +1 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada +3 Licznika Trzęsienia  
Moneta 1: [Trafienie Awersem] następnej tury nakłada 2 Bind

*Od ulepszenia 3:* [Przed Atakiem] jeżeli główny cel ataku ma 50%+ Maks. HP, Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 3 Trzęsienia i +5 Licznika Trzęsienia  
Moneta 1: [Trafienie Awersem] następnej tury nakłada 2 Bind  
Moneta 1: [Trafienie Awersem] Wybuch Drżenia

*Od ulepszenia 4:* [Przed Atakiem] jeżeli główny cel ataku ma 50%+ Maks. HP, Waga Ataku +1;  
jeżeli ma 75%+ Maks. HP, dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 3 Trzęsienia i +7 Licznika Trzęsienia  
Moneta 1: [Trafienie Awersem] następnej tury nakłada 2 Bind  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

#### Erozja: Wrząca Korozja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         27 |        −10 |      1 |           +1 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] jeżeli główny cel ataku ma 50%+ Maks. HP, Waga Ataku +1  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 3 zmniejszenia Poziomu Obrony  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] jeżeli główny cel ataku ma 50%+ Maks. HP, Waga Ataku +1;  
jeżeli ma 75%+ Maks. HP, dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 5 zmniejszenia Poziomu Obrony  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

#### Pasywka: Lepki brud

przy trafieniu Monetą na Wierzch Umiejętnością Przebicia nakłada 1 [Spętanie] (maks. 2 razy na turę)

### Egzekucja
HE · Skryba Niebiańskiego Egzekutora · Standard

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zgodnie z zapisem… egzekucja zostanie wykonana.
- **Erozja E.G.O:** Tak, jak On zapisał, wszystko zostanie wykonane.

#### Przebudzenie: Egzekucja

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    1 |
|          3 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    2 |
|          4 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] następnej tury nakłada 1 Kruchości Nieczułości  
Moneta 1: [Koniec Ataku] odzyskuje HP równe 15% Maks. HP tej jednostki dla 2 innych sojuszników z najniższym aktualnym procentem HP

*Od ulepszenia 3:* Moneta 1: [Trafienie Awersem] następnej tury nakłada 1 Kruchości Nieczułości  
Moneta 1: [Koniec Ataku] odzyskuje HP równe 25% Maks. HP tej jednostki dla 2 innych sojuszników z najniższym aktualnym procentem HP  
Moneta 1: [Koniec Ataku Awersem] jeżeli cel jest Przełamany lub pokonany, nakłada Tarczę równą 10% Maks. HP tej jednostki na sojuszników, których ta jednostka leczyła

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] następnej tury nakłada 1 Kruchości Nieczułości  
Moneta 1: [Koniec Ataku] odzyskuje HP równe 30% Maks. HP tej jednostki dla 2 innych sojuszników z najniższym aktualnym procentem HP  
Moneta 1: [Koniec Ataku Awersem] jeżeli cel jest Przełamany lub pokonany, nakłada Tarczę równą 15% Maks. HP tej jednostki na sojuszników, których ta jednostka leczyła

#### Erozja: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         34 |        −12 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 15 obrażeń SP

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy HP tej jednostki niższym niż 50%, Waga Ataku +1  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 20 obrażeń SP  
Moneta 1: [Trafienie Rewersem] jeżeli cel jest Przełamany lub pokonany, odzyskuje 5 SP

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy HP tej jednostki niższym niż 50%, Waga Ataku +2  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 20 obrażeń SP  
Moneta 1: [Przy Trafieniu] jeżeli cel jest Przełamany lub pokonany, odzyskuje 7 SP

#### Pasywka: Wyrok z niebios

za każdym Przełamaniem wroga sojusznik z najniższym aktualnym procentem HP odzyskuje HP równe 4% Maks. HP tego sojusznika (1 raz na turę)

### Krwawe Pożądanie
WAW · Czerwone Buty · Walpurgisnacht - III

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tylko ja mogę tańczyć ten piękny taniec… więc gdy utnę ci kostki…!
- **Erozja E.G.O:** Ahaha! Naostrzyć to… dla jeszcze bardziej upojnej czerwieni krwi…!

#### Przebudzenie: Krwawe Pożądanie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         21 |        +12 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moc Monety +1 za każde 2 [Krwawienie] na celu (maks. 6)  
[Początek Walki] główny cel tej Umiejętności nie traci Licznika [Krwawienie] w tej turze.  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Grzechu Żądzy równe Siły [Krwawienie] celu.  
- przy Rezonansie Żądzy 4+ zadaje obrażenia równe (Siła [Krwawienie] celu x 1.2)  
(przy obliczaniu uwzględnia się Siłę [Krwawienie] tylko do 99)  
Moneta 1: [Przy Zabiciu] jeżeli ta Umiejętność lub jej efekty Monety zadały obrażenia przekraczające pozostałe HP celu, rozdziela nadwyżkę obrażeń jako stałe obrażenia między wszystkich wrogów.  
(w walkach skupionych oblicza się względem HP Rdzenia)

*Od ulepszenia 3:* Moc Monety +1 za każde 2 [Krwawienie] na celu (maks. 9)  
[Początek Walki] główny cel tej Umiejętności nie traci Licznika [Krwawienie] w tej turze.  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Grzechu Żądzy równe (Siła [Krwawienie] celu x 1.2).  
- przy Rezonansie Żądzy 4+ zadaje obrażenia równe (Siła [Krwawienie] celu x 1.5)  
- przy Rezonansie Absolutnym Żądzy 4+ zadaje obrażenia równe (Siła [Krwawienie] celu x 1.8).  
(przy obliczaniu uwzględnia się Siłę [Krwawienie] tylko do 99)  
Moneta 1: [Przy Zabiciu] jeżeli ta Umiejętność lub jej efekty Monety zadały obrażenia przekraczające pozostałe HP celu, rozdziela nadwyżkę obrażeń jako stałe obrażenia między wszystkich wrogów.  
(w walkach skupionych oblicza się względem HP Rdzenia)

*Od ulepszenia 4:* Moc Monety +1 za każde 2 [Krwawienie] na celu (maks. 13)  
[Początek Walki] główny cel tej Umiejętności nie traci Licznika [Krwawienie] w tej turze.  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Grzechu Żądzy równe (Siła [Krwawienie] celu x 1.5)  
- przy Rezonansie Żądzy 4+ zadaje obrażenia równe (Siła [Krwawienie] celu x 1.8)  
- przy Rezonansie Absolutnym Żądzy 4+ zadaje obrażenia równe (Siła [Krwawienie] celu x 2)  
(przy obliczaniu uwzględnia się Siłę [Krwawienie] tylko do 99)  
Moneta 1: [Przy Zabiciu] jeżeli ta Umiejętność lub jej efekty Monety zadały obrażenia przekraczające pozostałe HP celu, rozdziela nadwyżkę obrażeń jako stałe obrażenia między wszystkich wrogów.  
(w walkach skupionych oblicza się względem HP Rdzenia)

#### Erozja: Krwawe Pożądanie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         30 |        −11 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (liczba najwyższego Rezonansu - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada (2 + Rezonans Żądzy) [Krwawienie]  
(maks. 4 [Krwawienie] proporcjonalnie do Rezonansu)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (liczba najwyższego Rezonansu - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada (3 + Rezonans Żądzy) [Krwawienie]  
(maks. 5 [Krwawienie] proporcjonalnie do Rezonansu)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (liczba najwyższego Rezonansu - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada (4 + Rezonans Żądzy) [Krwawienie]  
(maks. 6 [Krwawienie] proporcjonalnie do Rezonansu)  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Krwawienie]

#### Pasywka: Obsesja

skrajna lewa Umiejętność tej jednostki na Pulpicie nakłada 2 razy większą Siłę [Krwawienie] (1 raz na turę)

### Gwóźdź Klątwy
HE · Obolały Miś · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, Teddy~ Powtarzaj za mną! Ta-dam!
- **Erozja E.G.O:** No, Rodia. Teraz sama zadasz ból. Hu, hu, ta-dam!

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          6 |         +8 |      2 |           −3 |    3 |
|          4 | Zazdrość | Slash |          8 |         +8 |      2 |           −3 |    3 |

*Od ulepszenia 1:* [Koniec Ataku] odzyskuje HP równe 12.5% Maks. HP tej jednostki dla siebie i 2 innych sojuszników z najniższym aktualnym procentem HP  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 2: [Trafienie Awersem] nakłada 2 [Gwóźdź]

*Od ulepszenia 3:* [Koniec Ataku] odzyskuje HP równe 12.5% Maks. HP tej jednostki dla tej jednostki i 2 innych sojuszników z najniższym aktualnym procentem HP  
- leczenie każdego leczonego celu rośnie o 2.5% HP za każde 2 negatywne efekty, jakie ten cel posiada (maks. 7.5)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 2: [Trafienie Awersem] nakłada 2 [Gwóźdź]

*Od ulepszenia 4:* [Koniec Ataku] odzyskuje HP równe 15% Maks. HP tej jednostki dla siebie i 2 innych sojuszników z najniższym aktualnym procentem HP  
- leczenie każdego leczonego celu rośnie o 2.5% HP za każdy 1 negatywny efekt, jaki ten cel posiada (maks. 10%)  
- przy Rezonansie Zazdrości 4+ wliczając tę Umiejętność, liczba leczonych sojuszników +1  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Klątwa]  
Moneta 2: [Trafienie Awersem] nakłada 3 [Gwóźdź]

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         24 |         −6 |      2 |           +0 |    3 |
|          4 | Zazdrość | Slash |         28 |         −6 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] odzyskuje HP równe 15% Maks. HP tej jednostki dla 3 innych sojuszników z najniższym aktualnym procentem HP  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 2: [Trafienie Rewersem] nakłada 2 [Gwóźdź]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] odzyskuje HP równe 15% Maks. HP tej jednostki dla 3 innych sojuszników z najniższym aktualnym procentem HP  
- każdy leczony cel zyskuje 1 [Wzrost Poziomu Ataku] do następnej tury za każde 2 negatywne efekty, jakie ten cel posiada (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 2: [Trafienie Rewersem] nakłada 2 [Gwóźdź]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] odzyskuje HP równe 20% Maks. HP tej jednostki dla 3 innych sojuszników z najniższym aktualnym procentem HP  
- każdy leczony cel zyskuje 1 [Wzrost Poziomu Ataku] do następnej tury za każdy 1 negatywny efekt, jaki ten cel posiada (maks. 3)  
- przy Rezonansie Zazdrości 4+ wliczając tę Umiejętność, liczba leczonych sojuszników +1  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] nakłada 3 [Klątwa]  
Moneta 2: [Trafienie Rewersem] nakłada 3 [Gwóźdź]

#### Pasywka: Żelazny kołek w sercu

przy nakładaniu [Krwawienie] lub Szczególnego Krwawienia na wroga Podstawową Umiejętnością Ataku, nakłada 1 [Spadek Poziomu Obrony] (1 raz na turę)  
- jeżeli cel ma [Krwawienie] lub Szczególne Krwawienie, dodatkowo nakłada 2 [Krwawienie] (1 raz na turę)  
  
jeżeli sojusznik, wliczając tę jednostkę, otrzymał bezpośrednie obrażenia HP od wroga, nakłada 1 [Klątwa] na tego wroga (2 razy na turę)

### Wyznaczony Sąd
WAW · Płonąca Księżna · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Powiesić ich i spalić. Aż nie zostanie choćby okruch kości.
- **Erozja E.G.O:** Ty? A może… ty? Ciekawe, kto spłonie z większą klasą?

#### Przebudzenie: Wyznaczony Sąd

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |          8 |         +8 |      2 |           +3 |    4 |

*Od ulepszenia 1:* [Koniec Ataku] odzyskuje HP równe 15% Maks. HP dla (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 3 sojuszników)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] [Oparzenie] 6 Oparzenia  
Moneta 1: [Przy Trafieniu] jeżeli to trafienie główne, następnej tury nakłada (1 + (Rezonans Gniewu / 3)) [Rozgrzana Klatka] na główny cel (maks. 2, zaokrąglone w dół)

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Wagi Ataku (maks. 3, zaokrąglone w dół)  
[Koniec Ataku] odzyskuje HP równe 18% Maks. HP dla (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 3 sojuszników)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] [Oparzenie] 8 Oparzenia  
Moneta 1: [Przy Trafieniu] jeżeli to trafienie główne, następnej tury nakłada (1 + (Rezonans Gniewu / 3)) [Rozgrzana Klatka] na główny cel (maks. 3, zaokrąglone w dół)

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Wagi Ataku (maks. 3, zaokrąglone w dół)  
[Koniec Ataku] odzyskuje HP równe 20% Maks. HP dla (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 3 sojuszników)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] [Oparzenie] 8 Oparzenia  
Moneta 1: [Przy Trafieniu] jeżeli to trafienie główne, następnej tury nakłada (1 + (Rezonans Gniewu / 3)) [Rozgrzana Klatka] na główny cel (maks. 3, zaokrąglone w dół)

#### Erozja: Wyznaczony Sąd

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |          8 |         +8 |      2 |           +5 |    4 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Wagi Ataku (maks. 3, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] [Oparzenie] 6 Oparzenia  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli to trafienie główne, nakłada (1 + Rezonans Gniewu) [Rozgrzana Klatka] na główny cel (maks. 3)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: zadaje +1% obrażeń głównemu celowi za każde 1 Siły [Oparzenie] głównego celu (maks. 50%)  
Moneta 2: [Przy Zabiciu] nakłada 1 [Wzrost Mocy Gniewu] i 1 [Wzrost Obrażeń Gniewu] na (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 4 sojuszników, 1 raz na Umiejętność)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Wagi Ataku (maks. 3, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] [Oparzenie] 8 Oparzenia  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli to trafienie główne, nakłada (1 + Rezonans Gniewu) [Rozgrzana Klatka] na główny cel (maks. 4)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: zadaje +1% obrażeń głównemu celowi za każde 1 Siły [Oparzenie] głównego celu (maks. 50%)  
Moneta 2: [Przy Zabiciu] nakłada 1 [Wzrost Mocy Gniewu] i 1 [Wzrost Obrażeń Gniewu] na (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 5 sojuszników, 1 raz na Umiejętność)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Wagi Ataku (maks. 3, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] nakłada 10 [Oparzenie]  
Moneta 1: [Trafienie bez Pęknięcia] nakłada +1 Licznika [Oparzenie]  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli celem jest cel główny, nakłada (1 + Rezonans Gniewu) [Rozgrzana Klatka] (maks. 5)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: zadaje +2% obrażeń głównemu celowi za każde 1 Siły [Oparzenie] głównego celu (maks. 100%)  
Moneta 2: [Przy Zabiciu] nakłada 1 [Wzrost Mocy Gniewu] i 1 [Wzrost Obrażeń Gniewu] na (1 + najwyższy Rezonans) sojuszników z najniższym aktualnym procentem HP (maks. 6 sojuszników, 1 raz na Umiejętność)

#### Pasywka: Ognista zabawa

po pokonaniu celu posiadającego 10+ Licznika [Oparzenie] rozdziela Licznik [Oparzenie] celu między wszystkich wrogów i odzyskuje 8 SP (w walkach skupionych rozdziela między wszystkie Części; maks. 3 na cel, uruchamia się 2 razy na turę)  
- przy maksymalnym SP zamiast tego odzyskuje 5 SP dla 1 sojusznika z najniższym SP

### W Łunę Zachodu
ZAYIN · Wędrowiec Zmierzchu · Season 7: Kumo no ito · oti on akA [Nocne Zamiatanie]

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wiem, ciężko było tu dotrzeć, co? Odpocznij chwilkę. Sam widok cię rozgrzeje.
- **Erozja E.G.O:** Wyglądasz na zabieganego… Mówię, odpocznij chwilę, no? Patrz, te maluchy tak się rwą, żeby iść z tobą, że aż nie mogą usiedzieć.

#### Przebudzenie: W Łunę Zachodu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         15 |         +7 |      1 |           −1 |    3 |
|          3 | Żądza  | Hit |         16 |         +7 |      1 |           −1 |    3 |
|          4 | Żądza  | Hit |         16 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o 5% Maks. HP i nakłada 2 [Cynobrowa Ćma] na tych sojuszników (minimalna ilość leczonego HP: 1)  
- liczba leczonych sojuszników rośnie o (Rezonans Żądzy - 1) (maks. 2 sojuszników)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]

*Od ulepszenia 3:* [Przy Użyciu] Moc Walce +1 za każde 6 (suma [Oparzenie] i [Krwawienie]) na wszystkich celach (maks. 2)  
[Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o 8% Maks. HP i nakłada 2 [Cynobrowa Ćma] na tych sojuszników (minimalna ilość leczonego HP: 1)  
- liczba leczonych sojuszników rośnie o (Rezonans Żądzy - 1) (maks. 2 sojuszników)  
- jeżeli leczony sojusznik ma wyposażoną Umiejętność Żądzy, dodatkowo odzyskuje 3 SP  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Moc Walce +1 za każde 6 (suma [Oparzenie] i [Krwawienie]) na wszystkich celach (maks. 2)  
[Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o 10% Maks. HP i nakłada 2 [Cynobrowa Ćma] na tych sojuszników (minimalna ilość leczonego HP: 1)  
- liczba leczonych sojuszników rośnie o (Rezonans Żądzy - 1) (maks. 2 sojuszników)  
- jeżeli leczony sojusznik ma wyposażoną Umiejętność Żądzy, dodatkowo odzyskuje 6 SP  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 1: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Gniew] i 1 [Wrażliwość na Żądzę] trafionemu celowi

#### Erozja: W Łunę Zachodu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         22 |         −6 |      2 |           +0 |    3 |
|          3 | Żądza  | Hit |         24 |         −6 |      2 |           +0 |    3 |
|          4 | Żądza  | Hit |         24 |         −5 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zadaje +5% obrażeń za każde 4 (suma [Oparzenie] i [Krwawienie]) na wszystkich celach (maks. 15%)  
[Przed Atakiem] Moc Bazowa -6 za każdą zniszczoną Monetę (maks. -12)  
[Koniec Ataku] rozdziela 3 razy po 1 [Cynobrowa Ćma] między losowych sojuszników  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 1: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Gniew] trafionemu celowi (1 raz na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Żądzę] trafionemu celowi (1 raz na turę)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zadaje +5% obrażeń za każde 4 (suma [Oparzenie] i [Krwawienie]) na wszystkich celach (maks. 15%)  
- przy Rezonansie Absolutnym Gniewu lub Rezonansie Absolutnym Żądzy dodatkowo zadaje +10% obrażeń  
[Przed Atakiem] Moc Bazowa -6 za każdą zniszczoną Monetę (maks. -12)  
[Koniec Ataku] rozdziela 1 [Cynobrowa Ćma] 4 razy między losowych sojuszników  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 1: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Gniew] trafionemu celowi (1 raz na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Żądzę] trafionemu celowi (1 raz na turę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zadaje +10% (maks. 30%) obrażeń za każde 4 (suma [Oparzenie] i [Krwawienie]) na wszystkich celach  
- przy Rezonansie Absolutnym Gniewu lub Rezonansie Absolutnym Żądzy dodatkowo zadaje +20% obrażeń  
[Przed Atakiem] Moc Bazowa -5 (maks. -10) za każdą zniszczoną Monetę  
[Koniec Ataku] rozdziela 1 [Cynobrowa Ćma] 5 razy między losowych sojuszników  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 2  
Moneta 1: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Gniew] trafionemu celowi (1 raz na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Koniec Ataku Tej Monety] następnej tury nakłada 1 [Wrażliwość na Żądzę] trafionemu celowi (1 raz na turę)

#### Pasywka: Czym ćma różni się od motyla

jeżeli skrajna lewa Podstawowa Umiejętność Ataku tej jednostki na Pulpicie jest Umiejętnością Gniewu lub Żądzy, na koniec ataku zadaje 1 losowemu wrogowi 30% obrażeń zadanych głównemu celowi tą Umiejętnością jako obrażenia odpowiadającego Grzechu (maks. 30 obrażeń; w walkach skupionych per Część)  
  
jeżeli tym efektem zadała maksymalne możliwe obrażenia, następnej tury zyskuje 1 zwiększenia zadawanych obrażeń odpowiadającego Grzechu, a powyższy efekt nie może się uruchomić przez 2 tury

### Lustrzany Dotyk
TETH · Błądzące Serce · Season 8: Punctum

*Wyłączny Sprzęt E.G.O Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zbiorę wszystkie serca, które od ciebie odeszły i zabłądziły, przytulę je… i zabiorę w moją pustą ułudę.
- **Erozja E.G.O:** Muszę złapać… chwycić w dłonie… cokolwiek, zanim zupełnie opustoszeję!

#### Przebudzenie: Lustrzany Dotyk

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         11 |         +4 |      3 |           +2 |    3 |

*Od ulepszenia 1:* Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 2)  
[Przed Atakiem] zyskuje (2 + najwyższy Rezonans) [Oddech] (maks. 8)  
[Przed Atakiem] zyskuje +2 Licznika [Oddech]  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 3)  
[Przed Atakiem] zyskuje (3 + najwyższy Rezonans) [Oddech] (maks. 8)  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 4)  
[Przed Atakiem] zyskuje (4 + najwyższy Rezonans) [Oddech] (maks. 8)  
[Przed Atakiem] zyskuje +4 Licznika [Oddech]  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Drżenie] celu o 3  
Moneta 3: [Przy Trafieniu] nakłada 2 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Erozja: Lustrzany Dotyk

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         23 |         −4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 2)  
[Przed Atakiem] zyskuje (2 + najwyższy Rezonans) [Oddech] (maks. 10)  
[Przed Atakiem] zyskuje +2 Licznika [Oddech]  
[Przed Atakiem] Moc Bazowa -4 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] przy 10+ Licznika [Oddech] zużywa 4 Licznika [Oddech] i zadaje +20% obrażeń krytycznych głównemu celowi  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 3)  
[Przed Atakiem] zyskuje (3 + najwyższy Rezonans) [Oddech] (maks. 10)  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] Moc Bazowa -4 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] przy 10+ Licznika [Oddech] zużywa 4 Licznika [Oddech] i zadaje +30% obrażeń krytycznych głównemu celowi  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 6 (Siła [Oddech] tej jednostki + Siła [Drżenie] głównego celu) (maks. 4)  
[Przed Atakiem] zyskuje (4 + najwyższy Rezonans) [Oddech] (maks. 10)  
[Przed Atakiem] zyskuje +4 Licznika [Oddech]  
[Przed Atakiem] Moc Bazowa -4 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] przy 10+ Licznika [Oddech] zużywa 4 Licznika [Oddech] i zadaje +40% obrażeń krytycznych głównemu celowi  
[Koniec Ataku] rozdziela (1 + najwyższy Rezonans) Liczników [Pęknięcie Zmysłów] między losowych celów ataku, po 1 na raz (maks. 5)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] jeżeli cel ma 4+ Licznika [Drżenie], wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Ataku]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Pasywka: Rozszczepiony dotyk

gdy ta jednostka zyskuje Siłę lub Licznik [Oddech], zyskuje +1 Licznika [Oddech] (2 razy na turę)  
  
jeżeli ta jednostka jest [Tożsamość Oddechu] lub [Tożsamość Drżenia], Podstawowe Umiejętności z bazową Wagą Ataku 1 lub typu [Ostrzał Bez Celowania] zadają +10% obrażeń  
  
na koniec ataku jeżeli cel jest Przełamany lub pokonany, następnej tury rozdziela 1/3 Siły [Drżenie] celu między innych losowych wrogów (zaokrąglone w górę; w walkach skupionych per Część)  
- nie kumuluje się z efektami Prezentu E.G.O „Lustrzana Dotykowa Synestezja”
