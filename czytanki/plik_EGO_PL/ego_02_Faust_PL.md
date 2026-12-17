# Limbus Company — Faust: E.G.O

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

| Karta                      | Podtytuł                    |
| -------------------------- | --------------------------- |
| Emiter Wyobrażeń           | Podstawowe E.G.O Faust      |
| Wodny Pęcherz              | Wyłączny Sprzęt E.G.O Faust |
| Gwóźdź Klątwy              | Wyłączny Sprzęt E.G.O Faust |
| Słup Telegraficzny         | Wyłączny Sprzęt E.G.O Faust |
| 9:2                        | Wyłączny Sprzęt E.G.O Faust |
| Wieczność                  | Wyłączny Sprzęt E.G.O Faust |
| Pętla                      | Wyłączny Sprzęt E.G.O Faust |
| Ból w Piersi               | Wyłączny Sprzęt E.G.O Faust |
| Rozkaz: Stopienie          | Wyłączny Sprzęt E.G.O Faust |
| Gwiazda Płomiennego Kwiatu | Wyłączny Sprzęt E.G.O Faust |
| Dziura                     | Wyłączny Sprzęt E.G.O Faust |

## Karty

### Emiter Wyobrażeń
ZAYIN · Standard

*Podstawowe E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Faust zna wszystkie wyniki.

#### Przebudzenie: Emiter Wyobrażeń

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +4 |      1 |           −3 |    3 |
|          3 | Pycha  | Hit |         19 |         +4 |      1 |           −3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Koniec Ataku] odzyskuje 8 SP dla 4 sojuszników z najniższym SP

*Od ulepszenia 3:* Moneta 1: [Koniec Ataku] odzyskuje 10 SP dla 4 sojuszników z najniższym SP

*Od ulepszenia 4:* Moneta 1: [Koniec Ataku] odzyskuje 12 SP dla 4 sojuszników z najniższym SP

#### Pasywka: Znużenie

Jeżeli wróg zostaje Przełamany podczas ataku tej jednostki, nakłada +2 [Wydajność Leczenia Poczytalności] następnej tury na sojusznika z najniższym SP (maks. 3 razy na turę)

### Wodny Pęcherz
HE · Bezgłowa Ryba · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ta bitwa zakończy się zwycięstwem.
- **Erozja E.G.O:** Choćbym miała zwrócić wszystko…

#### Przebudzenie: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         14 |         +8 |      1 |           −1 |    5 |
|          3 | Przygnębienie | Hit |         16 |         +8 |      1 |           −1 |    5 |

*Od ulepszenia 1:* Moneta 1: [Koniec Ataku] wszyscy sojusznicy odzyskują 10 SP  
Moneta 1: [Koniec Ataku] leczy wszystkich sojuszników o 10% Maks. HP

*Od ulepszenia 3:* Moneta 1: [Koniec Ataku] wszyscy sojusznicy odzyskują 15 SP  
Moneta 1: [Koniec Ataku] leczy wszystkich sojuszników o 15% Maks. HP

*Od ulepszenia 4:* Moneta 1: [Koniec Ataku] wszyscy sojusznicy odzyskują 15 SP  
Moneta 1: [Koniec Ataku] leczy wszystkich sojuszników o 15% Maks. HP  
Moneta 1: [Koniec Ataku Awersem] wszyscy sojusznicy odzyskują 10 SP

#### Erozja: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         27 |        −14 |      1 |           −1 |    5 |
|          3 | Przygnębienie | Hit |         29 |        −14 |      1 |           −1 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] zadaje 10 obrażeń SP  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Mocy Ataku

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] zadaje 20 obrażeń SP  
Moneta 1: [Przy Trafieniu] nakłada 2 [Spadek Mocy Ataku] następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] zadaje 20 obrażeń SP  
Moneta 1: [Trafienie Rewersem] zadaje 10 obrażeń SP  
Moneta 1: [Przy Trafieniu] nakłada 2 [Spadek Mocy Ataku] następnej tury

#### Pasywka: Otulający płyn

Na początku tury nakłada 2 [Ochrona] na sojusznika z najniższym HP (wliczając tę jednostkę)

### Gwóźdź Klątwy
TETH · Obolały Miś · Standard

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Aż do najgłębszego… zakątka serca… niech się wbije…
- **Erozja E.G.O:** Chodź tu… przytulę cię mocno…

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         14 |        +10 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         16 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość na Zazdrość]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 3 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość na Zazdrość]  
Moneta 1: [Trafienie Awersem] nakłada 3 [Klątwa]

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 3 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość na Zazdrość]  
Moneta 1: [Trafienie Awersem] nakłada 3 [Klątwa]  
Moneta 1: [Trafienie Awersem] nakłada 3 Gwoździe  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Klątwa], zadaje +50% obrażeń

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         18 |         +4 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         20 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość na Zazdrość]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 3 [Wrażliwość na Zazdrość]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Klątwa]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Przebicie  
Moneta 1: [Przy Trafieniu] nakłada 3 [Wrażliwość na Zazdrość]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Klątwa]  
Moneta 1: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Klątwa], zadaje +50% obrażeń

