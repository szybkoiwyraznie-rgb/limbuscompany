# Limbus Company — Sinclair: E.G.O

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

| Karta                 | Podtytuł                         |
| --------------------- | -------------------------------- |
| Gałąź Drzewa Poznania | Podstawowy Sprzęt E.G.O Sinclair |
| Nadchodzący Dzień     | Wyłączny Sprzęt E.G.O Sinclair   |
| Dożywotni Gulasz      | Wyłączny Sprzęt E.G.O Sinclair   |
| Latarnia              | Wyłączny Sprzęt E.G.O Sinclair   |
| 9:2                   | Wyłączny Sprzęt E.G.O Sinclair   |
| Głuche Zawodzenie     | Wyłączny Sprzęt E.G.O Sinclair   |
| Gwóźdź Klątwy         | Wyłączny Sprzęt E.G.O Sinclair   |
| Łzy Skażonej Krwi     | Wyłączny Sprzęt E.G.O Sinclair   |
| Harmony               | Wyłączny Sprzęt E.G.O Sinclair   |

## Karty

### Gałąź Drzewa Poznania
ZAYIN · Standard

*Podstawowy Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gdybym mógł odciąć to własnymi rękami…

#### Przebudzenie: Gałąź Drzewa Poznania

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         10 |        +15 |      1 |           +3 |    1 |
|          3 | Obżar. | Slash |         14 |        +15 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] nakłada 6 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] traci 10 SP

*Od ulepszenia 3:* Moneta 1: [Trafienie Awersem] nakłada 12 [Rozerwanie]  
Moneta 1: [Trafienie Awersem] traci 10 SP  
Moneta 1: [Trafienie Rewersem] odzyskuje 10 SP

*Od ulepszenia 4:* Moneta 1: [Trafienie Awersem] nakłada 12 [Rozerwanie]  
Moneta 1: [Trafienie Awersem] traci 10 SP. następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Trafienie Rewersem] zyskuje 10 SP. następnej tury zyskuje 1 [Ochrona]

#### Pasywka: Niestabilność

przy trafieniu Monetą inną stroną niż poprzednia Moneta tej samej Umiejętności, traci 5 SP i w tej turze zyskuje 1 [Wzrost Obrażeń] (maks. 3 razy na turę)

### Nadchodzący Dzień
TETH · Kalendarz Zagłady · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zmiażdżę cię…
- **Erozja E.G.O:** I ty stań się żywą ofiarą.

#### Przebudzenie: Nadchodzący Dzień

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −8 |      1 |           +1 |    1 |
|          3 | Gniew  | Hit |         28 |         −8 |      1 |           +1 |    1 |

*Od ulepszenia 1:* przy HP celu niższym niż 25%, zadaje +10% obrażeń  
Moneta 1: [Przy Zabiciu] odzyskuje HP równe 10% Maks. HP dla wszystkich sojuszników

*Od ulepszenia 3:* przy HP celu niższym niż 25%, zadaje +20% obrażeń  
Moneta 1: [Przy Zabiciu] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Zabiciu] odzyskuje HP równe 15% Maks. HP dla wszystkich sojuszników

*Od ulepszenia 4:* przy HP celu niższym niż 25%, zadaje +40% obrażeń  
Moneta 1: [Przy Zabiciu] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Zabiciu] odzyskuje HP równe 15% Maks. HP dla wszystkich sojuszników

