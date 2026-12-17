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

| Karta                      | Podtytuł                       |
| -------------------------- | ------------------------------ |
| Z Lotu Wrony               | Podstawowe E.G.O Yi Sanga      |
| Płomień Czwartej Zapałki   | Wyłączny Sprzęt E.G.O Yi Sanga |
| Kamień Życzeń              | Wyłączny Sprzęt E.G.O Yi Sanga |
| Rozdzieracz Wymiarów       | Wyłączny Sprzęt E.G.O Yi Sanga |
| Ślepy Deszcz               | Wyłączny Sprzęt E.G.O Yi Sanga |
| Minione Dni                | Wyłączny Sprzęt E.G.O Yi Sanga |
| Złowieszcza Kula           | Wyłączny Sprzęt E.G.O Yi Sanga |
| Wielki Trzytysięczny Świat | Wyłączny Sprzęt E.G.O Yi Sanga |
| Uroczysta Żałoba           | Wyłączny Sprzęt E.G.O Yi Sanga |

## Karty

### Z Lotu Wrony
ZAYIN · Standard

*Podstawowe E.G.O Yi Sanga*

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

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 2 Spadku Mocy Ataku  
Moneta 1: [Przy Trafieniu] nakłada na wszystkich sojuszników 1 Pośpiechu następnej tury

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Mocy Ataku  
Moneta 1: [Przy Trafieniu] nakłada na wszystkich sojuszników 3 Pośpiechu następnej tury

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Mocy Ataku  
Moneta 1: [Przy Trafieniu] nakłada na wszystkich sojuszników 3 Pośpiechu następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 2 Spętania następnej tury

#### Wariant inscenizacyjny: Z Lotu Wrony

*Wersja inscenizacyjna z karty „Z Lotu Wrony” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         14 |         +6 |      1 |           −4 |    1 |
|          3 | Lenistwo | Penetrate |         18 |         +6 |      1 |           −4 |    1 |

Moneta 1: [Przy Trafieniu] nakłada 2 [Spadek Mocy Ataku] w tej i następnej turze  
Moneta 1: [Przy Trafieniu] nakłada na wszystkich sojuszników 3 [Pośpiech] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 2 [Spętanie]

#### Pasywka: Milczenie

Po otrzymaniu obrażeń następna tura zyskuje 3 Spętania; zadaje +20% obrażeń, atakując Typem ataku lub Grzechem, na który odporność celu to Zabójcza lub Słaba  
(wywołuje 1 raz na turę)

### Płomień Czwartej Zapałki
TETH · Spalona Dziewczynka · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Palę tylko to, co pragnę spalić.
- **Erozja E.G.O:** Wszystko… obróci się w popiół.

#### Przebudzenie: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         12 |         +8 |      1 |           +2 |    3 |
|          4 | Gniew  | Slash |         12 |         +8 |      1 |           +2 |    5 |
|          5 | Gniew  | Slash |         14 |        +12 |      1 |           +3 |    5 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] nakłada 2 Oparzenia

*Od ulepszenia 3:* Moneta 1: [Trafienie Awersem] nakłada 4 Oparzenia

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Trafienie Awersem] nakłada 6 Oparzeń

*Od ulepszenia 5:* [Przed Atakiem] suma [Oparzenie] wszystkich celów ataku:  
- za każde 6: +1 do Mocy Końcowej (maks. 4)  
- za każde 1: +1% obrażeń (maks. 30%)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Oparzenie]  
Moneta 1: [Trafienie Awersem] nakłada 6 [Oparzenie]

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         24 |        −12 |      1 |           +2 |    3 |
|          4 | Gniew  | Slash |         24 |        −12 |      1 |           +2 |    5 |
|          5 | Gniew  | Slash |         26 |        −12 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 2 Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Trafienie Awersem] nakłada 6 Oparzeń

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] suma [Oparzenie] wszystkich celów ataku:  
- za każde 6: +1 do Mocy Końcowej (maks. 6)  
- za każde 1: +1,5% obrażeń (maks. 45%)  
[Przegrane Starcie] Moc Bazowa -12  
[Koniec Ataku] następna tura zyskuje [Zapłon] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 4 [Oparzenie]  
Moneta 1: [Trafienie bez Pęknięcia] nakłada 6 [Oparzenie]

