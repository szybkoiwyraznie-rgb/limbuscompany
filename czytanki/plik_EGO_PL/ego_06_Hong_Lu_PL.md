# Limbus Company — Hong Lu: E.G.O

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

| Karta                 | Podtytuł                      |
| --------------------- | ----------------------------- |
| Kraina Złudzeń        | Podstawowe E.G.O Hong Lu      |
| Różowe Pożądanie      | Wyłączny Sprzęt E.G.O Hong Lu |
| Rozdzieracz Wymiarów  | Wyłączny Sprzęt E.G.O Hong Lu |
| Soda                  | Wyłączny Sprzęt E.G.O Hong Lu |
| Wrząca Korozja        | Wyłączny Sprzęt E.G.O Hong Lu |
| Głuche Zawodzenie     | Wyłączny Sprzęt E.G.O Hong Lu |
| Pętla                 | Wyłączny Sprzęt E.G.O Hong Lu |
| Łzy Skażonej Krwi     | Wyłączny Sprzęt E.G.O Hong Lu |
| Wolę Być Sobą         | Wyłączny Sprzęt E.G.O Hong Lu |
| Odrzucenie            | Wyłączny Sprzęt E.G.O Hong Lu |
| Miecz Hartowany Łzami | Wyłączny Sprzęt E.G.O Hong Lu |

## Karty

### Kraina Złudzeń
ZAYIN · Standard

*Podstawowe E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nawet piekielne ognie gasną w końcu, gdy je zmyć.
- **Aktywacja E.G.O:** Zajrzyjmy do świata złudzeń.
- **Aktywacja E.G.O:** Choćby i daremne było zmywać wszelką nietrwałość i obojętność… chętnie rzucę się w ten burzliwy świat.

#### Przebudzenie: Kraina Złudzeń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         11 |        +10 |      1 |           +0 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 2 Zatonięcia

*Od ulepszenia 3:* [Koniec Ataku] odzyskuje 15 SP  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]

*Od ulepszenia 4:* [Koniec Ataku] odzyskuje 15 SP  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]  
Moneta 1: [Koniec Ataku] następnej tury skuteczność utraty SP wszystkich sojuszników -2, utrata SP przy użyciu E.G.O -2

#### Wariant inscenizacyjny: Kraina Złudzeń

*Wersja inscenizacyjna z karty „Kraina Złudzeń” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         11 |        +10 |      1 |           +0 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +10 |      1 |           +0 |    3 |

[Koniec Ataku] odzyskuje 15 SP dla tej jednostki i wszystkich sojuszników  
[Koniec Ataku] usuwa Oparzenie od tej jednostki i wszystkich sojuszników  
Moneta 1: [Przy Trafieniu] nakłada 5 [Zatonięcie]

#### Pasywka: Zmarszczki na wodzie

Początek walki: sojusznik z najniższym SP odzyskuje SP równe najwyższemu Absolutnemu Rezonansowi tej jednostki  
- z wyłączeniem sojuszników w Panice

### Różowe Pożądanie
TETH · Różowe Trzewiki · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ścisnę cię tylko tyle, ile trzeba.
- **Erozja E.G.O:** Razem, stuk… stuk…

#### Przebudzenie: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         17 |         +9 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    1 |
|          4 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadku Poziomu Obrony

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] Nakłada 4 Spadki Poziomu Obrony

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] nakłada 5 zmniejszenia Poziomu Obrony

#### Erozja: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         27 |        −15 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         30 |        −15 |      1 |           +0 |    1 |
|          4 | Żądza  | Penetrate |         30 |        −15 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadku Poziomu Obrony  
Moneta 1: [Trafienie Rewersem] nakłada 4 [Spętanie] następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] Nakłada 4 Spadki Poziomu Obrony  
Moneta 1: [Przy Trafieniu] nakłada 4 [Spętanie] następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadki Mocy Obrony  
Moneta 1: [Przy Trafieniu] nakłada 5 zmniejszenia Poziomu Obrony  
Moneta 1: [Przy Trafieniu] nakłada 4 [Spętanie] następnej tury

#### Pasywka: Krępujące wstążki

na cel lewej Umiejętności Panelu Sterowania, na koniec ataku tej Umiejętności  
nakłada (Absolutnego Rezonansu Żądzy / 4) zwiększenia otrzymywanych obrażeń od Żądzy następnej tury

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Standard

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Żeby przejść do następnego świata… hop! O, tutaj!
- **Erozja E.G.O:** Przecież wcale… nie muszę tam być… Hi, hi.

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         20 |         +6 |      1 |           +1 |    1 |
|          3 | Pycha  | Slash |         22 |         +6 |      1 |           +1 |    1 |
|          4 | Pycha  | Slash |         22 |         +6 |      1 |           +1 |    3 |

*Od ulepszenia 1:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
  
[Przed Atakiem] zyskuje +3 Licznika [Ładunek]; zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość] i 2 Szczelin Wymiarowych

*Od ulepszenia 3:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
  
