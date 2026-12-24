# Limbus Company — Gregor: E.G.O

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

| Karta                  | Podtytuł             |
| ---------------------- | -------------------- |
| Pewnego dnia, nagle    | Bazowe E.G.O: Gregor |
| Mydlenie Oczu          | E.G.O: Gregor        |
| Latarnia               | E.G.O: Gregor        |
| AEDD                   | E.G.O: Gregor        |
| Ogród Cierni           | E.G.O: Gregor        |
| Minione Dni            | E.G.O: Gregor        |
| Uroczysta Żałoba       | E.G.O: Gregor        |
| Świąteczny Koszmar     | E.G.O: Gregor        |
| Nieolśniewająca Chwała | E.G.O: Gregor        |
| Zameldowanie           | E.G.O: Gregor        |

## Karty

### Pewnego dnia, nagle
ZAYIN · Standard

*Bazowe E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Moja ręka… zmieniła się.

#### Przebudzenie: Pewnego dnia, nagle

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         12 |        +12 |      1 |           −1 |    1 |
|          3 | Lenistwo | Hit |         14 |        +14 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 3

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 6

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 10

#### Pasywka: Niekontrolowana przemiana

Jeśli na początku tury HP jest poniżej 25%, odzyskuje 15 pkt HP i zyskuje: Ochrona 2.  
Gdy ten efekt zadziała, 1 losowy inny sojusznik i 1 losowy wróg: Skuteczność Utraty Poczytalności +2

### Mydlenie Oczu
ZAYIN · Złote Jabłko · Season 1: Orientation

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ej. Pewny jesteś, że wytrzymasz?
- **Erozja E.G.O:** Razem… będziemy gnić.

#### Przebudzenie: Mydlenie Oczu

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |         15 |         +5 |      1 |           −2 |    3 |
|          3 | Obżarstwo | Hit |         18 |         +5 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 4  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 4

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 6  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 4

#### Erozja: Mydlenie Oczu

| Ulepszenie | Grzech    | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Hit |         25 |        −14 |      1 |           −2 |    3 |
|          3 | Obżarstwo | Hit |         28 |        −14 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 4  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 4  
Moneta 1: [Przy trafieniu] Nakłada: Czerwie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 4  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 4  
Moneta 1: [Przy trafieniu] Nakłada: Czerwie 6

#### Pasywka: Czerwie

Przy trafieniu atakiem nakłada: Czerwie 5 z szansą (pełny rezonans Obżarstwa x 8)%

### Latarnia
TETH · Wróżkowa Latarnia · Standard

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przeczytać ci bajkę?
- **Erozja E.G.O:** Już wszyscy… dali się omamić.

#### Przebudzenie: Latarnia

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         14 |         +8 |      1 |           −3 |    1 |
|          3 | Obżarstwo | Penetrate |         16 |         +8 |      1 |           −3 |    1 |
|          4 | Obżarstwo | Penetrate |         16 |         +8 |      1 |           −3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Odzyskuje HP równe 40% zadanych obrażeń

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Odzyskuje HP równe 60% zadanych obrażeń

#### Erozja: Latarnia

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         17 |         +4 |      1 |           −3 |    3 |
|          3 | Obżarstwo | Penetrate |         19 |         +4 |      1 |           −3 |    3 |
|          4 | Obżarstwo | Penetrate |         19 |         +4 |      1 |           −3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najwyższym HP  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 20% zadanych obrażeń  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najwyższym HP  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 5

#### Pasywka: Wchłanianie składników odżywczych

Po zabiciu wroga z efektem Rozerwanie odzyskuje HP równe (pełny rezonans Obżarstwa)% maks. HP

### AEDD
HE · Skolopendra Porażająca · Season 2: Reminiscence

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, spróbuj wytrzymać… Usmaży cię akurat na śmierć.
- **Erozja E.G.O:** Uhuhuhu… Ty jesteś nowym obiektem doświadczalnym?

#### Przebudzenie: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         20 |         +5 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         22 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: Ładunek (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 5

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: Ładunek (licznik +7)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 10

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: Ładunek (licznik +10)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 15

