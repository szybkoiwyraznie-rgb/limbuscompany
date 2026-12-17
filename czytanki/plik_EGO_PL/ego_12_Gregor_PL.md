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

| Karta                  | Podtytuł                       |
| ---------------------- | ------------------------------ |
| Pewnego dnia, nagle    | Podstawowy Sprzęt E.G.O Gregor |
| Mydlenie Oczu          | Wyłączny Sprzęt E.G.O Gregor   |
| Latarnia               | Wyłączny Sprzęt E.G.O Gregor   |
| AEDD                   | Wyłączny Sprzęt E.G.O Gregor   |
| Ogród Cierni           | Wyłączny Sprzęt E.G.O Gregor   |
| Minione Dni            | Wyłączny Sprzęt E.G.O Gregor   |
| Uroczysta Żałoba       | Wyłączny Sprzęt E.G.O Gregor   |
| Świąteczny Koszmar     | Wyłączny Sprzęt E.G.O Gregor   |
| Nieolśniewająca Chwała | Wyłączny Sprzęt E.G.O Gregor   |
| Zameldowanie           | Wyłączny Sprzęt E.G.O Gregor   |

## Karty

### Pewnego dnia, nagle
ZAYIN · Standard

*Podstawowy Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Moja ręka… zmieniła się.

#### Przebudzenie: Pewnego dnia, nagle

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         12 |        +12 |      1 |           −1 |    1 |
|          3 | Lenistwo | Hit |         14 |        +14 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada 3 wartości 1 losowego z efektów: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 6 wartości 1 losowego z efektów: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie]

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 10 wartości 1 losowego z efektów: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie]

#### Pasywka: Niekontrolowana przemiana

na początku tury, przy HP niższym niż 25%, odzyskuje 15 HP i zyskuje 2 [Ochrona]  
gdy ten efekt się uruchomi, nakłada +2 [Wydajność Spadku Poczytalności] na 1 innego losowego sojusznika i 1 losowego wroga

### Mydlenie Oczu
ZAYIN · Złote Jabłko · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ej. Pewny jesteś, że wytrzymasz?
- **Erozja E.G.O:** Razem… będziemy gnić.

#### Przebudzenie: Mydlenie Oczu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |         15 |         +5 |      1 |           −2 |    3 |
|          3 | Obżar. | Hit |         18 |         +5 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 2 [Paraliż]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada 4 Drżenia  
Moneta 1: [Trafienie Awersem] nakłada 4 [Paraliż]

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada 6 [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 4 [Paraliż]

#### Erozja: Mydlenie Oczu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Hit |         25 |        −14 |      1 |           −2 |    3 |
|          3 | Obżar. | Hit |         28 |        −14 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 2 Krwawienia  
Moneta 1: [Trafienie Awersem] nakłada 2 [Paraliż]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 4 Krwawienia  
Moneta 1: [Przy Trafieniu] nakłada 4 [Paraliż]  
Moneta 1: [Przy Trafieniu] nakłada 4 [Czerwie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 4 Krwawienia  
Moneta 1: [Przy Trafieniu] nakłada 4 [Paraliż]  
Moneta 1: [Przy Trafieniu] nakłada 6 [Czerwie]

#### Pasywka: Czerwie

przy trafieniu nakłada 5 [Czerwie] z szansą (Rezonans Absolutny Obżarstwa x 8)%

### Latarnia
TETH · Wróżkowa Latarnia · Standard

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przeczytać ci bajkę?
- **Erozja E.G.O:** Już wszyscy… dali się omamić.

#### Przebudzenie: Latarnia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         14 |         +8 |      1 |           −3 |    1 |
|          3 | Obżar. | Penetrate |         16 |         +8 |      1 |           −3 |    1 |
|          4 | Obżar. | Penetrate |         16 |         +8 |      1 |           −3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] leczy własne HP o 40% zadanych obrażeń

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] leczy własne HP o 60% zadanych obrażeń

