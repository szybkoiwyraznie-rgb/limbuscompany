# Limbus Company — Sinclair: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Wiersz pod tytułem** = przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N` — a po „·” tagi Tożsamości (E-131).
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich. Stoją w wierszu pod tytułem, po przydziale — w tabelach (parametry profilu, katalog) ich nie ma.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Podatność, ×0,5 = Wytrzymałość).
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Akta więźnia

> Nawet biorąc poprawkę na burzliwy okres dorastania, Grzesznik wyróżnia się tym,
> że zagadnięty, wyjątkowo łatwo się wzdryga albo krzywi. Nie jest też obyty
> z walką, więc na początku może mu być ciężko nawet patrzeć na wnętrzności.
> Wśród Grzeszników są osoby skłonne do przemocy, dlatego zalecamy,
> by Kierownik stosował wobec niego raczej marchewkę niż kij.
> Bywa, że ma w oczach żądzę mordu, której sam nie jest świadom, co jednak
> oznacza potencjał w dziedzinie działalności naszej firmy; przy odpowiednich bodźcach liczymy, że wyrośnie na znakomitego fachowca.

## Katalog Identity

| Rzadkość | Identity                                          | Sezon                                    | Grzech wyróżniony | Słowa kluczowe        |
| -------: | ------------------------------------------------- | ---------------------------------------- | ----------------- | --------------------- |
|        0 | Grzesznik LCB                                     | Standard                                 | Pycha             | Rozerwanie            |
|      000 | Zabójca Rodu Ostrza                               | Standard                                 | Obżarstwo         | Oddech, Krwawienie    |
|       00 | Południowa Sekcja 6 Stowarzyszenia Zwei           | Standard                                 | Przygnębienie     | Drżenie               |
|       00 | Szef Los Mariachis                                | Season 1: Orientation                    | Lenistwo          | Oddech, Zatonięcie    |
|      000 | Ten, który będzie dzierżył                        | Season 1: Orientation                    | Gniew             | Krwawienie, Oparzenie |
|       00 | Lobotomy E.G.O:: Czerwony Arkusz                  | Season 2: Reminiscence                   | Żądza             | Rozerwanie            |
|       00 | Fikser Stoczni Trzonowiec                         | Season 2: Reminiscence [M.O.R.Z.E.]      | Przygnębienie     | Drżenie               |
|      000 | Dyrektor Południowej Sekcji 4 Stowarzyszenia Cinq | Standard                                 | Obżarstwo         | Oddech                |
|      000 | Fikser Biura Jutrzenka                            | Walpurgisnacht - III                     | Przygnębienie     | Oparzenie             |
|       00 | Zachodnia Sekcja 3 Stowarzyszenia Zwei            | Season 5: Oblivion                       | Żądza             | Drżenie               |
|      000 | Północna Sekcja 3 Stowarzyszenia Devyat'          | Standard                                 | Obżarstwo         | Rozerwanie            |
|      000 | Młodszy Brat Środkowego Palca                     | Standard                                 | Obżarstwo         | Krwawienie            |
|      000 | Soldato II Wschodniego Kciuka                     | Season 6: Zàng Huā Yín                   | Gniew             | Oparzenie, Drżenie    |
|      000 | Wataha Heishou - Gałąź You                        | Season 6: Zàng Huā Yín [Wiosenne Szlify] | Żądza             | Rozerwanie, Oparzenie |
|      000 | Dom Pająków: Uczeń Małego Palca                   | Season 7: Kumo no ito · oti on akA       | Przygnębienie     | Oddech, Krwawienie    |
|      000 | Haute Couture:: Szkarłatny Bóg Le Rouge           | Season 8: Punctum                        | Obżarstwo         | Ładunek, Krwawienie   |
|      000 | Fikser Biura Klin                                 | Walpurgisnacht - X                       | Obżarstwo         | Oddech, Drżenie       |

## Profile

### 0 Grzesznik LCB — Sinclair
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                          |
| Sezon                     | Standard                                                                   |
| HP                        | 60 (+2,07 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Cięcie w dół

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          2 |         +7 |      1 |           +3 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +7 |      1 |           +3 |    1 |
|          4 | Pycha  | Cięcie |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2

#### Umiejętność 2 (×2): Seria cięć

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +2 |      3 |           +3 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Obrażenia +10%

*Od ulepszenia 2:* [Po wygranym starciu] Obrażenia +30%

#### Umiejętność 3 (×1): Szarpiące cięcie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          5 |         +2 |      3 |           +3 |    1 |
|          4 | Zazdrość | Cięcie |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Po wygranym starciu] Zyskuje: Wzrost Mocy Ataku 1

*Od ulepszenia 4:* [Po wygranym starciu] Zyskuje: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Rozerwanie 1  
Moneta 3: [Przy trafieniu orłem] Nakłada: Rozerwanie 1

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: kontra |          7 |         +4 |      1 |           +3 |    1 |

#### Pasywka bojowa: Determinacja

*od ulepszenia 1; posiadane 3× Pycha*

Jeśli w tej turze zginie sojusznik, w następnej turze zyskuje: Wzrost Mocy Ataku 1

#### Pasywka wsparcia: Zadra

*od ulepszenia 3; posiadane 3× Pycha*

1 sojusznik z najniższą Poczytalnością: gdy zginie inny sojusznik, w następnej turze zyskuje Wzrost Mocy Ataku 1

#### Kwestie

- **Pozyskanie Tożsamości:** Jestem Sinclair… Emil Sinclair. Ach, mój numer to, hm… jedenaście.
- **Poranne powitanie:** Dzień dobry! Dobrze pan spał… Ach, Kierownik w ogóle może spać… prawda?
- **Popołudniowe powitanie:** O tej porze dnia czuję się najspokojniej. Powodzenia po południu, Kierowniku.
- **Wieczorne powitanie:** Jak minął panu dzień? Ja… chyba nie potrafiłem się dziś porządnie skupić.
- **Rozmowa 1:** Kiedyś nawet bym sobie tego nie wyobraził… Ach, to znaczy, nie chodzi o to, że nie lubię tego, co teraz robię… Po prostu to dziwne.
- **Rozmowa 2:** Pan jest chyba niesamowity, Kierowniku… Ja wciąż nie mogę przywyknąć i ciągle się gubię, a pan, mimo utraty pamięci, sprawnie nami dowodzi.
- **Rozmowa 3:** Niech pan spojrzy. Pani Rodion dała mi przekąski. Będę je jadł po troszeczku. He, he.
- **Rozmowa 4:** Panie Dante… z taką głową naprawdę… nic panu nie jest? Świat… wciąż wygląda normalnie?
- **Rozmowa 5:** Panie Dante, skoro nie ma pan wspomnień, to pewnie nie ma pan też czego żałować? Może to nieuprzejme, ale… zazdroszczę panu. Może pan patrzeć wyłącznie na teraźniejszość.
- **Bezczynność:** Kierowniku…? Gdzie pan poszedł? Jest pan zajęty?
- **Wybór do składu:** Ee… Ja? Hm… Postaram się, jak tylko mogę…
- **Wejście na etap:** Tak chyba będzie najlepiej…?
- **Wybór w walce:** Czy ja coś źle zrobiłem…?
- **Rozpoczęcie ataku:** Spróbuję…!
- **Przełamanie wroga:** Udało mi się, prawda…?
- **Przełamanie:** Ngh…!
- **Pokonanie wroga:** Udało się!
- **Śmierć sojusznika:** Czy mnie też to czeka…?
- **Udana próba:** Całe szczęście. Że się udało…
- **Nieudana próba:** To wszystko moja wina…
- **Zwycięstwo:** Ee… Udało nam się? Co za ulga.
- **Zwycięstwo EX CLEAR:** To chyba nie moja zasługa. Ale dziękuję za pochwałę, Kierowniku. Przez chwilę przypomniała mi się mama.
- **Porażka:** Przepraszam. Powinienem był się bardziej postarać… Chyba wciąż jeszcze dużo mi brakuje.

### 000 Zabójca Rodu Ostrza — Sinclair
Standard · Syndykaty, Ród Ostrza

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 86 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Oddech, Krwawienie                                                         |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Cięcie i pchnięcie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          4 |         +1 |      2 |           +2 |    1 |
|          3 | Obżarstwo | Przebicie |          5 |         +1 |      2 |           +2 |    1 |
|          4 | Obżarstwo | Przebicie |          5 |         +2 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Zyskuje: Oddech (licznik +2)

*Od ulepszenia 4:* Jeśli licznik Oddechu na sobie wynosi co najmniej 3: moc monety +1  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech (licznik +2)

#### Umiejętność 2 (×2): Ciąg cięć

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          5 |         +1 |      3 |           +2 |    1 |
|          3 | Gniew  | Cięcie |          6 |         +1 |      3 |           +2 |    1 |
|          4 | Gniew  | Cięcie |          6 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu orłem] Zyskuje: Oddech 1  
Moneta 3: [Przy trafieniu orłem] Zyskuje: Oddech 1

*Od ulepszenia 2:* [Po przegranym starciu] Zyskuje na następną turę: Wzrost Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech 1  
Moneta 3: [Przy trafieniu] Zyskuje: Oddech 1

*Od ulepszenia 4:* [Po przegranym starciu] Zyskuje na następną turę: Wzrost Mocy Ataku 2  
[Po wygranym starciu] Trafienia krytyczne tej umiejętności nie zużywają licznika Oddechu  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech 1  
Moneta 3: [Przy trafieniu] Zyskuje: Oddech 1

#### Umiejętność 3 (×1): Zmiażdżyć kości

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Cięcie |          8 |        +14 |      1 |           +2 |    1 |
|          4 | Pycha  | Cięcie |          8 |        +18 |      1 |           +2 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 3

*Od ulepszenia 4:* Jeśli licznik Oddechu na sobie wynosi co najmniej 10: obrażenia krytyczne +150%  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 5  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 3

#### Obrona: Kontra - świeży pęd

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          9 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje na następną turę: Wzrost Obrażeń 1

*Od ulepszenia 4:* [Przy użyciu] Zyskuje na następną turę: Wzrost Obrażeń 1  
[Przy użyciu] Zyskuje: Oddech (licznik +3)

#### Pasywka bojowa: Zabójca

*od ulepszenia 2; rezonans 2× Pycha*

Obrażenia ostatniej monety ostatniego grzechu w łańcuchu +20%

#### Pasywka bojowa: Strumień wody

*od ulepszenia 4; rezonans 2× Pycha*

Obrażenia ostatniej monety ostatniego grzechu w łańcuchu +20%  
Gdy umiejętność innego sojusznika zwiększa licznik Oddechu, z 50% szans własny licznik Oddechu +1

#### Pasywka wsparcia: Zakrwawione dłonie

*od ulepszenia 3; rezonans 3× Pycha*

1 sojusznik z najniższą szybkością: moc końcowa ostatniej umiejętności +1

#### Kwestie

- **Pozyskanie Tożsamości:** Co… mam przeciąć?
- **Poranne powitanie:** Nic tak nie orzeźwia jak machanie mieczem w porannym powietrzu.
- **Popołudniowe powitanie:** Kierowniku, z kim pan jada obiad? Ee… Ja zwykle jem sam. Tak mi wygodniej.
- **Wieczorne powitanie:** Ciemno. Gdyby dało się ściąć księżyc, niebo byłoby jaśniejsze. …Ach, żartuję.
- **Rozmowa 1:** Jest pan zadowolony z tego, co pan robi, Kierowniku? Czuje pan satysfakcję?
- **Rozmowa 2:** Ach, Kierowniku! Właśnie trzymam wartę. Razem…? Hm… Tak! Dobrze.
- **Rozmowa 3:** Zazdroszczę pani Rodion. Nad niczym się długo nie zastanawia i robi to, co jej serce dyktuje. Ja nigdy tak nie umiałem.
- **Rozmowa po synchronizacji 1:** Podobno trzymając miecz, nie wolno się wahać. Ale ja wciąż się zastanawiam… czy wolno tak łatwo odcinać komuś życie…
- **Rozmowa po synchronizacji 2:** A jednak, kiedy już kogoś ciąłem… mimowolnie czułem uniesienie. Widać taka jest moja natura.
- **Bezczynność:** Hę? Gdzie się podział Kierownik? To jakiś nowy żart?
- **Synchronizacja:** Stanę się ostrzejszym mieczem.
- **Wybór do składu:** Bez wahania.
- **Wejście na etap:** To okazja, by wyostrzyć klingę, prawda…?
- **Wybór w walce:** Proszę zaufać mojemu mieczowi…
- **Rozpoczęcie ataku:** Żeby się nie wahać…!
- **Przełamanie wroga:** Następnym razem uda mi się ciąć, prawda?
- **Przełamanie:** Ngh…!
- **Pokonanie wroga:** Ściąłem!
- **Śmierć sojusznika:** Nie lubię takich żartów…
- **Udana próba:** Pan się nie waha, panie Dante!
- **Nieudana próba:** Tego się nie spodziewałem…
- **Zwycięstwo:** Trochę się denerwowałem… ale dobrze, że skończyło się bez szwanku.
- **Zwycięstwo EX CLEAR:** Ciąć kogoś… to większa rozkosz, niż myślałem.
- **Porażka:** W decydującej chwili się zawahałem. To moja wina…