#### Erozja: Nadchodzący Dzień

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −8 |      1 |           +1 |    1 |
|          3 | Gniew  | Hit |         28 |         −8 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy HP celu niższym niż 25%, +15% obrażeń  
Moneta 1: [Nieudane Zabicie] następnej tury zyskuje 10 [Krwawienie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy HP celu niższym niż 25%, +25% obrażeń  
Moneta 1: [Nieudane Zabicie] następnej tury zyskuje 10 [Krwawienie]  
Moneta 1: [Nieudane Zabicie] następnej tury zyskuje 3 [Wzrost Mocy Ataku]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy HP celu niższym niż 25%, +50% obrażeń  
Moneta 1: [Nieudane Zabicie] następnej tury zyskuje 10 [Krwawienie]  
Moneta 1: [Nieudane Zabicie] następnej tury zyskuje 3 [Wzrost Mocy Ataku]

#### Pasywka: Żywa ofiara

po pokonaniu wroga Umiejętnością Ataku lub Kontry, zyskuje 5 zasobów E.G.O odpowiadających Grzechowi tej Umiejętności.

### Dożywotni Gulasz
TETH · Bazylizupa · Season 1: Orientation [Hell’s Chicken]

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto o-ostateczny…! Uch, uaaa…
- **Erozja E.G.O:** Uff… trawienie… zakończone…

#### Przebudzenie: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         16 |         −8 |      1 |           −2 |    3 |
|          3 | Żądza  | Hit |         18 |         −8 |      1 |           −2 |    3 |
|          4 | Żądza  | Hit |         18 |         −8 |      1 |           −2 |    7 |
|          5 | Żądza  | Hit |         24 |         −8 |      1 |           −2 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
jeżeli celem jest sojusznik, zadaje zawsze 0 obrażeń  
Moneta 1: [Trafienie Awersem] jeżeli celem jest sojusznik, leczy HP celu o 5% Maks. HP tej jednostki  
Moneta 1: [Trafienie Rewersem] nakłada 7 Oparzenia; jeżeli celem jest sojusznik, następnej tury nakłada 2 [Pośpiech]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
jeżeli celem jest sojusznik, zadaje zawsze 0 obrażeń  
Moneta 1: [Trafienie Awersem] jeżeli celem jest sojusznik, leczy HP celu o 10% Maks. HP tej jednostki  
Moneta 1: [Trafienie Rewersem] nakłada 7 Oparzenia; jeżeli celem jest sojusznik, następnej tury nakłada 2 [Pośpiech] i 1 Wzmocnienia Zasobów E.G.O

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
jeżeli celem jest sojusznik, zadaje zawsze 0 obrażeń  
Moneta 1: [Trafienie Awersem] jeżeli celem jest sojusznik, leczy HP celu o 10% Maks. HP tej jednostki  
Moneta 1: [Trafienie Rewersem] nakłada 7 Oparzenia; jeżeli celem jest sojusznik, następnej tury nakłada 2 [Pośpiech] i 1 Wzmocnienia Zasobów E.G.O

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje cel z najniższym aktualnym HP  
wymagany zasób E.G.O Obżarstwa do użycia tej Umiejętności wynosi 0  
jeżeli celem jest sojusznik, zadaje zawsze 0 obrażeń i nie uruchamia Umiejętności Obrony (wliczając Umiejętności Obrony zdolne do Starcia)  
[Przegrane Starcie] Moc Bazowa -8  
[Koniec Ataku] jeżeli ta Umiejętność trafiła sojusznika, odzyskuje SP równe liczbie sojuszników wskazanych celami tej Umiejętności  
[Koniec Ataku] odzyskuje HP równe (5 x liczba sojuszników wskazanych celami tej Umiejętności)% Maks. HP tej jednostki (min. 5%, maks. 20%)  
[Koniec Ataku] następnej tury zyskuje 1 [Zysk Zasobów E.G.O +] i 2 [Pośpiech]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] jeżeli celem jest sojusznik,  
Moneta 1: - leczy HP celu równe (5 x liczba sojuszników wskazanych celami tej Umiejętności)% Maks. HP tej jednostki (maks. 20%)  
Moneta 1: - następnej tury nakłada 1 [Zysk Zasobów E.G.O +] i 2 [Pośpiech]  
Moneta 1: [Trafienie Rewersem] nakłada 7 [Oparzenie]