#### Erozja: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         24 |         +7 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         24 |         +7 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje najpierw losowy cel z efektem Ładunek  
[Przed atakiem] Zyskuje: Ładunek (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 5. Ładunek celu: licznik +5

*Od ulepszenia 3:* [Na oślep]  
Atakuje najpierw losowy cel z efektem Ładunek  
[Przed atakiem] Zyskuje: Ładunek (licznik +7)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 10. Ładunek celu: licznik +5

*Od ulepszenia 4:* [Na oślep]  
Atakuje najpierw losowy cel z efektem Ładunek  
[Przed atakiem] Zyskuje: Ładunek (licznik +10)  
Moneta 1: [Przy trafieniu] Nakłada: Wyładowanie Prądu 15. Ładunek celu: licznik +7

#### Pasywka: Wyładowanie przemienne

Przy trafieniu orłem zużywa: Ładunek (licznik 2); 1 sojusznik z najniższym licznikiem Ładunku spośród mających ten efekt: licznik Ładunku +1

### Ogród Cierni
WAW · Znak Róż · Season 3: Bon Voyage

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Prezentu nie przyniosłem… Masz! Niech będzie to!
- **Erozja E.G.O:** Nie dotykaj! …Nie próbuj rozplątywać tych pnączy. Tak… to jest pomoc.

#### Przebudzenie: Ogród Cierni

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         20 |        +10 |      1 |           +0 |    4 |

*Od ulepszenia 1:* [Przed atakiem] Przy najwyższym rezonansie co najmniej 3: waga ataku +1  
[Przy użyciu] Nakłada na 1 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1  
Moneta 1: [Po ataku] 1 sojusznik z najniższym procentem HP odzyskuje HP równe 15% maks. HP  
- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)

*Od ulepszenia 3:* [Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)  
[Przy użyciu] Nakłada na 2 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1  
- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Wzrost Mocy tego typu 1  
Moneta 1: [Po ataku] 2 sojuszników z najniższym procentem HP odzyskuje HP równe 18% maks. HP  
- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)

*Od ulepszenia 4:* [Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 3)  
[Przy użyciu] Nakłada na 4 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1  
- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Wzrost Mocy tego typu 1  
- Przy pełnym rezonansie tego typu 6 lub wyższym nakłada te same efekty także na następną turę  
Moneta 1: [Po ataku] 4 sojuszników z najniższym procentem HP odzyskuje HP równe 22% maks. HP  
- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)

#### Erozja: Ogród Cierni

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         30 |        −10 |      1 |           +0 |    4 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie co najmniej 3: waga ataku +1  
Moneta 1: [Przy trafieniu] Nakłada: [Spadek Obrażeń] 1. Nakłada na następną turę: [Spętanie] 2.  
Moneta 1: [Przy trafieniu] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Spadek Obrażeń] 1. Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1  
- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Spadek Mocy tego typu 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Spadek Obrażeń] 1. Nakłada na następną turę: [Spętanie] 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1  
- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1  
- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Spadek Mocy tego typu 1  
- Przy pełnym rezonansie tego typu 6 lub wyższym nakłada te same efekty także na następną turę

#### Pasywka: Korona z róż

Na początku tury nakłada na 1 losowego wroga: moc Rozerwania 2. (W skupionej walce: na wszystkie części)  
Jeśli uruchomiono pełny rezonans, na początku walki nakłada na wszystkich wrogów: moc Rozerwania 2.

### Minione Dni
TETH · Portret Pewnego Dnia · Season 4: Clear All Cathy

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oprowadzę cię… po rezydencji…
- **Erozja E.G.O:** Lokaje… gdzie są kamerdynerzy? Ty przecież wiesz… prowadź natychmiast!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         20 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Po ataku] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują 10 pkt Poczytalności  
- Jeśli cel przeżył, zużywa: [Zatonięcie] celu (licznik 5); leczeni odzyskują dodatkowo Poczytalność równą mocy [Zatonięcie] celu (maks. 20)  
- Jeśli cel zginął, nakłada na 2 losowych wrogów: [Zatonięcie] 3 (w skupionej walce: na losowe części)

*Od ulepszenia 3:* [Po ataku] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują 12 pkt Poczytalności  
- Jeśli cel przeżył, zużywa: [Zatonięcie] celu (licznik 5); leczeni odzyskują dodatkowo Poczytalność równą mocy [Zatonięcie] celu (maks. 20)  
- Jeśli cel zginął, nakłada na 2 losowych wrogów: [Zatonięcie] 3, [Klątwa] 1 (w skupionej walce: na losowe części)