### 00 Południowa Sekcja 6 Stowarzyszenia Zwei — Sinclair
Standard · Fikserzy, Stowarzyszenie Zwei

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 88 (+3,05 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 55% / 20%                                                                  |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Okładanie

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +6 |      1 |           −2 |    1 |
|          3 | Przygnębienie | Uderzenie |          4 |         +6 |      1 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie 2

*Od ulepszenia 4:* [Po przegranym starciu] Zyskuje: Ochrona 2  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 2

#### Umiejętność 2 (×2): Obezwładnienie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          5 |         +1 |      2 |           −2 |    1 |
|          3 | Gniew  | Uderzenie |          6 |         +1 |      2 |           −2 |    1 |
|          4 | Gniew  | Uderzenie |          6 |         +2 |      2 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Nakłada: Drżenie 3  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Obrażeń 1

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada: Drżenie 6  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Obrażeń 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +4  
[Po przegranym starciu] Nakłada: Drżenie 6  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 6  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Obrażeń 2

#### Umiejętność 3 (×1): Mocny cios

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          7 |        +13 |      1 |           −2 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Nakłada na następną turę na sojusznika z najniższym HP: Ochrona 1  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Uderzenie 2

*Od ulepszenia 4:* [Przy użyciu] Nakłada na następną turę na sojusznika z najniższym HP: Ochrona 1  
[Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +10  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Przy [Wybuch Drżenia]: jeśli Drżenie celu to co najmniej 5, na następną turę zyskuje: Ochrona 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Uderzenie 2

#### Obrona: Garda

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +3 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |         12 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +4

#### Pasywka bojowa: Twoja tarcza

*od ulepszenia 2; rezonans 2× Przygnębienie*

Na początku walki nakłada w tej turze na postacie sąsiadujące z jednostką w panelu sterowania: Wzrost Mocy Obrony 2, Ochrona 1

#### Pasywka wsparcia: Upór

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 sojusznik z najniższym HP: otrzymywane obrażenia -10%

#### Kwestie

- **Pozyskanie Tożsamości:** Kierowniku, będę pana chronił ze wszystkich sił! Ee… tylko proszę nie wychodzić za bardzo do przodu…
- **Poranne powitanie:** Dobrze się pan wyspał? Słucham? Czemu wstałem tak wcześnie? Zwei zawsze tak mają.
- **Popołudniowe powitanie:** Pora obiadu. Zwykle jem coś, co łatwo zabrać ze sobą. To chyba nawyk z czasów szkolenia.
- **Wieczorne powitanie:** W nocy trzeba mieć zawsze szeroko otwarte oczy. Nie wiadomo, kiedy nastąpi napad.
- **Rozmowa 1:** Może nie potrafię zadać wrogowi miażdżącego ciosu… ale mogę przyjąć cios za pana.
- **Rozmowa 2:** Ach, ale mnie pan przestraszył…! Przepraszam, nie lubię, jak ktoś się do mnie skrada.
- **Rozmowa 3:** Na początku wspólne treningi z panią Don Quixote trochę mnie krępowały… ale teraz przywykłem już do jej nieobliczalnych wybryków.
- **Rozmowa po synchronizacji 1:** Kiedyś… straciłem wielu bliskich, bo nie wiedziałem, co robić. Dlatego wiem, co to desperacja. I dlatego mogę dawać z siebie wszystko.
- **Rozmowa po synchronizacji 2:** Wolę być rozbitą tarczą niż uciekać. …Nie chcę już niczego więcej stracić.
- **Bezczynność:** Kierowniku…? Proszę, następnym razem, zanim pan zniknie, niech mi pan powie… Martwię się.
- **Synchronizacja:** Będę się starał jeszcze bardziej! Nie zawiodę pana.
- **Wybór do składu:** Być tarczą, która się nie cofa.
- **Wejście na etap:** Obronię was ze wszystkich sił!
- **Wybór w walce:** Dam z siebie wszystko, by was ochronić!
- **Rozpoczęcie ataku:** Proszę za mną!
- **Przełamanie wroga:** Teraz jest szansa!
- **Przełamanie:** Ach!
- **Pokonanie wroga:** Obroniłem!
- **Śmierć sojusznika:** Jednak nie zdołałem obronić…
- **Udana próba:** Dziękuję, że mi pan zaufał!
- **Nieudana próba:** Nie zdołałem ochronić…
- **Zwycięstwo:** Chyba w końcu zaczynam naprawdę kogoś chronić.
- **Zwycięstwo EX CLEAR:** Naprawdę się starałem, cieszę się, że zostało to docenione.
- **Porażka:** Nie udało mi się was ochronić. Myślałem, że tym razem będzie inaczej…

### 00 Szef Los Mariachis — Sinclair
Season 1: Orientation · Syndykaty, Zaułki, Los Mariachis

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 95 (+3,26 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–2 / 1–2 / 2–3 / 2–3                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Oddech, Zatonięcie                                                         |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Porywający taniec

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +2 |      2 |           −3 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +2 |      2 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Zatonięcie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: Zatonięcie 4

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 4: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 4

#### Umiejętność 2 (×2): Taniec namiętności

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +1 |      3 |           −3 |    1 |
|          3 | Zazdrość | Uderzenie |          5 |         +1 |      3 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu] Nakłada: Zatonięcie 1  
Moneta 3: [Przy trafieniu] Nakłada: Zatonięcie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: Zatonięcie 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Zatonięcie (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: Zatonięcie 2

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: Zatonięcie 2  
Moneta 2: [Przy trafieniu] Nakłada: Zatonięcie (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: Zatonięcie 2

#### Umiejętność 3 (×1): Pañata Party

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          8 |        +11 |      1 |           −3 |    1 |

*Od ulepszenia 3:* Jeśli Poczytalność celu jest poniżej 0, szansa na trafienie krytyczne rośnie proporcjonalnie do niej  
Moneta 1: [Przy trafieniu orłem] Obniża własny próg przełamania o 50% zadanych obrażeń

*Od ulepszenia 4:* Jeśli Poczytalność celu jest poniżej 0, szansa na trafienie krytyczne rośnie proporcjonalnie do niej  
Przy liczniku Oddechu 5+: obrażenia krytyczne +30%  
Moneta 1: [Przy trafieniu] Obniża własny próg przełamania o 50% zadanych obrażeń

#### Obrona: Unik

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [Po udanym uniku] Zyskuje: Oddech (licznik +1)

#### Pasywka bojowa: Hulanka

*od ulepszenia 2; rezonans 3× Przygnębienie*

Po udanym uniku z (rezonans Przygnębienia x5)% szansą obniża własny próg przełamania o moc umiejętności uniku

#### Pasywka wsparcia: Igraszki z wrogiem

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 sojusznik z najwyższą Poczytalnością: przy ataku na wroga z niższą Poczytalnością obrażenia +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Dzień dobry… Słyszałem, że to tutaj… nabiorę werwy.
- **Poranne powitanie:** Rześki poranek. Zacznijmy dzisiejszy dzień z pełną werwą.
- **Popołudniowe powitanie:** Jak sennie… W takiej chwili potrząsam instrumentami w obu dłoniach i łapię rytm. O tak, o tak.
- **Wieczorne powitanie:** Ulubiona pora umarłych… Kiedy pan chodzi spać, panie Dante?
- **Rozmowa 1:** Ach… Chce pan posłuchać mojej muzyki? Hm… Jeśli naprawdę pan chce, zagram jeden utwór.
- **Rozmowa 2:** W walce trzeba mieć zawsze pustą głowę. Liczy się rytm. Z werwą, ale bez pomyłek.
- **Rozmowa 3:** Co pan robi, gdy ma pan mętlik w głowie, Kierowniku? Może nauczy się pan ze mną grać na instrumencie? Mnie bardzo to pomogło.
- **Rozmowa po synchronizacji 1:** Nie zawsze taki byłem. Przypadkiem zetknąłem się z instrumentami i tańcem… i dopiero wtedy mogłem zajrzeć w głąb siebie.
- **Rozmowa po synchronizacji 2:** Znam sposób, by otrząsnąć się z bólu, strachu i niepokoju. Wystarczy się poddać, a rytm sam mnie poprowadzi.
- **Bezczynność:** …Nie spodobało się panu moje granie?
- **Synchronizacja:** Odwdzięczę się jeszcze radośniejszą muzyką.
- **Wybór do składu:** Potrząśnijmy.
- **Wejście na etap:** Czy to dobry wybór…?
- **Wybór w walce:** Co jest, Dante…?
- **Rozpoczęcie ataku:** Rozwalę ci łeb.
- **Przełamanie wroga:** Następna będzie głowa.
- **Przełamanie:** Ugh!
- **Pokonanie wroga:** Za łatwo.
- **Śmierć sojusznika:** Kto następny…?
- **Udana próba:** Łatwiej, niż myślałem.
- **Nieudana próba:** Nie tego chciałem…
- **Zwycięstwo:** Akurat zaczynałem łapać werwę… a już po wszystkim.
- **Zwycięstwo EX CLEAR:** Dzisiejszy występ był udany. Bawiłem się bez końca.
- **Porażka:** Będzie jeszcze okazja. Wystarczy znów potrząsnąć.

### 000 Ten, który będzie dzierżył — Sinclair
Season 1: Orientation · N Corp., Fanatyk N Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 79 (+2,73 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Krwawienie, Oparzenie                                                      |
| Data aktualizacji         | 20230504                                                                   |

#### Umiejętność 1 (×3): Wymuszony sąd

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          7 |         −2 |      2 |           +4 |    1 |
|          3 | Przygnębienie | Uderzenie |          8 |         −2 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 2: [Przy trafieniu reszką] Nakłada: Oparzenie 2

*Od ulepszenia 2:* [Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 2: [Przy trafieniu reszką] Zyskuje na następną turę: Fanatyzm 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 2

*Od ulepszenia 4:* [Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 2: [Przy trafieniu reszką] Zyskuje na następną turę: Fanatyzm 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 3

#### Umiejętność 2 (×2): Egzekucja bez osądu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |         12 |         −3 |      4 |           +5 |    1 |
|          3 | Żądza  | Uderzenie |         16 |         −4 |      4 |           +5 |    1 |

*Od ulepszenia 1:* - [Przy użyciu] Traci 10 pkt Poczytalności  
- Gdy ma Fanatyzm: obrażenia +5%  
Moneta 2: [Przy trafieniu reszką] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu reszką] Nakłada: Oparzenie 1  
Moneta 4: [Przy trafieniu] Nakłada: Krwawienie 2

*Od ulepszenia 2:* - [Przy użyciu] Traci 10 pkt Poczytalności  
- Gdy ma Fanatyzm: obrażenia +10%  
Moneta 2: [Przy trafieniu reszką] Nakłada: Oparzenie 2  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu reszką] Nakłada: Oparzenie 2  
Moneta 3: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 4: [Przy trafieniu reszką] Nakłada: Oparzenie (licznik +1)  
Moneta 4: [Przy trafieniu] Nakłada: Krwawienie 2

#### Umiejętność 3 (×1): Samoniszczące oczyszczenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |         30 |        −12 |      3 |           +5 |    1 |

*Od ulepszenia 3:* - [Przy użyciu] Traci 15 pkt Poczytalności  
- Gdy ma Fanatyzm: obrażenia +15%  
- Jeśli cel to \<Istota zespolona z maszyną>: obrażenia +10%  
Moneta 2: [Przy trafieniu] Zadaje obrażenia przełamania równe 50% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Jeśli Krwawienie celu wynosi co najmniej 5, nakłada: Oparzenie 5  
Moneta 3: [Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Uderzenia 1

*Od ulepszenia 4:* - [Przy użyciu] Traci 15 pkt Poczytalności  
- Gdy ma Fanatyzm: obrażenia +15%  
- Jeśli cel to \<Istota zespolona z maszyną>: obrażenia +10%  
Moneta 2: [Przy trafieniu] Zadaje obrażenia przełamania równe 50% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Jeśli Krwawienie celu wynosi co najmniej 5, nakłada: Oparzenie 7  
Moneta 3: [Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Uderzenia 1

#### Obrona: Dość…

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: blok |         17 |         −7 |      1 |           +2 |    1 |

[Na początku walki] Odzyskuje 5 ~ 10 pkt Poczytalności

#### Pasywka bojowa: Szalony płomień

*od ulepszenia 2; posiadane 2× Gniew*

Poczytalność odzyskiwana po wygranym starciu i zabiciu wroga -50%

#### Pasywka bojowa: Szalony płomień

*od ulepszenia 4; posiadane 2× Gniew*

Poczytalność odzyskiwana po wygranym starciu i zabiciu wroga -50%  
Gdy żyje co najmniej 5 Fanatyków N Corp. (wliczając tę jednostkę), obrażenia Fanatyków N Corp. +10%

#### Pasywka wsparcia: Osaczenie

*od ulepszenia 3; posiadane 6× Gniew*

1 sojusznik z najniższą Poczytalnością: obrażenia od Uderzenia +10%  
Jeśli Poczytalność tego sojusznika jest poniżej 0, obrażenia od Uderzenia rosną dodatkowo tym bardziej, im jest niższa (maks. 10%)

#### Kwestie

- **Pozyskanie Tożsamości:** Spalę wszystko… nawet to moje obrzydliwe życie.
- **Poranne powitanie:** To pan. Dobrze pan spał? Ja… nie mogłem zasnąć.
- **Popołudniowe powitanie:** Nie mam apetytu. Niech chociaż pan zdejmie maskę i porządnie się naje.
- **Wieczorne powitanie:** Nie bał się pan nigdy śnić? …Zazdroszczę.
- **Rozmowa 1:** Odkąd zrozumiałem, że moje życie splatało się z obrzydliwymi istotami, wszystkie minione dni wracają jako koszmary.
- **Rozmowa 2:** Paliłem i paliłem… Choć na moich oczach obróciły się w popiół, wciąż mnie dręczą.
- **Rozmowa 3:** …Jednak ona ma rację. Tylko gdy dokonam więcej oczyszczeń… oczyści się też mój umysł.
- **Rozmowa po synchronizacji 1:** Dziś przebiłem i spaliłem szesnastu. Jutro przybiję gwoździami i spalę dwa razy tylu heretyków. Hu, hu… Z czasem to nawet przyjemne, nie sądzi pan?
- **Rozmowa po synchronizacji 2:** Moc oczyszczania brudu ogniem… Dobrze zrobiłem, że jej posłuchałem.
- **Bezczynność:** …Jeśli nie ma pan nic do powiedzenia, mogę pójść do niej?
- **Synchronizacja:** Nic szczególnego nie czuję. Ja… byłem przecież… obdarzonym talentem… wybrańcem.
- **Wybór do składu:** Nabiję ich na pale.
- **Wejście na etap:** By oczyścić ogniem i wznieść czysty świat.
- **Wybór w walce:** Teraz jestem zajęty.
- **Rozpoczęcie ataku:** W płomienie.
- **Przełamanie wroga:** …Dobrze.
- **Przełamanie:** Kh!
- **Pokonanie wroga:** …Spłoń.
- **Własna śmierć:** To… nie była odpowiedź…?
- **Udana próba:** Nic trudnego.
- **Nieudana próba:** Tsk, wiedziałem, że się nie uda.
- **Zwycięstwo:** Tyle chyba wystarczy… by mnie doceniła.
- **Zwycięstwo EX CLEAR:** Naturalny wynik. Bo ja… zostałem wybrany… prawda?
- **Porażka:** Cholera, dlaczego? Grrr…

### 00 Lobotomy E.G.O:: Czerwony Arkusz — Sinclair
Season 2: Reminiscence · Ekwipunek E.G.O, Sojusz Wyzwolenia Techniki

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 2: Reminiscence                                                     |
| HP                        | 76 (+2,7 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230629                                                                   |

#### Umiejętność 1 (×3): Uwydatnienie rany

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          4 |         +5 |      1 |           +0 |    1 |
|          3 | Obżarstwo | Uderzenie |          5 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 1: [Przy trafieniu orłem] Jeśli [Rozerwanie] celu wynosi co najmniej 5, zyskuje: Talizman 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 1: [Przy trafieniu] Jeśli [Rozerwanie] celu wynosi co najmniej 5, zyskuje: Talizman 1

#### Umiejętność 2 (×2): Mnożące się talizmany

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +3 |      3 |           +0 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Talizman 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje: Talizman 1  
Moneta 3: [Przy trafieniu] Zyskuje: Talizman 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 2: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 3: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 3: [Przy trafieniu] Jeśli [Rozerwanie] celu wynosi co najmniej 3, zyskuje: Talizman 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], zyskuje: Talizman 1  
Moneta 2: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], zyskuje: Talizman 1  
Moneta 3: [Przy trafieniu] Zyskuje: Talizman 1  
Moneta 3: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], zyskuje: Talizman 1

#### Umiejętność 3 (×1): Talizman pęknięcia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Zużywa: Talizman 5. Nakłada: Talizman 5  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Talizman], nakłada: Rozerwanie (licznik +1)

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zużywa: Talizman 5. Nakłada: Talizman 5  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Talizman], nakłada: Rozerwanie (licznik +3)

#### Obrona: Garda

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |          8 |         +5 |      1 |           +1 |    1 |
|          4 | Obżarstwo | obrona: blok |          8 |         +8 |      1 |           +1 |    1 |

[Przy użyciu] Zyskuje: Talizman 1

#### Pasywka bojowa: Zrywanie talizmanów

*od ulepszenia 2; rezonans 3× Obżarstwo*

Po trafieniu, jeśli cel ma efekt [Rozerwanie], zyskuje: Talizman 1

#### Pasywka wsparcia: Talizman życzeń

*od ulepszenia 3; posiadane 4× Obżarstwo*

1 sojusznik z najwyższym HP: nakładana umiejętnościami ataku i kontrami moc Rozerwania +1

#### Kwestie

- **Pozyskanie Tożsamości:** Ach… A jednak… znalazł mnie pan.
- **Poranne powitanie:** Czy pan czegoś pragnie? Może podejdzie pan… i spróbuje to ze mną napisać?
- **Popołudniowe powitanie:** Sądząc po świetle, które sączy się ukosem… to chyba południe. Już ta pora.
- **Wieczorne powitanie:** Trzeba zapalić więcej świec. Gdy jest za ciemno… w nocy słabo pan widzi.
- **Rozmowa 1:** To trwało naprawdę długo… Ile czasu minęło, odkąd stąd nie wychodzimy?
- **Rozmowa 2:** Talizmanów… nie może zabraknąć. Ale też… nie może ich być na mnie… za dużo.
- **Rozmowa 3:** Ten talizman… zatrzymuje czyjeś ruchy. Im więcej się ich przykleja… tym bardziej narasta klątwa.
- **Rozmowa po synchronizacji 1:** Ach… Będzie ich pan używał razem ze mną… Dziękuję. …Ach! N-nawet dla żartu nie wolno ich na mnie przyklejać!
- **Rozmowa po synchronizacji 2:** Tych, które mam na sobie… sam nie zdołam oderwać. To… taka klątwa.
- **Bezczynność:** Jeśli ma pan chwilę, dobrze jest odpocząć, patrząc w płomień. To uspokaja.
- **Synchronizacja:** Dla wyzwolenia… przyjmę nawet klątwę.
- **Wybór do składu:** Zdaje się, że jest coś, na co trzeba rzucić klątwę.
- **Wejście na etap:** Pójdę za panem.
- **Wybór w walce:** Proszę się… skupić.
- **Rozpoczęcie ataku:** Stój tak. Nie ruszaj się.
- **Przełamanie wroga:** Zwolnili.
- **Przełamanie:** Hk…
- **Pokonanie wroga:** Toną w klątwie.
- **Własna śmierć:** Ach… więc w końcu… i ja staję…
- **Udana próba:** Wyszło, jak chcieliśmy.
- **Nieudana próba:** I to też klątwa…
- **Zwycięstwo:** Udało się. Uff… To chyba przybliży nas do wyzwolenia.
- **Zwycięstwo EX CLEAR:** Wszyscy zatrzymani… Teraz możemy wyzwolić technologię.
- **Porażka:** Czyżby… przeklęty nie nadawał się nawet do tego, by przeklinać innych…

### 00 Fikser Stoczni Trzonowiec — Sinclair
Season 2: Reminiscence [M.O.R.Z.E.] · Fikserzy, Biuro Trzonowiec

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 2: Reminiscence [M.O.R.Z.E.]                                        |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20230727                                                                   |

#### Umiejętność 1 (×3): Zaciekły atak

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          2 |         +1 |      4 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Zyskuje: Drżenie (licznik +1)  
Moneta 4: [Przy trafieniu] Zyskuje: Drżenie (licznik +1)

*Od ulepszenia 2:* Jeśli licznik Drżenia na sobie wynosi co najmniej 10: moc monety +1  
Moneta 2: [Przy trafieniu] Zyskuje: Drżenie (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Nakłada: Drżenie (licznik +1)  
Moneta 4: [Przy trafieniu] Zyskuje: Drżenie (licznik +2)  
Moneta 4: [Przy trafieniu orłem] Nakłada: Drżenie (licznik +1)

*Od ulepszenia 4:* Jeśli licznik Drżenia na sobie wynosi co najmniej 10: moc monety +1  
Moneta 2: [Przy trafieniu] Zyskuje: Drżenie (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie (licznik +1)  
Moneta 4: [Przy trafieniu] Zyskuje: Drżenie (licznik +2)  
Moneta 4: [Przy trafieniu] Nakłada: Drżenie (licznik +1)

#### Umiejętność 2 (×2): Spokojnie…

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |        +12 |      1 |           +1 |    1 |
|          3 | Zazdrość | Przebicie |          4 |        +12 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 2

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Drżenie (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 4

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Drżenie (licznik +6)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 6

#### Umiejętność 3 (×1): Ryzykowne zagranie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Przebicie |          4 |         +6 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Jeśli licznik Drżenia na sobie wynosi co najmniej 10, zużywa go w całości i nakłada na cel licznik Drżenia o tej samej wartości  
[Przy trafieniu] Jeśli licznik Drżenia na sobie jest poniżej 10, zyskuje: Drżenie 6 i wywołuje na sobie Wybuch Drżenia  
Zadaje celowi obrażenia od Uderzenia równe obrażeniom od Wybuchu Drżenia

*Od ulepszenia 4:* Za każde 10 pkt licznika Drżenia na sobie: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Jeśli licznik Drżenia na sobie wynosi co najmniej 10, zużywa go w całości i nakłada na cel licznik Drżenia o tej samej wartości  
[Przy trafieniu] Jeśli licznik Drżenia na sobie jest poniżej 10, zyskuje: Drżenie 10 i wywołuje na sobie Wybuch Drżenia  
Zadaje celowi obrażenia od Uderzenia równe obrażeniom od Wybuchu Drżenia

#### Obrona: Cholerne kraby…!

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |
|          4 | Przygnębienie | obrona: blok |          8 |         +8 |      1 |           −2 |    1 |

[Przy użyciu] Zyskuje: Ochrona przed Rozerwaniem 1 (maks. 3 na turę)

#### Pasywka bojowa: Niestabilna moc

*od ulepszenia 2; posiadane 4× Przygnębienie*

Przy liczniku Drżenia 10+ po trafieniu orłem: Drżenie i licznik Drżenia nakładane na wroga efektem monety +1

#### Pasywka wsparcia: Zmodyfikowana moc

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 sojusznik z najwyższym maks. HP: Drżenie nakładane na wroga efektami jego umiejętności ataku i monet +1

#### Kwestie

- **Pozyskanie Tożsamości:** Hm… Przyszedł pan oddać łódź do naprawy? Bardzo proszę.
- **Poranne powitanie:** Jeszcze nie otworzyliśmy… Ach, ale przyniosę panu krzesło, proszę usiąść i odpocząć.
- **Popołudniowe powitanie:** Uuu… Chciałbym już zjeść na obiad coś innego… Z tych cuchnących rybą śmieciokrabów robiłem już wszystko: na parze, w zupie, z grilla, krem… i jak by nie przyrządzić, są niesmaczne!
- **Wieczorne powitanie:** Ach! Oślepiły pana iskry ze spawania? Przepraszam… Nawet po zamknięciu warsztatu muszę w wolnych chwilach pracować.
- **Rozmowa 1:** Kiedy pierwszy raz się tu obudziłem, naprawdę nic nie rozumiałem… Tułałem się bez celu i omal nie umarłem z głodu.
- **Rozmowa 2:** Nie bardzo umiem się obchodzić z maszynami… ale muszę ćwiczyć, choćby po to, żeby wrócić tam, gdzie mieszkałem. Kto wie, może to doświadczenie przyda mi się, kiedy już wrócę.
- **Rozmowa 3:** Teraz używam jej na co dzień, ale ta Osobliwość U Corp. zdumiała mnie od pierwszej chwili… Jak się coś nią połączy, części trzymają się tak, jakby od początku były jednym ciałem.
- **Rozmowa po synchronizacji 1:** Tę broń też sam przerobiłem i naprawiłem, dokładając części, dzięki temu, czego się tu nauczyłem o spawaniu i maszynach. Wygląda trochę tandetnie… ale nieźle, prawda?
- **Rozmowa po synchronizacji 2:** Doszliśmy aż tutaj dzięki ludziom z innych stoczni w okolicy. …Choć już ich nie ma.
- **Bezczynność:** Hm… Poczytam w międzyczasie książkę o naprawach.
- **Synchronizacja:** Po przeróbce moc się poprawiła… ale skoro dalej tylko łapię kraby, chyba niepotrzebnie się trudziłem.
- **Wybór do składu:** Sprzęt uruchomiony.
- **Wejście na etap:** Eee? Co się dzieje z mocą…?
- **Wybór w walce:** W sprawie naprawy?
- **Rozpoczęcie ataku:** Stabilizacja mocy… gotowe!
- **Przełamanie wroga:** Dobrze działa…!
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Uff, załatwione.
- **Własna śmierć:** Ach… wszyscy… będą czekać…
- **Udana próba:** To była dobra odpowiedź!
- **Nieudana próba:** Ach… nie o to chodziło.
- **Zwycięstwo:** Teraz wracam dokończyć zaległą robotę.
- **Zwycięstwo EX CLEAR:** Czysto poszło, prawda? Aż sam jestem z siebie dumny. Eee, ale broń… C-co się z nią dzieje?
- **Porażka:** Nie… nie myślałem, że tak będzie… Czegoś zabrakło?

### 000 Dyrektor Południowej Sekcji 4 Stowarzyszenia Cinq — Sinclair
Standard · Fikserzy, Stowarzyszenie Cinq

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 79 (+2,73 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Oddech                                                                     |
| Data aktualizacji         | 20231221                                                                   |

#### Umiejętność 1 (×3): Remise

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Obżarstwo | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Przyspieszenie] 1

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1

*Od ulepszenia 4:* Jeśli szybkość tej jednostki jest o co najmniej 2 wyższa od szybkości celu: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1

#### Umiejętność 2 (×2): Engagement

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Zyskuje: [Oddech] (licznik +1)

*Od ulepszenia 2:* Jeśli szybkość tej jednostki jest o co najmniej 2 wyższa od szybkości celu: moc monety +1  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)

*Od ulepszenia 4:* Im wyższa szybkość od szybkości celu, tym większa moc monety (+1 za każde 2 pkt różnicy, maks. 2)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)

#### Umiejętność 3 (×1): Contre Attaque

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 3:* Jeśli szybkość tej jednostki jest o co najmniej 2 wyższa od szybkości celu: moc monety +1  
[Po wygranym starciu] Zużywa: [Oddech] (licznik 10). Zyskuje efekt [Oddech] o wartości równej zużytemu licznikowi [Oddech].  
[Po wygranym starciu] Po [Pojedynek Jeden na Jednego] z umiejętnością ataku ze slotu wroga przy trafieniu nakłada: [Podatność] 1 (maks. 2 na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyzwanie na Pojedynek - Sinclair]  
Moneta 3: Obrażenia krytyczne +30%

*Od ulepszenia 4:* Im wyższa szybkość od szybkości celu, tym większa moc monety (+1 za każde 2 pkt różnicy, maks. 3)  
[Po wygranym starciu] Zużywa: [Oddech] (licznik 10). Zyskuje efekt [Oddech] o wartości równej zużytemu licznikowi [Oddech]. Jeśli cel ma efekt [Wyzwanie na Pojedynek - Sinclair], zamiast tego zyskuje efekt [Oddech] o wartości (zużyty licznik [Oddech] x 2)  
[Po wygranym starciu] Po [Pojedynek Jeden na Jednego] z umiejętnością ataku ze slotu wroga przy trafieniu nakłada: [Podatność] 1 (maks. 2 na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyzwanie na Pojedynek - Sinclair]  
Moneta 3: Obrażenia krytyczne +50%

#### Obrona: Défensive

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Obżarstwo | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

#### Pasywka bojowa: Uśpiona żądza krwi

*od ulepszenia 2; posiadane 5× Pycha*

Na koniec tury za każde 5 licznika efektu [Oddech] maks. szybkość w następnej turze +2 (maks. 6)

#### Pasywka bojowa: Uśpiona żądza krwi

*od ulepszenia 4; posiadane 5× Pycha*

Na koniec tury za każde 5 licznika efektu [Oddech] maks. szybkość w następnej turze +2 (maks. 6)  
Jeśli na początku walki wszyscy sojusznicy mają większą szybkość od wszystkich wrogów, zyskuje: [Wzrost Obrażeń od Przebicia] 1

#### Pasywka wsparcia: Za wolno

*od ulepszenia 3; rezonans 3× Pycha*

1 sojusznik z najwyższą szybkością: po udanym uniku zyskuje na następną turę: [Przyspieszenie] 1 (maks. 5 razy)

#### Kwestie

- **Pozyskanie Tożsamości:** O, och! Przepraszam! Czy t-to było za dużo…?!
- **Poranne powitanie:** D-dzień dobry~ Ma pan dziś rześki poranek? Dobrze pan wygląda!
- **Popołudniowe powitanie:** To może zjemy dziś razem obiad… Ach, och… Chwileczkę… Haa, przepraszam. Dziś też wołają mnie inni koledzy… Trudno mi odmówić.
- **Wieczorne powitanie:** Bardzo lubię zapach nocnego powietrza. Wtedy najłatwiej… skupić się na samym mieczu, można by rzec. Widzę tylko czubek ostrza. I przeciwnika.
- **Rozmowa 1:** Czasem… mam wrażenie, że to miecz mnie prowadzi. Nawet na sparingu, kiedy się ocknę, ciało jest już daleko przede mną, wie pan?
- **Rozmowa 2:** Zawsze robię wszystko byle jak i często się mylę… ale koledzy są dla mnie tacy mili, że dobrze mi się tu żyje! Hm… Choć czasem patrzą na mnie z przerażeniem. Może denerwują się, że znowu coś zepsuję?
- **Rozmowa 3:** Eee, czyli… rękę trzeba tak… Uooo?! Dobrze to robię…? Czy ten pan powinien się tak przewracać?!
- **Rozmowa po synchronizacji 1:** Trzeba myśleć, że czubek miecza już dotyka czułego punktu przeciwnika. Jakby zbliżać do siebie czubki dwóch palców, aż w pewnej chwili się zetkną. O, widział pan?
- **Rozmowa po synchronizacji 2:** Otoczenia prawie nie widzę. Siebie samego też nie. Kiedy jestem gotów… w ciemnej przestrzeni zostaje tylko przeciwnik w pojedynku.
- **Bezczynność:** Ach! Chyba mam teraz trochę wolnego. Może teraz porozmawiamy… Och, nie ma pana?
- **Synchronizacja:** Pokażę panu doskonałe skupienie. Choć tego, co ja widzę, pokazać nie mogę.
- **Wybór do składu:** Jest robota?
- **Wejście na etap:** Patrzę… na czubek miecza…
- **Wybór w walce:** …
- **Rozpoczęcie ataku:** Tam jesteś.
- **Przełamanie wroga:** Jeszcze za mało.
- **Przełamanie:** Hę?!
- **Pokonanie wroga:** Wszystkie czułe punkty przebite.
- **Własna śmierć:** Co? Jak to… Przecież dobrze… mi… szło.
- **Udana próba:** Hm… Oj, już załatwione?
- **Nieudana próba:** Nie tak? To tutaj, nie. Tutaj!
- **Zwycięstwo:** Jakoś… udało się zakończyć! Uff, chyba tym razem nic nie zepsułem?
- **Zwycięstwo EX CLEAR:** Jeszcze za mało… Och, wszyscy! Eee…? Czemu się tak cofacie?
- **Porażka:** To nie może się tak skończyć. Mogę jeszcze, jeszcze lepiej!

### 000 Fikser Biura Jutrzenka — Sinclair
Walpurgisnacht - III · Fikserzy, Biuro Jutrzenka

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - III                                                       |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20240502                                                                   |

#### Umiejętność 1 (×3): Zaciekła szarża

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          2 |         +7 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu orłem] Przy niestabilnym E.G.O: ponowne użycie monety (maks. 1 raz na umiejętność)

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu orłem] Przy niestabilnym E.G.O: ponowne użycie monety (maks. 1 raz na umiejętność)

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu orłem] Przy niestabilnym E.G.O: ponowne użycie monety (maks. 1 raz na umiejętność)

#### Umiejętność 2 (×2): Ostrze barwy zachodu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Zazdrość | Cięcie |          5 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
[Przed atakiem] Przy niestabilnym E.G.O: waga ataku +1  
[Po ataku] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 2:* Jeśli [Oparzenie] celu wynosi co najmniej 4: siła starcia +1  
[Przy użyciu] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
[Przed atakiem] Przy niestabilnym E.G.O: waga ataku +1  
[Po ataku] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 4:* Jeśli [Oparzenie] celu wynosi co najmniej 4: siła starcia +1  
[Przy użyciu] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
[Przed atakiem] Przy niestabilnym E.G.O: waga ataku +1  
- Jeśli Poczytalność wynosi 45: zamiast tego waga ataku +2  
[Po ataku] Przy niestabilnym E.G.O: traci 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

#### Umiejętność 3 (×1): Piętno

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Przebicie |          4 |         +7 |      2 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli [Oparzenie] celu wynosi co najmniej 10: moc monety +1  
Przy niestabilnym E.G.O: aktywuje się jako ‘Płonący cios’  
[Po wygranym starciu] Odzyskuje 10 pkt Poczytalności  
[Po przegranym starciu] Traci 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3

*Od ulepszenia 4:* Za każde 7 pkt efektu [Oparzenie] celu: moc monety +1 (maks. 2)  
Przy niestabilnym E.G.O: aktywuje się jako ‘Płonący cios’  
[Po wygranym starciu] Odzyskuje 10 pkt Poczytalności  
[Po przegranym starciu] Traci 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3

#### Umiejętność 4 (×0): Płonący cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |         13 |        +15 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Za każde 4 pkt sumy mocy efektu [Oparzenie] wszystkich wrogów: moc monety +1 (maks. 8)  
[Po wygranym starciu] Odzyskuje 10 pkt Poczytalności  
[Po przegranym starciu] Traci 30 pkt Poczytalności  
Rezonans Gniewu: obrażenia +5% za punkt (maks. 30%)  
[Po ataku] Traci 15 pkt Poczytalności  
Moneta 1: Za każdy punkt efektu [Oparzenie] celu: obrażenia +2,5% (maks. 100%)  
Moneta 1: [Przy trafieniu] Jeśli [Oparzenie] celu wynosi co najmniej 10, nakłada: [Oparzenie] 2 na losowych wrogów (w liczbie równej najwyższemu rezonansowi)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 10  
Moneta 1: [Po zabiciu wroga] Rozdziela moc efektu [Oparzenie] zabitego celu między losowych wrogów (maks. 10; w skupionej walce liczy się część)

*Od ulepszenia 4:* Za każde 4 pkt sumy mocy efektu [Oparzenie] wszystkich wrogów: moc monety +2 (maks. 8)  
[Po wygranym starciu] Odzyskuje 10 pkt Poczytalności  
[Po przegranym starciu] Traci 30 pkt Poczytalności  
Rezonans Gniewu: obrażenia +10% za punkt (maks. 60%)  
- Najwyższy pełny rezonans Gniewu 4+: zamiast tego +20% (maks. 120%)  
[Po ataku] Traci 15 pkt Poczytalności  
Moneta 1: Za każdy punkt efektu [Oparzenie] celu: obrażenia +4% (maks. 120%)  
Moneta 1: [Przy trafieniu] Jeśli [Oparzenie] celu wynosi co najmniej 10, nakłada: [Oparzenie] 2 na losowych wrogów (w liczbie równej najwyższemu rezonansowi)  
- Jeśli to rezonans Gniewu, nakłada dodatkowo: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 10  
Moneta 1: [Po zabiciu wroga] Rozdziela moc efektu [Oparzenie] zabitego celu między losowych wrogów (maks. 10; w skupionej walce liczy się część)

#### Obrona: Żal

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Przy niestabilnym E.G.O: za każde 2 pkt efektu [Oparzenie] celu moc bazowa +1 (maks. 10)

*Od ulepszenia 4:* Przy niestabilnym E.G.O: za każde 2 pkt efektu [Oparzenie] celu moc bazowa +1 (maks. 20)

#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 1*

Jeśli na początku tury Poczytalność wynosi co najmniej 40, zużywa 20 pkt Poczytalności i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło (potem efekt początku tury nie aktywuje się ponownie).  
Albo gdy w jednej turze zginie co najmniej 2 sojuszników i na koniec tury Poczytalność nie wynosi -45, ustawia Poczytalność na 20 i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło. (Gdy oba warunki zajdą naraz, obowiązuje wyższa wartość Poczytalności).  
  
Przy przejściu w stan niestabilnego E.G.O wychodzi z przełamania wywołanego obrażeniami lub obrażeniami przełamania. Jeśli z przełamania nie da się wyjść, przejście w stan niestabilnego E.G.O jest niemożliwe.  
  
W stanie niestabilnego E.G.O zyskuje: [Niestabilna Namiętność].  
  
Jeśli na początku tury Poczytalność wynosi 0 lub mniej, stan niestabilnego E.G.O ustaje.

#### Pasywka bojowa: 1100903

*od ulepszenia 1*



#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 2*

Jeśli na początku tury Poczytalność wynosi co najmniej 40, zużywa 20 pkt Poczytalności i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło (potem efekt początku tury nie aktywuje się ponownie).  
Albo gdy w jednej turze zginie co najmniej 2 sojuszników i na koniec tury Poczytalność nie wynosi -45, ustawia Poczytalność na 20 i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło. (Gdy oba warunki zajdą naraz, obowiązuje wyższa wartość Poczytalności).  
  
Przy przejściu w stan niestabilnego E.G.O wychodzi z przełamania wywołanego obrażeniami lub obrażeniami przełamania. Jeśli z przełamania nie da się wyjść, przejście w stan niestabilnego E.G.O jest niemożliwe.  
  
W stanie niestabilnego E.G.O zyskuje: [Niestabilna Namiętność].  
  
Jeśli na początku tury Poczytalność wynosi 0 lub mniej, stan niestabilnego E.G.O ustaje.

#### Pasywka bojowa: 1100903

*od ulepszenia 2*



#### Pasywka bojowa: Broń Warsztatu Stigma / Namiętność

*od ulepszenia 2; posiadane 5× Gniew*

Moc efektu [Oparzenie] nakładana umiejętnościami +1 (maks. 6 razy na turę)  
Przy niestabilnym E.G.O i Poczytalności 0+: moc monety +(Poczytalność/20). Przy 45 zamiast tego +3

#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 4*

Jeśli na początku tury Poczytalność wynosi co najmniej 40, zużywa 20 pkt Poczytalności i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło (potem efekt początku tury nie aktywuje się ponownie).  
Albo gdy w jednej turze zginie co najmniej 2 sojuszników i na koniec tury Poczytalność nie wynosi -45, ustawia Poczytalność na 20 i przechodzi w stan Niestabilne E.G.O::Woskowe Skrzydło. (Gdy oba warunki zajdą naraz, obowiązuje wyższa wartość Poczytalności).  
  
Przy przejściu w stan niestabilnego E.G.O wychodzi z przełamania wywołanego obrażeniami lub obrażeniami przełamania. Jeśli z przełamania nie da się wyjść, przejście w stan niestabilnego E.G.O jest niemożliwe.  
  
W stanie niestabilnego E.G.O zyskuje: [Niestabilna Namiętność].  
  
Jeśli na początku tury Poczytalność wynosi 0 lub mniej, stan niestabilnego E.G.O ustaje.

#### Pasywka bojowa: 1100903

*od ulepszenia 4*



#### Pasywka bojowa: Broń Warsztatu Stigma / Namiętność

*od ulepszenia 4; posiadane 5× Gniew*

Nakładana umiejętnościami moc i licznik +1 dla efektu [Oparzenie] (maks. 6 razy na turę)  
Przy niestabilnym E.G.O i Poczytalności 0+: moc monety +(Poczytalność/20). Przy 45 zamiast tego +3

#### Pasywka wsparcia: Rozżarzone ostrze

*od ulepszenia 3; rezonans 3× Gniew*

Gdy sojusznik na 1. miejscu w składzie trafi orłem, nakłada: [Oparzenie] (licznik +1) (maks. 4 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Czasem drżą mi ręce… Mam nadzieję, że nie wyglądam przez to na tchórza.
- **Poranne powitanie:** Ach! Wcześnie pan przyszedł. Dzisiejsze zlecenia położyłem jak zwykle na biurku.
- **Popołudniowe powitanie:** Jeśli zaraz nie weźmiemy się do pracy, może nie starczyć na czynsz za biuro.
- **Wieczorne powitanie:** Wieczorem chłodno. Może zaparzyć panu ciepłej ziołowej herbaty?
- **Rozmowa 1:** Lubi pan muzykę? Ja bardzo lubię słuchać wiolonczeli. Chciałbym się kiedyś nauczyć grać. Muzyka, którą tworzy się samemu, to pewnie zupełnie co innego.
- **Rozmowa 2:** Rozgrzana broń z Warsztatu Stigma wypala na przeciwniku charakterystyczny, nieusuwalny wzór. Nawet jeśli ktoś przeżyje, to piętno zostaje z nim do końca życia.
- **Rozmowa 3:** Ach, smakowała panu herbata? Że jako Barwny Fikser byłbym “Żółtkową Herbatką”…? No, włosy mam rzeczywiście w kolorze żółtka z tej herbaty, ale… proszę, niech pan przestanie się tak ze mnie nabijać…
- **Rozmowa po synchronizacji 1:** Czy ludzie w Mieście… nie powinni robić niczego dla innych?
- **Rozmowa po synchronizacji 2:** Dla nich… dla innych… dla kogoś… Owijałem się w te samolubne słowa. A pan nigdy nie owijał siebie w coś, co nie było panem?
- **Bezczynność:** Każdy… potrzebuje czasu, żeby uporządkować myśli.
- **Synchronizacja:** Nikt nie zapłacze za mnie, gdy jest mi smutno.
- **Wybór do składu:** Zlecenie…? To ja pójdę się przygotować.
- **Wejście na etap:** Zrobię wszystko, żeby nie być kulą u nogi.
- **Wybór w walce:** Niech i mnie starczy odwagi, by czemuś stawić czoła…
- **Rozpoczęcie ataku:** Zrobię, jak pan uzna.
- **Rozpoczęcie ataku 2:** Wciąż się boję i drżę, a jednak… nie chcę się zatrzymać.
- **Przełamanie wroga:** Bez wahania…
- **Przełamanie:** W ten sposób tylko przysparzam zmartwień…
- **Pokonanie wroga:** Odważniej!
- **Własna śmierć:** Myślałem… że będę mógł walczyć z wami do końca…
- **Udana próba:** Zrobiłem to dla was wszystkich.
- **Nieudana próba:** Nie chciałem… być przeszkodą…
- **Zwycięstwo:** Nie obyło się bez strat, ale… liczy się wynik.
- **Zwycięstwo EX CLEAR:** To było pewne zwycięstwo. Może po powrocie zrobimy przyjęcie, jak ostatnio?
- **Porażka:** To jeszcze nie czas… Muszę wezwać pomoc…

### 00 Zachodnia Sekcja 3 Stowarzyszenia Zwei — Sinclair
Season 5: Oblivion · Fikserzy, Stowarzyszenie Zwei

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 5: Oblivion                                                         |
| HP                        | 86 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +4                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 60%                                                                        |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20241010                                                                   |

#### Umiejętność 1 (×3): Obezwładniam.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Przy użyciu] Zyskuje: [Wzrost Poziomu Obrony] 1  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Przy użyciu] Zyskuje: [Wzrost Poziomu Obrony] 2  
[Przy użyciu] Przy liczniku [Drżenie] celu 4+: siła starcia +1  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Przy użyciu] Zyskuje: [Wzrost Poziomu Obrony] 2  
[Przy użyciu] Przy liczniku [Drżenie] celu 4+: siła starcia +2  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +3)  
Moneta 1: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2

#### Umiejętność 2 (×2): Przygotowanie do walki

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +5 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę na 1 innego sojusznika z [Wzrost Poziomu Obrony]: [Wzrost Poziomu Ataku] w liczbie ([Wzrost Poziomu Obrony] sojusznika/3) (1 raz/turę; maks. 3)

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Przy użyciu] Za każde 2 licznika efektu [Drżenie]: [Wzrost Poziomu Obrony] +1 (maks. 3)  
[Przy użyciu] Przy [Wzrost Poziomu Obrony] 4+: moc monety +1  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +3)  
Moneta 1: [Trafienie po wygranym starciu] Nakłada na następną turę na 1 innego sojusznika z najniższym odsetkiem HP: 2 Wzrostu Poziomu Obrony  
Moneta 2: [Przy trafieniu] Nakłada na następną turę na 1 innego sojusznika z [Wzrost Poziomu Obrony]: [Wzrost Poziomu Ataku] w liczbie ([Wzrost Poziomu Obrony] sojusznika/2) (1 raz/turę; maks. 3)

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +3  
[Przy użyciu] Za każde 2 licznika efektu [Drżenie]: [Wzrost Poziomu Obrony] +1 (maks. 3)  
[Przy użyciu] Przy [Wzrost Poziomu Obrony] 4+: moc monety +1  
[Po wygranym starciu] Zyskuje: [Drżenie] (licznik +3)  
Moneta 1: [Trafienie po wygranym starciu] Nakłada na następną turę na 2 innych sojuszników z najniższym odsetkiem HP: 2 Wzrostu Poziomu Obrony  
Moneta 2: [Przy trafieniu] Nakłada na następną turę na 2 innych sojuszników z [Wzrost Poziomu Obrony]: [Wzrost Poziomu Ataku] w liczbie ([Wzrost Poziomu Obrony] sojusznika/2) (1 raz/turę; maks. 3)