#### Pasywka: Boli!

zadaje +10% obrażeń za każdy rodzaj negatywnego efektu na tej jednostce (maks. 50%)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Standard

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ładunek piorunowy: maksimum.

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         20 |         +6 |      1 |           +2 |    1 |
|          3 | Zazdrość | Penetrate |         22 |         +6 |      1 |           +2 |    1 |
|          4 | Zazdrość | Penetrate |         22 |         +6 |      1 |           +2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu  
Moneta 1: [Przy Trafieniu] zyskuje +5 Licznika [Ładunek]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu  
Moneta 1: [Przy Trafieniu] zyskuje +7 Licznika [Ładunek]  
Moneta 1: [Trafienie Awersem] następnej tury nakłada na 2 losowych sojuszników 1 Wzrostu Mocy Zazdrości i 1 Pośpiechu

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu  
Moneta 1: [Koniec Ataku] zyskuje +7 Licznika [Ładunek]  
Moneta 1: [Koniec Ataku Awersem] następnej tury nakłada na 2 losowych sojuszników 1 Wzrostu Mocy Zazdrości i 1 Pośpiechu, a ta jednostka zyskuje +3 Licznika [Ładunek]

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |        +10 |      1 |           +2 |    1 |
|          3 | Zazdrość | Penetrate |         24 |        +10 |      1 |           +2 |    1 |
|          4 | Zazdrość | Penetrate |         24 |        +10 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Przy Trafieniu] zyskuje +7 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Trafienie Rewersem] nakłada 2 [Paraliż] i 2 [Spętanie] na 2 losowe jednostki następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Koniec Ataku] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Koniec Ataku Rewersem] nakłada 2 [Paraliż] i 2 [Spętanie] na 2 losowe jednostki następnej tury, zyskuje +3 Licznika [Ładunek]

#### Pasywka: Adaptacyjne wyładowanie

Jeżeli ta jednostka posiada [Ładunek], zadaje +2% obrażeń za każdy Licznika [Ładunek].  
Umiejętności zużywają -2 Licznika [Ładunek].

### 9:2
TETH · Prorok ze Skóry · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zapis dobiegł końca. Pozostaje jedynie… cię wyzwolić.
- **Erozja E.G.O:** Prawda, prawda jest tuż przede mną… Hihi, hihihi, hihi!!!

#### Przebudzenie: 9:2

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         18 |         +8 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 3:* [Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) Waga Ataku +1  
Moneta 1: [Trafienie Awersem] nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 4:* [Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) Waga Ataku +1  
przy 6+ (najwyższym Rezonansie Absolutnym Żądzy) dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 5:* Potrzebny do użycia tej Umiejętności zasób E.G.O Obżarstwa zmniejsza się o 1  
[Przed Atakiem] przy 4+ (najwyższego Rezonansu) Waga Ataku +1  
przy 6+ (najwyższego Rezonansu) dodatkowo Waga Ataku +1  
  
[Przed Atakiem] +5% obrażeń za każde 1 (suma Siły [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 100%)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada 5 [Spadek Poziomu Obrony]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 [Spadek Poziomu Obrony] (maks. 5; ten efekt nie obniża Siły [Oparzenie] celu poniżej 1)  
- jeżeli cel ma mniej niż 10 Siły [Oparzenie], ta jednostka może użyć nadmiaru własnej Siły [Oparzenie] ponad 30 do powyższego efektu

#### Erozja: 9:2

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         28 |        −12 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Trafienie Rewersem] nakłada 4 [Oparzenie]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) Waga Ataku +1  
Moneta 1: [Trafienie Rewersem] nakłada 2 Spętania następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) Waga Ataku +1  
przy 6+ (najwyższym Rezonansie Absolutnym Żądzy) dodatkowo Waga Ataku +1  
Moneta 1: [Trafienie Rewersem] nakłada 2 Spętania następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 Obniżenia Poziomu Obrony (maks. 10)

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Potrzebny do użycia tej Umiejętności zasób E.G.O Obżarstwa zmniejsza się o 1  
[Przed Atakiem] przy 4+ (najwyższego Rezonansu) Waga Ataku +1  
przy 6+ (najwyższego Rezonansu) dodatkowo Waga Ataku +1  
  
