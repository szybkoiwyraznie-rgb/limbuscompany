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

| Karta                 | Podtytuł              |
| --------------------- | --------------------- |
| Kraina Złudzeń        | Bazowe E.G.O: Hong Lu |
| Różowe Pożądanie      | E.G.O: Hong Lu        |
| Rozdzieracz Wymiarów  | E.G.O: Hong Lu        |
| Soda                  | E.G.O: Hong Lu        |
| Wrząca Korozja        | E.G.O: Hong Lu        |
| Głuche Zawodzenie     | E.G.O: Hong Lu        |
| Pętla                 | E.G.O: Hong Lu        |
| Łzy Skażonej Krwi     | E.G.O: Hong Lu        |
| Wolę Być Sobą         | E.G.O: Hong Lu        |
| Odrzucenie            | E.G.O: Hong Lu        |
| Miecz Hartowany Łzami | E.G.O: Hong Lu        |

## Karty

### Kraina Złudzeń
ZAYIN · Standard

*Bazowe E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nawet piekielne ognie gasną w końcu, gdy je zmyć.
- **Aktywacja E.G.O:** Zajrzyjmy do świata złudzeń.
- **Aktywacja E.G.O:** Choćby i daremne było zmywać wszelką nietrwałość i obojętność… chętnie rzucę się w ten burzliwy świat.

#### Przebudzenie: Kraina Złudzeń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         11 |        +10 |      1 |           +0 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Zatonięcie 2

*Od ulepszenia 3:* [Po ataku] Odzyskuje 15 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5

*Od ulepszenia 4:* [Po ataku] Odzyskuje 15 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
Moneta 1: [Po ataku] W następnej turze skuteczność obniżania Poczytalności wszystkich sojuszników -2, a utrata Poczytalności przy użyciu E.G.O -2

#### Wariant inscenizacyjny: Kraina Złudzeń

*Wersja inscenizacyjna z karty „Kraina Złudzeń” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         11 |        +10 |      1 |           +0 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +10 |      1 |           +0 |    3 |

[Po ataku] Ta jednostka i sojusznicy odzyskują 15 pkt Poczytalności  
[Po ataku] Usuwa Oparzenie z siebie i sojuszników  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 5

#### Pasywka: Zmarszczki na wodzie

Na początku walki sojusznik z najniższą Poczytalnością odzyskuje tyle pkt Poczytalności, ile wynosi najwyższy własny pełny rezonans na panelu sterowania  
Nie dotyczy sojuszników w Panice

### Różowe Pożądanie
TETH · Różowe Trzewiki · Season 1: Orientation

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ścisnę cię tylko tyle, ile trzeba.
- **Erozja E.G.O:** Razem, stuk… stuk…

#### Przebudzenie: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         17 |         +9 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    1 |
|          4 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 4

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 5

#### Erozja: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         27 |        −15 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         30 |        −15 |      1 |           +0 |    1 |
|          4 | Żądza  | Penetrate |         30 |        −15 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 2  
Moneta 1: [Przy trafieniu reszką] Nakłada na następną turę: Spętanie 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 4  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel o najwyższej szybkości  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 5  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 4

#### Pasywka: Krępujące wstążki

Po ataku pierwszą od lewej umiejętnością na panelu sterowania nakłada na jej cel  
na następną turę: Podatność na Żądzę (wartość: pełny rezonans Żądzy / 4)

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Standard

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Żeby przejść do następnego świata… hop! O, tutaj!
- **Erozja E.G.O:** Przecież wcale… nie muszę tam być… Hi, hi.

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         20 |         +6 |      1 |           +1 |    1 |
|          3 | Pycha  | Slash |         22 |         +6 |      1 |           +1 |    1 |
|          4 | Pycha  | Slash |         22 |         +6 |      1 |           +1 |    3 |

*Od ulepszenia 1:* Atakuje cel stojący najdalej z tyłu (tylko w zwykłych walkach)  
  
[Przed atakiem] Licznik Ładunku +3. W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność 1, Pęknięcie Wymiaru 2

*Od ulepszenia 3:* Atakuje cel stojący najdalej z tyłu (tylko w zwykłych walkach)  
  
