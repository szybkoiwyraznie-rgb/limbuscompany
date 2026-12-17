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
| Wbity Harpun               | Podstawowe E.G.O Ishmael      |
| Różowe Pożądanie           | Wyłączny Sprzęt E.G.O Ishmael |
| Gwiazda Płomiennego Kwiatu | Wyłączny Sprzęt E.G.O Ishmael |
| Capote                     | Wyłączny Sprzęt E.G.O Ishmael |
| Ślepa Obsesja              | Wyłączny Sprzęt E.G.O Ishmael |
| Trzepot Skrzydeł           | Wyłączny Sprzęt E.G.O Ishmael |
| Minione Dni                | Wyłączny Sprzęt E.G.O Ishmael |
| Świąteczny Koszmar         | Wyłączny Sprzęt E.G.O Ishmael |
| Śmiertelna Stonoga         | Wyłączny Sprzęt E.G.O Ishmael |
| Elegia Fal                 | Wyłączny Sprzęt E.G.O Ishmael |
| Łzy Skażonej Krwi          | Wyłączny Sprzęt E.G.O Ishmael |

## Karty

### Wbity Harpun
ZAYIN · Standard

*Podstawowe E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ten drań… na pewno wciąż żyje.
- **Aktywacja E.G.O:** Mój własny sposób na żeglugę…

#### Przebudzenie: Wbity Harpun

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         15 |         +4 |      1 |           −4 |    1 |
|          3 | Przygnębienie | Hit |         19 |         +4 |      1 |           −4 |    1 |

*Od ulepszenia 1:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Spętanie] następnej tury  
Moneta 1: [Trafienie Awersem] Nakłada 1 [Drżenie]

*Od ulepszenia 3:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 6 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]

*Od ulepszenia 4:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 6 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

#### Pasywka: Przymus

jeżeli szansa wygranej Walki jest korzystna lub lepsza, Moc Walce +2. jeżeli szansa wygranej Walki jest niekorzystna lub gorsza, Moc Walce -2

### Różowe Pożądanie
TETH · Różowe Trzewiki · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zanim pochłonie mnie rozkosz…
- **Erozja E.G.O:** Hyhy! Owinąć to… i posiąść.

#### Przebudzenie: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         26 |        −13 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         29 |        −13 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 4 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] nakłada 2 [Paraliż]

*Od ulepszenia 3:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 7 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu

*Od ulepszenia 4:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Przy Trafieniu] nakłada 10 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania

#### Erozja: Różowe Pożądanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         16 |         +9 |      1 |           +0 |    1 |
|          3 | Żądza  | Penetrate |         19 |         +9 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] nakłada 4 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] nakłada 2 [Paraliż]  
Moneta 1: [Trafienie Awersem] nakłada 4 [Spętanie] następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] nakłada 7 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] Nakłada 3 Paraliżu  
Moneta 1: [Przy Trafieniu] nakłada 4 [Spętanie] następnej tury

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najwyższą Szybkością  
Moneta 1: [Przy Trafieniu] nakłada 10 zmniejszenia Poziomu Ataku  
Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Przy Trafieniu] nakłada 5 [Spętanie] następnej tury

#### Pasywka: Różowe wstążki

przy wygranej Walce nakłada 1 [Różowe wstążki]

### Gwiazda Płomiennego Kwiatu
HE · Ćma Płomiennego Kwiatu · Standard

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie poprowadzę pana… ale mogę ciepło pana objąć.
- **Erozja E.G.O:** Widzi pan? Jak się szamotałam, chcąc spłonąć razem ze światem…

#### Przebudzenie: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Penetrate |         14 |        +22 |      1 |           +3 |    1 |
|          3 | Gniew  | Penetrate |         19 |        +22 |      1 |           +3 |    1 |
|          4 | Gniew  | Penetrate |         19 |        +22 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: nakłada Oparzenie równe (Rezonansu Gniewu / 2)  
Moneta 1: [Trafienie Awersem] nakłada 3 Oparzenia na 3 losowych wrogów