#### Erozja: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         20 |        −12 |      1 |           +1 |    3 |
|          3 | Żądza  | Hit |         24 |        −12 |      1 |           +1 |    3 |
|          5 | Żądza  | Hit |         28 |        −12 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
  
[Przed Atakiem] zużywa 3 losowe zasoby E.G.O, by zwiększyć obrażenia o 10%  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
  
[Przed Atakiem] zużywa 3 losowe zasoby E.G.O, by zwiększyć obrażenia o 20%  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Oparzenia

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP  
  
[Przed Atakiem] zużywa 3 losowe zasoby E.G.O, by zwiększyć obrażenia o 30%  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Oparzenia

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje cel z najniższym aktualnym HP  
wymagany zasób E.G.O Obżarstwa do użycia tej Umiejętności wynosi 0  
[Przegrane Starcie] Moc Bazowa -12  
[Przed Atakiem] zadaje +15% obrażeń za każde 4 (suma Siły [Oparzenie] wszystkich celów ataku) (maks. 60%)  
[Przed Atakiem] zużywa maks. 3 najbardziej posiadanych zasobów E.G.O i zadaje +10% obrażeń za każdy 1 zużyty zasób E.G.O (maks. 30%)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] [Oparzenie] 2 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada +2 Licznika [Oparzenie]  
Moneta 1: [Trafienie bez Pęknięcia] jeżeli zużyto zasób E.G.O przez efekt tej Umiejętności, zadaje obrażenia Żądzy równe 50% końcowych obrażeń tej Monety

#### Pasywka: Wytrysk gulaszu

przy trafieniu Reszką, jeżeli celem jest wróg, nakłada 1 Oparzenia

#### Pasywka: Wytrysk gulaszu (wersja rozszerzona)

*Skrót: przy trafieniu Reszką nakłada [Oparzenie] na cel. odzyskuje lub traci SP; albo zadaje więcej obrażeń*

przy trafieniu Reszką, jeżeli celem jest wróg, nakłada 1 [Oparzenie]  
  
przy użyciu Podstawowych Umiejętności Ataku nakładających Siłę lub Licznik [Oparzenie] na wrogów,  
  
- dla Umiejętności z Monetą Plus:  
· przy SP niższym niż 40 odzyskuje 4 SP  
· przy SP 40 lub wyższym zadaje +10% obrażeń  
  
- dla Umiejętności z Monetą Minus:  
· przy SP wyższym niż -25 traci 4 SP (ten efekt nie obniża SP tej jednostki poniżej -40)  
· przy SP -25 lub niższym zadaje +10% obrażeń

### Latarnia
HE · Wróżkowa Latarnia · Standard

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zetnę pana… razem z drzewami.
- **Erozja E.G.O:** Wchodząc do lasu… trzeba było uważać!

#### Przebudzenie: Latarnia

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         18 |         +6 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 3 Rozerwania  
Moneta 1: [Przy Trafieniu] leczy 2 sojuszników z najniższym aktualnym procentem HP o 10% Maks. HP.

*Od ulepszenia 3:* [Przed Atakiem] przy własnym HP niższym niż 50%, Waga Ataku +1  
Moneta 1: [Trafienie Awersem] Nakłada 3 Rozerwania  
Moneta 1: [Przy Trafieniu] leczy 2 sojuszników z najniższym aktualnym procentem HP o 12% Maks. HP.

*Od ulepszenia 4:* [Przed Atakiem] przy własnym HP niższym niż 50%, Waga Ataku +2  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 1: [Przy Trafieniu] leczy 2 sojuszników z najniższym aktualnym procentem HP o 15% Maks. HP.