[Przed atakiem] Licznik Ładunku +5. W następnej turze zyskuje Przyspieszenie 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność 1, Pęknięcie Wymiaru 4

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         22 |        +10 |      1 |           +5 |    1 |
|          3 | Pycha  | Slash |         24 |        +10 |      1 |           +5 |    1 |
|          4 | Pycha  | Slash |         24 |        +10 |      1 |           +5 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z największym obecnym HP  
  
[Przed atakiem] W następnej turze zyskuje Przyspieszenie 2.  
Zużywa: Ładunek (licznik 10), by nakładane przy trafieniu Podatność i Pęknięcie Wymiaru wzrosły o +1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność 1, Pęknięcie Wymiaru 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z największym obecnym HP  
  
[Przed atakiem] W następnej turze zyskuje Przyspieszenie 3.  
Zużywa: Ładunek (licznik 10), by nakładane przy trafieniu Podatność i Pęknięcie Wymiaru wzrosły o +2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność 1, Pęknięcie Wymiaru 4

#### Pasywka: Przywrócenie splątanych zjawisk

Po trafieniu wroga z negatywnym efektem licznik Ładunku +1 (maks. 4 razy na turę)  
Gdy HP spada do 0, zużywa cały licznik Ładunku i odzyskuje HP proporcjonalnie do zużytej wartości (1 raz na walkę; maks. 25% całkowitego HP)

### Soda
TETH · Wellcheers · Season 2: Reminiscence [M.O.R.Z.E.]

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No i proszę~ Przemiana zakończona! Hm, pełna ładownia!
- **Erozja E.G.O:** Mewy… ciągle słyszę krzyk mew…!

#### Przebudzenie: Soda

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    1 |
|          3 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    2 |
|          4 | Zazdrość | Hit |         20 |         +7 |      1 |           −5 |    3 |

*Od ulepszenia 1:* Moneta 1: [Po ataku orłem] 2 sojuszników z najniższym procentem HP odzyskuje po 10 pkt HP  
Moneta 1: [Po ataku reszką] 2 sojuszników z najniższą Poczytalnością odzyskuje po 10 pkt Poczytalności

*Od ulepszenia 3:* Moneta 1: [Po ataku orłem] 2 sojuszników z najniższym procentem HP odzyskuje po 12 pkt HP  
Moneta 1: [Po ataku reszką] 2 sojuszników z najniższą Poczytalnością odzyskuje po 12 pkt Poczytalności  
Moneta 1: [Po ataku krytycznym] 1 sojusznik z najniższym procentem HP odzyskuje 6 pkt HP, 1 sojusznik z najniższą Poczytalnością odzyskuje 6 pkt Poczytalności

*Od ulepszenia 4:* Moneta 1: [Po ataku orłem] 2 sojuszników z najniższym procentem HP odzyskuje po 15 pkt HP  
Moneta 1: [Po ataku reszką] 2 sojuszników z najniższą Poczytalnością odzyskuje po 15 pkt Poczytalności  
Moneta 1: [Po ataku krytycznym] 1 sojusznik z najniższym procentem HP odzyskuje 8 pkt HP, 1 sojusznik z najniższą Poczytalnością odzyskuje 8 pkt Poczytalności

#### Erozja: Soda

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    1 |
|          3 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    2 |
|          4 | Zazdrość | Hit |         25 |        −15 |      1 |           −3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 5

#### Pasywka: Krzyk mew z dalekich mórz

Po śmierci wroga 1 sojusznik z najniższą Poczytalnością odzyskuje 1 pkt Poczytalności  
Z każdą śmiercią wroga odzyskiwana wartość rośnie o 2 (maks. 9)  
Na początku fali przyrost jest zerowany

### Wrząca Korozja
HE · Wędrowna Perła · Season 3: Bon Voyage

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Będzie mocno szczypać~ Jak raz zatnie, to z rany już nie zejdzie.
- **Erozja E.G.O:** Wchłonąć brud… i zrobić z niego użytek.

#### Przebudzenie: Wrząca Korozja

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         17 |        +15 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada Rozerwanie o wartości (rezonans Obżarstwa / 2)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