*Od ulepszenia 4:* [Po ataku] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują 15 pkt Poczytalności  
- Jeśli cel przeżył, zużywa: [Zatonięcie] celu (licznik 3); leczeni odzyskują dodatkowo Poczytalność równą mocy [Zatonięcie] celu (maks. 20)  
- Jeśli cel zginął, nakłada na 3 losowych wrogów: [Zatonięcie] 3, [Klątwa] 1 (w skupionej walce: na losowe części)

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         27 |         −8 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Przygnębienie] 2. Przy rezonansie Przygnębienia 3 lub wyższym dodatkowo 1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Przygnębienie] 2. Dodatkowo 1 za każde 3 rezonansu Przygnębienia (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Klątwa]: obrażenia +50%  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Przygnębienie] 2. Dodatkowo 1 za każde 2 rezonansu Przygnębienia (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 3

#### Pasywka: Gdybym mógł cofnąć czas…

Jeśli po własnym ataku cel zginął, zyskuje 1 z najsłabiej zgromadzonych zasobów E.G.O.  
Za każde 5 punktów ([Zatonięcie]: moc + licznik) celu zyskuje o 1 więcej (maks. 3)  
(Jeśli najsłabiej zgromadzonych zasobów E.G.O jest co najmniej 2, wybiera spośród nich losowo)

### Uroczysta Żałoba
HE · Pogrzeb Martwych Motyli · Walpurgisnacht - IV

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Biedne, smutne dzieci… mogę tylko złożyć wyrazy żalu.
- **Erozja E.G.O:** Ta wiara to tylko próżne pragnienie, prawda…? Odpuść i po prostu zaśnijmy spokojnie.

#### Przebudzenie: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |          8 |         +1 |      3 |           +2 |    3 |
|          4 | Przygnębienie | Hit |          8 |         +2 |      3 |           +2 |    3 |

*Od ulepszenia 1:* When this Skill flips Coins, each Coin flips against a random enemy among its targets.  
- The first Coin always attacks the main target  
- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected  
When inflicting [Motyl] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [Motyl] Stack independently)  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 1 ~ 2  
Moneta 3: [Przy trafieniu] Poczytalność -2 ~ 6  
Moneta 3: [Przy trafieniu] Jeśli własna Poczytalność wynosi co najmniej 0, ponowne użycie tej monety (maks. 5 na umiejętność)

*Od ulepszenia 3:* When this Skill flips Coins, each Coin flips against a random enemy among its targets.  
- The first Coin always attacks the main target  
- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected  
When inflicting [Motyl] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [Motyl] Stack independently)  
[Po ataku] Heal (# of Coin 3 hits x 2) SP  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 1 ~ 2  
Moneta 3: [Przy trafieniu] Poczytalność -2 ~ 6  
Moneta 3: [Przy trafieniu] Jeśli własna Poczytalność wynosi co najmniej 0, ponowne użycie tej monety (maks. 5 na umiejętność)

*Od ulepszenia 4:* When this Skill flips Coins, each Coin flips against a random enemy among its targets.  
- The first Coin always attacks the main target  
- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected  
When inflicting [Motyl] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [Motyl] Stack independently)  
[Po ataku] Heal (# of Coin 3 hits x 3) SP  
Moneta 1: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 2: [Przy trafieniu] Nakłada losowo: [Motyl] 1  
Moneta 3: [Przy trafieniu] Nakłada losowo: [Motyl] 1 ~ 2  
Moneta 3: [Przy trafieniu] Poczytalność -2 ~ 6  
Moneta 3: [Przy trafieniu] Jeśli własna Poczytalność wynosi co najmniej 0, ponowne użycie tej monety (maks. 5 na umiejętność)

#### Erozja: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         32 |         −8 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Jeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)  
Przeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Zatonięcie] (maks. 45%)  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywe Motyle) 4  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Martwe Motyle) 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)  
Przeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Zatonięcie] (maks. 45%)  
[Po zabiciu wroga] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywe Motyle) 4  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Martwe Motyle) 4  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)  
Przeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Zatonięcie] (maks. 45%)  
[Po zabiciu wroga] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Żywe Motyle) 5  
Moneta 1: [Przy trafieniu] Nakłada: [Motyl] (Martwe Motyle) 5  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Jeśli HP celu wynosi 50% lub mniej, zadaje obrażenia od Przygnębienia równe wszystkim [Motyl] celu  
- Liczone jako suma Żywych i Martwych Motyli