#### Erozja: Latarnia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         17 |         +4 |      1 |           −3 |    3 |
|          3 | Obżar. | Penetrate |         19 |         +4 |      1 |           −3 |    3 |
|          4 | Obżar. | Penetrate |         19 |         +4 |      1 |           −3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
Moneta 1: [Przy Trafieniu] leczy własne HP o 20% zadanych obrażeń  
Moneta 1: [Trafienie Awersem] Nakłada 3 Rozerwania

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
Moneta 1: [Przy Trafieniu] leczy własne HP o 30% zadanych obrażeń  
Moneta 1: [Trafienie Awersem] Nakłada 5 Rozerwania

#### Pasywka: Wchłanianie składników odżywczych

po pokonaniu wroga posiadającego [Rozerwanie], odzyskuje HP równe (Rezonans Absolutny Obżarstwa)% Maks. HP.

### AEDD
HE · Skolopendra Porażająca · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, spróbuj wytrzymać… Usmaży cię akurat na śmierć.
- **Erozja E.G.O:** Uhuhuhu… Ty jesteś nowym obiektem doświadczalnym?

#### Przebudzenie: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         20 |         +5 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         22 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 5 [Wyładowanie Prądu]

*Od ulepszenia 3:* [Przed Atakiem] zyskuje +7 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 10 [Wyładowanie Prądu]

*Od ulepszenia 4:* [Przed Atakiem] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 15 [Wyładowanie Prądu]

#### Erozja: AEDD

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         22 |         +7 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         24 |         +7 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         24 |         +7 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
priorytetowo atakuje jednostki posiadające [Ładunek]  
[Przed Atakiem] zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 5 [Wyładowanie Prądu] i +5 Licznika [Ładunek] celu

*Od ulepszenia 3:* [Bez Rozróżnienia]  
priorytetowo atakuje jednostki posiadające [Ładunek]  
[Przed Atakiem] zyskuje +7 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 10 [Wyładowanie Prądu] i +5 Licznika [Ładunek] celu

*Od ulepszenia 4:* [Bez Rozróżnienia]  
priorytetowo atakuje jednostki posiadające [Ładunek]  
[Przed Atakiem] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 15 [Wyładowanie Prądu] i +7 Licznika [Ładunek] celu

#### Pasywka: Wyładowanie przemienne

przy trafieniu Orłem zużywa 2 Licznika [Ładunek], by nakładać +1 Licznika [Ładunek] na sojusznika posiadającego [Ładunek] z najniższym Licznikiem [Ładunek]

### Ogród Cierni
WAW · Znak Róż · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Prezentu nie przyniosłem… Masz! Niech będzie to!
- **Erozja E.G.O:** Nie dotykaj! …Nie próbuj rozplątywać tych pnączy. Tak… to jest pomoc.

#### Przebudzenie: Ogród Cierni

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         20 |        +10 |      1 |           +0 |    4 |

*Od ulepszenia 1:* [Przed Atakiem] przy najwyższym Rezonansie 3+ Waga Ataku +1  
[Przy Użyciu] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (1 + najwyższy Rezonans) sojuszników  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi  
Moneta 1: [Koniec Ataku] leczy 1 sojusznika z najniższym aktualnym procentem HP o 15% jego Maks. HP  
- leczy (najwyższy Rezonans - 2) dodatkowych sojuszników (maks. 3)

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
[Przy Użyciu] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (2 + najwyższy Rezonans) sojuszników  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi  
- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 zwiększenia Mocy Umiejętności odpowiadającego temu Atrybutowi  
Moneta 1: [Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o 18% ich Maks. HP  
- leczy (najwyższy Rezonans - 2) dodatkowych sojuszników (maks. 3)

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 3)  
[Przy Użyciu] nakłada 1 zwiększenia zadawanych obrażeń i 1 zwiększenia Mocy Umiejętności odpowiadającego Atrybucie tego Rezonansu na (4 + najwyższy Rezonans) sojuszników  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 zwiększenia zadawanych obrażeń odpowiadającego temu Atrybutowi  
- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 zwiększenia Mocy Umiejętności odpowiadającego temu Atrybutowi  
- przy odpowiednim Rezonansie Absolutnym 6+ nakłada te same efekty następnej tury  
Moneta 1: [Koniec Ataku] leczy 4 sojuszników z najniższym aktualnym procentem HP o 22% ich Maks. HP  
- leczy (najwyższy Rezonans - 2) dodatkowych sojuszników (maks. 3)