*Od ulepszenia 3:* [Przed atakiem] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada Rozerwanie o wartości (rezonans Obżarstwa / 2)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Podatność na Obżarstwo 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

*Od ulepszenia 4:* [Przed atakiem] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1  
Poniżej 25% maks. HP: waga ataku dodatkowo +1  
Moneta 1: [Przy trafieniu] Nakłada Rozerwanie o wartości (rezonans Obżarstwa / 2)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Podatność na Obżarstwo 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

#### Erozja: Wrząca Korozja

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         27 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
Moneta 1: [Przy trafieniu] Licznik Rozerwania rośnie o (rezonans Obżarstwa / 3)  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 20% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
[Przed atakiem] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1  
Moneta 1: [Przy trafieniu] Licznik Rozerwania rośnie o (rezonans Obżarstwa / 3)  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP Korpusu  
[Przed atakiem] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1  
Poniżej 25% maks. HP: waga ataku dodatkowo +1  
Moneta 1: [Przy trafieniu] Licznik Rozerwania rośnie o (rezonans Obżarstwa / 3)  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

#### Pasywka: Zielony śluz

Po przyjęciu ciosu, jeśli HP jest poniżej 50% maks. HP, nakłada na atakującego: Rozerwanie 1. (Liczba aktywacji na turę: najwyższy pełny rezonans Obżarstwa)

### Głuche Zawodzenie
TETH · Zapłakana Ropucha · Standard

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Serce wstrząśnięte smutkiem pęka… o, tak.
- **Erozja E.G.O:** Płaczmy razem… aż ciała nam pękną.

#### Przebudzenie: Głuche Zawodzenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Jeśli cel ma efekt [Drżenie]: obrażenia +((moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 20%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* Jeśli cel ma efekt [Drżenie]: obrażenia +((moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 25%)  
- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(5 + (moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 35%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3, [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pogłos])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Jeśli cel ma efekt [Drżenie]: obrażenia +(5 + (moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 30%)  
- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(7,5 + (moc [Drżenie] + licznik [Drżenie] celu) / 1,5)% (maks. 40%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3, [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pogłos])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Erozja: Głuche Zawodzenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         26 |         −8 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Drżenie]: obrażenia +((moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 25%)  
- Przy najwyższym rezonansie 4+ limit obrażeń rośnie do 35%  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3 (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Drżenie]: obrażenia +((moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 30%)  
- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(5 + (moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 40%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3 (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pogłos])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1.  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Drżenie]: obrażenia +(5 + (moc [Drżenie] + licznik [Drżenie] celu) / 2)% (maks. 40%)  
- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(7,5 + (moc [Drżenie] + licznik [Drżenie] celu) / 1,5)% (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 6, [Drżenie] (licznik +6)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pogłos])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Pasywka: Przygnębienie

Gdy umiejętnością wywołuje na wrogu [Wybuch Drżenia], nakłada na następną turę: [Spadek Poziomu Ataku] 1, [Spadek Poziomu Obrony] 2. (maks. 3 razy na turę, w tym umiejętnościami E.G.O)

### Pętla
TETH · Łowczyni Róż · Season 5: Oblivion

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wystarczy pobiec z prądem~ No proszę, tu się schowałeś?
- **Erozja E.G.O:** Ha, ha! Mam cię~! Tak to się kończy, gdy ktoś nie zna swojego miejsca i ucieka.

#### Przebudzenie: Pętla

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |          4 |         +2 |      4 |           +0 |    1 |
|          3 | Obżarstwo | Hit |          4 |         +2 |      4 |           +0 |    2 |

*Od ulepszenia 1:* Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Pętla] 2  
Moneta 3: [Przy trafieniu] [Rozerwanie]: licznik +1 za każde 2 punkty rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 3:* Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Pętla] 2  
Moneta 3: [Przy trafieniu] [Rozerwanie]: licznik +1 za każde 2 punkty rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy trafieniu] Rozdziela losowo między cele ataku: [Krwawienie] (wartość: własna szybkość / 2) (maks. 3)  
Moneta 4: [Przy trafieniu] Rozdziela losowo między cele ataku: [Rozerwanie] (wartość: własna szybkość / 2) (maks. 3)

