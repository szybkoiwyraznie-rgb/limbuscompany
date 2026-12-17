# Limbus Company — Outis: E.G.O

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

| Karta                   | Podtytuł                      |
| ----------------------- | ----------------------------- |
| To Páthos Máthos        | Podstawowy Sprzęt E.G.O Outis |
| Czarna Łodyga           | Wyłączny Sprzęt E.G.O Outis   |
| Pustka jest formą       | Wyłączny Sprzęt E.G.O Outis   |
| Ślepy Deszcz            | Wyłączny Sprzęt E.G.O Outis   |
| Holiday                 | Wyłączny Sprzęt E.G.O Outis   |
| Więzy                   | Wyłączny Sprzęt E.G.O Outis   |
| Rozdzieracz Wymiarów    | Wyłączny Sprzęt E.G.O Outis   |
| Zaczarowana Kula        | Wyłączny Sprzęt E.G.O Outis   |
| Ja pokażę nożyce, a ty? | Wyłączny Sprzęt E.G.O Outis   |

## Karty

### To Páthos Máthos
ZAYIN · Standard

*Podstawowy Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tym to zakończę, Kierowniku. Strzał z przyłożenia!
- **Aktywacja E.G.O:** Podróż miała swój cel…

#### Przebudzenie: To Páthos Máthos

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         15 |         +3 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |         +3 |      1 |           +3 |    1 |

*Od ulepszenia 1:* jeżeli HP celu jest niższe niż 50%, zadaje +10% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania

*Od ulepszenia 3:* jeżeli HP celu jest niższe niż 50%, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 4 Rozerwania

*Od ulepszenia 4:* jeżeli HP celu jest niższe niż 50%, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 4 Rozerwania  
Moneta 1: [Przy Zabiciu] daje 1 [Wzrost Obrażeń] losowemu sojusznikowi

#### Wariant inscenizacyjny: To Páthos Máthos

*Wersja inscenizacyjna z karty „To Páthos Máthos” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         10 |         +3 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |         +3 |      1 |           +3 |    1 |

jeżeli HP celu jest niższe niż 50%, zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Rozerwanie]  
Moneta 1: [Przy Zabiciu] nakłada 1 [Wzrost Obrażeń] na losowego sojusznika

#### Pasywka: Taktyczna perfekcja

jeżeli ta jednostka nie zostanie trafiona w trakcie tury, następnej tury zyskuje 1 [Wzrost Obrażeń]. za każdą kolejną turę bez trafienia zyskuje 1 dodatkowy [Wzrost Obrażeń] (maks. 3)

### Czarna Łodyga
HE · Jabłko Hebanowej Królowej · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jeśli to dla zwycięstwa…
- **Erozja E.G.O:** Jeszcze trochę…

#### Przebudzenie: Czarna Łodyga

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         19 |         +7 |      1 |           +0 |    5 |
|          3 | Obżar. | Penetrate |         22 |         +7 |      1 |           +0 |    5 |
|          4 | Obżar. | Penetrate |         22 |         +7 |      1 |           +0 |    7 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania  
Moneta 1: [Trafienie Awersem] Nakłada 2 Krwawienia

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania  
Moneta 1: [Trafienie Awersem] Nakłada 2 Krwawienia  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Obżarstwa

#### Erozja: Czarna Łodyga

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         26 |         +7 |      1 |           +0 |    5 |
|          3 | Obżar. | Penetrate |         29 |         +7 |      1 |           +0 |    5 |
|          4 | Obżar. | Penetrate |         29 |         +7 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 1: [Trafienie Awersem] Nakłada 3 Krwawienia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 Rozerwania  
Moneta 1: [Przy Trafieniu] nakłada 5 [Krwawienie]  
Moneta 1: [Przy Trafieniu] nakłada 3 Kruchości Obżarstwa

#### Pasywka: Łodyga nieufności

co turę zyskuje 1 [Wzrost Obrażeń Przebicia]  
przy trafieniu Orłem następnej tury nakłada 1 [Spętanie] i +1 Licznika [Rozerwanie]

### Pustka jest formą
TETH · Moja Postać Się Opróżnia · Standard

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Cała karma powróci i spadnie ci na głowę.
- **Erozja E.G.O:** Ucichnij… jakby od początku nie było żadnej udręki…

#### Przebudzenie: Pustka jest formą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         15 |         +4 |      1 |           −2 |    1 |
|          3 | Żądza  | Slash |         19 |         +4 |      1 |           −2 |    1 |
|          4 | Żądza  | Slash |         19 |         +4 |      1 |           −2 |    2 |