#### Pasywka: Iskra

Po wygranym Starciu nakłada na cel (Rezonans Absolutny Gniewu/2) Oparzenia (1 raz na Umiejętność)

#### Pasywka: Iskra (wersja rozszerzona)

*Skrót: Zyskuje Moc Starcia Nakłada [Oparzenie] przy spełnionych warunkach*

Przy użyciu Umiejętności Gniewu lub nakładającej Siłę, Licznik [Oparzenie]: przy sumie [Oparzenie] wszystkich celów ataku 6+ +1 do Mocy Starcia  
  
Po wygranym Starciu nakłada na cel główny (Rezonans Gniewu x 2) [Oparzenie] (na Umiejętność maks. 8)

### Kamień Życzeń
TETH · Układanie Pagodek · Standard

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jeśli szukasz pomyślności, proś o nią żarliwie.
- **Erozja E.G.O:** Wypowiedz życzenie… z całego serca…

#### Przebudzenie: Kamień Życzeń

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         18 |         +4 |      1 |           −2 |    1 |
|          3 | Lenistwo | Penetrate |         22 |         +4 |      1 |           −2 |    1 |
|          4 | Lenistwo | Penetrate |         22 |         +4 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Atakuje jednostkę najdalej z tyłu (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Lenistwo  
Moneta 1: [Trafienie Awersem] nakłada 2 Paraliżu

*Od ulepszenia 3:* Atakuje jednostkę najdalej z tyłu (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 2 Wrażliwości na Lenistwo  
Moneta 1: [Trafienie Awersem] Nakłada 3 Paraliżu

#### Erozja: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         20 |        −10 |      1 |           −2 |    3 |
|          3 | Lenistwo | Hit |         24 |        −10 |      1 |           −2 |    3 |
|          4 | Lenistwo | Hit |         29 |        −10 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Lenistwo  
Moneta 1: [Trafienie Awersem] nakłada 2 Paraliżu

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 1 Wrażliwości na Lenistwo  
Moneta 1: [Przy Trafieniu] nakłada 2 Paraliżu  
Moneta 1: [Trafienie Awersem] nakłada 3 Spętania następnej tury

#### Pasywka: Dol hareubang

Co turę zyskuje 3 Ochrony przed Uderzeniem i Ochrony przed Lenistwem

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Standard

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Barwy olśniewają… a droga zda się czynić wszystko, by nikt jej nie zapamiętał.
- **Erozja E.G.O:** W istocie zaułek jest przelotowy.

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         15 |        +18 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |        +18 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Atakuje jednostkę najdalej z tyłu (tylko w zwykłych walkach)  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 50%)  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 7,5)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 75%)

*Od ulepszenia 3:* Atakuje jednostkę najdalej z tyłu (tylko w zwykłych walkach)  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 75%)  
Moneta 1: [Przy Trafieniu] jeżeli zużyto Liczniki [Ładunek], nakłada 3 Szczeliny Wymiarowej  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 10)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 100%)

*Od ulepszenia 4:* Atakuje jednostkę najdalej z tyłu (tylko w zwykłych walkach)  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 75%)  
Moneta 1: [Przy Trafieniu] jeżeli zużyto Liczniki [Ładunek], nakłada 5 Szczeliny Wymiarowej  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 10)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 100%)

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         36 |        −24 |      1 |           +5 |    1 |
|          3 | Pycha  | Penetrate |         42 |        −24 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 50%)  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 7,5)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 75%)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 75%)  
Moneta 1: [Przy Trafieniu] jeżeli zużyto Liczniki [Ładunek], nakłada 3 Szczeliny Wymiarowej  
Moneta 1: [Przy Trafieniu] nakłada 6 Rozerwania  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 10)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 100%)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
  
