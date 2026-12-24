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

| Karta                    | Podtytuł             |
| ------------------------ | -------------------- |
| To, co Rzucone           | Bazowe E.G.O: Rodion |
| Płomień Czwartej Zapałki | E.G.O: Rodion        |
| Lodowa Goleń             | E.G.O: Rodion        |
| Wrząca Korozja           | E.G.O: Rodion        |
| Egzekucja                | E.G.O: Rodion        |
| Krwawe Pożądanie         | E.G.O: Rodion        |
| Gwóźdź Klątwy            | E.G.O: Rodion        |
| Wyznaczony Sąd           | E.G.O: Rodion        |
| W Łunę Zachodu           | E.G.O: Rodion        |
| Lustrzany Dotyk          | E.G.O: Rodion        |

## Karty

### To, co Rzucone
ZAYIN · Standard

*Bazowe E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie mogłam wszystkiego cofnąć…

#### Przebudzenie: To, co Rzucone

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         10 |        +13 |      1 |           +0 |    1 |
|          3 | Pycha  | Slash |         15 |        +13 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +10%  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2

*Od ulepszenia 3:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 4

*Od ulepszenia 4:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 4  
Moneta 1: [Przy trafieniu] W następnej turze Skuteczność Odzyskiwania Poczytalności +2  
Moneta 1: [Przy trafieniu] W następnej turze Skuteczność Utraty Poczytalności -2

#### Pasywka: Zerwanie

Skuteczność Odzyskiwania Poczytalności +1, Skuteczność Utraty Poczytalności -1

### Płomień Czwartej Zapałki
HE · Spalona Dziewczynka · Season 1: Orientation

*E.G.O: Rodion*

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

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Podatność na Gniew 3

*Od ulepszenia 5:* Obrażenia +(5 x najwyższy rezonans)% (maks. 30%)  
[Po ataku] Zyskuje na następną turę: [Wzrost Mocy Gniewu] 1, [Wzrost Obrażeń od Gniewu] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Podatność na Gniew] 3

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         28 |        −18 |      1 |           +3 |    3 |
|          3 | Gniew  | Slash |         33 |        −18 |      1 |           +3 |    3 |
|          4 | Gniew  | Slash |         33 |        −18 |      1 |           +3 |    5 |
|          5 | Gniew  | Slash |         38 |        −18 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Podatność na Gniew 3

*Od ulepszenia 5:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +(5 x najwyższy rezonans)% (maks. 30%)  
[Po przegranym starciu] Moc bazowa -18  
[Po ataku] Zyskuje na następną turę: [Wzrost Mocy Gniewu] 2, [Wzrost Obrażeń od Gniewu] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 10  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Podatność na Gniew] 3

#### Pasywka: Iskra Płomienia

Po zabiciu wroga z efektem [Oparzenie] odzyskuje HP równe (pełny rezonans Gniewu)% maks. HP

#### Pasywka: Iskra Płomienia (wersja rozszerzona)

*Skrót: Nakłada: [Podatność na Gniew] Po spełnieniu warunku odzyskuje część HP*

Pełny rezonans Gniewu na starcie walki: po wygranym starciu główny cel: [Podatność na Gniew] 1 (1 raz na turę)  
  
Po zabiciu wroga z efektem [Oparzenie] odzyskuje HP równe (rezonans Gniewu)% maks. HP (maks. 12%)

### Lodowa Goleń
TETH · Baba Jaga · Season 1: Orientation

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W końcu nie można ciągle marznąć.
- **Erozja E.G.O:** Jak zamarzniesz… to już nic nie boli.

#### Przebudzenie: Lodowa Goleń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         13 |        +15 |      1 |           +1 |    3 |
|          3 | Przygnębienie | Hit |         15 |        +15 |      1 |           +1 |    3 |

*Od ulepszenia 1:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +10%  
Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie (licznik +2)

*Od ulepszenia 3:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie (licznik +3)

*Od ulepszenia 4:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
[Przy trafieniu] Nakłada: Zatonięcie (licznik +5)