[Przed Atakiem] zyskuje +5 Licznika [Ładunek]; zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość] i 4 Szczelin Wymiarowych

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         22 |        +10 |      1 |           +5 |    1 |
|          3 | Pycha  | Slash |         24 |        +10 |      1 |           +5 |    1 |
|          4 | Pycha  | Slash |         24 |        +10 |      1 |           +5 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym aktualnym HP  
  
[Przed Atakiem] zyskuje 2 [Pośpiech] następnej tury.  
zużywa 10 Licznika [Ładunek], nakładając +1 więcej [Wrażliwość] i Szczelin Wymiarowych przy trafieniu tą Umiejętnością  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość] i 3 Szczelin Wymiarowych

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym aktualnym HP  
  
[Przed Atakiem] zyskuje 3 [Pośpiech] następnej tury.  
zużywa 10 Licznika [Ładunek], nakładając +2 więcej [Wrażliwość] i Szczelin Wymiarowych przy trafieniu tą Umiejętnością  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość] i 4 Szczelin Wymiarowych

#### Pasywka: Przywrócenie splątanych zjawisk

przy trafieniu wroga posiadającego negatywne efekty zyskuje +1 Licznika [Ładunek] (4 razy na turę).  
przy spadku HP do 0 zużywa wszystkie Liczniki [Ładunek], lecąc HP proporcjonalnie do zużytych Liczników (1 raz na walkę; maks. 25% HP)

### Soda
TETH · Wellcheers · Season 2: Reminiscence [M.O.R.Z.E.]

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No i proszę~ Przemiana zakończona! Hm, pełna ładownia!
- **Erozja E.G.O:** Mewy… ciągle słyszę krzyk mew…!

#### Przebudzenie: Soda

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    1 |
|          3 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    2 |
|          4 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    3 |

*Od ulepszenia 1:* Moneta 1: [Koniec Ataku Awersem] leczy 2 sojuszników z najniższym aktualnym procentem HP po 10 HP  
Moneta 1: [Koniec Ataku Rewersem] odzyskuje 10 SP dla 2 sojuszników z najniższym SP

*Od ulepszenia 3:* Moneta 1: [Koniec Ataku Awersem] leczy 2 sojuszników z najniższym aktualnym procentem HP po 12 HP  
Moneta 1: [Koniec Ataku Rewersem] odzyskuje 12 SP dla 2 sojuszników z najniższym SP  
Moneta 1: [Koniec Ataku Krytycznego] leczy 1 sojusznika z najniższym aktualnym procentem HP po 6 HP; odzyskuje 6 SP dla 1 sojusznika z najniższym SP

*Od ulepszenia 4:* Moneta 1: [Koniec Ataku Awersem] leczy 2 sojuszników z najniższym aktualnym procentem HP po 15 HP  
Moneta 1: [Koniec Ataku Rewersem] odzyskuje 15 SP dla 2 sojuszników z najniższym SP  
Moneta 1: [Koniec Ataku Krytycznego] leczy 1 sojusznika z najniższym aktualnym procentem HP po 8 HP; odzyskuje 8 SP dla 1 sojusznika z najniższym SP

#### Erozja: Soda

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    1 |
|          3 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    2 |
|          4 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spętania  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spętania  
Moneta 1: [Przy Trafieniu] Nakłada 4 Drżenia

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Spętania  
Moneta 1: [Przy Trafieniu] Nakłada 5 Drżenia

#### Pasywka: Krzyk mew z dalekich mórz

przy pokonaniu wroga 1 sojusznik z najniższym SP odzyskuje 1 SP  
za każde pokonanie wroga wartość leczenia rośnie o 2 (maks. 9)  
rosnąca wartość resetuje się na początku fali

### Wrząca Korozja
HE · Wędrowna Perła · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Będzie mocno szczypać~ Jak raz zatnie, to z rany już nie zejdzie.
- **Erozja E.G.O:** Wchłonąć brud… i zrobić z niego użytek.

#### Przebudzenie: Wrząca Korozja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         17 |        +15 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 2) Rozerwania  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

*Od ulepszenia 3:* [Przed Atakiem] przy HP niższym niż 50% Maks. HP Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 2) Rozerwania  
Moneta 1: [Trafienie Awersem] nakłada 2 Kruchości Obżarstwa następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

*Od ulepszenia 4:* [Przed Atakiem] przy HP niższym niż 50% Maks. HP Waga Ataku +1;  
przy HP niższym niż 25% Maks. HP dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 2) Rozerwania  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Obżarstwa następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

#### Erozja: Wrząca Korozja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         27 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 3) Licznika Rozerwania  
Moneta 1: [Przy Trafieniu] leczy HP równe 20% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
[Przed Atakiem] przy HP niższym niż 50% Maks. HP Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 3) Licznika Rozerwania  
Moneta 1: [Przy Trafieniu] leczy HP równe 30% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
[Przed Atakiem] przy HP niższym niż 50% Maks. HP Waga Ataku +1  
przy HP niższym niż 25% Maks. HP dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada (Rezonans Obżarstwa / 3) Licznika Rozerwania  
Moneta 1: [Przy Trafieniu] leczy HP równe 50% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 2 Więzy następnej tury