*Od ulepszenia 3:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Trafienie Awersem] podnosi Próg Przełamania o wartość 40% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada Oparzenie równe Rezonansowi Gniewu  
Moneta 1: [Trafienie Awersem] nakłada 3 Oparzenia na 3 losowych wrogów

*Od ulepszenia 4:* Atakuje najdalszy cel (tylko w zwykłych walkach)  
Moneta 1: [Trafienie Awersem] podnosi Próg Przełamania o wartość 40% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] nakłada Oparzenie równe Rezonansowi Gniewu  
Moneta 1: [Koniec Ataku Awersem] nakłada 5 Oparzenia na 3 losowych wrogów

#### Erozja: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         36 |        −22 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         41 |        −22 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         41 |        −22 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] traci HP równe 10% Maks. HP  
Moneta 1: [Przy Trafieniu] nakłada Oparzenie równe Rezonansowi Gniewu na wszystkich jednostek

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] traci HP równe 10% Maks. HP  
Moneta 1: [Przy Trafieniu] nakłada Oparzenie równe (Rezonansu Gniewu x 2) na wszystkich jednostek  
Moneta 1: [Przy Trafieniu] podnosi Próg Przełamania o wartość 60% zadanych obrażeń

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] traci HP równe 10% Maks. HP  
Moneta 1: [Koniec Ataku] nakłada Oparzenie równe (Rezonansu Gniewu x 2) na wszystkich jednostek  
Moneta 1: [Przy Trafieniu] podnosi Próg Przełamania o wartość 60% zadanych obrażeń

#### Pasywka: Deszcz iskier

przy trafieniu, jeżeli cel ma [Oparzenie], nakłada 1 Oparzenia na 3 losowych wrogów

### Capote
TETH · Spiżowy Byk · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę bardzo… tędy!
- **Erozja E.G.O:** To tędy… a, może tam?

#### Przebudzenie: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         17 |         +7 |      1 |           +0 |    1 |
|          3 | Gniew  | Hit |         20 |         +7 |      1 |           +0 |    1 |
|          4 | Gniew  | Hit |         20 |         +7 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Koniec Ataku] następnej tury nakłada 1 zwiększenia zadawanych obrażeń od Gniewu na wszystkich sojuszników  
Moneta 1: [Przy Trafieniu] Nakłada 3 Oparzenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 7 obrażeń SP

*Od ulepszenia 3:* [Koniec Ataku] następnej tury nakłada 1 zwiększenia zadawanych obrażeń od Gniewu na wszystkich sojuszników  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 15 obrażeń SP

#### Erozja: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −7 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         27 |         −7 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         27 |         −7 |      1 |           +3 |    4 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] następnej tury nakłada 1 Kruchości Gniewu i zwiększenia obrażeń od Gniewu wszystkim jednostkom  
Moneta 1: [Przy Trafieniu] Nakłada 3 Oparzenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 7 obrażeń SP  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] następnej tury nakłada 1 Kruchości Gniewu i zwiększenia obrażeń od Gniewu wszystkim jednostkom  
Moneta 1: [Przy Trafieniu] nakłada 5 Oparzenia  
Moneta 1: [Przy Trafieniu] zadaje celowi 15 obrażeń SP  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 2; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +2 Licznika [Oparzenie] na 3 losowych jednostek

#### Pasywka: Dobicie wśród wiwatów

przy atakowaniu celu z HP niższym niż 30% Umiejętności Grzechu Gniewu zadają +20% obrażeń

### Ślepa Obsesja
WAW · Mętny Nurt Pożerający Sny · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Cała załoga, kurs na migoczące światła. Fale… roztrzaskają wszystko.
- **Erozja E.G.O:** Do morza, do morza. Porzucić statek, wszyscy w dół. Tam, w tę lśniącą głębię!

#### Przebudzenie: Ślepa Obsesja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         20 |        +10 |      1 |           +0 |    5 |
|          4 | Pycha  | Penetrate |         20 |        +15 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Koniec Ataku] odzyskuje 15 SP dla 4 sojuszników z najniższym SP  
Moneta 1: [Trafienie Awersem] zyskuje +3 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 1 Licznika Równowagi na 1 losowego sojusznika