*Od ulepszenia 4:* Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Pętla] 2  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Osłabienie Leczenia HP] 2  
Moneta 3: [Przy trafieniu] [Rozerwanie]: licznik +1 za każde 2 punkty rezonansu Obżarstwa (maks. 3)  
Moneta 4: [Przy trafieniu] Rozdziela losowo między cele ataku: [Krwawienie] (wartość: własna szybkość) (maks. 7)  
Moneta 4: [Przy trafieniu] Rozdziela losowo między cele ataku: [Rozerwanie] (wartość: własna szybkość) (maks. 7)

#### Erozja: Pętla

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |          5 |         +3 |      3 |           +2 |    1 |
|          3 | Obżarstwo | Hit |          5 |         +3 |      3 |           +2 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Pętla] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Krwawienie] celu (maks. 20%)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Rozerwanie] celu (maks. 20%)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Pętla] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Krwawienie] celu (maks. 30%)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Rozerwanie] celu (maks. 30%)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
[Przed atakiem] Przy rezonansie Obżarstwa lub Żądzy 4+: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Pętla] 3  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Osłabienie Leczenia HP] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Krwawienie] celu (maks. 30%)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Rozerwanie] celu (maks. 30%)

#### Pasywka: Czas łowów

Gdy wróg lub sojusznik zginie od obrażeń efektu [Rozerwanie] lub [Krwawienie], nakłada na 1 losowego wroga: [Pętla] 2 i zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)

### Łzy Skażonej Krwi
WAW · Yinglong · Season 6: Zàng Huā Yín

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Z pokorą przyjmuję winę i karę, jaką słusznie wymierzasz memu ciału.
- **Aktywacja E.G.O:** Zadumą przesłonię czyste niebo; ofiarując to jedno ciało, wyleję na ziemię całą krew.
- **Erozja E.G.O:** Skoro splugawione ciało nie ma nawet nieba, do którego mogłoby wstąpić… Wszystko, co zwą złem! Pozostańmy razem na wieki!

#### Przebudzenie: Łzy Skażonej Krwi - Początek [汚血泣淚 - 始]

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         20 |        −10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Wyklucza starcie]  
Ignoruje umiejętność obronną celu  
Ta umiejętność nie trafia wroga  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: Otrzymuje stałe obrażenia równe mocy końcowej tej umiejętności  
- Te obrażenia nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1

*Od ulepszenia 3:* [Wyklucza starcie]  
Ignoruje umiejętność obronną celu  
Ta umiejętność nie trafia wroga  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: Otrzymuje stałe obrażenia równe mocy końcowej tej umiejętności  
- Te obrażenia nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1

*Od ulepszenia 4:* [Wyklucza starcie]  
Ignoruje umiejętność obronną celu  
Ta umiejętność nie trafia wroga  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: Otrzymuje stałe obrażenia równe mocy końcowej tej umiejętności  
- Te obrażenia nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1

#### Wymiana umiejętności: Łzy Skażonej Krwi - Koniec [汚血泣淚 - 終]

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |          4 |         +4 |      4 |           +5 |    7 |
|          4 | Obżarstwo | Penetrate |          4 |         +5 |      4 |           +5 |    7 |

