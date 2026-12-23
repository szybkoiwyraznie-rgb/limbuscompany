# Limbus Company — Ishmael: E.G.O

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

| Karta                      | Podtytuł                      |
| -------------------------- | ----------------------------- |
| Wbity Harpun               | Bazowe E.G.O: Ishmael         |
| Różowe Pożądanie           | E.G.O: Ishmael                |
| Gwiazda Płomiennego Kwiatu | E.G.O: Ishmael                |
| Capote                     | E.G.O: Ishmael                |
| Ślepa Obsesja              | E.G.O: Ishmael                |
| Trzepot Skrzydeł           | E.G.O: Ishmael                |
| Minione Dni                | E.G.O: Ishmael                |
| Świąteczny Koszmar         | E.G.O: Ishmael                |
| Śmiertelna Stonoga         | E.G.O: Ishmael                |
| Elegia Fal                 | E.G.O: Ishmael                |
| Łzy Skażonej Krwi          | Wyłączny Sprzęt E.G.O Ishmael |

## Karty

### Wbity Harpun
ZAYIN · Standard

*Bazowe E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ten drań… na pewno wciąż żyje.
- **Aktywacja E.G.O:** Mój własny sposób na żeglugę…

#### Przebudzenie: Wbity Harpun

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         15 |         +4 |      1 |           −4 |    1 |
|          3 | Przygnębienie | Hit |         19 |         +4 |      1 |           −4 |    1 |

*Od ulepszenia 1:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 4  
Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 1

*Od ulepszenia 3:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 6  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 3

*Od ulepszenia 4:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 6  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 3  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

#### Pasywka: Przymus

W starciu z przewagą szans: siła starcia +2. W starciu z niekorzystnymi szansami: siła starcia -2

### Różowe Pożądanie
TETH · Różowe Trzewiki · Season 1: Orientation

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zanim pochłonie mnie rozkosz…
- **Erozja E.G.O:** Hyhy! Owinąć to… i posiąść.

#### Przebudzenie: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         26 |        −13 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         29 |        −13 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 4  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 2

*Od ulepszenia 3:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 7  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3

*Od ulepszenia 4:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 10  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3

#### Erozja: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         16 |         +9 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 4  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 2  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 7  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 10  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 5

#### Pasywka: Różowe wstążki

Po wygranym starciu nakłada: Różowe Wstążki 1

### Gwiazda Płomiennego Kwiatu
HE · Ćma Płomiennego Kwiatu · Standard

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie poprowadzę pana… ale mogę ciepło pana objąć.
- **Erozja E.G.O:** Widzi pan? Jak się szamotałam, chcąc spłonąć razem ze światem…

#### Przebudzenie: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |         14 |        +22 |      1 |           +3 |    1 |
|          3 | Gniew  | Penetrate |         19 |        +22 |      1 |           +3 |    1 |
|          4 | Gniew  | Penetrate |         19 |        +22 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: Nakłada: Oparzenie o wartości (rezonans Gniewu / 2)  
Moneta 1: [Przy trafieniu orłem] Nakłada na 3 losowych wrogów: Oparzenie 3

*Od ulepszenia 3:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu orłem] Zadaje obrażenia przełamania równe 40% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie o wartości rezonansu Gniewu  
Moneta 1: [Przy trafieniu orłem] Nakłada na 3 losowych wrogów: Oparzenie 3

*Od ulepszenia 4:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu orłem] Zadaje obrażenia przełamania równe 40% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie o wartości rezonansu Gniewu  
Moneta 1: [Po ataku orłem] Nakłada na 3 losowych wrogów: Oparzenie 5

#### Erozja: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         36 |        −22 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         41 |        −22 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         41 |        −22 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] HP -10% maks. HP  
Moneta 1: [Przy trafieniu] Nakłada na wszystkie postacie: Oparzenie o wartości rezonansu Gniewu

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] HP -10% maks. HP  
Moneta 1: [Przy trafieniu] Nakłada na wszystkie postacie: Oparzenie o wartości (rezonans Gniewu x 2)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia przełamania równe 60% zadanych obrażeń

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] HP -10% maks. HP  
Moneta 1: [Po ataku] Nakłada na wszystkie postacie: Oparzenie o wartości (rezonans Gniewu x 2)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia przełamania równe 60% zadanych obrażeń

