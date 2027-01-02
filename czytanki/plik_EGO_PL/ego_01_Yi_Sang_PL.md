# Limbus Company — Yi Sang: E.G.O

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

| Karta                      | Podtytuł              |
| -------------------------- | --------------------- |
| Z Lotu Wrony               | Bazowe E.G.O: Yi Sang |
| Płomień Czwartej Zapałki   | E.G.O: Yi Sang        |
| Kamień Życzeń              | E.G.O: Yi Sang        |
| Rozdzieracz Wymiarów       | E.G.O: Yi Sang        |
| Ślepy Deszcz               | E.G.O: Yi Sang        |
| Minione Dni                | E.G.O: Yi Sang        |
| Złowieszcza Kula           | E.G.O: Yi Sang        |
| Wielki Trzytysięczny Świat | E.G.O: Yi Sang        |
| Uroczysta Żałoba           | E.G.O: Yi Sang        |

## Karty

### Z Lotu Wrony
ZAYIN · Standard

*Bazowe E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Chwilę sposobności… odroczę…!
- **Aktywacja E.G.O:** Czymże według ciebie jest ideał?
- **Wyzwolenie E.G.O:** Rozbić klatkę,
- **Wyzwolenie E.G.O:** i być wolnym.

#### Przebudzenie: Z Lotu Wrony

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         14 |         +6 |      1 |           −4 |    1 |
|          3 | Lenistwo | Penetrate |         18 |         +6 |      1 |           −4 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Spadek Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Nakłada na wszystkich sojuszników na następną turę: Przyspieszenie 1

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Nakłada na wszystkich sojuszników na następną turę: Przyspieszenie 3

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Nakłada na wszystkich sojuszników na następną turę: Przyspieszenie 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2

#### Wariant inscenizacyjny: Z Lotu Wrony

*Wersja inscenizacyjna z karty „Z Lotu Wrony” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         14 |         +6 |      1 |           −4 |    1 |
|          3 | Lenistwo | Penetrate |         18 |         +6 |      1 |           −4 |    1 |

Moneta 1: [Przy trafieniu] Nakłada na tę i następną turę: [Spadek Mocy Ataku] 2  
Moneta 1: [Przy trafieniu] Nakłada na wszystkich sojuszników na następną turę: [Przyspieszenie] 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 2

#### Pasywka: Milczenie

Po przyjęciu ciosu zyskuje na następną turę: Spętanie 3; przy ataku typem, na który cel ma Słaby punkt lub Podatność, obrażenia +20%  
(1 raz na turę)

### Płomień Czwartej Zapałki
TETH · Spalona Dziewczynka · Season 1: Orientation

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Palę tylko to, co pragnę spalić.
- **Erozja E.G.O:** Wszystko… obróci się w popiół.

#### Przebudzenie: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         12 |         +8 |      1 |           +2 |    3 |
|          4 | Gniew  | Slash |         12 |         +8 |      1 |           +2 |    5 |
|          5 | Gniew  | Slash |         14 |        +12 |      1 |           +3 |    5 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 4

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 6

*Od ulepszenia 5:* [Przed atakiem] Suma efektów [Oparzenie] wszystkich celów ataku  
- za każde 6: moc końcowa +1 (maks. 4)  
- za każdy 1: obrażenia +1% (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Oparzenie] 6

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         24 |        −12 |      1 |           +2 |    3 |
|          4 | Gniew  | Slash |         24 |        −12 |      1 |           +2 |    5 |
|          5 | Gniew  | Slash |         26 |        −12 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 6