#### Erozja: Latarnia

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         30 |        −12 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
Moneta 1: [Trafienie Rewersem] nakłada +2 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] leczy własne HP o 30% zadanych obrażeń

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
[Przed Atakiem] przy własnym HP niższym niż 50%, Waga Ataku +1  
Moneta 1: [Trafienie Rewersem] nakłada +3 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spadek Poziomu Obrony]  
Moneta 1: [Przy Trafieniu] leczy własne HP o 50% zadanych obrażeń

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najwyższym HP  
[Przed Atakiem] przy własnym HP niższym niż 50%, Waga Ataku +2  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 3  
Moneta 1: [Przy Trafieniu] nakłada 5 [Spadek Poziomu Obrony]  
Moneta 1: [Przy Trafieniu] leczy własne HP o 50% zadanych obrażeń

#### Pasywka: Wróżkowa przynęta

po pokonaniu wroga atakującego tę jednostkę jako cel główny, na początku walki leczy HP o (3 + (Rezonans Absolutny Obżarstwa))% Maks. HP

### 9:2
HE · Prorok ze Skóry · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tu jest też zapisana twoja słabość… O, tutaj!
- **Erozja E.G.O:** Zguba, zagłada, zguba…! @#()*!%&#@&(!*)

#### Przebudzenie: 9:2

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         26 |        −10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 4 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* [Przed Atakiem] przy 4+ (Rezonansie Żądzy) Waga Ataku +1  
Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 4 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 4:* [Przed Atakiem] przy 4+ (Rezonansie Żądzy) Waga Ataku +1  
[Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 4 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Trafienie Rewersem] jeżeli cel ma 10+ [Oparzenie], następnej tury nakłada 1 Redukcji Mocy Ataku i 1 Redukcji Mocy Obrony

#### Erozja: 9:2

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         33 |        −16 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy 4+ (Rezonansie Żądzy) Waga Ataku +1  
Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Trafienie Rewersem] jeżeli cel ma 10+ [Oparzenie], następnej tury nakłada 1 Kruchości Żądzy

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy 4+ (Rezonansie Żądzy) Waga Ataku +1  
[Przed Atakiem] przy 4+ (najwyższym Rezonansie Absolutnym Żądzy) dodatkowo Waga Ataku +1  
Moneta 1: [Przy Trafieniu] jeżeli cel nie ma [Oparzenie], nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Trafienie Rewersem] jeżeli cel ma 10+ [Oparzenie], następnej tury nakłada 2 Kruchości Żądzy

#### Pasywka: Proroctwo zguby

przy trafieniu Orłem Umiejętnością Żądzy, zadaje 4 obrażeń SP sobie i celowi.  
(nie działa wobec celów będących jednostkami bez SP)  
po pokonaniu wroga Umiejętnością Żądzy, zyskuje 5 zasobów E.G.O Żądzy

### Głuche Zawodzenie
ZAYIN · Zapłakana Ropucha · Standard

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gdybym mógł zebrać cały smutek i wszystkie łzy, i wypłakać je za nich…

#### Przebudzenie: Głuche Zawodzenie

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         16 |         +8 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
Moneta 1: [Koniec Ataku] nakłada Tarczę równą 10% Maks. HP tej jednostki na siebie i 1 sojusznika z najniższym aktualnym HP oraz nakłada 2 [Pękająca Bańka]  
Moneta 1: - przy najwyższym Rezonansie 4+ nakłada na 1 dodatkowego sojusznika  
Moneta 1: - jeżeli wskazana jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Koniec Ataku] nakłada Tarczę równą 14% Maks. HP tej jednostki na siebie i 1+(najwyższy Rezonans - 2) sojuszników z najniższym aktualnym HP oraz nakłada 2 [Pękająca Bańka] (maks. liczba innych sojuszników zyskujących [Pękająca Bańka]: 3)  
Moneta 1: - jeżeli wskazana jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
Moneta 1: [Koniec Ataku] nakłada Tarczę równą 20% Maks. HP tej jednostki na siebie i 1+(najwyższy Rezonans - 2) sojuszników z najniższym aktualnym HP oraz nakłada 2 [Pękająca Bańka] (maks. liczba innych sojuszników zyskujących [Pękająca Bańka]: 3)  
Moneta 1: - jeżeli wskazana jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"