*Od ulepszenia 3:* [Koniec Ataku] odzyskuje 20 SP dla 4 sojuszników z najniższym SP  
Moneta 1: [Trafienie Awersem] Zyskuje +4 Licznika Ładunku  
Moneta 1: [Przy Trafieniu] nakłada 1 Licznika Równowagi na 1 losowego sojusznika  
Moneta 1: [Koniec Ataku Awersem] nakłada 1 [Wzrost Mocy Przebicia] i 1 [Wzrost Obrażeń] na 4 sojuszników z najwyższym SP

*Od ulepszenia 4:* [Koniec Ataku] odzyskuje 25 SP dla 4 sojuszników z najniższym SP  
Moneta 1: [Przy Trafieniu] zyskuje +6 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] nakłada 2 Licznika Równowagi na 1 losowego sojusznika  
Moneta 1: [Koniec Ataku] nakłada 2 [Wzrost Mocy Przebicia] i 2 [Wzrost Obrażeń] na 4 sojuszników z najwyższym SP

#### Erozja: Ślepa Obsesja

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         30 |        −10 |      1 |           +0 |    5 |
|          4 | Pycha  | Penetrate |         35 |        −10 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] zyskuje 1 Równowagi i +1 Licznika Równowagi  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Pychy w tej i następnej turze

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Trafienie Rewersem] odzyskuje HP równe 3% Maks. HP  
Moneta 1: [Przy Trafieniu] zyskuje 1 Równowagi i +1 Licznika Równowagi  
Moneta 1: [Przy Trafieniu] nakłada 2 Kruchości Pychy w tej i następnej turze  
Moneta 1: [Koniec Ataku Rewersem] nakłada 2 zwiększenia zadawanych obrażeń w tej i następnej turze na 4 sojuszników z najniższym SP

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 3% Maks. HP  
Moneta 1: [Przy Trafieniu] zyskuje 1 Równowagi i +1 Licznika Równowagi  
Moneta 1: [Przy Trafieniu] nakłada 3 Kruchości Pychy w tej i następnej turze  
Moneta 1: [Koniec Ataku] nakłada 2 zwiększenia zadawanych obrażeń w tej i następnej turze na 4 sojuszników z najniższym SP

#### Pasywka: Zuchwały rejs

na koniec tury nakłada 5 Zatonięcia na 1 innego sojusznika z najniższym HP, a następnej tury nakłada 1 [Pośpiech] i 3 [Wzrost Poziomu Ataku]

### Trzepot Skrzydeł
HE · Święto Wróżek · Walpurgisnacht - III

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No właśnie. Proszę siedzieć spokojnie. Pokaleczone mięso… jest niesmaczne.
- **Erozja E.G.O:** Podejrzewałeś mnie, tak…? Kto chowa w sercu takie podłe myśli…!

#### Przebudzenie: Trzepot Skrzydeł

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |          3 |         +7 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] odzyskuje HP równe 15% Maks. HP  
Moneta 2: [Trafienie Awersem] traci 1~2 SP  
Moneta 2: [Trafienie Awersem] używa tej Monety ponownie (maks. 5 razy na Umiejętność)  
Moneta 2: [Przy Trafieniu] odzyskuje HP równe 4~8% zadanych obrażeń  
Moneta 2: [Przy Trafieniu] nakłada 1 [Wrażliwość na Obżarstwo]  
Moneta 2: [Przy Trafieniu] nakłada 1~3 [Krwawienie]

*Od ulepszenia 3:* jeżeli leczenie z efektu tej Umiejętności przekracza Maks. HP tej jednostki, nadwyżkę leczenia kieruje zamiast tego na 1 sojusznika z najniższym procentem HP  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 18% Maks. HP  
Moneta 2: [Trafienie Awersem] traci 1~2 SP  
Moneta 2: [Trafienie Awersem] używa tej Monety ponownie (maks. 5 razy na Umiejętność)  
Moneta 2: [Przy Trafieniu] odzyskuje HP równe 6~10% zadanych obrażeń  
Moneta 2: [Przy Trafieniu] nakłada 1 [Wrażliwość na Obżarstwo]  
Moneta 2: [Przy Trafieniu] nakłada 1~3 [Krwawienie]