*Od ulepszenia 5:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Suma efektów [Oparzenie] wszystkich celów ataku  
- za każde 6: moc końcowa +1 (maks. 6)  
- za każdy 1: obrażenia +1,5% (maks. 45%)  
[Po przegranym starciu] Moc bazowa -12  
[Po ataku] Zyskuje na następną turę: [Płomienny Zryw] (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 6

#### Pasywka: Iskra

Po wygranym starciu nakłada na cel Oparzenie równe (pełny rezonans Gniewu / 2) (1 raz na umiejętność)

#### Pasywka: Iskra (wersja rozszerzona)

*Skrót: Siła starcia rośnie Po spełnieniu warunku nakłada: [Oparzenie]*

Przy użyciu umiejętności typu Gniew lub nakładającej moc bądź licznik efektu [Oparzenie]: jeśli suma efektów [Oparzenie] wszystkich celów ataku wynosi co najmniej 6, siła starcia +1  
  
Po wygranym starciu nakłada na główny cel efekt [Oparzenie] równy (rezonans Gniewu x 2) (na umiejętność maks. 8)

### Kamień Życzeń
TETH · Okrążanie Pagody · Standard

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jeśli szukasz pomyślności, proś o nią żarliwie.
- **Erozja E.G.O:** Wypowiedz życzenie… z całego serca…

#### Przebudzenie: Kamień Życzeń

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         18 |         +4 |      1 |           −2 |    1 |
|          3 | Lenistwo | Penetrate |         22 |         +4 |      1 |           −2 |    1 |
|          4 | Lenistwo | Penetrate |         22 |         +4 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Lenistwo 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 2

*Od ulepszenia 3:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Lenistwo 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

#### Erozja: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         20 |        −10 |      1 |           −2 |    3 |
|          3 | Lenistwo | Hit |         24 |        −10 |      1 |           −2 |    3 |
|          4 | Lenistwo | Hit |         29 |        −10 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Lenistwo 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Lenistwo 1  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 2  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 3

#### Pasywka: Dol Hareubang

Co turę zyskuje po 3: Ochrona przed Uderzeniem, Ochrona przed Lenistwem

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Standard

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Barwy olśniewają… a droga zda się czynić wszystko, by nikt jej nie zapamiętał.
- **Erozja E.G.O:** W istocie zaułek jest przelotowy.

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         15 |        +18 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |        +18 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Atakuje najdalej stojący cel (tylko w zwykłej walce)  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia rosną o zużytą ilość (maks. 50%)  
Moneta 1: [Przy trafieniu] Zadaje dodatkowe obrażenia od Pychy równe (Rozerwanie celu x 7,5)% obrażeń i zużywa licznik Rozerwania: 5 (maks. 75%)

*Od ulepszenia 3:* Atakuje najdalszy cel (tylko w zwykłej walce)  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia +zużyta ilość (maks. 75%)  
Moneta 1: [Przy trafieniu] Jeśli zużyto licznik Ładunku, nakłada: Pęknięcie Wymiaru 3  
Moneta 1: [Przy trafieniu] Dodatkowe obrażenia od Pychy: (Rozerwanie celu x 10)% obrażeń; zużywa licznik Rozerwania: 5 (maks. 100%)

*Od ulepszenia 4:* Atakuje najdalszy cel (tylko w zwykłej walce)  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia +zużyta ilość (maks. 75%)  
Moneta 1: [Przy trafieniu] Jeśli zużyto licznik Ładunku, nakłada: Pęknięcie Wymiaru 5  
Moneta 1: [Przy trafieniu] Zadaje dodatkowe obrażenia od Pychy równe (Rozerwanie celu x 10)% obrażeń i zużywa licznik Rozerwania: 5 (maks. 100%)

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         36 |        −24 |      1 |           +5 |    1 |
|          3 | Pycha  | Penetrate |         42 |        −24 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia rosną o zużytą ilość (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 1: [Przy trafieniu] Zadaje dodatkowe obrażenia od Pychy równe (Rozerwanie celu x 7,5)% obrażeń i zużywa licznik Rozerwania: 5 (maks. 75%)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia + zużyta ilość (maks. 75%)  
Moneta 1: [Przy trafieniu] Jeśli zużyto licznik Ładunku, nakłada: Pęknięcie Wymiaru 3  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 6  
Moneta 1: [Przy trafieniu] Dodatkowe obrażenia od Pychy: (Rozerwanie celu x 10)% obrażeń; zużywa licznik Rozerwania: 5 (maks. 100%)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
  
[Przed atakiem] Zużywa licznik Ładunku; obrażenia + zużyta ilość (maks. 75%)  
Moneta 1: [Przy trafieniu] Jeśli zużyto licznik Ładunku, nakłada: Pęknięcie Wymiaru 5  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 6  
Moneta 1: [Przy trafieniu] Zadaje dodatkowe obrażenia od Pychy równe (Rozerwanie celu x 10)% obrażeń i zużywa licznik Rozerwania: 5 (maks. 100%)

#### Pasywka: Błądzący

Na początku tury, bez obrażeń otrzymanych w poprzedniej turze: licznik Ładunku na sobie +4  
Przy trafieniu wroga wolniejszego od tej jednostki: licznik Rozerwania celu +1 (maks. 3 razy na turę)

### Ślepy Deszcz
WAW · Włóczęga Lis · Season 2: Reminiscence

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W ten przenikliwy deszcz… oby tylko parasol nie przeciekał.
- **Erozja E.G.O:** Tak zimno… a krople z wolna coraz grubsze.

#### Przebudzenie: Ślepy Deszcz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         15 |        +10 |      1 |           −1 |    5 |
|          3 | Lenistwo | Penetrate |         17 |        +10 |      1 |           −1 |    5 |
|          4 | Lenistwo | Penetrate |         17 |        +15 |      1 |           −1 |    7 |

*Od ulepszenia 1:* [Przed atakiem] Nakłada na wszystkich sojuszników na tę i następną turę: Wzrost Mocy Lenistwa 1, Wzrost Obrażeń od Lenistwa 1, Ochrona 2

*Od ulepszenia 3:* [Przed atakiem] Nakłada na wszystkich sojuszników na tę i następną turę: Wzrost Mocy Lenistwa 1, Wzrost Obrażeń od Lenistwa 2, Ochrona 3  
Moneta 1: [Przy trafieniu orłem] Odzyskuje 15 pkt Poczytalności

#### Erozja: Ślepy Deszcz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         28 |        −10 |      1 |           +3 |    5 |
|          3 | Lenistwo | Penetrate |         30 |        −10 |      1 |           +3 |    5 |
|          4 | Lenistwo | Penetrate |         35 |        −15 |      1 |           +3 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] W tej i 2 następnych turach zyskuje: Wzrost Mocy Lenistwa 1, Wzrost Obrażeń od Lenistwa 1  
Moneta 1: [Przy trafieniu] Nakłada na tę i następną turę: Podatność na Lenistwo 1, Podatność na Przebicie 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] W tej i 2 następnych turach zyskuje: Wzrost Mocy Lenistwa 2, Wzrost Obrażeń od Lenistwa 2  
Moneta 1: [Przy trafieniu] Nakłada na tę i następną turę: Podatność na Lenistwo 2, Podatność na Przebicie 2