[Przed Atakiem] +6% obrażeń za każde 1 (suma Siły [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 120%)  
[Przegrane Starcie] Moc Bazowa -10  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 4 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada 5 [Spadek Poziomu Obrony]  
Moneta 1: [Przy Trafieniu] zamienia 2 [Oparzenie] celu na 1 [Spadek Poziomu Obrony] (maks. 5; ten efekt nie obniża Siły [Oparzenie] celu poniżej 1)  
- jeżeli cel ma mniej niż 10 Siły [Oparzenie], ta jednostka może użyć nadmiaru własnej Siły [Oparzenie] ponad 30 do powyższego efektu

#### Pasywka: Płomienny miecz

Przy trafieniu awersem Umiejętności Grzechu Żądzy nakłada 1 [Oparzenie] na cel (maks. 6 razy na turę)

#### Pasywka: Płomienny miecz

Przy trafieniu awersem Umiejętności Gniewu lub Żądzy nakłada 1 [Oparzenie] (maks. 6 razy na turę)  
- jeżeli Siła [Oparzenie] celu jest na maksimum, zamiast tego nakłada 1 [Spadek Poziomu Obrony]  
  
Przy użyciu Umiejętności Podstawowej Obżarstwa zyskuje 1 zasób E.G.O Obżarstwa (1 raz na turę)

### Wieczność
WAW · Kaczka Czasu · Season 4: Clear All Cathy [Czas Zabijania Czasu]

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jak też pan mnie widzi? Czy odpowiedź kryje się w sprężynie czasu?
- **Erozja E.G.O:** Właśnie tak. Bezruch. W zatrzymanym czasie. Na wieki.

#### Przebudzenie: Wieczność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          4 |         +5 |      4 |           +0 |    1 |

*Od ulepszenia 1:* Jeżeli Prędkość celu jest niższa niż tej jednostki, zadaje +(2,5 x (różnica Prędkości))% obrażeń (maks. 25%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada Siłę [Drżenie] równą najwyższemu Rezonansowi (maks. 5)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

*Od ulepszenia 3:* Jeżeli Prędkość celu jest niższa niż tej jednostki, zadaje +(3,5 x (różnica Prędkości))% obrażeń (maks. 35%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada Siłę [Drżenie] równą najwyższemu Rezonansowi (maks. 5)  
- jeżeli najwyższy Rezonans to Rezonans Absolutny Lenistwa, nakłada Licznik [Drżenie] równy nałożonej Sile [Drżenie] (maks. 5)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

*Od ulepszenia 4:* Jeżeli Prędkość celu jest niższa niż tej jednostki, zadaje +(5 x (różnica Prędkości))% obrażeń (maks. 50%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada Siłę [Drżenie] równą (2 x (najwyższy Rezonans)) (maks. 10)  
- jeżeli najwyższy Rezonans to Rezonans Absolutny Lenistwa, nakłada Licznik [Drżenie] równy nałożonej Sile [Drżenie] (maks. 10)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] nakłada 10 [Drżenie] i +10 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 1: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

#### Erozja: Wieczność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         36 |        −12 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Jeżeli Prędkość głównego celu ataku jest niższa niż tej jednostki, zadaje +(1,5 x (różnica Prędkości))% obrażeń (maks. 12%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada 3 Siły [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i +3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Jeżeli Prędkość głównego celu ataku jest niższa niż tej jednostki, zadaje +(2 x (różnica Prędkości))% obrażeń (maks. 16%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada Siłę [Drżenie] równą najwyższemu Rezonansowi (maks. 4)  
- [Przed Atakiem] jeżeli najwyższy Rezonans to Rezonans Absolutny Lenistwa, nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i +3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Jeżeli Prędkość głównego celu ataku jest niższa niż tej jednostki, zadaje +(2,5 x (różnica Prędkości))% obrażeń (maks. 20%)  
[Przed Atakiem] przy 3+ najwyższego Rezonansu nakłada Siłę [Drżenie] równą najwyższemu Rezonansowi (maks. 5)  
- [Przed Atakiem] jeżeli najwyższy Rezonans to Rezonans Absolutny Lenistwa, nakłada Licznik [Drżenie] równy nałożonej Sile [Drżenie] (maks. 5)  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wyzwala [Splątanie Amplitudy] w [Drżenie - Wieczność]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] następnej tury zmniejsza o połowę Maksymalną Prędkość celu

#### Pasywka: Upływający czas

Gdy ta jednostka wywołuje [Wybuch Drżenia] na wrogu Umiejętnością, następnej tury zyskuje 1 [Pośpiech]. (maks. 4 razy na turę, licząc Umiejętności E.G.O)

### Pętla
TETH · Łowczyni Róż · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zgodnie z opowieścią, która została już spisana. Proszę dać się pochwycić, jak nakazuje logika.
- **Erozja E.G.O:** Precz ode mnie…! Jabłko… gdzie schowałeś jabłko?

#### Przebudzenie: Pętla

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |          4 |         +2 |      3 |           +0 |    1 |
|          4 | Obżar. | Slash |          4 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 1:* +1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

*Od ulepszenia 3:* jeżeli suma Prędkości tej jednostki i celu wynosi 6+, +1 do Mocy Monety  
+1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 2 [Pośpiech]  
[Przed Atakiem] przy 4+ Rezonansu Obżarstwa lub Żądzy, zyskuje +1 Wagi Ataku  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

*Od ulepszenia 4:* jeżeli suma Prędkości tej jednostki i celu wynosi 6+, +1 do Mocy Monety  
+1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 2 [Pośpiech]  
[Przed Atakiem] przy 4+ najwyższego Rezonansu, +1 do Wagi Ataku  
- jeżeli to Rezonans Obżarstwa, +1 do Wagi Ataku  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

#### Erozja: Pętla

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |          4 |         +3 |      3 |           +0 |    3 |
|          4 | Obżar. | Slash |          4 |         +4 |      3 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Pętla]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli suma Prędkości tej jednostki i celu wynosi 6+, +1 do Mocy Monety  
+1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 2 [Pośpiech]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Pętla]  
Moneta 3: [Przy Trafieniu] zadaje +2% obrażeń za każdy 1 [Rozerwanie] celu (maks. 30%)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli suma Prędkości tej jednostki i celu wynosi 6+, +1 do Mocy Monety  
+1 do Mocy Monety za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 2 [Pośpiech]  
[Koniec Ataku] jeżeli cel zostaje Przełamany lub pokonany, następnej tury zyskuje 1 [Wzrost Mocy Obżarstwa]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Pętla]  
Moneta 3: [Przy Trafieniu] zadaje +2% obrażeń za każdy 1 [Rozerwanie] celu (maks. 60%)