#### Umiejętność 3 (×1): Zapora

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 2 licznika efektu [Drżenie]: [Wzrost Poziomu Obrony] +1 (maks. 2)  
[Przy użyciu] Za każde 3 efektu [Wzrost Poziomu Obrony]: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę na 1 innego sojusznika z najniższym odsetkiem HP: [Wzrost Poziomu Obrony] 3  
Moneta 3: [Przy trafieniu] Zużywa: [Drżenie] (maks. licznik 8). [Drżenie] celu: licznik rośnie o zużytą wartość  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Za każde 2 licznika efektu [Drżenie]: [Wzrost Poziomu Obrony] +1 (maks. 4)  
[Przy użyciu] Za każde 3 efektu [Wzrost Poziomu Obrony]: moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę na 1 innego sojusznika z najniższym odsetkiem HP: [Wzrost Poziomu Obrony] 4  
Moneta 3: [Przy trafieniu] Zużywa: [Drżenie] (maks. licznik 8). [Drżenie] celu: licznik rośnie o zużytą wartość  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Obrona: Forma wielkiego miecza rycerzy Zwei - Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |
|          4 | Lenistwo | obrona: blok |          2 |         +9 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] W następnej turze [Prowokacja] tego slotu umiejętności +5  
[Przy użyciu] Zyskuje: [Drżenie] (licznik +2) (1 raz na turę)  
[Po wygranym starciu] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] W następnej turze [Prowokacja] tego slotu umiejętności +5  
[Przy użyciu] Zyskuje: [Drżenie] (licznik +3) (1 raz na turę)  
[Po wygranym starciu] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Początek misji ochronnej