#### Erozja: Ogród Cierni

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         30 |        −10 |      1 |           +0 |    4 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 3+ Waga Ataku +1  
Moneta 1: [Przy Trafieniu] nakłada 1 [Spadek Obrażeń]. następnej tury nakłada 2 [Spętanie].  
Moneta 1: [Przy Trafieniu] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższym Rezonansem  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada 1 [Spadek Obrażeń]. następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Przy Trafieniu] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższym Rezonansem  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi  
- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 Redukcji Mocy odpowiadającej temu Atrybutowi

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 3)  
Moneta 1: [Przy Trafieniu] nakłada 1 [Spadek Obrażeń]. następnej tury nakłada 2 [Spętanie]  
Moneta 1: [Przy Trafieniu] nakłada 1 Kruchości i 1 Redukcji Mocy odpowiadającej Grzechowi z najwyższą liczbą Rezonansu  
- przy odpowiednim Rezonansie 4+ dodatkowo nakłada 1 Kruchości odpowiadającej temu Atrybutowi  
- przy odpowiednim Rezonansie 5+ dodatkowo nakłada 1 Redukcji Mocy odpowiadającej temu Atrybutowi  
- przy odpowiednim Rezonansie Absolutnym 6+ nakłada te same efekty następnej tury

#### Pasywka: Korona z róż

na początku tury nakłada 2 Siły [Rozerwanie] na 1 losowego wroga.(w walkach skupionych na wszystkie Części)  
jeżeli wywołano Rezonans Absolutny, na początku walki nakłada 2 Siły [Rozerwanie] na wszystkich wrogów.

### Minione Dni
TETH · Portret Pewnego Dnia · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oprowadzę cię… po rezydencji…
- **Erozja E.G.O:** Lokaje… gdzie są kamerdynerzy? Ty przecież wiesz… prowadź natychmiast!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         20 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Koniec Ataku] odzyskuje 10 SP dla siebie i 2 sojuszników z najniższym SP innych niż ta jednostka  
- jeżeli cel przeżył ten atak, zużywa 5 Licznika [Zatonięcie] celu i dodatkowo leczy SP (siebie oraz wskazanych sojuszników) o wartość Siły [Zatonięcie] celu (maks. leczenia SP: 20)  
- jeżeli cel został pokonany, nakłada 3 [Zatonięcie] na 2 losowych wrogów (w walkach skupionych na losowe Części)

*Od ulepszenia 3:* [Koniec Ataku] odzyskuje 12 SP dla siebie i 2 sojuszników z najniższym SP innych niż ta jednostka  
- jeżeli cel przeżył ten atak, zużywa 5 Licznika [Zatonięcie] celu i dodatkowo leczy SP (siebie oraz wskazanych sojuszników) o wartość Siły [Zatonięcie] celu (maks. leczenia SP: 20)  
- jeżeli cel został pokonany, nakłada 3 [Zatonięcie] i 1 [Klątwa] na 2 losowych wrogów (w walkach skupionych na losowe Części)

*Od ulepszenia 4:* [Koniec Ataku] odzyskuje 15 SP dla siebie i 2 sojuszników z najniższym SP innych niż ta jednostka  
- jeżeli cel przeżył ten atak, zużywa 3 Licznika [Zatonięcie] celu i dodatkowo leczy SP (siebie oraz wskazanych sojuszników) o wartość Siły [Zatonięcie] celu (maks. leczenia SP: 20)  
- jeżeli cel został pokonany, nakłada 3 [Zatonięcie] i 1 [Klątwa] na 3 losowych wrogów (w walkach skupionych na losowe Części)

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         27 |         −8 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 2 [Wrażliwość na Przygnębienie]. przy Rezonansie Przygnębienia 3+ dodatkowo nakłada 1 [Wrażliwość na Przygnębienie]  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 2 [Wrażliwość na Przygnębienie]. dodatkowo nakłada 1 [Wrażliwość na Przygnębienie] za każde 3 Rezonansu Przygnębienia (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Klątwa]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli cel ma [Klątwa], zadaje +50% obrażeń  
Moneta 1: [Przy Trafieniu] nakłada 2 [Wrażliwość na Przygnębienie]. dodatkowo nakłada 1 [Wrażliwość na Przygnębienie] za każde 2 Rezonansu Przygnębienia (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Klątwa]