*Od ulepszenia 1:* [Koniec Ataku] odzyskuje 12 SP  
Moneta 1: [Przy Trafieniu] nakłada 1 Kruchości Żądzy

*Od ulepszenia 3:* [Koniec Ataku] odzyskuje 18 SP  
[Koniec Ataku] nakłada 1 [Wzrost Mocy Ataku] na 2 innych losowych sojuszników  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Żądzy

#### Erozja: Pustka jest formą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         21 |         −8 |      1 |           −2 |    1 |
|          3 | Żądza  | Slash |         25 |         −8 |      1 |           −2 |    1 |
|          4 | Żądza  | Slash |         25 |         −8 |      1 |           −2 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Kruchości Żądzy  
Moneta 1: [Trafienie Rewersem] nakłada 1 [Wrażliwość]  
Moneta 1: [Trafienie Rewersem] zyskuje 1 [Wrażliwość]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada 1 [Wzrost Mocy Ataku] na 2 innych losowych sojuszników  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Żądzy  
Moneta 1: [Przy Trafieniu] nakłada 2 [Wrażliwość]  
Moneta 1: [Trafienie Rewersem] zyskuje 2 [Wrażliwość]

#### Pasywka: Opróżnienie

co turę zyskuje 1 [Wzrost Obrażeń Żądzy]. jeżeli SP tej jednostki jest niższe niż 0, dodatkowo zyskuje 1

### Ślepy Deszcz
TETH · Włóczęga Lis · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Obejdzie się… bez zbędnej troski!
- **Erozja E.G.O:** Tym razem… nie odchodź…

#### Przebudzenie: Ślepy Deszcz

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         19 |         +7 |      1 |           +2 |    1 |
|          3 | Obżar. | Penetrate |         26 |         +7 |      1 |           +2 |    1 |
|          4 | Obżar. | Penetrate |         26 |         +7 |      1 |           +2 |    2 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje +4 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]

*Od ulepszenia 3:* [Przed Atakiem] zyskuje +6 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]; nakłada +2 Licznika [Zatonięcie]

*Od ulepszenia 4:* [Przed Atakiem] zyskuje +7 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 6 Zatonięcia  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]; nakłada +3 Licznika [Zatonięcie]

#### Erozja: Ślepy Deszcz

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         22 |         −7 |      1 |           +2 |    1 |
|          3 | Obżar. | Penetrate |         29 |         −7 |      1 |           +2 |    1 |
|          4 | Obżar. | Penetrate |         29 |         −7 |      1 |           +2 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
[Przed Atakiem] zyskuje +5 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
[Przed Atakiem] zyskuje +7 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 4 Rozerwania  
Moneta 1: [Przy Trafieniu] następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]; nakłada +2 Licznika [Zatonięcie] i Licznika [Rozerwanie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
[Przed Atakiem] zyskuje +7 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 6 Zatonięcia  
Moneta 1: [Przy Trafieniu] nakłada 6 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Trafienie Krytyczne] wywołuje [Wybuch Drżenia]; nakłada +3 Licznika [Zatonięcie] i Licznika [Rozerwanie]

#### Pasywka: Oddech łowów

po zakończeniu starcia zyskuje 2 [Oddech]  
gdy zostaje Przełamana, zyskuje 2 [Ochrona]; gdy wraca z Przełamania, zyskuje 5 [Oddech]

### Holiday
HE · Sandolph · Season 3: Bon Voyage [Cud w Dystrykcie 20]

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zapakuję twój marny gniew… i obrzucę cię tym prezentem.
- **Erozja E.G.O:** Nawet płaczące dzieci… dostały prezenty…!

#### Przebudzenie: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         20 |        +11 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Koniec Ataku] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 2 sojuszników z najniższym aktualnym SP  
Moneta 1: [Koniec Ataku] odzyskuje 20 SP dla 2 sojuszników z najniższym aktualnym SP

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Koniec Ataku] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 3 sojuszników z najniższym aktualnym SP  
Moneta 1: [Koniec Ataku] odzyskuje 20 SP dla 3 sojuszników z najniższym aktualnym SP

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Koniec Ataku] nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem na 4 sojuszników z najniższym aktualnym SP  
Moneta 1: [Koniec Ataku] odzyskuje 20 SP dla 4 sojuszników z najniższym aktualnym SP