*od ulepszenia 2; posiadane 5× Lenistwo*

Na początku walki zyskuje: [Wzrost Poziomu Obrony] w liczbie równej licznikowi Drżenia na sobie (maks. 5)

#### Pasywka wsparcia: Ochrona zleceniodawcy

*od ulepszenia 3; posiadane 4× Lenistwo*

Na koniec tury nakłada na następną turę na 1 sojusznika z najniższym odsetkiem HP: [Przyspieszenie] 1, [Wzrost Poziomu Obrony] 3

#### Kwestie

- **Pozyskanie Tożsamości:** Ocalałego, o którego pan prosi w zleceniu, przyprowadzę całego, więc… czy mógłby pan przestać celować we mnie palcem…?
- **Poranne powitanie:** …J-już rano?! Jeśli mam włożyć zbroję i zdążyć na poranny apel, muszę biec od razu…
- **Popołudniowe powitanie:** Potrzeba sporo dokumentów. Trzeba je wszystkie zebrać za dnia… Muszę się pospieszyć.
- **Wieczorne powitanie:** Nocne zlecenia ratunkowe lepiej przyjmować ostrożnie. Często sami też wpadamy w tarapaty.
- **Rozmowa 1:** Krzykliwe stroje to po części mundur rycerzy Zwei, ale… podobno w ogólnym zamęcie wzrok przyciąga nasza rzucająca się w oczy zbroja, więc wróg nie zwraca uwagi na ocalałych. Myślałem, że peleryna tylko zawadza… a to też ma swój powód.
- **Rozmowa 2:** Czasem, kiedy idę na akcję z ludźmi z innych Stowarzyszeń, czuję, że… większości chyba nie bardzo obchodzi, czy kogoś ochronią albo uratują. To prawda, że ruszamy się tylko za opłatą za zlecenie, ale… rzadko które Stowarzyszenie dba o bezpieczeństwo zleceniodawcy tak jak my.
- **Rozmowa 3:** Czasem trafiają się zlecenia ponad siły. Bardzo chciałbym odmówić, ale… jeśli ktoś płaci ogromne pieniądze, z woli Stowarzyszenia my, Fikserzy Zwei, nie możemy odmówić.
- **Rozmowa po synchronizacji 1:** Nie znoszę tego, że coraz bardziej przywykam do śmierci ludzi wokół. Choć wiem, że nic się na to nie poradzi… …Nie. Z takim słabym sercem nie ochronię niczego, tak jak tamtego dnia.
- **Rozmowa po synchronizacji 2:** Nie sądzę, żeby pragnienie bezpieczeństwa dla wszystkich było czymś złym. Tylko… ochronić wszystkich się nie da. W tym Mieście trudno ochronić choćby tych, których się kocha.
- **Bezczynność:** …Co? O-o! Niebezpiecznie jest chodzić samemu!
- **Synchronizacja:** Proszę się nie martwić. Pana, mojego podopiecznego… ochronię za wszelką cenę.
- **Wybór do składu:** Quest… przyjęty.
- **Wejście na etap:** Ten wielki miecz stanie się twym mieczem i tarczą…
- **Wybór w walce:** Złożyłem chyba wszystkie dokumenty… O co chodzi?
- **Rozpoczęcie ataku:** Zabezpieczam osobę…!
- **Przełamanie wroga:** Teraz, za mnie…!
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Eliminuję osobę niebezpieczną…
- **Własna śmierć:** Ze mną wszystko dobrze… więc póki czas… niech pan ucieka jak najdalej…
- **Udana próba:** Jeszcze jedną osobę… Pomogę tylko ten raz. Więcej się nie da.
- **Nieudana próba:** …Przepraszam, ale tego nie było w zleceniu.
- **Zwycięstwo:** Były pewne ofiary, ale… nic się nie dało zrobić. Nie można być tarczą, która ochroni wszystkich.
- **Zwycięstwo EX CLEAR:** Uratowaliśmy wszystkich ocalałych. Jak się człowiek stara, to i taki dzień… się zdarza.
- **Porażka:** Zlecenie… nieudane. Nikogo nie ochroniłem… Wszyscy zginęli…

### 000 Północna Sekcja 3 Stowarzyszenia Devyat' — Sinclair
Standard · Fikserzy, Stowarzyszenie Devyat'

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 73 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20241128                                                                   |

#### Umiejętność 1 (×3): Kufer kurierski - młot rozpadu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)

*Od ulepszenia 2:* Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
- Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 15, nakłada dodatkowo: [Rozerwanie] (licznik +1)

*Od ulepszenia 4:* Za każde 10 pkt efektu [Courier Trunk - Sinclair] lub 6 pkt efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
- Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 15, nakłada dodatkowo: [Rozerwanie] (licznik +1)

#### Umiejętność 2 (×2): Kufer kurierski - gadżet wyburzeniowy

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Obżarstwo | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie] ani licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3

*Od ulepszenia 2:* Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie] ani licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
[Przy użyciu] Jeśli [Courier Trunk - Sinclair] wynosi 20 lub mniej, zyskuje na następną turę: [Przyspieszenie] 1 (maks. 1 na turę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
- Przy [Courier Trunk - Sinclair] 15+: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
- Przy [Courier Trunk - Sinclair] 15+: [Rozerwanie] (licznik +1)

*Od ulepszenia 4:* Za każde 10 pkt efektu [Courier Trunk - Sinclair] lub 6 pkt efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie] ani licznika efektu [Rozerwanie], a zamiast tego nakładają: [Spadek Poziomu Obrony] 2 (1 raz na monetę)  
[Przy użyciu] Jeśli [Courier Trunk - Sinclair] wynosi 30 lub mniej, zyskuje na następną turę: [Przyspieszenie] 1 (maks. 1 na turę)  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Sinclair] 1  
- Jeśli [Courier Trunk - Sinclair] wynosi mniej niż 15, dodatkowo zyskuje: [Courier Trunk - Sinclair] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
- Przy [Courier Trunk - Sinclair] 15+: [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
- Przy [Courier Trunk - Sinclair] 15+: [Rozerwanie] (licznik +2)

#### Umiejętność 3 (×1): Południco… liczę na ciebie!

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie] ani licznika efektu [Rozerwanie], a zamiast tego moc ostatniej monety +2  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15: za każdy punkt efektu [Courier Trunk - Sinclair] obrażenia ostatniej monety +3% (maks. 90%)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
- Za każde 10 pkt efektu [Courier Trunk - Sinclair] dodatkowo licznik efektu [Rozerwanie] +1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
- Za każde 10 pkt efektu [Courier Trunk - Sinclair] nakłada dodatkowo: [Rozerwanie] 1 (maks. 2)  
Moneta 3: [Przy trafieniu] Jeśli nie zadziałał efekt zwiększający moc ostatniej monety tej umiejętności, na następną turę: [Przyspieszenie] 1

*Od ulepszenia 4:* Za każde 10 pkt efektu [Courier Trunk - Sinclair] lub 6 pkt efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15, a licznik efektu [Rozerwanie] co najmniej 3, efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie] ani licznika efektu [Rozerwanie], a zamiast tego moc ostatniej monety +4  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15: za każdy punkt efektu [Courier Trunk - Sinclair] obrażenia ostatniej monety +4% (maks. 120%)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
- Za każde 10 pkt efektu [Courier Trunk - Sinclair] dodatkowo licznik efektu [Rozerwanie] +1 (maks. 3)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
- Za każde 8 efektu [Courier Trunk - Sinclair]: [Rozerwanie] +1 (maks. 4)  
Moneta 3: [Przy trafieniu] Jeśli nie zadziałał efekt zwiększający moc ostatniej monety tej umiejętności, na następną turę: [Przyspieszenie] 2