*Od ulepszenia 4:* jeżeli leczenie z efektu tej Umiejętności przekracza Maks. HP tej jednostki, nadwyżkę leczenia kieruje zamiast tego na 1 sojusznika z najniższym procentem HP  
Moneta 1: [Przy Trafieniu] odzyskuje HP równe 20% Maks. HP  
Moneta 2: [Trafienie Awersem] traci 1~2 SP  
Moneta 2: [Trafienie Awersem] używa tej Monety ponownie (maks. 5 razy na Umiejętność)  
Moneta 2: [Przy Trafieniu] odzyskuje HP równe 8~12% zadanych obrażeń  
Moneta 2: [Przy Trafieniu] nakłada 1 [Wrażliwość na Obżarstwo]  
Moneta 2: [Przy Trafieniu] nakłada 1~4 [Krwawienie]

#### Erozja: Trzepot Skrzydeł

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         39 |        −24 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP Rdzenia  
[Przed Atakiem] zadaje obrażenia HP równe 5% Maks. HP maks. 5 losowym innym sojusznikom.  
- odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- jeżeli zadała obrażenia sojusznikom, w tej turze zyskuje 2 [Wzrost Mocy Ataku], a następnej tury 2 [Pośpiech].  
(uruchamia się 1 raz na turę. zadane obrażenia wliczają obrażenia Tarczy. ten efekt może pokonać sojuszników.)  
Moneta 1: [Trafienie Rewersem] odzyskuje HP równe 10% zadanych obrażeń  
Moneta 1: [Trafienie Rewersem] nakłada 1~4 [Krwawienie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP Rdzenia  
[Przed Atakiem] zyskuje (najwyższy Rezonans -2) Wagi Ataku (maks. 1)  
[Przed Atakiem] zadaje obrażenia HP równe 5% Maks. HP maks. 5 losowym innym sojusznikom.  
- odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- jeżeli zadała obrażenia sojusznikom, w tej turze zyskuje 2 [Wzrost Mocy Ataku], a następnej tury 2 [Pośpiech].  
(uruchamia się 1 raz na turę. zadane obrażenia wliczają obrażenia Tarczy. ten efekt może pokonać sojuszników.)  
[Koniec Ataku] jeżeli leczenie z efektu tej Umiejętności przekracza Maks. HP tej jednostki, następnej tury zyskuje ((nadwyżka leczenia / Maks. HP tej jednostki) x 10) [Wzrost Poziomu Ataku]. (maks. 3 na turę)  
Moneta 1: [Trafienie Rewersem] odzyskuje HP równe 15% zadanych obrażeń  
Moneta 1: [Trafienie Rewersem] nakłada 2~5 [Krwawienie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje cel z najniższym HP Rdzenia  
[Przed Atakiem] zyskuje (najwyższy Rezonans -2) Wagi Ataku (maks. 2)  
[Przed Atakiem] zadaje obrażenia HP równe 5% Maks. HP maks. 5 losowym innym sojusznikom.  
- odzyskuje HP równe sumie obrażeń zadanych sojusznikom.  
- jeżeli zadała obrażenia sojusznikom, w tej turze zyskuje 2 [Wzrost Mocy Ataku], a następnej tury 2 [Pośpiech].  
(uruchamia się 1 raz na turę. zadane obrażenia wliczają obrażenia Tarczy. ten efekt może pokonać sojuszników.)  
[Koniec Ataku] jeżeli leczenie z efektu tej Umiejętności przekracza Maks. HP tej jednostki, następnej tury zyskuje ((nadwyżka leczenia / Maks. HP tej jednostki) x 10) [Wzrost Poziomu Ataku]. (maks. 6 na turę)  
Moneta 1: [Trafienie Rewersem] odzyskuje HP równe 20% zadanych obrażeń  
Moneta 1: [Trafienie Rewersem] nakłada 3~6 [Krwawienie]  
Moneta 1: [Przy Zabiciu] następnej tury zyskuje 1 [Wzrost Mocy Ataku] (maks. 3)

#### Pasywka: Łakomstwo

przy użyciu Umiejętności jeżeli główny cel otrzymał w tej turze obrażenia HP i ma HP poniżej maksimum:  
przy trafieniu  
- przy pełnym HP tej jednostki zadaje +5~+10% obrażeń.  
- jeżeli HP tej jednostki nie jest pełne, odzyskuje 2~5 HP.  
(7 razy na turę)

### Minione Dni
TETH · Portret Pewnego Dnia · Standard

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gospodarz wydał polecenie. Mam pana… uprzątnąć.
- **Erozja E.G.O:** Sprzątaniu nie ma końca… Ty! Ciągle brudzisz w rezydencji!

#### Przebudzenie: Minione Dni

| Ulepszenie | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Slash |         17 |         +9 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
[Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o (5 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]

*Od ulepszenia 3:* [Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
- jeżeli ten Rezonans był Rezonansem Przygnębienia, Waga Ataku +1  
[Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]  
Moneta 1: [Przy Trafieniu] przy Rezonansie Przygnębienia 4+ nakłada 1 [Wrażliwość na Przygnębienie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]

*Od ulepszenia 4:* [Przed Atakiem] przy najwyższym Rezonansie 4+ Waga Ataku +1  
- jeżeli ten Rezonans był Rezonansem Przygnębienia, Waga Ataku +1  
[Koniec Ataku] leczy 2 sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 20% leczenia)  
- jeżeli najwyższy Rezonans był Rezonansem Przygnębienia 4+, leczenie rośnie o 10% Maks. HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 1: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 1: [Przy Trafieniu] przy Rezonansie Przygnębienia 4+ nakłada 1 [Wrażliwość na Przygnębienie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]

#### Erozja: Minione Dni

| Ulepszenie | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Slash |         28 |        −10 |      1 |           −3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Priorytet ataku: cel z najwyższą wartością [Zatonięcie]  
[Przed Atakiem] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)  
[Koniec Ataku] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (5 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 10% leczenia)  
- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Klątwa]  
Moneta 1: [Przy Trafieniu] przy Rezonansie Przygnębienia 3+ nakłada 1 [Wrażliwość na Przygnębienie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Priorytet ataku: cel z najwyższą wartością [Zatonięcie]  
[Przed Atakiem] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)  
[Koniec Ataku] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)  
- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 1: [Przy Trafieniu] przy Rezonansie Przygnębienia 3+ nakłada 1 [Wrażliwość na Przygnębienie]  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Priorytet ataku: cel z najwyższą wartością [Zatonięcie]  
[Przed Atakiem] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)  
[Koniec Ataku] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Zatonięcie] głównego celu ataku + Licznik [Zatonięcie] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)  
- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1  
- jeżeli ten Rezonans był Rezonansem Przygnębienia, leczenie rośnie dodatkowo o 5% Maks. HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 1: [Przy Trafieniu] nakłada 2 [Klątwa]  
Moneta 1: [Przy Trafieniu] za każde 3 Rezonansu Przygnębienia nakłada 1 [Wrażliwość na Przygnębienie] (maks. 2)  
Moneta 1: [Przy Trafieniu] nakłada 2 [Nieproszony Gość]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]