*Od ulepszenia 1:* Ta umiejętność nie zużywa zasobów E.G.O  
[Wyklucza starcie]  
Obrażenia +2% za każdy punkt efektu [Klin Grzebiący Kwiaty] na sobie (maks. 6%)  
Obrażenia +4% za każdy punkt efektu [Skażona Krew] na sobie (maks. 20%)  
[Przy użyciu] Jeśli [Rozerwanie] głównego celu wynosi co najmniej 5: moc monety +1  
[Przy użyciu] Jeśli [Skażona Krew] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1  
[Po ataku] Znikają z siebie: [Klin Grzebiący Kwiaty], [Skażona Krew]. Potem ginie  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 3:* Ta umiejętność nie zużywa zasobów E.G.O  
[Wyklucza starcie]  
Obrażenia +3% (maks. 9%) za każdy punkt efektu [Klin Grzebiący Kwiaty] na sobie  
Obrażenia +6% (maks. 30%) za każdy punkt efektu [Skażona Krew] na sobie  
[Przy użyciu] Moc monety +1 za każde 5 punktów efektu [Rozerwanie] głównego celu (maks. 2)  
[Przy użyciu] Jeśli [Skażona Krew] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1  
- Przy 4 lub więcej zamiast powyższego waga ataku +2, moc bazowa +2  
[Po ataku] Znikają z siebie: [Klin Grzebiący Kwiaty], [Skażona Krew]. Potem ginie  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 4:* Ta umiejętność nie zużywa zasobów E.G.O  
[Wyklucza starcie]  
Obrażenia +3% za każdy punkt efektu [Klin Grzebiący Kwiaty] na sobie (maks. 9%)  
Obrażenia +6% za każdy punkt efektu [Skażona Krew] na sobie (maks. 30%)  
[Przy użyciu] Moc monety +1 za każde 5 punktów efektu [Rozerwanie] głównego celu (maks. 3)  
[Przy użyciu] Jeśli [Skażona Krew] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1  
- Przy 4 lub więcej zamiast powyższego waga ataku +2, moc bazowa +2  
- Przy 5 lub więcej zamiast powyższego waga ataku +3, moc bazowa +3  
[Po ataku] Znikają z siebie: [Klin Grzebiący Kwiaty], [Skażona Krew]. Potem ginie  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 2

#### Erozja: Łzy Skażonej Krwi - Początek [汚血泣淚 - 始]

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         12 |         −3 |      4 |           +5 |    7 |
|          3 | Obżarstwo | Penetrate |         12 |         −2 |      4 |           +5 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie 4+: waga ataku +1  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 4: [Niezniszczalna Moneta]

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie 4+: waga ataku +1  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie 4+: waga ataku +1  
- Przy najwyższym rezonansie 6+ zamiast powyższego waga ataku +2  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Po ataku] Zyskuje: [Klin Grzebiący Kwiaty]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 1

#### Pasywka: Płacz łzami [泣淚]

Jeśli po zakończeniu własnej umiejętności ataku lub Kontry cel zginął:  
- Zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)  
- Nakłada na następną turę na wszystkich sojuszników (wliczając siebie): wzrost obrażeń typu fizycznego i grzechu tej umiejętności 1 (1 raz na turę)  
- Nakłada na następną turę na wszystkich wrogów: [Spadek Mocy Ataku] 1 (1 raz na turę)  
  
Po śmierci:  
- Nakłada na następną turę na wszystkich sojuszników: [Wzrost Obrażeń od Obżarstwa], [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
- Nakłada na następną turę na wszystkich wrogów: [Spadek Mocy Ataku] 1 (1 raz na turę)

### Wolę Być Sobą
HE · Ling · Collaboration - Limited

*E.G.O: Hong Lu*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mdłe światło lampy rozlało się po starannie złożonym papierze; jedna kreska wiersza została smokiem na pustym kamieniu do tuszu.
- **Erozja E.G.O:** Jeden oddech burzy błękitny nieboskłon.
- **Erozja E.G.O:** Zlany w jedno pogłos niech uderzy w wieczorny dzwon!

#### Przebudzenie: Wolę Być Sobą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |          8 |         +6 |      2 |           +3 |    4 |
|          4 | Pycha  | Slash |         10 |         +6 |      2 |           +3 |    4 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] 2  
[Przed atakiem] Jeśli suma mocy [Oddech] i licznika [Oddech] wynosi co najmniej 5: moc końcowa +1  
[Przed atakiem] Jeśli ma efekt [Thunderer]: obrażenia +15%  
[Przed atakiem] Jeśli ma efekt [Wyższy Thunderer]: obrażenia +27%  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 2: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech] / 2)% (maks. 15%)  
Moneta 2: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +((moc [Oddech] + licznik [Oddech]) / 2)% (maks. 30%)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 3:* [Przy użyciu] Zyskuje: [Oddech] 3  
[Przed atakiem] Za każde 5 pkt sumy mocy [Oddech] i licznika [Oddech]: moc końcowa +1 (maks. 2)  
[Przed atakiem] Jeśli ma efekt [Thunderer]: waga ataku +1, obrażenia +15%  
[Przed atakiem] Jeśli ma efekt [Wyższy Thunderer]: waga ataku +2, obrażenia +27%  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 2: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech] / 2)% (maks. 20%)  
Moneta 2: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +((moc [Oddech] + licznik [Oddech]) / 2)% (maks. 40%)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Oddech] 4  
[Przed atakiem] Za każde 5 pkt sumy mocy [Oddech] i licznika [Oddech]: moc końcowa +1 (maks. 3)  
[Przed atakiem] Bez efektów [Thunderer], [Wyższy Thunderer] odzyskuje połowę zasobów E.G.O i Poczytalności zużytych na tę umiejętność (z zaokrągleniem w dół. Działa też, gdy przy użyciu umiejętności przebudzenia nastąpi korozja)  
[Przed atakiem] Jeśli ma efekt [Thunderer]: waga ataku +1, obrażenia +25%  
[Przed atakiem] Jeśli ma efekt [Wyższy Thunderer]: waga ataku +2, obrażenia +45%  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 2: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech])% (maks. 20%)  
Moneta 2: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +(moc [Oddech] + licznik [Oddech])% (maks. 40%)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3