#### Pasywka: Rozrastająca się pętla

Koniec Ataku: jeżeli cel zostaje Przełamany lub pokonany, nakłada +1 Licznika [Rozerwanie] na 2 losowych wrogów (1 raz na turę; nie kumuluje się; w walkach skupionych na 2 losowe Części)

### Ból w Piersi
HE · Śpiwór Minionych Dni · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Pamięta pan chwilę, gdy po raz pierwszy mógł pan swobodnie odetchnąć? Dla mnie… to właśnie teraz.
- **Erozja E.G.O:** Proszę wziąć głęboki wdech… Bo będzie to ostatni oddech.

#### Przebudzenie: Ból w Piersi

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          6 |         +5 |      2 |           +2 |    3 |
|          4 | Pycha  | Penetrate |          8 |         +5 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 4)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] następnej tury

*Od ulepszenia 3:* [Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 6)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] następnej tury  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: +(Siła [Oddech] + Licznik [Oddech])% obrażeń krytycznych (maks. 20%)

*Od ulepszenia 4:* [Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 6)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] następnej tury  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: +(Siła [Oddech] + Licznik [Oddech])% obrażeń krytycznych (maks. 40%)

#### Erozja: Ból w Piersi

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         20 |         −8 |      2 |           +2 |    3 |
|          4 | Pycha  | Penetrate |         24 |         −8 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy Sile [Oddech] poniżej 20 zyskuje Siłę [Oddech] do 20 i traci HP równe (zyskana Siła [Oddech] x 2)% Maks. HP  
- ten efekt nie powoduje Przełamania ani śmierci  
[Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 4)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] oraz 1 [Wzrost Obrażeń Pychy] następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy Sile [Oddech] poniżej 20 zyskuje Siłę [Oddech] do 20 i traci HP równe (zyskana Siła [Oddech] x 2)% Maks. HP  
- ten efekt nie powoduje Przełamania ani śmierci  
[Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 6)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] oraz 1 [Wzrost Obrażeń Pychy] następnej tury  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: +(Siła [Oddech] + Licznik [Oddech])% obrażeń krytycznych (maks. 20%)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy Sile [Oddech] poniżej 20 zyskuje Siłę [Oddech] do 20 i traci HP równe (zyskana Siła [Oddech] x 2)% Maks. HP  
- ten efekt nie powoduje Przełamania ani śmierci  
[Przed Atakiem] nakłada wszystkim sojusznikom Siłę [Oddech] równą (najwyższemu Rezonansowi) (maks. 6)  
- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Oddech] jednostkom objętym i nakłada na nie 1 [Przyspieszony Wydech] oraz 1 [Wzrost Obrażeń Pychy] następnej tury  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: +(Siła [Oddech] + Licznik [Oddech])% obrażeń krytycznych (maks. 40%)

#### Pasywka: Oddech

Początek tury następnej po użyciu tej Umiejętności E.G.O: zyskuje 1 [Nebulizer α] (1 raz na turę)  
- ta wartość kumuluje się przez całą walkę  
  
Początek walki: zyskuje 1 [Nebulizer α] za każde nałożenie 10 Liczników [Oddech] na sojuszników objętych efektami [Nebulizer α]  
  
Koniec tury: leczy (najwyższy Rezonans) sojuszników o ([Nebulizer α] Stos)% HP, zaczynając od sojuszników z najniższym procentem HP (maks. 6)  
- jeżeli leczona jednostka ma 20+ Siły [Oddech], wywołuje leczenie 1 dodatkowy raz

### Rozkaz: Stopienie
HE · Kal'tsit · Collaboration - Limited

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Daleka podróż. W epoce, która się nie zatrzymuje, szukajcie nadziei i przyszłości. Odpowiedź znajdźcie sami.
- **Erozja E.G.O:** Wykonać rozkaz Meltdown. Idźcie po prochu, ściskając samotność, ku dalekiej, ledwie widocznej przyszłości.

#### Przebudzenie: Rozkaz: Stopienie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         14 |        +13 |      1 |           +2 |    3 |
|          4 | Obżar. | Penetrate |         17 |        +13 |      1 |           +2 |    3 |

*Od ulepszenia 1:* Jeżeli cel główny ma [Oparzenie] lub [Rozerwanie], +1 do Mocy Końcowej  
[Przed Atakiem] zadaje +1% obrażeń za każde 1 (suma Siły i Licznika [Rozerwanie] celu głównego) (maks. 15%)  
[Koniec Ataku] zyskuje 4 [Utwardzona Błona]  
[Koniec Ataku] leczy siebie i 1 sojusznika z najniższym procentem HP o 15% Maks. HP tej jednostki  
- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników  
[Koniec Ataku] leczy 10 SP dla 2 sojuszników z najniższym SP, wliczając tę jednostkę  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]