#### Pasywka: Słońce po Deszczu

Na początku tury wszyscy sojusznicy odzyskują 3 pkt Poczytalności

### Minione Dni
ZAYIN · Portret Pewnego Dnia · Season 4: Clear All Cathy

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto portret owej osoby. Czy zechcesz… przyjrzeć się z bliska?
- **Erozja E.G.O:** Nieproszony gość ma natychmiast wyjść, nieproszony…!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         15 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Po ataku] Rozdziela losowo między cele ataku: [Zatonięcie] 6 + (rezonans Przygnębienia)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 3:* [Po ataku] Rozdziela losowo między cele ataku: [Zatonięcie] 6 + (rezonans Przygnębienia)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 2

*Od ulepszenia 4:* [Po ataku] Rozdziela losowo między cele ataku: [Zatonięcie] 6 + (rezonans Przygnębienia x 1,5)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 2

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         22 |         −6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2. Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy rezonansie Przygnębienia 3 lub wyższym: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2. Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy rezonansie Przygnębienia 3 lub wyższym: waga ataku +1  
[Przed atakiem] Przy rezonansie Przygnębienia 5 lub wyższym: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2. Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 2

#### Pasywka: Rozbite Wczoraj

Jeśli moc efektu [Zatonięcie] celu wynosi co najmniej 6: siła starcia +1  
Jeśli [Zatonięcie] celu ma licznik co najmniej 4: siła starcia +1