#### Pasywka: Zielony śluz

przy trafieniu tej jednostki jeżeli HP niższe niż 50% Maks. HP nakłada 1 [Rozerwanie] na atakującego. (uruchamia się (Absolutny Rezonans Obżarstwa) razy na turę)

### Głuche Zawodzenie
TETH · Zapłakana Ropucha · Standard

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Serce wstrząśnięte smutkiem pęka… o, tak.
- **Erozja E.G.O:** Płaczmy razem… aż ciała nam pękną.

#### Przebudzenie: Głuche Zawodzenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* jeżeli cel ma [Drżenie], zadaje +( + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 20%)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* jeżeli cel ma [Drżenie], zadaje +((Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 25%)  
- przy Absolutnym Rezonansie 4+ zamiast tego zadaje +(5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 35%)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Konwersja Amplitudy] na [Drżenie - Rezonans]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* jeżeli cel ma [Drżenie], zadaje +(5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 30%)  
- przy Absolutnym Rezonansie 4+ zamiast tego zadaje +(7,5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 1,5)% obrażeń (maks. 40%)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i 3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Konwersja Amplitudy] na [Drżenie - Rezonans]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Erozja: Głuche Zawodzenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         26 |         −8 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli cel ma [Drżenie], zadaje +( + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 25%)  
- przy Absolutnym Rezonansie 4+ wartość maksymalna powyższych obrażeń rośnie do 35%  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i 3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli cel ma [Drżenie], zadaje +((Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 30%)  
- przy Absolutnym Rezonansie 4+ zamiast tego zadaje +(5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 40%)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Drżenie] i 3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Konwersja Amplitudy] na [Drżenie - Rezonans]  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia]. zmniejsza Licznik [Drżenie] celu o 1.  
Moneta 1: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli cel ma [Drżenie], zadaje +(5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 2)% obrażeń (maks. 40%)  
- przy Absolutnym Rezonansie 4+ zamiast tego zadaje +(7,5 + (Siła [Drżenie] celu + Licznik [Drżenie] celu) / 1,5)% obrażeń (maks. 50%)  
Moneta 1: [Przy Trafieniu] nakłada 6 [Drżenie] i +6 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Konwersja Amplitudy] na [Drżenie - Rezonans]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Pasywka: Przygnębienie

przy wywołaniu [Wybuch Drżenia] na wrogu Umiejętnością tej jednostki nakłada na wroga 1 [Spadek Poziomu Ataku] i 2 [Spadek Poziomu Obrony] następnej tury. (3 razy na turę, wliczając Umiejętności E.G.O)

### Pętla
TETH · Łowczyni Róż · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wystarczy pobiec z prądem~ No proszę, tu się schowałeś?
- **Erozja E.G.O:** Ha, ha! Mam cię~! Tak to się kończy, gdy ktoś nie zna swojego miejsca i ucieka.

#### Przebudzenie: Pętla

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |          4 |         +2 |      4 |           +0 |    1 |
|          3 | Obżar. | Hit |          4 |         +2 |      4 |           +0 |    2 |

*Od ulepszenia 1:* Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
Moneta 2: [Przy Trafieniu] nakłada 2 [Pętla]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Rozerwanie] za każde 2 Rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

*Od ulepszenia 3:* jeżeli suma Szybkości tej jednostki i celu wynosi 6+, Moc Monety +1  
Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] zyskuje 2 [Pośpiech] następnej tury  
Moneta 2: [Przy Trafieniu] nakłada 2 [Pętla]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Rozerwanie] za każde 2 Rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy Trafieniu] losowo rozdziela (Szybkość tej jednostki / 2) [Krwawienie] między cele ataku (maks. 3)  
Moneta 4: [Przy Trafieniu] losowo rozdziela (Szybkość tej jednostki / 2) [Rozerwanie] między cele ataku (maks. 3)

*Od ulepszenia 4:* jeżeli suma Szybkości tej jednostki i celu wynosi 6+, Moc Monety +1  
Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] zyskuje 2 [Pośpiech] następnej tury  
Moneta 2: [Przy Trafieniu] nakłada 2 [Pętla]  
Moneta 3: [Przy Trafieniu] nakłada 2 [Spadek Leczenia HP] następnej tury  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Rozerwanie] za każde 2 Rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy Trafieniu] losowo rozdziela [Krwawienie] równe Szybkości tej jednostki między cele ataku (maks. 7)  
Moneta 4: [Przy Trafieniu] losowo rozdziela [Rozerwanie] równe Szybkości tej jednostki między cele ataku (maks. 7)