*Od ulepszenia 3:* Jeżeli cel główny ma [Oparzenie] lub [Rozerwanie], do Mocy Końcowej +2  
[Przed Atakiem] zadaje +1% obrażeń za każde 1 (suma Siły i Licznika [Rozerwanie] celu głównego) (maks. 15%)  
- jeżeli ta jednostka posiada [Utwardzona Błona], mnoży ten efekt i jego maksymalny limit x 1,5  
[Koniec Ataku] zyskuje 7 [Utwardzona Błona]  
[Koniec Ataku] leczy siebie i 1 sojusznika z najniższym procentem HP o 20% Maks. HP tej jednostki  
- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników  
[Koniec Ataku] leczy 10 SP dla 2 sojuszników z najniższym SP, wliczając tę jednostkę  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]

*Od ulepszenia 4:* Jeżeli cel główny ma [Oparzenie] lub [Rozerwanie], do Mocy Końcowej +3  
[Przed Atakiem] zadaje +1% obrażeń za każde 1 (suma Siły i Licznika [Rozerwanie] celu głównego) (maks. 25%)  
- jeżeli ta jednostka posiada [Utwardzona Błona], mnoży ten efekt i jego maksymalny limit x 2  
[Koniec Ataku] zyskuje 10 [Utwardzona Błona]  
[Koniec Ataku] leczy siebie i 1 sojusznika z najniższym procentem HP o 30% Maks. HP tej jednostki  
- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników  
[Koniec Ataku] leczy 15 SP dla 2 sojuszników z najniższym SP, wliczając tę jednostkę  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]

#### Erozja: Rozkaz: Stopienie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |          2 |         +3 |      4 |           +4 |    3 |
|          4 | Obżar. | Slash |          3 |         +4 |      4 |           +4 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku  
[Koniec Ataku] zyskuje 4 [Utwardzona Błona]  
[Koniec Ataku] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą otrzymanym obrażeniom HP z tego efektu  
- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [Utwardzona Błona] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [Wzrost Obrażeń] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Oparzenie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli cel główny ma 6+ (Siła [Rozerwanie] + Licznik [Rozerwanie]), +1 do Mocy Bazowej  
[Przed Atakiem] przy 3+ najwyższego Rezonansu zyskuje +1 Wagi Ataku  
[Koniec Ataku] zyskuje 7 [Utwardzona Błona]  
[Koniec Ataku] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą otrzymanym obrażeniom HP z tego efektu  
- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [Utwardzona Błona] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [Wzrost Obrażeń] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Oparzenie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Bazowej za każde 6 (Siła [Rozerwanie] + Licznik [Rozerwanie]) na celu głównym (maks. 2)  
[Przed Atakiem] zyskuje +1 Wagi Ataku za każde 3 najwyższego Rezonansu (maks. 2)  
[Koniec Ataku] zyskuje 10 [Utwardzona Błona]  
[Koniec Ataku] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą (otrzymanym obrażeniom HP z tego efektu x 2)  
- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [Utwardzona Błona] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [Wzrost Obrażeń] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Początek Monety] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, zadaje +30% obrażeń  
Moneta 4: [Przy Trafieniu] Nakłada 3 [Oparzenie]

#### Pasywka: Lekarz

Na początku tury leczy siebie i 1 sojusznika z najniższym procentem HP o ([Utwardzona Błona] Stos)% Maks. HP tej jednostki  
- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników z najniższym procentem HP  
- jeżeli HP leczonych jednostek wynosi 25% lub mniej albo są Przełamane, mnoży leczenie tego efektu x 1,5  
  
Na koniec tury jeżeli ostatnią Umiejętnością E.G.O użytą przez Faust w tej walce było Rozkaz: Stopienie, na koniec tury [Utwardzona Błona] traci zamiast tego tylko 1 Stos  
- ten efekt działa już w turze użycia Umiejętności E.G.O

### Gwiazda Płomiennego Kwiatu
HE · Ćma Płomiennego Kwiatu · Season 7: Kumo no ito · oti on akA [Okresowe Badania LCB]

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie mogę zabrać pana w tę gromadę gwiazd haftowaną płomieniem… ale mogę pana objąć i uczynić gwiezdnym światłem.
- **Aktywacja E.G.O:** Nie mogę zabrać pana w tę gromadę gwiazd haftowaną płomieniem…
- **Aktywacja E.G.O:** ale mogę pana objąć i uczynić gwiezdnym światłem.
- **Erozja E.G.O:** Aż dosięgniemy migotania, raz za razem…! Razem zapłoniemy.
- **Erozja E.G.O:** Aż dosięgniemy migotania,
- **Erozja E.G.O:** raz za razem…!
- **Erozja E.G.O:** Razem zapłoniemy.