[Przed Atakiem] zużywa Liczniki [Ładunek], zadając więcej obrażeń (maks. 75%)  
Moneta 1: [Przy Trafieniu] jeżeli zużyto Liczniki [Ładunek], nakłada 5 Szczeliny Wymiarowej  
Moneta 1: [Przy Trafieniu] nakłada 6 Rozerwania  
Moneta 1: [Przy Trafieniu] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 10)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 100%)

#### Pasywka: Błądzący

Na początku tury: jeżeli w poprzedniej turze nie otrzymano obrażeń, +4 do własnych Liczników Ładunku.  
Przy trafieniu atakiem we wroga o wolniejszej Prędkości +1 do Licznika Rozerwania celu (maks. 3 razy na turę).

### Ślepy Deszcz
WAW · Włóczęga Lis · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W ten przenikliwy deszcz… oby tylko parasol nie przeciekał.
- **Erozja E.G.O:** Tak zimno… a krople z wolna coraz grubsze.

#### Przebudzenie: Ślepy Deszcz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         15 |        +10 |      1 |           −1 |    5 |
|          3 | Lenistwo | Penetrate |         17 |        +10 |      1 |           −1 |    5 |
|          4 | Lenistwo | Penetrate |         17 |        +15 |      1 |           −1 |    7 |

*Od ulepszenia 1:* [Przed Atakiem] daje w tej i następnej turze wszystkim sojusznikom 1 Wzrostu Mocy Lenistwa, 1 Wzrostu Obrażeń Lenistwa i 2 Ochrony

*Od ulepszenia 3:* [Przed Atakiem] daje w tej i następnej turze wszystkim sojusznikom 1 Wzrostu Mocy Lenistwa, 2 Wzrosty Obrażeń Lenistwa i 3 Ochrony  
Moneta 1: [Trafienie Awersem] odzyskuje 15 SP

#### Erozja: Ślepy Deszcz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Penetrate |         28 |        −10 |      1 |           +3 |    5 |
|          3 | Lenistwo | Penetrate |         30 |        −10 |      1 |           +3 |    5 |
|          4 | Lenistwo | Penetrate |         35 |        −15 |      1 |           +3 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] w tej i przez następne 2 tury zyskuje 1 Wzrostu Mocy Lenistwa i 1 Wzrostu Obrażeń Lenistwa  
Moneta 1: [Przy Trafieniu] nakłada w tej i następnej turze 1 Wrażliwości na Lenistwo i 1 Wrażliwości na Przebicie

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] w tej i przez następne 2 tury zyskuje 2 Wzrosty Mocy Lenistwa i 2 Wzrosty Obrażeń Lenistwa  
Moneta 1: [Przy Trafieniu] nakłada w tej i następnej turze 2 Wrażliwości na Lenistwo i 2 Wrażliwości na Przebicie

#### Pasywka: Słońce po deszczu

Na początku tury wszyscy sojusznicy odzyskują 3 SP

### Minione Dni
ZAYIN · Portret Pewnego Dnia · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto portret owej osoby. Czy zechcesz… przyjrzeć się z bliska?
- **Erozja E.G.O:** Nieproszony gość ma natychmiast wyjść, nieproszony…!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         15 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Koniec Ataku] losowo nakłada (6 + Rezonansu Przygnębienia) [Zatonięcie] między cele ataku  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 1 [Spętanie] następnej tury

*Od ulepszenia 3:* [Koniec Ataku] losowo nakłada (6 + Rezonansu Przygnębienia) [Zatonięcie] między cele ataku  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 2 [Spętanie] następnej tury