#### Pasywka: Gdybym mógł cofnąć czas…

na koniec ataku tej jednostki, jeżeli cel został pokonany, zyskuje 1 zasobu najmniej posiadanego Atrybutu E.G.O.  
dodatkowo zyskuje 1 zasobu za każde 5 (Siła [Zatonięcie] celu + Licznik) (maks. 3)  
(jeżeli najmniej posiadanych Atrybutów E.G.O jest 2 lub więcej, zyskuje losowo zasób 1 z nich)

### Uroczysta Żałoba
HE · Pogrzeb Martwych Motyli · Walpurgisnacht - IV

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Biedne, smutne dzieci… mogę tylko złożyć wyrazy żalu.
- **Erozja E.G.O:** Ta wiara to tylko próżne pragnienie, prawda…? Odpuść i po prostu zaśnijmy spokojnie.

#### Przebudzenie: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |          8 |         +1 |      3 |           +2 |    3 |
|          4 | Przygnębienie | Hit |          8 |         +2 |      3 |           +2 |    3 |

*Od ulepszenia 1:* gdy ta Umiejętność rzuca Monety, każda Moneta trafia losowo wybranego wroga wśród celów ataku.  
- pierwsza Moneta zawsze trafia cel główny.  
- wszystkie efekty przy trafieniu i obrażenia danej Monety działają wyłącznie na losowo wybranego przez nią cel.  
gdy nakłada [Motyl] efektami tej Umiejętności, z szansą równą szansie na Orła nakłada Odeszli. jeżeli nie nakłada Odeszli, nakłada zamiast tego Żywi. (osobne rozstrzygnięcie dla każdego 1 [Motyl])  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 2: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 3: [Przy Trafieniu] nakłada 1 ~ 2 losowych [Motyl]  
Moneta 3: [Przy Trafieniu] traci 2 ~ 6 SP  
Moneta 3: [Przy Trafieniu] przy SP 0 lub wyższym, ponownie używa tej Monety (maks. 5 razy na Umiejętność)

*Od ulepszenia 3:* gdy ta Umiejętność rzuca Monety, każda Moneta trafia losowo wybranego wroga wśród celów ataku.  
- pierwsza Moneta zawsze trafia cel główny.  
- wszystkie efekty przy trafieniu i obrażenia danej Monety działają wyłącznie na losowo wybranego przez nią cel.  
gdy nakłada [Motyl] efektami tej Umiejętności, z szansą równą szansie na Orła nakłada Odeszli. jeżeli nie nakłada Odeszli, nakłada zamiast tego Żywi. (osobne rozstrzygnięcie dla każdego 1 [Motyl])  
[Koniec Ataku] odzyskuje (liczba trafień 3. Monety x 2) SP  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 2: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 3: [Przy Trafieniu] nakłada 1 ~ 2 losowych [Motyl]  
Moneta 3: [Przy Trafieniu] traci 2 ~ 6 SP  
Moneta 3: [Przy Trafieniu] przy SP 0 lub wyższym, ponownie używa tej Monety (maks. 5 razy na Umiejętność)

*Od ulepszenia 4:* gdy ta Umiejętność rzuca Monety, każda Moneta trafia losowo wybranego wroga wśród celów ataku.  
- pierwsza Moneta zawsze trafia cel główny.  
- wszystkie efekty przy trafieniu i obrażenia danej Monety działają wyłącznie na losowo wybranego przez nią cel.  
gdy nakłada [Motyl] efektami tej Umiejętności, z szansą równą szansie na Orła nakłada Odeszli. jeżeli nie nakłada Odeszli, nakłada zamiast tego Żywi. (osobne rozstrzygnięcie dla każdego 1 [Motyl])  
[Koniec Ataku] odzyskuje (liczba trafień 3. Monety x 3) SP  
Moneta 1: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 2: [Przy Trafieniu] nakłada 1 losowego [Motyl]  
Moneta 3: [Przy Trafieniu] nakłada 1 ~ 2 losowych [Motyl]  
Moneta 3: [Przy Trafieniu] traci 2 ~ 6 SP  
Moneta 3: [Przy Trafieniu] przy SP 0 lub wyższym, ponownie używa tej Monety (maks. 5 razy na Umiejętność)