#### Erozja: Głuche Zawodzenie

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         24 |         −8 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
[Przed Atakiem] następnej tury zyskuje 5 [Wartość Prowokacji] na tym Slocie Umiejętności  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie]  
Moneta 1: [Koniec Ataku] nakłada na siebie Tarczę równą (15 + najwyższy Rezonans x 2.5)% Maks. HP tej jednostki i zyskuje 2 [Pękająca Bańka]. (maks. 25%)  
Moneta 1: - jeżeli ta jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „zyskuje 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 10 [Wartość Prowokacji] na tym Slocie Umiejętności  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie]  
Moneta 1: [Koniec Ataku] nakłada na siebie Tarczę równą (18 + najwyższy Rezonans x 3)% Maks. HP tej jednostki i zyskuje 2 [Pękająca Bańka]. (maks. 30%)  
Moneta 1: - jeżeli ta jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] następnej tury zyskuje 10 [Wartość Prowokacji] na tym Slocie Umiejętności  
Moneta 1: [Przy Trafieniu] nakłada 2 [Zatonięcie] i 3 Licznika [Zatonięcie]  
Moneta 1: [Koniec Ataku] nakłada na siebie Tarczę równą (20 + najwyższy Rezonans x 5)% Maks. HP tej jednostki i zyskuje 2 [Pękająca Bańka]. (maks. 40%)  
Moneta 1: - jeżeli ta jednostka ma już [Pękająca Bańka], zmienia wartość [Pękająca Bańka] na 2  
Moneta 1: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [Pękająca Bańka]" i „zmienia wartość [Pękająca Bańka] na 3"  
Moneta 1: - przy Rezonansie Przygnębienia 4+ dodatkowo nakłada na siebie Tarczę równą 10% Maks. HP tej jednostki

#### Pasywka: Film łzowy

na początku tury, gdy na tej jednostce działa Tarcza, zyskuje 1 [Ochrona]  
gdy na tej jednostce działa [Pękająca Bańka], dodatkowo zyskuje 1 [Ochrona]

### Gwóźdź Klątwy
TETH · Obolały Miś · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Niech pan też da się przebić. I poczuje, jak to jest, gdy ktoś rzuca na pana klątwę…
- **Erozja E.G.O:** Rozdarłem! To teraz trzeba zszyć! Hi, hi… Chodź tu!

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |          7 |         +6 |      2 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |          9 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Awersem] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
- dodatkowo nakłada 1 [Klątwa] za każde 3 negatywnych efektów na celu innych niż [Klątwa] i [Gwóźdź] (maks. 2)  
Moneta 2: [Przy Trafieniu] nakłada 2 [Gwóźdź]

*Od ulepszenia 3:* [Przed Atakiem] przy Rezonansie Zazdrości 4+ (wliczając tę Umiejętność), Waga Ataku +1  
[Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Awersem] nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
- dodatkowo nakłada 1 [Klątwa] za każde 3 negatywnych efektów na celu innych niż [Klątwa] i [Gwóźdź] (maks. 2)  
Moneta 2: [Przy Trafieniu] nakłada 3 [Gwóźdź]  
Moneta 2: [Trafienie Awersem] następnej tury nakłada 2 [Spętanie] (1 raz na turę)