#### Przebudzenie: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |          8 |         +4 |      2 |           +2 |    3 |
|          3 | Gniew  | Hit |         10 |         +4 |      2 |           +2 |    3 |
|          4 | Gniew  | Hit |         10 |         +5 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 15+ własnego [Oparzenie] następnej tury zyskuje 1 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Koniec Ataku Tej Monety] przy 15+ własnego [Oparzenie] nakłada 1 [Żar] na wszystkie cele ataku (1 raz na turę; w walkach skupionych liczone per Część)

*Od ulepszenia 3:* [Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 15+ własnego [Oparzenie] następnej tury zyskuje 1 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada [Oparzenie] równe (Rezonans Gniewu / 2) (maks. 3, zaokrąglone w dół)  
Moneta 2: [Koniec Ataku Tej Monety] przy 15+ własnego [Oparzenie] nakłada 1 [Żar] na wszystkie cele ataku (1 raz na turę; w walkach skupionych liczone per Część)

*Od ulepszenia 4:* [Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 15+ własnego [Oparzenie] następnej tury zyskuje 1 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada [Oparzenie] równe (Rezonans Gniewu / 2) (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada Licznik [Oparzenie] równy (Rezonans Gniewu / 3) (maks. 2, zaokrąglone w dół)  
Moneta 2: [Koniec Ataku Tej Monety] przy 15+ własnego [Oparzenie] nakłada 1 [Żar] na wszystkie cele ataku (1 raz na turę; w walkach skupionych liczone per Część)

#### Erozja: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         15 |         −4 |      3 |           +3 |    5 |
|          3 | Gniew  | Hit |         17 |         −4 |      3 |           +3 |    5 |
|          4 | Gniew  | Hit |         17 |         −3 |      3 |           +3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 25+ własnego [Oparzenie] następnej tury zyskuje 2 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
[Koniec Ataku] jeżeli tej jednostce brakuje 50%+ HP, odzyskuje 5 SP za każde 10 własnego [Oparzenie] (maks. 10)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Koniec Ataku Tej Monety] losowo nakłada 3 [Żar] między cele ataku (1 raz na turę, z wyłączeniem celów z maksymalną Siłą [Żar]. W walkach skupionych liczone per Część)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 25+ własnego [Oparzenie] następnej tury zyskuje 2 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
[Koniec Ataku] jeżeli tej jednostce brakuje 50%+ HP, odzyskuje 5 SP za każde 10 własnego [Oparzenie] (maks. 10)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] nakłada [Oparzenie] równe (Rezonans Gniewu / 2) (maks. 3, zaokrąglone w dół)  
Moneta 3: [Koniec Ataku Tej Monety] losowo nakłada 3 [Żar] między cele ataku (1 raz na turę, z wyłączeniem celów z maksymalną Siłą [Żar]. W walkach skupionych liczone per Część)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] +1 do Mocy Końcowej za każde 10 (suma [Oparzenie] wszystkich celów ataku i własnego [Oparzenie]) (maks. 2)  
[Koniec Ataku] zyskuje 10 [Oparzenie] i +1 Licznika [Oparzenie]  
[Koniec Ataku] przy 25+ własnego [Oparzenie] następnej tury zyskuje 2 [Wzrost Obrażeń Gniewu] (1 raz na turę)  
[Koniec Ataku] jeżeli tej jednostce brakuje 50%+ HP, odzyskuje 5 SP za każde 10 własnego [Oparzenie] (maks. 15)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 1: [Przy Trafieniu] nakłada Licznik [Oparzenie] równy (Rezonans Gniewu / 3) (maks. 2, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] nakłada [Oparzenie] równe (Rezonans Gniewu / 2) (maks. 3, zaokrąglone w dół)  
Moneta 3: [Koniec Ataku Tej Monety] losowo nakłada 6 [Żar] między cele ataku (1 raz na turę, z wyłączeniem celów z maksymalną Siłą [Żar]. W walkach skupionych liczone per Część)

#### Pasywka: Nieugaszone iskry

Ten efekt uruchamia się natychmiast po użyciu Umiejętności E.G.O  
  
za każde 10 własnego [Oparzenie] Siła [Oparzenie] nakładana wrogom efektami Umiejętności Podstawowego Ataku i efektami Monet tej jednostki +1 (maks. 2, z wyłączeniem Szczególnego Oparzenia)  
  
Po użyciu Umiejętności „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Zdegradowana Korozja】” ta jednostka nie umiera na koniec ataku tej Umiejętności; zamiast tego odzyskuje 40% całkowitego HP, a następnej tury zyskuje 2 [Wzrost Obrażeń Uderzenia] i 1 [Wzrost Obrażeń Gniewu] (wywołuje 1 raz na walkę)

### Dziura
WAW · Wydrążony Człowiek · Season 8: Punctum

*Wyłączny Sprzęt E.G.O Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Albowiem wycelowane nieszczęście zawsze w końcu dogoni. Człowiek przepadnie, pozostanie tylko szarość popiołu.
- **Aktywacja E.G.O:** Albowiem wycelowane nieszczęście zawsze w końcu dogoni. Człowiek przepadnie,
- **Aktywacja E.G.O:** pozostanie tylko szarość popiołu.
- **Erozja E.G.O:** Niezliczone spojrzenia i niezliczone kule. Kurek sam porusza się dwadzieścia cztery razy…
- **Erozja E.G.O:** Bez wytchnienia, w cieniu,
- **Erozja E.G.O:** niech lunie jak deszcz.