#### Erozja: Lodowa Goleń

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         17 |         +6 |      1 |           +1 |    1 |
|          3 | Przygnębienie | Hit |         21 |         +6 |      1 |           +1 |    1 |
|          4 | Przygnębienie | Hit |         21 |         +6 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z największym HP  
Jeśli HP celu wynosi co najmniej 50%: obrażenia +10%  
Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie (licznik +4)

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z największym HP  
Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie (licznik +6)

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z największym HP  
Jeśli HP celu wynosi co najmniej 50%: obrażenia +30%  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 10  
[Przy trafieniu] Nakłada: Zatonięcie (licznik +8)

#### Pasywka: Chłód

Po trafieniu wroga, którego [Zatonięcie] wynosi co najmniej 5, nakłada na następną turę: Spętanie 1, Spadek Mocy Ataku 1  
(maks. 3 na wroga)

### Wrząca Korozja
TETH · Wędrowna Perła · Season 3: Bon Voyage

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mocno się klei… nie ma szans, żebyś uniknął!
- **Erozja E.G.O:** Hmm… Fe, niedobre. Szkoda nawet robić z tego perłę!

#### Przebudzenie: Wrząca Korozja

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |         20 |         +5 |      1 |           +1 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 2

*Od ulepszenia 3:* [Przed atakiem] HP głównego celu od 50% maks. HP: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 3 (licznik +5)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia

*Od ulepszenia 4:* [Przed atakiem] HP głównego celu od 50% maks. HP: waga ataku +1, od 75% maks. HP: dodatkowo +1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 3 (licznik +7)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

#### Erozja: Wrząca Korozja

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         27 |        −10 |      1 |           +1 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] HP głównego celu od 50% maks. HP: waga ataku +1  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 3  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] HP głównego celu od 50% maks. HP: waga ataku +1, od 75% maks. HP: dodatkowo +1  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 5  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

#### Pasywka: Lepki Brud

Przy trafieniu orłem umiejętnością typu Przebicie nakłada: Spętanie 1 (maks. 2 razy na turę)

### Egzekucja
HE · Pomocnik Niebiańskiego Egzekutora · Standard

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zgodnie z zapisem… egzekucja zostanie wykonana.
- **Erozja E.G.O:** Tak, jak On zapisał, wszystko zostanie wykonane.

#### Przebudzenie: Egzekucja

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    1 |
|          3 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    2 |
|          4 | Lenistwo | Slash |         26 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Podatność na Lenistwo 1  
Moneta 1: [Po ataku] 2 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe 15% maks. HP tej jednostki

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Podatność na Lenistwo 1  
Moneta 1: [Po ataku] 2 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe 25% maks. HP tej jednostki  
Moneta 1: [Po ataku orłem] Jeśli cel został przełamany lub zginął, uleczone postacie zyskują Tarczę równą 10% maks. HP tej jednostki

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada na następną turę: Podatność na Lenistwo 1  
Moneta 1: [Po ataku] 2 sojuszników z najniższym procentem HP (bez tej jednostki) odzyskuje HP równe 30% maks. HP tej jednostki  
Moneta 1: [Po ataku orłem] Jeśli cel został przełamany lub zginął, uleczone postacie zyskują Tarczę równą 15% maks. HP tej jednostki

#### Erozja: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         34 |        −12 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 15 pkt obrażeń Poczytalności

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +1  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 20 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu reszką] Jeśli cel został przełamany lub zginął, odzyskuje 5 pkt Poczytalności

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +2  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 20 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Jeśli cel został przełamany lub zginął, odzyskuje 7 pkt Poczytalności

#### Pasywka: Wyrok z Niebios

Za każdym razem, gdy wróg wpada w przełamanie, 1 sojusznik z najniższym procentem HP odzyskuje HP równe 4% swoich maks. HP (1 raz na turę)

### Krwawe Pożądanie
WAW · Czerwone Trzewiki · Walpurgisnacht - III

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tylko ja mogę tańczyć ten piękny taniec… więc gdy utnę ci kostki…!
- **Erozja E.G.O:** Ahaha! Naostrzyć to… dla jeszcze bardziej upojnej czerwieni krwi…!

#### Przebudzenie: Krwawe Pożądanie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         21 |        +12 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Za każde 2 punkty efektu [Krwawienie] celu: moc monety +1 (maks. 6)  
[Na początku walki] U głównego celu tej umiejętności licznik efektu [Krwawienie] nie maleje w tej turze.  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Żądzy równe mocy efektu [Krwawienie] celu.  
- Przy rezonansie Żądzy 4 lub wyższym liczone x1,2  
(uwzględniana moc efektu [Krwawienie] nie może przekroczyć 99)  
Moneta 1: [Po zabiciu wroga] Jeśli obrażenia tej umiejętności lub efektu monety przekroczą pozostałe HP wroga, nadwyżkę rozdziela jako stałe obrażenia między wszystkich wrogów.  
(w skupionej walce liczone według HP Korpusu)