*Od ulepszenia 4:* [Przed Atakiem] za każde 3 Rezonansu Zazdrości (wliczając tę Umiejętność), Waga Ataku +1 (maks. 2)  
[Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Awersem] nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Klątwa]  
- dodatkowo nakłada 1 [Klątwa] za każde 2 negatywnych efektów na celu innych niż [Klątwa] i [Gwóźdź] (maks. 2)  
Moneta 2: [Przy Trafieniu] nakłada 3 [Gwóźdź]  
Moneta 2: [Przy Trafieniu] jeżeli cel ma 4+ [Klątwa], nakłada 1 [Spadek Mocy Starcia] (1 raz na turę)  
Moneta 2: [Trafienie Awersem] następnej tury nakłada 2 [Spętanie] (1 raz na turę)

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |         −6 |      2 |           +2 |    3 |
|          4 | Zazdrość | Penetrate |         25 |         −6 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Rewersem] nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 4 [Klątwa]  
Moneta 2: [Przy Trafieniu] nakłada 2 [Gwóźdź]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Rewersem] nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 4 [Klątwa]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Gwóźdź]  
Moneta 2: [Trafienie Rewersem] następnej tury nakłada 2 [Spętanie] (1 raz na turę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] jeżeli cel ma [Klątwa], natychmiast uruchamia jego efekt 2 razy i zmniejsza [Klątwa] o 2  
Moneta 1: [Trafienie Rewersem] nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] nakłada 4 [Klątwa]  
Moneta 2: [Przy Trafieniu] nakłada 3 [Gwóźdź]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Zazdrości 4+ (wliczając tę Umiejętność), nakłada 1 [Spadek Mocy Starcia] (1 raz na turę)  
Moneta 2: [Trafienie Rewersem] następnej tury nakłada 2 [Spętanie] (1 raz na turę)  
Moneta 2: [Trafienie Rewersem] następnej tury nakłada 2 [Spadek Poziomu Obrony] (1 raz na turę)

#### Pasywka: Przywarta skóra

Początek walki: jeżeli ta jednostka ma nałożony negatywny efekt, zyskuje 1 [Wzrost Mocy Starcia] i 1 [Wzrost Mocy Obrony]  
- zyskuje 1 [Ochrona] za każde 3 negatywnych efektów na sobie (maks. 2)

### Łzy Skażonej Krwi
WAW · Yinglong · Season 6: Zàng Huā Yín

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Choć do nieba już nie wstąpię… żeby pana objąć - w dół, bez końca.
- **Erozja E.G.O:** Za pańskie grzechy… ta ziemia nie wymierzy kary. Proszę zamknąć oczy i przyjąć karę, jaką nakazało niebo.

#### Przebudzenie: Łzy Skażonej Krwi [汚血泣淚]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |          8 |         +6 |      2 |           +0 |    5 |

