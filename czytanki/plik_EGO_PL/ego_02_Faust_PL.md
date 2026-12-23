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

| Karta                      | Podtytuł            |
| -------------------------- | ------------------- |
| Emiter Wyobrażeń           | Bazowe E.G.O: Faust |
| Wodny Pęcherz              | E.G.O: Faust        |
| Gwóźdź Klątwy              | E.G.O: Faust        |
| Słup Telegraficzny         | E.G.O: Faust        |
| 9:2                        | E.G.O: Faust        |
| Wieczność                  | E.G.O: Faust        |
| Pętla                      | E.G.O: Faust        |
| Ból w Piersi               | E.G.O: Faust        |
| Rozkaz: Stopienie          | E.G.O: Faust        |
| Gwiazda Płomiennego Kwiatu | E.G.O: Faust        |
| Dziura                     | E.G.O: Faust        |

## Karty

### Emiter Wyobrażeń
ZAYIN · Standard

*Bazowe E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Faust zna wszystkie wyniki.

#### Przebudzenie: Emiter Wyobrażeń

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +4 |      1 |           −3 |    3 |
|          3 | Pycha  | Hit |         19 |         +4 |      1 |           −3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 8 pkt Poczytalności

*Od ulepszenia 3:* Moneta 1: [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 10 pkt Poczytalności

*Od ulepszenia 4:* Moneta 1: [Po ataku] 4 sojuszników z najniższą Poczytalnością odzyskuje 12 pkt Poczytalności

#### Pasywka: Znużenie

Gdy wróg zostanie przełamany podczas ataku tej jednostki, 1 sojusznik z najniższą Poczytalnością na następną turę: Skuteczność Odzyskiwania Poczytalności +2 (maks. 3 razy na turę)

### Wodny Pęcherz
HE · Bezgłowa Ryba · Season 1: Orientation

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ta bitwa zakończy się zwycięstwem.
- **Erozja E.G.O:** Choćbym miała zwrócić wszystko…

#### Przebudzenie: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         14 |         +8 |      1 |           −1 |    5 |
|          3 | Przygnębienie | Hit |         16 |         +8 |      1 |           −1 |    5 |

*Od ulepszenia 1:* Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują 10 pkt Poczytalności  
Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują HP równe 10% maks. HP

*Od ulepszenia 3:* Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują 15 pkt Poczytalności  
Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują HP równe 15% maks. HP

*Od ulepszenia 4:* Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują 15 pkt Poczytalności  
Moneta 1: [Po ataku] Wszyscy sojusznicy odzyskują HP równe 15% maks. HP  
Moneta 1: [Po ataku orłem] Wszyscy sojusznicy odzyskują 10 pkt Poczytalności

#### Erozja: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         27 |        −14 |      1 |           −1 |    5 |
|          3 | Przygnębienie | Hit |         29 |        −14 |      1 |           −1 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Zadaje celowi 20 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Zadaje celowi 20 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu reszką] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 2

#### Pasywka: Otulający płyn

Na początku tury nakłada na 1 sojusznika z najniższym HP (wliczając siebie): Ochrona 2

### Gwóźdź Klątwy
TETH · Obolały Miś · Standard

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Aż do najgłębszego… zakątka serca… niech się wbije…
- **Erozja E.G.O:** Chodź tu… przytulę cię mocno…

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         14 |        +10 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         16 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 1

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 3  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Klątwa 3

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 3  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Klątwa 3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Gwoździe 3  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt Klątwy: obrażenia +50%

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         18 |         +4 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         20 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 3  
Moneta 1: [Przy trafieniu] Nakłada: Klątwa 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Przebicie 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Zazdrość 3  
Moneta 1: [Przy trafieniu] Nakłada: Klątwa 3  
Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 3  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt Klątwy: obrażenia +50%

#### Pasywka: Boli!