*Od ulepszenia 3:* Za każde 2 punkty efektu [Krwawienie] celu: moc monety +1 (maks. 9)  
[Na początku walki] U głównego celu tej umiejętności licznik efektu [Krwawienie] nie maleje w tej turze.  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Żądzy równe (moc efektu [Krwawienie] celu x 1,2).  
- Przy rezonansie Żądzy 4 lub wyższym liczone x1,5.  
- Przy najwyższym pełnym rezonansie Żądzy co najmniej 4 liczone x1,8.  
(uwzględniana moc efektu [Krwawienie] nie może przekroczyć 99)  
Moneta 1: [Po zabiciu wroga] Jeśli obrażenia tej umiejętności lub efektu monety przekroczą pozostałe HP wroga, nadwyżkę rozdziela jako stałe obrażenia między wszystkich wrogów.  
(w skupionej walce liczone według HP Korpusu)

*Od ulepszenia 4:* Moc monety +1 za każde 2 pkt efektu [Krwawienie] celu (maks. 13)  
[Na początku walki] [Krwawienie] głównego celu tej umiejętności nie traci licznika w tej turze.  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Przy trafieniu] Zadaje obrażenia typu Żądza równe (moc [Krwawienie] celu x 1,5).  
- Przy rezonansie Żądzy 4 lub wyższym: x1,8.  
- Przy najwyższym pełnym rezonansie Żądzy 4 lub wyższym: x2.  
(Do obliczeń liczy się najwyżej 99 mocy efektu [Krwawienie].)  
Moneta 1: [Po zabiciu wroga] Jeśli obrażenia tej umiejętności lub efektu monety przekroczą pozostałe HP wroga, nadwyżkę rozdziela jako stałe obrażenia między wszystkich wrogów.  
(w skupionej walce liczone według HP Korpusu)

#### Erozja: Krwawe Pożądanie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         30 |        −11 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (wartość: 2 + rezonans Żądzy)  
(maks. nakładane [Krwawienie] z rezonansu: 4)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (wartość: 3 + rezonans Żądzy)  
(maks. z rezonansu: 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (wartość: 4 + rezonans Żądzy)  
(maks. z rezonansu: 6)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)

#### Pasywka: Obsesja

Umiejętność skrajnie z lewej na panelu umiejętności nakłada podwójną moc efektu [Krwawienie] (1 raz na turę)

### Gwóźdź Klątwy
HE · Obolały Miś · Season 5: Oblivion

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, Teddy~ Powtarzaj za mną! Ta-dam!
- **Erozja E.G.O:** No, Rodia. Teraz sama zadasz ból. Hu, hu, ta-dam!

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          6 |         +8 |      2 |           −3 |    3 |
|          4 | Zazdrość | Slash |          8 |         +8 |      2 |           −3 |    3 |

*Od ulepszenia 1:* [Po ataku] Ta jednostka i 2 sojuszników z najniższym procentem HP odzyskują HP równe 12,5% maks. HP tej jednostki  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Gwoździe] 2

*Od ulepszenia 3:* [Po ataku] Ta jednostka i 2 sojuszników z najniższym procentem HP odzyskują HP równe 12,5% maks. HP tej jednostki  
- Leczenie +2,5% maks. HP za każde 2 rodzaje negatywnych efektów leczonego (maks. 7,5%)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Gwoździe] 2