*Od ulepszenia 1:* [Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje tyle [Igła Pogrzebania Kwiatów [埋花針]], ile wynosi Rezonans Obżarstwa (maks. 5)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

*Od ulepszenia 3:* przy 6+ [Igła Pogrzebania Kwiatów [埋花針]] Moc Monety +1  
[Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje tyle [Igła Pogrzebania Kwiatów [埋花針]], ile wynosi Rezonans Obżarstwa (maks. 5)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

*Od ulepszenia 4:* Moc Monety +1 za każde 6 [Igła Pogrzebania Kwiatów [埋花針]] na tej jednostce (maks. 3)  
[Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje tyle [Igła Pogrzebania Kwiatów [埋花針]], ile wynosi Rezonans Obżarstwa (maks. 5)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: zadaje +1% obrażeń za każde 2% brakującego HP (maks. 40%)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

#### Erozja: Łzy Skażonej Krwi [汚血泣淚]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Penetrate |         20 |         −8 |      2 |           +2 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje (Rezonans Obżarstwa + 4) [Igła Pogrzebania Kwiatów [埋花針]] (maks. 10)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy 10+ [Igła Pogrzebania Kwiatów [埋花針]] Moc Bazowa +1  
[Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje (Rezonans Obżarstwa + 4) [Igła Pogrzebania Kwiatów [埋花針]] (maks. 10)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Bazowa +1 za każde 10 [Igła Pogrzebania Kwiatów [埋花針]] na tej jednostce (maks. 2)  
[Początek Walki] zyskuje [Zakaz [不許]]  
[Przed Atakiem] zyskuje (Rezonans Obżarstwa + 4) [Igła Pogrzebania Kwiatów [埋花針]] (maks. 10)  
[Przed Atakiem] otrzymuje (posiadane [Igła Pogrzebania Kwiatów [埋花針]] x 2) obrażeń HP  
- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 2: zadaje +1% obrażeń za każde 2% brakującego HP (maks. 40%)  
Moneta 2: [Przy Trafieniu] jeżeli aktualne HP tej jednostki jest poniżej 30% Maks. HP albo [Igła Pogrzebania Kwiatów [埋花針]] wynosi 20, ponownie używa tej Monety (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] zużywa całe własne HP, by zadawać +20% obrażeń tą Monetą (1 raz na turę)

#### Pasywka: Płacz łzami [泣淚]

- na koniec tury, jeżeli ta jednostka miała negatywny efekt albo straciła HP lub SP, odzyskuje 5 SP.  
- jeżeli ta jednostka lub sojusznik został pokonany, następnej tury nakłada 1 [Wrażliwość] na wszystkich wrogów (maks. 1 raz na turę)

### Harmony
HE · Śpiewająca Maszyna · Walpurgisnacht - VIII

*Wyłączny Sprzęt E.G.O Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę chwilę wytrzymać, choć boli…! Zapewniam, nic nie tworzy tak wspaniałej muzyki jak człowiek… nic!
- **Aktywacja E.G.O:** Proszę chwilę wytrzymać, choć boli…!
- **Aktywacja E.G.O:** Zapewniam, nic nie tworzy tak wspaniałej muzyki jak człowiek… nic!
- **Erozja E.G.O:** Bliżej, jeszcze trochę… Ha, ha, tak! Akord nonowy z tego krzyku! Najwspanialsza… harmonia.
- **Erozja E.G.O:** Bliżej, jeszcze trochę…
- **Erozja E.G.O:** Ha, ha, tak! Akord nonowy z tego krzyku!
- **Erozja E.G.O:** Najwspanialsza… harmonia.

#### Przebudzenie: Harmony

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |          6 |         +2 |      3 |           +2 |    3 |

*Od ulepszenia 1:* Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 6)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 10%)  
zadaje -50% obrażeń celom pobocznym  
[Przy Zabiciu Celu] wszyscy sojusznicy następnej tury zyskują 2 [Rytm] (1 raz na Umiejętność)  
[Koniec Ataku] odzyskuje 8 SP dla (1 + najwyższy Rezonans) sojuszników z najniższym SP innych niż ta jednostka (maks. 4 jednostki)  
[Koniec Ataku] przez 2 tury traci 8 SP na koniec walki  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Trafienie Awersem] przy HP 10% lub wyższym, otrzymuje 4 ~ 8 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 [Rytm] (1 raz na Monetę)

*Od ulepszenia 3:* Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 8)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 15%)  
zadaje -50% obrażeń celom pobocznym  
[Przy Zabiciu Celu] wszyscy sojusznicy następnej tury zyskują 2 [Rytm] (1 raz na Umiejętność)  
[Koniec Ataku] odzyskuje 10 SP dla (1 + najwyższy Rezonans) sojuszników z najniższym SP innych niż ta jednostka (maks. 4 jednostki)  
[Koniec Ataku] przez 2 tury traci 8 SP na koniec walki  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Trafienie Awersem] przy HP 10% lub wyższym, otrzymuje 4 ~ 8 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 ~ 2 [Rytm] (1 raz na Monetę)

*Od ulepszenia 4:* Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 10)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 20%)  
zadaje -50% obrażeń celom pobocznym  
[Przy Zabiciu Celu] wszyscy sojusznicy następnej tury zyskują 2 [Rytm] (1 raz na Umiejętność)  
[Koniec Ataku] odzyskuje 12 SP dla (1 + najwyższy Rezonans) sojuszników z najniższym SP innych niż ta jednostka (maks. 4 jednostki)  
[Koniec Ataku] przez 2 tury traci 8 SP na koniec walki  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Trafienie Awersem] przy HP 10% lub wyższym, otrzymuje 4 ~ 8 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 ~ 3 [Rytm] (1 raz na Monetę)