#### Erozja: Uroczysta Żałoba

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         32 |         −8 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
w przypadku celów będących jednostkami bez SP, zadaje +1% obrażeń za każde 2 [Zatonięcie] na celu (maks. 45%)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Motyl] (Żywi)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Motyl] (Odeszli)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
w przypadku celów będących jednostkami bez SP, zadaje +1% obrażeń za każde 2 [Zatonięcie] na celu (maks. 45%)  
[Przy Zabiciu] odzyskuje 5 SP  
Moneta 1: [Przy Trafieniu] nakłada 4 [Motyl] (Żywi)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Motyl] (Odeszli)  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Zatonięcie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
w przypadku celów będących jednostkami bez SP, zadaje +1% obrażeń za każde 2 [Zatonięcie] na celu (maks. 45%)  
[Przy Zabiciu] odzyskuje 5 SP  
Moneta 1: [Przy Trafieniu] nakłada 5 [Motyl] (Żywi)  
Moneta 1: [Przy Trafieniu] nakłada 5 [Motyl] (Odeszli)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 1: [Przy Trafieniu] jeżeli HP celu wynosi 50% lub mniej, zadaje obrażenia Przygnębienia równe wszystkim wartościom [Motyl] na celu  
- obliczane jako suma Żywych i Odeszłych

#### Pasywka: Żałoba

na koniec tury, jeżeli ta jednostka ma negatywny efekt, następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
przy atakowaniu celów w panice lub w erosji E.G.O, zadaje +15% obrażeń

### Świąteczny Koszmar
HE · Przytulne Łóżko · Season 5: Oblivion [Cud w Dystrykcie 20]

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Mówisz, że widziałeś potwora…? Czy przypadkiem nie wyglądał tak?!
- **Erozja E.G.O:** Strach, groza, niepokój. Pod ciemnym łóżkiem… mieszka potwór!!

#### Przebudzenie: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         12 |         +4 |      2 |           +1 |    5 |

*Od ulepszenia 1:* [Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 10 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku]

*Od ulepszenia 3:* jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
[Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 10 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] leczy własne brakujące HP o (2 + najwyższy Rezonans)% (maks. 30% na Umiejętność)  
Moneta 2: [Przy Trafieniu] nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku]

*Od ulepszenia 4:* jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
[Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 15 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] leczy własne brakujące HP o (3 + najwyższy Rezonans)% (maks. 30% na Umiejętność)  
Moneta 2: [Przy Trafieniu] nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku] i 1 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

#### Erozja: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         22 |         −6 |      2 |           +2 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] odzyskuje 10 HP  
[Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 10 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
[Przed Atakiem] odzyskuje 10 HP  
[Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 15 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] leczy własne brakujące HP o (2 + najwyższy Rezonans)% (maks. 30% na Umiejętność)  
Moneta 2: [Przy Trafieniu] nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli SP celu jest niższe niż 0, zadaje +1% obrażeń za każdy 1 SP poniżej 0 (maks. 45%)  
[Przed Atakiem] odzyskuje 10 HP  
[Koniec Ataku] przy pełnym HP, na koniec tury odzyskuje 20 SP i następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] leczy własne brakujące HP o (3 + najwyższy Rezonans)% (maks. 30% na Umiejętność)  
Moneta 2: [Przy Trafieniu] nakłada 4 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Spadek Mocy Ataku] i 2 Kruchości odpowiadającej Atrybutowi z najwyższym Rezonansem

#### Pasywka: Bezsenna noc

na początku walki nakłada na wszystkich wrogów po 1 [Spadek Poziomu Ataku] lub 1 [Spadek Poziomu Obrony] (tyle razy, ile wynosi liczba wrogów Przełamanych, w Niskim Moralu lub w Panice). (maks. 2 razy na turę)  
- nie kumuluje się z Prezentami E.G.O o tym samym efekcie.

### Nieolśniewająca Chwała
WAW · Młynar · Collaboration - Limited

*Wyłączny Sprzęt E.G.O Gregor*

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

*Od ulepszenia 1:* [Niestarciowy]  
przy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę  
przy 1+ [Człowiek w Pochwie] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"  
ta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Ataku] odzyskuje 25 SP  
[Koniec Ataku] następnej tury zyskuje 1 [Wzrost Poziomu Ataku]