*Od ulepszenia 4:* [Po ataku] Ta jednostka i 2 sojuszników z najniższym % HP odzyskują HP równe 15% maks. HP tej jednostki  
- Leczenie +2,5% maks. HP za każdy 1 negatywny efekt leczonego (maks. 10%)  
- Przy rezonansie Zazdrości 4+ (z nią): +1 leczony  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 3  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Gwoździe] 3

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         24 |         −6 |      2 |           +0 |    3 |
|          4 | Zazdrość | Slash |         28 |         −6 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] 3 innych sojuszników z najniższym procentem HP odzyskuje HP równe 15% maks. HP tej jednostki  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 2: [Przy trafieniu reszką] Nakłada: [Gwoździe] 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] 3 innych sojuszników z najniższym procentem HP odzyskuje HP równe 15% maks. HP tej jednostki  
- Za każde 2 rodzaje negatywnych efektów leczonego nakłada do następnej tury: [Wzrost Poziomu Ataku] 1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 2: [Przy trafieniu reszką] Nakłada: [Gwoździe] 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] 3 innych sojuszników z najniższym % HP odzyskuje HP równe 20% maks. HP tej jednostki  
- Za każdy 1 negatywny efekt leczonego nakłada do następnej tury: [Wzrost Poziomu Ataku] 1 (maks. 3)  
- Przy rezonansie Zazdrości 4+ (z nią): +1 leczony  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 3  
Moneta 2: [Przy trafieniu reszką] Nakłada: [Gwoździe] 3

#### Pasywka: Żelazny Kołek w Sercu

Gdy bazową umiejętnością ataku nakłada na wroga [Krwawienie] lub specjalne Krwawienie, nakłada: [Spadek Poziomu Obrony] 1 (1 raz na turę)  
- Jeśli ten wróg ma efekt [Krwawienie] lub specjalne Krwawienie, nakłada dodatkowo: [Krwawienie] 2 (1 raz na turę)  
  
Gdy sojusznik (także ta jednostka) otrzyma bezpośrednie obrażenia HP od umiejętności wroga, nakłada na tego wroga: [Klątwa] 1 (2 razy na turę)

### Wyznaczony Sąd
WAW · Płonąca Księżna · Season 5: Oblivion

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Powiesić ich i spalić. Aż nie zostanie choćby okruch kości.
- **Erozja E.G.O:** Ty? A może… ty? Ciekawe, kto spłonie z większą klasą?

#### Przebudzenie: Wyznaczony Sąd

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |          8 |         +8 |      2 |           +3 |    4 |

*Od ulepszenia 1:* [Po ataku] Sojusznicy z najniższym procentem HP w liczbie (1 + najwyższy rezonans) odzyskują 15% maks. HP (maks. 3)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 6  
Moneta 1: [Przy trafieniu] Główny cel: nakłada na następną turę: [Rozżarzona Klatka] (1 + (rezonans Gniewu / 3)) (maks. 2, w dół)

*Od ulepszenia 3:* [Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 3, w dół)  
[Po ataku] Sojusznicy z najniższym procentem HP w liczbie (1 + najwyższy rezonans) odzyskują 18% maks. HP (maks. 3)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 8  
Moneta 1: [Przy trafieniu] Główny cel: nakłada na następną turę: [Rozżarzona Klatka] (1 + (rezonans Gniewu / 3)) (maks. 3, w dół)

*Od ulepszenia 4:* [Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Po ataku] Sojusznicy z najniższym procentem HP w liczbie (1 + najwyższy rezonans) odzyskują 20% maks. HP (maks. 3)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 8  
Moneta 1: [Przy trafieniu] Główny cel: nakłada na następną turę: [Rozżarzona Klatka] (1 + (rezonans Gniewu / 3)) (maks. 3, w dół)

#### Erozja: Wyznaczony Sąd

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |          8 |         +8 |      2 |           +5 |    4 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 6  
Moneta 1: [Przy trafieniu całą monetą] Główny cel: nakłada: [Rozżarzona Klatka] (1 + rezonans Gniewu) (maks. 3)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia zadawane głównemu celowi +1% za każdy punkt mocy efektu [Oparzenie] tego celu (maks. 50%)  
Moneta 2: [Po zabiciu wroga] Nakłada: [Wzrost Mocy Gniewu] 1, [Wzrost Obrażeń od Gniewu] 1 na (1 + najwyższy rezonans) sojuszników z najniższym procentem HP (maks. 4, 1 raz na umiejętność)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 8  
Moneta 1: [Przy trafieniu całą monetą] Główny cel: nakłada: [Rozżarzona Klatka] (1 + rezonans Gniewu) (maks. 4)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia zadawane głównemu celowi +1% za każdy punkt mocy efektu [Oparzenie] tego celu (maks. 50%)  
Moneta 2: [Po zabiciu wroga] Nakłada: [Wzrost Mocy Gniewu] 1, [Wzrost Obrażeń od Gniewu] 1 na (1 + najwyższy rezonans) sojuszników z najniższym procentem HP (maks. 5, 1 raz na umiejętność)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 10  
Moneta 1: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu całą monetą] Główny cel: nakłada: [Rozżarzona Klatka] (1 + rezonans Gniewu) (maks. 5)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia zadawane głównemu celowi +2% za 1 moc [Oparzenie] celu (maks. 100%)  
Moneta 2: [Po zabiciu wroga] Nakłada: [Wzrost Mocy Gniewu] 1, [Wzrost Obrażeń od Gniewu] 1 na (1 + najwyższy rezonans) sojuszników z najniższym procentem HP (maks. 6, 1 raz na umiejętność)