#### Obrona: Procedura wsparcia kuriera i kontroli sytuacji

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 15, aktywuje się jako ‘C-chwileczkę, muszę coś naprawić…!’ (1 raz na turę)  
[Na początku walki] Jeśli ma zostać użyta ta umiejętność, zyskuje Tarczę równą ([Courier Trunk - Sinclair]/2)% maks. HP (maks. 15%, 1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Jeśli [Courier Trunk - Sinclair] wynosi co najmniej 15, aktywuje się jako ‘C-chwileczkę, muszę coś naprawić…!’ (1 raz na turę)  
[Na początku walki] Jeśli ma zostać użyta ta umiejętność, zyskuje Tarczę równą ([Courier Trunk - Sinclair])% maks. HP (maks. 25%, 1 raz na turę)

#### Obrona: C-chwileczkę, muszę coś naprawić…!

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Jeśli ma zostać użyta ta umiejętność, zyskuje Tarczę równą ([Courier Trunk - Sinclair]/2)% maks. HP (maks. 15%, 1 raz na turę)  
[Na koniec tury] Aktywuje: [Tryb Strategicznego Odpoczynku]

*Od ulepszenia 4:* [Na początku walki] Jeśli ma zostać użyta ta umiejętność, zyskuje Tarczę równą ([Courier Trunk - Sinclair])% maks. HP (maks. 25%, 1 raz na turę)  
[Na koniec tury] Aktywuje: [Tryb Strategicznego Odpoczynku]

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 1*

\<Tylko w walce ciągłej> Gdy po wycofaniu przez efekt ‘[Tryb Strategicznego Odpoczynku]’ wraca do walki, [Courier Trunk - Sinclair] maleje o połowę (1 raz na walkę, z zaokrągleniem w górę)

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 2*

\<Tylko w walce ciągłej> Gdy po wycofaniu przez efekt ‘[Tryb Strategicznego Odpoczynku]’ wraca do walki, [Courier Trunk - Sinclair] maleje o połowę (1 raz na walkę, z zaokrągleniem w górę)

#### Pasywka bojowa: Chwileczkę, proszę…

*od ulepszenia 2; posiadane 4× Obżarstwo*

Jeśli na początku tury szybkość wynosi co najmniej 6 lub jednostka ma efekt [Przyspieszenie], zyskuje Tarczę równą ([Courier Trunk - Sinclair])% maks. HP (maks. 20%)

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 4*

\<Tylko w walce ciągłej> Gdy po wycofaniu przez efekt ‘[Tryb Strategicznego Odpoczynku]’ wraca do walki, [Courier Trunk - Sinclair] maleje o połowę (1 raz na walkę, z zaokrągleniem w górę)

#### Pasywka bojowa: Chwileczkę, proszę…

*od ulepszenia 4; posiadane 4× Obżarstwo*

Jeśli na początku tury szybkość wynosi co najmniej 6 lub jednostka ma efekt [Przyspieszenie], zyskuje Tarczę równą ([Courier Trunk - Sinclair])% maks. HP (maks. 20%)  
Przy wycofaniu nakłada na następną turę na dwóch sojuszników: [Wzrost Siły Starcia] 1 (najpierw Tożsamości wchodzące z rezerwy, potem według kolejności w składzie)  
- Za każde 15 pkt efektu [Courier Trunk - Sinclair] efekt trwa o 1 turę dłużej (maks. o 2 tury)

#### Pasywka wsparcia: Ekspresowy kurier

*od ulepszenia 3; posiadane 6× Obżarstwo*

Gdy 1 sojusznik z najwyższą szybkością trafi wroga z efektem [Rozerwanie], nakłada: [Spadek Poziomu Obrony] 1 (maks. 3 na turę na wroga)

#### Kwestie

- **Pozyskanie Tożsamości:** To spakuję razem z tym i wyślę… sprawdzę trasę… cz-czemu tym razem przyjmowanie przesyłek jest takie skomplikowane?
- **Poranne powitanie:** Ostatnio często przydzielają mi nocne dostawy… do rana prawie nie spałem. Ja… muszę się chociaż teraz trochę przespać.
- **Popołudniowe powitanie:** Jak ktoś przyniesie drugie śniadanie z domu, zwykle zamarza w trakcie dostawy. Niektórzy Fikserzy wkładają je do Delivery Carrier, ale… to w sumie wbrew zasadom Stowarzyszenia Devyat'…
- **Wieczorne powitanie:** Wiem, że nocą na ulicach jest niebezpiecznie… ale muszę iść. Mam przesyłkę, którą trzeba dostarczyć przed Nocą w Zaułkach.
- **Rozmowa 1:** Fikser ze Stowarzyszenia Devyat' powinien dobrze znać obyczaje każdego Dystryktu. Szybka dostawa to jedno, ale ważne jest też, żeby nie złamać Tabu Skrzydła ani zakazów Syndykatu w danym Dystrykcie.
- **Rozmowa 2:** Czemu nie rozwozić paczek samochodem? Hm… Chyba zwykle szybciej jest iść skrótami, które wskazuje Południca.
- **Rozmowa 3:** Z większości niebezpiecznych sytuacji wyjdę cało, jeśli Południca zdejmie ograniczenie mocy, ale… wtedy z zapłaty za dostawę czasem nie zostaje ani grosz… a przede wszystkim nie zostaje nic z mojego życia.
- **Rozmowa po synchronizacji 1:** *[200 m przed panem spór między Syndykatami. Ryzyko opóźnienia dostawy. Ponownie wyszukuję trasę.]* Dziś trasa ciągle się zmienia… W lewo? *[Prowadzę nową trasą]* Mam… skakać po dachach?!
- **Rozmowa po synchronizacji 2:** Zwykle napadają na nas pośledni zbiry z Zaułków, które nic nie wiedzą o teczkach wymiarowych. Rzeczy w Delivery Carrier i tak nie da się zabrać przez tryb zabezpieczenia. A członków Palców… częściej spotyka się jako klientów.
- **Bezczynność:** …Południco. Nudzę się, nie puściłabyś jakiejś piosenki? *[Południca nie obsługuje tej funkcji.]* Co? Przecież ostatnio pani Rodion… *[Korekta. Ta SI nie obsługuje tej funkcji.]*
- **Synchronizacja:** Uhh… nie chciałem tego używać… ale żeby zdążyć…! Południco, zmiana trybu! *[Tryb Hammer. Proszę uderzać mocno w rytm drgań cząstek rozpadu.]*
- **Wybór do składu:** Nowe zlecenie dostawy?
- **Wejście na etap:** Następny adres dostawy…
- **Wybór w walce:** Eee… wołał mnie pan? Czy to może przesyłka zamówiona przez Devyat'…
- **Rozpoczęcie ataku:** Jeszcze zdążę…
- **Przełamanie wroga:** Czy mogliby państwo się odsunąć…?
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** …Przecież prosiłem, żeby się odsunąć!
- **Własna śmierć 1:** Południco… rat… *[Nie wytyczono drogi ucieczki. Brak kuriera. Południca: tryb zabezpieczenia.]*
- **Własna śmierć 2:** N-nie! Proszę mi darować ten jeden raz! Do tej pory zawsze… *[Powiadomienie. Dostawa nieudana. Kurier zostanie wkrótce odebrany. Dziękujemy za pański trud. Południca uruchamia tryb zabezpieczenia.]*
- **Udana próba:** …Następnym razem nie będę panu załatwiał takich spraw.
- **Nieudana próba:** B-byłem zajęty, nic nie mogłem poradzić.
- **Zwycięstwo:** Aaaaa! Zamówiona przesyłka dostarczona! Nie spóźniłem się, prawda? Jeszcze nie minęła planowana godzina dostawy, prawda?
- **Zwycięstwo EX CLEAR:** Zamówioną przesyłkę uda się dostarczyć przed czasem. Zleceniodawca się ucieszy.
- **Porażka:** Hah… hah… J-już prawie jestem, Południco! Jeszcze kawałek! Proszę poczekać tylko 5 minut…!

### 000 Młodszy Brat Środkowego Palca — Sinclair
Standard · Palce, Środkowy Palec

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 92 (+3,05 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 50% / 20%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20250403                                                                   |

#### Umiejętność 1 (×3): To ty?!

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Obżarstwo | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Na następną turę ten slot: [Prowokacja] 2  
[Przy użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Na następną turę ten slot: [Prowokacja] 3  
[Przy użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Na następną turę ten slot: [Prowokacja] 5  
[Przy użyciu] Odzyskuje 5 Poczytalności  
- Przy maks. Poczytalności zamiast tego: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

#### Umiejętność 2 (×2): Odpłacę z procentem

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Na następną turę ten slot: [Prowokacja] 2  
[Na początku walki] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans/3) (maks. 2, z zaokrągleniem w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: Przy rezonansie 4+ obejmującym tę umiejętność: obrażenia +10%

*Od ulepszenia 2:* Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Na następną turę ten slot: [Prowokacja] 3  
[Na początku walki] Poziom ataku tej umiejętności +(najwyższy rezonans/2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: Przy rezonansie 4+ obejmującym tę umiejętność: obrażenia +15%

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Na następną turę ten slot: [Prowokacja] 5  
[Na początku walki] Poziom ataku tej umiejętności +(najwyższy rezonans/2) (maks. 3, w dół)  
- Jeśli ten rezonans obejmuje pełny rezonans, przyrost z powyższego efektu jest podwojony  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: Przy rezonansie 3+ obejmującym tę umiejętność: obrażenia +20%

#### Umiejętność 3 (×1): Zapisz to sobie dobrze

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Za każde 2 pkt efektu [Księga Zemsty [Sinclair]]: obrażenia +1% (maks. 15%)  
Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Na początku walki] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans/2) (maks. 3, z zaokrągleniem w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 3: Obrażenia +2,5% za każdy punkt rezonansu obejmującego tę umiejętność (maks. 15%)  
Moneta 3: Za każde 10 pkt efektu [Księga Zemsty [Sinclair]]: obrażenia +7,5% (maks. 22,5%)

*Od ulepszenia 4:* Za każdy 1 pkt efektu [Księga Zemsty [Sinclair]]: obrażenia +1% (maks. 30%)  
Za każde 6 pkt efektu [Krwawienie] celu: moc monety +1 (maks. 2)  
[Na początku walki] Poziom ataku tej umiejętności +(najwyższy rezonans/2) (maks. 3, w dół)  
- Przy pełnym rezonansie w nim powyższy przyrost jest podwojony  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 3: Obrażenia +5% za każdy rezonans z tą umiejętnością (maks. 30%)  
Moneta 3: Co 10 pkt efektu [Księga Zemsty [Sinclair]]: obrażenia +15% (maks. 45%)

#### Obrona: Rozgrzejmy się na Wschodzie

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          5 |         +4 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje Tarczę równą 20% utraconego HP (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* [Na początku walki] Efekt zmienia się zależnie od sumy pełnych rezonansów Zazdrości  
- Przy 4+ kontruje umiejętnością ‘Odpłacę z procentem’  
- Przy 6+ kontruje umiejętnością ‘Zapisz to sobie dobrze’  
(Najpierw od lewych slotów panelu sterowania, maks. 2 razy na turę)  
[Na początku walki] Zyskuje Tarczę równą 30% utraconego HP (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

#### Obrona: 1101205

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Zazdrość | obrona: kontra |          4 |         +4 |      3 |           +3 |    1 |

#### Obrona: 1101206

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | obrona: kontra |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Zazdrość | obrona: kontra |          5 |         +4 |      3 |           +4 |    1 |

#### Pasywka bojowa: Środkowy Palec nie zapomina

*od ulepszenia 2; posiadane 3× Zazdrość*

Za każdym razem, gdy wróg trafi tę jednostkę, nakłada na atakującego (lub część): [Cel Odwetu] 3 (1 raz na turę)  
  
Za każdym razem, gdy wróg trafi innego sojusznika, nakłada na atakującego (lub część): [Cel Odwetu] 2 (1 raz na turę na Tożsamość)  
  
Po ataku podstawową umiejętnością ataku lub umiejętnością kontry zużywa cały efekt [Cel Odwetu] celu  
- Przy każdym zużyciu efektu [Cel Odwetu] wroga zyskuje efekt [Księga Zemsty [Sinclair]] o zużytej wartości

#### Pasywka bojowa: Środkowy Palec nie zapomina

*od ulepszenia 4; posiadane 3× Zazdrość*

Za każdym razem, gdy wróg trafi tę jednostkę, nakłada na atakującego (lub część): [Cel Odwetu] 5 (1 raz na turę)  
  
Za każdym razem, gdy wróg trafi innego sojusznika, nakłada na atakującego (lub część): [Cel Odwetu] 2 (1 raz na turę na Tożsamość)  
- Jeśli ten sojusznik należy do Środkowego Palca, nakłada dodatkowo: [Cel Odwetu] 3  
  
Po ataku podstawową umiejętnością ataku lub umiejętnością kontry zużywa cały efekt [Cel Odwetu] celu  
- Przy każdym zużyciu efektu [Cel Odwetu] wroga zyskuje efekt [Księga Zemsty [Sinclair]] o zużytej wartości

#### Pasywka wsparcia: Kryjemy cię

*od ulepszenia 3; posiadane 5× Zazdrość*

Na początku walki 1 sojusznik z najniższym procentem aktualnego HP zyskuje: [Wzrost Poziomu Obrony] 2

#### Pasywka wsparcia: Kryjemy cię

*od ulepszenia 4; posiadane 5× Zazdrość*

Na początku walki 1 sojusznik z najniższym procentem aktualnego HP zyskuje: [Wzrost Poziomu Obrony] 2  
- Jeśli cel należy do Środkowego Palca, zyskuje dodatkowo: [Wzrost Poziomu Ataku] 2

#### Kwestie

- **Pozyskanie Tożsamości:** Wszystko, co mieliśmy załatwić, wykreślone… Teraz trzeba powiedzieć Starszemu Bratu, że możemy ruszać na tych złodziejskich gnojów od kuponów do fryzjera, na których tak czekał.
- **Poranne powitanie:** No. Dzień dobry. …Słuchaj, podobno przy dzisiejszym posiłku zejdzie do nas Wielka Siostra. …Nie trzęś się tak. Pomogę ci.
- **Popołudniowe powitanie:** Wybaczcie, lepiej zjedzcie obiad beze mnie. Muszę się powoli szykować do drogi na wschód.
- **Wieczorne powitanie:** Nic się nie działo? Uff… Już zaszło słońce. Średni Brat chyba wyszedł doglądać interesów… a my… hm, może od razu wykonamy wyroki z drobniejszych pozycji w rejestrze? Żeby nadążyć za Starszym Bratem, trzeba to wcześniej pozamykać.
- **Rozmowa 1:** W H Corp. niedługo Dzień Przebudowy, nie? To całe robactwo zaszyte w Zaułkach wylezie na wierzch… parszywi skazańcy z odroczeniem, co tylko zajmują strony w rejestrze. Załatwmy przy okazji wszystkich.
- **Rozmowa 2:** Normalnie zajęłaby się tym rodzina ze wschodu… ale Starszy Brat chce osobiście wymierzyć karę, więc nie ma rady.
- **Rozmowa 3:** W księdze… doszło kilka krzywd, o których mówiła rodzina z Dystryktu 8. No to tak: jak je za nich pomścimy i wykreślimy, rodzina ze wschodu przymknie oko na to, że trochę tu poszalejemy… To się chyba nazywa sąsiedzka pomoc?
- **Rozmowa po synchronizacji 1:** Ale utrudniasz. Wystarczy przyjąć wyrok, po co się stawiać i robić taki bajzel? Jak już trafisz do księgi, to gdziekolwiek pójdziesz, Środkowy Palec kiedyś cię znajdzie.
- **Rozmowa po synchronizacji 2:** Za parę takich drobnych przysług odpuszczają nam prośbę naszego Starszego Brata. Szerokie serce, aż za szerokie. W podzięce trzeba by im kupić chociaż parę drogich pigułek…
- **Bezczynność:** …Polecić coś wartego zobaczenia w Dystrykcie 8, Starszy Bracie?
- **Synchronizacja:** Aha… dobra, dobra. Nie wrzeszczcie, po kolei. Starszy Brat… dokąd idzie?
- **Wybór do składu:** Proszę zdać się na mnie, poprowadzę po H Corp. i Dystrykcie 8.
- **Wejście na etap:** Wykreślajmy po kolei i odpłacajmy, jedno po drugim.
- **Wybór w walce:** Ktoś inny się wtrącił?
- **Rozpoczęcie ataku:** Zmiażdżę cię.
- **Przełamanie wroga:** Nie stawiaj się.
- **Przełamanie:** Ty… gnoju!
- **Pokonanie wroga:** …Dobra, wykreślone z księgi.
- **Własna śmierć:** Khh… khh. Choćbym zginął… ty zostaniesz w księdze.
- **Udana próba:** Cieszę się, jeśli moje przewodnictwo się przydało. Starszy Bracie.
- **Nieudana próba:** …Nie można tego po prostu przeciąć na pół?
- **Zwycięstwo:** W końcu się odpłaciliśmy, ale zginęło wielu z rodziny. Przecież dopiero co jedliśmy razem… Na pewno… pomszczę was.
- **Zwycięstwo EX CLEAR:** Za wzorowe wykonanie wyroków z księgi Starszy Brat dał nam parę pigułek z żółwia, za trud. Ci, którzy pierwszy raz są w Dystrykcie 8, mają szczęście. Bo to rzadka rzecz.
- **Porażka:** …Porażka nic nie znaczy. To nie porażka Środkowego Palca, tylko moja. A Środkowy Palec zawsze dopnie swojej zemsty.

### 000 Soldato II Wschodniego Kciuka — Sinclair
Season 6: Zàng Huā Yín · Palce, Soldato II, Kciuk

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 6: Zàng Huā Yín                                                     |
| HP                        | 79 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oparzenie, Drżenie                                                         |
| Data aktualizacji         | 20250619                                                                   |

#### Umiejętność 1 (×3): Zgodnie z etykietą.

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 2:* [Przy użyciu] Co 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 4:* [Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Drżenie] celu jest specjalnym Drżeniem: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

#### Umiejętność 2 (×2): Szacunek dla Kciuka.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli suma efektów [Oparzenie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 6, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Przy użyciu] Efekty [Oparzenie] i [Drżenie] celu: co 6 pkt sumy moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie - Żar] celu wynosi 10+: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 6, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: obrażenia +10% (maks. 30%)  
[Przy użyciu] Jeśli specjalne Drżenie celu wynosi co najmniej 10: moc bazowa +2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie - Żar] celu wynosi 10+: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 6, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 3 (×1): Kompresja ciągu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 8 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Przy [Żarzący Nabój Miotający] 3+: moc bazowa +1  
Moneta 1: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 1: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 2: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 2: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +20%  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 3: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 3: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +20%  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Po zużyciu efektu [Żarzący Nabój Miotający] wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Za każde 8 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Przy [Żarzący Nabój Miotający] 3+: moc bazowa +3, obrażenia +30%, zmienia się w: [Niezniszczalna Moneta]  
Moneta 1: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 1: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +25%  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 2: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 2: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +25%  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 3: Zużywa: [Żarzący Nabój Miotający] 1  
Moneta 3: Jeśli przez efekt tej monety [Żarzący Nabój Miotający] zostaje zużyty: obrażenia +25%  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Po zużyciu efektu [Żarzący Nabój Miotający] wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli w tej umiejętności [Żarzący Nabój Miotający] zostaje zużyty 3 razy, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Obrona: Żelazna garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego za każde trafienie: [Drżenie] 1 (3 razy na turę)

*Od ulepszenia 4:* Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego za każde trafienie: [Drżenie] 2 (4 razy na turę)

#### Pasywka bojowa: Bagnety

*od ulepszenia 2*

Stale: ma: [Żarzący Nabój Miotający] 15  
  
Po zużyciu efektu [Żarzący Nabój Miotający] przez umiejętność lub pasywkę zyskuje na następną turę efekt [Wzrost Obrażeń] o zużytej wartości (maks. 3)  
  
Przy rzucie monetą, która zużywa efekt [Żarzący Nabój Miotający], atak nie zostaje anulowany nawet przy braku efektu [Żarzący Nabój Miotający], lecz przy trafieniu tą monetą nie działają efekty nakładające [Oparzenie] ani zwiększające licznik efektu [Oparzenie]

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 2; rezonans 3× Pycha*

Gdy 1 sojusznik o najwcześniejszej pozycji w składzie spośród Tożsamości używających efektu [Amunicja] kończy atak, a [Amunicja] tej Tożsamości wynosi mniej niż połowę (z zaokrągleniem w górę), jednostka zużywa efekt [Żarzący Nabój Miotający] w liczbie równej zużytemu przez nią efektowi [Amunicja] i tyle, ile wyniosło zużycie efektu [Żarzący Nabój Miotający], uzupełnia tej Tożsamości [Amunicja], którego ona używa. (Maks. zużycie: 3) (1 raz na walkę)  
  
- Jeśli Tożsamość otrzymująca [Amunicja] należy do Kciuka i jest wyższa rangą od tej jednostki, uzupełnia o 1 więcej używany przez nią [Amunicja]  
- [Amunicja] z osobną mocą i licznikiem: moc i licznik są uzupełniane losowo  
- Jeśli moc lub licznik ma maksymalną wartość, uzupełnia [Amunicja] po stronie, która jej nie ma

#### Pasywka bojowa: Bagnety

*od ulepszenia 3*

Stale: ma: [Żarzący Nabój Miotający] 15  
  
Po zużyciu efektu [Żarzący Nabój Miotający] przez umiejętność lub pasywkę zyskuje na następną turę efekt [Wzrost Obrażeń] o zużytej wartości (maks. 3)  
  
Przy rzucie monetą, która zużywa efekt [Żarzący Nabój Miotający], atak nie zostaje anulowany nawet przy braku efektu [Żarzący Nabój Miotający], lecz przy trafieniu tą monetą nie działają efekty nakładające [Oparzenie] ani zwiększające licznik efektu [Oparzenie]

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 3; rezonans 3× Pycha*

Gdy 1 sojusznik o najwcześniejszej pozycji w składzie spośród Tożsamości używających efektu [Amunicja] kończy atak, a [Amunicja] tej Tożsamości wynosi mniej niż połowę (z zaokrągleniem w górę), jednostka zużywa efekt [Żarzący Nabój Miotający] w liczbie równej zużytemu przez nią efektowi [Amunicja] i tyle, ile wyniosło zużycie efektu [Żarzący Nabój Miotający], uzupełnia tej Tożsamości [Amunicja], którego ona używa. (Maks. zużycie: 3) (1 raz na walkę)  
  
- Jeśli Tożsamość otrzymująca [Amunicja] należy do Kciuka i jest wyższa rangą od tej jednostki, uzupełnia o 1 więcej używany przez nią [Amunicja]  
- [Amunicja] z osobną mocą i licznikiem: moc i licznik są uzupełniane losowo  
- Jeśli moc lub licznik ma maksymalną wartość, uzupełnia [Amunicja] po stronie, która jej nie ma

#### Pasywka bojowa: Bagnety

*od ulepszenia 4*

Stale: ma: [Żarzący Nabój Miotający] 15  
  
Po zużyciu efektu [Żarzący Nabój Miotający] przez umiejętność lub pasywkę zyskuje na następną turę efekt [Wzrost Obrażeń] o zużytej wartości (maks. 3)  
  
Przy rzucie monetą, która zużywa efekt [Żarzący Nabój Miotający], atak nie zostaje anulowany nawet przy braku efektu [Żarzący Nabój Miotający], lecz przy trafieniu tą monetą nie działają efekty nakładające [Oparzenie] ani zwiększające licznik efektu [Oparzenie]

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 4; rezonans 3× Pycha*

Gdy 1 sojusznik o najwcześniejszej pozycji w składzie spośród Tożsamości używających efektu [Amunicja] kończy atak, a [Amunicja] tej Tożsamości wynosi mniej niż połowę (z zaokrągleniem w górę), jednostka zużywa efekt [Żarzący Nabój Miotający] w liczbie równej zużytemu przez nią efektowi [Amunicja] i tyle, ile wyniosło zużycie efektu [Żarzący Nabój Miotający], uzupełnia tej Tożsamości [Amunicja], którego ona używa. (Maks. zużycie: 5) (1 raz na walkę)  
  
- Jeśli Tożsamość otrzymująca [Amunicja] należy do Kciuka i jest wyższa rangą od tej jednostki, uzupełnia o 1 więcej używany przez nią [Amunicja]  
- [Amunicja] z osobną mocą i licznikiem: moc i licznik są uzupełniane losowo  
- Jeśli moc lub licznik ma maksymalną wartość, uzupełnia [Amunicja] po stronie, która jej nie ma

#### Pasywka wsparcia: Przeładowanie

*od ulepszenia 3; rezonans 4× Pycha*

Gdy 1 sojusznik o najwcześniejszej pozycji w składzie spośród Tożsamości używających efektu [Amunicja] kończy atak, a [Amunicja] tej Tożsamości wynosi mniej niż połowę, odzyskuje ona [Amunicja] w ilości równej połowie maksimum (z zaokrągleniem w górę, 1 raz na walkę, maks. odzyskany [Amunicja]: 5)  
  
- [Amunicja] z osobną mocą i licznikiem: moc i licznik są odzyskiwane losowo  
- Jeśli moc lub licznik ma maksymalną wartość, odzyskuje [Amunicja] po stronie, która jej nie ma  
- Gdy żadna Tożsamość nie używa efektu [Amunicja], ten efekt nie działa

#### Kwestie

- **Pozyskanie Tożsamości:** Słucham rozkazów uważnie. Po prostu… patrzę w dół, żeby nie ośmielić się spojrzeć przełożonym w oczy.
- **Poranne powitanie:** …Wstało słońce, trzeba iść zbierać haracz. Gdybym się guzdrał i zmusił przełożonych, żeby sami się tym zajęli… nie byłbym godny Kciuka.
- **Popołudniowe powitanie:** Na obiad muszę trochę poczekać. Mogę jeść dopiero wtedy, kiedy państwo Soldato Terzo i Quarto skończą posiłek.
- **Wieczorne powitanie:** Wieczorami uczę się o innych organizacjach. Badam nowe firmy i grupy i staram się choć z grubsza określić ich rangi. Tylko tak… mogę rzadziej uchybiać etykiecie.
- **Rozmowa 1:** Hm. Czyszczenie nabojów lepiej zostawić Soldato Primo. Jestem już przecież Soldato Secondo… pora skończyć z czyszczeniem nabojów i przejść do ważnego zadania donoszenia nabojów państwu Capo.
- **Rozmowa 2:** Warto wyrobić sobie nawyk myślenia przed mówieniem. Leczenie języka albo szczęki ukaranych za niestosowne słowo sporo kosztuje. Oczywiście… wymiana na protezę wychodzi taniej. Mnie się… to nie uśmiecha.
- **Rozmowa 3:** …Walka bagnetem to podstawowa umiejętność w Kciuku. Kiedy nie można strzelać, nic nie daje takiej pewności jak ostry bagnet i solidna kolba. A że Kciuk Wschodni na co dzień walczy bagnetem z użyciem naboi miotających… jesteśmy w tym wyjątkowo dobrzy.
- **Rozmowa po synchronizacji 1:** Kciuk jest dżentelmeński. Zupełnie inny niż przypadkowe Nakazy, okrutna estetyka czy lojalność jak kajdany. Uznać to, co ktoś osiągnął, cenić to wysoko i być mu posłusznym, to przecież nic trudnego, prawda?
- **Rozmowa po synchronizacji 2:** Primo, Secondo, Terzo, Quarto. Nawet w tej samej randze są drobne stopnie wyżej i niżej. Dzięki tym subtelnym różnicom… możemy traktować innych jeszcze bardziej dżentelmeńsko i grzecznie.
- **Bezczynność:** …Kto mówi bez zastanowienia, ten choćby niechcący popełni nietakt.
- **Synchronizacja:** Co za brak manier. Nie wykonaliście rozkazu Underbossa, a ośmielacie się jeszcze oddychać.
- **Wybór do składu:** Będę czekał na miejscu, dopóki pan nie rozkaże.
- **Wejście na etap:** Rozkaz.
- **Wybór w walce:** Właśnie wykonuję zadanie, które pan wyznaczył.
- **Rozpoczęcie ataku:** Wykonam rozkaz.
- **Przełamanie wroga:** Każdy ma swoje miejsce…
- **Przełamanie:** Życie oddane etykiecie…
- **Pokonanie wroga:** Współczucie chyba nie jest nam potrzebne.
- **Własna śmierć:** Mam nadzieję, że nie popełniłem nietaktu…
- **Udana próba:** Zadanie, które pan rozkazał, wykonane.
- **Nieudana próba:** …Nie wywiązałem się z obowiązku, więc proszę o stosowną karę.
- **Zwycięstwo:** Nie było idealnie, ale wykonałem wszystkie rozkazy. Mam nadzieję… że jest pan zadowolony.
- **Zwycięstwo EX CLEAR:** To zaszczyt meldować o doskonałym zwycięstwie! To na pewno… zasługa przełożonych, z Kierownikiem na czele.
- **Porażka:** Nie ma kogo winić, nie spełniłem swojej roli… Muszę zapłacić za swoje braki.

### 000 Wataha Heishou - Gałąź You — Sinclair
Season 6: Zàng Huā Yín [Wiosenne Szlify] · Heishou, Wataha Heishou - Gałąź You, H Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 6: Zàng Huā Yín [Wiosenne Szlify]                                   |
| HP                        | 75 (+2,5 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Rozerwanie, Oparzenie                                                      |
| Data aktualizacji         | 20250828                                                                   |

#### Umiejętność 1 (×3): Och, niech zapach płonącej krwi…

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +2 |      3 |           +1 |    1 |
|          3 | Żądza  | Cięcie |          2 |         +3 |      3 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu orłem] Nakłada: [Rozerwanie] (licznik +1)

#### Umiejętność 2 (×2): …rozpali mój szał.

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          4 | Obżarstwo | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu orłem] Jeśli ma efekt [Krwawy Płomień] lub aktualne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu orłem] Jeśli ma efekt [Krwawy Płomień] lub aktualne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)

*Od ulepszenia 4:* [Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu orłem] Jeśli ma efekt [Krwawy Płomień] lub aktualne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)  
Moneta 3: [Przy trafieniu orłem] Dodatkowe obrażenia od Gniewu: 10% końcowych obrażeń tej monety

#### Umiejętność 3 (×1): Rzeź krwawego płomienia

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +3 |      4 |           +3 |    3 |
|          4 | Gniew  | Cięcie |          4 |         +3 |      4 |           +3 |    3 |

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
[Na początku walki] Jeśli ma efekt [Krwawy Płomień] lub aktualne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Krwawy Płomień] 1  
[Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
[Po przegranym starciu] Nakłada na cel i na siebie: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
Obrażenia +1% za każde 2% sumy utraconego HP celu i własnego (maks. 50%)  
[Na początku walki] Jeśli ma efekt [Krwawy Płomień] lub aktualne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Krwawy Płomień] 1  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 20% utraconego HP: siła starcia +1 (maks. 2)  
[Po przegranym starciu] Nakłada na cel i na siebie: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu orłem] Dodatkowe obrażenia od Obżarstwa: 10% końcowych obrażeń tej monety  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 4: [Przy trafieniu orłem] Zadaje wszystkim celom dodatkowe obrażenia od Obżarstwa równe 20% końcowych obrażeń tej monety

#### Obrona: Śmiertelny cios osaczonego koguta

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Obżarstwo | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] Zyskuje na następną turę: [Krwawy Płomień] 3  
[Przy użyciu] Jeśli ma efekt [Krwawy Płomień]: moc monety +1  
[Po przegranym starciu] Nakłada na cel i na siebie: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Przy użyciu] Zyskuje na następną turę: [Krwawy Płomień] 3  
[Przy użyciu] Jeśli suma efektów [Oparzenie] i [Rozerwanie] celu wynosi co najmniej 10: moc bazowa +1  
[Przy użyciu] Jeśli ma efekt [Krwawy Płomień]: moc monety +1  
[Przy użyciu] Za każde 3% HP utraconego łącznie w tej walce: obrażenia tej umiejętności +1% (maks. 30%)  
[Po przegranym starciu] Nakłada na cel i na siebie: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

#### Pasywka bojowa: Kogut bojowy [鬪鷄]

*od ulepszenia 1*

Gdy z Władcą Hongyuan, Hong Lu, aktywuje się [Wedle Rozkazu], Władca Hongyuan Hong Lu zyskuje przez [Skażenie Pigułkami Heishou] poniższy efekt  
- Przy nakładaniu umiejętnością mocy lub licznika efektu [Rozerwanie] nakłada: [Oparzenie] 1 (3 razy na turę)  
  
Obrażenia od efektu [Oparzenie] nie przełamują i nie obniżają HP poniżej 1.  
  
W turze wejścia z rezerwy lub powrotu zyskuje: [Krwawy Płomień] 3

#### Pasywka bojowa: Kogut bojowy [鬪鷄]

*od ulepszenia 2*