Obrażenia +10% za każdy negatywny efekt na sobie (maks. 50%)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Standard

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ładunek piorunowy: maksimum.

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         20 |         +6 |      1 |           +2 |    1 |
|          3 | Zazdrość | Penetrate |         22 |         +6 |      1 |           +2 |    1 |
|          4 | Zazdrość | Penetrate |         22 |         +6 |      1 |           +2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3  
Moneta 1: [Przy trafieniu] Licznik Ładunku na sobie +5

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3  
Moneta 1: [Przy trafieniu] Licznik Ładunku na sobie +7  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę na 2 losowych sojuszników: Wzrost Mocy Zazdrości 1, Przyspieszenie 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 3  
Moneta 1: [Po ataku] Licznik Ładunku na sobie +7  
Moneta 1: [Po ataku orłem] Nakłada na następną turę na 2 losowych sojuszników: Wzrost Mocy Zazdrości 1, Przyspieszenie 1; licznik Ładunku na sobie +3

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |        +10 |      1 |           +2 |    1 |
|          3 | Zazdrość | Penetrate |         24 |        +10 |      1 |           +2 |    1 |
|          4 | Zazdrość | Penetrate |         24 |        +10 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Przy trafieniu] Licznik Ładunku na sobie +7

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Przy trafieniu] Licznik Ładunku na sobie +10  
Moneta 1: [Przy trafieniu reszką] Nakłada na następną turę na 2 losowe postacie: Paraliż 2, Spętanie 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Po ataku] Licznik Ładunku na sobie +10  
Moneta 1: [Po ataku reszką] Nakłada na następną turę na 2 losowe postacie: Paraliż 2, Spętanie 2; ich licznik Ładunku +3

#### Pasywka: Adaptacyjne wyładowanie

Jeśli ma efekt [Ładunek]: obrażenia +2% za każdy punkt licznika Ładunku  
Licznik Ładunku zużywany przez efekty umiejętności -2

### 9:2
TETH · Prorok ze Skóry · Season 3: Bon Voyage

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zapis dobiegł końca. Pozostaje jedynie… cię wyzwolić.
- **Erozja E.G.O:** Prawda, prawda jest tuż przede mną… Hihi, hihihi, hihi!!!

#### Przebudzenie: 9:2

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         18 |         +8 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 3:* [Przed atakiem] Przy pełnym rezonansie Żądzy 4 lub wyższym: waga ataku +1  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 4:* [Przed atakiem] Przy pełnym rezonansie Żądzy 4 lub wyższym: waga ataku +1  
Przy pełnym rezonansie Żądzy 6 lub wyższym: dodatkowo waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 5:* Koszt: zasoby E.G.O Obżarstwa -1  
[Przed atakiem] Przy najwyższym rezonansie 4 lub więcej: waga ataku +1  
Przy najwyższym rezonansie 6 lub więcej: dodatkowo waga ataku +1  
  
[Przed atakiem] Obrażenia +5% za 1 sumy mocy efektów [Oparzenie] celów ataku i na sobie (maks. 100%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Spadek Poziomu Obrony] 5  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na: [Spadek Poziomu Obrony] 1 (maks. 5. Moc efektu [Oparzenie] celu nie spadnie przez to poniżej 1  
- jeśli celowi brakuje efektu [Oparzenie], można zamiast niego zamienić nadwyżkę ponad 30 punktów własnego efektu [Oparzenie])

#### Erozja: 9:2

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         28 |        −12 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy pełnym rezonansie Żądzy 4 lub wyższym: waga ataku +1  
Moneta 1: [Przy trafieniu reszką] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy pełnym rezonansie Żądzy 4 lub wyższym: waga ataku +1  
Przy pełnym rezonansie Żądzy 6 lub wyższym: dodatkowo waga ataku +1  
Moneta 1: [Przy trafieniu reszką] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na Spadek Poziomu Obrony 1 (maks. 10)

*Od ulepszenia 5:* [Na oślep]  
Atakuje losowy cel  
Koszt: zasoby E.G.O Obżarstwa -1  
[Przed atakiem] Przy najwyższym rezonansie 4 lub więcej: waga ataku +1  
Przy najwyższym rezonansie 6 lub więcej: dodatkowo waga ataku +1  
  
[Przed atakiem] Obrażenia +6% za 1 sumy mocy efektów [Oparzenie] celów ataku i na sobie (maks. 120%)  
[Po przegranym starciu] Moc bazowa -10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Spadek Poziomu Obrony] 5  
Moneta 1: [Przy trafieniu] Zamienia każde 2 punkty efektu [Oparzenie] celu na: [Spadek Poziomu Obrony] 1 (maks. 5. Moc efektu [Oparzenie] celu nie spadnie przez to poniżej 1  
- jeśli celowi brakuje efektu [Oparzenie], można zamiast niego zamienić nadwyżkę ponad 30 punktów własnego efektu [Oparzenie])

#### Pasywka: Płomienny miecz

Przy trafieniu orłem umiejętnością typu Żądza nakłada na cel: Oparzenie 1 (maks. 6 razy na turę)

#### Pasywka: Płomienny miecz

Gniew lub (typ umiejętności) Żądza: przy trafieniu orłem nakłada na cel: [Oparzenie] 1 (maks. 6 razy na turę)  
- jeśli moc efektu [Oparzenie] celu jest maksymalna, nakłada zamiast tego: [Spadek Poziomu Obrony] 1  
  