#### Erozja: Pętla

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |          5 |         +3 |      3 |           +2 |    1 |
|          3 | Obżar. | Hit |          5 |         +3 |      3 |           +2 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada 3 [Pętla]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Rozerwanie]  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Krwawienie] celu (maks. 20%)  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Rozerwanie] celu (maks. 20%)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli suma Szybkości tej jednostki i celu wynosi 6+, Moc Monety +1  
Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] zyskuje 2 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 3 [Pętla]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Krwawienie] celu (maks. 30%)  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Rozerwanie] celu (maks. 30%)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli suma Szybkości tej jednostki i celu wynosi 6+, Moc Monety +1  
Moc Monety +1 za każde 7 [Rozerwanie] celu (maks. 2)  
[Przed Atakiem] zyskuje 2 [Pośpiech] następnej tury  
[Przed Atakiem] przy Rezonansie Obżarstwa lub Żądzy 4+ Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 3 [Pętla]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Spadek Leczenia HP] następnej tury  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Krwawienie] celu (maks. 30%)  
Moneta 3: [Przy Trafieniu] zadaje +1% obrażeń za każde [Rozerwanie] celu (maks. 30%)

#### Pasywka: Czas łowów

jeżeli [Rozerwanie] lub [Krwawienie] pokonuje wroga lub sojusznika, nakłada 2 [Pętla] na losowego wroga i zyskuje 1 [Pośpiech] następnej tury (1 raz na turę)

### Łzy Skażonej Krwi
WAW · Yinglong · Season 6: Zàng Huā Yín

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Z pokorą przyjmuję winę i karę, jaką słusznie wymierzasz memu ciału.
- **Aktywacja E.G.O:** Zadumą przesłonię czyste niebo; ofiarując to jedno ciało, wyleję na ziemię całą krew.
- **Erozja E.G.O:** Skoro splugawione ciało nie ma nawet nieba, do którego mogłoby wstąpić… Wszystko, co zwą złem! Pozostańmy razem na wieki!

#### Przebudzenie: Łzy Skażonej Krwi - Początek [汚血泣淚 - 始]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         20 |        −10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Niestarciowy]  
ignoruje Umiejętność Obrony celu  
ta Umiejętność nie trafia wrogów  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: ta jednostka otrzymuje obrażenia stałe równe Mocy Końcowej tej Umiejętności  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

*Od ulepszenia 3:* [Niestarciowy]  
ignoruje Umiejętność Obrony celu  
ta Umiejętność nie trafia wrogów  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: ta jednostka otrzymuje obrażenia stałe równe Mocy Końcowej tej Umiejętności  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

*Od ulepszenia 4:* [Niestarciowy]  
ignoruje Umiejętność Obrony celu  
ta Umiejętność nie trafia wrogów  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: ta jednostka otrzymuje obrażenia stałe równe Mocy Końcowej tej Umiejętności  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

#### Wymiana umiejętności: Łzy Skażonej Krwi - Koniec [汚血泣淚 - 終]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |          4 |         +4 |      4 |           +5 |    7 |
|          4 | Obżar. | Penetrate |          4 |         +5 |      4 |           +5 |    7 |

*Od ulepszenia 1:* ta Umiejętność nie zużywa zasobów E.G.O  
[Niestarciowy]  
zadaje +2% obrażeń za każde [Klin Pogrzebania Kwiatów [埋花櫼]] na tej jednostce (maks. 6%)  
zadaje +4% obrażeń za każde [Skażona Krew] na tej jednostce (maks. 20%)  
[Przy Użyciu] przy 5+ [Rozerwanie] głównego celu Moc Monety +1  
[Przy Użyciu] przy 3+ [Skażona Krew] Waga Ataku +1, Moc Bazowa +1  
[Koniec Ataku] usuwa [Klin Pogrzebania Kwiatów [埋花櫼]] i [Skażona Krew] od tej jednostki, po czym ginie  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

*Od ulepszenia 3:* ta Umiejętność nie zużywa zasobów E.G.O  
[Niestarciowy]  
zadaje +3% (maks. 9%) obrażeń za każde [Klin Pogrzebania Kwiatów [埋花櫼]] na tej jednostce  
zadaje +6% (maks. 30%) obrażeń za każde [Skażona Krew] na tej jednostce  
[Przy Użyciu] Moc Monety +1 za każde 5 [Rozerwanie] głównego celu (maks. 2)  
[Przy Użyciu] przy 3+ [Skażona Krew] Waga Ataku +1, Moc Bazowa +1  
- przy 4+ [Skażona Krew] zamiast tego Waga Ataku +2, Moc Bazowa +2  
[Koniec Ataku] usuwa [Klin Pogrzebania Kwiatów [埋花櫼]] i [Skażona Krew] od tej jednostki, po czym ginie  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

*Od ulepszenia 4:* ta Umiejętność nie zużywa zasobów E.G.O  
[Niestarciowy]  
zadaje +3% obrażeń za każde [Klin Pogrzebania Kwiatów [埋花櫼]] na tej jednostce (maks. 9%)  
zadaje +6% obrażeń za każde [Skażona Krew] na tej jednostce (maks. 30%)  
[Przy Użyciu] Moc Monety +1 za każde 5 [Rozerwanie] głównego celu (maks. 3)  
[Przy Użyciu] przy 3+ [Skażona Krew] Waga Ataku +1, Moc Bazowa +1  
- przy 4+ [Skażona Krew] zamiast tego Waga Ataku +2, Moc Bazowa +2  
- przy 5+ [Skażona Krew] zamiast tego Waga Ataku +3, Moc Bazowa +3  
[Koniec Ataku] usuwa [Klin Pogrzebania Kwiatów [埋花櫼]] i [Skażona Krew] od tej jednostki, po czym ginie  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