#### Pasywka: Powitanie intruza

jeżeli cel ma [Nieproszony Gość] lub efekt zmiany typu Paniki, Moc Walce +1.  
przy trafieniu w ten cel odzyskuje 5 SP dla 1 sojusznika z najniższym SP. (1 raz na turę)

### Świąteczny Koszmar
HE · Przytulne Łóżko · Season 5: Oblivion [Cud w Dystrykcie 20]

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Potwór? Co pan… chyba się panu przywidziało. Haa. …Nikt nie widział, prawda?
- **Erozja E.G.O:** Ciekawość to zło… Jak jest jej za dużo, pożera cię ciemność!

#### Przebudzenie: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         12 |         +5 |      2 |           +1 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Koniec Ataku] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* jeżeli SP celu jest niższy niż 0, zadaje +1% obrażeń za każdy 1 punktu SP poniżej 0 (maks. 45%)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Koniec Ataku] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 2  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* jeżeli SP celu jest niższy niż 0, zadaje +1% obrażeń za każdy 1 punktu SP poniżej 0 (maks. 45%)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Koniec Ataku] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [Wybuch Drżenia] 2 razy. po czym zmniejsza Licznik [Drżenie] celu o 2  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Erozja: Świąteczny Koszmar

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         −5 |      3 |           +2 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Przed Atakiem] odzyskuje 10 HP  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli główny cel ataku jest Przełamany, z Niskim Moral lub w Panice, Moc Bazowa +1  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Przed Atakiem] odzyskuje 10 HP  
[Koniec Ataku] odzyskuje 5 SP za każdego 1 wroga Przełamanego, z Niskim Moral lub w Panice  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Zatonięcie] i +2 Licznika [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli główny cel ataku jest Przełamany, z Niskim Moral lub w Panice, Moc Bazowa +2  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 5) Licznika [Drżenie] (maks. 10)  
[Przed Atakiem] odzyskuje 10 HP  
[Koniec Ataku] odzyskuje 5 SP za każdego 1 wroga Przełamanego, z Niskim Moral lub w Panice  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Zatonięcie] i +2 Licznika [Zatonięcie]  
Moneta 2: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Pasywka: Spojrzenie z mroku