Przy użyciu bazowej umiejętności typu Obżarstwo zasoby E.G.O Obżarstwa +1 (1 raz na turę)

### Wieczność
WAW · Kaczka Czasu · Season 4: Clear All Cathy [Czas Zabijania Czasu]

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jak też pan mnie widzi? Czy odpowiedź kryje się w sprężynie czasu?
- **Erozja E.G.O:** Właśnie tak. Bezruch. W zatrzymanym czasie. Na wieki.

#### Przebudzenie: Wieczność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          4 |         +5 |      4 |           +0 |    1 |

*Od ulepszenia 1:* Gdy cel jest wolniejszy od tej jednostki: obrażenia +(różnica szybkości x 2,5)% (maks. 25%)  
[Przed atakiem] Przy najwyższym rezonansie 3 lub wyższym nakłada moc efektu [Drżenie] równą najwyższemu rezonansowi (maks. 5)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5 (licznik +5)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

*Od ulepszenia 3:* Cel wolniejszy od jednostki: obrażenia +(różnica szybkości x 3,5)% (maks. 35%)  
[Przed atakiem] Przy najwyższym rezonansie 3+ nakłada moc efektu [Drżenie] równą maks. rezonansowi (maks. 5)  
- przy pełnym rezonansie Lenistwa jako najwyższym: licznik efektu [Drżenie] równy nałożonej mocy (maks. 5)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5 (licznik +5)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

*Od ulepszenia 4:* Cel wolniejszy od jednostki: obrażenia +(różnica szybkości x 5)% (maks. 50%)  
[Przed atakiem] Przy rezonansie 3+ nakłada moc efektu [Drżenie] równą (najwyższy rezonans x 2) (maks. 10)  
- przy pełnym rezonansie Lenistwa jako najwyższym: licznik efektu [Drżenie] równy nałożonej mocy (maks. 10)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 10 (licznik +10)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

#### Erozja: Wieczność

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         36 |        −12 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Gdy główny cel ataku jest wolniejszy od tej jednostki: obrażenia +(różnica szybkości x 1,5)% (maks. 12%)  
[Przed atakiem] Przy najwyższym rezonansie 3 lub wyższym nakłada moc efektu [Drżenie]: 3  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3 (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Cel ataku wolniejszy od jednostki: obrażenia +(różnica szybkości x 2)% (maks. 16%)  
[Przed atakiem] Przy rezonansie 3+ nakłada moc efektu [Drżenie] równą maks. rezonansowi (maks. 4)  
- [Przed atakiem] Przy pełnym rezonansie Lenistwa jako najwyższym nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3 (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Cel ataku wolniejszy od jednostki: obrażenia +(różnica szybkości x 2,5)% (maks. 20%)  
[Przed atakiem] Przy rezonansie 3+ nakłada moc efektu [Drżenie] równą maks. rezonansowi (maks. 5)  
- [Przed atakiem] Przy pełnym rezonansie Lenistwa jako najwyższym: licznik efektu [Drżenie] równy nałożonej mocy (maks. 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5 (licznik +5)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Wieczność])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] W następnej turze maks. szybkość celu maleje o połowę

#### Pasywka: Upływający czas

Gdy własna umiejętność wywoła u wroga efekt [Wybuch Drżenia], zyskuje na następną turę: [Przyspieszenie] 1 (maks. 4 razy na turę, także umiejętności E.G.O)

### Pętla
TETH · Łowczyni Róż · Season 5: Oblivion

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zgodnie z opowieścią, która została już spisana. Proszę dać się pochwycić, jak nakazuje logika.
- **Erozja E.G.O:** Precz ode mnie…! Jabłko… gdzie schowałeś jabłko?

#### Przebudzenie: Pętla

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |          4 |         +2 |      3 |           +0 |    1 |
|          4 | Obżarstwo | Slash |          4 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 1:* Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 3:* Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 pkt efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
[Przed atakiem] Przy najwyższym rezonansie 4+: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 4:* Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
[Przed atakiem] Przy najwyższym rezonansie 4 lub wyższym: waga ataku +1  
- jeśli to rezonans Obżarstwa: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2

#### Erozja: Pętla

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |          4 |         +3 |      3 |           +0 |    3 |
|          4 | Obżarstwo | Slash |          4 |         +4 |      3 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Pętla] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 pkt efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Pętla] 1  
Moneta 3: [Przy trafieniu] Obrażenia +2% za każdy punkt efektu [Rozerwanie] celu (maks. 30%)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1  
Moc monety +1 za każde 7 punktów efektu [Rozerwanie] celu (maks. 2)  
[Przed atakiem] Zyskuje na następną turę: [Przyspieszenie] 2  
[Po ataku] Jeśli cel został przełamany lub zginął, zyskuje na następną turę: [Wzrost Mocy Obżarstwa] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 4  
Moneta 3: [Przy trafieniu] Nakłada: [Pętla] 2  
Moneta 3: [Przy trafieniu] Obrażenia +2% za każdy punkt efektu [Rozerwanie] celu (maks. 60%)