#### Erozja: Łzy Skażonej Krwi - Początek [汚血泣淚 - 始]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         12 |         −3 |      4 |           +5 |    7 |
|          3 | Obżar. | Penetrate |         12 |         −2 |      4 |           +5 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 4: [Moneta Niezniszczalna]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
- przy najwyższym Rezonansie 6+ zamiast tego Waga Ataku +2  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Koniec Ataku] zyskuje [Klin Pogrzebania Kwiatów [埋花櫼]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

#### Pasywka: Płacz łzami [泣淚]

jeżeli cel ginie po Umiejętności ataku lub kontrataku tej jednostki  
- następnej tury zyskuje 2 [Pośpiech] (1 raz na turę)  
- następnej tury nakłada na wszystkich sojuszników, wliczając tę jednostkę, 1 zwiększenia zadawanych obrażeń dla typu fizycznego i Grzechu tej Umiejętności (1 raz na turę)  
- następnej tury nakłada 1 [Spadek Mocy Ataku] na wszystkich wrogów (1 raz na turę)  
  
przy śmierci tej jednostki  
- następnej tury nakłada 1 [Wzrost Obrażeń Obżarstwa] i 1 [Wzrost Obrażeń Przebicia] na wszystkich sojuszników (1 raz na turę)  
- następnej tury nakłada 1 [Spadek Mocy Ataku] na wszystkich wrogów (1 raz na turę)

### Wolę Być Sobą
HE · Ling · Collaboration - Limited

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mdłe światło lampy rozlało się po starannie złożonym papierze; jedna kreska wiersza została smokiem na pustym kamieniu do tuszu.
- **Erozja E.G.O:** Jeden oddech burzy błękitny nieboskłon.
- **Erozja E.G.O:** Zlany w jedno pogłos niech uderzy w wieczorny dzwon!

#### Przebudzenie: Wolę Być Sobą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |          8 |         +6 |      2 |           +3 |    4 |
|          4 | Pycha  | Slash |         10 |         +6 |      2 |           +3 |    4 |

*Od ulepszenia 1:* [Przy Użyciu] zyskuje 2 [Oddech]  
[Przed Atakiem] przy sumie 5+ (Siła [Oddech] + Licznik [Oddech]) Moc Końcowa +1  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer], zadaje +15% obrażeń  
[Przed Atakiem] jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +27% obrażeń  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 2: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech] / 2)% obrażeń przy trafieniu krytycznym (maks. 15%)  
Moneta 2: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +((Siła [Oddech] + Licznik [Oddech]) / 2)% obrażeń przy trafieniu krytycznym (maks. 30%)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 3:* [Przy Użyciu] zyskuje 3 [Oddech]  
[Przed Atakiem] Moc Końcowa +1 za każde 5 (Siła [Oddech] + Licznik [Oddech]) (maks. 2)  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer], Waga Ataku +1, zadaje +15% obrażeń  
[Przed Atakiem] jeżeli ta jednostka ma [Wyższy Thunderer], Waga Ataku +2, zadaje +27% obrażeń  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 2: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech] / 2)% obrażeń przy trafieniu krytycznym (maks. 20%)  
Moneta 2: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +((Siła [Oddech] + Licznik [Oddech]) / 2)% obrażeń przy trafieniu krytycznym (maks. 40%)  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] zyskuje 4 [Oddech]  
[Przed Atakiem] Moc Końcowa +1 za każde 5 (Siła [Oddech] + Licznik [Oddech]) (maks. 3)  
[Przed Atakiem] jeżeli ta jednostka nie ma [Thunderer] ani [Wyższy Thunderer], odzyskuje połowę zasobów E.G.O i SP zużytych przez tę Umiejętność (zaokrąglone w dół. ten efekt dotyczy także Umiejętności Korozji, jeżeli uruchomiła się przez prawdopodobieństwo „To Corrode” przy użyciu Umiejętności Przebudzenia)  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer], Waga Ataku +1, zadaje +25% obrażeń  
[Przed Atakiem] jeżeli ta jednostka ma [Wyższy Thunderer], Waga Ataku +2, zadaje +45% obrażeń  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 2: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech])% obrażeń przy trafieniu krytycznym (maks. 20%)  
Moneta 2: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +(Siła [Oddech] + Licznik [Oddech])% obrażeń przy trafieniu krytycznym (maks. 40%)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Zatonięcie]