### Złowieszcza Kula
HE · Strzelec Złowieszczej Kuli · Season 5: Oblivion

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Poczuję, jak ciężka lufa spoczywa mi na trzewiach. Niech złowieszcza kula przeszyje ich na wylot…!
- **Erozja E.G.O:** Ani strzępów pamięci, ani potrzeby, by im się przyglądać… Strzelaj, strzelaj bez końca!

#### Przebudzenie: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         18 |         +6 |      2 |           +5 |    7 |

*Od ulepszenia 1:* Atakuje najpierw cel z najniższym HP (najpierw sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: obrażenia +8% za każdy punkt efektu [Rozdarte Wspomnienia] (maks. 56%)  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 2 losowych sojuszników: [Oddech] 2  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 1  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +2% (maks. 14%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 2

*Od ulepszenia 3:* Atakuje najpierw cel z najniższym HP (najpierw sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: za 1 pkt efektu [Rozdarte Wspomnienia] obrażenia +10% (maks. 70%)  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 2 losowych sojuszników: [Oddech] 3  
Moneta 1: [Po zabiciu sojusznika] +1 zasób E.G.O typu Umiejętności 1 zabitego sojusznika  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 3  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +5% (maks. 35%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 2

*Od ulepszenia 4:* Atakuje najpierw cel z najniższym HP (najpierw sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
- jeśli to rezonans Pychy, zamiast tego zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans x 2) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: za 1 pkt efektu [Rozdarte Wspomnienia] obrażenia +15% (maks. 105%)  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 2 losowych sojuszników: [Oddech] 3  
Moneta 1: [Po zabiciu sojusznika] +1 zasób E.G.O typów Umiejętności 1 i 2 zabitego sojusznika  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 3  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +9% (maks. 63%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 3

#### Erozja: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         30 |         −8 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (w pierwszej kolejności sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia]: obrażenia +2% (maks. 14%)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: za każdy punkt efektu [Rozdarte Wspomnienia] obrażenia +10% (maks. 70%)  
Moneta 1: Jeśli główny cel to sojusznik: obrażenia +2% za każdy punkt efektu [Oddech] na sobie (maks. 50%)  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 3 losowych sojuszników: [Oddech] 2  
Moneta 1: [Po zabiciu sojusznika] Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia następnej monety +2% (maks. 14%)  
Moneta 1: [Po zabiciu sojusznika] +1 zasób E.G.O typów Umiejętności 1 i 2 zabitego sojusznika  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 1  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +2% (maks. 14%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (najpierw sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia]: obrażenia +3% (maks. 21%)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: za 1 pkt efektu [Rozdarte Wspomnienia] obrażenia +12% (maks. 84%)  
Moneta 1: Jeśli główny cel to sojusznik: obrażenia +2% za 1 pkt efektu [Oddech] na sobie (maks. 50%)  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 3 losowych sojuszników: [Oddech] 3  
Moneta 1: [Po zabiciu sojusznika] Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia następnej monety +5% (maks. 35%)  
Moneta 1: [Po zabiciu sojusznika] +1 zasób E.G.O typów Umiejętności 1, 2 i 3 zabitego sojusznika  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 2  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +3% (maks. 21%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (najpierw sojusznika)  
[Przed atakiem] Zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans + 1) (maks. 7)  
- jeśli to rezonans Pychy, zamiast tego zyskuje efekt [Rozdarte Wspomnienia] o wartości (najwyższy rezonans x 2) (maks. 7)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia]: obrażenia +4% (maks. 28%)  
[Przed atakiem] Za 1 pkt efektu [Rozdarte Wspomnienia] zyskuje: [Oddech] 1 (maks. 7)  
[Po ataku] Zużywa całość efektu [Rozdarte Wspomnienia]  
Moneta 1: Obrażenia tej monety otrzymuje tylko główny cel.  
Moneta 1: Jeśli główny cel to sojusznik: za 1 pkt efektu [Rozdarte Wspomnienia] obrażenia +15% (maks. 105%)  
Moneta 1: Jeśli główny cel to sojusznik: obrażenia +2% za 1 pkt efektu [Oddech] na sobie (maks. 50%)  
Moneta 1: Obrażenia krytyczne +30%  
Moneta 1: [Po zabiciu sojusznika] Nakłada na siebie i 3 losowych sojuszników: [Oddech] 4  
Moneta 1: [Po zabiciu sojusznika] Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia następnej monety +7% (maks. 49%)  
Moneta 1: [Po zabiciu sojusznika] +1 zasób E.G.O typów Umiejętności 1, 2 i 3 zabitego sojusznika  
Moneta 1: [Gdy sojusznik przeżyje] Zyskuje: [Oddech] 3  
Moneta 2: Obrażenia tej monety otrzymują tylko cele poboczne  
- jeśli pierwsza moneta nie zabiła sojusznika, obrażenia otrzymuje 1 losowy cel poboczny  
Moneta 2: Za każdy punkt efektu [Rozdarte Wspomnienia]: obrażenia krytyczne +4% (maks. 28%)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 5

#### Pasywka: Dalej

Po ataku, jeśli cel zginął: [Oddech] (licznik +2) (maks. 2 razy na turę)

### Wielki Trzytysięczny Świat
WAW · Motyl Splątanych Żywotów · Season 7: Kumo no ito · oti on akA

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Rozszczepić teraźniejszość: tysiąc. Rozszczepić przyszłość odbitą w okruchach: dwa tysiące. Zrujnowana przeszłość wreszcie pęknie. I w jednym nieuchronnym mgnieniu, zgarnąwszy wszystko… Wielki Trzytysięczny Świat!
- **Aktywacja E.G.O:** Rozszczepić teraźniejszość: tysiąc.
- **Aktywacja E.G.O:** Rozszczepić przyszłość odbitą w okruchach: dwa tysiące.
- **Aktywacja E.G.O:** Zrujnowana przeszłość wreszcie pęknie.
- **Aktywacja E.G.O:** I w jednym nieuchronnym mgnieniu, zgarnąwszy wszystko… Wielki Trzytysięczny Świat!
- **Erozja E.G.O:** Światy liczne jak pięćset tysięcy miriad nayut asamkhyeya znów nabiorą barw.
- **Erozja E.G.O:** W nich nawiedzę samego siebie, w proch startego wraz z eonami przyszłości.
- **Erozja E.G.O:** Moje dzieje, w pył starte, wreszcie! rozwieją się i… przepadną.

#### Przebudzenie: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |          4 |         +3 |      4 |           +3 |    7 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] w liczbie ([Zatonięcie] celu / 3) (maks. 5, w dół)  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

*Od ulepszenia 3:* [Przed atakiem] Jeśli suma efektów [Oparzenie] i [Zatonięcie] głównego celu wynosi co najmniej 15: moc monety +1  
[Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] w liczbie ([Zatonięcie] celu / 3) (maks. 5, w dół)  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

*Od ulepszenia 4:* [Przed atakiem] Jeśli suma efektów [Oparzenie] i [Zatonięcie] głównego celu wynosi co najmniej 10: moc monety +1  
[Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu całą monetą] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] w liczbie ([Zatonięcie] celu / 3) (maks. 5, w dół)  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

#### Erozja: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |         12 |         −2 |      4 |           +3 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Przy każdym trafieniu monetą zyskuje: [Oparzenie] 5, a przy użyciu ostatniej monety moc końcowa +1 (maks. 3, 1 raz na monetę)  
[Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -1 za każdą zniszczoną monetę (maks. -4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy rzucie monetą] Obrażenia +10% za każde 10 punktów sumy mocy efektów [Oparzenie] i [Zatonięcie] wszystkich celów (maks. 40%)  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Każde trafienie monetą: zyskuje: [Oparzenie] 4, a przy użyciu ostatniej monety moc końcowa +1 (maks. 3, 1 raz na monetę)  
[Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, w dół)  
[Przed atakiem] Moc bazowa -1 za każdą zniszczoną monetę (maks. -4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy rzucie monetą] Obrażenia +10% za każde 10 pkt sumy mocy efektów [Oparzenie] i [Zatonięcie] wszystkich celów (maks. 50%)  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Każde trafienie monetą: zyskuje: [Oparzenie] 3, a przy użyciu ostatniej monety moc końcowa +1 (maks. 3, 1 raz na monetę)  
[Przed atakiem] Zyskuje efekt [Oddech] o wartości najwyższego rezonansu (maks. 7)  
- jeśli to pełny rezonans, dodatkowo [Oddech] (licznik + najwyższy rezonans / 3) (maks. 2, w dół)  
[Przed atakiem] Moc bazowa -1 za każdą zniszczoną monetę (maks. -4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada na tę i następną turę: [Rozbity Świat] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy rzucie monetą] Obrażenia +10% za każde 10 pkt sumy mocy efektów [Oparzenie] i [Zatonięcie] wszystkich celów (maks. 60%)  
Moneta 4: [Przy trafieniu całą monetą] Wywołuje efekt [Oparzenie] (1 raz). [Oparzenie]: licznik -1

#### Pasywka: Tkanie Nieba

Jeśli cel ma efekt [Rozbity Świat], nakładana przez własne bazowe umiejętności ataku moc efektów [Oparzenie], [Zatonięcie] +1 (dodatkowo maks. 8 na turę)  
Za każdego wroga zabitego obrażeniami od efektu [Oparzenie] zyskuje na następną turę: Wzrost Obrażeń losowego typu fizycznego 1 (maks. 3 na turę, losowane przy każdym zyskaniu)

### Uroczysta Żałoba
HE · Pogrzeb Martwych Motyli · Walpurgisnacht - IX

*E.G.O: Yi Sang*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Pierwszy dzwon. Ogłaszam nekrolog. W tej straszliwej kanonadzie motyle cię spopielą! …A potem nie zostanie nic.
- **Aktywacja E.G.O:** Pierwszy dzwon.
- **Aktywacja E.G.O:** Ogłaszam nekrolog.
- **Aktywacja E.G.O:** W tej straszliwej kanonadzie motyle cię spopielą!
- **Aktywacja E.G.O:** …A potem nie zostanie nic.
- **Erozja E.G.O:** Pierwszy dzwon.
- **Erozja E.G.O:** Punkt wewnątrz koła i punkt poza nim stykają się z łukiem,
- **Erozja E.G.O:** Wreszcie!
- **Erozja E.G.O:** Prosta da okręgowi spoczynek.

#### Przebudzenie: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |          6 |         +2 |      5 |           +4 |    3 |
|          4 | Przygnębienie | Penetrate |          6 |         +3 |      5 |           +4 |    3 |

*Od ulepszenia 1:* [Rozproszony Ostrzał]  
Gdy efekt tej umiejętności nakłada losowy [Motyl], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl (osobny rzut na każdego Motyla)  
  
U Yi Sanga z Lobotomy E.G.O::Uroczysta Żałoba:  
- [Przed atakiem] Zyskuje losowo efekt [Żywe i Martwe Motyle] o wartości (rezonans Przygnębienia + 1) (maks. 7)  
- [Po ataku] [Przeładowanie]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada losowo: [Motyl] 3  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: Zużywa całość efektu [Żywe i Martwe Motyle]  
Moneta 5: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 2  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 2  
Moneta 5: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
Gdy efekt tej umiejętności nakłada losowy [Motyl], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl (osobny rzut na każdego Motyla)  
  
U Yi Sanga z Lobotomy E.G.O::Uroczysta Żałoba:  
- [Przed atakiem] Zyskuje losowo efekt [Żywe i Martwe Motyle] o wartości (rezonans Przygnębienia + 1) (maks. 7)  
- [Po ataku] [Przeładowanie]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada losowo: [Motyl] 3  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: Zużywa całość posiadanego efektu [Żywe i Martwe Motyle]  
Moneta 5: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 2  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 2  
Moneta 5: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 5: [Przy trafieniu] Obrażenia od Przygnębienia równe wszystkim efektom [Motyl] celu  
Moneta 5: [Przy trafieniu] Obrażenia od Przygnębienia równe (zużyte tą monetą [Żywe i Martwe Motyle] x 2)% końcowych obrażeń tej monety

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
Gdy efekt tej umiejętności nakłada losowy [Motyl], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl (osobny rzut na każdego Motyla)  
Siła starcia +1 za każde 4 punkty sumy efektu [Zatonięcie] i wszystkich [Motyl] głównego celu (maks. 4)  
  
U Yi Sanga z Lobotomy E.G.O::Uroczysta Żałoba:  
- [Przed atakiem] Zyskuje losowo efekt [Żywe i Martwe Motyle] o wartości (rezonans Przygnębienia + 1) (maks. 7)  
- [Po ataku] [Przeładowanie]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada losowo: [Motyl] 3  
Moneta 4: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 4: [Przy trafieniu] Nakłada na tę i następną turę: [Podatność na Przygnębienie] 1, [Osłabienie Odporności na Przygnębienie] 1  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: Zużywa całość posiadanego efektu [Żywe i Martwe Motyle]  
Moneta 5: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 2  
Moneta 5: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 2  
Moneta 5: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 5: [Przy trafieniu] Obrażenia od Przygnębienia równe wszystkim efektom [Motyl] celu  
Moneta 5: [Przy trafieniu] Obrażenia od Przygnębienia równe (zużyte tą monetą [Żywe i Martwe Motyle] x 2)% końcowych obrażeń tej monety

#### Erozja: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         16 |         −3 |      3 |           +4 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Obrażenia od Przygnębienia równe wszystkim efektom [Motyl] celu

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 4 punkty sumy efektu [Zatonięcie] i wszystkich [Motyl] głównego celu (maks. 4)  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywy Motyl) 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Motyl] (Martwy Motyl) 3  
Moneta 2: [Przy trafieniu] Nakłada na tę i następną turę: [Podatność na Przygnębienie] 1, [Osłabienie Odporności na Przygnębienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Obrażenia od Przygnębienia równe wszystkim efektom [Motyl] celu  
Moneta 3: [Przy trafieniu] Obrażenia od Przygnębienia równe mocy efektu [Zatonięcie] celu

#### Pasywka: MotylOZwiędłychSkrzydłachPije UbogąRosęZamglonegoOddechu

Jeśli cel ma efekt [Motyl]: siła starcia +1  
  
Przy trafieniu celu, u którego suma efektu [Zatonięcie] i wszystkich [Motyl] wynosi co najmniej 15, nakłada: [Motyl] (Żywy Motyl) 1, [Motyl] (Martwy Motyl) 1 (1 raz na turę; w skupionej walce liczone dla części)  
  
[Efekt stały: tylko Lobotomy E.G.O::Uroczysta Żałoba Yi Sang]  
  
Przy trafieniu umiejętnością bazową nakłada na cel: [Drżenie] 2 (1 raz na umiejętność)  
  
Ta Tożsamość liczy się jako nakładająca: [Drżenie], [Zatonięcie]  
- przez ten efekt bazowe umiejętności liczą się jako nakładające: [Drżenie], [Zatonięcie]  
  
[Efekt użycia: tylko Lobotomy E.G.O::Uroczysta Żałoba Yi Sang]  
  
Własna maks. wartość efektu [Żywe i Martwe Motyle] (moc + licznik) +10  
Po efekcie [Przeładowanie] odzyskuje 10 pkt Poczytalności i we wszystkich własnych slotach umiejętności: [Odrzucenie] 1 bazowej umiejętności ataku najniższej rangi, z wyjątkiem ‘Pogrzeb skończony. To cały Yi Sang.’ (2 razy na turę)  
Na koniec tury z założoną umiejętnością obronną odzyskuje 10 pkt Poczytalności  
Jeśli na koniec tury jest w stanie przełamania, wychodzi z przełamania i: [Przeładowanie] (1 raz na walkę; z wyjątkiem wymuszonego przełamania)