#### Pasywka: Deszcz iskier

Po trafieniu wroga z efektem [Oparzenie] nakłada na 3 losowych wrogów: Oparzenie 1

### Capote
TETH · Spiżowy Byk · Season 2: Reminiscence

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę bardzo… tędy!
- **Erozja E.G.O:** To tędy… a, może tam?

#### Przebudzenie: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         17 |         +7 |      1 |           +0 |    1 |
|          3 | Gniew  | Hit |         20 |         +7 |      1 |           +0 |    1 |
|          4 | Gniew  | Hit |         20 |         +7 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Po ataku] Nakłada na następną turę na wszystkich sojuszników: Wzrost Obrażeń od Gniewu 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 3  
Moneta 1: [Przy trafieniu] Zadaje celowi 7 pkt obrażeń Poczytalności

*Od ulepszenia 3:* [Po ataku] Nakłada na następną turę na wszystkich sojuszników: Wzrost Obrażeń od Gniewu 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu] Zadaje celowi 15 pkt obrażeń Poczytalności

#### Erozja: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −7 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         27 |         −7 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         27 |         −7 |      1 |           +3 |    4 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Na następną turę nakłada na wszystkich: Podatność na Gniew, Wzrost Obrażeń od Gniewu 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 3  
Moneta 1: [Przy trafieniu] Zadaje celowi 7 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Gdy następuje [Wybuch Drżenia]: licznik Drżenia -2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Na następną turę nakłada na wszystkich: Podatność na Gniew, Wzrost Obrażeń od Gniewu 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 5  
Moneta 1: [Przy trafieniu] Zadaje celowi 15 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Gdy następuje [Wybuch Drżenia]: licznik Drżenia -2. Jeśli [Wybuch Drżenia] doprowadził do przełamania celu, nakłada na 3 losowe postacie: Oparzenie 2

#### Pasywka: Dobicie wśród wiwatów

Gdy HP atakowanego celu jest poniżej 30%: obrażenia umiejętności typu Gniew +20%

### Ślepa Obsesja
WAW · Mętny Nurt Pożerający Sny · Season 3: Bon Voyage

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Cała załoga, kurs na migoczące światła. Fale… roztrzaskają wszystko.
- **Erozja E.G.O:** Do morza, do morza. Porzucić statek, wszyscy w dół. Tam, w tę lśniącą głębię!