#### Przebudzenie: Dziura (le trou)

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          5 |         +5 |      1 |           +0 |    1 |
|          3 | Pycha  | Penetrate |          6 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Niestarciowy]  
Przy pierwszym użyciu w walce zużywa o 5 mniej SP oraz o 2 mniej zasobów E.G.O: Przygnębienia, Pychy i Zazdrości  
przy 1+ [Popielaty Pocisk] uruchamia się zamiast tego jako „Boucher un trou”  
Ta Umiejętność nie trafia wroga, nie wyzwala Umiejętności Obrony, a efekty zewnętrzne nie mogą wyzwolić jej ponownego użycia  
[Koniec Ataku] zyskuje 5 [Popielaty Pocisk]  
[Koniec Ataku] zyskuje 5 Siły [Oddech]  
[Koniec Ataku] zyskuje +3 Licznika [Oddech]  
[Koniec Ataku] zyskuje +5 Licznika [Ładunek]  
[Koniec Ataku] zyskuje 4 [Czarne Skrzydła]

*Od ulepszenia 3:* [Niestarciowy]  
Przy pierwszym użyciu w walce zużywa o 5 mniej SP oraz o 2 mniej zasobów E.G.O: Przygnębienia, Pychy i Zazdrości  
przy 1+ [Popielaty Pocisk] uruchamia się zamiast tego jako „Boucher un trou”  
Ta Umiejętność nie trafia wroga, nie wyzwala Umiejętności Obrony, a efekty zewnętrzne nie mogą wyzwolić jej ponownego użycia  
[Koniec Ataku] zyskuje 5 [Popielaty Pocisk]  
[Koniec Ataku] zyskuje 5 Siły [Oddech]  
[Koniec Ataku] zyskuje +3 Licznika [Oddech]  
[Koniec Ataku] zyskuje +5 Licznika [Ładunek]  
[Koniec Ataku] zyskuje 4 [Czarne Skrzydła]

*Od ulepszenia 4:* [Niestarciowy]  
Przy pierwszym użyciu w walce zużywa o 5 mniej SP oraz o 2 mniej zasobów E.G.O: Przygnębienia, Pychy i Zazdrości  
przy 1+ [Popielaty Pocisk] uruchamia się zamiast tego jako „Boucher un trou”  
Ta Umiejętność nie trafia wroga, nie wyzwala Umiejętności Obrony, a efekty zewnętrzne nie mogą wyzwolić jej ponownego użycia  
[Koniec Ataku] zyskuje 5 [Popielaty Pocisk]  
[Koniec Ataku] zyskuje 5 Siły [Oddech]  
[Koniec Ataku] zyskuje +3 Licznika [Oddech]  
[Koniec Ataku] zyskuje +5 Licznika [Ładunek]  
[Koniec Ataku] zyskuje 4 [Czarne Skrzydła]

#### Wymiana umiejętności: Załatać (boucher un trou)

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          4 |         +1 |      1 |           +3 |    7 |
|          3 | Pycha  | Penetrate |          5 |         +1 |      1 |           +3 |    7 |
|          4 | Pycha  | Penetrate |          5 |         +2 |      1 |           +3 |    7 |