#### Pasywka: Rozrastająca się pętla

Po ataku, jeśli cel został przełamany lub zginął: [Rozerwanie] 2 losowych wrogów: licznik +1 (1 raz na turę, bez kumulacji; w skupionej walce liczone dla części)

### Ból w Piersi
HE · Śpiwór Minionych Dni · Season 5: Oblivion

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Pamięta pan chwilę, gdy po raz pierwszy mógł pan swobodnie odetchnąć? Dla mnie… to właśnie teraz.
- **Erozja E.G.O:** Proszę wziąć głęboki wdech… Bo będzie to ostatni oddech.

#### Przebudzenie: Ból w Piersi

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          6 |         +5 |      2 |           +2 |    3 |
|          4 | Pycha  | Penetrate |          8 |         +5 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą najwyższemu rezonansowi (maks. 4)  
- przy rezonansie Pychy 3 lub wyższym: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1

*Od ulepszenia 3:* [Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą maks. rezonansowi (maks. 6)  
- przy rezonansie Pychy 3 lub więcej: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +(suma mocy i licznika efektu [Oddech])% (maks. 20%)

*Od ulepszenia 4:* [Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą maks. rezonansowi (maks. 6)  
- przy rezonansie Pychy 3 lub więcej: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +(suma mocy i licznika efektu [Oddech])% (maks. 40%)

#### Erozja: Ból w Piersi

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         20 |         −8 |      2 |           +2 |    3 |
|          4 | Pycha  | Penetrate |         24 |         −8 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli moc własnego efektu [Oddech] wynosi poniżej 20, zyskuje moc efektu [Oddech] do 20 i traci HP równe (zyskana moc efektu [Oddech] x 2)% maks. HP  
- ten efekt nie powoduje przełamania ani śmierci  
[Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą najwyższemu rezonansowi (maks. 4)  
- przy rezonansie Pychy 3 lub wyższym: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1, [Wzrost Obrażeń od Pychy] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli moc własnego efektu [Oddech] wynosi poniżej 20, zyskuje moc efektu [Oddech] do 20 i traci HP równe (zyskana moc efektu [Oddech] x 2)% maks. HP  
- ten efekt nie powoduje przełamania ani śmierci  
[Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą najwyższemu rezonansowi (maks. 6)  
- przy rezonansie Pychy 3 lub wyższym: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1, [Wzrost Obrażeń od Pychy] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +(suma mocy i licznika efektu [Oddech])% (maks. 20%)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli moc własnego efektu [Oddech] wynosi poniżej 20, zyskuje moc efektu [Oddech] do 20 i traci HP równe (zyskana moc efektu [Oddech] x 2)% maks. HP  
- ten efekt nie powoduje przełamania ani śmierci  
[Przed atakiem] Nakłada na wszystkich sojuszników moc efektu [Oddech] równą najwyższemu rezonansowi (maks. 6)  
- przy rezonansie Pychy 3 lub wyższym: [Oddech] obdarowanych: licznik +1; nakłada na nich na następną turę: [Urywany Wydech] 1, [Wzrost Obrażeń od Pychy] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +(suma mocy i licznika efektu [Oddech])% (maks. 40%)

#### Pasywka: Oddech

Na początku następnej tury po użyciu tej umiejętności E.G.O zyskuje: [Nebulizer α] 1 (1 raz na turę)  
- wartość kumuluje się przez całą walkę  
  
Na początku walki efekt [Nebulizer α]: za każde 10 licznika efektu [Oddech] nałożone na sojuszników zyskuje: [Nebulizer α] 1  
  
Na koniec tury sojusznicy w liczbie (najwyższy rezonans), od najniższego obecnego odsetka HP, odzyskują HP równe (wartość efektu [Nebulizer α])% maks. HP (maks. 6)  
- jeśli moc efektu [Oddech] leczonego wynosi co najmniej 20, leczenie aktywuje się dodatkowo 1 raz

### Rozkaz: Stopienie
HE · Kal'tsit · Collaboration - Limited

*E.G.O: Faust*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Daleka podróż. W epoce, która się nie zatrzymuje, szukajcie nadziei i przyszłości. Odpowiedź znajdźcie sami.
- **Erozja E.G.O:** Wykonać rozkaz Meltdown. Idźcie po prochu, ściskając samotność, ku dalekiej, ledwie widocznej przyszłości.

#### Przebudzenie: Rozkaz: Stopienie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         14 |        +13 |      1 |           +2 |    3 |
|          4 | Obżarstwo | Penetrate |         17 |        +13 |      1 |           +2 |    3 |

*Od ulepszenia 1:* Jeśli główny cel ma efekt [Oparzenie] lub [Rozerwanie]: moc końcowa +1  
[Przed atakiem] Obrażenia +1% za każdy punkt sumy mocy i licznika efektu [Rozerwanie] głównego celu (maks. 15%)  
[Po ataku] Zyskuje: [Utwardzona Błona] 4  
[Po ataku] Ta jednostka i 1 sojusznik z najniższym obecnym odsetkiem HP odzyskują HP równe 15% własnych maks. HP  
- jeśli własne HP jest pełne, zamiast tego leczy 2 sojuszników  
[Po ataku] 2 sojuszników z najniższą obecną Poczytalnością (wliczając tę jednostkę) odzyskuje 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 3:* Jeśli główny cel ma efekt [Oparzenie] lub [Rozerwanie]: moc końcowa +2  
[Przed atakiem] Obrażenia +1% za 1 sumy mocy i licznika efektu [Rozerwanie] głównego celu (maks. 15%)  
- jeśli ma efekt [Utwardzona Błona], ten efekt i jego maks. wartość rosną 1,5 raza  
[Po ataku] Zyskuje: [Utwardzona Błona] 7  
[Po ataku] Jednostka i 1 sojusznik z najniższym % HP leczą 20% własnych maks. HP  
- jeśli własne HP jest pełne, zamiast tego leczy 2 sojuszników  
[Po ataku] 2 sojuszników o najniższej Poczytalności (także ta jednostka) odzyskuje 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2

*Od ulepszenia 4:* Jeśli główny cel ma efekt [Oparzenie] lub [Rozerwanie]: moc końcowa +3  
[Przed atakiem] Obrażenia +1% za 1 sumy mocy i licznika efektu [Rozerwanie] głównego celu (maks. 25%)  
- jeśli ma efekt [Utwardzona Błona], ten efekt i jego maks. wartość rosną 2 razy  
[Po ataku] Zyskuje: [Utwardzona Błona] 10  
[Po ataku] Jednostka i 1 sojusznik z najniższym % HP leczą 30% własnych maks. HP  
- jeśli własne HP jest pełne, leczy zamiast tego 2 sojuszników  
[Po ataku] 2 sojuszników o najniższej Poczytalności (także ta jednostka) odzyskuje 15 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3

#### Erozja: Rozkaz: Stopienie

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |          2 |         +3 |      4 |           +4 |    3 |
|          4 | Obżarstwo | Slash |          3 |         +4 |      4 |           +4 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie 4 lub wyższym: waga ataku +1  
[Po ataku] Zyskuje: [Utwardzona Błona] 4  
[Po ataku] Jeśli obrażenia tej umiejętności nikogo nie przełamały ani nie zabiły, otrzymuje obrażenia HP równe 20% maks. HP i zyskuje Tarczę równą tej wartości  
- ten efekt nie powoduje śmierci; na koniec tej tury wartość efektu [Utwardzona Błona] rośnie do maksimum i zyskuje na następną turę: [Wzrost Obrażeń] 2 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma mocy i licznika efektu [Rozerwanie] głównego celu wynosi co najmniej 6: moc bazowa +1  
[Przed atakiem] Przy najwyższym rezonansie 3 lub wyższym: waga ataku +1  
[Po ataku] Zyskuje: [Utwardzona Błona] 7  
[Po ataku] Jeśli obrażenia tej umiejętności nikogo nie przełamały ani nie zabiły, otrzymuje obrażenia HP równe 20% maks. HP i zyskuje Tarczę równą tej wartości  
- ten efekt nie powoduje śmierci; na koniec tej tury wartość efektu [Utwardzona Błona] rośnie do maksimum i zyskuje na następną turę: [Wzrost Obrażeń] 2 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Suma mocy i licznika efektu [Rozerwanie] głównego celu: za każde 6 moc bazowa +1 (maks. 2)  
[Przed atakiem] Waga ataku +1 za każde 3 punkty najwyższego rezonansu (maks. 2)  
[Po ataku] Zyskuje: [Utwardzona Błona] 10  
[Po ataku] Jeśli obrażenia tej umiejętności nikogo nie przełamały ani nie zabiły, otrzymuje obrażenia HP równe 20% maks. HP i zyskuje Tarczę równą (wartość x 2)  
- ten efekt nie powoduje śmierci; na koniec tej tury wartość efektu [Utwardzona Błona] rośnie do maksimum i zyskuje na następną turę: [Wzrost Obrażeń] 2 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy rzucie monetą] Jeśli obrażenia tej umiejętności nikogo nie przełamały ani nie zabiły: obrażenia +30%  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 3

#### Pasywka: Lekarz

Na początku tury ta jednostka i 1 sojusznik z najniższym obecnym odsetkiem HP odzyskują HP równe (wartość efektu [Utwardzona Błona])% własnych maks. HP  
- jeśli własne HP jest pełne, zamiast tego leczy 2 innych sojuszników z najniższym obecnym odsetkiem HP  
- jeśli HP leczonego wynosi 25% lub mniej albo jest w stanie przełamania, leczenie z tego efektu rośnie 1,5 raza  
  
Jeśli na koniec tury ostatnią umiejętnością E.G.O użytą przez Faust w tej walce był Rozkaz: Stopienie, spadek efektu [Utwardzona Błona] na koniec tury wynosi 1  
- działa od razu od tury, w której użyto umiejętności E.G.O

### Gwiazda Płomiennego Kwiatu
HE · Ćma Płomiennego Kwiatu · Season 7: Kumo no ito · oti on akA [Okresowe Badania LCB]

*E.G.O: Faust*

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

*Od ulepszenia 1:* [Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Po ataku tą monetą] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, nakłada na wszystkie cele ataku: [Żarzące się Zgliszcza] 1 (1 raz na turę; w skupionej walce: części)

*Od ulepszenia 3:* [Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (rezonans Gniewu / 2) (maks. 3, w dół)  
Moneta 2: [Po ataku tą monetą] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, nakłada na wszystkie cele ataku: [Żarzące się Zgliszcza] 1 (1 raz na turę; w skupionej walce: części)

*Od ulepszenia 4:* [Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (rezonans Gniewu / 2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +(rezonans Gniewu / 3)) (maks. 2, w dół)  
Moneta 2: [Po ataku tą monetą] Jeśli [Oparzenie] na sobie wynosi co najmniej 15, nakłada na wszystkie cele ataku: [Żarzące się Zgliszcza] 1 (1 raz na turę; w skupionej walce: części)

#### Erozja: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         15 |         −4 |      3 |           +3 |    5 |
|          3 | Gniew  | Hit |         17 |         −4 |      3 |           +3 |    5 |
|          4 | Gniew  | Hit |         17 |         −3 |      3 |           +3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 25, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 2 (1 raz na turę)  
[Po ataku] Jeśli utracone HP to co najmniej 50%, odzyskuje 5 pkt Poczytalności za każde 10 efektu [Oparzenie] na sobie (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Po ataku tą monetą] Rozdziela losowo między cele ataku: [Żarzące się Zgliszcza] 3 (1 raz na turę; pomija cele z maksymalną wartością; w skupionej walce liczy się część)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 25, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 2 (1 raz na turę)  
[Po ataku] Jeśli utracone HP to co najmniej 50%, odzyskuje 5 pkt Poczytalności za każde 10 efektu [Oparzenie] na sobie (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (rezonans Gniewu / 2) (maks. 3, w dół)  
Moneta 3: [Po ataku tą monetą] Rozdziela losowo między cele ataku: [Żarzące się Zgliszcza] 3 (1 raz na turę; pomija cele z maksymalną wartością; w skupionej walce liczy się część)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Moc końcowa +1 za każde 10 sumy mocy efektu [Oparzenie] wszystkich celów i na sobie (maks. 2)  
[Po ataku] Zyskuje: [Oparzenie] 10, [Oparzenie] (licznik +1)  
[Po ataku] Jeśli [Oparzenie] na sobie wynosi co najmniej 25, zyskuje na następną turę: [Wzrost Obrażeń od Gniewu] 2 (1 raz na turę)  
[Po ataku] Jeśli utracone HP to co najmniej 50%, odzyskuje 5 pkt Poczytalności za każde 10 efektu [Oparzenie] na sobie (maks. 15)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +(rezonans Gniewu / 3)) (maks. 2, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (rezonans Gniewu / 2) (maks. 3, w dół)  
Moneta 3: [Po ataku tą monetą] Rozdziela losowo między cele ataku: [Żarzące się Zgliszcza] 6 (1 raz na turę; pomija cele z maksymalną wartością; w skupionej walce liczy się część)

#### Pasywka: Nieugaszone iskry

Ten efekt działa od razu po zakończeniu umiejętności E.G.O  
  
Za każde 10 efektu [Oparzenie] na sobie moc efektu [Oparzenie] nakładana wrogom efektami podstawowych umiejętności ataku i monet +1 (maks. 2, bez specjalnego Oparzenia)  
  
Po użyciu umiejętności ‘Pełne zestrojenie z G.P.K. [Degradująca Korozja]’ po zakończeniu tego ataku nie ginie, lecz odzyskuje 40% maks. HP i zyskuje na następną turę: [Wzrost Obrażeń od Uderzenia] 2, [Wzrost Obrażeń od Gniewu] 1. (1 raz na walkę)

### Dziura
WAW · Przedziurawiony Człowiek · Season 8: Punctum

*E.G.O: Faust*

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

*Od ulepszenia 1:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce koszt Poczytalności maleje o 5, a wymagane zasoby E.G.O maleją o: Przygnębienie 2, Pycha 2, Zazdrość 2  
Jeśli [Popielaty Nabój] wynosi co najmniej 1, aktywuje się jako ‘Załatać (boucher un trou)’  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Popielaty Nabój] 5  
[Po ataku] Zyskuje: [Oddech] (moc 5)  
[Po ataku] Zyskuje: [Oddech] (licznik +3)  
[Po ataku] Zyskuje: [Ładunek] (licznik +5)  
[Po ataku] Zyskuje: [Czarne Skrzydło] 4

*Od ulepszenia 3:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce koszt Poczytalności maleje o 5, a wymagane zasoby E.G.O maleją o: Przygnębienie 2, Pycha 2, Zazdrość 2  
Jeśli [Popielaty Nabój] wynosi co najmniej 1, aktywuje się jako ‘Załatać (boucher un trou)’  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Popielaty Nabój] 5  
[Po ataku] Zyskuje: [Oddech] (moc 5)  
[Po ataku] Zyskuje: [Oddech] (licznik +3)  
[Po ataku] Zyskuje: [Ładunek] (licznik +5)  
[Po ataku] Zyskuje: [Czarne Skrzydło] 4

*Od ulepszenia 4:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce koszt Poczytalności maleje o 5, a wymagane zasoby E.G.O maleją o: Przygnębienie 2, Pycha 2, Zazdrość 2  
Jeśli [Popielaty Nabój] wynosi co najmniej 1, aktywuje się jako ‘Załatać (boucher un trou)’  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Popielaty Nabój] 5  
[Po ataku] Zyskuje: [Oddech] (moc 5)  
[Po ataku] Zyskuje: [Oddech] (licznik +3)  
[Po ataku] Zyskuje: [Ładunek] (licznik +5)  
[Po ataku] Zyskuje: [Czarne Skrzydło] 4

#### Wymiana umiejętności: Załatać (boucher un trou)

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |          4 |         +1 |      1 |           +3 |    7 |
|          3 | Pycha  | Penetrate |          5 |         +1 |      1 |           +3 |    7 |
|          4 | Pycha  | Penetrate |          5 |         +2 |      1 |           +3 |    7 |

*Od ulepszenia 1:* Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 5)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
[Przed atakiem] Zużywa cały efekt [Popielaty Nabój] i stosuje poniższe  
- Za każdy zużyty punkt zyskuje: [Oddech] (moc 2, licznik +1), [Ładunek] (licznik +2)  
- Za każdy zużyty punkt obrażenia +8%  
Jeśli ta umiejętność zużyła 5 efektu [Popielaty Nabój], odzyskuje 5 pkt Poczytalności  
[Po ataku] Zyskuje: [Popielaty Nabój] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyty efekt [Popielaty Nabój] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 3:* Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Obrażenia +5% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 7)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
[Przed atakiem] Jeśli jest 1 cel ataku, obrażenia +50% (w skupionej walce liczy się Korpus)  
[Przed atakiem] Zużywa cały efekt [Popielaty Nabój] i stosuje poniższe  
- Za każdy zużyty punkt zyskuje: [Oddech] (moc 2, licznik +1), [Ładunek] (licznik +2)  
- Za każdy zużyty punkt obrażenia +8%  
Jeśli ta umiejętność zużyła 5 efektu [Popielaty Nabój], odzyskuje 5 pkt Poczytalności  
[Po ataku] Zyskuje: [Popielaty Nabój] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyty efekt [Popielaty Nabój] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 4:* Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Obrażenia +10% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 10)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
[Przed atakiem] Jeśli jest 1 cel ataku, obrażenia +100% (w skupionej walce liczy się Korpus)  
[Przed atakiem] Zużywa cały efekt [Popielaty Nabój] i stosuje poniższe  
- Za każdy zużyty punkt zyskuje: [Oddech] (moc 2, licznik +1), [Ładunek] (licznik +2)  
- Za każdy zużyty punkt obrażenia +8%  
[Po ataku] Nakłada na (2 + najwyższy rezonans) sojuszników: [Oddech] (moc 5, licznik 2) (maks. 7 osób)  
Jeśli ta umiejętność zużyła 5 efektu [Popielaty Nabój], odzyskuje 5 pkt Poczytalności  
[Po ataku] Zyskuje: [Popielaty Nabój] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyty efekt [Popielaty Nabój] - 1) razy (maks. 4 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1

#### Erozja: Dziura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         16 |         −4 |      3 |           +3 |    7 |
|          3 | Pycha  | Penetrate |         16 |         −3 |      3 |           +3 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 5)  
  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3), [Ładunek] (licznik +5)  