#### Erozja: Harmony

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         14 |         −2 |      3 |           +4 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 6)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 10%)  
zadaje -50% obrażeń celom pobocznym  
[Przed Atakiem] zyskuje Wagę Ataku równą (najwyższy Rezonans / 2) (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
[Koniec Ataku] odzyskuje 10 SP dla 4 sojuszników z najniższym SP innych niż ta jednostka  
[Koniec Ataku] wszyscy sojusznicy następnej tury zyskują 2 [Rytm], 1 [Wzrost Obrażeń Gniewu], 1 [Wzrost Obrażeń Żądzy], 1 [Wzrost Obrażeń Zazdrości], 1 [Wrażliwość]  
- jeżeli cel został pokonany, uruchamia powyższy efekt jeszcze raz  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] przy HP 10% lub wyższym, otrzymuje 10 ~ 20 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety, jeżeli suma HP zużytego przez ten efekt jest niższa niż 50 (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 [Rytm] (1 raz na Monetę)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 8)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 15%)  
zadaje -50% obrażeń celom pobocznym  
[Przed Atakiem] zyskuje Wagę Ataku równą (najwyższy Rezonans / 2) (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
[Koniec Ataku] odzyskuje 12 SP dla 4 sojuszników z najniższym SP innych niż ta jednostka  
[Koniec Ataku] wszyscy sojusznicy następnej tury zyskują 2 [Rytm], 1 [Wzrost Obrażeń Gniewu], 1 [Wzrost Obrażeń Żądzy], 1 [Wzrost Obrażeń Zazdrości], 1 [Wrażliwość]  
- jeżeli cel został pokonany, uruchamia powyższy efekt jeszcze raz  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] przy HP 10% lub wyższym, otrzymuje 10 ~ 20 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety, jeżeli suma HP zużytego przez ten efekt jest niższa niż 50 (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 ~ 2 [Rytm] (1 raz na Monetę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walki +1 za każde 2 (suma [Krwawienie] i [Oparzenie]) na celu głównym (maks. 10)  
zadaje więcej obrażeń w zależności od brakującego HP (maks. 20%)  
zadaje -50% obrażeń celom pobocznym  
[Przed Atakiem] zyskuje Wagę Ataku równą (najwyższy Rezonans / 2) (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] -2 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -6)  
[Koniec Ataku] odzyskuje 15 SP dla 4 sojuszników z najniższym SP innych niż ta jednostka  
[Koniec Ataku] wszyscy sojusznicy następnej tury zyskują 2 [Rytm], 1 [Wzrost Obrażeń Gniewu], 1 [Wzrost Obrażeń Żądzy], 1 [Wzrost Obrażeń Zazdrości], 1 [Wrażliwość]  
- jeżeli cel został pokonany, uruchamia powyższy efekt jeszcze raz  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] przy HP 10% lub wyższym, otrzymuje 10 ~ 20 obrażeń HP (1 raz na Monetę)  
- po czym ponownie używa tej Monety, jeżeli suma HP zużytego przez ten efekt jest niższa niż 50 (maks. 4 razy na Umiejętność)  
- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] 1 losowy sojusznik następnej tury zyskuje 1 ~ 3 [Rytm] (1 raz na Monetę)

#### Pasywka: To… był naprawdę rytm

na początku tury zyskuje 2 [Rytm]  
  
po pokonaniu celu ta jednostka odzyskuje 5% HP i 5 SP (1 raz na turę)  
- jeżeli cel został pokonany Umiejętnością E.G.O „Harmony”, ten efekt leczy podwójną ilość  
  
na koniec tury, jeżeli ta jednostka straciła SP w tej turze, odzyskuje (4 + suma Siły [Oparzenie] i [Krwawienie] wszystkich wrogów / 10) SP (maks. 10, zaokrąglone w dół)