#### Pasywka: Żałoba

Jeśli na koniec tury ma negatywny efekt, zyskuje na następną turę: [Wzrost Mocy Ataku] 1  
Przy ataku na cel w stanie Paniki lub Korozji E.G.O obrażenia +15%

### Świąteczny Koszmar
HE · Przytulne Łóżko · Season 5: Oblivion [Cud w Dystrykcie 20]

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mówisz, że widziałeś potwora…? Czy przypadkiem nie wyglądał tak?!
- **Erozja E.G.O:** Strach, groza, niepokój. Pod ciemnym łóżkiem… mieszka potwór!!

#### Przebudzenie: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         12 |         +4 |      2 |           +1 |    5 |

*Od ulepszenia 1:* [Po ataku] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1

*Od ulepszenia 3:* Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)  
[Po ataku] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Odzyskuje (2 + najwyższy rezonans)% utraconego HP (maks. 30% na umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1

*Od ulepszenia 4:* Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)  
[Po ataku] Przy pełnym HP na koniec tury +15 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Odzyskuje (3 + najwyższy rezonans)% utraconego HP (maks. 30%/umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1, Podatność na typ o najwyższym rezonansie 1

#### Erozja: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         22 |         −6 |      2 |           +2 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Odzyskuje 10 pkt HP  
[Po ataku] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)  
[Przed atakiem] Odzyskuje 10 pkt HP  
[Po ataku] Przy pełnym HP na koniec tury +15 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Odzyskuje (2 + najwyższy rezonans)% utraconego HP (maks. 30% na umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)  
[Przed atakiem] Odzyskuje 10 pkt HP  
[Po ataku] Przy pełnym HP na koniec tury +20 pkt Poczytalności; na następną turę zyskuje: [Wzrost Mocy Ataku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Odzyskuje (3 + najwyższy rezonans)% utraconego HP (maks. 30%/umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 4  
Moneta 2: [Przy trafieniu] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Spadek Mocy Ataku] 1, Podatność na typ o najwyższym rezonansie 2

#### Pasywka: Bezsenna noc

Na początku walki nakłada na wszystkich wrogów: [Spadek Poziomu Ataku] 1 lub [Spadek Poziomu Obrony] 1, tyle razy, ilu wrogów jest w stanie przełamania, niskiego morale lub Paniki. (maks. 2 razy na turę)  
- Nie sumuje się z E.G.O Giftami o takim samym efekcie.

### Nieolśniewająca Chwała
WAW · Młynar · Collaboration - Limited

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie bój się tego, że nie olśniewa.
- **Aktywacja E.G.O:** Ten miecz!
- **Aktywacja E.G.O:** Ten honor!
- **Aktywacja E.G.O:** Ta chwała!
- **Aktywacja E.G.O:** …nie wyblakną.
- **Erozja E.G.O:** W tej epoce niewartej tęsknoty,
- **Erozja E.G.O:** w śnie,
- **Erozja E.G.O:** w pustej sławie.
- **Erozja E.G.O:** choćby zabłysło światło, nikogo nie oślepi…

#### Przebudzenie: Nieolśniewająca Chwała - Nurt

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |          5 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1  
Jeśli [Człowiek w Pochwie] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Po ataku] Odzyskuje 25 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Wzrost Poziomu Ataku] 1

*Od ulepszenia 3:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1  
Jeśli [Człowiek w Pochwie] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Po ataku] Odzyskuje 25 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Wzrost Poziomu Ataku] 2

*Od ulepszenia 4:* [Wyklucza starcie]  
Przy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1  
Jeśli [Człowiek w Pochwie] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask  
Ta umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Po ataku] Odzyskuje 25 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Wzrost Poziomu Ataku] 2, [Wzrost Obrażeń] 1

#### Wymiana umiejętności: Nieolśniewająca Chwała - Blask

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         10 |         +5 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Wyklucza starcie]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Jeśli [Człowiek w Pochwie] wynosi 40, może podjąć starcie  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)  
- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia 4. używanej monety +50%, zyskuje: [Ochrona] 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +5% za każde 8 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 25%)  
[Po ataku] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność nie zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyta wartość [Człowiek w Pochwie] / 10) - 1 razy (maks. 3 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu całą monetą] Jeśli to ostatnia używana moneta, a [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu całą monetą] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Drżenie] celu (maks. 5)