*Od ulepszenia 3:* [Niestarciowy]  
przy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę  
przy 1+ [Człowiek w Pochwie] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"  
ta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Ataku] odzyskuje 25 SP  
[Koniec Ataku] następnej tury zyskuje 2 [Wzrost Poziomu Ataku]

*Od ulepszenia 4:* [Niestarciowy]  
przy pierwszym użyciu w walce wymagane zasoby E.G.O są niższe o 1 Gniew, 2 Lenistwo i 1 Pychę  
przy 1+ [Człowiek w Pochwie] zamiast tego wywołuje „Nieolśniewająca Chwała - Blask"  
ta Umiejętność nie trafia wrogów, nie uruchamia Umiejętności Obrony, a zewnętrzne efekty nie mogą ponownie jej użyć  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Ataku] odzyskuje 25 SP  
[Koniec Ataku] następnej tury zyskuje 2 [Wzrost Poziomu Ataku] i 1 [Wzrost Obrażeń]

#### Wymiana umiejętności: Nieolśniewająca Chwała - Blask

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         10 |         +5 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Niestarciowy]  
zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
przy 40 [Człowiek w Pochwie] staje się zdolna do Starcia  
[Przy Użyciu] przy 40 [Człowiek w Pochwie], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)  
- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)  
- za każde (zużyta wartość / 10) zyskuje [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, 4. użyta Moneta zadaje +50% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +5% obrażeń za każde 8 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 25%)  
[Koniec Ataku] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność nie zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ponownie używa tej Monety ((zużyta wartość [Człowiek w Pochwie] / 10) - 1) razy (maks. 3 razy)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli to ostatnia Moneta i Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli ta Moneta została użyta 4 razy, zadaje obrażenia Lenistwa równe wartości [Drżenie] celu (maks. 5)

*Od ulepszenia 3:* [Niestarciowy]  
zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
przy 40 [Człowiek w Pochwie] staje się zdolna do Starcia  
[Przy Użyciu] przy 40 [Człowiek w Pochwie], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)  
- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)  
- za każde (zużyta wartość / 10) zyskuje [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, 4. użyta Moneta zadaje +80% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +5% obrażeń za każde 8 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 25%)  
[Koniec Ataku] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność nie zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ponownie używa tej Monety ((zużyta wartość [Człowiek w Pochwie] / 10) - 1) razy (maks. 3 razy)  
Moneta 1: [Początek Monety] jeżeli ta Moneta nie została zniszczona i atakuje 3+ wrogów, ostatnia używana Moneta zadaje +10% obrażeń (w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli to ostatnia Moneta i Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli ta Moneta została użyta 4 razy, zadaje obrażenia Lenistwa równe wartości [Drżenie] celu (maks. 5)

*Od ulepszenia 4:* [Niestarciowy]  
zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
przy 40 [Człowiek w Pochwie] staje się zdolna do Starcia  
[Przy Użyciu] przy 40 [Człowiek w Pochwie], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)  
- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)  
- za każde (zużyta wartość / 10) zyskuje [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, 4. użyta Moneta zadaje +100% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +5% obrażeń za każde 8 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 25%)  
[Koniec Ataku] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność nie zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ponownie używa tej Monety ((zużyta wartość [Człowiek w Pochwie] / 10) - 1) razy (maks. 3 razy)  
Moneta 1: [Początek Monety] jeżeli ta Moneta nie została zniszczona i atakuje 3+ wrogów, ostatnia używana Moneta zadaje +20% obrażeń (w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli to ostatnia Moneta i Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli ta Moneta została użyta 4 razy, zadaje obrażenia Lenistwa równe wartości [Drżenie] celu (maks. 10)

#### Erozja: Nieolśniewająca Chwała - Nurt

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Slash |         20 |         −4 |      4 |           +6 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] przy 40 [Człowiek w Pochwie] Moc Bazowa +1  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- zyskuje (zużyta wartość / 10) [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, ostatnia Moneta zadaje +110% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +3% obrażeń za każde 6 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 15%)  
[Przed Atakiem] -4 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -16)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 8 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 5 [Oparzenie]  
Moneta 4: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 4: [Trafienie bez Pęknięcia] jeżeli Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy ataku 3+ celów: jeżeli Monety 1~3 trafiły bez zniszczenia, ostatnia Moneta zadaje +25% obrażeń (1 raz na Monetę; w walkach skupionych każda Część liczy się jako 1 cel)  
[Przy Użyciu] przy 40 [Człowiek w Pochwie] Moc Bazowa +1  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- zyskuje (zużyta wartość / 10) [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, ostatnia Moneta zadaje +130% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +3% obrażeń za każde 6 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 15%)  
[Przed Atakiem] -4 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -16)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 8 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 5 [Oparzenie]  
Moneta 4: [Przy Trafieniu] nakłada 5 [Drżenie]  
Moneta 4: [Trafienie bez Pęknięcia] jeżeli Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy ataku 3+ celów: jeżeli Monety 1~3 trafiły bez zniszczenia, ostatnia Moneta zadaje +30% obrażeń (1 raz na Monetę; w walkach skupionych każda Część liczy się jako 1 cel)  
[Przy Użyciu] przy 40 [Człowiek w Pochwie] Moc Bazowa +1  
  