#### Erozja: Wolę Być Sobą

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          2 |         +3 |      3 |           +5 |    5 |
|          4 | Pycha  | Penetrate |          4 |         +4 |      3 |           +5 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Zyskuje: [Oddech] 2, [Oddech] (licznik +2)  
[Przed atakiem] Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer]: moc monety +1  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Obrażenia od Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Obrażenia od Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech] / 2)% (maks. 20%)  
Moneta 3: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +((moc [Oddech] + licznik [Oddech]) / 2)% (maks. 40%)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Obrażenia od Pychy równe 25% zadanych obrażeń (maks. 25)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Zyskuje: [Oddech] 3, [Oddech] (licznik +3)  
[Przed atakiem] Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer]: waga ataku +1, moc bazowa +1, moc monety +1  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Obrażenia od Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Obrażenia od Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech] / 2)% (maks. 30%)  
Moneta 3: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +((moc [Oddech] + licznik [Oddech]) / 2)% (maks. 60%)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Obrażenia od Pychy równe 25% zadanych obrażeń (maks. 25)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Zyskuje: [Oddech] 4, [Oddech] (licznik +4)  
[Przed atakiem] Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer]: waga ataku +2, moc bazowa +2, moc monety +2  
[Po ataku] Zyskuje: [Thunderer] 5  
- Jeśli ma efekt [Thunderer] lub [Wyższy Thunderer], zużywa całość i zyskuje: [Wyższy Thunderer] 5  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Obrażenia od Pychy równe 10% zadanych obrażeń (maks. 10)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Obrażenia od Pychy równe 15% zadanych obrażeń (maks. 15)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Jeśli ma efekt [Thunderer]: obrażenia krytyczne +(moc [Oddech])% (maks. 30%)  
Moneta 3: Jeśli ma efekt [Wyższy Thunderer]: obrażenia krytyczne +(moc [Oddech] + licznik [Oddech])% (maks. 60%)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2, [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Obrażenia od Pychy równe 25% zadanych obrażeń (maks. 25)

#### Pasywka: Pisać wiersze i upijać się winem

Na koniec tury zyskuje 1 zasób E.G.O tego z typów zużywanych przez E.G.O Wolę Być Sobą Hong Lu (Lenistwo, Przygnębienie, Pycha), którego ma najmniej  
  
Obrażenia +1% za każdy utracony lub zużyty w tej walce punkt efektów [Thunderer], [Wyższy Thunderer] (maks. 15%)

### Odrzucenie
ZAYIN · Mieszkaniec Metropolaris · Season 8: Punctum

*E.G.O: Hong Lu*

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

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: [Ładunek] (licznik +1)  
[Przed atakiem] Zużywa do 6 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 5 (maks. 5 osób, w dół)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 3:* [Przy użyciu] Siła starcia rośnie o moc efektu [Ładunek] na sobie (maks. 2)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +3)  
[Przed atakiem] Zużywa do 8 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 5 (maks. 6 osób, w dół)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Fotoelektryczność] 1