*Od ulepszenia 4:* [Koniec Ataku] losowo nakłada (6 + (Rezonans Przygnębienia x 1,5)) [Zatonięcie] między cele ataku  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 2 [Spętanie] następnej tury

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         22 |         −6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie]. Nakłada 2 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 1 [Spętanie] następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy Rezonansie Przygnębienia 3+ Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie]. Nakłada 2 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 1 [Spętanie] następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy Rezonansie Przygnębienia 3+ Waga Ataku +1  
[Przed Atakiem] przy Rezonansie Przygnębienia 5+ dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie]. Nakłada 2 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 6+ [Zatonięcie], nakłada 2 [Spętanie] następnej tury

#### Pasywka: Rozbite wczoraj

Jeżeli cel ma 6+ Siły [Zatonięcie], +1 do Mocy Starcia  
Jeżeli cel ma 4+ Licznika [Zatonięcie], +1 do Mocy Starcia

### Złowieszcza Kula
HE · Strzelec Złowieszczej Kuli · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Yi Sanga*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Poczuję, jak ciężka lufa spoczywa mi na trzewiach. Niech złowieszcza kula przeszyje ich na wylot…!
- **Erozja E.G.O:** Ani strzępów pamięci, ani potrzeby, by im się przyglądać… Strzelaj, strzelaj bez końca!

#### Przebudzenie: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         18 |         +6 |      2 |           +5 |    7 |

*Od ulepszenia 1:* Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +8% obrażeń za każdy [Naderwane Wspomnienie] (maks. 56%)  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 2 [Oddech] sobie i 2 losowym sojusznikom  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 1 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +2% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 14%)  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 3:* Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +10% obrażeń za każdy [Naderwane Wspomnienie] (maks. 70%)  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 3 [Oddech] sobie i 2 losowym sojusznikom  
Moneta 1: [Przy Zabiciu Sojusznika] +1 zasobu E.G.O Grzechu Umiejętności 1 zabitego sojusznika  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 3 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +5% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 35%)  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 4:* Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to Rezonans Pychy, zamiast tego zyskuje (najwyższy Rezonans x 2) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +15% obrażeń za każdy [Naderwane Wspomnienie] (maks. 105%)  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 3 [Oddech] sobie i 2 losowym sojusznikom  
Moneta 1: [Przy Zabiciu Sojusznika] +1 zasobu E.G.O Grzechów Umiejętności 1 i 2 zabitego sojusznika  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 3 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +9% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 63%)  
Moneta 2: [Trafienie Krytyczne] nakłada 3 [Krwawienie]