#### Pasywka: Ognista Zabawa

Gdy zginie cel z licznikiem [Oparzenie] co najmniej 10, rozdziela ten licznik między wszystkich wrogów, a ta jednostka odzyskuje 8 pkt Poczytalności (w skupionej walce między wszystkie części; maks. 3 na cel, 2 razy na turę)  
- Przy maks. Poczytalności zamiast tego 1 sojusznik z najniższą Poczytalnością odzyskuje 5 pkt

### W Łunę Zachodu
ZAYIN · Wędrowiec o Zachodzie Słońca · Season 7: Kumo no ito · oti on akA [Nocne Zamiatanie]

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wiem, ciężko było tu dotrzeć, co? Odpocznij chwilkę. Sam widok cię rozgrzeje.
- **Erozja E.G.O:** Wyglądasz na zabieganego… Mówię, odpocznij chwilę, no? Patrz, te maluchy tak się rwą, żeby iść z tobą, że aż nie mogą usiedzieć.

#### Przebudzenie: W Łunę Zachodu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         15 |         +7 |      1 |           −1 |    3 |
|          3 | Żądza  | Hit |         16 |         +7 |      1 |           −1 |    3 |
|          4 | Żądza  | Hit |         16 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje 5% maks. HP (min. 1) i zyskuje: [Szkarłatna Ćma] 2  
- Liczba leczonych +(rezonans Żądzy - 1) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2

*Od ulepszenia 3:* [Przy użyciu] Siła starcia +1 za każde 6 pkt sumy efektów [Oparzenie] i [Krwawienie] wszystkich celów (maks. 2)  
[Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje 8% maks. HP (min. 1) i zyskuje: [Szkarłatna Ćma] 2  
- Liczba leczonych +(rezonans Żądzy - 1) (maks. 2)  
- Leczony z umiejętnością typu Żądza odzyskuje 3 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3

*Od ulepszenia 4:* [Przy użyciu] Siła starcia +1 za każde 6 pkt sumy efektów [Oparzenie] i [Krwawienie] wszystkich celów (maks. 2)  
[Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje 10% maks. HP (min. 1) i zyskuje: [Szkarłatna Ćma] 2  
- Liczba leczonych +(rezonans Żądzy - 1) (maks. 2)  
- Leczony z umiejętnością typu Żądza odzyskuje 6 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Gniew] 1, [Podatność na Żądzę] 1

#### Erozja: W Łunę Zachodu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         22 |         −6 |      2 |           +0 |    3 |
|          3 | Żądza  | Hit |         24 |         −6 |      2 |           +0 |    3 |
|          4 | Żądza  | Hit |         24 |         −5 |      2 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Obrażenia +5% za każde 4 pkt sumy efektów [Oparzenie] i [Krwawienie] wszystkich celów (maks. 15%)  
[Przed atakiem] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)  
[Po ataku] 3 razy nakłada na losowego sojusznika: [Szkarłatna Ćma] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Gniew] 1 (1 raz na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Żądzę] 1 (1 raz na turę)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Obrażenia +5% za każde 4 pkt sumy efektów [Oparzenie] i [Krwawienie] wszystkich celów (maks. 15%)  
- Przy pełnym rezonansie Gniewu lub Żądzy obrażenia dodatkowo +10%  
[Przed atakiem] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)  
[Po ataku] 4 razy nakłada na losowego sojusznika: [Szkarłatna Ćma] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Gniew] 1 (1 raz na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Żądzę] 1 (1 raz na turę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Obrażenia +10% (maks. 30%) za każde 4 pkt sumy [Oparzenie] i [Krwawienie] wszystkich celów  
- Przy pełnym rezonansie Gniewu lub Żądzy jeszcze +20%  
[Przed atakiem] Za każdą zniszczoną monetę moc bazowa -5 (maks. -10)  
[Po ataku] 5 razy nakłada na losowego sojusznika: [Szkarłatna Ćma] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 1: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Gniew] 1 (1 raz na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Po ataku tą monetą] Nakłada na trafiony cel na następną turę: [Podatność na Żądzę] 1 (1 raz na turę)