[Przed atakiem] Zużywa do 15 nadwyżki licznika efektu [Ładunek] ponad 10: obrażenia +(zużyta wartość x 2)%  
[Przed atakiem] Jeśli [Popielaty Nabój] na sobie ma maksymalną wartość, zużywa cały ten efekt i na następną turę działa na wszystkich sojuszników:  
- Nakłada: [Wzrost Poziomu Ataku] 1  
- Nakłada: [Wzrost Obrażeń] 1 (1 raz na turę)  
- Nakłada: [Wzrost Obrażeń Krytycznych] 1 (1 raz na turę)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
[Po ataku] Zyskuje: [Popielaty Nabój] 1, [Czarne Skrzydło] 2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Niezniszczalna Moneta]

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 7)  
  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3), [Ładunek] (licznik +5)  
[Przed atakiem] Zużywa do 15 nadwyżki licznika efektu [Ładunek] ponad 10: obrażenia +(zużyta wartość x 3)%  
[Przed atakiem] Jeśli [Popielaty Nabój] na sobie ma maksymalną wartość, zużywa cały ten efekt i na następną turę działa na wszystkich sojuszników:  
- Nakłada: [Wzrost Poziomu Ataku] 1  
- Nakłada: [Wzrost Obrażeń] 1 (1 raz na turę)  
- Nakłada: [Wzrost Obrażeń Krytycznych] 1 (1 raz na turę)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
[Po ataku] Zyskuje: [Popielaty Nabój] 1, [Czarne Skrzydło] 2  
[Po ataku] Nakłada na (2 + najwyższy rezonans) losowych sojuszników: [Oddech] (moc 5, licznik 2) (maks. 7 osób)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 4 sumy mocy [Oddech] i licznika [Ładunek] na sobie (maks. 10)  
  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3), [Ładunek] (licznik +5)  