#### Erozja: Złowieszcza Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         30 |         −8 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zadaje +2% obrażeń za każdy [Naderwane Wspomnienie] (maks. 14%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +10% obrażeń za każdy [Naderwane Wspomnienie] (maks. 70%)  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +2% obrażeń za każdy własny [Oddech] (maks. 50%)  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 2 [Oddech] sobie i 3 losowym sojusznikom  
Moneta 1: [Przy Zabiciu Sojusznika] następna Moneta zadaje +2% obrażeń za każdy [Naderwane Wspomnienie] (maks. 14%)  
Moneta 1: [Przy Zabiciu Sojusznika] +1 zasobu E.G.O Grzechów Umiejętności 1 i 2 zabitego sojusznika  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 1 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +2% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 14%)  
Moneta 2: [Trafienie Krytyczne] nakłada 3 [Krwawienie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zadaje +3% obrażeń za każdy [Naderwane Wspomnienie] (maks. 21%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +12% obrażeń za każdy [Naderwane Wspomnienie] (maks. 84%)  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +2% obrażeń za każdy własny [Oddech] (maks. 50%)  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 3 [Oddech] sobie i 4 losowym sojusznikom  
Moneta 1: [Przy Zabiciu Sojusznika] następna Moneta zadaje +5% obrażeń za każdy [Naderwane Wspomnienie] (maks. 35%)  
Moneta 1: [Przy Zabiciu Sojusznika] +1 zasobu E.G.O Grzechów Umiejętności 1, 2 i 3 zabitego sojusznika  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 2 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +3% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 21%)  
Moneta 2: [Trafienie Krytyczne] nakłada 4 [Krwawienie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu + 1) [Naderwane Wspomnienie] (maks. 7)  
- jeżeli to Rezonans Pychy, zamiast tego zyskuje (najwyższy Rezonans x 2) [Naderwane Wspomnienie] (maks. 7)  
[Przed Atakiem] zadaje +4% obrażeń za każdy [Naderwane Wspomnienie] (maks. 28%)  
[Przed Atakiem] zyskuje 1 [Oddech] za każdy [Naderwane Wspomnienie] (maks. 7)  
[Koniec Ataku] zużywa wszystkie [Naderwane Wspomnienie]  
Moneta 1: Ta Moneta zadaje obrażenia tylko celowi głównemu.  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +15% obrażeń za każdy [Naderwane Wspomnienie] (maks. 105%)  
Moneta 1: Jeżeli cel główny jest sojusznikiem, zadaje +2% obrażeń za każdy własny [Oddech] (maks. 50%)  
Moneta 1: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 1: [Przy Zabiciu Sojusznika] nakłada 3 [Oddech] sobie i 4 losowym sojusznikom  
Moneta 1: [Przy Zabiciu Sojusznika] następna Moneta zadaje +7% obrażeń za każdy [Naderwane Wspomnienie] (maks. 49%)  
Moneta 1: [Przy Zabiciu Sojusznika] +1 zasobu E.G.O Grzechów Umiejętności 1, 2 i 3 zabitego sojusznika  
Moneta 1: [Nieudane Zabicie Sojusznika] zyskuje 3 [Oddech]  
Moneta 2: Ta Moneta zadaje obrażenia tylko celom pobocznym  
- jeżeli pierwsza Moneta nie zabiła sojusznika, 1 losowy cel poboczny otrzymuje obrażenia  
Moneta 2: +4% obrażeń krytycznych za każdy [Naderwane Wspomnienie] (maks. 28%)  
Moneta 2: [Trafienie Krytyczne] nakłada 5 [Krwawienie]

#### Pasywka: Dalej

Koniec Ataku: jeżeli cel zginął, zyskuje +2 Licznika [Oddech] (maks. 2 razy na turę)

### Wielki Trzytysięczny Świat
WAW · Motyl Splątanych Żywotów [羅生蝶] · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Yi Sanga*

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

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada [Oparzenie] równe ([Zatonięcie] na celu / 3) (maks. 5, zaokrąglone w dół)  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

*Od ulepszenia 3:* [Przed Atakiem] jeżeli suma [Oparzenie] i [Zatonięcie] celu głównego wynosi 15+, +1 do Mocy Monety  
[Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada [Oparzenie] równe ([Zatonięcie] na celu / 3) (maks. 5, zaokrąglone w dół)  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

*Od ulepszenia 4:* [Przed Atakiem] jeżeli cel główny ma 10+ ([Oparzenie] + [Zatonięcie]), +1 do Mocy Monety  
[Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada [Oparzenie] równe ([Zatonięcie] na celu / 3) (maks. 5, zaokrąglone w dół)  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

#### Erozja: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |         12 |         −2 |      4 |           +3 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Przy każdym trafieniu Monety zyskuje 5 [Oparzenie]; przy użyciu ostatniej Monety +1 do Mocy Końcowej (maks. 3, 1 raz na Monetę)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -1 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Początek Monety] zadaje +10% obrażeń za każde 10 ([Oparzenie] + [Zatonięcie]) na wszystkich celach (maks. 40%)  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Przy każdym trafieniu Monety zyskuje 4 [Oparzenie]; przy użyciu ostatniej Monety +1 do Mocy Końcowej (maks. 3, 1 raz na Monetę)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -1 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Początek Monety] zadaje +10% obrażeń za każde 10 ([Oparzenie] + [Zatonięcie]) na wszystkich celach (maks. 50%)  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Przy każdym trafieniu Monety zyskuje 3 [Oparzenie]; przy użyciu ostatniej Monety +1 do Mocy Końcowej (maks. 3, 1 raz na Monetę)  
[Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
- jeżeli to Rezonans Absolutny, dodatkowo zyskuje +(najwyższy Rezonans / 3) Licznika [Oddech] (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -1 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 1 [Rozbity Świat] w tej i następnej turze  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 4 [Oparzenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Początek Monety] zadaje +10% obrażeń za każde 10 ([Oparzenie] + [Zatonięcie]) na wszystkich celach (maks. 60%)  
Moneta 4: [Trafienie bez Pęknięcia] aktykuje [Oparzenie] na celu 1 raz; następnie zmniejsza Licznik [Oparzenie] celu o 1

#### Pasywka: Tkanie nieba

Jeżeli cel posiada [Rozbity Świat], Umiejętności Podstawowego Ataku tej jednostki nakładają +1 więcej Siły [Oparzenie] i Siły [Zatonięcie] (do maks. 8 dodatkowej Siły na turę)  
Za każdego wroga zmarłego od obrażeń [Oparzenie] następnej tury zyskuje 1 Wzrost Obrażeń losowego Typu ataku (maks. 3 na turę; za każdym razem losowo)

### Uroczysta Żałoba
HE · Pogrzeb Martwych Motyli · Walpurgisnacht - IX

*Wyłączny Sprzęt E.G.O Yi Sanga*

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

*Od ulepszenia 1:* [Ostrzał Bez Celowania]  
Przy nakładaniu [Motyl] efektami tej Umiejętności: (szansa na wypadnięcie awersu)% szansy na nałożenie Zmarłego. Jeżeli ta jednostka nie nałożyła Zmarłego, nakłada Żyjącego. (każdy stos [Motyl] liczony osobno)  
  
Jeżeli tej Umiejętności użyło Lobotomy E.G.O::Solemn Lament Yi Sang:  
- [Przed Atakiem] zyskuje losowy zestaw (Rezonansu Przygnębienia + 1) [Żywe i Martwe Motyle] (maks. 7)  
- [Koniec Ataku] [Przeładowanie]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] nakłada 3 losowych [Motyl]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: Zużywa wszystkie posiadane [Żywe i Martwe Motyle]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Żyjącego)  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Zmarłego)  
Moneta 5: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
Przy nakładaniu [Motyl] efektami tej Umiejętności: (szansa na wypadnięcie awersu)% szansy na nałożenie Zmarłego. Jeżeli ta jednostka nie nałożyła Zmarłego, nakłada Żyjącego. (każdy stos [Motyl] liczony osobno)  
  
Jeżeli tej Umiejętności użyło Lobotomy E.G.O::Solemn Lament Yi Sang:  
- [Przed Atakiem] zyskuje losowy zestaw (Rezonansu Przygnębienia + 1) [Żywe i Martwe Motyle] (maks. 7)  
- [Koniec Ataku] [Przeładowanie]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] nakłada 3 losowych [Motyl]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: zużywa wszystkie posiadane [Żywe i Martwe Motyle]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Żyjącego)  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Zmarłego)  
Moneta 5: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Moneta 5: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe sumie wszystkich [Motyl] celu  
Moneta 5: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe ([Żywe i Martwe Motyle] zużyte przez tę Monetę x 2)% końcowych obrażeń tej Monety

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Przy nakładaniu [Motyl] efektami tej Umiejętności: (szansa na wypadnięcie awersu)% szansy na nałożenie Zmarłego. Jeżeli ta jednostka nie nałożyła Zmarłego, nakłada Żyjącego. (każdy stos [Motyl] liczony osobno)  
+1 do Mocy Starcia za każde 4 (sumy [Zatonięcie] i obu [Motyl]) na celu głównym (maks. 4)  
  