*Od ulepszenia 3:* [Wyklucza starcie]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Jeśli [Człowiek w Pochwie] wynosi 40, może podjąć starcie  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)  
- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia 4. używanej monety +80%, zyskuje: [Ochrona] 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +5% za każde 8 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 25%)  
[Po ataku] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność nie zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyta wartość [Człowiek w Pochwie] / 10) - 1 razy (maks. 3 razy)  
Moneta 1: [Przy rzucie monetą] Jeśli ta moneta nie jest zniszczona, a celów ataku jest co najmniej 3, obrażenia ostatniej używanej monety +10% (w skupionej walce każda część liczy się jako 1 cel)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu całą monetą] Jeśli to ostatnia używana moneta, a [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu całą monetą] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Drżenie] celu (maks. 5)

*Od ulepszenia 4:* [Wyklucza starcie]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Jeśli [Człowiek w Pochwie] wynosi 40, może podjąć starcie  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)  
- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia 4. używanej monety +100%, zyskuje: [Ochrona] 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +5% za każde 8 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 25%)  
[Po ataku] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność nie zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Ponowne użycie tej monety (zużyta wartość [Człowiek w Pochwie] / 10) - 1 razy (maks. 3 razy)  
Moneta 1: [Przy rzucie monetą] Jeśli ta moneta nie jest zniszczona, a celów ataku jest co najmniej 3, obrażenia ostatniej używanej monety +20% (w skupionej walce każda część liczy się jako 1 cel)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu całą monetą] Jeśli to ostatnia używana moneta, a [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu całą monetą] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Drżenie] celu (maks. 10)

#### Erozja: Nieolśniewająca Chwała - Nurt

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         20 |         −4 |      4 |           +6 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40: moc bazowa +1  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia ostatniej monety +110%, zyskuje: [Ochrona] 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +3% za każde 6 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 15%)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 5  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 4: [Przy trafieniu całą monetą] Jeśli [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Przy co najmniej 3 celach ataku: gdy monety 1-3 trafią całe, obrażenia ostatniej monety +25% (1 raz na monetę; w skupionej walce każda część liczy się jako 1 cel)  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40: moc bazowa +1  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia ostatniej monety +130%, zyskuje: Ochrona 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +3% za każde 6 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 15%)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 5  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 4: [Przy trafieniu całą monetą] Jeśli [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Przy co najmniej 3 celach ataku: gdy monety 1-3 trafią całe, obrażenia ostatniej monety +30% (1 raz na monetę; w skupionej walce każda część liczy się jako 1 cel)  
[Przy użyciu] Jeśli [Człowiek w Pochwie] wynosi 40: moc bazowa +1  
  
[Przed atakiem] Zużywa cały efekt [Człowiek w Pochwie] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)  
- Zyskuje: [Wzrost Poziomu Obrony] (zużyta wartość / 10) (1 raz na turę)  
- Po zużyciu 40: obrażenia ostatniej monety +160%, zyskuje: Ochrona 2 (1 raz na turę)  
  
[Przed atakiem] Obrażenia +3% za każde 6 sumy [Oparzenie] i [Drżenie] głównego celu (maks. 15%)  
[Przed atakiem] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)  
[Po ataku] Zyskuje: [Człowiek w Pochwie] 1  
[Na koniec tury] Jeśli ta umiejętność zużyła 40 efektu [Człowiek w Pochwie], w następnej turze [Prowokacja] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 5  
Moneta 4: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 4: [Przy trafieniu całą monetą] Jeśli [Drżenie] celu ma moc co najmniej 15, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Pasywka: Rycerski wojownik

Zyskuje: [Człowiek w Pochwie], gdy spełniony jest warunek poniżej  
- 1 za każde 3 pkt otrzymanych obrażeń HP  
- 1 za każde 5 pkt obrażeń Tarczy  
- 10 za każdego przełamanego sojusznika (poza sobą)  
- 20 za każdego poległego sojusznika (poza sobą)  
  
Jeśli na początku tury jest w stanie przełamania od obrażeń, a [Człowiek w Pochwie] wynosi 40, na tę turę wszystkie odporności zostają ustawione na 2 i jednostka wychodzi z przełamania (1 raz na walkę; nie dotyczy wymuszonego przełamania)

### Zameldowanie
TETH · Kqe-1j-23 · Season 7: Kumo no ito · oti on akA