#### Erozja: Wolę Być Sobą

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          2 |         +3 |      3 |           +5 |    5 |
|          4 | Pycha  | Penetrate |          4 |         +4 |      3 |           +5 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zyskuje 2 [Oddech] i +2 Licznika [Oddech]  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], Moc Monety +1  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] zadaje obrażenia Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech] / 2)% obrażeń przy trafieniu krytycznym (maks. 20%)  
Moneta 3: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +((Siła [Oddech] + Licznik [Oddech]) / 2)% obrażeń przy trafieniu krytycznym (maks. 40%)  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Pychy równe 25% zadanych obrażeń (maks. 25)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zyskuje 3 [Oddech] i +3 Licznika [Oddech]  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], Waga Ataku +1, Moc Bazowa +1, Moc Monety +1  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] zadaje obrażenia Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech] / 2)% obrażeń przy trafieniu krytycznym (maks. 30%)  
Moneta 3: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +((Siła [Oddech] + Licznik [Oddech]) / 2)% obrażeń przy trafieniu krytycznym (maks. 60%)  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Pychy równe 25% zadanych obrażeń (maks. 25)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zyskuje 4 [Oddech] i +4 Licznika [Oddech]  
[Przed Atakiem] jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], Waga Ataku +2, Moc Bazowa +2, Moc Monety +2  
[Koniec Ataku] zyskuje 5 [Thunderer]  
- jeżeli ta jednostka ma [Thunderer] lub [Wyższy Thunderer], zużywa je wszystkie i zyskuje 5 [Wyższy Thunderer]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zadaje obrażenia Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] zadaje obrażenia Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: jeżeli ta jednostka ma [Thunderer], zadaje +(Siła [Oddech])% obrażeń przy trafieniu krytycznym (maks. 30%)  
Moneta 3: jeżeli ta jednostka ma [Wyższy Thunderer], zadaje +(Siła [Oddech] + Licznik [Oddech])% obrażeń przy trafieniu krytycznym (maks. 60%)  
Moneta 3: [Przy Trafieniu] nakłada 2 [Zatonięcie], +2 Licznika [Zatonięcie]  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Pychy równe 25% zadanych obrażeń (maks. 25)

#### Pasywka: Pisać wiersze i upijać się winem

Koniec tury: spośród zasobów E.G.O zużywanych przy użyciu To Remain Oneself Hong Lu (Nieczułość, Przygnębienie, Pycha) zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu.  
  
zadaje +1% obrażeń za każde 1 skumulowane zużycie lub utratę [Thunderer] lub [Wyższy Thunderer] w tej walce (maks. 15%)

### Odrzucenie
ZAYIN · Mieszkaniec Metropolaris · Season 8: Punctum

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** I ty kiedyś zatęsknisz. Za naszym światem. Aaa… Aaach…!
- **Aktywacja E.G.O:** I ty kiedyś zatęsknisz. Za naszym światem.
- **Aktywacja E.G.O:** Aaa…
- **Aktywacja E.G.O:** Aaach…!
- **Erozja E.G.O:** Nie! Nie! Nie! Nie zbliżaj się, nie wyciągaj do mnie ręki!!

#### Przebudzenie: Odrzucenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         10 |         +6 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje +1 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 6 Licznika [Ładunek] i nakłada 5 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 5 jednostek, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2

*Od ulepszenia 3:* [Przy Użyciu] zyskuje Moc Walce równą Siły [Ładunek] tej jednostki (maks. 2)  
[Przed Atakiem] zyskuje +3 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 8 Licznika [Ładunek] i nakłada 5 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 6 jednostek, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] nakłada 1 [Fotopobudzenie]

*Od ulepszenia 4:* [Przy Użyciu] zyskuje Moc Walce równą Siły [Ładunek] tej jednostki (maks. 3)  
[Przed Atakiem] zyskuje +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 10 Licznika [Ładunek] i nakłada 5 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 7 jednostek, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Fotopobudzenie]

#### Erozja: Odrzucenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         22 |         −6 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +15% obrażeń celom posiadającym Tarczę  
[Przed Atakiem] Moc Bazowa -6 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] zyskuje +3 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 6 Licznika [Ładunek] i nakłada 7 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 5 jednostek, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Początek Monety] zużywa do 10 Licznika [Ładunek], po czym ta Moneta zyskuje Moc Końcową równą zużytej wartości

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +20% obrażeń celom posiadającym Tarczę  
[Przed Atakiem] Moc Bazowa -6 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] zyskuje Moc Końcową równą Siły [Ładunek] tej jednostki (maks. 2)  
[Przed Atakiem] zyskuje +4 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 8 Licznika [Ładunek] i nakłada 7 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 6 jednostek, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Początek Monety] zużywa do 10 Licznika [Ładunek], po czym ta Moneta zyskuje Moc Końcową równą zużytej wartości  
Moneta 2: [Przy Trafieniu] nakłada 1 [Fotopobudzenie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +25% obrażeń celom posiadającym Tarczę  
[Przed Atakiem] Moc Bazowa -6 za każdą zniszczoną Monetę (maks. -12)  
[Przed Atakiem] zyskuje Moc Końcową równą Siły [Ładunek] tej jednostki (maks. 3)  
[Przed Atakiem] zyskuje +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa do 10 Licznika [Ładunek] i nakłada 7 [Bariera Ładunku] na tę jednostkę oraz na (1 + (zużyty Licznik [Ładunek] / 2)) losowych innych sojuszników (maks. 7 jednostek, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Początek Monety] zużywa do 10 Licznika [Ładunek], po czym ta Moneta zyskuje Moc Końcową równą zużytej wartości  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Fotopobudzenie]