Jeżeli tej Umiejętności użyło Lobotomy E.G.O::Solemn Lament Yi Sang:  
- [Przed Atakiem] zyskuje losowy zestaw (Rezonansu Przygnębienia + 1) [Żywe i Martwe Motyle] (maks. 7)  
- [Koniec Ataku] [Przeładowanie]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 2 losowych [Motyl]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] nakłada 3 losowych [Motyl]  
Moneta 4: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 4: [Przy Trafieniu] nakłada w tej i następnej turze 1 [Wrażliwość na Przygnębienie] i 1 [Osłabienie Odporności na Przygnębienie]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: zużywa wszystkie posiadane [Żywe i Martwe Motyle]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 5: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Żyjącego)  
Moneta 5: [Przy Trafieniu] nakłada 2 [Motyl] (Zmarłego)  
Moneta 5: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Moneta 5: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe sumie wszystkich [Motyl] celu  
Moneta 5: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe ([Żywe i Martwe Motyle] zużyte przez tę Monetę x 2)% końcowych obrażeń tej Monety

#### Erozja: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         16 |         −3 |      3 |           +4 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +(najwyższy Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Motyl] (Żyjącego)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Motyl] (Zmarłego)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +(najwyższy Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Motyl] (Żyjącego)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Motyl] (Zmarłego)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] nakłada 5 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe sumie wszystkich [Motyl] celu

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Starcia za każde 4 (sumy [Zatonięcie] i obu [Motyl]) na celu głównym (maks. 4)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Motyl] (Żyjącego)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Motyl] (Zmarłego)  
Moneta 2: [Przy Trafieniu] nakłada w tej i następnej turze 1 [Wrażliwość na Przygnębienie] i 1 [Osłabienie Odporności na Przygnębienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] nakłada 5 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe sumie wszystkich [Motyl] celu  
Moneta 3: [Przy Trafieniu] zadaje obrażenia Przygnębienia równe Siły [Zatonięcie] celu