[Przed atakiem] Zużywa do 15 nadwyżki licznika efektu [Ładunek] ponad 10: obrażenia +(zużyta wartość x 5)%  
[Przed atakiem] Jeśli [Popielaty Nabój] na sobie ma maksymalną wartość, zużywa cały ten efekt i na następną turę działa na wszystkich sojuszników:  
- Nakłada: [Wzrost Poziomu Ataku] 1  
- Nakłada: [Wzrost Obrażeń] 1 (1 raz na turę)  
- Nakłada: [Wzrost Obrażeń Krytycznych] 1 (1 raz na turę)  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
[Po ataku] Zyskuje: [Popielaty Nabój] 1, [Czarne Skrzydło] 2  
[Po ataku] Nakłada na (2 + najwyższy rezonans) losowych sojuszników: [Oddech] (moc 5, licznik 2), [Czarne Skrzydło] 2 (maks. 7 osób)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Niezniszczalna Moneta]

#### Pasywka: Le Trou de Vidange

Jeśli [Popielaty Nabój] na sobie wynosi 5, użycie umiejętności E.G.O ‘Dziura’ (przebudzenie, korozja) nie zużywa zasobów E.G.O  
  
Na początku tury zyskuje: [Popielaty Nabój] 1, [Czarne Skrzydło] 1  
  
Gdy sojusznik zabije wroga, ta postać odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [Wzrost Mocy Ataku] 1 (1 raz na turę)  
  
Maks. licznik efektu [Ładunek] +5  
  
Gdy zyskiwany licznik efektu [Ładunek] przekracza maksimum, za nadwyżkę zyskuje losowo moc lub licznik efektu [Oddech] (można tak zamienić maks. 6 na turę)

*Dziura nie powstaje od przebicia, lecz z braku. Pragnie, by ją wypełniono, a zamiast tego sama wylewa się na zewnątrz.*