#### Pasywka: Miasto, w którym nikt nikogo nie skrzywdzi

Maks. Licznik [Ładunek] +5  
  
3. Umiejętność tej jednostki (poza Umiejętnościami E.G.O) zużywająca Licznik [Ładunek] lub Szczególne [Ładunek] zadaje +10% obrażeń  
  
Koniec tury: jeżeli ta jednostka nie była trafiona w tej turze, odzyskuje 4 SP  
- jeżeli ta jednostka ma 2+ Podstawowe Umiejętności Ataku z Monetą Minus, zamiast tego traci 4 SP (nie obniża SP tej jednostki poniżej -40)

### Miecz Hartowany Łzami
HE · Rycerz Rozpaczy · Walpurgisnacht - X

*Wyłączny Sprzęt E.G.O Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ten miecz, hartowany niedotrzymanymi przysięgami… zna chyba żal głębszy niż wszystko inne… bo nie został nikt, z kim dzieliłby smutek…
- **Aktywacja E.G.O:** Ten miecz, hartowany niedotrzymanymi przysięgami…
- **Aktywacja E.G.O:** zna chyba żal głębszy niż wszystko inne…
- **Aktywacja E.G.O:** bo nie został nikt, z kim dzieliłby smutek…
- **Aktywacja E.G.O:** Wezmę na siebie część twojego smutku…
- **Aktywacja E.G.O:** zwiążę go wytartymi przysięgami…
- **Aktywacja E.G.O:** niech zatonie w najgłębszym zakątku serca…
- **Erozja E.G.O:** Niedotrzymane przysięgi… i wytarta duma… niech zakrzepną i znikną.

#### Przebudzenie: Miecz Hartowany Łzami

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         10 |         +6 |      2 |           +3 |    1 |
|          4 | Pycha  | Penetrate |         10 |         +7 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Stały Cel]  
[Dwubiegunowość]  
zadaje +20% obrażeń za każde [Miecz Hartowany Łzami] na tej jednostce  
[Przed Atakiem] zadaje +1% obrażeń za każde 20 [Wytarta duma] na tej jednostce  
[Przed Atakiem] jeżeli celem jest wróg, Waga Ataku +2  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] przy 999 [Wytarta duma] zużywa wszystkie Liczniki [Wytarta duma], by następnej tury zyskać 1 [Wzrost Obrażeń Krytycznych]  
  
[Koniec Ataku] zyskuje 1 [Miecz Hartowany Łzami]  
[Koniec Ataku] zyskuje 100 [Wytarta duma]  
  
[Koniec Ataku] jeżeli celem jest sojusznik:  
- jeżeli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada 2 [Wzrost Obrażeń]  
- nakłada 5 Siły [Oddech]  
- nakłada +3 Licznika [Oddech] na cel  
- nakłada +6 Licznika [Ładunek] na cel  
- nakłada Tarczę równą 20% Maks. HP tej jednostki  
- nakłada [Ochrona Rycerza]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]

*Od ulepszenia 3:* [Stały Cel]  
[Dwubiegunowość]  
zadaje +30% obrażeń za każde [Miecz Hartowany Łzami] na tej jednostce  
zadaje +30% obrażeń za każdego celu ataku o Wadze Ataku niższej niż tej Umiejętności (w walkach skupionych rozpatrywane per Część)  
[Przed Atakiem] zadaje +1% obrażeń za każde 20 [Wytarta duma] na tej jednostce  
[Przed Atakiem] jeżeli celem jest wróg, Waga Ataku +2  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] przy 999 [Wytarta duma] zużywa wszystkie Liczniki [Wytarta duma], by następnej tury zyskać 1 [Wzrost Obrażeń Krytycznych]  
  
[Koniec Ataku] zyskuje 1 [Miecz Hartowany Łzami]  
[Koniec Ataku] zyskuje 100 [Wytarta duma]  
  
[Koniec Ataku] jeżeli celem jest sojusznik:  
- jeżeli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada 2 [Wzrost Obrażeń]  
- nakłada 5 Siły [Oddech]  
- nakłada +3 Licznika [Oddech] na cel  
- nakłada +6 Licznika [Ładunek] na cel  
- nakłada Tarczę równą 20% Maks. HP tej jednostki  
- nakłada [Ochrona Rycerza]  
- odzyskuje 15 SP na tej jednostce i celu  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Stały Cel]  
[Dwubiegunowość]  
zadaje +50% obrażeń za każde [Miecz Hartowany Łzami] na tej jednostce  
zadaje +50% obrażeń za każdego celu ataku o Wadze Ataku niższej niż tej Umiejętności (w walkach skupionych rozpatrywane per Część)  
[Przed Atakiem] zadaje +1% obrażeń za każde 20 [Wytarta duma] na tej jednostce  
[Przed Atakiem] jeżeli celem jest wróg, Waga Ataku +2  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] przy 999 [Wytarta duma] zużywa wszystkie Liczniki [Wytarta duma], by następnej tury zyskać 1 [Wzrost Obrażeń Krytycznych]  
  