*Od ulepszenia 4:* [Przy użyciu] Siła starcia rośnie o moc efektu [Ładunek] na sobie (maks. 3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +5)  
[Przed atakiem] Zużywa do 10 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 5 (maks. 7 osób, w dół)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2

#### Erozja: Odrzucenie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         22 |         −6 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Obrażenia zadawane celom z Tarczą +15%  
[Przed atakiem] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +3)  
[Przed atakiem] Zużywa do 6 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 7 (maks. 5 osób, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy rzucie monetą] Zużywa licznik [Ładunek] (maks. 10); moc końcowa tej monety rośnie o zużytą wartość

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Obrażenia zadawane celom z Tarczą +20%  
[Przed atakiem] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Moc końcowa rośnie o moc efektu [Ładunek] na sobie (maks. 2)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +4)  
[Przed atakiem] Zużywa do 8 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 7 (maks. 6 osób, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy rzucie monetą] Zużywa licznik [Ładunek] (maks. 10); moc końcowa tej monety rośnie o zużytą wartość  
Moneta 2: [Przy trafieniu] Nakłada: [Fotoelektryczność] 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Obrażenia zadawane celom z Tarczą +25%  
[Przed atakiem] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Moc końcowa rośnie o moc efektu [Ładunek] na sobie (maks. 3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +5)  
[Przed atakiem] Zużywa do 10 licznika [Ładunek] i nakłada na siebie i (1 + zużyty licznik [Ładunek] / 2) losowych sojuszników: [Pole Siłowe Ładunku] 7 (maks. 7 osób, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy rzucie monetą] Zużywa licznik [Ładunek] (maks. 10); moc końcowa tej monety rośnie o zużytą wartość  
Moneta 2: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2

#### Pasywka: Miasto, w którym nikt nikogo nie skrzywdzi

Maks. licznik [Ładunek] +5  
  
Obrażenia umiejętności 3 (bez E.G.O) zużywających licznik [Ładunek] lub specjalny [Ładunek] +10%  
  
Na koniec tury, jeśli w tej turze nie było przyjętych ciosów, odzyskuje 4 pkt Poczytalności  
- Jeśli ma co najmniej 2 bazowe umiejętności ataku z monetami ujemnymi, zamiast tego traci 4 pkt Poczytalności (ten efekt nie obniża Poczytalności poniżej -40)

### Miecz Hartowany Łzami
HE · Rycerz Rozpaczy · Walpurgisnacht - X

*E.G.O: Hong Lu*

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

*Od ulepszenia 1:* [Nie można zmienić celu]  
[Biegunowość]  
Obrażenia +20% za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
[Przed atakiem] Obrażenia +1% za każde 20 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Jeśli cel to wróg: waga ataku +2  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Jeśli [Wytarta Duma] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [Wzrost Obrażeń Krytycznych] 1  
  
[Po ataku] Zyskuje: [Miecz Hartowany Łzami] 1  
[Po ataku] Zyskuje: [Wytarta Duma] 100  
  
[Po ataku] Jeśli cel to sojusznik:  
- Jeśli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada: [Wzrost Obrażeń] 2  
- Nakłada: [Oddech] (moc 5)  
- Nakłada na cel: [Oddech] (licznik +3)  
- Nakłada na cel: [Ładunek] (licznik +6)  
- Nakłada Tarczę równą 20% własnych maks. HP  
- Nakłada: [Opieka Rycerza]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]

*Od ulepszenia 3:* [Nie można zmienić celu]  
[Biegunowość]  
Obrażenia +30% za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
Obrażenia +30% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)  
[Przed atakiem] Obrażenia +1% za każde 20 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Jeśli cel to wróg: waga ataku +2  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Jeśli [Wytarta Duma] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [Wzrost Obrażeń Krytycznych] 1  
  
[Po ataku] Zyskuje: [Miecz Hartowany Łzami] 1  
[Po ataku] Zyskuje: [Wytarta Duma] 100  
  