[Przed Atakiem] zużywa całe [Człowiek w Pochwie] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)  
- zyskuje (zużyta wartość / 10) [Wzrost Poziomu Obrony] (1 raz na turę)  
- jeżeli zużyto 40, ostatnia Moneta zadaje +160% obrażeń, a ta jednostka zyskuje 2 [Ochrona] (1 raz na turę)  
  
[Przed Atakiem] zadaje +3% obrażeń za każde 6 (suma [Oparzenie] i [Drżenie]) na celu głównym (maks. 15%)  
[Przed Atakiem] -4 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -16)  
[Koniec Ataku] zyskuje 1 [Człowiek w Pochwie]  
[Koniec Tury] jeżeli ta Umiejętność zużyła 40 [Człowiek w Pochwie], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 8 [Wartość Prowokacji] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 5 [Oparzenie]  
Moneta 4: [Przy Trafieniu] nakłada 5 [Drżenie]  
Moneta 4: [Trafienie bez Pęknięcia] jeżeli Siła [Drżenie] celu wynosi 15+, wywołuje [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1

#### Pasywka: Rycerski wojownik

zyskuje [Człowiek w Pochwie] przy spełnieniu jednego z poniższych warunków  
- zyskuje 1 za każde 3 otrzymanych obrażeń HP  
- zyskuje 1 za każde 5 otrzymanych obrażeń Tarczy  
- zyskuje 10 za każdego sojusznika innego niż ta jednostka, który zostaje Przełamany  
- zyskuje 20 za każdego sojusznika innego niż ta jednostka, który zostaje pokonany  
  
na początku tury, jeżeli ta jednostka jest Przełamana przez obrażenia i ma 40+ [Człowiek w Pochwie], na czas tej tury ustala wartość wszystkich jej Odporności na 2 i zdejmuje z siebie Przełamanie (1 raz na walkę; z wyłączeniem wymuszonego Przełamania)

### Zameldowanie
TETH · Kqe-1j-23 · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Gregor*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Ha! Dobra, porządnie wyciągnięty! Zwiedzający, który nie współpracuje…! Egzekwuję przepis A62GBFE1!
- **Erozja E.G.O:** Wezwanie administratora… nieudane, nieudane. Restart… odmowa, odmowa! Kontynuować procedurę schwytania, kontynuować! Kontynuować!!!

#### Przebudzenie: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          9 |         +6 |      2 |           +3 |    3 |

*Od ulepszenia 1:* Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] ta Umiejętność nakłada dodatkowo tyle Siły [Oparzenie], ile wynosi (Siła [Ładunek] tej jednostki - 1) (maks. 2)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
[Przed Atakiem] zużywa maks. 15 Licznika [Ładunek] i zadaje +1% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 15%)  
[Koniec Ataku] jeżeli efekty przed atakiem zużyły 15 Licznika [Ładunek], zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Mikrochip Rejestracji Mieszkańców] lub [Spętanie], nakłada +2 Licznika [Oparzenie]  
Moneta 2: [Przy Trafieniu] nakłada 1 [Mikrochip Rejestracji Mieszkańców]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