Gdy z Władcą Hongyuan, Hong Lu, aktywuje się [Wedle Rozkazu], Władca Hongyuan Hong Lu zyskuje przez [Skażenie Pigułkami Heishou] poniższy efekt  
- Przy nakładaniu umiejętnością mocy lub licznika efektu [Rozerwanie] nakłada: [Oparzenie] 1 (3 razy na turę)  
  
Obrażenia od efektu [Oparzenie] nie przełamują i nie obniżają HP poniżej 1.  
  
W turze wejścia z rezerwy lub powrotu zyskuje: [Krwawy Płomień] 3

#### Pasywka bojowa: Upijmy się walką

*od ulepszenia 2; posiadane 3× Gniew, posiadane 3× Obżarstwo*

Przy trafieniu celu z efektem [Rozerwanie] 7+ z szansą (najwyższy rezonans) x 15% nakłada: [Oparzenie] 1 (4 razy na turę)  
  
Jeśli na koniec walki ma efekt [Oparzenie], na początku następnej tury zyskuje: [Krwawy Płomień] 1, [Wzrost Obrażeń od Gniewu] 1, [Wzrost Obrażeń od Obżarstwa] 1  
  
Na początku walki za każde 20% utraconego HP zyskuje: [Wzrost Poziomu Ataku] 1, [Wzrost Poziomu Obrony] 1 (maks. 3)

#### Pasywka wsparcia: Ostrze krwawego płomienia

*od ulepszenia 3; posiadane 3× Gniew, posiadane 3× Obżarstwo*

Gdy sojusznik o najwyższej szybkości swoją umiejętnością nakłada na wroga moc efektu [Oparzenie] lub [Rozerwanie], nakłada: [Oparzenie], [Rozerwanie] (moc 1) (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Nasz pan pozwolił kogutom zapiać. Wreszcie… nadszedł czas, by nadziewać i wydłubywać robactwo, które roi się w Hongyuan.
- **Poranne powitanie:** Drzemać na grzędzie… to takie nudne. Oby nasz nowy pan jak najprędzej wezwał nas, koguty…
- **Popołudniowe powitanie:** Zanim zajmę się głodem… muszę ostudzić tę kipiącą wolę walki. Jeśli nie ma zadania, to choćby się pobić z innym kogutem… to znaczy, posparingować…
- **Wieczorne powitanie:** Kogut niech strzeże nocy. Jeśli nawet nocą nie trzeba niczego ukrywać przed światem… to proszę powierzyć tę noc nam, kogutom. Nie wężom ani zającom.
- **Rozmowa 1:** Od chwili, gdy w ciało wsiąkła pigułka You, my, koguty, musimy szukać walki. Pole bitwy, gdzie bryzga krew i sypią się iskry, i bicie tam skrzydłami! …Tylko to staje się jedyną radością życia.
- **Rozmowa 2:** Każda z dwunastu Gałęzi Heishou budzi strach z innego powodu, ale dla zwykłych mieszkańców Hongyuan, dalekich od władzy, najbardziej złowróżbni jesteśmy chyba my, koguty. Bo jeśli idziemy szeregiem główną ulicą, to znak, że gdzieś w Hongyuan zaczęła się otwarta wojna.
- **Rozmowa 3:** Gdy zaczyna się zadanie, rzucamy się na każdy cichy dźwięk, na każdy złowrogi cień. Niczego nie przepuścimy. Więc… proszę trzymać się z dala. W żarze bitwy nie ma czasu rozróżniać, kto jest kim, chyba że to inny kogut.
- **Rozmowa po synchronizacji 1:** Moje ruchy wydają się panu lekkomyślne? Jeśli mogę ciąć choć raz więcej, zdobyć choć jedną głowę więcej… nieważne, jak to wygląda. Po prostu wymachuję ręką, żeby szybko ciąć, ciąć i ciąć.
- **Rozmowa po synchronizacji 2:** Ostrze Krwawego Płomienia nie ma głowni; płynie w nim za to specjalny olej H Corp. Dopiero gdy krew zetknie się z bronią i od tarcia buchnie ogień, Ostrze Krwawego Płomienia nabiera kształtu.
- **Bezczynność:** …Nawet we śnie nie tracimy czujności, więc proszę spokojnie odpocząć.
- **Synchronizacja:** Nie ma pan czego żałować. Nie ginie pan tu przez pecha ani przez niełaskę naszego pana. Po prostu byłeś beznadziejnie słaby.
- **Wybór do składu:** Nasz pan… sypnął ziarnem.
- **Wejście na etap:** Z grzędy na pole bitwy.
- **Wybór w walce:** …Proszę uważać. Kto na polu bitwy rozgląda się jak wiejski kurak, tego zadziobie kogut, któremu zawrzała krew.
- **Rozpoczęcie ataku:** Rozłożyć skrzydła, wbić szpony.
- **Przełamanie wroga:** Zapędziłem cię w kąt, dalej nie uciekniesz.
- **Przełamanie:** …Tfu.
- **Pokonanie wroga:** …Nie żyje. Dokąd teraz…
- **Własna śmierć:** Chciałem zostać na tym polu bitwy… aż do świtu…
- **Udana próba:** …Skończyło się, zanim zdążyłem się rozgrzać.
- **Nieudana próba:** Może za bardzo upił mnie żar bitwy…
- **Zwycięstwo:** Tyle nie wystarczy, by spełnić wolę naszego pana. Trzeba nacierać mocniej, płonąć goręcej, rozpostrzeć pióra.
- **Zwycięstwo EX CLEAR:** Jeden ród - wymieciony. Byle nasz pan sypnął ziarnem… my, koguty, nie zostawimy na arenie żadnego robactwa, którym się brzydzi. Dowiedliśmy, na co przydają się koguty. Więc, mój panie… proszę wskazać nam następne pole bitwy, na którym zatrzepoczemy skrzydłami…
- **Porażka:** Pazury pękają… skrzydła się osmalają… mięso się drze… ale do ostatniego tchu… jeszcze… jeszcze… walczyć…! Khh…

### 000 Dom Pająków: Uczeń Małego Palca — Sinclair
Season 7: Kumo no ito · oti on akA · Dom Pająków

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35%                                                                  |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Oddech, Krwawienie                                                         |
| Data aktualizacji         | 20260205                                                                   |

#### Umiejętność 1 (×3): Seria ciosów

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
[Przy użyciu] Przy [Oddech] 6+: moc monety +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
[Przy użyciu] Za każde 6 pkt efektu [Oddech] na sobie: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 2: [Trafienie krytyczne orłem] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)

#### Umiejętność 2 (×2): Bezimienne cięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          5 |         +5 |      2 |           +3 |    3 |
|          3 | Pycha  | Cięcie |          6 |         +5 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Rozproszony Ostrzał]  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +10%  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* [Rozproszony Ostrzał]  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc bazowa +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +10%  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Trafienie krytyczne orłem] Ponowne użycie tej monety (1 raz na umiejętność)

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
[Przy użyciu] Za każde 6 pkt efektu [Oddech] na sobie: moc bazowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: Obrażenia krytyczne +10%  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Trafienie krytyczne orłem] Ponowne użycie tej monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie orłem] Przy [Lazurowe Ostrze w Blasku Księżyca] 10+: ponowne użycie tej monety (1 raz na umiejętność)

#### Umiejętność 3 (×1): Cios spadającej gwiazdy

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          6 |        +12 |      1 |           +5 |    1 |
|          4 | Gniew  | Cięcie |          8 |        +14 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Obrażenia +30% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)  
[Przy użyciu] Jeśli [Lazurowe Ostrze w Blasku Księżyca] na sobie wynosi 20, wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
[Przy użyciu] Za każde 4 pkt efektu [Oddech] na sobie: moc monety +1 (maks. 3)  
[Przy użyciu] Za każde 4 pkt efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie: moc bazowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Oddech] 5  
  
[Przed atakiem] Za każde 10 pkt efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie: waga ataku +1 (maks. 2)  
[Po ataku] Za każdy punkt wagi ataku dodanej przez tę umiejętność zużywa: [Lazurowe Ostrze w Blasku Księżyca] 7  
Moneta 1: Obrażenia krytyczne +50%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Trafienie krytyczne orłem] Obrażenia od Cięcia równe 25% końcowych obrażeń tej monety

*Od ulepszenia 4:* Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)  
[Przy użyciu] Jeśli [Lazurowe Ostrze w Blasku Księżyca] na sobie wynosi 20, wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
[Przy użyciu] Za każde 4 pkt efektu [Oddech] na sobie: moc monety +1 (maks. 5)  
[Przy użyciu] Za każde 4 pkt efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie: moc bazowa +1 (maks. 5)  
[Przy użyciu] Zyskuje: [Oddech] 7  
  
[Przed atakiem] Za każde 10 pkt efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie: waga ataku +1 (maks. 2)  
[Po ataku] Za każdy punkt wagi ataku dodanej przez tę umiejętność zużywa: [Lazurowe Ostrze w Blasku Księżyca] 5  
Moneta 1: Obrażenia krytyczne +70%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 5  
Moneta 1: [Trafienie krytyczne orłem] Obrażenia od Cięcia równe 25% końcowych obrażeń tej monety

#### Obrona: Obrona [Strzeż]

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |         +8 |      1 |           +2 |    1 |
|          4 | Pycha   | obrona: blok |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
Jeśli na początku tury moc efektu [Oddech] na sobie wynosi co najmniej 25, zmienia się w ‘Zwrot’  
  
[Na początku walki] Zyskuje: [Oddech] 6 (1 raz na turę)  
[Na początku walki] Zyskuje: [Oddech] (licznik +1) (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
Jeśli na początku tury moc efektu [Oddech] na sobie wynosi co najmniej 25, zmienia się w ‘Zwrot’  
  
[Na początku walki] Zyskuje: [Oddech] 8 (1 raz na turę)  
[Na początku walki] Zyskuje: [Oddech] (licznik +2) (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

#### Obrona: Zwrot

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje Tarczę równą wartości efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie (1 raz na turę)  
[Na początku walki] Zyskuje: [Oddech] (licznik +4) (1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Zyskuje Tarczę równą wartości efektu [Lazurowe Ostrze w Blasku Księżyca] na sobie (1 raz na turę)  
[Na początku walki] Zyskuje: [Oddech] (licznik +4) (1 raz na turę)  
[Po udanym uniku] Zyskuje na następną turę: [Wzrost Obrażeń Krytycznych] 1 (maks. 2 razy na turę)

#### Pasywka bojowa: Umysł skupiony w jednym

*od ulepszenia 1*

Na koniec tury moc efektu [Oddech] powyżej 25 (maks. 15) zamienia w: [Lazurowe Ostrze w Blasku Księżyca]  
  
Jeśli na początku walki w tej turze nie ma w slotach umiejętności ataku (w tym E.G.O), odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [Wzrost Mocy Cięcia] 1

#### Pasywka bojowa: Umysł skupiony w jednym

*od ulepszenia 2*

Na koniec tury moc efektu [Oddech] powyżej 25 (maks. 15) zamienia w: [Lazurowe Ostrze w Blasku Księżyca]  
  
Jeśli na początku walki w tej turze nie ma w slotach umiejętności ataku (w tym E.G.O), odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [Wzrost Mocy Cięcia] 1

#### Pasywka bojowa: Ortodoksyjne ostrze

*od ulepszenia 2; rezonans 2× Pycha*

Na początku walki zyskuje: [Oddech] (rezonans Pychy / 2) +1 (maks. 4, w dół)  
  
Jeśli na koniec walki moc [Oddech] na sobie to 20+: [Oddech] (licznik +1)

#### Pasywka wsparcia: Spokój ducha

*od ulepszenia 3; rezonans 2× Pycha*

1 sojusznik o najwyższej szybkości z umiejętnością obronną w slocie na początku walki odzyskuje 5 pkt Poczytalności i zyskuje 5 pkt Tarczy

#### Kwestie

- **Pozyskanie Tożsamości:** Ja, nędzny, wciąż nie jestem godzien przejąć imienia Gwiazdy. Na ów dzień mogę tylko służyć mojej pani i nieustannie hartować samego siebie.
- **Poranne powitanie:** Muszę złożyć mojej pani poranne uszanowanie. Nie jestem tam mile widziany, ale gdy widzę, jak co dzień jęczy i nawet sen nie przynosi jej ukojenia… tak, trzeba postępować zgodnie z cnotą człowieczeństwa.
- **Popołudniowe powitanie:** Znów minęła ponad połowa dnia. Gdy tak bezczynnie trwonię czas, przychodzi mi na myśl mój nadchodzący kres i ogarnia mnie niepokój, ale… …kiedy patrzę na zamieszanie, jakie wywołują tamci, myślę, że może jednak tak jest lepiej.
- **Wieczorne powitanie:** Moja pani niczego ode mnie, marnego, nie oczekuje… Żeby nie przetrwonić wszystkich dni w gnuśności, muszę tej nocy zadbać, by miecz nie zardzewiał, i ćwiczyć, by nie zardzewiało ciało.
- **Rozmowa 1:** Dziecko Kciuka… znów chyba ucierpiało od swojego Ojca. Surowe karcenie za błędy jest ważne, ale gdy przekracza miarę… czy to jeszcze cnota obyczajności? Och, choć wyrzucono go na dwór, znów idzie dolewać Ojcu trunku…
- **Rozmowa 2:** Chwileczkę… cicho. W dni, gdy nie mam zleceń na zewnątrz, jest tu ktoś, na kogo muszę uważać, więc trzeba się nie zdradzać… O? Dziś nigdzie nie poszedłeś, siedzisz w Domu Pająków. To co, obejrzałeś tego “Szermierza w ulewie”, o którym ci mówiłam? Ej, nie uciekaj…!
- **Rozmowa 3:** Ludzkie serce to doprawdy otchłań nie do zgłębienia. Czy ta dłoń, która teraz gładzi własne dziecko, porusza się z prawdziwego uczucia, czy tylko wykonuje to, co każe Nakaz…
- **Rozmowa po synchronizacji 1:** Choć mój miecz podobno upodabnia się bez końca… ten, kto był jego oryginałem, ponoć władał nim w sposób nieporównywalny. Jaka to była osoba… Mnie, nędznemu, pozostaje tylko wyobraźnia, więc po prostu ćwiczę miecz, by upodobnić się jeszcze bardziej.
- **Rozmowa po synchronizacji 2:** Ojcowie Domu Pająków otrzymują z góry każdy swoje zadania, a ich uczniowie w nich pomagają albo dostają inne. Tymczasem… ponoć osoba przede mną wykonała wszystkie zadania Ojców sama. Przyjąć w jednym ciele nauki i zadania, w których zawiera się bitewna estetyka każdego z Ojców… to zda się okrutny stopień wtajemniczenia, trudny do wyobrażenia.
- **Bezczynność:** Ojców tamtych dzieci… nie bardzo rozumiem, ale… czasem łapię się na tym, że… zazdroszczę. Czy z miłości, czy z niechęci… to jednak jakaś uwaga.
- **Synchronizacja:** To pierwsze od dawna zlecenie od mojej pani. By nie przynieść wstydu Lazurowemu Ostrzu w Blasku Księżyca, którego mnie nauczyła, będę cenił tę szansę…!
- **Wybór do składu:** Jeśli to wezwanie, stawię się z radością.
- **Wejście na etap:** …Nareszcie.
- **Wybór w walce:** Jednym cięciem wielu…!
- **Rozpoczęcie ataku:** Oto pokaz.
- **Przełamanie wroga:** Proszę się tak łatwo nie poddawać.
- **Przełamanie:** Hhh…!
- **Pokonanie wroga:** O krok bliżej czystej drogi miecza.
- **Własna śmierć:** Ulotne życie… śmierć zapisana z góry… a jednak smutno mi jedynie… że nie przejmę imienia Gwiazdy.
- **Udana próba:** Moja pani wciąż powierza mi tylko takie błahostki…
- **Nieudana próba:** Skoro wciąż nie zasłużyłem na miano Małego Palca… musi być ku temu powód…
- **Zwycięstwo:** Zabrakło… odrobiny. Nic nie szkodzi. Nawet jeśli w tym życiu nie zdobędę imienia Gwiazdy, samo podążanie śladami mojej pani pozwoli mi wykuć samego siebie.
- **Zwycięstwo EX CLEAR:** Jak się podobał pokaz? Ja, nędzny, sądzę, że coś na nim zyskałem. Jeśli wrócę z ich głowami i stanę przed moją panią… może tym razem wymówi imię Gwiazdy Mądrości Ziemi… kto wie.
- **Porażka:** Moja przydatność… najwyraźniej skończyła się tutaj. Wciąż miękki i tępy miecz… ni służba mojej wątłej pani, ni szczyt sztuki miecza… wszystko zostało w pół drogi…

### 000 Haute Couture:: Szkarłatny Bóg Le Rouge — Sinclair
Season 8: Punctum · Le Rouge, Sisyphe

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 8: Punctum                                                          |
| HP                        | 77 (+2,9 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–6 / 4–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 55%                                                                        |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Ładunek, Krwawienie                                                        |
| Data aktualizacji         | 20261015                                                                   |

#### Umiejętność 1 (×3): La Pulsion

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Obżarstwo | Przebicie |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Obżarstwo | Przebicie |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +5)  
- Jeśli cel to sojusznik, dodatkowo zyskuje: [Pulsowanie] (licznik +5)  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)  
- Cel odzyskuje HP równe 10% swoich maks. HP  
· Jeśli cel należy do Le Rouge, zamiast tego zabiera mu HP równe 20% jego maks. HP i nakłada: [Wzrost Mocy] 2  
- Cel odzyskuje 10 pkt Poczytalności  
· Przy maks. Poczytalności zamiast tego [Ładunek] celu: licznik +4

*Od ulepszenia 2:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +5)  
- Jeśli cel to sojusznik, dodatkowo zyskuje: [Pulsowanie] (licznik +5)  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)  
- Cel odzyskuje HP równe 10% swoich maks. HP  
· Jeśli cel należy do Le Rouge, zamiast tego zabiera mu HP równe 20% jego maks. HP i nakłada: [Wzrost Mocy] 2  
- Cel odzyskuje 10 pkt Poczytalności  
· Przy maks. Poczytalności zamiast tego [Ładunek] celu: licznik +4

*Od ulepszenia 4:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Waga ataku rośnie o (moc efektu [Pulsowanie] na sobie - 1) (maks. 2)  
- Cele poboczne: najpierw sojusznicy z Le Rouge, według najniższego procentu HP  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +5)  
- Jeśli cel to sojusznik, dodatkowo zyskuje: [Pulsowanie] (licznik +5)  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)  
- Cel odzyskuje HP równe (10 + moc efektu [Pulsowanie] na sobie)% swoich maks. HP (maks. 15%)  
· Jeśli cel należy do Le Rouge, zamiast tego zabiera mu HP równe 20% jego maks. HP i nakłada: [Wzrost Mocy] 2  
- Cel odzyskuje pkt Poczytalności w liczbie (10 + moc efektu [Pulsowanie] na sobie) (maks. 15)  
· Przy maks. Poczytalności zamiast tego [Ładunek] celu: licznik +4

#### Umiejętność 2 (×2): L'Appétit

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          4 |         +4 |      2 |           +2 |    1 |
|          3 | Gniew  | Przebicie |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +3)  
[Przy użyciu] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty  
- Nakłada: [Rozpaczliwy Głód] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Ładunek] (licznik +4)  
- Jeśli cel należy do Le Rouge, zabiera mu HP równe 10% jego maks. HP i nakłada: [Wzrost Poziomu Ataku] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3

*Od ulepszenia 2:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Za każde 3 pkt licznika efektu [Pulsowanie] na sobie: siła starcia +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +3)  
[Przy użyciu] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty  
- Nakłada: [Rozpaczliwy Głód] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Ładunek] (licznik +4)  
- Jeśli cel należy do Le Rouge, zabiera mu HP równe 10% jego maks. HP i nakłada: [Wzrost Poziomu Ataku] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3

*Od ulepszenia 4:* [Nie można zmienić celu]  
[Biegunowość]  
  
[Przy użyciu] Za każde 2 pkt mocy efektu [Pulsowanie] na sobie: waga ataku +1 (maks. 2)  
- Cele poboczne: najpierw sojusznicy z Le Rouge, według najwyższego procentu HP  
  
[Przy użyciu] Za każde 3 pkt licznika efektu [Pulsowanie] na sobie: siła starcia +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +3)  
[Przy użyciu] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy  
Moneta 1: [Po ataku tą monetą] Jeśli cel to sojusznik, działają poniższe efekty  
- Nakłada: [Wzrost Siły Starcia] 1, [Rozpaczliwy Głód] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Ładunek] (licznik +4)  
- Jeśli cel należy do Le Rouge, zabiera mu HP równe 10% jego maks. HP i nakłada: [Wzrost Poziomu Ataku] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3