#### Pasywka: MotylOZwiędłychSkrzydłachPije UbogąRosęZamglonegoOddechu

Jeżeli cel posiada [Motyl], +1 do Mocy Starcia  
  
Przy trafieniu atakiem celu, którego suma [Zatonięcie] i wszystkich [Motyl] wynosi 15+, nakłada 1 [Motyl] (Żyjącego) i 1 [Motyl] (Zmarłego) (1 raz na turę; w walkach skupionych liczone per Część)  
  
[Efekt Stały - Wyłącznie dla Lobotomy E.G.O::Uroczysta Żałoba Yi Sanga]  
  
Przy trafieniu Umiejętności Podstawowe nakładają na cel 2 [Drżenie] (1 raz na Umiejętność)  
  
Ta Tożsamość liczy się jako „Tożsamość nakładająca [Drżenie] i [Zatonięcie]”  
- przez ten efekt Umiejętności Podstawowe tej Tożsamości liczą się jako „Umiejętności nakładające [Drżenie] i [Zatonięcie]”  
  
[Efekt Użycia - Wyłącznie dla Lobotomy E.G.O::Uroczysta Żałoba Yi Sanga]  
  
Maksymalny limit sumy Siły i Licznika własnych [Żywe i Martwe Motyle] +10  
Po [Przeładowanie] odzyskuje 10 SP i odrzuca przez [Odrzut] 1 Umiejętność Podstawowego Ataku najniższej rangi ze wszystkich Slotów Umiejętności tej jednostki (z wyjątkiem „Goodbye Now, a Sorrow in You”) (2 razy na turę)  
Na koniec tury: jeżeli jednostka miała w tej turze wyposażoną Umiejętność Obrony, odzyskuje 10 SP  
Na koniec tury: jeżeli jednostka jest Przełamana, usuwa Przełamanie, po czym wykonuje [Przeładowanie] (1 raz na walkę; nie licząc wymuszonych Przełamań)