sojusznicy zyskują +1 więcej Licznika [Drżenie] z efektów Umiejętności lub Monety (2 razy na turę)  
- jeżeli cel ataku sojusznika jest Przełamany, z Niskim Moral lub w Panice, zamiast tego +2  
- nie kumuluje się z Prezentem E.G.O o identycznym efekcie.

### Śmiertelna Stonoga
ZAYIN · Apostoł Stonogi · Season 6: Zàng Huā Yín

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Niezmierzone, bezkresne. Jeśli. Utwierdziłeś. Wiarę. Nie trzeba było żywić głupich wątpliwości!
- **Erozja E.G.O:** Odciąć wątpliwości. Wyryć wiarę. Po prostu ślepo… módl się.

#### Przebudzenie: Śmiertelna Stonoga

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         10 |         +5 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 5)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 4)

*Od ulepszenia 3:* [Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 8)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 4)

*Od ulepszenia 4:* [Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 5)

#### Erozja: Śmiertelna Stonoga

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         16 |         −7 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 8)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 4)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 4)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada [Trucizna Skolopendry] równe sumie LICZBY RODZAJÓW negatywnych efektów tej jednostki i głównego celu (maks. 10)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [Trucizna Skolopendry] równe wartości tego Rezonansu (maks. 5)

#### Pasywka: Odwrócona śmierć od trucizny gu

za każdym razem, gdy ta jednostka nakłada Siłę [Zatonięcie], Licznik [Zatonięcie] lub Szczególne Zatonięcie swoimi Umiejętnościami Ataku, następnej tury zyskuje 1 [Wzrost Poziomu Ataku] (maks. 2)  
- przy Rezonansie Absolutnym 3+ przy tym samym warunku zamiast tego zyskuje 1 [Wzrost Poziomu Ataku] (maks. 3)

### Elegia Fal
HE · Skadi · Collaboration - Limited

*Wyłączny Sprzęt E.G.O Ishmael*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę nie odwracać wzroku. Fala na pewno… dosięgnie pana, wyschniętego na wiór!
- **Erozja E.G.O:** Wynurz się z długiej, długiej ciemności i ze splątanym koszmarem - do swego morza!