#### Umiejętność 3 (×1): Le Baptême rouge

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Na początku walki] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich i nakłada: [Wzrost Poziomu Ataku] 3  
- Wybiera sojuszników z co najmniej 50% HP, według najwyższego aktualnego HP  
- Sojusznicy z Le Rouge z co najmniej 2 pkt HP mają pierwszeństwo bez względu na HP; zamiast tego zabiera im HP równe 25% maks. HP i dodatkowo nakłada: [Wzrost Mocy Ataku] 1  
  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
  
[Przy użyciu] Jeśli ma efekt [Szał], wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
- Jeśli [Pulsowanie] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)

*Od ulepszenia 4:* [Na początku walki] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich i nakłada: [Wzrost Poziomu Ataku] 3  
- Wybiera sojuszników z co najmniej 50% HP, według najwyższego aktualnego HP  
- Sojusznicy z Le Rouge z co najmniej 2 pkt HP mają pierwszeństwo bez względu na HP; zamiast tego zabiera im HP równe 25% maks. HP i dodatkowo nakłada: [Wzrost Mocy Ataku] 1  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
  
[Przy użyciu] Jeśli ma efekt [Szał], wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
- Jeśli [Pulsowanie] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1  
[Przy użyciu] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Nieustanny Głód] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Zyskuje: [Nieustanny Głód] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)  
Moneta 3: [Przy trafieniu] Zyskuje: [Nieustanny Głód] 3

#### Umiejętność 4 (×0): Je vous aide

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych  
  
Jeśli ma efekt [Szał]: obrażenia +50%  
[Przy użyciu] Zyskuje: [Nieustanny Głód] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 2:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych  
  
Jeśli ma efekt [Szał]: obrażenia +50%  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 4)  
[Przy użyciu] Zyskuje: [Nieustanny Głód] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 4:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych  
  
Jeśli ma efekt [Szał]: obrażenia +50%  
Obrażenia +5% za każdy 1% utraconego HP celu (maks. 100%)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 4)  
[Przy użyciu] Zyskuje: [Nieustanny Głód] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Żądzę] 1 (1 raz na turę)

#### Umiejętność 5 (×0): Je m'expulse

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Przebicie |          3 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [L'Abject] 1

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Pulsowanie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [L'Abject] 2

#### Umiejętność 6 (×0): Je m'abjecte

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Przebicie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
  
[Przed atakiem] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich  
- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP  
- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +15%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [L'Abject] 1  
- Jeśli ma efekt [Szał], zamiast tego nakłada 2  
Moneta 3: [Przy trafieniu] Nakłada: [Podatność na Żądzę] 1 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
  
[Przed atakiem] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich  
- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP  
- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +15%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [L'Abject] 1  
- Jeśli ma efekt [Szał], zamiast tego nakłada 2  
Moneta 3: [Przy trafieniu] Nakłada: [Podatność na Żądzę] 1 (1 raz na turę)

#### Umiejętność 7 (×0): La Demande

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          5 |         +5 |      2 |           +3 |    1 |

*Od ulepszenia 3:* [Wyklucza starcie]  
Umiejętność tylko dla efektu [Szlachetna Godność]  
Ta umiejętność nie aktywuje umiejętności obronnych  
  
Za każde 3 pkt efektu [Krwawienie] celu: obrażenia +5% (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Usuwa cały efekt [L'Abject] celu i nakłada na następną turę: [Podatność na Żądzę] 1 (1 raz na turę)

*Od ulepszenia 4:* [Wyklucza starcie]  
Umiejętność tylko dla efektu [Szlachetna Godność]  
Ta umiejętność nie aktywuje umiejętności obronnych  
  
Za każde 3 pkt efektu [Krwawienie] celu: obrażenia +5% (maks. 30%)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Usuwa cały efekt [L'Abject] celu i nakłada na następną turę: [Podatność na Żądzę] 2 (1 raz na turę)

#### Umiejętność 8 (×0): Le Manque-à-être

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Przebicie |          7 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 3:* [Wyklucza starcie]  
[Nie można zmienić celu]  
[Biegunowość]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
  
[Przy użyciu] Zyskuje na następną turę: [Spętanie] 5  
Moneta 1: [Po ataku tą monetą] Cel wychodzi z przełamania

*Od ulepszenia 4:* [Wyklucza starcie]  
[Nie można zmienić celu]  
[Biegunowość]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
Moneta 1: [Po ataku tą monetą] Cel wychodzi z przełamania  
Moneta 1: [Po ataku tą monetą] Cel odzyskuje HP równe 15% swoich maks. HP

#### Umiejętność 9 (×0): La Voracité

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Szlachetna Godność]  
Jeśli na początku tury [Nieustanny Głód] wynosi 150, zmienia się w ‘La Castration’ (1 raz na turę)  
  
[Przy użyciu] Jeśli ma efekt [Szał], wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
- Jeśli [Pulsowanie] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1  
  
[Przed atakiem] Zabiera 3 innym sojusznikom HP równe 15% maks. HP każdego z nich  
- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP  
- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +10%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 1: [Przy trafieniu] Na głównym celu nakłada dodatkowo efekt [L'Abject] o wartości równej liczbie celów brakujących do wagi ataku tej umiejętności  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Przy trafieniu] Wywołuje efekt [Krwawienie] celu (1 raz). [Krwawienie] celu: licznik -1

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Szlachetna Godność]  
Jeśli na początku tury [Nieustanny Głód] wynosi 150, zmienia się w ‘La Castration’ (1 raz na turę)  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
  
[Przy użyciu] Jeśli ma efekt [Szał], wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
- Jeśli [Pulsowanie] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1  
[Przy użyciu] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)  
  
[Przed atakiem] Zabiera 3 innym sojusznikom HP równe 15% maks. HP każdego z nich  
- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP  
- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +10%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 1: [Przy trafieniu] Na głównym celu nakłada dodatkowo efekt [L'Abject] o wartości równej liczbie celów brakujących do wagi ataku tej umiejętności  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Przy trafieniu] Wywołuje efekt [Krwawienie] celu (1 raz). [Krwawienie] celu: licznik -1

#### Umiejętność 10 (×0): La Castration

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +3 |      5 |           +5 |    3 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przed użyciem] Jeśli [Nieustanny Głód] wynosi mniej niż 150, zmienia się w ‘La Voracité’  
  
[Na początku walki] Zabiera pozostałym sojuszniczym Tożsamościom z Le Rouge po 50% aktualnego HP i nakłada: [Szał] 3  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] głównego celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
[Po ataku] Zużywa w całości: [Nieustanny Głód]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 1: [Przy trafieniu] Na głównym celu nakłada dodatkowo efekt [L'Abject] o wartości równej liczbie celów brakujących do wagi ataku tej umiejętności  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Przy trafieniu] Usuwa cały efekt [L'Abject] celu i nakłada na następną turę efekt [Podatność na Żądzę] o usuniętej wartości (maks. 3)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy trafieniu] Wywołuje efekt [Krwawienie] celu (1 raz). [Krwawienie] celu: licznik -1

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Szlachetna Godność]  
[Przed użyciem] Jeśli [Nieustanny Głód] wynosi mniej niż 150, zmienia się w ‘La Voracité’  
  
[Na początku walki] Zabiera pozostałym sojuszniczym Tożsamościom z Le Rouge po 50% aktualnego HP i nakłada: [Szał] 3  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] głównego celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3: moc monety +1  
[Przy użyciu] Jeśli ma efekt [Szał]: moc monety +1  
[Przy użyciu] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)  
  
[Po ataku] Zużywa w całości: [Nieustanny Głód]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 1: [Przy trafieniu] Na głównym celu nakłada dodatkowo efekt [L'Abject] o wartości równej liczbie celów brakujących do wagi ataku tej umiejętności  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Przy trafieniu] Usuwa cały efekt [L'Abject] celu i nakłada na następną turę efekt [Podatność na Żądzę] o usuniętej wartości (maks. 3)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy rzucie monetą] Zużywa: [Pulsowanie] (licznik maks. 15), zadawane obrażenia +(zużyty licznik efektu [Pulsowanie] x 3)%  
Moneta 5: [Przy trafieniu] Wywołuje efekt [Krwawienie] celu (1 raz). [Krwawienie] celu: licznik -1

#### Obrona: La Fuite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Na początku walki] Jeśli nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [Pulsowanie])% maks. HP i podnosi licznik efektu [Pulsowanie] do 15 (1 raz na turę)  
  
[Po udanym uniku] Zyskuje: [Pulsowanie] (licznik +2) (2 razy na turę)

*Od ulepszenia 4:* [Na początku walki] Jeśli nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [Pulsowanie])% maks. HP i podnosi licznik efektu [Pulsowanie] do 15 (1 raz na turę)  
  
[Po udanym uniku] Zyskuje: [Pulsowanie] (licznik +2) (2 razy na turę)

#### Obrona: La Garde

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |

[Garda Podejmująca Starcie]  
Ta umiejętność liczy się tylko jako Osłanianie samego użytkownika  
Po przyjęciu ciosu podczas używania tej umiejętności [Nieustanny Głód] u Sinclaira (Haute Couture:: Szkarłatny Bóg Le Rouge) rośnie o 2  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Moneta 1: [Niezniszczalna Moneta]