#### Erozja: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    3 |
|          3 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    4 |
|          4 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] ta jednostka traci 10% HP  
Moneta 1: [Przy Trafieniu] cel traci 10 SP  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Trafienie Rewersem] nakłada 1 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] ta jednostka traci 10% HP  
Moneta 1: [Przy Trafieniu] cel traci 10 SP  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Trafienie Rewersem] nakłada 2 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem  
Moneta 1: [Koniec Ataku Rewersem] zyskuje 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] ta jednostka traci 10% HP  
Moneta 1: [Przy Trafieniu] cel traci 10 SP  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem  
Moneta 1: [Koniec Ataku Rewersem] zyskuje 1 zwiększenia zadawanych obrażeń odpowiadającego Atrybucie z najwyższym Rezonansem

#### Pasywka: Sprawiedliwe prezenty

gdy nakłada pozytywne efekty na innych sojuszników efektami Umiejętności lub Monet, nakłada 1 Siły 1 losowo wybranego z następujących efektów: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie] na 1 losowego wroga (uruchamia się maks. 5 razy na turę. maks. 5 nakładań na 1 wroga, w przypadku aberracji na losową Część.)

### Więzy
WAW · Spętany Król · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nużące… Czyżbym musiała zająć się tym osobiście?
- **Erozja E.G.O:** Śmiesz… podważać moją władzę?!

#### Przebudzenie: Więzy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         20 |        +10 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
ilość progu Przełamania podnoszona przez [Wybuch Drżenia] rośnie o 50%  
[Koniec Ataku] przez 3 tury traci 9 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
ilość progu Przełamania podnoszona przez [Wybuch Drżenia] rośnie o 100%  
[Koniec Ataku] przez 3 tury traci 8 SP na koniec tury  
Moneta 1: [Przy Trafieniu] nakłada 6 [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

#### Erozja: Więzy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         32 |        −14 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
ilość progu Przełamania podnoszona przez [Wybuch Drżenia] rośnie o 50%  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Trafienie Rewersem] wywołuje [Wybuch Drżenia]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)  
ilość progu Przełamania podnoszona przez [Wybuch Drżenia] rośnie o 50%  
Moneta 1: [Przy Trafieniu] nakłada 6 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] wywołuje [Konwersja Amplitudy] w [Drżenie - Pęknięcie]  
Moneta 1: [Trafienie Rewersem] wywołuje [Wybuch Drżenia]  
Moneta 1: [Trafienie Rewersem] wywołuje [Wybuch Drżenia]  
Moneta 1: [Przy Trafieniu] wywołuje [Wybuch Drżenia]

#### Pasywka: Wystawne powitanie

na koniec ataku tej jednostki, jeżeli cel stał się Przełamany lub został pokonany, zyskuje +1 zasobu E.G.O Pychy i +1 zasobu E.G.O 1 losowego innego Atrybutu (uruchamia się maks. 3 razy na turę)

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Season 4: Clear All Cathy [Morderstwo w Warp Expressie]

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie odrywaj wzroku. Jeśli przegapisz choć chwilę, będziesz błądzić wiecznie.
- **Erozja E.G.O:** Którekolwiek drzwi otworzę… nie widać… drogi… mojej drogi…!

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         21 |         +9 |      1 |           +5 |    3 |
|          4 | Zazdrość | Slash |         21 |         +9 |      1 |           +5 |    4 |

*Od ulepszenia 1:* [Przed Atakiem] przy najwyższym Rezonansie 4+ zyskuje +1 Wagi Ataku  
[Przed Atakiem] przy mniej niż 10 Licznika [Ładunek], zużywa 15% HP, by zyskać 10 Licznika [Ładunek] (te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +1% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 10%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 1)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 1 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 3:* [Przed Atakiem] przy najwyższym Rezonansie 3+ zyskuje +1 Wagi Ataku  
[Przed Atakiem] przy mniej niż 10 Licznika [Ładunek], zużywa 15% HP, by zyskać 10 Licznika [Ładunek] (te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +1% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 20%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 2)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 2 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] przy mniej niż 10 Licznika [Ładunek], zużywa 10% HP, by zyskać 10 Licznika [Ładunek] (te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +1% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 30%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 2)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 3 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         32 |        −13 |      1 |           +5 |    3 |
|          4 | Zazdrość | Slash |         32 |        −13 |      1 |           +5 |    4 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ zyskuje +1 Wagi Ataku  
[Przed Atakiem] przy mniej niż maksymalny Licznik [Ładunek], zużywa (brakujący Licznik [Ładunek] x 1.5)% HP, by zyskać Licznik [Ładunek] do maksimum (maks. ilość zyskiwanego Licznika [Ładunek] z tego efektu: 30. te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +2% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 20%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 2)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 2 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ zyskuje +1 Wagi Ataku  
[Przed Atakiem] przy mniej niż maksymalny Licznik [Ładunek], zużywa (brakujący Licznik [Ładunek] x 1.2)% HP, by zyskać Licznik [Ładunek] do maksimum (maks. ilość zyskiwanego Licznika [Ładunek] z tego efektu: 30. te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +2% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 40%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 2)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 2 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] przy mniej niż maksymalny Licznik [Ładunek], zużywa (brakujący Licznik [Ładunek])% HP, by zyskać Licznik [Ładunek] do maksimum (maks. ilość zyskiwanego Licznika [Ładunek] z tego efektu: 30. te obrażenia nie obniżają HP tej jednostki do 0, zaokrąglone w dół)  
[Przed Atakiem] zużywa maks. 40 Licznika [Ładunek] i zadaje +2% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 60%)  
Moneta 1: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Szczelina Wymiarowa] (maks. 4)  
Moneta 1: [Przy Trafieniu] za każdy [Ładunek] następnej tury zyskuje 1 [Pośpiech] i 1 [Obciążenie] (maks. 3 każdego na Umiejętność)  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