*Od ulepszenia 3:* Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] ta Umiejętność nakłada dodatkowo tyle Siły [Oparzenie], ile wynosi (Siła [Ładunek] tej jednostki - 1) (maks. 2)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
- jeżeli Licznik [Ładunek] tej jednostki wynosi 3 lub mniej, dodatkowo zyskuje 3  
[Przed Atakiem] zużywa maks. 15 Licznika [Ładunek] i zadaje +2% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 30%)  
[Koniec Ataku] jeżeli efekty przed atakiem zużyły 15 Licznika [Ładunek], zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Mikrochip Rejestracji Mieszkańców] lub [Spętanie], nakłada +2 Licznika [Oparzenie]  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] nakłada 1 [Mikrochip Rejestracji Mieszkańców]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

*Od ulepszenia 4:* Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] ta Umiejętność nakłada dodatkowo tyle Siły [Oparzenie], ile wynosi (Siła [Ładunek] tej jednostki - 1) (maks. 2)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 1) Licznika [Ładunek] (maks. 7)  
- jeżeli Licznik [Ładunek] tej jednostki wynosi 3 lub mniej, dodatkowo zyskuje 3  
[Przed Atakiem] zużywa maks. 15 Licznika [Ładunek] i zadaje +3% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 45%)  
[Koniec Ataku] jeżeli efekty przed atakiem zużyły 15 Licznika [Ładunek], zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Mikrochip Rejestracji Mieszkańców] lub [Spętanie], nakłada +2 Licznika [Oparzenie]  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

#### Erozja: Zameldowanie

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |          7 |         +7 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 3) Licznika [Ładunek] (maks. 10)  
[Przed Atakiem] zadaje +(Siła [Ładunek] tej jednostki + Licznik - 1)% obrażeń (maks. 20%)  
[Przy Zabiciu] zyskuje +4 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 1: [Przy Trafieniu] nakłada 1 [Mikrochip Rejestracji Mieszkańców]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 3) Licznika [Ładunek] (maks. 10)  
[Przed Atakiem] zadaje +((Siła [Ładunek] tej jednostki + Licznik - 1) x 2)% obrażeń (maks. 40%)  
[Przy Zabiciu]  
- zyskuje +4 Licznika [Ładunek]  
- następnej tury zyskuje 1 [Wzrost Obrażeń] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 2  
Moneta 1: [Przy Trafieniu] nakłada 1 [Mikrochip Rejestracji Mieszkańców]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Początek Monety] zużywa maks. 8 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] jeżeli ta Moneta zużyła Licznik [Ładunek], zadaje obrażenia Zazdrości równe (zużyty Licznik [Ładunek] x 5)% końcowych obrażeń tej Monety (min. 5%, maks. 40%)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Monety +1 przy spełnieniu poniższych warunków (maks. 3)  
- za każde 6 Siły [Oparzenie] na celu głównym  
- tyle, ile wynosi (Siła [Ładunek] tej jednostki - 1)  
[Przed Atakiem] zyskuje +(najwyższy Rezonans + 3) Licznika [Ładunek] (maks. 10)  
[Przed Atakiem] zadaje +((Siła [Ładunek] tej jednostki + Licznik - 1) x 3)% obrażeń (maks. 60%)  
[Przy Zabiciu]  
- zyskuje +4 Licznika [Ładunek]  
- następnej tury zyskuje 1 [Wzrost Obrażeń] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 3  
Moneta 1: [Przy Trafieniu] nakłada 2 [Mikrochip Rejestracji Mieszkańców]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Początek Monety] zużywa maks. 8 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] jeżeli ta Moneta zużyła Licznik [Ładunek], zadaje obrażenia Zazdrości równe (zużyty Licznik [Ładunek] x 5)% końcowych obrażeń tej Monety (min. 5%, maks. 40%)

#### Pasywka: Rozpatrzenie zgłoszenia meldunkowego

przy najwyższym Rezonansie 3+: przy trafieniu Umiejętnością, następnej tury nakłada 1 [Spętanie] na cel główny (1 raz na turę)  
  
przy 3+ Siły [Ładunek] następujące Podstawowe Umiejętności zadają +10% obrażeń:  
- Podstawowe Umiejętności zyskujące lub zużywające Licznik [Ładunek]  
- Podstawowe Umiejętności nakładające Siłę lub Licznik [Oparzenie] na wrogów