#### Obrona: Le Trait unaire

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 3:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Szlachetna Godność]  
[Na początku walki] Jeśli nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [Pulsowanie])% maks. HP i podnosi licznik efektu [Pulsowanie] do 15 (1 raz na turę)  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [L'Abject] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Szlachetna Godność]  
[Na początku walki] Jeśli nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [Pulsowanie])% maks. HP i podnosi licznik efektu [Pulsowanie] do 15 (1 raz na turę)  
  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli moc efektu [Pulsowanie] na sobie wynosi co najmniej 3/5: moc monety +1/+2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [L'Abject] 1  
Moneta 2: [Przy trafieniu] Jeśli ma efekt [Szał], nakłada: [L'Abject] 1

#### Pasywka bojowa: La Moisson

*od ulepszenia 1*

Gdy efekt podstawowej umiejętności tej jednostki zabiera sojusznikowi HP, nie może go to przełamać ani obniżyć jego HP poniżej 1  
  
Przy rezonansie Żądzy 3+ na koniec walki nakłada na następną turę efekt [Rozpaczliwy Głód] na innych sojuszników w liczbie (rezonans Żądzy / 3) (z zaokrągleniem w górę)  
- Najpierw sojusznicy z Le Rouge, według kolejności w składzie  
  
Gdy używa na sojuszniku umiejętności z efektem [Biegunowość], nakłada: [Asysta] 1 na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP (1 raz na turę)  
Po podstawowym ataku innego sojusznika z cechą [Tożsamość Ładunku], jeśli główny cel przeżyje, używa na tym wrogu ‘Je vous aide’ (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 1*

Przy aktywacji efektu [Krwawienie] zyskuje: [Pulsowanie] (licznik +1) (maks. 10 razy na turę)  
  
Jeśli na koniec walki nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik co najmniej 15,  
zużywa cały licznik efektu [Pulsowanie] i zyskuje na następną turę: [Szał] 3  
- Odzyskuje Poczytalność równą (zużyty licznik ponad 15 x 3) (maks. 15)  
  
Gdy znika [Szał], zużywa cały licznik efektu [Pulsowanie] i odzyskuje HP równe (zużyty licznik x 2)  
  
Za każde 10 pkt licznika efektu [Pulsowanie] zużytych łącznie w walce zyskuje: [Pulsowanie] (moc 1)  
  
Podstawowe umiejętności ataku i kontry podejmujące starcie liczą się jako umiejętności dające licznik efektu [Ładunek]

#### Pasywka bojowa: La Moisson

*od ulepszenia 2*

Gdy efekt podstawowej umiejętności tej jednostki zabiera sojusznikowi HP, nie może go to przełamać ani obniżyć jego HP poniżej 1  
  
Przy rezonansie Żądzy 3+ na koniec walki nakłada na następną turę efekt [Rozpaczliwy Głód] na innych sojuszników w liczbie (rezonans Żądzy / 3) (z zaokrągleniem w górę)  
- Najpierw sojusznicy z Le Rouge, według kolejności w składzie  
  
Gdy używa na sojuszniku umiejętności z efektem [Biegunowość], nakłada: [Asysta] 1 na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP (1 raz na turę)  
Po podstawowym ataku innego sojusznika z cechą [Tożsamość Ładunku], jeśli główny cel przeżyje, używa na tym wrogu ‘Je vous aide’ (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 2*

Przy aktywacji efektu [Krwawienie] zyskuje: [Pulsowanie] (licznik +1) (maks. 10 razy na turę)  
  
Jeśli na koniec walki nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik co najmniej 15,  
zużywa cały licznik efektu [Pulsowanie] i zyskuje na następną turę: [Szał] 3  
- Odzyskuje Poczytalność równą (zużyty licznik ponad 15 x 3) (maks. 15)  
  
Gdy znika [Szał], zużywa cały licznik efektu [Pulsowanie] i odzyskuje HP równe (zużyty licznik x 2)  
  
Za każde 10 pkt licznika efektu [Pulsowanie] zużytych łącznie w walce zyskuje: [Pulsowanie] (moc 1)  
  
Podstawowe umiejętności ataku i kontry podejmujące starcie liczą się jako umiejętności dające licznik efektu [Ładunek]

#### Pasywka bojowa: Koniec dzieciństwa (la Fin de l'enfance)

*od ulepszenia 3*

Zyskuje efekt [Nieustanny Głód] według poniższych warunków (maks. 50 na turę)  
- Przy zużyciu licznika efektu [Pulsowanie]: tyle, ile zużyto  
- Przy leczeniu innego sojusznika własną podstawową umiejętnością: tyle, ile HP faktycznie odzyskał  
- Za każde 10 pkt HP utraconych łącznie przez sojuszników: 1  
- Przy trafieniu podstawowym atakiem innej sojuszniczej Tożsamości z Le Rouge: 2  
- Na koniec tury: 5 za każdą inną sojuszniczą Tożsamość z Le Rouge  
  
Jeśli na koniec tury nie ma efektu [Szlachetna Godność], a [Nieustanny Głód] wynosi co najmniej 100,  
na początku następnej tury dolna umiejętność w skrajnym lewym slocie zmienia się w ‘La Voracité’  
  
Gdy w tej walce po raz pierwszy w slocie znajdzie się ‘La Voracité’ lub ‘La Castration’, na początku walki zyskuje: [Rozpaczliwy Głód] i [Szlachetna Godność] oraz usuwa swoje progi przełamania  
- Wstawione podstawowe umiejętności zmieniają się w umiejętności tylko dla Szlachetnej Godności  
- Podstawowe umiejętności wymierzone w sojusznika stają się atakiem jednostronnym na losowego wroga  
- Po ataku umiejętnością wywołaną tym efektem zużywa w całości: [Nieustanny Głód]  
  
Jeśli na koniec tury ma efekt [Szlachetna Godność], a [Nieustanny Głód] wynosi 150,  
to gdy na początku następnej tury w slotach nie ma ‘La Voracité’, zmienia 1 podstawową umiejętność w ‘La Voracité’ (najpierw dolną w skrajnym lewym slocie)

#### Pasywka bojowa: La Moisson

*od ulepszenia 3*

Gdy efekt podstawowej umiejętności tej jednostki zabiera sojusznikowi HP, nie może go to przełamać ani obniżyć jego HP poniżej 1  
  
Przy rezonansie Żądzy 3+ na koniec walki nakłada na następną turę efekt [Rozpaczliwy Głód] na innych sojuszników w liczbie (rezonans Żądzy / 3) (z zaokrągleniem w górę)  
- Najpierw sojusznicy z Le Rouge, według kolejności w składzie  
- Jeśli ma efekt [Szlachetna Godność]: o 1 sojusznika więcej (maks. 4)  
  
Jeśli nie ma efektu [Szlachetna Godność]:  
- Gdy używa na sojuszniku umiejętności z efektem [Biegunowość], nakłada: [Asysta] 1 na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP (1 raz na turę)  
- Po podstawowym ataku innego sojusznika z cechą [Tożsamość Ładunku], jeśli główny cel przeżyje, używa na tym wrogu ‘Je vous aide’ (1 raz na turę)  
  
Jeśli ma efekt [Szlachetna Godność]:  
- Zyskuje: [Szkarłatna Kołyska]  
- Na obecnym polu walki aktywuje: [Buffet [Buffet]]  
- Na koniec tury zyskuje na następną turę: [Rozpaczliwy Głód]  
- Na początku walki nakłada: [Asysta] na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP  
- Po ataku podstawową umiejętnością ataku na wroga, jeśli [L'Abject] głównego celu wynosi 5, używa ‘La Demande’ (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 3*

Przy aktywacji efektu [Krwawienie] zyskuje: [Pulsowanie] (licznik +1) (maks. 10 razy na turę)  
  
Jeśli na koniec walki nie ma efektu [Szał], a [Pulsowanie] na sobie ma licznik co najmniej 15,  
zużywa cały licznik efektu [Pulsowanie] i zyskuje na następną turę: [Szał] 3  
- Odzyskuje Poczytalność równą (zużyty licznik ponad 15 x 3) (maks. 15)  
  
Gdy znika [Szał], zużywa cały licznik efektu [Pulsowanie] i odzyskuje HP równe (zużyty licznik x 2)  
  
Za każde 10 pkt licznika efektu [Pulsowanie] zużytych łącznie w walce zyskuje: [Pulsowanie] (moc 1)  
  
Podstawowe umiejętności ataku i kontry podejmujące starcie liczą się jako umiejętności dające licznik efektu [Ładunek]

#### Pasywka bojowa: Les Pouvoirs de la vie

*od ulepszenia 3; posiadane 2× Żądza, posiadane 2× Obżarstwo*

Gdy obrażenia przełamią sojusznika z Le Rouge, używa na nim ‘Le Manque-à-être’ (1 raz na turę, z wyjątkiem wymuszonego przełamania)  
  
Jeśli nie ma efektu [Szlachetna Godność]:  
- Gdy obrażenia przełamią sojusznika spoza Le Rouge, używa na nim ‘Le Manque-à-être’ (1 raz na walkę, z wyjątkiem wymuszonego przełamania)  
  
Jeśli ma efekt [Szlachetna Godność]:  
- Gdy inna sojusznicza Tożsamość z Le Rouge otrzyma obrażenia sprowadzające HP do 0, jej HP nie spada poniżej 1 i odzyskuje ona HP równe 50% maks. HP (z zaokrągleniem w górę, 1 raz na walkę na Tożsamość)

#### Pasywka wsparcia: Pożeranie bez umiaru

*od ulepszenia 3; rezonans 3× Żądza*

Na początku walki nakłada na 1 sojusznika z najniższym HP: [Wzrost Poziomu Ataku] 2  
Po ataku umiejętnością ten sojusznik odzyskuje HP równe 5% swoich maks. HP (min. 1, 1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Pamięć i doświadczenie. Czym z nich mogę dowieść siebie?  Wróciłem na górę, żeby znaleźć odpowiedź, której nikt mi nie daje.
- **Poranne powitanie:** Kiedy sezon znów się zaczyna, wkrótce się kończy. A kiedy się kończy, znów zaczyna się nowy. Choć dzieje się w nich to samo, tak naprawdę wszystko się powtarza. …Przez Głosy, nie, przez Olbrzymów.
- **Popołudniowe powitanie:** Myślałem, że głos z zewnątrz… światło słoneczne odpowie na moje pytanie. Ale… światło słoneczne tylko mi kibicowało, nie dało żadnej odpowiedzi. Może ja wciąż… niczego naprawdę nie pragnę…
- **Wieczorne powitanie:** Koniec sezonu… wyprzedaż…? Nie rozumiem. Dlaczego to odkładacie? Jeśli się nie sprzeda, trzeba wszystko zjeść. Od tego, co blisko, po to, co daleko, bez reszty.
- **Rozmowa 1:** To naprawdę straszne, kiedy to, co się wie, dzieje się dokładnie tak, jak się wie. Ale dlaczego Czarny Bóg… wciąż chce z góry ustalić każdy koniec? Jaką wartość ma to powtarzanie… które kręci się w miejscu…
- **Rozmowa 2:** …Im dłuższa wędrówka, tym więcej słów, których nie mogę nikomu przekazać, i zdań, których nikt nie zrozumie, nawet gdy je powiem. Dlatego coraz częściej mówię do siebie. Kiedy coś przeżuwam, głód trochę słabnie.
- **Rozmowa 3:** Dlaczego po śmierci wszystko się kończy? Dlaczego po śmierci nie można zacząć od nowa? Ja… nie rozumiem. Nie podoba mi się to. Czy po śmierci wszystko nie mogłoby znów zatoczyć koła? Żeby nie wahać się przy wyborze… żeby móc ciągle doświadczać…
- **Rozmowa po synchronizacji 1:** Kiedy poznawałem to, czego nie znałem, nie było mi zimno. Gdy pusta dusza czymś się wypełniała, głód zupełnie znikał mi z głowy. Ale teraz, gdy wiem już wszystko… jest mi zimno i samotnie.
- **Rozmowa po synchronizacji 2:** Ten głód, nie mój, a jednak nie umiem myśleć o nim inaczej niż jak o swoim… to łaknienie… napełniam i napełniam, a i tak nie mogę go napełnić. Każda nitka, z której jestem utkany… to czyjeś życzenie przybite gwoździem głodu. Nieznośny głód, instynkt, to zapewne mój los.
- **Bezczynność:** Pruj tylko piękne nitki… rośnij zdrowo… rośnij…
- **Synchronizacja:** Wreszcie Buffet jest gotowy… My, ja, pożremy wszystko w domu towarowym. Żeby nikt już nigdy nie głodował.
- **Wybór do składu:** Żeby dosięgnąć tego, czego pragnę, nie mogę się zatrzymać.
- **Wejście na etap:** Odziany w cnotę, coraz wyżej.
- **Wybór w walce 1:** …Dlaczego mnie pan wezwał?
- **Wybór w walce 2:** …Jeśli chcesz o coś zapytać, podnieś rękę i czekaj. Odpowiem na wszystko po kolei.
- **Rozpoczęcie ataku 1:** Już nie mogę się zatrzymać.
- **Rozpoczęcie ataku 2:** Niech się leje.
- **Przełamanie wroga 1:** Proszę się odsunąć…
- **Przełamanie wroga 2:** Piję, ile każe pragnienie.
- **Przełamanie 1:** Boli…
- **Przełamanie 2:** Boli…
- **Pokonanie wroga 1:** …Proszę spadać na dno.
- **Pokonanie wroga 2:** Pożeram, ile każe głód, nic więcej.
- **Własna śmierć 1:** Następnym razem… dalej…
- **Własna śmierć 2:** …Nie chciałem, żeby już bolało…
- **Udana próba:** Po prostu już to wiedziałem. To nie… boska przepowiednia.
- **Nieudana próba:** To najlepszy sposób, żeby wyrwać się przeznaczeniu.
- **Zwycięstwo:** Utkano mnie z głodu bez dna… taka uczta mnie nie nasyci. Przynieś więcej. Postaw przede mną wszystkie przysmaki, które ukrył Czarny Bóg. Żebym mógł pożreć bez reszty wszystko, co widzę.
- **Zwycięstwo EX CLEAR:** Czarny Boże. U kresu tej wędrówki na pewno… wyrwę się z losu, na który patrzysz.
- **Porażka:** …I tym razem byłem doświadczeniem. Wciąż jestem tylko doświadczeniem, które łapczywie wszystko pożera…

### 000 Fikser Biura Klin — Sinclair
Walpurgisnacht - X · Fikserzy, Biuro Klin

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - X                                                         |
| HP                        | 72 (+2,52 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Oddech, Drżenie                                                            |
| Data aktualizacji         | 20261112                                                                   |

#### Umiejętność 1 (×3): Zderzenie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Obżarstwo | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] 1  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +1  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Klin - Don Quixote] 1

*Od ulepszenia 2:* [Przy użyciu] Za każde 4 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +2  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Klin - Don Quixote] 1

*Od ulepszenia 4:* [Przy użyciu] Za każde 4 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +2  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Klin - Don Quixote] 1

#### Umiejętność 2 (×2): Na fali natarcia

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] 2  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +5% (maks. 15%)

*Od ulepszenia 4:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +5% (maks. 20%)

#### Umiejętność 3 (×1): Zamach włócznią

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Pycha  | Przebicie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +1  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] Obrażenia +20%  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 4  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 4: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +10% (maks. 40%)  
Moneta 4: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia +20%  
Moneta 4: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +3  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] Obrażenia +30%  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 4  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 4: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +10% (maks. 40%)  
Moneta 4: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia +30%  
Moneta 4: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 4 (×0): Przebiję cię szybko i pewnie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          4 |         +5 |      3 |           +4 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Także aktywowana zamiast umiejętności obronnej liczy się jako umiejętność ataku: nie obejmują jej zmiany mocy obrony, obejmują zmiany mocy ataku  
Za każde 2 pkt efektu [Klin - Don Quixote] celu: siła starcia +1 (maks. 4)  
[Przy użyciu] Jeśli suma mocy [Oddech] na sobie i mocy [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +1  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] Obrażenia +20%  
[Po ataku] [Klin - Don Quixote] celu całkowicie znika  
[Po ataku] Sojusznicza Tożsamość Outis, szefa Biura Klin: [Zwycięski Impet] +3  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 4  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +10% (maks. 40%)  
Moneta 3: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia +30%  
Moneta 3: [Przy trafieniu] Ponowne użycie tej monety (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 3: [Ponowne użycie: trafienie] Obrażenia od Przebicia równe ([Klin - Don Quixote] celu x 6)% końcowych obrażeń tej monety (maks. 48%)  
Moneta 3: [Ponowne użycie: trafienie] Wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

*Od ulepszenia 4:* Także aktywowana zamiast umiejętności obronnej liczy się jako umiejętność ataku: nie obejmują jej zmiany mocy obrony, obejmują zmiany mocy ataku  
Za każde 2 pkt efektu [Klin - Don Quixote] celu: siła starcia +1 (maks. 4)  
[Przy użyciu] Jeśli suma mocy [Oddech] na sobie i mocy [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Współdziałanie]: Przy rezonansie z umiejętnością Don Quixote, Fikserki Biura Klin, działa, co następuje (1 raz na turę)  
- [Przy użyciu] Siła starcia +3  
- [Przy użyciu] Zyskuje: [Rozeznanie w Polu Walki] 1  
- [Przy użyciu] Obrażenia +30%  
[Po ataku] [Klin - Don Quixote] celu całkowicie znika  
[Po ataku] Sojusznicza Tożsamość Outis, szefa Biura Klin: [Zwycięski Impet] +3  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 4  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Za każdy punkt efektu [Rozeznanie w Polu Walki] na sobie: obrażenia +10% (maks. 40%)  
Moneta 3: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia +30%  
Moneta 3: [Przy trafieniu] Ponowne użycie tej monety (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 3: [Ponowne użycie: trafienie] Obrażenia od Przebicia równe ([Klin - Don Quixote] celu x 6)% końcowych obrażeń tej monety (maks. 48%)  
Moneta 3: [Ponowne użycie: trafienie] Wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

#### Obrona: Złapanie oddechu

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Pycha  | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli moc [Oddech] na sobie wynosi co najmniej 6: moc monety +1  
[Po udanym uniku] Zyskuje: [Oddech] 1 (3 razy na turę)  
[Na koniec walki] Bez [Rozeznanie w Polu Walki] z efektów umiejętności w tej turze zyskuje: [Rozeznanie w Polu Walki] 1 (1 raz na turę)

*Od ulepszenia 3:* [Na początku walki] Jeśli [Klin - Don Quixote] celu wynosi co najmniej 4, zamiast tego aktywuje się jako ‘Przebiję cię szybko i pewnie’ (1 raz na turę, działa też przy ataku jednostronnym)  
[Przy użyciu] Jeśli moc [Oddech] na sobie wynosi co najmniej 6: moc monety +1  
[Po udanym uniku] Zyskuje: [Oddech] 2 (3 razy na turę)  
[Na koniec walki] Bez [Rozeznanie w Polu Walki] z efektów umiejętności w tej turze zyskuje: [Rozeznanie w Polu Walki] 1 (1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Jeśli [Klin - Don Quixote] celu wynosi co najmniej 4, zamiast tego aktywuje się jako ‘Przebiję cię szybko i pewnie’ (1 raz na turę, działa też przy ataku jednostronnym)  
[Przy użyciu] Jeśli moc [Oddech] na sobie wynosi co najmniej 6: moc monety +1  
[Po udanym uniku] Zyskuje: [Oddech] 2 (3 razy na turę)  
[Po udanym uniku] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
[Na koniec walki] Bez [Rozeznanie w Polu Walki] z efektów umiejętności w tej turze zyskuje: [Rozeznanie w Polu Walki] 1 (1 raz na turę)

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 1*

W oknie składu  
- Wystawienie Sinclaira, Fiksera Biura Klin, automatycznie wystawia Don Quixote w Tożsamości Fiksera Biura Klin  
- Po wycofaniu Don Quixote, Fikserki Biura Klin, ze składu automatycznie wystawia Sinclaira w ostatnio wystawionej Tożsamości innej niż Fikser Biura Klin (jeśli przy otwarciu okna składu Tożsamość Fiksera Biura Klin była już wystawiona, po wycofaniu wystawia Sinclaira, Grzesznika LCB)  
  
Od początku tury do początku walki: jeśli własna szybkość jest niższa niż szybkość sojuszniczej Tożsamości Don Quixote, Fikserki Biura Klin, rośnie tak, by się z nią zrównać (efekt nie działa, gdy któreś z dwojga ma -45 pkt Poczytalności lub efekt blokujący szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 1*

Na początku tury zyskuje: [Rozeznanie w Polu Walki] 1  
  
Po spełnieniu choć jednego z warunków nakłada na główny cel: [Klin - Sinclair] 1 (1 raz na turę)  
- Trafienie głównego celu ostatnią monetą umiejętności ataku  
- Udany unik własną umiejętnością przed wszystkimi monetami umiejętności atakującego

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 1*

Gdy sojusznicza Tożsamość Faust, Fikserki Biura Jutrzenka, używa umiejętności ‘Rozczłonkowanie w samo południe’, jej 2. moneta zyskuje poniższe efekty (1 raz na turę)  
- [Współdziałanie]: Sinclair, Fikser Biura Klin  
· [Przy trafieniu] Nakłada: [Oparzenie] 2 (licznik +2)  
· [Przy trafieniu] Nakłada: [Drżenie] 2  
· [Przy trafieniu] Nakłada: [Klin - Sinclair] 1  
· [Przy trafieniu] U sojuszniczej Tożsamości Szefa Biura Klin Outis: [Więź Brzasku] +1

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 2*

W oknie składu  
- Wystawienie Sinclaira, Fiksera Biura Klin, automatycznie wystawia Don Quixote w Tożsamości Fiksera Biura Klin  
- Po wycofaniu Don Quixote, Fikserki Biura Klin, ze składu automatycznie wystawia Sinclaira w ostatnio wystawionej Tożsamości innej niż Fikser Biura Klin (jeśli przy otwarciu okna składu Tożsamość Fiksera Biura Klin była już wystawiona, po wycofaniu wystawia Sinclaira, Grzesznika LCB)  
  
Od początku tury do początku walki: jeśli własna szybkość jest niższa niż szybkość sojuszniczej Tożsamości Don Quixote, Fikserki Biura Klin, rośnie tak, by się z nią zrównać (efekt nie działa, gdy któreś z dwojga ma -45 pkt Poczytalności lub efekt blokujący szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 2*

Na początku tury zyskuje: [Rozeznanie w Polu Walki] 1  
  
Po spełnieniu choć jednego z warunków nakłada na główny cel: [Klin - Sinclair] 1 (1 raz na turę)  
- Trafienie głównego celu ostatnią monetą umiejętności ataku  
- Udany unik własną umiejętnością przed wszystkimi monetami umiejętności atakującego

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 2*

Gdy sojusznicza Tożsamość Faust, Fikserki Biura Jutrzenka, używa umiejętności ‘Rozczłonkowanie w samo południe’, jej 2. moneta zyskuje poniższe efekty (1 raz na turę)  
- [Współdziałanie]: Sinclair, Fikser Biura Klin  
· [Przy trafieniu] Nakłada: [Oparzenie] 2 (licznik +2)  
· [Przy trafieniu] Nakłada: [Drżenie] 2  
· [Przy trafieniu] Nakłada: [Klin - Sinclair] 1  
· [Przy trafieniu] U sojuszniczej Tożsamości Szefa Biura Klin Outis: [Więź Brzasku] +1

#### Pasywka bojowa: Łowcy Miasta

*od ulepszenia 2; posiadane 2× Lenistwo, posiadane 2× Pycha*

Jeśli na koniec walki moc [Oddech] na sobie wynosi co najmniej 10, zyskuje na następną turę: [Przyspieszenie] 1  
  
Jeśli moc [Oddech] na sobie przekracza 20, obrażenia krytyczne umiejętności bazowych +(nadwyżka)% (maks. 15%)

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 4*

W oknie składu  
- Wystawienie Sinclaira, Fiksera Biura Klin, automatycznie wystawia Don Quixote w Tożsamości Fiksera Biura Klin  
- Po wycofaniu Don Quixote, Fikserki Biura Klin, ze składu automatycznie wystawia Sinclaira w ostatnio wystawionej Tożsamości innej niż Fikser Biura Klin (jeśli przy otwarciu okna składu Tożsamość Fiksera Biura Klin była już wystawiona, po wycofaniu wystawia Sinclaira, Grzesznika LCB)  
  
Od początku tury do początku walki: jeśli własna szybkość jest niższa niż szybkość sojuszniczej Tożsamości Don Quixote, Fikserki Biura Klin, rośnie tak, by się z nią zrównać (efekt nie działa, gdy któreś z dwojga ma -45 pkt Poczytalności lub efekt blokujący szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 4*

Na początku tury zyskuje: [Rozeznanie w Polu Walki] 1  
  
Po spełnieniu choć jednego z warunków nakłada na główny cel: [Klin - Sinclair] 1 (1 raz na turę)  
- Trafienie głównego celu ostatnią monetą umiejętności ataku  
- Udany unik własną umiejętnością przed wszystkimi monetami umiejętności atakującego

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 4*

Gdy sojusznicza Tożsamość Faust, Fikserki Biura Jutrzenka, używa umiejętności ‘Rozczłonkowanie w samo południe’, jej 2. moneta zyskuje poniższe efekty (1 raz na turę)  
- [Współdziałanie]: Sinclair, Fikser Biura Klin  
· [Przy trafieniu] Nakłada: [Oparzenie] 2 (licznik +2)  
· [Przy trafieniu] Nakłada: [Drżenie] 2  
· [Przy trafieniu] Nakłada: [Klin - Sinclair] 1  
· [Przy trafieniu] U sojuszniczej Tożsamości Szefa Biura Klin Outis: [Więź Brzasku] +1

#### Pasywka bojowa: Łowcy Miasta

*od ulepszenia 4; posiadane 2× Lenistwo, posiadane 2× Pycha*

Jeśli na koniec walki moc [Oddech] na sobie wynosi co najmniej 10, zyskuje na następną turę: [Przyspieszenie] 1  
  
Jeśli moc [Oddech] na sobie przekracza 20, obrażenia krytyczne umiejętności bazowych +(nadwyżka)% (maks. 25%)

#### Pasywka wsparcia: Dotrzymywanie kroku

*od ulepszenia 3; posiadane 4× Pycha*

Na koniec tury nakłada na następną turę na 1 najwolniejszą sojuszniczą Tożsamość: [Przyspieszenie] 1 (Fikserzy mają pierwszeństwo)  
- Jeśli ta Tożsamość to Fikser, zamiast tego nakłada na następną turę: [Przyspieszenie] 1, [Wzrost Poziomu Ataku] 1

#### Kwestie

- **Pozyskanie Tożsamości:** Wszak to moja włócznia przebiła ostatni dech, przeto i ostatni łotr to moja zasługa, czyż nie? Mości Sinclair ma dwóch. Co to za bzdury? Przebiliśmy go razem! Po dwa i pół. Ma pani w ogóle sumienie?
- **Poranne powitanie:** Mości Sinclairze!! Z kredensu…! Zdejmij no płatki…! Któż je postawił tak wysoko…! …Kiedyś tam sięgałem. Teraz nie sięgam. T-to… Gdyby pani porządnie sprawdziła warunki ubezpieczenia, nie musiałbym żyć w takim stanie…
- **Popołudniowe powitanie:** Kebab. Barszcz! Zabaione. E… E-ska-lop-ki! Ech… i… i… Imbir? R… Rrrisotto! Co ty na to? …Hm, orzechy. Hę?! A cóż się zaczyna na ‘y’?! Yakitori. Takie szaszłyki. No to dziś pani stawia obiad, tak? Uch… niech ci będzie. Rrrisotto… przyniosę na wynos.
- **Wieczorne powitanie:** Uuugh…! Hah, hah… Ha, co wieczór to samo… ciągle mi się śni, jak tamci dranie rozrywają mości Sinclaira na strzępy… …? Wołała mnie pani? N-nie~! Nic, zupełnie nic!
- **Rozmowa 1:** …Pani Don Quixote, nie zapomniała pani chyba przedłużyć ubezpieczenia? Hę?! O-oczywiście…! …I proszę jeszcze raz sprawdzić klauzule dodatkowe. Jak pani znowu pominie zastrzyki wzrostowe dla sklonowanego ciała… to naprawdę… ech… To m-moja wina… wszak powtarzam to bez ustanku…
- **Rozmowa 2:** Ach… to już zaczyna wkurzać. Ktoś panu powiedział, że źle myśli? Daj mu spokój, mości Sinclairze… wszak dopiero się z tego otrząsa. Nie, wszystko ma swoje granice. Powiedzieliśmy tylko, że nasze biuro nie pasuje do ludzi takich jak pan, więc to tylko jedno wspólne zlecenie, a ten się sam wścieka… Pan… nie, ej, ty. Nie rozchmurzysz się?
- **Rozmowa 3:** Klin, widzisz, to rzecz daleka od cięcia i kruszenia. Tą oto ostrą włócznią! Przeszyć jeden punkt najoszczędniejszym ciosem, oto robota godna ‘Klina’. Przeto! Ci, co nam zlecają sprawy, nie szukają wielkiej siły. Szybkie i pewne wykonanie zlecenia… dzięki trafnej ocenie sytuacji. He, he. Oto, czym jest nasze biuro.
- **Rozmowa po synchronizacji 1:** Sytuacja nie bardzo pozwala na grzeczności. Przeszyję od razu, bez ceregieli. Gdy na szali leży życie, grzeczność Fiksera bardzo uwiera! Zrozum to, proszę!
- **Rozmowa po synchronizacji 2:** Nasze biuro najbardziej nie znosi gości, którzy owijają wszystko w słówko ‘altruizm’. A zwłaszcza takich, co nie wiedzą, że sami są najbardziej samolubni… to jeszcze gorsze.
- **Bezczynność:** …Długo jeszcze ten typ będzie się czepiał naszego biura? Ejże, szef mówił, że to tylko na to jedno zlecenie, przeto wytrzymaj trochę.
- **Synchronizacja:** Niech pan tak nie łypie. Tylko szturchnęliśmy na próbę. He, he. Słyszałam, żeś łagodny, przeto z pewnością nas zrozumiesz, czyż nie?
- **Wybór do składu:** …Szuka pan zaczepki?
- **Wejście na etap:** Przeszyję was wszystkich.
- **Wybór w walce:** …Pani Don Quixote pana przysłała, tak? Ja też nie mam głowy do gadania.
- **Rozpoczęcie ataku:** Przeszywam!
- **Przełamanie wroga:** Co za zawracanie głowy.
- **Przełamanie:** Tsk, żadnego pożytku…
- **Pokonanie wroga:** I tak wszyscy skończycie przeszyci.
- **Własna śmierć:** Głupio… się ruszyłem…
- **Udana próba:** …No, proste.
- **Nieudana próba:** …Ach, cicho! Przecież to na pewno tak…
- **Zwycięstwo:** Uff… jedno z głowy, może odpoczniemy? Mości Sinclairze. Zostało jeszcze parę kłopotów… ale cóż, tyle wystarczy.
- **Zwycięstwo EX CLEAR:** Upierdliwi byli, ale… …podjęte zlecenie wykonuje się należycie! To zlecenie też… …załatwione, jak przystało na Klin! Aaa!!! Niech pani przestanie mi przerywać!
- **Porażka:** Ten gnój… wiedziałem, że w końcu zwieje… I tak… wszak wiedzieliśmy… Tsk, proszę leżeć spokojnie…! Jak się pani wykrwawi od gadania, to nawet ubezpieczenia nie dostanie…