*E.G.O: Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Ha! Dobra, porządnie wyciągnięty! Zwiedzający, który nie współpracuje…! Egzekwuję przepis A62GBFE1!
- **Erozja E.G.O:** Wezwanie administratora… nieudane, nieudane. Restart… odmowa, odmowa! Kontynuować procedurę schwytania, kontynuować! Kontynuować!!!

#### Przebudzenie: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          9 |         +6 |      2 |           +3 |    3 |

*Od ulepszenia 1:* Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Moc efektu [Oparzenie] nakładanego tą umiejętnością rośnie o (moc efektu [Ładunek] na sobie - 1) (maks. 2)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 1)) (maks. 7)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 15); obrażenia +1% za każdy zużyty punkt licznika (maks. 15%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Mikroczip Meldunkowy] lub [Spętanie], nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 3:* Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Moc efektu [Oparzenie] nakładanego tą umiejętnością rośnie o (moc efektu [Ładunek] na sobie - 1) (maks. 2)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 1)) (maks. 7)  
- Jeśli [Ładunek] na sobie ma licznik 3 lub mniej, dodatkowo licznik +3  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 15); obrażenia +2% za każdy zużyty punkt licznika (maks. 30%)  
[Po ataku] Jeśli efekt sprzed ataku zużył 15 pkt licznika, zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Mikroczip Meldunkowy] lub [Spętanie], nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 4:* Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Moc efektu [Oparzenie] nakładanego tą umiejętnością rośnie o (moc efektu [Ładunek] na sobie - 1) (maks. 2)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 1)) (maks. 7)  
- Jeśli [Ładunek] na sobie ma licznik 3 lub mniej, dodatkowo licznik +3  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 15); obrażenia +3% za każdy zużyty punkt licznika (maks. 45%)  
[Po ataku] Jeśli efekt sprzed ataku zużył 15 pkt licznika, zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Mikroczip Meldunkowy] lub [Spętanie], nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

#### Erozja: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          7 |         +7 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 3)) (maks. 10)  
[Przed atakiem] Obrażenia +(moc + licznik efektu [Ładunek] na sobie - 1)% (maks. 20%)  
[Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 3)) (maks. 10)  
[Przed atakiem] Obrażenia +(moc + licznik efektu [Ładunek] na sobie - 1) x 2% (maks. 40%)  
[Po zabiciu wroga]  
- Zyskuje: [Ładunek] (licznik +4)  
- Zyskuje na następną turę: [Wzrost Obrażeń] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Przy rzucie monetą] Zużywa: [Ładunek] (licznik maks. 8)  
Moneta 2: [Przy trafieniu] Jeśli ta moneta zużyła licznik efektu [Ładunek], zadaje obrażenia od Zazdrości równe (zużyty licznik x 5)% jej obrażeń końcowych (min. 5%, maks. 40%)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za spełnione warunki (maks. 3):  
- za każde 6 mocy efektu [Oparzenie] głównego celu  
- tyle razy, ile wynosi (moc efektu [Ładunek] na sobie - 1)  
[Przed atakiem] Zyskuje: [Ładunek] (licznik +(najwyższy rezonans + 3)) (maks. 10)  
[Przed atakiem] Obrażenia +(moc + licznik efektu [Ładunek] na sobie - 1) x 3% (maks. 60%)  
[Po zabiciu wroga]  
- Zyskuje: [Ładunek] (licznik +4)  
- Zyskuje na następną turę: [Wzrost Obrażeń] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Mikroczip Meldunkowy] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Przy rzucie monetą] Zużywa: [Ładunek] (licznik maks. 8)  
Moneta 2: [Przy trafieniu] Jeśli ta moneta zużyła licznik efektu [Ładunek], zadaje obrażenia od Zazdrości równe (zużyty licznik x 5)% jej obrażeń końcowych (min. 5%, maks. 40%)

#### Pasywka: Rozpatrzenie zgłoszenia meldunkowego

Przy najwyższym rezonansie co najmniej 3: trafienie umiejętnością nakłada na główny cel na następną turę: [Spętanie] 1 (1 raz na turę)  
  
Jeśli moc efektu [Ładunek] na sobie wynosi co najmniej 3: obrażenia +10% dla umiejętności bazowych, które zyskują lub zużywają licznik efektu [Ładunek], oraz tych, które nakładają na wrogów moc lub licznik efektu [Oparzenie]