#### Pasywka: Błądzący

maks. Licznik [Ładunek] +5  
Umiejętności zużywające Licznik [Ładunek] zadają +2% obrażeń za każde ([Ładunek] - 1) (maks. 10%)

### Zaczarowana Kula
HE · Der Freischütz · Walpurgisnacht - V

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Rzeczywiście, jak mówiłeś. Zaczarowana kula, która trafi każdego.
- **Aktywacja E.G.O:** Moja kula zawsze leci w to samo miejsce. Nieuchronnie. Bez krzty przypadku.
- **Aktywacja E.G.O:** Skoro strzeliłam aż tutaj, nie ma odwrotu. Nawet jeśli po pociągnięciu spustu dotrę tylko do piekła.
- **Aktywacja E.G.O:** Nie proś mnie o litość. Przede mną nie zostanie nic.
- **Aktywacja E.G.O:** Bez wahania. Ucisz wszystko, co staje na drodze, i ruszaj wzdłuż lądowego horyzontu.
- **Aktywacja E.G.O:** Zrozpaczone serce płonie na czarno, a jednak nie znika. Tylko wzbiera przenikliwym chłodem.
- **Aktywacja E.G.O:** Choćbym pragnęła rozpaczy, cel kuli… jest przesądzony!
- **Erozja E.G.O:** Wystrzelono zaczarowaną kulę, która trafi każdego.
- **Erozja E.G.O:** Przyjmij swój los. Ta kula nie chybi.
- **Erozja E.G.O:** Mając tę kulę, czułam, że mogę wszystko.
- **Erozja E.G.O:** Bez sprawiedliwości i bez złej woli. Po prostu strzelać, jak popadnie.
- **Erozja E.G.O:** Bez żadnej zmiany. Wzdłuż morskiego horyzontu przeszyć wszystkich.
- **Erozja E.G.O:** W końcu zostanę w tym piekle sama.
- **Erozja E.G.O:** Choćbym nie miała woli, by iść naprzód, kula… leci naprzód. Na zawsze.

#### Przebudzenie: Zaczarowana Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         22 |        +14 |      1 |           +3 |    1 |

*Od ulepszenia 1:* zadaje +1% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 10%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 2 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 3:* zadaje +2% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 20%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 3 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 4:* zadaje +3% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 30%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 4 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