#### Przebudzenie: Ślepa Obsesja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         20 |        +10 |      1 |           +0 |    5 |
|          4 | Pycha  | Penetrate |         20 |        +15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Ładunek (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada na 1 losowego sojusznika: Oddech (licznik +1)

*Od ulepszenia 3:* [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 20 pkt Poczytalności  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Ładunek (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada na 1 losowego sojusznika: Oddech (licznik +1)  
Moneta 1: [Po ataku orłem] Nakłada na 4 sojuszników z najwyższą Poczytalnością: [Wzrost Mocy Przebicia] 1, [Wzrost Obrażeń] 1

*Od ulepszenia 4:* [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 25 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +6)  
Moneta 1: [Przy trafieniu] Nakłada na 1 losowego sojusznika: Oddech (licznik +2)  
Moneta 1: [Po ataku] Nakłada na 4 sojuszników z najwyższą Poczytalnością: [Wzrost Mocy Przebicia] 2, [Wzrost Obrażeń] 2

#### Erozja: Ślepa Obsesja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         30 |        −10 |      1 |           +0 |    5 |
|          4 | Pycha  | Penetrate |         35 |        −10 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 1 (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada w tej i następnej turze: Podatność na Pychę 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu reszką] Odzyskuje HP równe 3% maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 1 (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada w tej i następnej turze: Podatność na Pychę 2  
Moneta 1: [Po ataku reszką] Nakłada na 4 sojuszników z najniższą Poczytalnością w tej i następnej turze: Wzrost Obrażeń 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 3% maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 1 (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada w tej i następnej turze: Podatność na Pychę 3  
Moneta 1: [Po ataku] Nakłada na 4 sojuszników z najniższą Poczytalnością w tej i następnej turze: Wzrost Obrażeń 2

#### Pasywka: Zuchwały rejs

Na koniec tury nakłada na 1 sojusznika z najniższym HP (bez tej jednostki): Zatonięcie 5, a na następną turę: Przyspieszenie 1, Wzrost Poziomu Ataku 3

### Trzepot Skrzydeł
HE · Święto Wróżek · Walpurgisnacht - III

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No właśnie. Proszę siedzieć spokojnie. Pokaleczone mięso… jest niesmaczne.
- **Erozja E.G.O:** Podejrzewałeś mnie, tak…? Kto chowa w sercu takie podłe myśli…!

#### Przebudzenie: Trzepot Skrzydeł

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |          3 |         +7 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Odzyskuje HP równe 15% maks. HP  
Moneta 2: [Przy trafieniu orłem] Traci 1-2 pkt Poczytalności  
Moneta 2: [Przy trafieniu orłem] Ponowne użycie tej monety (maks. 5 razy na umiejętność)  
Moneta 2: [Przy trafieniu] Odzyskuje HP równe 4-8% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Nakłada: [Podatność na Obżarstwo] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1-3

*Od ulepszenia 3:* Jeśli efekt tej umiejętności uleczy ponad maks. HP, nadwyżkę odzyskuje zamiast tej jednostki 1 sojusznik z najniższym procentem HP  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 18% maks. HP  
Moneta 2: [Przy trafieniu orłem] Traci 1-2 pkt Poczytalności  
Moneta 2: [Przy trafieniu orłem] Ponowne użycie tej monety (maks. 5 razy na umiejętność)  
Moneta 2: [Przy trafieniu] Odzyskuje HP równe 6-10% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Nakłada: [Podatność na Obżarstwo] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1-3

*Od ulepszenia 4:* Jeśli efekt tej umiejętności uleczy ponad maks. HP, nadwyżkę odzyskuje zamiast tej jednostki 1 sojusznik z najniższym procentem HP  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 20% maks. HP  
Moneta 2: [Przy trafieniu orłem] Traci 1-2 pkt Poczytalności  
Moneta 2: [Przy trafieniu orłem] Ponowne użycie tej monety (maks. 5 razy na umiejętność)  
Moneta 2: [Przy trafieniu] Odzyskuje HP równe 8-12% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Nakłada: [Podatność na Obżarstwo] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1-4

#### Erozja: Trzepot Skrzydeł

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         39 |        −24 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
[Przed atakiem] Zadaje maks. 5 losowym sojusznikom (bez tej jednostki) obrażenia HP równe 5% maks. HP.  
- Odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- Po zranieniu sojusznika zyskuje: [Wzrost Mocy Ataku] 2 w tej turze oraz [Przyspieszenie] 2 na następną turę.  
(1 raz na turę. Zadane obrażenia obejmują obrażenia Tarczy. Sojusznik może od tego zginąć.)  
Moneta 1: [Przy trafieniu reszką] Odzyskuje HP równe 10% zadanych obrażeń  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 1-4

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 1)  
[Przed atakiem] Zadaje maks. 5 losowym sojusznikom (bez tej jednostki) obrażenia HP równe 5% maks. HP.  
- Odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- Po zranieniu sojusznika zyskuje: [Wzrost Mocy Ataku] 2 w tej turze oraz [Przyspieszenie] 2 na następną turę.  
(1 raz na turę. Zadane obrażenia obejmują obrażenia Tarczy. Sojusznik może od tego zginąć.)  
[Po ataku] Jeśli efekt tej umiejętności uleczy ponad maks. HP, zyskuje na następną turę efekt [Wzrost Poziomu Ataku] o wartości (nadmiar leczenia / maks. HP) x 10. (maks. przyrost na turę: 3)  
Moneta 1: [Przy trafieniu reszką] Odzyskuje HP równe 15% zadanych obrażeń  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 2-5

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)  
[Przed atakiem] Zadaje maks. 5 losowym sojusznikom (bez tej jednostki) obrażenia HP równe 5% maks. HP.  
- Odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- Po zranieniu sojusznika zyskuje: [Wzrost Mocy Ataku] 2 w tej turze oraz [Przyspieszenie] 2 na następną turę.  
(1 raz na turę. Zadane obrażenia obejmują obrażenia Tarczy. Sojusznik może od tego zginąć.)  
[Po ataku] Jeśli efekt tej umiejętności uleczy ponad maks. HP, zyskuje na następną turę efekt [Wzrost Poziomu Ataku] o wartości (nadmiar leczenia / maks. HP) x 10. (maks. przyrost na turę: 6)  
Moneta 1: [Przy trafieniu reszką] Odzyskuje HP równe 20% zadanych obrażeń  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 3-6  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: [Wzrost Mocy Ataku] 1 (maks. przyrost mocy ataku: 3)

#### Pasywka: Łakomstwo

Przy użyciu umiejętności, jeśli główny cel stracił w tej turze HP od obrażeń, przy trafieniu: z pełnym HP obrażenia +5-10%, a z niepełnym HP odzyskuje 2-5 pkt HP. (7 razy na turę)

### Minione Dni
TETH · Portret Pewnego Dnia · Standard

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gospodarz wydał polecenie. Mam pana… uprzątnąć.
- **Erozja E.G.O:** Sprzątaniu nie ma końca… Ty! Ciągle brudzisz w rezydencji!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Slash |         17 |         +9 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Jeśli najwyższy rezonans wynosi co najmniej 4: waga ataku +1  
[Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje HP równe (5 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 15%)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2

*Od ulepszenia 3:* [Przed atakiem] Jeśli najwyższy rezonans wynosi co najmniej 4: waga ataku +1  
- Jeśli to rezonans Przygnębienia: waga ataku +1  
[Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje HP równe (10 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 15%)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1  
Moneta 1: [Przy trafieniu] Przy rezonansie Przygnębienia 4 lub wyższym nakłada: [Podatność na Przygnębienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2

*Od ulepszenia 4:* [Przed atakiem] Jeśli najwyższy rezonans wynosi co najmniej 4: waga ataku +1  
- Jeśli to rezonans Przygnębienia: waga ataku +1  
[Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje HP równe (10 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 20%)  
- Jeśli najwyższy rezonans to rezonans Przygnębienia co najmniej 4: leczenie +10% maks. HP  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 1: [Przy trafieniu] Przy rezonansie Przygnębienia 4 lub wyższym nakłada: [Podatność na Przygnębienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Slash |         28 |        −10 |      1 |           −3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje najpierw cel z najwyższym efektem [Zatonięcie]  
[Przed atakiem] HP -10% maks. HP (ten efekt nie powoduje przełamania)  
[Po ataku] 3 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe (5 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 10%)  
- Przy najwyższym rezonansie co najmniej 4: liczba leczonych +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1  
Moneta 1: [Przy trafieniu] Przy rezonansie Przygnębienia 3 lub wyższym nakłada: [Podatność na Przygnębienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje najpierw cel z najwyższym efektem [Zatonięcie]  
[Przed atakiem] HP -10% maks. HP (ten efekt nie powoduje przełamania)  
[Po ataku] 3 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe (10 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 15%)  
- Przy najwyższym rezonansie co najmniej 4: liczba leczonych +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 1: [Przy trafieniu] Przy rezonansie Przygnębienia 3 lub wyższym nakłada: [Podatność na Przygnębienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje najpierw cel z najwyższym efektem [Zatonięcie]  
[Przed atakiem] HP -10% maks. HP (ten efekt nie powoduje przełamania)  
[Po ataku] 3 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe (10 + (suma mocy i licznika efektu [Zatonięcie] głównego celu) / 3)% maks. HP (maks. 15%)  
- Przy najwyższym rezonansie co najmniej 4: liczba leczonych +1  
- Jeśli to rezonans Przygnębienia: leczenie większe o 5% maks. HP  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 1: [Przy trafieniu] Co 3 rez. Przygnębienia: [Podatność na Przygnębienie] 1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Nieproszony Gość] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 2

#### Pasywka: Powitanie intruza

Jeśli cel ma efekt [Nieproszony Gość] lub efekt zmieniający typ paniki: siła starcia +1.  
Po trafieniu takiego celu 1 sojusznik z najniższą Poczytalnością odzyskuje 5 pkt Poczytalności. (1 raz na turę)

### Świąteczny Koszmar
HE · Przytulne Łóżko · Season 5: Oblivion [Cud w Dystrykcie 20]

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Potwór? Co pan… chyba się panu przywidziało. Haa. …Nikt nie widział, prawda?
- **Erozja E.G.O:** Ciekawość to zło… Jak jest jej za dużo, pożera cię ciemność!

#### Przebudzenie: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         12 |         +5 |      2 |           +1 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Po ataku] Gdy któryś cel ataku jest przełamany, ma Niskie morale lub Panikę: Poczytalność +10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* Jeśli Poczytalność celu jest poniżej 0: obrażenia +1% za każdy punkt poniżej 0 (maks. 45%)  
[Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Po ataku] Gdy któryś cel ataku jest przełamany, ma Niskie morale lub Panikę: Poczytalność +10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, nakłada: [Zatonięcie] 5  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -2  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Jeśli Poczytalność celu jest poniżej 0: obrażenia +1% za każdy punkt poniżej 0 (maks. 45%)  
[Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Po ataku] Gdy któryś cel ataku jest przełamany, ma Niskie morale lub Panikę: Poczytalność +10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, nakłada: [Zatonięcie] 5  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Erozja: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         −5 |      3 |           +2 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Przed atakiem] Odzyskuje 10 pkt HP  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Główny cel w przełamaniu, Panice lub z Niskim morale: moc bazowa +1  
[Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Przed atakiem] Odzyskuje 10 pkt HP  
[Po ataku] Poczytalność +5 za wroga w przełamaniu, Panice lub z Niskim morale  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, nakłada: [Zatonięcie] 5 (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Główny cel w przełamaniu, Panice lub z Niskim morale: moc bazowa +2  
[Przed atakiem] Zyskuje: [Drżenie] (licznik +najwyższy rezonans +5, maks. 10)  
[Przed atakiem] Odzyskuje 10 pkt HP  
[Po ataku] Poczytalność +5 za wroga w przełamaniu, Panice lub z Niskim morale  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +5)  
Moneta 1: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, nakłada: [Zatonięcie] 5 (licznik +2)  
Moneta 2: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Bez przełamania, Niskiego morale i Paniki celu, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Pasywka: Spojrzenie z mroku

Licznik efektu [Drżenie] zyskiwany przez sojuszników z efektów umiejętności i monet +1 (2 razy na turę)  
- Jeśli cel ataku sojusznika jest przełamany, ma Niskie morale lub Panikę: zamiast tego +2  
- Nie kumuluje się z E.G.O Giftami o takim samym efekcie.

### Śmiertelna Stonoga
ZAYIN · Skolopendrowy Apostoł · Season 6: Zàng Huā Yín

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Niezmierzone, bezkresne. Jeśli. Utwierdziłeś. Wiarę. Nie trzeba było żywić głupich wątpliwości!
- **Erozja E.G.O:** Odciąć wątpliwości. Wyryć wiarę. Po prostu ślepo… módl się.

#### Przebudzenie: Śmiertelna Stonoga

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         10 |         +5 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 4)

*Od ulepszenia 3:* [Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 8)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 4)

*Od ulepszenia 4:* [Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 5)

#### Erozja: Śmiertelna Stonoga

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         16 |         −7 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 8)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 4)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 4)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Nakłada: [Jad Skolopendry] o wartości równej łącznej liczbie negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Rezonans Obżarstwa/Przygnębienia od 4: [Jad Skolopendry] o jego wartości (maks. 5)

#### Pasywka: Odwrócona śmierć od trucizny gu

Za każdym razem, gdy umiejętność ataku tej jednostki nakłada moc lub licznik efektu [Zatonięcie] albo specjalne Zatonięcie, zyskuje na następną turę: [Wzrost Poziomu Ataku] 1 (maks. 2)  
- Przy pełnym rezonansie 3 lub wyższym zamiast powyższego zyskuje na następną turę: [Wzrost Poziomu Ataku] 1 (maks. 3)

### Elegia Fal
HE · Skadi · Collaboration - Limited

*E.G.O: Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę nie odwracać wzroku. Fala na pewno… dosięgnie pana, wyschniętego na wiór!
- **Erozja E.G.O:** Wynurz się z długiej, długiej ciemności i ze splątanym koszmarem - do swego morza!

#### Przebudzenie: Elegia Fal

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |          8 |         +4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* Jeśli cel ataku jest tylko 1: moc monety +2, obrażenia +100% (w skupionej walce liczy się Korpus)  
[Przy użyciu] Jeśli [Zatonięcie] głównego celu wynosi co najmniej 4: siła starcia +1  
[Przed atakiem] Jeśli odporność głównego celu na Przygnębienie przekracza 1: obrażenia +2% za każde 0,1 nadwyżki (maks. 10%)  
[Przed atakiem] Przy rezonansie Przygnębienia 2 lub wyższym: obrażenia +5% za każdy punkt tego rezonansu (maks. 20%)  
[Po ataku] Jeśli co najmniej 1 cel ataku zginął, zadaje 2 losowym wrogom obrażenia od Przygnębienia równe (moc efektu [Zatonięcie] danego celu / 2). (maks. 15; dotyczy celów ataku, od największej mocy efektu [Zatonięcie])  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli któryś z celów ataku został przełamany, stracił część lub zginął, nakłada na 1 losowego wroga spoza celów ataku: [Zatonięcie] 2 (1 raz na turę; w skupionej walce część liczy się jako 1 cel)  
Moneta 3: - Jeśli cel ataku jest tylko 1, nakłada zamiast tego na 3 wrogów  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* Jeśli cel ataku jest tylko 1: moc monety +2, obrażenia +100% (w skupionej walce liczy się Korpus)  
[Przy użyciu] Jeśli [Zatonięcie] głównego celu wynosi co najmniej 4: siła starcia +1  
[Przed atakiem] Jeśli odporność głównego celu na Przygnębienie przekracza 1: obrażenia +3% za każde 0,1 nadwyżki (maks. 15%)  
[Przed atakiem] Przy rezonansie Przygnębienia 2 lub wyższym: obrażenia +8% za każdy punkt tego rezonansu (maks. 32%)  
[Po ataku] Jeśli co najmniej 1 cel ataku zginął, zadaje 2 losowym wrogom obrażenia od Przygnębienia równe (moc efektu [Zatonięcie] danego celu / 2). (maks. 15; dotyczy celów ataku, od największej mocy efektu [Zatonięcie])  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na następną turę: [Spętanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli któryś z celów ataku został przełamany, stracił część lub zginął, nakłada na 1 losowego wroga spoza celów ataku: [Zatonięcie] 2 (1 raz na turę; w skupionej walce część liczy się jako 1 cel)  
Moneta 3: - Jeśli cel ataku jest tylko 1, nakłada zamiast tego na 3 wrogów  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Jeśli cel ataku jest tylko 1: moc monety +2, obrażenia +100% (w skupionej walce liczy się Korpus)  
[Przy użyciu] Za każde 4 punkty efektu [Zatonięcie] głównego celu siła starcia +1 (maks. 2)  
[Przed atakiem] Jeśli odporność głównego celu na Przygnębienie przekracza 1: obrażenia +5% za każde 0,1 nadwyżki (maks. 20%)  
[Przed atakiem] Przy rezonansie Przygnębienia 2 lub wyższym: obrażenia +10% za każdy punkt tego rezonansu (maks. 40%)  
[Po ataku] Jeśli co najmniej 1 cel ataku zginął, zadaje 2 losowym wrogom obrażenia od Przygnębienia równe (moc efektu [Zatonięcie] danego celu / 2). (maks. 15; dotyczy celów ataku, od największej mocy efektu [Zatonięcie])  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na następną turę: [Spętanie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli któryś z celów ataku został przełamany, stracił część lub zginął, nakłada na 1 losowego wroga spoza celów ataku: [Zatonięcie] 2 (1 raz na turę; w skupionej walce część liczy się jako 1 cel)  
Moneta 3: - Jeśli cel ataku jest tylko 1, nakłada zamiast tego na 3 wrogów  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Erozja: Elegia Fal

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         13 |         −3 |      4 |           +5 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Jeśli [Zatonięcie] głównego celu wynosi co najmniej 5: siła starcia +1  
[Przed atakiem] Za każde 3 punkty najwyższego rezonansu działa poniższe  
- waga ataku +1 (maks. 2)  
- obrażenia +15% (maks. 30%)  
[Po ataku] Nakłada na następną turę na losowych sojuszników w liczbie równej najwyższemu rezonansowi: [Wzrost Obrażeń od Uderzenia] 1 (wliczając tę jednostkę, maks. 4, 1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Za każde 5 punktów efektu [Zatonięcie] głównego celu siła starcia +1 (maks. 2)  
[Przed atakiem] Za każde 3 punkty najwyższego rezonansu działa poniższe  
- waga ataku +1 (maks. 2)  
- obrażenia +15% (maks. 30%)  
[Po ataku] Nakłada na następną turę na losowych sojuszników w liczbie równej najwyższemu rezonansowi: [Wzrost Obrażeń od Uderzenia] 1 (wliczając tę jednostkę, maks. 4, 1 raz na turę)  
- Jeśli to rezonans Przygnębienia lub pełny rezonans, nakłada dodatkowo: [Wzrost Obrażeń od Przygnębienia] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 4: [Przy trafieniu] Jeśli któryś z celów ataku został przełamany, stracił część lub zginął, nakłada na następną turę na 1 losowego wroga spoza celów ataku: [Podatność na Przygnębienie] 1 (1 raz na turę; w skupionej walce część liczy się jako 1 cel)  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Za każde 5 punktów efektu [Zatonięcie] głównego celu siła starcia +1 (maks. 3)  
[Przed atakiem] Za każde 3 punkty najwyższego rezonansu działa poniższe (przy rezonansie Przygnębienia wystarczą 2 punkty)  
- waga ataku +1 (maks. 2)  
- obrażenia +15% (maks. 30%)  
[Po ataku] Nakłada na następną turę na losowych sojuszników w liczbie równej najwyższemu rezonansowi: [Wzrost Obrażeń od Uderzenia] 1 (wliczając tę jednostkę, maks. 4, 1 raz na turę)  
- Jeśli to rezonans Przygnębienia lub pełny rezonans, nakłada dodatkowo: [Wzrost Obrażeń od Przygnębienia] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 4: [Przy trafieniu] Jeśli któryś z celów ataku został przełamany, stracił część lub zginął, nakłada na następną turę na 1 losowego wroga spoza celów ataku: [Podatność na Przygnębienie] 1 (1 raz na turę; w skupionej walce część liczy się jako 1 cel)  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Pasywka: Taniec otchłani

- Jeśli na początku walki jest tylko 1 wróg: umiejętność ataku tej jednostki najdalej po lewej na panelu sterowania: siła starcia +1, po wygranym starciu obrażenia przy trafieniu +11,5% (także umiejętności E.G.O)  
- W turze powrotu lub wyjścia z rezerwy: minimalna i maksymalna szybkość +1, siła starcia +1

### Łzy Skażonej Krwi
— · Yinglong · —

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Skoro nie ma ani jednej chmury, która przyjęłaby tę skażoną krew… Grzechy, które przenikają do szpiku, czule zbiorę tymi dłońmi i wyleję tam, dokąd powinny trafić.
- **Aktywacja E.G.O:** Skoro nie ma ani jednej chmury, która przyjęłaby tę skażoną krew…
- **Aktywacja E.G.O:** Grzechy, które przenikają do szpiku, czule zbiorę tymi dłońmi i wyleję tam, dokąd powinny trafić.
- **Erozja E.G.O:** Choć chętnie splamiłam to ciało,
- **Erozja E.G.O:** tak bezkresne niebo nie daje mi choćby miejsca, by spocząć.
- **Erozja E.G.O:** Nie pozostaje mi nic innego, jak zgarnąć wszystkie grzechy, które nie zdołają się wznieść, i spaść razem z nimi…