[Po ataku] Jeśli cel to sojusznik:  
- Jeśli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada: [Wzrost Obrażeń] 2  
- Nakłada: [Oddech] (moc 5)  
- Nakłada na cel: [Oddech] (licznik +3)  
- Nakłada na cel: [Ładunek] (licznik +6)  
- Nakłada Tarczę równą 20% własnych maks. HP  
- Nakłada: [Opieka Rycerza]  
- Ta jednostka i cel odzyskują 15 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Nie można zmienić celu]  
[Biegunowość]  
Obrażenia +50% za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
Obrażenia +50% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)  
[Przed atakiem] Obrażenia +1% za każde 20 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Jeśli cel to wróg: waga ataku +2  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Jeśli [Wytarta Duma] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [Wzrost Obrażeń Krytycznych] 1  
  
[Po ataku] Zyskuje: [Miecz Hartowany Łzami] 1  
[Po ataku] Zyskuje: [Wytarta Duma] 100  
  
[Po ataku] Jeśli cel to sojusznik:  
- Jeśli to [Tożsamość Oddechu] lub [Tożsamość Ładunku], nakłada: [Wzrost Obrażeń] 2  
- Nakłada: [Oddech] (moc 5)  
- Nakłada na cel: [Oddech] (licznik +3)  
- Nakłada na cel: [Ładunek] (licznik +6)  
- Nakłada Tarczę równą 20% własnych maks. HP  
- Nakłada: [Opieka Rycerza]  
- Ta jednostka i cel odzyskują 15 pkt Poczytalności  
- Usuwa z celu 1 losowy, możliwy do usunięcia negatywny efekt  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia krytyczne +30%

#### Erozja: Miecz Hartowany Łzami

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         17 |         −4 |      3 |           +5 |    3 |
|          4 | Pycha  | Penetrate |         17 |         −3 |      3 |           +5 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +2 za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
[Przed atakiem] Obrażenia +1% za każde 10 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)  
  
[Po ataku] Odzyskuje Poczytalność równą ([Miecz Hartowany Łzami] na sobie x 5), a efekt znika  
[Po ataku] Znika z siebie: [Wytarta Duma]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +2 za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
Obrażenia +30% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)  
[Przed atakiem] Obrażenia +1% za każde 10 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)  
  
[Po ataku] Odzyskuje Poczytalność równą ([Miecz Hartowany Łzami] na sobie x 5), a efekt znika  
[Po ataku] Znika z siebie: [Wytarta Duma]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Mocy Przebicia] 1 (1 raz na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Pychy] 1 (1 raz na turę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli [Wytarta Duma] na sobie wynosi 999: moc końcowa +3  
Moc końcowa +3 za każdy punkt efektu [Miecz Hartowany Łzami] na sobie  
Obrażenia +50% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)  
Obrażenia +10% za każdego martwego sojusznika  
[Przed atakiem] Obrażenia +1% za każde 10 punktów efektu [Wytarta Duma] na sobie  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +6)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)  
  
[Po ataku] Odzyskuje Poczytalność równą ([Miecz Hartowany Łzami] na sobie x 5), a efekt znika  
[Po ataku] Znika z siebie: [Wytarta Duma]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Mocy Przebicia] 1 (1 raz na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Podatność na Przebicie] 1  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Pychy] 1 (1 raz na turę)

#### Pasywka: Z otchłani rozpaczy

Własne odporności fizyczne powyżej 1,5 są ustalane na 1,5 (nie dotyczy stanu przełamania)  
W stanie przełamania (także wymuszonego) otrzymywane obrażenia -30%  
  
Jeśli [Wytarta Duma] na sobie wynosi 999, umiejętności E.G.O ‘Miecz Hartowany Łzami’ (przebudzenie, korozja) nie zużywają zasobów E.G.O  
  
Zyskuje [Wytarta Duma] o wartości obrażeń otrzymanych przez sojuszników, wliczając siebie (także obrażeń Tarczy)  
Gdy zginie sojusznik, zyskuje: [Miecz Hartowany Łzami] 1 (1 raz na turę)  
Gdy zginie sojusznik z efektem [Opieka Rycerza], zyskuje: [Miecz Hartowany Łzami] 1 (1 raz na turę)  
  
Za każdych 2 martwych sojuszników: poziom ataku +1, poziom obrony -1 (maks. 5)