#### Erozja: Zaczarowana Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         40 |        −20 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +1% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 10%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 3 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +2% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 20%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 5 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada +([Zaczarowana Kula] / 3) Licznika [Oparzenie] (zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +3% obrażeń za każde 3 Licznika [Oparzenie] na celu (maks. 30%)  
[Przed Atakiem] przy 0 [Zaczarowana Kula], zyskuje 1 [Zaczarowana Kula].  
- wartość [Zaczarowana Kula] określa wystrzeliwany pocisk.  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Koniec Ataku] zyskuje tyle [Zaczarowana Kula], ile wynosi najwyższy Rezonans (min. 1, maks. 4)  
[Koniec Ataku] jeżeli cel główny został pokonany, nakłada 7 [Czarny Płomień] na wszystkich wrogów z [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula]  
Moneta 1: [Przy Trafieniu] nakłada +([Zaczarowana Kula] / 2) Licznika [Oparzenie] (zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] nakłada tyle [Czarny Płomień], ile wynosi [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

#### Pasywka: Siedem kul

przy trafieniu Podstawową Umiejętnością Ataku, nakłada tyle [Oparzenie], ile wynosi ([Zaczarowana Kula] / 3) (maks. 3 na turę)  
- w przypadku Tożsamości Outis Lobotomy E.G.O::Zaczarowana Kula, zamiast tego nakłada tyle [Oparzenie], ile wynosi [Zaczarowana Kula] (maks. 3 na turę)  
- jeżeli Siła [Oparzenie] celu wynosi 30 lub więcej, zamiast tego nakłada 1 [Czarny Płomień] (maks. 2 na turę)

### Ja pokażę nożyce, a ty?
ZAYIN · Pobawisz się ze mną? · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Nie uwierzyłeś. Przecież wyraźnie mówiłam, że pokażę nożyce!
- **Erozja E.G.O:** Nożyce biją kamień. Hi, hi. Więc ty. Przegrałeś!

#### Przebudzenie: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         12 |        +12 |      1 |           +0 |    3 |

*Od ulepszenia 1:* przy ataku bez oporu: nie uruchamia efektów [Trafienie bez Pęknięcia] tej Umiejętności  
[Wygrane Starcie] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 4)  
[Przegrane Starcie] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 20)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] leczy 2 sojuszników z najniższym aktualnym procentem HP o 6% ich Maks. HP (1 raz na Umiejętność)  
- przy wyborze celów leczenia pomija sojuszników bez Podstawowej Umiejętności Ataku Zazdrości (z wyłączeniem tej jednostki)  
Moneta 1: [Przy Trafieniu] nakłada 2 [Igła]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Gwóźdź]

*Od ulepszenia 3:* przy ataku bez oporu: nie uruchamia efektów [Trafienie bez Pęknięcia] tej Umiejętności  
[Wygrane Starcie] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 5)  
[Przegrane Starcie] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 25)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] leczy 2 sojuszników z najniższym aktualnym procentem HP o 8% ich Maks. HP (1 raz na Umiejętność)  
- przy wyborze celów leczenia pomija sojuszników bez Podstawowej Umiejętności Ataku Zazdrości (z wyłączeniem tej jednostki)  
Moneta 1: [Przy Trafieniu] nakłada 2 [Igła]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Gwóźdź]

*Od ulepszenia 4:* przy ataku bez oporu: nie uruchamia efektów [Trafienie bez Pęknięcia] tej Umiejętności  
[Wygrane Starcie] zużywa zasób E.G.O Zazdrości w ilości równej Rezonansowi Zazdrości, a za każdy zużyty zasób E.G.O zyskuje po 1 zasobu E.G.O każdego z najmniej posiadanych Atrybutów (maks. zużywanego zasobu Zazdrości: 6)  
[Przegrane Starcie] Moc Końcowa -4 i zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 30)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie bez Pęknięcia] leczy 2 sojuszników z najniższym aktualnym procentem HP o 10% ich Maks. HP (1 raz na Umiejętność)  
- przy wyborze celów leczenia pomija sojuszników bez Podstawowej Umiejętności Ataku Zazdrości (z wyłączeniem tej jednostki)  
Moneta 1: [Przy Trafieniu] nakłada 2 [Igła]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Gwóźdź]

#### Erozja: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy Rezonansie Zazdrości 2+ Moc Końcowa +1  
[Wygrane Starcie] Waga Ataku +1 za każde 2 Rezonansu Zazdrości (maks. 2)  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 20)  
[Przegrane Starcie] ta Umiejętność nakłada o +1 więcej [Igła] i [Gwóźdź]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Igła]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Gwóźdź]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
za każde 2 Rezonansu Zazdrości Moc Końcowa +1 (maks. 2)  
[Wygrane Starcie] Waga Ataku +1 za każde 2 Rezonansu Zazdrości (maks. 2)  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 25)  
[Przegrane Starcie] ta Umiejętność nakłada o +1 więcej [Igła], [Klątwa] i [Gwóźdź]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Igła]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Gwóźdź]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
za każde 2 Rezonansu Zazdrości Moc Końcowa +1 (maks. 3)  
[Wygrane Starcie] Waga Ataku +1 za każde 2 Rezonansu Zazdrości (maks. 2)  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 30)  
[Przegrane Starcie] ta Umiejętność nakłada o +1 więcej [Igła], [Klątwa] i [Gwóźdź]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Igła]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Gwóźdź]

#### Pasywka: Kara dla przegranego: klątwa

przy wygranej starciu zadaje celowi 4 obrażeń Zazdrości  
- jeżeli HP celu jest niższe niż 33% albo własne HP jest niższe niż 33%, następnej tury nakłada 1 [Spadek Mocy] (1 raz na turę)  
- w turze, w której uruchomił się Prezent E.G.O „Laleczka Voodoo", ten efekt pasywny nie nakłada [Spadek Mocy]