#### Pasywka: Czym Ćma Różni się od Motyla

Jeśli bazowa umiejętność ataku skrajnie z lewej na panelu  
jest typu Gniew lub Żądza, to po ataku zadaje 1 losowemu wrogowi obrażenia tego typu grzechu  
równe 30% obrażeń zadanych nią głównemu celowi  
(maks. 30; w skupionej walce liczy się część)  
  
Po zadaniu maksimum zyskuje na następną turę Wzrost Obrażeń od tego grzechu 1, a efekt ten nie działa przez 2 tury

### Lustrzany Dotyk
TETH · Zabłąkane Serce · Season 8: Punctum

*E.G.O: Rodion*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zbiorę wszystkie serca, które od ciebie odeszły i zabłądziły, przytulę je… i zabiorę w moją pustą ułudę.
- **Erozja E.G.O:** Muszę złapać… chwycić w dłonie… cokolwiek, zanim zupełnie opustoszeję!

#### Przebudzenie: Lustrzany Dotyk

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         11 |         +4 |      3 |           +2 |    3 |

*Od ulepszenia 1:* Siła starcia +1 za każde 6 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] głównego celu (maks. 2)  
[Przed atakiem] Zyskuje: [Oddech] (2 + najwyższy rezonans) (maks. 8)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +2)  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* Siła starcia +1 za każde 6 pkt mocy [Oddech] na sobie i [Drżenie] głównego celu (maks. 3)  
[Przed atakiem] Zyskuje: [Oddech] (3 + najwyższy rezonans) (maks. 8)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Siła starcia +1 za każde 6 pkt mocy [Oddech] na sobie i [Drżenie] głównego celu (maks. 4)  
[Przed atakiem] Zyskuje: [Oddech] (4 + najwyższy rezonans) (maks. 8)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +4)  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Erozja: Lustrzany Dotyk

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         23 |         −4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 6 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] głównego celu (maks. 2)  
[Przed atakiem] Zyskuje: [Oddech] (2 + najwyższy rezonans) (maks. 10)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +2)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Jeśli [Oddech] na sobie ma licznik co najmniej 10: zużywa [Oddech] (licznik 4), obrażenia krytyczne zadawane głównemu celowi +20%  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 3  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 6 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] głównego celu (maks. 3)  
[Przed atakiem] Zyskuje: [Oddech] (3 + najwyższy rezonans) (maks. 10)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +3)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Przy liczniku [Oddech] 10+: zużywa [Oddech] (licznik 4), obrażenia krytyczne zadawane głównemu celowi +30%  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 3  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 6 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] głównego celu (maks. 4)  
[Przed atakiem] Zyskuje: [Oddech] (4 + najwyższy rezonans) (maks. 10)  
[Przed atakiem] Zyskuje: [Oddech] (licznik +4)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -12)  
[Przed atakiem] Przy liczniku [Oddech] 10+: zużywa [Oddech] (licznik 4), obrażenia krytyczne zadawane głównemu celowi +40%  
[Po ataku] Rozdziela po 1 między losowych wrogów z celów ataku: [Pęknięcie Zmysłów] (1 + najwyższy rezonans) (maks. 5)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 4: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Spadek Poziomu Ataku] 3  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Pasywka: Rozszczepiony Dotyk

Przy zyskaniu mocy lub licznika efektu [Oddech]: [Oddech]: licznik +1 (2 razy na turę)  
  
Jeśli ta jednostka to [Tożsamość Oddechu] lub [Tożsamość Drżenia], obrażenia umiejętności bazowych z bazową wagą ataku 1 lub z efektem [Rozproszony Ostrzał] +10%  
  
Jeśli po ataku cel jest przełamany lub martwy, 1/3 mocy [Drżenie] celu rozdziela na następną turę między innych losowych wrogów (w górę; w skupionej walce liczy się część)  
- Nie kumuluje się z E.G.O Giftem Synestezja lustrzanego dotyku