#### Przebudzenie: Elegia Fal

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |          8 |         +4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)  
[Przy Użyciu] jeżeli główny cel ma [Zatonięcie] 4+, Moc Walce +1  
[Przed Atakiem] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +2% obrażeń za każde 0.1 nadwyżki (maks. 10%)  
[Przed Atakiem] przy Rezonansie Przygnębienia 2+ zadaje +5% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. 20%)  
[Koniec Ataku] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Zatonięcie] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Zatonięcie])  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 1 [Spętanie] następnej tury  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Zatonięcie] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 3: - jeżeli celów ataku jest tylko 1, zamiast tego dotyczy 3 celów  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)  
[Przy Użyciu] jeżeli główny cel ma [Zatonięcie] 4+, Moc Walce +1  
[Przed Atakiem] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +3% obrażeń za każde 0.1 nadwyżki (maks. 15%)  
[Przed Atakiem] przy Rezonansie Przygnębienia 2+ zadaje +8% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. 32%)  
[Koniec Ataku] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Zatonięcie] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Zatonięcie])  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 1 [Spętanie] następnej tury  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Zatonięcie] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 3: - jeżeli celów ataku jest tylko 1, zamiast tego dotyczy 3 celów  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)  
[Przy Użyciu] Moc Walce +1 za każde 4 [Zatonięcie] głównego celu (maks. 2)  
[Przed Atakiem] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +5% obrażeń za każde 0.1 nadwyżki (maks. 20%)  
[Przed Atakiem] przy Rezonansie Przygnębienia 2+ zadaje +10% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. 40%)  
[Koniec Ataku] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Zatonięcie] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Zatonięcie])  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie bez Pęknięcia] nakłada 2 [Spętanie] następnej tury  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Zatonięcie] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 3: - jeżeli celów ataku jest tylko 1, zamiast tego dotyczy 3 celów  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Erozja: Elegia Fal

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         13 |         −3 |      4 |           +5 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] jeżeli główny cel ma [Zatonięcie] 5+, Moc Walce +1  
[Przed Atakiem] zyskuje poniższe efekty za każde 3 najwyższego Rezonansu  
- Waga Ataku +1 (maks. 2)  
- +15% obrażeń (maks. 30%)  
[Koniec Ataku] następnej tury nakłada 1 [Wzrost Obrażeń Uderzenia] na (liczba najwyższego Rezonansu) losowych sojuszników (wliczając tę jednostkę, maks. 4 sojuszników, 1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] Moc Walce +1 za każde 5 [Zatonięcie] głównego celu (maks. 2)  
[Przed Atakiem] zyskuje poniższe efekty za każde 3 najwyższego Rezonansu  
- Waga Ataku +1 (maks. 2)  
- +15% obrażeń (maks. 30%)  
[Koniec Ataku] następnej tury nakłada 1 [Wzrost Obrażeń Uderzenia] na (liczba najwyższego Rezonansu) losowych sojuszników (wliczając tę jednostkę, maks. 4 sojuszników, 1 raz na turę)  
- jeżeli ten Rezonans był Rezonansem Przygnębienia lub Rezonansem Absolutnym, dodatkowo nakłada 1 [Wzrost Obrażeń Przygnębienia]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 4: [Przy Trafieniu] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, następnej tury nakłada 1 [Wrażliwość na Przygnębienie] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] Moc Walce +1 za każde 5 [Zatonięcie] głównego celu (maks. 3)  
[Przed Atakiem] zyskuje poniższe efekty za każde 3 najwyższego Rezonansu (przy Rezonansie Przygnębienia wymagana wartość Rezonansu zmniejsza się do 2)  
- Waga Ataku +1 (maks. 2)  
- +15% obrażeń (maks. 30%)  
[Koniec Ataku] następnej tury nakłada 1 [Wzrost Obrażeń Uderzenia] na (liczba najwyższego Rezonansu) losowych sojuszników (wliczając tę jednostkę, maks. 4 sojuszników, 1 raz na turę)  
- jeżeli ten Rezonans był Rezonansem Przygnębienia lub Rezonansem Absolutnym, dodatkowo nakłada 1 [Wzrost Obrażeń Przygnębienia]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 4: [Przy Trafieniu] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, następnej tury nakłada 1 [Wrażliwość na Przygnębienie] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Pasywka: Taniec otchłani

- na początku Walki jeżeli jest tylko 1 wróg, skrajna lewa Umiejętność Ataku tej jednostki na Pulpicie zyskuje Moc Walce +1, a przy trafieniu po wygranej Walce zadaje +11.5% obrażeń (wliczając Umiejętności E.G.O)  
- w turach, w których ta jednostka Wróciła na pole lub Zastąpiła inną jednostkę: Min. i Maks. Szybkość +1, Moc Walce +1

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