[Koniec Ataku] zyskuje 1 [Miecz Hartowany Łzami]  
[Koniec Ataku] zyskuje 100 [Wytarta duma]  
  
[Koniec Ataku] jeżeli celem jest sojusznik:  
- jeżeli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada 2 [Wzrost Obrażeń]  
- nakłada 5 Siły [Oddech]  
- nakłada +3 Licznika [Oddech] na cel  
- nakłada +6 Licznika [Ładunek] na cel  
- nakłada Tarczę równą 20% Maks. HP tej jednostki  
- nakłada [Ochrona Rycerza]  
- odzyskuje 15 SP na tej jednostce i celu  
- usuwa 1 losowy usuwalny negatywny efekt nałożony na cel  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: Zadaje +30% obrażeń przy trafieniu krytycznym

#### Erozja: Miecz Hartowany Łzami

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         17 |         −4 |      3 |           +5 |    3 |
|          4 | Pycha  | Penetrate |         17 |         −3 |      3 |           +5 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Końcowa +2 za każde [Miecz Hartowany Łzami] na tej jednostce  
[Przed Atakiem] zadaje +1% obrażeń za każde 10 [Wytarta duma] na tej jednostce  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. 9)  
  
[Koniec Ataku] odzyskuje SP równe ([Miecz Hartowany Łzami] na tej jednostce x 5), po czym ten efekt wygasa  
[Koniec Ataku] [Wytarta duma] na tej jednostce wygasa  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Końcowa +2 za każde [Miecz Hartowany Łzami] na tej jednostce  
zadaje +30% obrażeń za każdego celu ataku o Wadze Ataku niższej niż tej Umiejętności (w walkach skupionych rozpatrywane per Część)  
[Przed Atakiem] zadaje +1% obrażeń za każde 10 [Wytarta duma] na tej jednostce  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. 9)  
  
[Koniec Ataku] odzyskuje SP równe ([Miecz Hartowany Łzami] na tej jednostce x 5), po czym ten efekt wygasa  
[Koniec Ataku] [Wytarta duma] na tej jednostce wygasa  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Mocy Przebicia] (1 raz na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Obrażeń Przebicia] (1 raz na turę)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Obrażeń Pychy] (1 raz na turę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy 999 [Wytarta duma] Moc Końcowa +3  
Moc Końcowa +3 za każde [Miecz Hartowany Łzami] na tej jednostce  
zadaje +50% obrażeń za każdego celu ataku o Wadze Ataku niższej niż tej Umiejętności (w walkach skupionych rozpatrywane per Część)  
zadaje +10% obrażeń za każdego pokonanego sojusznika  
[Przed Atakiem] zadaje +1% obrażeń za każde 10 [Wytarta duma] na tej jednostce  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] zyskuje +6 Licznika [Ładunek]  
[Przed Atakiem] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. 9)  
  
[Koniec Ataku] odzyskuje SP równe ([Miecz Hartowany Łzami] na tej jednostce x 5), po czym ten efekt wygasa  
[Koniec Ataku] [Wytarta duma] na tej jednostce wygasa  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Mocy Przebicia] (1 raz na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Obrażeń Przebicia] (1 raz na turę)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Wrażliwość na Przebicie] w następnej turze  
Moneta 3: [Przy Trafieniu] następnej tury zyskuje 1 [Wzrost Obrażeń Pychy] (1 raz na turę)

#### Pasywka: Z otchłani rozpaczy

Odporności tej jednostki na typy ataku wyższe niż 1,5 są korygowane do 1,5 (z wyłączeniem stanu Przełamania)  
jeżeli ta jednostka jest Przełamana, otrzymuje -30% obrażeń (w tym wymuszone Przełamanie)  
  
przy 999 [Wytarta duma] użycie Umiejętności E.G.O „Miecz Hartowany Łzami” (zarówno Przebudzenia, jak i Korozji) nie zużywa zasobów E.G.O  
  
zyskuje [Wytarta duma] równe obrażeniom otrzymanym przez sojuszników, wliczając tę jednostkę (wliczając obrażenia Tarczy)  
przy śmierci sojusznika zyskuje 1 [Miecz Hartowany Łzami] (1 raz na turę)  
przy pokonaniu sojusznika posiadającego [Ochrona Rycerza] zyskuje 1 [Miecz Hartowany Łzami] (1 raz na turę)  
  
Poziom Ataku +1 i Poziom Obrony -1 za każdych 2 pokonanych sojuszników (maks. 5)