*Od ulepszenia 1:* Efekty zewnętrzne nie mogą wyzwolić ponownego użycia tej Umiejętności  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 5)  
+2 do Mocy Starcia za każdy [Popielaty Pocisk]  
[Przed Atakiem] zużywa wszystkie [Popielaty Pocisk] i stosuje poniższe efekty:  
- za każdy zużyty [Popielaty Pocisk] zyskuje 2 Siły [Oddech], +1 Licznika [Oddech] i +2 Licznika [Ładunek]  
- za każdy zużyty [Popielaty Pocisk] zadaje +8% obrażeń  
jeżeli ta Umiejętność zużyła 5 [Popielaty Pocisk], odzyskuje 5 SP  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: Ponawia tę Monetę (zużyte [Popielaty Pocisk] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 3:* Efekty zewnętrzne nie mogą wyzwolić ponownego użycia tej Umiejętności  
zadaje +5%% obrażeń za każdą nadwyżkę Wagi Ataku ponad liczbę rzeczywistych celów (w walkach skupionych liczone per Część)  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 7)  
+2 do Mocy Starcia za każdy [Popielaty Pocisk]  
[Przed Atakiem] przy ataku na tylko 1 cel zadaje +50% obrażeń (w walkach skupionych Rdzeń z połączonymi Częściami liczą się jako 1 cel)  
[Przed Atakiem] zużywa wszystkie [Popielaty Pocisk] i stosuje poniższe efekty:  
- za każdy zużyty [Popielaty Pocisk] zyskuje 2 Siły [Oddech], +1 Licznika [Oddech] i +2 Licznika [Ładunek]  
- za każdy zużyty [Popielaty Pocisk] zadaje +8% obrażeń  
jeżeli ta Umiejętność zużyła 5 [Popielaty Pocisk], odzyskuje 5 SP  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: (Ponawia tę Monetę (zużyte [Popielaty Pocisk] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Efekty zewnętrzne nie mogą wyzwolić ponownego użycia tej Umiejętności  
zadaje +10%% obrażeń za każdą nadwyżkę Wagi Ataku ponad liczbę rzeczywistych celów (w walkach skupionych liczone per Część)  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 10)  
+2 do Mocy Starcia za każdy [Popielaty Pocisk]  
[Przed Atakiem] przy ataku na tylko 1 cel zadaje +100% obrażeń (w walkach skupionych Rdzeń z połączonymi Częściami liczą się jako 1 cel)  
[Przed Atakiem] zużywa wszystkie [Popielaty Pocisk] i stosuje poniższe efekty:  
- za każdy zużyty [Popielaty Pocisk] zyskuje 2 Siły [Oddech], +1 Licznika [Oddech] i +2 Licznika [Ładunek]  
- za każdy zużyty [Popielaty Pocisk] zadaje +8% obrażeń  
[Koniec Ataku] nakłada 5 Siły [Oddech] i +2 Licznika [Oddech] na (2 + najwyższy Rezonans) sojuszników (maks. 7 jednostek)  
jeżeli ta Umiejętność zużyła 5 [Popielaty Pocisk], odzyskuje 5 SP  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: (Ponawia tę Monetę (zużyte [Popielaty Pocisk] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

#### Erozja: Dziura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         16 |         −4 |      3 |           +3 |    7 |
|          3 | Pycha  | Penetrate |         16 |         −3 |      3 |           +3 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 5)  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 15 nadwyżkowych Liczników [Ładunek] ponad 10, zadając +(zużyte Liczniki [Ładunek] x 2)% obrażeń  
[Przed Atakiem] przy maksymalnym [Popielaty Pocisk] zużywa wszystkie [Popielaty Pocisk], nakładając następnej tury na wszystkich sojuszników poniższe efekty:  
- 1 [Wzrost Poziomu Ataku]   
- 1 [Wzrost Obrażeń] (1 raz na turę)  
- 1 [Wzrost Obrażeń Krytycznych] (1 raz na turę)  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk] i 2 [Czarne Skrzydła]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Moneta Niezniszczalna]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 7)  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 15 nadwyżkowych Liczników [Ładunek] ponad 10, zadając +(zużyte Liczniki [Ładunek] x 3)% obrażeń  
[Przed Atakiem] przy maksymalnym [Popielaty Pocisk] zużywa wszystkie [Popielaty Pocisk], nakładając następnej tury na wszystkich sojuszników poniższe efekty:  
- 1 [Wzrost Poziomu Ataku]   
- 1 [Wzrost Obrażeń] (1 raz na turę)  
- 1 [Wzrost Obrażeń Krytycznych] (1 raz na turę)  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk] i 2 [Czarne Skrzydła]  
[Koniec Ataku] nakłada 5 Siły [Oddech] i +2 Licznika [Oddech] na (2 + najwyższy Rezonans) losowych sojuszników (maks. 7 jednostek)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Starcia za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 10)  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 15 nadwyżkowych Liczników [Ładunek] ponad 10, zadając +(zużyte Liczniki [Ładunek] x 5)% obrażeń  
[Przed Atakiem] przy maksymalnym [Popielaty Pocisk] zużywa wszystkie [Popielaty Pocisk], nakładając następnej tury na wszystkich sojuszników poniższe efekty:  
- 1 [Wzrost Poziomu Ataku]   
- 1 [Wzrost Obrażeń] (1 raz na turę)  
- 1 [Wzrost Obrażeń Krytycznych] (1 raz na turę)  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
[Koniec Ataku] zyskuje 1 [Popielaty Pocisk] i 2 [Czarne Skrzydła]  
[Koniec Ataku] nakłada 5 Siły [Oddech], +2 Licznika [Oddech], i 2 [Czarne Skrzydła] na (2 + najwyższy Rezonans) losowych sojuszników (maks. 7 jednostek)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Moneta Niezniszczalna]

#### Pasywka: Le Trou de Vidange

Jeżeli ta jednostka ma 5 [Popielaty Pocisk], Umiejętności E.G.O „Dziura” (zarówno Przebudzenie, jak i Korozja) nie zużywają zasobów E.G.O  
  
Na początku tury zyskuje 1 [Popielaty Pocisk] i 1 [Czarne Skrzydła]  
  
Gdy sojusznik pokonuje wroga, ten sojusznik odzyskuje 5 SP, a następnej tury zyskuje 1 [Wzrost Mocy Ataku] (1 raz na turę)  
  
Maksymalny limit Liczników [Ładunek] +5  
  
Jeżeli ta jednostka zyskuje Liczniki [Ładunek] ponad swój maksymalny limit, losowo zyskuje Siłę lub Licznik [Oddech] równy nadwyżce Liczników [Ładunek] (maks. 6 Liczników [Ładunek] na turę)

*Dziury nie powstaje przebicie; powstaje ona z braku. Dziura pragnie być wypełniona, lecz z jej wnętrza jedynie się wylewa.*
