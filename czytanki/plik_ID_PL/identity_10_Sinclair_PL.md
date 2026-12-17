# Limbus Company — Sinclair: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Wiersz pod tytułem** = przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N` — a po „·” tagi Tożsamości (E-131).
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich. Stoją w wierszu pod tytułem, po przydziale — w tabelach (parametry profilu, katalog) ich nie ma.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Zabójcza, ×0,5 = Odporna).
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
|      000 | Zabójca Rodu Ostrza                               | Standard                                 | Obżar.            | Oddech, Krwawienie    |
|       00 | Południowa Sekcja 6 Stowarzyszenia Zwei           | Standard                                 | Przygnębienie     | Drżenie               |
|       00 | Szef Los Mariachis                                | Season 1: Orientation                    | Lenistwo          | Oddech, Zatonięcie    |
|      000 | Ten, który będzie dzierżył                        | Season 1: Orientation                    | Gniew             | Krwawienie, Oparzenie |
|       00 | Lobotomy E.G.O:: Czerwony Arkusz                  | Season 2: Reminiscence                   | Żądza             | Rozerwanie            |
|       00 | Fikser Stoczni Trzonowiec                         | Season 2: Reminiscence [M.O.R.Z.E.]      | Przygnębienie     | Drżenie               |
|      000 | Dyrektor Południowej Sekcji 4 Stowarzyszenia Cinq | Standard                                 | Obżar.            | Oddech                |
|      000 | Fikser Biura Jutrzenka                            | Walpurgisnacht - III                     | Przygnębienie     | Oparzenie             |
|       00 | Zachodnia Sekcja 3 Stowarzyszenia Zwei            | Season 5: Oblivion                       | Żądza             | Drżenie               |
|      000 | Północna Sekcja 3 Stowarzyszenia Devyat'          | Standard                                 | Obżar.            | Rozerwanie            |
|      000 | Młodszy Brat Środkowego Palca                     | Standard                                 | Obżar.            | Krwawienie            |
|      000 | Soldato II Wschodniego Kciuka                     | Season 6: Zàng Huā Yín                   | Gniew             | Oparzenie, Drżenie    |
|      000 | Wataha Heishou - Gałąź You                        | Season 6: Zàng Huā Yín [Wiosenne Szlify] | Żądza             | Rozerwanie, Oparzenie |
|      000 | Dom Pająków: Uczeń z Małego Palca                 | Season 7: Kumo no ito · oti on akA       | Przygnębienie     | Oddech, Krwawienie    |
|      000 | Haute Couture:: Szkarłatny Bóg Le Rouge           | Season 8: Punctum                        | Obżar.            | Ładunek, Krwawienie   |
|      000 | Fikser Biura Klin                                 | Walpurgisnacht - X                       | Obżar.            | Oddech, Drżenie       |

## Profile

### 0 Grzesznik LCB — Sinclair
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                     |
| Sezon                     | Standard                                                              |
| HP                        | 60 (+2,07 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −4                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Cięcie w dół

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          2 |         +7 |      1 |           +3 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +7 |      1 |           +3 |    1 |
|          4 | Pycha  | Cięcie |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 2 Rozerwania

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania

#### Umiejętność 2 (×2): Seria cięć

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +2 |      3 |           +3 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Wygrane Starcie] Zadaje +10% obrażeń

*Od ulepszenia 2:* [Wygrane Starcie] Zadaje +30% obrażeń

#### Umiejętność 3 (×1): Szarpiące cięcie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          5 |         +2 |      3 |           +3 |    1 |
|          4 | Zazdrość | Cięcie |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Wygrane Starcie] Zyskuje 1 Wzrost Mocy Ataku

*Od ulepszenia 4:* [Wygrane Starcie] Zyskuje 1 Wzrost Mocy Ataku  
Moneta 1: [Trafienie Awersem] Nakłada 1 Rozerwania  
Moneta 2: [Trafienie Awersem] Nakłada 1 Rozerwania  
Moneta 3: [Trafienie Awersem] Nakłada 1 Rozerwania

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: kontra |          7 |         +4 |      1 |           +3 |    1 |

#### Pasywka bojowa: Determinacja

*od ulepszenia 1; posiadane 3× Pycha*

Jeżeli w tej turze ginie sojusznik, zyskuje 1 Wzrost Mocy Ataku w następnej turze

#### Pasywka wsparcia: Zadra

*od ulepszenia 3; posiadane 3× Pycha*

1 Sojusznik z najniższą Poczytalnością: zyskuje 1 Wzrost Mocy Ataku w turze po śmierci innego sojusznika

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
Standard · Syndykat, Ród Ostrza

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Standard                                                              |
| HP                        | 86 (+2,96 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                 |
| Poziom obrony             | poziom +2                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 60% / 30%                                                             |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Oddech, Krwawienie                                                    |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Cięcie i pchnięcie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Przebicie |          4 |         +1 |      2 |           +2 |    1 |
|          3 | Obżar. | Przebicie |          5 |         +1 |      2 |           +2 |    1 |
|          4 | Obżar. | Przebicie |          5 |         +2 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Zyskuje +2 Licznika Oddechu

*Od ulepszenia 4:* Jeżeli ma 3+ Licznika [Oddech], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zyskuje +2 Licznika Oddechu

#### Umiejętność 2 (×2): Ciąg cięć

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          5 |         +1 |      3 |           +2 |    1 |
|          3 | Gniew  | Cięcie |          6 |         +1 |      3 |           +2 |    1 |
|          4 | Gniew  | Cięcie |          6 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Zyskuje 2 Oddechu  
Moneta 2: [Trafienie Awersem] Zyskuje 1 Oddechu  
Moneta 3: [Trafienie Awersem] Zyskuje 1 Oddechu

*Od ulepszenia 2:* [Przegrane Starcie] Zyskuje 2 Wzrostu Mocy Ataku w następnej turze  
Moneta 1: [Przy Trafieniu] Zyskuje 2 Oddechu  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddechu  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Oddechu

*Od ulepszenia 4:* [Przegrane Starcie] Zyskuje 2 Wzrostu Mocy Ataku w następnej turze  
[Wygrane Starcie] Nie zużywa Licznika [Oddech] przy trafieniach krytycznych zadanych tą Umiejętnością  
Moneta 1: [Przy Trafieniu] Zyskuje 2 Oddechu  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddechu  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Oddechu

#### Umiejętność 3 (×1): Zmiażdżyć kości

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Cięcie |          8 |        +14 |      1 |           +2 |    1 |
|          4 | Pycha  | Cięcie |          8 |        +18 |      1 |           +2 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Przy Trafieniu] Nakłada 3 Krwawienia

*Od ulepszenia 4:* Przy 10+ Licznika [Oddech] +150% obrażeń krytycznych  
Moneta 1: [Przy Trafieniu] Nakłada 5 Paraliżu  
Moneta 1: [Przy Trafieniu] Nakłada 3 Krwawienia

#### Obrona: Kontra - świeży pęd

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          9 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 1 Wzrost Obrażeń w następnej turze

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje 1 Wzrost Obrażeń w następnej turze  
[Przy Użyciu] Zwiększa Licznik [Oddech] o 3

#### Pasywka bojowa: Zabójca

*od ulepszenia 2; rezonans 2× Pycha*

Ostatnia moneta ostatniej Umiejętności w łańcuchu zadaje +20% obrażeń

#### Pasywka bojowa: Strumień wody

*od ulepszenia 4; rezonans 2× Pycha*

ostatnia Moneta ostatniej Umiejętności w łańcuchu zadaje +20% obrażeń.  
za każdym razem, gdy sojusznik inny niż ta jednostka zyskuje Licznik Poise, ta jednostka zyskuje +1 Licznik Poise z szansą 50%.

#### Pasywka wsparcia: Zakrwawione dłonie

*od ulepszenia 3; rezonans 3× Pycha*

1 Sojusznik z najniższą Szybkością zyskuje Moc Końcowa +1 swojej ostatniej Umiejętności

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | Standard                                                              |
| HP                        | 88 (+3,05 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 55% / 20%                                                             |
| Grzech wyróżniony         | Przygnębienie                                                         |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Okładanie

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +6 |      1 |           −2 |    1 |
|          3 | Przygnębienie | Uderzenie |          4 |         +6 |      1 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 2 [Drżenie]

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]

*Od ulepszenia 4:* [Przegrane Starcie] Zyskuje 2 Ochrony  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]

#### Umiejętność 2 (×2): Obezwładnienie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          5 |         +1 |      2 |           −2 |    1 |
|          3 | Gniew  | Uderzenie |          6 |         +1 |      2 |           −2 |    1 |
|          4 | Gniew  | Uderzenie |          6 |         +2 |      2 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada 3 Drżenia  
Moneta 2: [Przy Trafieniu] Nakłada 1 Spadek Obrażeń w następnej turze

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 6 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 Spadek Obrażeń w następnej turze

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa w następnej turze Prowokację tego slotu Umiejętności o 4  
[Przegrane Starcie] Nakłada 6 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 6 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 Spadek Obrażeń w następnej turze

#### Umiejętność 3 (×1): Mocny cios

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          7 |        +13 |      1 |           −2 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] W następnej turze nakłada 1 Ochrony na Sojusznika z najniższym obecnym HP  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada 2 Wrażliwości na Uderzenie

*Od ulepszenia 4:* [Przy Użyciu] W następnej turze nakłada 1 Ochrony na Sojusznika z najniższym obecnym HP  
[Przy Użyciu] Zwiększa w następnej turze Prowokację tego slotu Umiejętności o 10  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] Przy [Wybuch Drżenia], jeżeli cel ma 5+ [Drżenie], zyskuje 2 Ochrony w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 2 Wrażliwości na Uderzenie

#### Obrona: Garda

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +3 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |         12 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa Prowokację tego slotu Umiejętności o 4 w następnej turze

#### Pasywka bojowa: Twoja tarcza

*od ulepszenia 2; rezonans 2× Przygnębienie*

Na początku walki nakłada 2 Wzrost Mocy Obrony i 1 Ochrony na postacie przylegające do tej jednostki na panelu

#### Pasywka wsparcia: Upór

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 Sojusznik z najniższym obecnym HP otrzymuje -10% obrażeń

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
Season 1: Orientation · Syndykat, Zaułki, Los Mariachis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | Season 1: Orientation                                                 |
| HP                        | 95 (+3,26 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 1–2 / 1–2 / 2–3 / 2–3                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 50%                                                                   |
| Grzech wyróżniony         | Lenistwo                                                              |
| Słowa kluczowe            | Oddech, Zatonięcie                                                    |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Porywający taniec

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +2 |      2 |           −3 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +2 |      2 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 2 Zatonięcia

*Od ulepszenia 2:* Moneta 1: [Trafienie Awersem] Nakłada 4 [Zatonięcie]

*Od ulepszenia 4:* Jeżeli cel ma 4+ [Zatonięcie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]

#### Umiejętność 2 (×2): Taniec namiętności

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +1 |      3 |           −3 |    1 |
|          3 | Zazdrość | Uderzenie |          5 |         +1 |      3 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Zyskuje 2 Oddechu  
Moneta 2: [Przy Trafieniu] Nakłada 1 Zatonięcia  
Moneta 3: [Przy Trafieniu] Nakłada 1 Zatonięcia

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje 2 Oddechu  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 Zatonięcia  
Moneta 2: [Trafienie Awersem] Nakłada +1 Licznika Zatonięcia  
Moneta 3: [Przy Trafieniu] Nakłada 2 Zatonięcia

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Zatonięcie], Moc Monet +2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 Oddechu  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 Zatonięcia  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika Zatonięcia  
Moneta 3: [Przy Trafieniu] Nakłada 2 Zatonięcia

#### Umiejętność 3 (×1): Pañata Party

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          8 |        +11 |      1 |           −3 |    1 |

*Od ulepszenia 3:* Jeżeli Poczytalność celu jest poniżej 0, zwiększa szansę trafienia krytycznego proporcjonalnie do Poczytalności celu  
Moneta 1: [Trafienie Awersem] Obniża Próg Przełamania o 50% zadanych obrażeń

*Od ulepszenia 4:* Jeżeli Poczytalność celu jest poniżej 0, zwiększa szansę trafienia kryt. proporcjonalnie do Poczytalności celu  
Przy 5+ Licznika [Oddech] +30% obrażeń kryt.  
Moneta 1: [Przy Trafieniu] Obniża Próg Przełamania o 50% zadanych obrażeń

#### Obrona: Unik

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [Udany Unik] Zwiększa Licznik [Oddech] o 1

#### Pasywka bojowa: Hulanka

*od ulepszenia 2; rezonans 3× Przygnębienie*

Po skutecznym uniku, z szansą (Rezonans Przygnębienia x 5)%, Obniża Próg Przełamania o Moc Umiejętności uniku

#### Pasywka wsparcia: Igraszki z wrogiem

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 Sojusznik z najwyższą Poczytalnością zadaje +10% obrażeń wrogom z niższą Poczytalnością niż jego własna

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Season 1: Orientation                                                 |
| HP                        | 79 (+2,73 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                                 |
| Poziom obrony             | poziom −4                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 30%                                                             |
| Grzech wyróżniony         | Gniew                                                                 |
| Słowa kluczowe            | Krwawienie, Oparzenie                                                 |
| Data aktualizacji         | 20230504                                                              |

#### Umiejętność 1 (×3): Wymuszony sąd

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          7 |         −2 |      2 |           +4 |    1 |
|          3 | Przygnębienie | Uderzenie |          8 |         −2 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Traci 7 Poczytalności  
Moneta 2: [Trafienie Rewersem] Nakłada 2 Oparzenia

*Od ulepszenia 2:* [Przy Użyciu] Traci 7 Poczytalności  
Moneta 2: [Trafienie Rewersem] Zyskuje 1 Fanatyzmu w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada 2 Oparzenia

*Od ulepszenia 4:* [Przy Użyciu] Traci 7 Poczytalności  
Moneta 2: [Trafienie Rewersem] Zyskuje 1 Fanatyzmu w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada 3 Oparzenia

#### Umiejętność 2 (×2): Egzekucja bez osądu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |         12 |         −3 |      4 |           +5 |    1 |
|          3 | Żądza  | Uderzenie |         16 |         −4 |      4 |           +5 |    1 |

*Od ulepszenia 1:* - [Przy Użyciu] Traci 10 Poczytalności  
- Jeżeli ma Fanatyzm, zadaje +5% obrażeń  
Moneta 2: [Trafienie Rewersem] Nakłada 1 Oparzenia  
Moneta 3: [Trafienie Rewersem] Nakłada 1 Oparzenia  
Moneta 4: [Przy Trafieniu] Nakłada 2 Krwawienia

*Od ulepszenia 2:* - [Przy Użyciu] Traci 10 Poczytalności  
- Jeżeli ma Fanatyzm, zadaje +10% obrażeń  
Moneta 2: [Trafienie Rewersem] Nakłada 2 Oparzenia  
Moneta 2: [Przy Trafieniu] Nakłada 1 Oparzenia  
Moneta 3: [Trafienie Rewersem] Nakłada 2 Oparzenia  
Moneta 3: [Przy Trafieniu] Nakłada 1 Oparzenia  
Moneta 4: [Trafienie Rewersem] Zwiększa Licznik Oparzenia o 1  
Moneta 4: [Przy Trafieniu] Nakłada 2 Krwawienia

#### Umiejętność 3 (×1): Samoniszczące oczyszczenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |         30 |        −12 |      3 |           +5 |    1 |

*Od ulepszenia 3:* - [Przy Użyciu] Traci 15 Poczytalności  
- Jeżeli ma Fanatyzm, zadaje +15% obrażeń  
- Jeżeli cel jest „Zlewem Mechanicznym”, zadaje +10% obrażeń  
Moneta 2: [Przy Trafieniu] Podnosi Próg Przełamania o 50% zadanych obrażeń  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 5+ Krwawienia, nakłada 5 Oparzenia  
Moneta 3: [Przy Zabiciu] Zyskuje 1 Wzrost Mocy Uderzenia w następnej turze

*Od ulepszenia 4:* - [Przy Użyciu] Traci 15 Poczytalności  
- Jeżeli ma Fanatyzm, zadaje +15% obrażeń  
- Jeżeli cel jest „Zlewem Mechanicznym”, zadaje +10% obrażeń  
Moneta 2: [Przy Trafieniu] Podnosi Próg Przełamania o 50% zadanych obrażeń  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 5+ Krwawienia, nakłada 7 Oparzenia  
Moneta 3: [Przy Zabiciu] Zyskuje 1 Wzrost Mocy Uderzenia w następnej turze

#### Obrona: Dość…

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: blok |         17 |         −7 |      1 |           +2 |    1 |

[Początek Walki] Odzyskuje 5-10 Poczytalności

#### Pasywka bojowa: Szalony płomień

*od ulepszenia 2; posiadane 2× Gniew*

Odzyskuje o 50% mniej Poczytalności za wygrane starcie lub pokonanie wroga

#### Pasywka bojowa: Szalony płomień

*od ulepszenia 4; posiadane 2× Gniew*

przywraca o 50% mniej Poczytalności za wygraną w Starciu lub pokonanie wroga.  
jeżeli 5 lub więcej żywych jednostek, włącznie z tą jednostką, to Fanatyków N Corp., zadają one +10% obrażeń.

#### Pasywka wsparcia: Osaczenie

*od ulepszenia 3; posiadane 6× Gniew*

1 Sojusznik z najniższą Poczytalnością zadaje +10% obrażeń Uderzenia  
Jeżeli Poczytalność tego sojusznika jest poniżej 0, im niższa Poczytalność, tym więcej obrażeń Uderzenia (maks. +10%)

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
Season 2: Reminiscence · Sprzęt E.G.O, Sojusz Wyzwolenia Techniki

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | Season 2: Reminiscence                                                |
| HP                        | 76 (+2,7 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 30%                                                             |
| Grzech wyróżniony         | Żądza                                                                 |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20230629                                                              |

#### Umiejętność 1 (×3): Uwydatnienie rany

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Uderzenie |          4 |         +5 |      1 |           +0 |    1 |
|          3 | Obżar. | Uderzenie |          5 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania  
Moneta 1: [Trafienie Awersem] Jeżeli cel ma 5+ [Rozerwanie], zyskuje 1 Talizmanu

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma 5+ [Rozerwanie], zyskuje 1 Talizmanu

#### Umiejętność 2 (×2): Mnożące się talizmany

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +3 |      3 |           +0 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Zyskuje 1 Talizmanu  
Moneta 2: [Trafienie Awersem] Zyskuje 1 Talizmanu  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Talizmanu

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 3+ [Rozerwanie], zyskuje 1 Talizmanu

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Rozerwanie], zyskuje 1 Talizmanu  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Rozerwanie], zyskuje 1 Talizmanu  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Talizmanu  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma [Rozerwanie], zyskuje 1 Talizmanu

#### Umiejętność 3 (×1): Talizman pęknięcia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Zużywa 5 Talizmanów; nakłada 5 Talizmanów  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Talizman], zwiększa Licznik Rozerwania o 1

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Zużywa 5 Talizmanów; nakłada 5 Talizmanów  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Talizman], zwiększa Licznik Rozerwania o 3

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          8 |         +5 |      1 |           +1 |    1 |
|          4 | Obżar.  | obrona: blok |          8 |         +8 |      1 |           +1 |    1 |

[Przy Użyciu] Zyskuje 1 Talizmanu

#### Pasywka bojowa: Zrywanie talizmanów

*od ulepszenia 2; rezonans 3× Obżar.*

Przy trafieniu, jeżeli cel ma [Rozerwanie], zyskuje 1 Talizmanu

#### Pasywka wsparcia: Talizman życzeń

*od ulepszenia 3; posiadane 4× Obżar.*

1 Sojusznik z najwyższym obecnym HP nakłada o 1 więcej Mocy Rozerwania Umiejętnościami ataku i Kontry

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | Season 2: Reminiscence [M.O.R.Z.E.]                                   |
| HP                        | 69 (+2,39 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×0,5 (Odporna), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Przygnębienie                                                         |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20230727                                                              |

#### Umiejętność 1 (×3): Zaciekły atak

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          2 |         +1 |      4 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 1  
Moneta 4: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 1

*Od ulepszenia 2:* Przy 10+ Licznika Drżenia Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 2  
Moneta 2: [Trafienie Awersem] Nakłada +1 Licznika Drżenia  
Moneta 4: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 2  
Moneta 4: [Trafienie Awersem] Nakłada +1 Licznika Drżenia

*Od ulepszenia 4:* Przy 10+ Licznika Drżenia Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 2  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 4: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 2  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

#### Umiejętność 2 (×2): Spokojnie…

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |        +12 |      1 |           +1 |    1 |
|          3 | Zazdrość | Przebicie |          4 |        +12 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 4  
Moneta 1: [Przy Trafieniu] Nakłada 4 Drżenia

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 6  
Moneta 1: [Przy Trafieniu] Nakłada 6 Drżenia

#### Umiejętność 3 (×1): Ryzykowne zagranie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Przebicie |          4 |         +6 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Przy 10+ Licznika Drżenia zużywa cały Licznik Drżenia, aby nakładać na cel tyle samo Licznika Drżenia  
[Przy Trafieniu] Przy mniej niż 10 Licznika Drżenia zyskuje 6 Drżenia i wywołuje na sobie [Wybuch Drżenia]  
Zadaje celowi obrażenia Uderzenia równe obrażeniom [Wybuch Drżenia]

*Od ulepszenia 4:* Moc Monet +1 za każde 10 Licznika Drżenia (maks. 2)  
Moneta 1: [Przy Trafieniu] Przy 10+ Licznika Drżenia zużywa cały Licznik Drżenia, aby nakładać na cel tyle samo Licznika Drżenia  
[Przy Trafieniu] Przy mniej niż 10 Licznika Drżenia zyskuje 10 Drżenia i wywołuje na sobie [Wybuch Drżenia]  
Zadaje celowi obrażenia Uderzenia równe obrażeniom [Wybuch Drżenia]

#### Obrona: Cholerne kraby…!

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |
|          4 | Przygnębienie | obrona: blok |          8 |         +8 |      1 |           −2 |    1 |

[Przy Użyciu] Zyskuje 1 Ochrony przed Rozerwaniami (maks. 3 razy na turę)

#### Pasywka bojowa: Niestabilna moc

*od ulepszenia 2; posiadane 4× Przygnębienie*

Przy trafieniu awersem przy 10+ Licznika Drżenia, efekty monet nakładają o 1 więcej Drżenia i Licznika Drżenia

#### Pasywka wsparcia: Zmodyfikowana moc

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 Sojusznik z najwyższym Maks. HP nakłada o 1 więcej Drżenia efektami swoich Umiejętności ataku i monet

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Standard                                                              |
| HP                        | 79 (+2,73 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×0,5 (Odporna), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35%                                                             |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Oddech                                                                |
| Data aktualizacji         | 20231221                                                              |

#### Umiejętność 1 (×3): Remise

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Przebicie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Obżar. | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Trafienie Awersem] Zyskuje 1 [Pośpiech] w następnej turze  
Moneta 2: [Trafienie Awersem] Zyskuje 1 [Pośpiech] w następnej turze

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze

*Od ulepszenia 4:* Jeżeli Szybkość jest o 2 lub więcej wyższa niż celu, Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze

#### Umiejętność 2 (×2): Engagement

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Wygrane Starcie] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1

*Od ulepszenia 2:* Jeżeli Szybkość jest o 2 lub więcej wyższa niż celu, Moc Monet +1  
[Wygrane Starcie] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]

*Od ulepszenia 4:* Jeżeli Szybkość jest wyższa niż celu, Moc Monet +1 za każdą różnicę Szybkości 2 (maks. 2)  
[Wygrane Starcie] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]

#### Umiejętność 3 (×1): Contre Attaque

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość jest o 2 lub więcej wyższa niż celu, Moc Monet +1  
[Wygrane Starcie] Zużywa 10 Licznika [Oddech]. Zyskuje [Oddech] równy zużytym Licznikom [Oddech].  
[Wygrane Starcie] Jeżeli przeprowadzono [Pojedynek Jeden na Jednego] z Umiejętnością ataku w slocie wroga, przy trafieniu nakłada 1 [Wrażliwość] (2 razy na turę)  
Moneta 1: [Przy Trafieniu] Nakłada [Wyzwanie na Pojedynek - Sinclair]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym

*Od ulepszenia 4:* Jeżeli Szybkość jest wyższa niż celu, Moc Monet +1 za każdą różnicę Szybkości 2 (maks. 3)  
[Wygrane Starcie] Zużywa 10 Licznika [Oddech]. Zyskuje [Oddech] równy zużytym Licznikom [Oddech]. Przeciwko celowi z [Wyzwanie na Pojedynek - Sinclair] zamiast tego zyskuje (Zużyte Liczniki [Oddech] x 2) [Oddech]  
[Wygrane Starcie] Jeżeli przeprowadzono [Pojedynek Jeden na Jednego] z Umiejętnością ataku w slocie wroga, przy trafieniu nakłada 1 [Wrażliwość] (2 razy na turę)  
Moneta 1: [Przy Trafieniu] Nakłada [Wyzwanie na Pojedynek - Sinclair]  
Moneta 3: Zadaje +50% obrażeń Krytycznych

#### Obrona: Défensive

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Obżar.  | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

#### Pasywka bojowa: Uśpiona żądza krwi

*od ulepszenia 2; posiadane 5× Pycha*

Na koniec tury Maks. Szybkość +2 w następnej turze za każde 5 Licznika [Oddech] (maks. 6)

#### Pasywka bojowa: Uśpiona żądza krwi

*od ulepszenia 4; posiadane 5× Pycha*

Na koniec tury Maks. Szybkość +2 w następnej turze za każde 5 Licznika [Oddech] (maks. 6)  
Na początku walki, jeżeli Szybkość wszystkich sojuszników jest wyższa niż wszystkich wrogów, zyskuje 1 [Wzrost Obrażeń Przebicia]

#### Pasywka wsparcia: Za wolno

*od ulepszenia 3; rezonans 3× Pycha*

1 Sojusznik z najwyższą Szybkością zyskuje 1 [Pośpiech] w następnej turze po skutecznym uniku (maks. 5 razy)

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Walpurgisnacht - III                                                  |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Przygnębienie                                                         |
| Słowa kluczowe            | Oparzenie                                                             |
| Data aktualizacji         | 20240502                                                              |

#### Umiejętność 1 (×3): Zaciekła szarża

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          2 |         +7 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Trafienie Awersem] Jeżeli jest w stanie Niestabilnego E.G.O, ponownie używa monetę (1 raz na Umiejętność)

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Trafienie Awersem] Jeżeli jest w stanie Niestabilnego E.G.O, ponownie używa monetę (1 raz na Umiejętność)

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Trafienie Awersem] Jeżeli jest w stanie Niestabilnego E.G.O, ponownie używa monetę (1 raz na Umiejętność)

#### Umiejętność 2 (×2): Ostrze barwy zachodu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Zazdrość | Cięcie |          5 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] W stanie Niestabilnego E.G.O zużywa 5 Poczytalności  
[Przed Atakiem] W stanie Niestabilnego E.G.O Waga ataku +1  
[Koniec Ataku] W stanie Niestabilnego E.G.O zużywa 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1

*Od ulepszenia 2:* Jeżeli cel ma 4+ [Oparzenie], Moc Starcia +1  
[Przy Użyciu] W stanie Niestabilnego E.G.O zużywa 5 Poczytalności  
[Przed Atakiem] W stanie Niestabilnego E.G.O Waga ataku +1  
[Koniec Ataku] W stanie Niestabilnego E.G.O zużywa 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1

*Od ulepszenia 4:* Jeżeli cel ma 4+ [Oparzenie], Moc Starcia +1  
[Przy Użyciu] Jeżeli jest w stanie Niestabilnego E.G.O, zużywa 5 Poczytalności  
[Przed Atakiem] Jeżeli jest w stanie Niestabilnego E.G.O, Waga ataku +1  
- Przy 45 Poczytalności zamiast tego Waga ataku +2  
[Koniec Ataku] Jeżeli jest w stanie Niestabilnego E.G.O, zużywa 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1

#### Umiejętność 3 (×1): Piętno

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Przebicie |          4 |         +7 |      2 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli cel ma 10+ [Oparzenie], Moc Monet +1  
Jeżeli jest w stanie Niestabilnego E.G.O, stosuje się jako „Płonący cios”  
[Wygrane Starcie] Odzyskuje 10 Poczytalności  
[Przegrane Starcie] Traci 10 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]

*Od ulepszenia 4:* Moc Monet +1 za każde 7 [Oparzenie] celu (maks. 2)  
Jeżeli jest w stanie Niestabilnego E.G.O, stosuje się jako „Płonący cios”  
[Wygrane Starcie] Odzyskuje 10 Poczytalności  
[Przegrane Starcie] Traci 10 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]

#### Umiejętność 4 (×0): Płonący cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |         13 |        +15 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Moc Monet +1 za każde 4 (suma Mocy [Oparzenie] wszystkich wrogów) (maks. 8)  
[Wygrane Starcie] Odzyskuje 10 Poczytalności  
[Przegrane Starcie] Traci 30 Poczytalności  
Zadaje +5% obrażeń za każdy Rezonans Gniewu (maks. 30%)  
[Koniec Ataku] Traci 15 Poczytalności  
Moneta 1: Zadaje +2.5% obrażeń za każde 1 [Oparzenie] celu (maks. 100%)  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma 10+ [Oparzenie], nakłada 2 [Oparzenie] na (najwyższy Rezonans) losowych wrogów  
Moneta 1: [Przy Trafieniu] Nakłada 10 [Oparzenie]  
Moneta 1: [Przy Zabiciu] Rozdziela Moc [Oparzenie] pokonanego celu losowo między wrogów (maks. 10; w walkach skupionych Party)

*Od ulepszenia 4:* Moc Monet +2 za każde 4 (suma Mocy [Oparzenie] wszystkich wrogów) (maks. 8)  
[Wygrane Starcie] Odzyskuje 10 Poczytalności  
[Przegrane Starcie] Traci 30 Poczytalności  
Zadaje +10% (maks. 60%) obrażeń za każdy Rezonans Gniewu  
Przy 4+ najwyższym Pełnym Rezonansie Gniewu zamiast tego zadaje +20% obrażeń za każdy Rezonans Gniewu (maks. 120%)  
[Koniec Ataku] Traci 15 Poczytalności  
Moneta 1: Zadaje +4% (maks. 120%) obrażeń za każde 1 [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma 10+ [Oparzenie], nakłada 2 [Oparzenie] na (najwyższy Rezonans) losowych wrogów  
- Jeżeli ten Rezonans był Rezonansem Gniewu, dodatkowo nakłada 1 Licznika [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada 10 [Oparzenie]  
Moneta 1: [Przy Zabiciu] Rozdziela Moc [Oparzenie] pokonanego celu losowo między wrogów (maks. 10; w walkach skupionych Party)

#### Obrona: Żal

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Jeżeli jest w stanie Niestabilnego E.G.O, Moc Bazowa +1 za każde 2 [Oparzenie] celu (maks. 10)

*Od ulepszenia 4:* Jeżeli jest w stanie Niestabilnego E.G.O, Moc Bazowa +1 za każde 2 [Oparzenie] celu (maks. 20)

#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 1*

Na początku tury, przy Poczytalności 40 lub wyższej, zużywa 20 Poczytalności, aby wejść w stan Niestabilnego E.G.O::Woskowe Skrzydło. (efekt „na początku tury” nie uruchamia się ponownie)  
Albo, gdy 2 lub więcej sojuszników ginie w jednej turze, na koniec tury, jeżeli Poczytalność nie wynosi -45, zmienia ją na 20, po czym wchodzi w stan Niestabilnego E.G.O::Woskowe Skrzydło. (jeżeli oba warunki zostały spełnione jednocześnie, wyższa wartość Poczytalności decyduje)  
  
Wchodząc w stan Niestabilnego E.G.O, jeżeli zostanie Przełamana obrażeniami albo Podniesieniem Progu Przełamania, dochodzi z Przełamania. Jeżeli Przełamania nie można naturalnie wyleczyć, nie może wejść w stan Niestabilnego E.G.O.  
  
W stanie Niestabilnego E.G.O zyskuje [Niestabilne Namiętności].  
  
Na początku tury, przy Poczytalności 0 lub niższej, stan Niestabilnego E.G.O zostaje zdjęty.

#### Pasywka bojowa: 1100903

*od ulepszenia 1*



#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 2*

Na początku tury, przy Poczytalności 40 lub wyższej, zużywa 20 Poczytalności, aby wejść w stan Niestabilnego E.G.O::Woskowe Skrzydło. (efekt „na początku tury” nie uruchamia się ponownie)  
Albo, gdy 2 lub więcej sojuszników ginie w jednej turze, na koniec tury, jeżeli Poczytalność nie wynosi -45, zmienia ją na 20, po czym wchodzi w stan Niestabilnego E.G.O::Woskowe Skrzydło. (jeżeli oba warunki zostały spełnione jednocześnie, wyższa wartość Poczytalności decyduje)  
  
Wchodząc w stan Niestabilnego E.G.O, jeżeli zostanie Przełamana obrażeniami albo Podniesieniem Progu Przełamania, dochodzi z Przełamania. Jeżeli Przełamania nie można naturalnie wyleczyć, nie może wejść w stan Niestabilnego E.G.O.  
  
W stanie Niestabilnego E.G.O zyskuje [Niestabilne Namiętności].  
  
Na początku tury, przy Poczytalności 0 lub niższej, stan Niestabilnego E.G.O zostaje zdjęty.

#### Pasywka bojowa: 1100903

*od ulepszenia 2*



#### Pasywka bojowa: Broń Warsztatu Stigma / Namiętność

*od ulepszenia 2; posiadane 5× Gniew*

Nakłada o 1 więcej Mocy [Oparzenie] Umiejętnościami (uruchamia się 6 razy na turę)  
W stanie Niestabilnego E.G.O, przy Poczytalności 0 lub wyższej, Moc Monet +(Poczytalność / 20). Przy 45 Poczytalności zamiast tego Moc Monet +3

#### Pasywka bojowa: Niestabilna skorupa ego

*od ulepszenia 4*

Na początku tury, przy Poczytalności 40 lub wyższej, zużywa 20 Poczytalności, aby wejść w stan Niestabilnego E.G.O::Woskowe Skrzydło. (efekt „na początku tury” nie uruchamia się ponownie)  
Albo, gdy 2 lub więcej sojuszników ginie w jednej turze, na koniec tury, jeżeli Poczytalność nie wynosi -45, zmienia ją na 20, po czym wchodzi w stan Niestabilnego E.G.O::Woskowe Skrzydło. (jeżeli oba warunki zostały spełnione jednocześnie, wyższa wartość Poczytalności decyduje)  
  
Wchodząc w stan Niestabilnego E.G.O, jeżeli zostanie Przełamana obrażeniami albo Podniesieniem Progu Przełamania, dochodzi z Przełamania. Jeżeli Przełamania nie można naturalnie wyleczyć, nie może wejść w stan Niestabilnego E.G.O.  
  
W stanie Niestabilnego E.G.O zyskuje [Niestabilne Namiętności].  
  
Na początku tury, przy Poczytalności 0 lub niższej, stan Niestabilnego E.G.O zostaje zdjęty.

#### Pasywka bojowa: 1100903

*od ulepszenia 4*



#### Pasywka bojowa: Broń Warsztatu Stigma / Namiętność

*od ulepszenia 4; posiadane 5× Gniew*

Nakłada o 1 więcej Mocy i Licznika [Oparzenie] Umiejętnościami (uruchamia się 6 razy na turę)  
W stanie Niestabilnego E.G.O, przy Poczytalności 0 lub wyższej, Moc Monet +(Poczytalność / 20). Przy 45 Poczytalności zamiast tego Moc Monet +3

#### Pasywka wsparcia: Rozżarzone ostrze

*od ulepszenia 3; rezonans 3× Gniew*

Gdy Sojusznik przydzielony na 1. pozycji trafi awersem, nakłada 1 Licznika [Oparzenie] (uruchamia się 4 razy na turę)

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | Season 5: Oblivion                                                    |
| HP                        | 86 (+2,96 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +4                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 60%                                                                   |
| Grzech wyróżniony         | Żądza                                                                 |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20241010                                                              |

#### Umiejętność 1 (×3): Obezwładniam.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 3 w następnej turze  
[Przy Użyciu] Zyskuje 1 [Wzrost Poziomu Obrony]  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 2  
Moneta 1: [Trafienie po Wygranym Starciu] Zwiększa Licznik [Drżenie] o 1  
Moneta 2: [Trafienie Awersem] Zyskuje 2 [Wzrost Poziomu Obrony] w następnej turze

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Zyskuje 2 [Wzrost Poziomu Obrony]  
[Przy Użyciu] Jeżeli cel ma 4+ Licznika [Drżenie], Moc Starcia +1  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 2  
Moneta 1: [Trafienie po Wygranym Starciu] Zwiększa Licznik [Drżenie] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 2 [Wzrost Poziomu Obrony] w następnej turze

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Zyskuje 2 [Wzrost Poziomu Obrony]  
[Przy Użyciu] Jeżeli cel ma 4+ Licznika [Drżenie], Moc Starcia +2  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 3  
Moneta 1: [Trafienie po Wygranym Starciu] Zwiększa Licznik [Drżenie] o 2  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Wzrost Poziomu Obrony] w następnej turze

#### Umiejętność 2 (×2): Przygotowanie do walki

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +5 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 3 w następnej turze  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 2  
Moneta 2: [Przy Trafieniu] Nakłada (([Wzrost Poziomu Obrony] sojusznika)/3) [Wzrost Poziomu Ataku] w następnej turze na 1 Sojusznika z [Wzrost Poziomu Obrony] poza tą jednostką (1 raz na turę; maks. 3 nakładów)

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Zyskuje 1 [Wzrost Poziomu Obrony] za każde 2 Licznika [Drżenie] (maks. 3)  
[Przy Użyciu] Przy 4+ [Wzrost Poziomu Obrony] Moc Monet +1  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 3  
Moneta 1: [Trafienie po Wygranym Starciu] Nakłada 2 Wzrostu Poziomu Obrony w następnej turze na 1 Sojusznika z najniższym procentem HP poza tą jednostką  
Moneta 2: [Przy Trafieniu] Nakłada (([Wzrost Poziomu Obrony] sojusznika)/2) [Wzrost Poziomu Ataku] w następnej turze na 1 Sojusznika z [Wzrost Poziomu Obrony] poza tą jednostką (1 raz na turę; maks. 3 nakładów)

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Zyskuje 1 [Wzrost Poziomu Obrony] za każde 2 Licznika [Drżenie] (maks. 3)  
[Przy Użyciu] Przy 4+ [Wzrost Poziomu Obrony] Moc Monet +1  
[Wygrane Starcie] Zwiększa własny Licznik [Drżenie] o 3  
Moneta 1: [Trafienie po Wygranym Starciu] Nakłada 2 Wzrostu Poziomu Obrony w następnej turze na 2 Sojuszników z najniższym procentem HP poza tą jednostką  
Moneta 2: [Przy Trafieniu] Nakłada (([Wzrost Poziomu Obrony] sojusznika)/2) [Wzrost Poziomu Ataku] w następnej turze na 2 Sojuszników z [Wzrost Poziomu Obrony] poza tą jednostką (1 raz na turę; maks. 3 nakładów)

#### Umiejętność 3 (×1): Zapora

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Zyskuje 1 [Wzrost Poziomu Obrony] za każde 2 Licznika [Drżenie] (maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 3 [Wzrost Poziomu Obrony] (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Wzrost Poziomu Obrony] w następnej turze na 1 Sojusznika z najniższym procentem obecnego HP poza tą jednostką  
Moneta 3: [Przy Trafieniu] Zużywa do 8 Licznika [Drżenie], nakładając na cel tyle samo Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje 1 [Wzrost Poziomu Obrony] za każde 2 Licznika [Drżenie] (maks. 4)  
[Przy Użyciu] Moc Monet +1 za każde 3 [Wzrost Poziomu Obrony] (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Wzrost Poziomu Obrony] w następnej turze na 1 Sojusznika z najniższym procentem obecnego HP poza tą jednostką  
Moneta 3: [Przy Trafieniu] Zużywa do 8 Licznika [Drżenie], nakładając na cel tyle samo Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Obrona: Forma wielkiego miecza rycerzy Zwei - Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |
|          4 | Lenistwo | obrona: blok |          2 |         +9 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
[Początek Walki] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 5 w następnej turze  
[Przy Użyciu] Zwiększa własny Licznik [Drżenie] o 2 (1 raz na turę)  
[Wygrane Starcie] Wywołuje [Wybuch Drżenia]  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
[Początek Walki] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 5 w następnej turze  
[Przy Użyciu] Zwiększa własny Licznik [Drżenie] o 3 (1 raz na turę)  
[Wygrane Starcie] Wywołuje [Wybuch Drżenia]  
Moneta 1: [Moneta Niezniszczalna]

#### Pasywka bojowa: Początek misji ochronnej

*od ulepszenia 2; posiadane 5× Lenistwo*

Na początku walki zyskuje [Wzrost Poziomu Obrony] równy własnym Licznikom [Drżenie] (maks. 5)

#### Pasywka wsparcia: Ochrona zleceniodawcy

*od ulepszenia 3; posiadane 4× Lenistwo*

Na koniec tury nakłada 1 [Pośpiech] i 3 [Wzrost Poziomu Obrony] w następnej turze na 1 Sojusznika z najniższym procentem HP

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Standard                                                              |
| HP                        | 73 (+2,39 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20241128                                                              |

#### Umiejętność 1 (×3): Kufer kurierski - młot rozpadu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 1 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Rozerwanie]

*Od ulepszenia 2:* Przy 10+ [Kufer Kuriera - Sinclair], albo gdy cel ma 6+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 1 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] o 2  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa dodatkowo Licznik [Rozerwanie] o 1

*Od ulepszenia 4:* Moc Monet +1 za każde 10 [Kufer Kuriera - Sinclair] albo za każde 6 [Rozerwanie] celu (maks. 2)  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 1 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] o 2  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa dodatkowo Licznik [Rozerwanie] o 1

#### Umiejętność 2 (×2): Kufer kurierski - gadżet wyburzeniowy

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Obżar. | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania [Rozerwanie] i Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 2 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

*Od ulepszenia 2:* Przy 10+ [Kufer Kuriera - Sinclair], albo gdy cel ma 6+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania [Rozerwanie] i Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
[Przy Użyciu] Przy 20 lub mniej [Kufer Kuriera - Sinclair] zyskuje 1 [Pośpiech] w następnej turze (maks. 1 raz na turę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 2 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa Licznik [Rozerwanie] o 1  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa Licznik [Rozerwanie] o 1

*Od ulepszenia 4:* Moc Monet +1 za każde 10 [Kufer Kuriera - Sinclair] albo za każde 6 [Rozerwanie] celu (maks. 2)  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania [Rozerwanie] i Licznika [Rozerwanie] nakładają 2 [Spadek Poziomu Obrony] (1 raz na monetę)  
[Przy Użyciu] Przy 30 lub mniej [Kufer Kuriera - Sinclair] zyskuje 1 [Pośpiech] w następnej turze (maks. 1 raz na turę)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Kufer Kuriera - Sinclair]  
- Przy mniej niż 15 [Kufer Kuriera - Sinclair] zyskuje dodatkowo 2 [Kufer Kuriera - Sinclair]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa Licznik [Rozerwanie] o 2  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
- Przy 15+ [Kufer Kuriera - Sinclair] zwiększa Licznik [Rozerwanie] o 2

#### Umiejętność 3 (×1): Południco… liczę na ciebie!

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Przy 10+ [Kufer Kuriera - Sinclair], albo gdy cel ma 6+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania [Rozerwanie] i Licznika [Rozerwanie] zwiększają Moc Monet ostatniej monety o +2  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie], zadaje +3% obrażeń za każde 1 [Kufer Kuriera - Sinclair] (maks. 90%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] o 1  
- Zwiększa dodatkowo Licznik [Rozerwanie] o 1 za każde 10 [Kufer Kuriera - Sinclair] (maks. 2)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
- Nakłada dodatkowo 1 [Rozerwanie] za każde 10 [Kufer Kuriera - Sinclair] (maks. 2)  
Moneta 3: [Przy Trafieniu] Jeżeli efekt zwiększania Mocy Monet ostatniej monety nie zadziałał, zyskuje 1 [Pośpiech] w następnej turze

*Od ulepszenia 4:* Moc Monet +1 za każde 10 [Kufer Kuriera - Sinclair] albo za każde 6 [Rozerwanie] celu (maks. 2)  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie] i 3+ Licznika [Rozerwanie], efekty trafienia tej Umiejętności zamiast nakładania [Rozerwanie] i Licznika [Rozerwanie] zwiększają Moc Monet ostatniej monety o +4  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie], zadaje +4% obrażeń za każde 1 [Kufer Kuriera - Sinclair] (maks. 120%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Rozerwanie] o 1  
- Zwiększa dodatkowo Licznik [Rozerwanie] o 1 za każde 10 [Kufer Kuriera - Sinclair] (maks. 3)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
- Nakłada dodatkowo 1 [Rozerwanie] za każde 8 [Kufer Kuriera - Sinclair] (maks. 4)  
Moneta 3: [Przy Trafieniu] Jeżeli efekt zwiększający Moc Monet ostatniej monety tej Umiejętności nie uruchomił się, zyskuje 2 [Pośpiech] w następnej turze

#### Obrona: Procedura wsparcia kuriera i kontroli sytuacji

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Początek Walki] Przy 15+ [Kufer Kuriera - Sinclair] stosuje się jako „C-chwileczkę, muszę coś naprawić…!” (1 raz na turę)  
[Początek Walki] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą ([Kufer Kuriera - Sinclair]/2)% Maks. HP (maks. 15%, 1 raz na turę)

*Od ulepszenia 4:* [Początek Walki] Przy 15+ [Kufer Kuriera - Sinclair] stosuje się jako „C-chwileczkę, muszę coś naprawić…!” (1 raz na turę)  
[Początek Walki] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą ([Kufer Kuriera - Sinclair])% Maks. HP (maks. 25%, 1 raz na turę)

#### Obrona: C-chwileczkę, muszę coś naprawić…!

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Początek Walki] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą ([Kufer Kuriera - Sinclair]/2)% Maks. HP (maks. 15%, 1 raz na turę)  
[Koniec Tury] Uruchamia [Tryb Strategicznego Odpoczynku]

*Od ulepszenia 4:* [Początek Walki] Jeżeli Umiejętność ma się uruchomić, zyskuje Tarczę równą ([Kufer Kuriera - Sinclair])% Maks. HP (maks. 25%, 1 raz na turę)  
[Koniec Tury] Uruchamia [Tryb Strategicznego Odpoczynku]

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 1*

\<Na walki łańcuchowe> Gdy po Odwrócie wywołanym przez „[Tryb Strategicznego Odpoczynku]” jednostka ponownie przystępuje do walki, zmniejsza [Kufer Kuriera - Sinclair] o połowę (1 raz na spotkanie, zaokrąglone w górę)

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 2*

\<Na walki łańcuchowe> Gdy po Odwrócie wywołanym przez „[Tryb Strategicznego Odpoczynku]” jednostka ponownie przystępuje do walki, zmniejsza [Kufer Kuriera - Sinclair] o połowę (1 raz na spotkanie, zaokrąglone w górę)

#### Pasywka bojowa: Chwileczkę, proszę…

*od ulepszenia 2; posiadane 4× Obżar.*

Na początku tury, przy Szybkości 6 lub wyższej, albo przy posiadaniu [Pośpiech], zyskuje Tarczę równą ([Kufer Kuriera - Sinclair])% Maks. HP (maks. 20%)

#### Pasywka bojowa: Następnym razem dowiozę porządnie…

*od ulepszenia 4*

\<Na walki łańcuchowe> Gdy po Odwrócie wywołanym przez „[Tryb Strategicznego Odpoczynku]” jednostka ponownie przystępuje do walki, zmniejsza [Kufer Kuriera - Sinclair] o połowę (1 raz na spotkanie, zaokrąglone w górę)

#### Pasywka bojowa: Chwileczkę, proszę…

*od ulepszenia 4; posiadane 4× Obżar.*

Na początku tury, przy Szybkości 6 lub wyższej, albo przy posiadaniu [Pośpiech], zyskuje Tarczę równą ([Kufer Kuriera - Sinclair])% Maks. HP (maks. 20%)  
Przy Odwrócie nakłada 1 [Wzrost Mocy Starcia] w następnej turze na 2 Sojuszników (najpierw Tożsamości, które Weszły z rezerwy, następnie w kolejności przydziału)  
- Wydłuża trwanie o 1 turę za każde 15 [Kufer Kuriera - Sinclair] (maks. o 2 tury)

#### Pasywka wsparcia: Ekspresowy kurier

*od ulepszenia 3; posiadane 6× Obżar.*

Gdy 1 Sojusznik z najwyższą Szybkością trafi wroga z [Rozerwanie], nakłada 1 [Spadek Poziomu Obrony] (maks. 3 razy na wroga na turę)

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Standard                                                              |
| HP                        | 92 (+3,05 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom +5                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 50% / 20%                                                             |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Krwawienie                                                            |
| Data aktualizacji         | 20250403                                                              |

#### Umiejętność 1 (×3): To ty?!

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Obżar. | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 2 w następnej turze  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Trafienie Awersem] Nakłada 1 [Krwawienie]  
Moneta 2: [Trafienie Awersem] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 3 w następnej turze  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 5 w następnej turze  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
- Przy pełnej Poczytalności zamiast tego Moc Starcia +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

#### Umiejętność 2 (×2): Odpłacę z procentem

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 2 w następnej turze  
[Początek Walki] Ta Umiejętność zyskuje (najwyższy Rezonans / 3) Poziomu Ataku (maks. 2, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: Przy Rezonansie 4+, w skład którego wchodzi ta Umiejętność, zadaje +10% obrażeń

*Od ulepszenia 2:* Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 3 w następnej turze  
[Początek Walki] Ta Umiejętność zyskuje (najwyższy Rezonans / 2) Poziomu Ataku (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: Przy Rezonansie 4+, w skład którego wchodzi ta Umiejętność, zadaje +15% obrażeń

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu o 5 w następnej turze  
[Początek Walki] Ta Umiejętność zyskuje (najwyższy Rezonans / 2) Poziomu Ataku (maks. 3, zaokrąglone w dół)  
- Jeżeli ten Rezonans zawiera Pełny Rezonans, zyskany tą efektem wartość Poziomu Ataku podwaja się  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: Przy Rezonansie 3+, w skład którego wchodzi ta Umiejętność, zadaje +20% obrażeń

#### Umiejętność 3 (×1): Zapisz to sobie dobrze

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Zadaje +1% obrażeń za każde 2 [Rejestr Odwetu [Sinclair]] (maks. 15%)  
Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Początek Walki] Ta Umiejętność zyskuje (najwyższy Rezonans / 2) Poziomu Ataku (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 3: Zadaje +2.5% obrażeń za każdy Rezonans, w skład którego wchodzi ta Umiejętność (maks. 15%)  
Moneta 3: Zadaje +7.5% obrażeń za każde 10 [Rejestr Odwetu [Sinclair]] (maks. 22.5%)

*Od ulepszenia 4:* Zadaje +1% obrażeń za każde 1 [Rejestr Odwetu [Sinclair]] (maks. 30%)  
Moc Monet +1 za każde 6 [Krwawienie] celu (maks. 2)  
[Początek Walki] Ta Umiejętność zyskuje (najwyższy Rezonans / 2) Poziomu Ataku (maks. 3, zaokrąglone w dół)  
- Jeżeli ten Rezonans zawiera Pełny Rezonans, zyskany tą efektem wartość Poziomu Ataku podwaja się  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 3: Zadaje +5% (maks. 30%) obrażeń za każdy Rezonans, w skład którego wchodzi ta Umiejętność  
Moneta 3: Zadaje +15% (maks. 45%) obrażeń za każde 10 [Rejestr Odwetu [Sinclair]]

#### Obrona: Rozgrzejmy się na Wschodzie

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          5 |         +4 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Początek Walki] Zyskuje Tarczę równą 20% brakującego HP (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 4:* [Początek Walki] Zachowanie Umiejętności zmienia się zależnie od sumy Pełnych Rezonansów Zazdrości:  
- Przy sumie 4+ stosuje „Odpłacę z procentem” jako Kontrę  
- Przy sumie 6+ stosuje „Zapisz to sobie dobrze” jako Kontrę  
(uruchamia się od lewego slotu na panelu; maks. 2 razy na turę)  
[Początek Walki] Zyskuje Tarczę równą 30% brakującego HP (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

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

Za każdym razem, gdy zostaje zaatakowana przez wroga, nakłada 3 [Cel Zemsty] na agresora (lub Party) (1 raz na turę)  
  
Za każdym razem, gdy inny sojusznik zostaje zaatakowany przez wroga, nakłada 2 [Cel Zemsty] na agresora (lub Party) (1 raz na turę na Tożsamość)  
  
Na koniec ataku podstawową Umiejętnością ataku albo Umiejętnością Kontry zużywa cały [Cel Zemsty] celu  
- Za każde zużycie [Cel Zemsty] wroga zyskuje tyle samo [Rejestr Odwetu [Sinclair]]

#### Pasywka bojowa: Środkowy Palec nie zapomina

*od ulepszenia 4; posiadane 3× Zazdrość*

Za każdym razem, gdy zostaje zaatakowana przez wroga, nakłada 5 [Cel Zemsty] na agresora (lub Party) (1 raz na turę)  
  
Za każdym razem, gdy inny sojusznik zostaje zaatakowany przez wroga, nakłada 2 [Cel Zemsty] na agresora (lub Party) (1 raz na turę na Tożsamość)  
- Jeżeli ten sojusznik należy do Środkowego, nakłada dodatkowo 3 [Cel Zemsty]  
  
Na koniec ataku podstawową Umiejętnością ataku albo Umiejętnością Kontry zużywa cały [Cel Zemsty] celu  
- Za każde zużycie [Cel Zemsty] wroga zyskuje tyle samo [Rejestr Odwetu [Sinclair]]

#### Pasywka wsparcia: Kryjemy cię

*od ulepszenia 3; posiadane 5× Zazdrość*

Na początku walki 1 Sojusznik z najniższym procentem obecnego HP zyskuje 2 [Wzrost Poziomu Obrony]

#### Pasywka wsparcia: Kryjemy cię

*od ulepszenia 4; posiadane 5× Zazdrość*

Na początku walki 1 Sojusznik z najniższym procentem obecnego HP zyskuje 2 [Wzrost Poziomu Obrony]  
- Jeżeli ten sojusznik należy do Środkowego, dodatkowo zyskuje 2 [Wzrost Poziomu Ataku]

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Season 6: Zàng Huā Yín                                                |
| HP                        | 79 (+2,96 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×0,5 (Odporna), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Gniew                                                                 |
| Słowa kluczowe            | Oparzenie, Drżenie                                                    |
| Data aktualizacji         | 20250619                                                              |

#### Umiejętność 1 (×3): Zgodnie z etykietą.

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

*Od ulepszenia 4:* [Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Jeżeli [Drżenie] celu jest „Drżeniem Specjalnym”, Moc Starcia +1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

#### Umiejętność 2 (×2): Szacunek dla Kciuka.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Drżenie]), Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 6+ [Drżenie], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 2:* [Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 10+ [Drżenie - Żar], zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 6+ [Drżenie], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +10% obrażeń za każde 4 (suma [Oparzenie] i [Drżenie] celu) (maks. 30%)  
[Przy Użyciu] Jeżeli cel ma 10+ „Drżenia Specjalnego”, Moc Bazowa +2  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 10+ [Drżenie - Żar], zwiększa Licznik [Oparzenie] celu o 2  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 6+ [Drżenie], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Umiejętność 3 (×1): Kompresja ciągu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Moc Monet +1 za każde 8 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Przy 3+ [Żarzący się Pocisk Napędowy] Moc Bazowa +1  
Moneta 1: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 1: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +20% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 2  
Moneta 1: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Drżenie - Żar]  
Moneta 2: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 2: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +20% obrażeń  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 3: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 3: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +20% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Jeżeli zużyto [Żarzący się Pocisk Napędowy], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Moc Monet +1 za każde 8 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Przy 3+ [Żarzący się Pocisk Napędowy] Moc Bazowa +3, zadaje +30% obrażeń, a monety stają się [Moneta Niezniszczalna]ami  
Moneta 1: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 1: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +25% obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 3  
Moneta 1: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Drżenie - Żar]  
Moneta 2: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 2: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +25% obrażeń  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 3: Zużywa 1 [Żarzący się Pocisk Napędowy]  
Moneta 3: Jeżeli tym efektem monety zużyto [Żarzący się Pocisk Napędowy], zadaje +25% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Jeżeli zużyto [Żarzący się Pocisk Napędowy], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Jeżeli ta Umiejętność zużyła 3 [Żarzący się Pocisk Napędowy], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Obrona: Żelazna garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Przy otrzymaniu ataku, dopóki ma Tarczę, nakłada 1 [Drżenie] na agresora za każdym razem (uruchamia się 3 razy na turę)

*Od ulepszenia 4:* Przy otrzymaniu ataku, dopóki ma Tarczę, nakłada 2 [Drżenie] na agresora za każdym razem (uruchamia się 4 razy na turę)

#### Pasywka bojowa: Bagnety

*od ulepszenia 2*

Zawsze aktywne: rozpoczyna spotkania z 15 [Żarzący się Pocisk Napędowy]  
  
Jeżeli zużyto [Żarzący się Pocisk Napędowy] Umiejętnościami albo pasywkami, zyskuje tyle [Wzrost Obrażeń], ile zużyto, w następnej turze (maks. 3)  
  
Przy rzucie monetą zużywającą [Żarzący się Pocisk Napędowy] atak nie zostaje odwołany, nawet gdy nie ma już [Żarzący się Pocisk Napędowy], ale efekty trafienia tej monety „nakłada [Oparzenie]” i „zwiększa Licznik [Oparzenie]” nie uruchamiają się

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 2; rezonans 3× Pycha*

Gdy zakończy atak 1 Sojusznik przydzielony najwcześniej na pozycji wśród Tożsamości używających [Amunicja], jeżeli jego obecny Licznik [Amunicja] wynosi mniej niż połowę (zaokrąglone w górę), zużywa tyle własnego [Żarzący się Pocisk Napędowy], ile wynosi łączna liczba zużytych przez tę jednostkę [Amunicja], i uzupełnia tyle [Amunicja], których ta jednostka używa, ile zużyto [Żarzący się Pocisk Napędowy]. (maks. zużycie: 3) (1 raz na spotkanie)  
  
- Jeżeli otrzymującym [Amunicja] Tożsamością jest Tożsamość Kciuka o wyższej randze, uzupełnia dodatkowo 1 [Amunicja], których ta jednostka używa  
- [Amunicja] z oddzielnymi wartościami Mocy i Licznika uzupełnia losowo  
- Jeżeli Moc albo Licznik osiągnęły wartość maksymalną, uzupełnia tym [Amunicja], którego wartość nie jest maksymalna

#### Pasywka bojowa: Bagnety

*od ulepszenia 3*

Zawsze aktywne: rozpoczyna spotkania z 15 [Żarzący się Pocisk Napędowy]  
  
Jeżeli zużyto [Żarzący się Pocisk Napędowy] Umiejętnościami albo pasywkami, zyskuje tyle [Wzrost Obrażeń], ile zużyto, w następnej turze (maks. 3)  
  
Przy rzucie monetą zużywającą [Żarzący się Pocisk Napędowy] atak nie zostaje odwołany, nawet gdy nie ma już [Żarzący się Pocisk Napędowy], ale efekty trafienia tej monety „nakłada [Oparzenie]” i „zwiększa Licznik [Oparzenie]” nie uruchamiają się

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 3; rezonans 3× Pycha*

Gdy zakończy atak 1 Sojusznik przydzielony najwcześniej na pozycji wśród Tożsamości używających [Amunicja], jeżeli jego obecny Licznik [Amunicja] wynosi mniej niż połowę (zaokrąglone w górę), zużywa tyle własnego [Żarzący się Pocisk Napędowy], ile wynosi łączna liczba zużytych przez tę jednostkę [Amunicja], i uzupełnia tyle [Amunicja], których ta jednostka używa, ile zużyto [Żarzący się Pocisk Napędowy]. (maks. zużycie: 3) (1 raz na spotkanie)  
  
- Jeżeli otrzymującym [Amunicja] Tożsamością jest Tożsamość Kciuka o wyższej randze, uzupełnia dodatkowo 1 [Amunicja], których ta jednostka używa  
- [Amunicja] z oddzielnymi wartościami Mocy i Licznika uzupełnia losowo  
- Jeżeli Moc albo Licznik osiągnęły wartość maksymalną, uzupełnia tym [Amunicja], którego wartość nie jest maksymalna

#### Pasywka bojowa: Bagnety

*od ulepszenia 4*

Zawsze aktywne: rozpoczyna spotkania z 15 [Żarzący się Pocisk Napędowy]  
  
Jeżeli zużyto [Żarzący się Pocisk Napędowy] Umiejętnościami albo pasywkami, zyskuje tyle [Wzrost Obrażeń], ile zużyto, w następnej turze (maks. 3)  
  
Przy rzucie monetą zużywającą [Żarzący się Pocisk Napędowy] atak nie zostaje odwołany, nawet gdy nie ma już [Żarzący się Pocisk Napędowy], ale efekty trafienia tej monety „nakłada [Oparzenie]” i „zwiększa Licznik [Oparzenie]” nie uruchamiają się

#### Pasywka bojowa: Danina z amunicji

*od ulepszenia 4; rezonans 3× Pycha*

Gdy zakończy atak 1 Sojusznik przydzielony najwcześniej na pozycji wśród Tożsamości używających [Amunicja], jeżeli jego obecny Licznik [Amunicja] wynosi mniej niż połowę (zaokrąglone w górę), zużywa tyle własnego [Żarzący się Pocisk Napędowy], ile wynosi łączna liczba zużytych przez tę jednostkę [Amunicja], i uzupełnia tyle [Amunicja], których ta jednostka używa, ile zużyto [Żarzący się Pocisk Napędowy]. (maks. zużycie: 5) (1 raz na spotkanie)  
  
- Jeżeli otrzymującym [Amunicja] Tożsamością jest Tożsamość Kciuka o wyższej randze, uzupełnia dodatkowo 1 [Amunicja], których ta jednostka używa  
- [Amunicja] z oddzielnymi wartościami Mocy i Licznika uzupełnia losowo  
- Jeżeli Moc albo Licznik osiągnęły wartość maksymalną, uzupełnia tym [Amunicja], którego wartość nie jest maksymalna

#### Pasywka wsparcia: Przeładowanie

*od ulepszenia 3; rezonans 4× Pycha*

Gdy zakończy atak 1 Sojusznik przydzielony najwcześniej na pozycji wśród Tożsamości używających [Amunicja], jeżeli jego obecny Licznik [Amunicja] wynosi mniej niż połowę, odzyskuje połowę maksymalnej pojemności [Amunicja] (zaokrąglone w górę; 1 raz na spotkanie; maks. odzysk [Amunicja]: 5)  
  
- [Amunicja] z oddzielnymi wartościami Mocy i Licznika odzyskuje losowo  
- Jeżeli Moc albo Licznik [Amunicja] osiągnęły wartość maksymalną, odzyskuje tym [Amunicja], którego wartość nie jest maksymalna  
- Ten efekt nie uruchamia się, gdy nie ma Tożsamości używających [Amunicja]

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
Season 6: Zàng Huā Yín [Wiosenne Szlify] · Wataha Heishou, Wataha Heishou - Gałąź You, H Corp.

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Season 6: Zàng Huā Yín [Wiosenne Szlify]                              |
| HP                        | 75 (+2,5 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom −4                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Żądza                                                                 |
| Słowa kluczowe            | Rozerwanie, Oparzenie                                                 |
| Data aktualizacji         | 20250828                                                              |

#### Umiejętność 1 (×3): Och, niech zapach płonącej krwi…

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +2 |      3 |           +1 |    1 |
|          3 | Żądza  | Cięcie |          2 |         +3 |      3 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Rozerwanie]), Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Rozerwanie]), Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Trafienie Awersem] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 3: [Trafienie Awersem] Zwiększa Licznik [Rozerwanie] celu o 1

#### Umiejętność 2 (×2): …rozpali mój szał.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          4 | Obżar. | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Trafienie Awersem] Jeżeli ma [Krwawy Płomień [血炎]], albo jej obecne HP jest poniżej 50% Maks. HP, ponownie używa tę monetę (1 raz na Umiejętność)

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Rozerwanie]), Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Trafienie Awersem] Jeżeli ma [Krwawy Płomień [血炎]], albo jej obecne HP jest poniżej 50% Maks. HP, ponownie używa tę monetę (1 raz na Umiejętność)

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Rozerwanie]), Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 1: [Trafienie Awersem] Zwiększa Licznik [Rozerwanie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Trafienie Awersem] Zwiększa Licznik [Rozerwanie] celu o 1  
Moneta 3: [Trafienie Awersem] Jeżeli ma [Krwawy Płomień [血炎]], albo jej obecne HP jest poniżej 50% Maks. HP, ponownie używa tę monetę (1 raz na Umiejętność)  
Moneta 3: [Trafienie Awersem] Zadaje dodatkowe obrażenia Gniewu równe 10% końcowych obrażeń tej monety

#### Umiejętność 3 (×1): Rzeź krwawego płomienia

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +3 |      4 |           +3 |    3 |
|          4 | Gniew  | Cięcie |          4 |         +3 |      4 |           +3 |    3 |

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
[Początek Walki] Jeżeli ma [Krwawy Płomień [血炎]], albo jej obecne HP jest poniżej 50% Maks. HP, wszystkie monety stają się [Moneta Niezniszczalna]ami  
[Przy Użyciu] Zyskuje 1 [Krwawy Płomień [血炎]]  
[Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Rozerwanie]), Moc Monet +1  
[Przegrane Starcie] Nakłada 2 [Oparzenie] na cel i na siebie  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Rozerwanie]

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Zadaje +1% obrażeń za każde 2% (procent brakującego HP celu + procent brakującego HP własnego) (maks. 50%)  
[Początek Walki] Jeżeli ma [Krwawy Płomień [血炎]], albo jej obecne HP jest poniżej 50% Maks. HP, wszystkie monety stają się [Moneta Niezniszczalna]ami  
[Przy Użyciu] Zyskuje 1 [Krwawy Płomień [血炎]]  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Rozerwanie] celu) (maks. 2)  
[Przy Użyciu] Moc Starcia +1 za każde 20% brakującego HP (maks. 2)  
[Przegrane Starcie] Nakłada 2 [Oparzenie] na cel i na siebie  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Trafienie Awersem] Zadaje dodatkowe obrażenia Łaknienia równe 10% końcowych obrażeń tej monety  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Rozerwanie]  
Moneta 4: [Trafienie Awersem] Zadaje dodatkowe obrażenia Łaknienia równe 20% końcowych obrażeń tej monety wszystkim celom

#### Obrona: Śmiertelny cios osaczonego koguta

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Obżar. | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Przy Użyciu] Zyskuje 3 [Krwawy Płomień [血炎]] w następnej turze  
[Przy Użyciu] Jeżeli ma [Krwawy Płomień [血炎]], Moc Monet +1  
[Przegrane Starcie] Nakłada 2 [Oparzenie] na cel i na siebie  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]

*Od ulepszenia 4:* [Kontra Starciowa]  
[Przy Użyciu] Zyskuje 3 [Krwawy Płomień [血炎]] w następnej turze  
[Przy Użyciu] Jeżeli cel ma 10+ (suma [Oparzenie] i [Rozerwanie]), Moc Bazowa +1  
[Przy Użyciu] Jeżeli ma [Krwawy Płomień [血炎]], Moc Monet +1  
[Przy Użyciu] Ta Umiejętność zadaje +1% obrażeń za każde 3% HP łącznie utracone w tej walce (maks. 30%)  
[Przegrane Starcie] Nakłada 2 [Oparzenie] na cel i na siebie  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]

#### Pasywka bojowa: Kogut bojowy [鬪鷄]

*od ulepszenia 1*

Przy uruchomieniu [Czcigodny Rozkaz], Wataha Heishou: Władca Hongyuan Hong Lu zyskuje poniższy efekt jako [Heishou - Zakażenie [黑獣丸染]]:  
- Przy nakładaniu Mocy albo Licznika [Rozerwanie] Umiejętnością nakłada 1 [Oparzenie] (3 razy na turę)  
  
Nie może zostać Przełamana ani spaść poniżej 1 HP z powodu obrażeń [Oparzenie].  
  
Zyskuje 3 [Krwawy Płomień [血炎]] w turze, w której Weszła z rezerwy albo Powróciła

#### Pasywka bojowa: Kogut bojowy [鬪鷄]

*od ulepszenia 2*

Przy uruchomieniu [Czcigodny Rozkaz], Wataha Heishou: Władca Hongyuan Hong Lu zyskuje poniższy efekt jako [Heishou - Zakażenie [黑獣丸染]]:  
- Przy nakładaniu Mocy albo Licznika [Rozerwanie] Umiejętnością nakłada 1 [Oparzenie] (3 razy na turę)  
  
Nie może zostać Przełamana ani spaść poniżej 1 HP z powodu obrażeń [Oparzenie].  
  
Zyskuje 3 [Krwawy Płomień [血炎]] w turze, w której Weszła z rezerwy albo Powróciła

#### Pasywka bojowa: Upijmy się walką

*od ulepszenia 2; posiadane 3× Gniew, posiadane 3× Obżar.*

Przy trafieniu celu z 7+ [Rozerwanie], z szansą (najwyższy Rezonans x 15)% nakłada 1 [Oparzenie] (4 razy na turę)  
  
Na koniec walki, jeżeli ma [Oparzenie], na początku następnej tury zyskuje 1 [Krwawy Płomień [血炎]], 1 [Wzrost Obrażeń Gniewu] i 1 [Wzrost Obrażeń Obżarstwa]  
  
Na początku walki zyskuje 1 [Wzrost Poziomu Ataku] i 1 [Wzrost Poziomu Obrony] za każde 20% brakującego HP (maks. 3)

#### Pasywka wsparcia: Ostrze krwawego płomienia

*od ulepszenia 3; posiadane 3× Gniew, posiadane 3× Obżar.*

Gdy Sojusznik z najwyższą Szybkością nakłada Moc [Oparzenie] albo [Rozerwanie] swoimi Umiejętnościami, nakłada 1 Mocy [Oparzenie] i [Rozerwanie] (1 raz na turę)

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

### 000 Dom Pająków: Uczeń z Małego Palca — Sinclair
Season 7: Kumo no ito · oti on akA · Dom Pająków

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                    |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35%                                                             |
| Grzech wyróżniony         | Przygnębienie                                                         |
| Słowa kluczowe            | Oddech, Krwawienie                                                    |
| Data aktualizacji         | 20260205                                                              |

#### Umiejętność 1 (×3): Seria ciosów

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
[Przy Użyciu] Przy 6+ [Oddech] Moc Monet +1  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 1  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
[Przy Użyciu] Moc Monet +1 za każde 6 [Oddech] (maks. 2)  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze (1 raz na turę)  
Moneta 2: [Krytyk - Trafienie Awersem] Zyskuje 1 [Pośpiech] w następnej turze (1 raz na turę)

#### Umiejętność 2 (×2): Bezimienne cięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          5 |         +5 |      2 |           +3 |    3 |
|          3 | Pycha  | Cięcie |          6 |         +5 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Ostrzał Bez Celowania]  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: Zadaje +10% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* [Ostrzał Bez Celowania]  
[Przy Użyciu] Przy 6+ [Oddech] Moc Bazowa +1  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: Zadaje +10% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Krytyk - Trafienie Awersem] Ponownie używa tę monetę (1 raz na Umiejętność)

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
[Przy Użyciu] Moc Bazowa +1 za każde 6 [Oddech] (maks. 2)  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: Zadaje +10% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Krytyk - Trafienie Awersem] Ponownie używa tę monetę (1 raz na Umiejętność)  
Moneta 2: [Ponowne Użycie - Trafienie Awersem] Przy 10+ [Błękitne Ostrze w Blasku Księżyca] ponownie używa tę monetę (1 raz na Umiejętność)

#### Umiejętność 3 (×1): Cios spadającej gwiazdy

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          6 |        +12 |      1 |           +5 |    1 |
|          4 | Gniew  | Cięcie |          8 |        +14 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Zadaje +30% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
[Przy Użyciu] Przy 20 [Błękitne Ostrze w Blasku Księżyca] wszystkie monety tej Umiejętności stają się [Moneta Niezniszczalna]ami  
[Przy Użyciu] Moc Monet +1 za każde 4 [Oddech] (maks. 3)  
[Przy Użyciu] Moc Bazowa +1 za każde 4 [Błękitne Ostrze w Blasku Księżyca] (maks. 3)  
[Przy Użyciu] Zyskuje 5 [Oddech]  
  
[Przed Atakiem] Waga ataku +1 za każde 10 [Błękitne Ostrze w Blasku Księżyca] (maks. 2)  
[Koniec Ataku] Zużywa 7 [Błękitne Ostrze w Blasku Księżyca] za każdy 1 Waga ataku zyskany efektem tej Umiejętności  
Moneta 1: Zadaje +50% obrażeń Krytycznych  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 1: [Krytyk - Trafienie Awersem] Zadaje obrażenia Sieczne równe 25% końcowych obrażeń tej monety

*Od ulepszenia 4:* Zadaje +50% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
[Przy Użyciu] Przy 20 [Błękitne Ostrze w Blasku Księżyca] wszystkie monety tej Umiejętności stają się [Moneta Niezniszczalna]ami  
[Przy Użyciu] Moc Monet +1 za każde 4 [Oddech] (maks. 5)  
[Przy Użyciu] Moc Bazowa +1 za każde 4 [Błękitne Ostrze w Blasku Księżyca] (maks. 5)  
[Przy Użyciu] Zyskuje 7 [Oddech]  
  
[Przed Atakiem] Waga ataku +1 za każde 10 [Błękitne Ostrze w Blasku Księżyca] (maks. 2)  
[Koniec Ataku] Zużywa 5 [Błękitne Ostrze w Blasku Księżyca] za każdy 1 Waga ataku zyskany efektem tej Umiejętności  
Moneta 1: Zadaje +70% obrażeń przy trafieniu krytycznym  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Krwawienie]  
Moneta 1: [Krytyk - Trafienie Awersem] Zadaje obrażenia Sieczne równe 25% końcowych obrażeń tej monety

#### Obrona: Obrona [Strzeż]

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |         +8 |      1 |           +2 |    1 |
|          4 | Pycha   | obrona: blok |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
Na początku tury, przy Mocy [Oddech] 25 lub wyższej, zamienia się w „Zwrot [回]”  
  
[Początek Walki] Zyskuje 6 [Oddech] (1 raz na turę)  
[Początek Walki] Zwiększa własny Licznik [Oddech] o 1 (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
Na początku tury, przy Mocy [Oddech] 25 lub wyższej, zamienia się w „Zwrot [回]”  
  
[Początek Walki] Zyskuje 8 [Oddech] (1 raz na turę)  
[Początek Walki] Zwiększa własny Licznik [Oddech] o 2 (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: Zwrot

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Początek Walki] Zyskuje Tarczę równą stosom [Błękitne Ostrze w Blasku Księżyca] (1 raz na turę)  
[Początek Walki] Zwiększa własny Licznik [Oddech] o 4 (1 raz na turę)

*Od ulepszenia 4:* [Początek Walki] Zyskuje Tarczę równą stosom [Błękitne Ostrze w Blasku Księżyca] (1 raz na turę)  
[Początek Walki] Zwiększa własny Licznik [Oddech] o 4 (1 raz na turę)  
[Udany Unik] Zyskuje 1 [Wzrost Obrażeń Krytycznych] w następnej turze (maks. 2 razy na turę)

#### Pasywka bojowa: Umysł skupiony w jednym

*od ulepszenia 1*

Na koniec tury zamienia nadwyżkę Mocy [Oddech] ponad 25, do maks. 15, na [Błękitne Ostrze w Blasku Księżyca]  
  
Na początku walki, jeżeli w tej turze nie wyposażyła Umiejętności ataku (w tym Umiejętności E.G.O), odzyskuje 5 Poczytalności i zyskuje 1 [Wzrost Mocy Cięcia] w następnej turze

#### Pasywka bojowa: Umysł skupiony w jednym

*od ulepszenia 2*

Na koniec tury zamienia nadwyżkę Mocy [Oddech] ponad 25, do maks. 15, na [Błękitne Ostrze w Blasku Księżyca]  
  
Na początku walki, jeżeli w tej turze nie wyposażyła Umiejętności ataku (w tym Umiejętności E.G.O), odzyskuje 5 Poczytalności i zyskuje 1 [Wzrost Mocy Cięcia] w następnej turze

#### Pasywka bojowa: Ortodoksyjne ostrze

*od ulepszenia 2; rezonans 2× Pycha*

Na początku walki zyskuje ((Rezonans Pychy / 2) + 1) [Oddech] (maks. 4, w dół)  
  
Na koniec walki, przy Mocy [Oddech] 20+, zwiększa własny Licznik [Oddech] o 1

#### Pasywka wsparcia: Spokój ducha

*od ulepszenia 3; rezonans 2× Pycha*

1 Sojusznik z najwyższą Szybkością odzyskuje 5 Poczytalności i zyskuje 5 Tarczy, jeżeli rozpoczyna walkę z Umiejętnością obrony

#### Kwestie

- **Pozyskanie Tożsamości:** This lowly self of mine is yet to deserve the name of a Star. Until such a time arrives that I might inherit the title, I shall continue to be of service to my master and hone myself without end.
- **Poranne powitanie:** The day has dawned—I must pay my morning respects to master. Though I may find no welcome there, to hear my master groan so in constant torment, doomed to never know the reprieve of peaceful sleep, is... Yes, I must act as Ren (仁)—the Virtue of Humanity—dictates.
- **Popołudniowe powitanie:** Once again, half the day has already slipped away. My humble self grows restless with such squandering of time, for it calls to mind the impending end of my existence. And yet... Whenever I witness the disorder and havoc those others raise, I find myself musing upon the merits of idleness.
- **Wieczorne powitanie:** As my master expects naught from my insignificant self... I must polish my blade through the dark of the night and persistently sharpen the form of my body so I may endure the dullness of todays and the emptiness of morrows.
- **Rozmowa 1:** The child of the Thumb... appears to have been brutally manhandled by the Nursefather yet again. While it is indeed of great import to instruct one's apprentice with a stern hand, this lack of restraint hardly conforms to Li (禮)—the Virtue of Propriety. I see the child, though thrashed and beaten down into the dust, dutifully bring the Nursefather a fresh round of liquor...
- **Rozmowa 2:** Keep silent for a moment, if you would. On a day such as this, with no duty calling my humble self beyond the House, there is a certain someone I must be wary of. Let us tread lightly here... Huh? You stayed put at the House of Spiders all day? Okay, then didya check out *The Cloudburst Blade* I told ya about? Hey, wait! Where are you going?!
- **Rozmowa 3:** The depths of man's heart is indeed beyond fathoming. The hand that now pats the head of his apprentice—is it a gesture given out of sincere affection, or merely an act performed at the behest of the Prescript?
- **Rozmowa po synchronizacji 1:** Though this blade of mine may impeccably mimic that of the one who came before me... they say the one true apprentice of the House had a prowess that my humble self cannot ever hope to match. What kind of warrior that one was, I have but my imagination to rely upon. And so my lowly self brandishes this blade in training, forever simulating, approaching the height to which I aspire.
- **Rozmowa po synchronizacji 2:** The Nursefathers of the House of Spiders each receive a task of their own from the upper echelons of the Fingers, and their apprentices, in turn, either assist them with it or are given separate charges. Yet... they say the one who came before me used to complete all of those tasks single-handedly. To house within one's self the teachings and trials that embody each Nursefather's art of battle—the road toward such a realm seems unimaginably taxing.
- **Bezczynność:** I do not well understand these other Nursefathers... But at times, I find myself stricken... with envy. Whether it be affection or resentment, such attentiveness to one's apprentice evinces a degree of care.
- **Synchronizacja:** A rare assignment my master has bestowed upon me. I shall treasure this chance, so as not to cast shame upon the Moonlit Azure Blade (月下靑刀) my master has imparted unto me.
- **Wybór do składu:** A summons? Then I shall gladly answer it.
- **Wejście na etap:** ... At long last.
- **Wybór w walce:** A single straight stroke to fell them all...!
- **Rozpoczęcie ataku:** Permit me to demonstrate.
- **Przełamanie wroga:** One mustn't submit so easily.
- **Przełamanie:** Hngh...!
- **Pokonanie wroga:** Another step closer to that singular Way of the Blade.
- **Własna śmierć:** A life so fleeting, a death meant to be... But this failure to inherit the name of a Star... is my woeful regret.
- **Udana próba:** Such trifling matters does my master entrust me with...
- **Nieudana próba:** No outcome is without reason... This must be why I am yet unworthy of standing as one of The Pinky.
- **Zwycięstwo:** My endeavors were rather... wanting, but I shall not be dismayed. Though I may fail to inherit the name of a Star in this life, following in my master's footsteps shall sharpen and temper this insignificant self of mine.
- **Zwycięstwo EX CLEAR:** How did you find the demonstration? My humble self is inclined to believe that I have gained something of value. Should I return bearing the heads of these fallen foes... Then perhaps, this time, my master might speak of the name Dihui Star... and how I am growing to deserve it.
- **Porażka:** It seems my lowly self's usefulness... has run its course here. This sword of mine is still soft and dull—unable to safeguard the fragile, delicate master I serve, nor attain the uttermost height of the Way of the Blade. In the end, I have achieved nothing of worth...

### 000 Haute Couture:: Szkarłatny Bóg Le Rouge — Sinclair
Season 8: Punctum · Le Rouge, Sisyphe

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Season 8: Punctum                                                     |
| HP                        | 77 (+2,9 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 3–6 / 4–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 55%                                                                   |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Ładunek, Krwawienie                                                   |
| Data aktualizacji         | 20261015                                                              |

#### Umiejętność 1 (×3): La Pulsion

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Przebicie |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Obżar. | Przebicie |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Obżar. | Przebicie |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 5  
- Jeżeli celem jest sojusznik, zwiększa dodatkowo własny Licznik [Pulsacja] o 5  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty (2 razy na turę):  
- Cel odzyskuje 10% HP  
  · Jeżeli cel należy do Le Rouge, zamiast tego zużywa 20% Maks. HP celu i nakłada 2 [Wzrost Mocy]  
- Cel odzyskuje 10 Poczytalności  
  · Jeżeli Poczytalność celu jest pełna, zamiast tego zwiększa Licznik [Ładunek] celu o 4

*Od ulepszenia 2:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Moc Starcia +1 za każde 4 [Krwawienie] celu (maks. 2)  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 5  
- Jeżeli celem jest sojusznik, zwiększa dodatkowo własny Licznik [Pulsacja] o 5  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty (2 razy na turę):  
- Cel odzyskuje 10% HP  
  · Jeżeli cel należy do Le Rouge, zamiast tego zużywa 20% Maks. HP celu i nakłada 2 [Wzrost Mocy]  
- Cel odzyskuje 10 Poczytalności  
  · Jeżeli Poczytalność celu jest pełna, zamiast tego zwiększa Licznik [Ładunek] celu o 4

*Od ulepszenia 4:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Zyskuje (Moc [Pulsacja] - 1) Wagi ataku (maks. 2)  
- Cele dodatkowe: najpierw sojusznicy Le Rouge, wybierani według rosnącego procentu HP  
  
[Przy Użyciu] Moc Starcia +1 za każde 4 [Krwawienie] celu (maks. 2)  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 5  
- Jeżeli celem jest sojusznik, zwiększa dodatkowo własny Licznik [Pulsacja] o 5  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty (2 razy na turę):  
- Cel odzyskuje (10 + Moc [Pulsacja])% HP (maks. 15%)  
· Jeżeli cel należy do Le Rouge, zamiast tego zużywa 20% Maks. HP celu i nakłada 2 [Wzrost Mocy]  
- Cel odzyskuje (10 + Moc [Pulsacja]) Poczytalności (maks. 15)  
· Jeżeli Poczytalność celu jest pełna, zamiast tego zwiększa Licznik [Ładunek] celu o 4

#### Umiejętność 2 (×2): L'Appétit

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          4 |         +4 |      2 |           +2 |    1 |
|          3 | Gniew  | Przebicie |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 3  
[Przy Użyciu] Jeżeli celem jest sojusznik, uruchamia wyłącznie efekty monety 1, po czym kończy Umiejętność  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty:  
- Nakłada 1 [Rozpaczliwy Głód]  
- Jeżeli celem jest [Tożsamość Ładunku], nakłada 4 Licznika [Ładunek]  
- Jeżeli cel należy do Le Rouge, zużywa 10% Maks. HP celu i nakłada 2 [Wzrost Poziomu Ataku]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 2:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Moc Starcia +1 za każde 3 Licznika [Pulsacja] (maks. 3)  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 3  
[Przy Użyciu] Jeżeli celem jest sojusznik, uruchamia wyłącznie efekty monety 1, po czym kończy Umiejętność  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty:  
- Nakłada 1 [Rozpaczliwy Głód]  
- Jeżeli celem jest [Tożsamość Ładunku], nakłada 4 Licznika [Ładunek]  
- Jeżeli cel należy do Le Rouge, zużywa 10% Maks. HP celu i nakłada 2 [Wzrost Poziomu Ataku]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 4:* [Stały Cel]  
[Dwubiegunowość]  
  
[Przy Użyciu] Waga ataku +1 za każde 2 Mocy [Pulsacja] (maks. 2)  
- Cele dodatkowe: najpierw sojusznicy Le Rouge, wybierani według malejącego procentu HP  
  
[Przy Użyciu] Moc Starcia +1 za każde 3 Licznika [Pulsacja] (maks. 3)  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 3  
[Przy Użyciu] Jeżeli celem jest sojusznik, uruchamia wyłącznie efekty monety 1, po czym kończy Umiejętność  
Moneta 1: [Koniec Ataku Tej Monety] Jeżeli celem jest sojusznik, uruchamia poniższe efekty:  
- Nakłada 1 [Wzrost Mocy Starcia] i 1 [Rozpaczliwy Głód]  
- Jeżeli celem jest [Tożsamość Ładunku], nakłada 4 Licznika [Ładunek]  
- Jeżeli cel należy do Le Rouge, zużywa 10% Maks. HP celu i nakłada 2 [Wzrost Poziomu Ataku]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]

#### Umiejętność 3 (×1): Le Baptême rouge

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Początek Walki] Zużywa 15% Maks. HP na 2 Sojuszników poza tą jednostką i nakłada 3 [Wzrost Poziomu Ataku]  
- Wybiera według malejącego obecnego HP wśród sojuszników z 50%+ HP  
- Sojusznicy Le Rouge: jeżeli mają 2+ HP, są wybierani priorytetowo niezależnie od HP; zamiast tego zużywa 25% Maks. HP i nakłada dodatkowo 1 [Wzrost Mocy Ataku]  
  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
  
[Przy Użyciu] Jeżeli jest w stanie [Paroksyzm], wszystkie monety stają się [Moneta Niezniszczalna]ami  
- Przy 10+ Licznika [Pulsacja] zużywa do 10 Licznika [Pulsacja], aby zyskać Waga ataku +2 i Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 3

*Od ulepszenia 4:* [Początek Walki] Zużywa 15% Maks. HP na 2 Sojuszników poza tą jednostką i nakłada 3 [Wzrost Poziomu Ataku]  
- Wybiera według malejącego obecnego HP wśród sojuszników z 50%+ HP  
- Sojusznicy Le Rouge: jeżeli mają 2+ HP, są wybierani priorytetowo niezależnie od HP; zamiast tego zużywa 25% Maks. HP i nakłada dodatkowo 1 [Wzrost Mocy Ataku]  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 2)  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
  
[Przy Użyciu] Jeżeli jest w stanie [Paroksyzm], wszystkie monety stają się [Moneta Niezniszczalna]ami  
- Przy 10+ Licznika [Pulsacja] zużywa do 10 Licznika [Pulsacja], aby zyskać Waga ataku +2 i Moc Monet +1  
[Przy Użyciu] Zadaje +50% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Nieustający Głód]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zyskuje 3 [Nieustający Głód]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 3  
Moneta 3: [Przy Trafieniu] Zyskuje 3 [Nieustający Głód]

#### Umiejętność 4 (×0): Je vous aide

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Niestarciowy]  
Ta Umiejętność nie uruchamia Umiejętności obrony  
  
Jeżeli jest w stanie [Paroksyzm], zadaje +50% obrażeń  
[Przy Użyciu] Zyskuje 5 [Nieustający Głód]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 2:* [Niestarciowy]  
Ta Umiejętność nie uruchamia Umiejętności obrony  
  
Jeżeli jest w stanie [Paroksyzm], zadaje +50% obrażeń  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 4)  
[Przy Użyciu] Zyskuje 5 [Nieustający Głód]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 4:* [Niestarciowy]  
Ta Umiejętność nie uruchamia Umiejętności obrony  
  
Jeżeli jest w stanie [Paroksyzm], zadaje +50% obrażeń  
Zadaje +5% obrażeń za każde 1% brakującego HP celu (maks. 100%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 4)  
[Przy Użyciu] Zyskuje 5 [Nieustający Głód]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Wrażliwość na Żądzę] (1 raz na turę)

#### Umiejętność 5 (×0): Je m'expulse

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Przebicie |          3 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 3  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [L'Abject]

*Od ulepszenia 4:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Pulsacja] o 3  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [L'Abject]

#### Umiejętność 6 (×0): Je m'abjecte

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Przebicie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
  
[Przed Atakiem] Zużywa 15% Maks. HP na 2 Sojuszników poza tą jednostką  
- Najpierw sojusznicy Le Rouge, wybierani według malejącego obecnego HP  
- Zadaje +15% obrażeń za każdego sojusznika, któremu zużyto HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 [L'Abject]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [L'Abject]  
- Jeżeli jest w stanie [Paroksyzm], zamiast tego nakłada 2 [L'Abject]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Wrażliwość na Żądzę] (1 raz na turę)

*Od ulepszenia 4:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
  
[Przed Atakiem] Zużywa 15% Maks. HP na 2 Sojuszników poza tą jednostką  
- Najpierw sojusznicy Le Rouge, wybierani według malejącego obecnego HP  
- Zadaje +15% obrażeń za każdego sojusznika, któremu zużyto HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 [L'Abject]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [L'Abject]  
- Jeżeli jest w stanie [Paroksyzm], zamiast tego nakłada 2 [L'Abject]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Wrażliwość na Żądzę] (1 raz na turę)

#### Umiejętność 7 (×0): La Demande

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          5 |         +5 |      2 |           +3 |    1 |

*Od ulepszenia 3:* [Niestarciowy]  
[Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
Ta Umiejętność nie uruchamia Umiejętności obrony  
  
Zadaje +5% obrażeń za każde 3 [Krwawienie] celu (maks. 30%)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Usuwa cały [L'Abject] celu i nakłada 1 [Wrażliwość na Żądzę] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* [Niestarciowy]  
[Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
Ta Umiejętność nie uruchamia Umiejętności obrony  
  
Zadaje +5% obrażeń za każde 3 [Krwawienie] celu (maks. 30%)  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Usuwa cały [L'Abject] celu i nakłada 2 [Wrażliwość na Żądzę] w następnej turze (1 raz na turę)

#### Umiejętność 8 (×0): Le Manque-à-être

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Przebicie |          7 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 3:* [Niestarciowy]  
[Stały Cel]  
[Dwubiegunowość]  
Zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
  
[Przy Użyciu] Zyskuje 5 [Spętanie] w następnej turze  
Moneta 1: [Koniec Ataku Tej Monety] Dochodzi z Przełamania celu

*Od ulepszenia 4:* [Niestarciowy]  
[Stały Cel]  
[Dwubiegunowość]  
Zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
Moneta 1: [Koniec Ataku Tej Monety] Dochodzi z Przełamania celu  
Moneta 1: [Koniec Ataku Tej Monety] Cel odzyskuje HP równy 15% Maks. HP celu

#### Umiejętność 9 (×0): La Voracité

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          5 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
Na początku tury, przy 150 [Nieustający Głód], zamienia się w „La Castration” (1 raz na turę)  
  
[Przy Użyciu] Jeżeli jest w stanie [Paroksyzm], wszystkie monety stają się [Moneta Niezniszczalna]ami  
- Przy 10+ Licznika [Pulsacja] zużywa do 10 Licznika [Pulsacja], aby zyskać Waga ataku +2 i Moc Monet +1  
  
[Przed Atakiem] Zużywa 15% Maks. HP na 3 Sojuszników poza tą jednostką  
- Najpierw sojusznicy Le Rouge, wybierani według malejącego obecnego HP  
- Zadaje +10% obrażeń za każdego sojusznika, któremu zużyto HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 1: [Przy Trafieniu] Jeżeli jest głównym celem, nakłada dodatkowo 1 [L'Abject] za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Uruchamia [Krwawienie] celu 1 raz. Cel traci 1 Licznika [Krwawienie]

*Od ulepszenia 4:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
Na początku tury, przy 150 [Nieustający Głód], zamienia się w „La Castration” (1 raz na turę)  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 2)  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
  
[Przy Użyciu] Jeżeli jest w stanie [Paroksyzm], wszystkie monety stają się [Moneta Niezniszczalna]ami  
- Przy 10+ Licznika [Pulsacja] zużywa do 10 Licznika [Pulsacja], aby zyskać Waga ataku +2 i Moc Monet +1  
[Przy Użyciu] Zadaje +50% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
  
[Przed Atakiem] Zużywa 15% Maks. HP na 3 Sojuszników poza tą jednostką  
- Najpierw sojusznicy Le Rouge, wybierani według malejącego obecnego HP  
- Zadaje +10% obrażeń za każdego sojusznika, któremu zużyto HP  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 1: [Przy Trafieniu] Jeżeli jest głównym celem, nakłada dodatkowo 1 [L'Abject] za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Uruchamia [Krwawienie] celu 1 raz. Cel traci 1 Licznika [Krwawienie]

#### Umiejętność 10 (×0): La Castration

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +3 |      5 |           +5 |    3 |

*Od ulepszenia 3:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przed Użyciem] Przy mniej niż 150 [Nieustający Głód] zamienia się w „La Voracité”  
  
[Początek Walki] Zużywa 50% obecnego HP wszystkich sojuszników Le Rouge poza tą jednostką, nakładając na nich 3 [Paroksyzm]  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] głównego celu (maks. 2)  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
[Koniec Ataku] Zużywa cały [Nieustający Głód]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 1: [Przy Trafieniu] Jeżeli jest głównym celem, nakłada dodatkowo 1 [L'Abject] za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Usuwa cały [L'Abject] celu i nakłada w następnej turze tyle [Wrażliwość na Żądzę], ile usunięto (maks. 3)  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Przy Trafieniu] Uruchamia [Krwawienie] celu 1 raz. Cel traci 1 Licznika [Krwawienie]

*Od ulepszenia 4:* [Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Przed Użyciem] Przy mniej niż 150 [Nieustający Głód] zamienia się w „La Voracité”  
  
[Początek Walki] Zużywa 50% obecnego HP wszystkich sojuszników Le Rouge poza tą jednostką, nakładając na nich 3 [Paroksyzm]  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] głównego celu (maks. 2)  
[Przy Użyciu] Przy 3+ Mocy [Pulsacja] Moc Monet +1  
[Przy Użyciu] Jeżeli jest w stanie [Paroksyzm], Moc Monet +1  
[Przy Użyciu] Zadaje +50% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
  
[Koniec Ataku] Zużywa cały [Nieustający Głód]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 1: [Przy Trafieniu] Jeżeli jest głównym celem, nakłada dodatkowo 1 [L'Abject] za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Usuwa cały [L'Abject] celu i nakłada w następnej turze tyle [Wrażliwość na Żądzę], ile usunięto (maks. 3)  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Początek Monety] Zużywa do 15 Licznika [Pulsacja] i zadaje +(zużyte Liczniki [Pulsacja] x 3)% obrażeń  
Moneta 5: [Przy Trafieniu] Uruchamia [Krwawienie] celu 1 raz. Cel traci 1 Licznika [Krwawienie]

#### Obrona: La Fuite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Początek Walki] Jeżeli nie ma [Paroksyzm] i ma mniej niż 15 Licznika [Pulsacja], zużywa (15 - obecne Liczniki [Pulsacja])% HP, aby zwiększyć Licznik [Pulsacja] do 15 (1 raz na turę)  
  
[Udany Unik] Zwiększa własny Licznik [Pulsacja] o 2 (2 razy na turę)

*Od ulepszenia 4:* [Początek Walki] Jeżeli nie ma [Paroksyzm] i ma mniej niż 15 Licznika [Pulsacja], zużywa (15 - obecne Liczniki [Pulsacja])% HP, aby zwiększyć Licznik [Pulsacja] do 15 (1 raz na turę)  
  
[Udany Unik] Zwiększa własny Licznik [Pulsacja] o 2 (2 razy na turę)

#### Obrona: La Garde

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |

[Blok Zdatny do Starcia]  
Ta Umiejętność traktowana jest jako Assist Defense wyłącznie dla użytkownika  
Gdy użytkownik zostanie trafiony podczas użycia tej Umiejętności, Haute Couture::Szkarłatny Bóg Le Rouge Sinclair zyskuje 2 [Nieustający Głód]  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 3)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: Le Trait unaire

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 3:* [Kontra Starciowa]  
[Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Początek Walki] Jeżeli nie ma [Paroksyzm] i ma mniej niż 15 Licznika [Pulsacja], zużywa (15 - obecne Liczniki [Pulsacja])% HP, aby zwiększyć Licznik [Pulsacja] do 15 (1 raz na turę)  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [L'Abject]

*Od ulepszenia 4:* [Kontra Starciowa]  
[Szlachetna Duma] Umiejętność wyłącznie dla tego stanu  
[Początek Walki] Jeżeli nie ma [Paroksyzm] i ma mniej niż 15 Licznika [Pulsacja], zużywa (15 - obecne Liczniki [Pulsacja])% HP, aby zwiększyć Licznik [Pulsacja] do 15 (1 raz na turę)  
  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] celu (maks. 2)  
[Przy Użyciu] Przy Mocy [Pulsacja] 3/5+ Moc Monet +1/+2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [L'Abject]  
Moneta 2: [Przy Trafieniu] Jeżeli jest w stanie [Paroksyzm], nakłada 1 [L'Abject]

#### Pasywka bojowa: La Moisson

*od ulepszenia 1*

Gdy efekty jej podstawowych Umiejętności zużywają HP sojusznika, ten nie zostaje Przełamany tymi efektami, a jego HP nie spada poniżej 1  
  
Przy Rezonansie Żądzy 3+, na koniec walki nakłada [Rozpaczliwy Głód] w następnej turze na (Rezonans Żądzy / 3) Sojuszników poza tą jednostką (zaokrąglone w górę)  
- Najpierw sojusznicy Le Rouge, nakładane w kolejności przydziału  
  
Przy użyciu Umiejętności [Dwubiegunowość] na sojuszniku nakłada 1 [Asysta przy Boskości] na działającego sojusznika Le Rouge z najwyższym obecnym HP (1 raz na turę)  
Na koniec podstawowego ataku [Tożsamość Ładunku] poza tą jednostką, jeżeli główny cel nie zginął, stosuje „Je vous aide” przeciwko temu wrogowi (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 1*

Zwiększa własny Licznik [Pulsacja] o 1 za każde uruchomienie [Krwawienie] podczas walki (maks. 10 razy na turę)  
  
Na koniec walki, jeżeli nie jest w stanie [Paroksyzm] i ma 15+ Licznika [Pulsacja], zużywa cały Licznik [Pulsacja], aby w następnej turze zyskać 3 [Paroksyzm]  
- Odzyskuje Poczytalność równą (3 x Liczniki [Pulsacja] zużyte ponad 15) (maks. 15)  
  
Po wygaśnięciu [Paroksyzm] zużywa cały własny Licznik [Pulsacja], odzyskując HP równy (zużyte Liczniki [Pulsacja] x 2)  
  
Zyskuje 1 Mocy [Pulsacja] za każde łączne zużycie 10 własnego Licznika [Pulsacja] podczas walki  
  
Podstawowe Umiejętności ataku i umiejętności Kontry możliwe w starciu traktowane są jako Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: La Moisson

*od ulepszenia 2*

Gdy efekty jej podstawowych Umiejętności zużywają HP sojusznika, ten nie zostaje Przełamany tymi efektami, a jego HP nie spada poniżej 1  
  
Przy Rezonansie Żądzy 3+, na koniec walki nakłada [Rozpaczliwy Głód] w następnej turze na (Rezonans Żądzy / 3) Sojuszników poza tą jednostką (zaokrąglone w górę)  
- Najpierw sojusznicy Le Rouge, nakładane w kolejności przydziału  
  
Przy użyciu Umiejętności [Dwubiegunowość] na sojuszniku nakłada 1 [Asysta przy Boskości] na działającego sojusznika Le Rouge z najwyższym obecnym HP (1 raz na turę)  
Na koniec podstawowego ataku [Tożsamość Ładunku] poza tą jednostką, jeżeli główny cel nie zginął, stosuje „Je vous aide” przeciwko temu wrogowi (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 2*

Zwiększa własny Licznik [Pulsacja] o 1 za każde uruchomienie [Krwawienie] podczas walki (maks. 10 razy na turę)  
  
Na koniec walki, jeżeli nie jest w stanie [Paroksyzm] i ma 15+ Licznika [Pulsacja], zużywa cały Licznik [Pulsacja], aby w następnej turze zyskać 3 [Paroksyzm]  
- Odzyskuje Poczytalność równą (3 x Liczniki [Pulsacja] zużyte ponad 15) (maks. 15)  
  
Po wygaśnięciu [Paroksyzm] zużywa cały własny Licznik [Pulsacja], odzyskując HP równy (zużyte Liczniki [Pulsacja] x 2)  
  
Zyskuje 1 Mocy [Pulsacja] za każde łączne zużycie 10 własnego Licznika [Pulsacja] podczas walki  
  
Podstawowe Umiejętności ataku i umiejętności Kontry możliwe w starciu traktowane są jako Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: Koniec dzieciństwa (la Fin de l'enfance)

*od ulepszenia 3*

Zyskuje [Nieustający Głód] według następujących warunków (maks. 50 na turę):  
- Zużywając Licznik [Pulsacja], zyskuje stosy równy zużytym Licznikom  
- Gdy podstawowe Umiejętności odzyskują HP innym sojusznikom, zyskuje stosy równy rzeczywistej wartości leczenia  
- Zyskuje 1 stos za każde łączne utracone 10 HP sojuszników  
- Przy trafieniu podstawowym atakiem innego sojusznika Le Rouge zyskuje 2 stosy  
- Na koniec tury zyskuje 5 stosów za każdego sojusznika Le Rouge na polu poza tą jednostką  
  
Na koniec tury, przy 100+ [Nieustający Głód], jeżeli nie ma [Szlachetna Duma], na początku następnej tury zamienia Umiejętność dolnego wiersza lewego slotu na „La Voracité”  
  
Na początku walki, jeżeli po raz pierwszy w tej walce wyposażona jest „La Voracité” albo „La Castration”, zyskuje [Rozpaczliwy Głód] i [Szlachetna Duma] oraz usuwa swój Próg Przełamania  
- Zamienia wyposażone podstawowe Umiejętności na Umiejętności wyłączne [Szlachetna Duma]  
- Podstawowe Umiejętności celujące w sojuszników atakują nieoparciego losowego wroga  
- Na koniec ataku Umiejętności uruchomionej tym efektem zużywa cały [Nieustający Głód]  
  
Na koniec tury, przy 150 [Nieustający Głód], jeżeli ma [Szlachetna Duma], a na początku następnej tury nie ma „La Voracité” na panelu, zamienia jedną podstawową Umiejętność na „La Voracité” (najpierw dolna Umiejętność lewego slotu)

#### Pasywka bojowa: La Moisson

*od ulepszenia 3*

Gdy efekty jej podstawowych Umiejętności zużywają HP sojusznika, ten nie zostaje Przełamany tymi efektami, a jego HP nie spada poniżej 1  
  
Przy Rezonansie Żądzy 3+, na koniec walki nakłada [Rozpaczliwy Głód] w następnej turze na (Rezonans Żądzy / 3) Sojuszników poza tą jednostką (zaokrąglone w górę)  
- Najpierw sojusznicy Le Rouge, nakładane w kolejności przydziału  
- Jeżeli ma [Szlachetna Duma], nakłada ten efekt na +1 więcej sojusznika (maks. 4)  
  
Jeżeli nie ma [Szlachetna Duma]:  
- Przy użyciu Umiejętności [Dwubiegunowość] na sojuszniku nakłada 1 [Asysta przy Boskości] na działającego sojusznika Le Rouge z najwyższym obecnym HP (1 raz na turę)  
- Na koniec podstawowego ataku [Tożsamość Ładunku] poza tą jednostką, jeżeli główny cel nie zginął, stosuje „Je vous aide” przeciwko temu wrogowi (1 raz na turę)  
  
Jeżeli ma [Szlachetna Duma]:  
- Zyskuje [Czerwona Kołyska]  
- Aktywuje [Bufet【Buffet】] na obecnym polu bitwy  
- Na koniec tury zyskuje [Rozpaczliwy Głód] w następnej turze  
- Na początku walki nakłada 1 [Asysta przy Boskości] na działającego sojusznika Le Rouge z najwyższym obecnym HP  
- Na koniec ataku podstawową Umiejętnością ataku przeciwko wrogom, jeżeli główny cel ma 5 stosów [L'Abject], stosuje „La Demande” (1 raz na turę)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 3*

Zwiększa własny Licznik [Pulsacja] o 1 za każde uruchomienie [Krwawienie] podczas walki (maks. 10 razy na turę)  
  
Na koniec walki, jeżeli nie jest w stanie [Paroksyzm] i ma 15+ Licznika [Pulsacja], zużywa cały Licznik [Pulsacja], aby w następnej turze zyskać 3 [Paroksyzm]  
- Odzyskuje Poczytalność równą (3 x Liczniki [Pulsacja] zużyte ponad 15) (maks. 15)  
  
Po wygaśnięciu [Paroksyzm] zużywa cały własny Licznik [Pulsacja], odzyskując HP równy (zużyte Liczniki [Pulsacja] x 2)  
  
Zyskuje 1 Mocy [Pulsacja] za każde łączne zużycie 10 własnego Licznika [Pulsacja] podczas walki  
  
Podstawowe Umiejętności ataku i umiejętności Kontry możliwe w starciu traktowane są jako Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: Les Pouvoirs de la vie

*od ulepszenia 3; posiadane 2× Żądza, posiadane 2× Obżar.*

Gdy sojusznik Le Rouge zostaje Przełamany obrażeniami, stosuje na nim „Le Manque-à-être” (1 raz na turę, z wyłączeniem wymuszonego Przełamania)  
  
Jeżeli nie ma [Szlachetna Duma]:  
- Gdy sojusznik spoza Le Rouge zostaje Przełamany obrażeniami, stosuje na nim „Le Manque-à-être” (1 raz na spotkanie, z wyłączeniem wymuszonego Przełamania)  
  
Jeżeli ma [Szlachetna Duma]:  
- Gdy inny sojusznik Le Rouge otrzymuje obrażenia sprowadzające HP do 0, HP nie spada poniżej 1, a ten sojusznik odzyskuje 50% Maks. HP (zaokrąglone w górę, 1 raz na spotkanie na Tożsamość)

#### Pasywka wsparcia: Pożeranie bez umiaru

*od ulepszenia 3; rezonans 3× Żądza*

Na początku walki nakłada 2 [Wzrost Poziomu Ataku] na 1 Sojusznika z najniższym HP  
Na koniec ataku Umiejętnością ataku ten sojusznik odzyskuje 5% Maks. HP (min. 1, 1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Memories. Experiences. What could be the proof of "me," I wonder? I've made the climb again to find the answer no one's been able to give me.
- **Poranne powitanie:** A season begins again, and before long, it comes to an end. Then when one season ends, another begins. Season after season, the events within remain the same; but they are, in truth, trapped in a greater cycle: the cycle of the Voices—or, rather, the "Giants."
- **Popołudniowe powitanie:** I thought the sunlight, the alien Voice... held the answer to my question. But... the sunlight gave me no answers, instead offering only encouragement... Maybe I don't yet have anything that I... truly desire...
- **Wieczorne powitanie:** Off-season... sale...? But why keep these piled here? I don't get it. If they don't sell, just eat them up. Start with the nearest dish, then move on to the next one until there's none left.
- **Rozmowa 1:** Watching everything unfold exactly as I'd known it would is... such a scary feeling. So why does the Obsidian God keep trying to decide how everything must end? What worth could there be in a hollow cycle... that only spins in place...?
- **Rozmowa 2:** ... The longer the adventure gets, the more I find words and expressions that I can't share with others. And even when I do, they don't seem to understand me. Maybe that's why I've begun talking to myself more and more frequently. At least the hunger subsides a little when I'm chewing on something.
- **Rozmowa 3:** Why does everything have to end with death? Why can't we just start from the beginning again? I... don't get it. I don't like it. Why can't we just start over after we die? That way, we wouldn't ever have to hesitate before making a choice... That way, we could keep experiencing...
- **Rozmowa po synchronizacji 1:** As I uncovered more and more of the unknown world, the cold retreated to an unseen corner of my mind; the hunger beneath my notice as the hollow of my heart filled. But now that I have learned all there is to be learned... I feel only the cold... and the loneliness.
- **Rozmowa po synchronizacji 2:** This insatiable emptiness... this unquenchable thirst... Neither of these is mine, yet I cannot help but think they are. Every thread that comprises my being is... a wish of another, nailed into the sense of hunger. Then, this instinctive, unbearable voracity has to be... my nature, my fate to bear.
- **Bezczynność:** Undo only the silkiest threads... Grow tall and strong...
- **Synchronizacja:** At long last, the Buffet is served. We—I—shall devour this department store from foundation to apex, so that none among you shall ever scrape an empty plate again.
- **Wybór do składu:** I can't stop if I'm going to reach what I desire.
- **Wejście na etap:** I don the virtues and ascend.
- **Wybór w walce 1:** ... Why did you call me?
- **Wybór w walce 2:** ... If you have questions to ask, raise your hand and wait. I will answer them one at a time.
- **Rozpoczęcie ataku 1:** I can't stop myself anymore.
- **Rozpoczęcie ataku 2:** Spływajcie.
- **Przełamanie wroga 1:** Move...
- **Przełamanie wroga 2:** I drink when my throat burns with thirst.
- **Przełamanie 1:** It hurts...
- **Przełamanie 2:** It hurts...
- **Pokonanie wroga 1:** ... To the rock bottom you fall.
- **Pokonanie wroga 2:** I eat when I'm hungry, no more, no less.
- **Własna śmierć 1:** Next time... I'll... climb higher...
- **Własna śmierć 2:** ... I didn't want to... hurt anymore...
- **Udana próba:** I just happened to know the answer ahead of time. It wasn't... a divine prophecy or anything.
- **Nieudana próba:** There is no better way to escape our fate.
- **Zwycięstwo:** I am a being woven from threads of fathomless hunger... This paltry "feast" cannot fill me. Bring me more. Scour for the Obsidian God's delicacies and present them before me—I should like to devour all that comes within my sight.
- **Zwycięstwo EX CLEAR:** Mark my words, Obsidian God. At the end of this adventure... I *will* wrest free of my fate as you have gazed it.
- **Porażka:** ... I am once again reduced to an experience. I am still nothing more than an experience that ravenously devours...

### 000 Fikser Biura Klin — Sinclair
Walpurgisnacht - X · Fikserzy, Biuro Klin

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | Walpurgisnacht - X                                                    |
| HP                        | 72 (+2,52 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 60% / 30%                                                             |
| Grzech wyróżniony         | Obżar.                                                                |
| Słowa kluczowe            | Oddech, Drżenie                                                       |
| Data aktualizacji         | 20261112                                                              |

#### Umiejętność 1 (×3): Zderzenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Przebicie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Obżar. | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 1 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +1  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Ponownie używa ostatnią monetę 1 raz  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Klin - Don Quixote]

*Od ulepszenia 2:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +2  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Ponownie używa ostatnią monetę 1 raz  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Klin - Don Quixote]

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +2  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Ponownie używa ostatnią monetę 1 raz  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Klin - Don Quixote]

#### Umiejętność 2 (×2): Na fali natarcia

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 3: Zadaje +5% obrażeń za każde 1 [Ocena Pola Walki] (maks. 15%)

*Od ulepszenia 4:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 3: Zadaje +5% obrażeń za każde 1 [Ocena Pola Walki] (maks. 20%)

#### Umiejętność 3 (×1): Zamach włócznią

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Pycha  | Przebicie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +1  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Zadaje +20% obrażeń  
Moneta 2: [Przy Trafieniu] Zyskuje 4 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 4: Zadaje +10% obrażeń za każde 1 [Ocena Pola Walki] (maks. 40%)  
Moneta 4: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], zadaje +20% obrażeń  
Moneta 4: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], wywołuje [Konwersja Amplitudy] do [Drżenie - Rozpad]  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +3  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Zadaje +30% obrażeń  
Moneta 2: [Przy Trafieniu] Zyskuje 4 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 4: Zadaje +10% obrażeń za każde 1 [Ocena Pola Walki] (maks. 40%)  
Moneta 4: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], zadaje +30% obrażeń  
Moneta 4: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], wywołuje [Konwersja Amplitudy] do [Drżenie - Rozpad]  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Umiejętność 4 (×0): Przebiję cię szybko i pewnie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          4 |         +5 |      3 |           +4 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku  
Moc Starcia +1 za każde 2 [Klin - Don Quixote] celu (maks. 4)  
[Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +1  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Zadaje +20% obrażeń  
[Koniec Ataku] Usuwa cały [Klin - Don Quixote] celu  
[Koniec Ataku] Sojusznik Tożsamości Szef Biura Klin Outis zyskuje 3 [Przewaga]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zyskuje 4 [Oddech]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +10% obrażeń za każde 1 [Ocena Pola Walki] (maks. 40%)  
Moneta 3: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Ponownie używa tę monetę (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], uruchamia [Konwersja Amplitudy] w [Drżenie - Rozpad]  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Zadaje obrażenia Przebijające równe ([Klin - Don Quixote] celu x 6)% końcowych obrażeń tej monety (maks. 48%)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Wywołuje [Wybuch Drżenia] 2 razy. Zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 4:* Ta Umiejętność traktowana jest jako Umiejętność ataku nawet przy uruchomieniu zamiast Umiejętności obrony; nie podlega efektom zmieniającym Moc obrony, a podlega efektom zmieniającym Moc ataku  
Moc Starcia +1 za każde 2 [Klin - Don Quixote] celu (maks. 4)  
[Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Więź]: Po Rezonansie z Umiejętnościami Fiksera Biura Klin Don Quixote uruchamia poniższe efekty (1 raz na turę):  
- [Przy Użyciu] Moc Starcia +3  
- [Przy Użyciu] Zyskuje 1 [Ocena Pola Walki]  
- [Przy Użyciu] Zadaje +30% obrażeń  
[Koniec Ataku] Usuwa cały [Klin - Don Quixote] celu  
[Koniec Ataku] Sojusznik Tożsamości Szef Biura Klin Outis zyskuje 3 [Przewaga]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zyskuje 4 [Oddech]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +10% obrażeń za każde 1 [Ocena Pola Walki] (maks. 40%)  
Moneta 3: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Ponownie używa tę monetę (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], uruchamia [Konwersja Amplitudy] w [Drżenie - Rozpad]  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Zadaje obrażenia Przebijające równe ([Klin - Don Quixote] celu x 6)% końcowych obrażeń tej monety (maks. 48%)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Wywołuje [Wybuch Drżenia] 2 razy. Zmniejsza Licznik [Drżenie] celu o 2

#### Obrona: Złapanie oddechu

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Pycha  | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Przy 6+ Mocy [Oddech] Moc Monet +1  
[Udany Unik] Zyskuje 1 [Oddech] (3 razy na turę)  
[Koniec walki] Jeżeli ta jednostka nie zyskała w tej turze [Ocena Pola Walki] efektami Umiejętności, zyskuje 1 [Ocena Pola Walki] (1 raz na turę)

*Od ulepszenia 3:* [Początek Walki] Jeżeli cel ma 4+ [Klin - Don Quixote], zamiast tego stosuje „Przebiję cię szybko i pewnie” (1 raz na turę; uruchamia się także przy atakach nieopartych)  
[Przy Użyciu] Przy Mocy [Oddech] 6 lub wyższej Moc Monet +1  
[Udany Unik] Zyskuje 2 [Oddech] (3 razy na turę)  
[Koniec walki] Jeżeli w tej turze nie zyskała [Ocena Pola Walki] efektami Umiejętności, zyskuje 1 [Ocena Pola Walki] (1 raz na turę)

*Od ulepszenia 4:* [Początek Walki] Jeżeli cel ma 4+ [Klin - Don Quixote], zamiast tego stosuje „Przebiję cię szybko i pewnie” (1 raz na turę; uruchamia się także przy atakach nieopartych)  
[Przy Użyciu] Przy Mocy [Oddech] 6 lub wyższej Moc Monet +1  
[Udany Unik] Zyskuje 2 [Oddech] (3 razy na turę)  
[Udany Unik] Zyskuje 1 [Pośpiech] w następnej turze (1 raz na turę)  
[Koniec walki] Jeżeli w tej turze nie zyskała [Ocena Pola Walki] efektami Umiejętności, zyskuje 1 [Ocena Pola Walki] (1 raz na turę)

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 1*

W menu wyposażenia drużyny:  
- Wybranie Fiksera Biura Klin Sinclair automatycznie wybiera Tożsamość Don Quixote jako Fikser Biura Klin Don Quixote  
- Odwołanie Fiksera Biura Klin Don Quixote automatycznie wybiera Tożsamość Sinclair jako najnowszą wybraną Tożsamość, która nie jest Fikserem Biura Klin Sinclair (jeżeli Tożsamość Fikser Biura Klin Sinclair była już wybrana przy wejściu do menu wyposażenia, jej odwołanie automatycznie wybierze Grzesznik LCB Sinclair)  
  
Od początku tury do rozpoczęcia walki, jeżeli Szybkość jest niższa niż Szybkość sojusznika Tożsamości Fikser Biura Klin Don Quixote, Szybkość rośnie, aż wartości się zrównają (ten efekt nie uruchamia się, jeżeli którakolwiek z tych dwóch Tożsamości ma -45 Poczytalności albo działa na nią efekt unieruchamiający Szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 1*

Na początku tury zyskuje 1 [Ocena Pola Walki]  
  
Po spełnieniu któregokolwiek z poniższych warunków nakłada 1 [Klin - Sinclair] na główny cel (1 raz na turę)  
- Przy trafieniu ostatnią monetą Umiejętności ataku w główny cel  
- Przy skutecznym uniku wszystkich monet Umiejętności agresora Umiejętnością uniku

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 1*

Gdy sojusznik Tożsamości Dawn Office Fikser Faust używa Umiejętności „Rozczłonkowanie w samo południe”, moneta 2 tej Umiejętności zyskuje poniższe efekty (1 raz na turę):  
- [Więź]: Fikser Biura Klin Sinclair  
· [Przy Trafieniu] Nakłada 2 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
· [Przy Trafieniu] Nakłada 2 [Drżenie]  
· [Przy Trafieniu] Nakłada 1 [Klin - Sinclair]  
· [Przy Trafieniu] Sojusznik Tożsamości Szef Biura Klin Outis zyskuje 1 [Braterstwo Świtu]

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 2*

W menu wyposażenia drużyny:  
- Wybranie Fiksera Biura Klin Sinclair automatycznie wybiera Tożsamość Don Quixote jako Fikser Biura Klin Don Quixote  
- Odwołanie Fiksera Biura Klin Don Quixote automatycznie wybiera Tożsamość Sinclair jako najnowszą wybraną Tożsamość, która nie jest Fikserem Biura Klin Sinclair (jeżeli Tożsamość Fikser Biura Klin Sinclair była już wybrana przy wejściu do menu wyposażenia, jej odwołanie automatycznie wybierze Grzesznik LCB Sinclair)  
  
Od początku tury do rozpoczęcia walki, jeżeli Szybkość jest niższa niż Szybkość sojusznika Tożsamości Fikser Biura Klin Don Quixote, Szybkość rośnie, aż wartości się zrównają (ten efekt nie uruchamia się, jeżeli którakolwiek z tych dwóch Tożsamości ma -45 Poczytalności albo działa na nią efekt unieruchamiający Szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 2*

Na początku tury zyskuje 1 [Ocena Pola Walki]  
  
Po spełnieniu któregokolwiek z poniższych warunków nakłada 1 [Klin - Sinclair] na główny cel (1 raz na turę)  
- Przy trafieniu ostatnią monetą Umiejętności ataku w główny cel  
- Przy skutecznym uniku wszystkich monet Umiejętności agresora Umiejętnością uniku

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 2*

Gdy sojusznik Tożsamości Dawn Office Fikser Faust używa Umiejętności „Rozczłonkowanie w samo południe”, moneta 2 tej Umiejętności zyskuje poniższe efekty (1 raz na turę):  
- [Więź]: Fikser Biura Klin Sinclair  
· [Przy Trafieniu] Nakłada 2 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
· [Przy Trafieniu] Nakłada 2 [Drżenie]  
· [Przy Trafieniu] Nakłada 1 [Klin - Sinclair]  
· [Przy Trafieniu] Sojusznik Tożsamości Szef Biura Klin Outis zyskuje 1 [Braterstwo Świtu]

#### Pasywka bojowa: Łowcy Miasta

*od ulepszenia 2; posiadane 2× Lenistwo, posiadane 2× Pycha*

Na koniec walki przy 10+ Mocy [Oddech] zyskuje w następnej turze 1 [Pośpiech]  
  
Przy ponad 20 Mocy [Oddech] podstawowe Umiejętności zadają +(nadwyżka)% więcej obrażeń przy trafieniu krytycznym (maks. 15%)

#### Pasywka bojowa: Don Quixote… proszę się skupić.

*od ulepszenia 4*

W menu wyposażenia drużyny:  
- Wybranie Fiksera Biura Klin Sinclair automatycznie wybiera Tożsamość Don Quixote jako Fikser Biura Klin Don Quixote  
- Odwołanie Fiksera Biura Klin Don Quixote automatycznie wybiera Tożsamość Sinclair jako najnowszą wybraną Tożsamość, która nie jest Fikserem Biura Klin Sinclair (jeżeli Tożsamość Fikser Biura Klin Sinclair była już wybrana przy wejściu do menu wyposażenia, jej odwołanie automatycznie wybierze Grzesznik LCB Sinclair)  
  
Od początku tury do rozpoczęcia walki, jeżeli Szybkość jest niższa niż Szybkość sojusznika Tożsamości Fikser Biura Klin Don Quixote, Szybkość rośnie, aż wartości się zrównają (ten efekt nie uruchamia się, jeżeli którakolwiek z tych dwóch Tożsamości ma -45 Poczytalności albo działa na nią efekt unieruchamiający Szybkość)

#### Pasywka bojowa: Wbicie klina

*od ulepszenia 4*

Na początku tury zyskuje 1 [Ocena Pola Walki]  
  
Po spełnieniu któregokolwiek z poniższych warunków nakłada 1 [Klin - Sinclair] na główny cel (1 raz na turę)  
- Przy trafieniu ostatnią monetą Umiejętności ataku w główny cel  
- Przy skutecznym uniku wszystkich monet Umiejętności agresora Umiejętnością uniku

#### Pasywka bojowa: Plecami do siebie w blasku świtu

*od ulepszenia 4*

Gdy sojusznik Tożsamości Dawn Office Fikser Faust używa Umiejętności „Rozczłonkowanie w samo południe”, moneta 2 tej Umiejętności zyskuje poniższe efekty (1 raz na turę):  
- [Więź]: Fikser Biura Klin Sinclair  
· [Przy Trafieniu] Nakłada 2 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
· [Przy Trafieniu] Nakłada 2 [Drżenie]  
· [Przy Trafieniu] Nakłada 1 [Klin - Sinclair]  
· [Przy Trafieniu] Sojusznik Tożsamości Szef Biura Klin Outis zyskuje 1 [Braterstwo Świtu]

#### Pasywka bojowa: Łowcy Miasta

*od ulepszenia 4; posiadane 2× Lenistwo, posiadane 2× Pycha*

Na koniec walki przy 10+ Mocy [Oddech] zyskuje w następnej turze 1 [Pośpiech]  
  
Przy ponad 20 Mocy [Oddech] podstawowe Umiejętności zadają +(nadwyżka)% więcej obrażeń przy trafieniu krytycznym (maks. 25%)

#### Pasywka wsparcia: Dotrzymywanie kroku

*od ulepszenia 3; posiadane 4× Pycha*

Na koniec tury nakłada 1 [Pośpiech] w następnej turze na 1 Tożsamość sojusznika z najniższą Szybkością (najpierw Fikserzy)  
- Jeżeli ta Tożsamość sojusznika jest Fikserem, zamiast tego nakłada 1 [Pośpiech] i 1 [Wzrost Poziomu Ataku] w następnej turze

#### Kwestie

- **Pozyskanie Tożsamości:** 'Twas my spear that skewered the foe's throat last! Surely that kill is mine to claim? That leaves thee with two, young Sinclair. Fair's fair. What kind of logic is that? We *both* ran that one through—so that's two and a half each. Seriously, how do you say that with a straight face?
- **Poranne powitanie:** Young Sinclair!! Come thee to the cupboard...! Prithee, fetch down the cereal...! Who saw fit to place it at such a lofty height?! ... I did. When I used to be able to reach it. Now I can't. W-well, that's... You know, if you'd actually bothered to read the fine print on the insurance, I wouldn't have been stuck like this...
- **Popołudniowe powitanie:** "Tangsu*yuk*". "Yukgae*jang*"! "Jambon-beur*re*". Re... "Reblochon on potato gra*tin*"! Ugh... Tang... "Tangba*o*"...? O... "Omuri*ce*"! What sayest thou to that? Heh. "Smørre*brød*". Ehhhh?! "Ble"? "Bro"? What manner of food is that?! It's an open-faced sandwich. All right, then. Guess you're buying lunch today. *groan* Very well. I shall fetch some omurice... to go.
- **Wieczorne powitanie:** Nnngh...! *huff* *huff* Every evening... 'tis the same nightmare—those wretches tearing young Sinclair limb from limb, again and again... ...? Did you call me? Ah, n-nay! 'Tis nothing, nothing at all!
- **Rozmowa 1:** ... Don Quixote, please tell me you haven't forgotten the upcoming insurance renewal. Hm?! N-nay, of course not...! ... And go over the add-ons. I swear, if you forget to get the clone body's growth shots covered again, I'm gonna... *sigh* 'Twas my fault, forsooth... Have I not admitted my guilt often enough...?
- **Rozmowa 2:** Ugh... You know, you're getting *insufferable*. Nobody said you were wrong or anything. Verily, we ought to give him some space, young Sinclair... He hath yet to recover... No, enough is enough. All we said was we'll work together on this one job 'cause Fixers who think like you aren't a good fit for our Office, simple as that. And you had to be a miserable ass about it out of the blue! Could you please... never mind. Look, you little—stop frowning already, would you?
- **Rozmowa 3:** A wedge, thou seest, is a weapon most divorced from cleaving and crushing. Behold the pinpoint-keen tip of this spear mine: dost thou see?! 'Tis a weapon of unparalleled efficiency! A strike most singular and focus most fine requireth little strength to execute. Such is the work befitting a "Wedge!" Consequently! Those who seek our Office with a quest in their bosom expect no brute strength, nay; 'tis swiftness and precision... founded upon the bedrock of shrewd and precise situational assessment! Heh heh, *that* is what our Office is!
- **Rozmowa po synchronizacji 1:** Not exactly the kind of situation where we can afford to be polite. I'll get to skewering you right away. As a Fixer, I can scarce afford proper etiquette when lives stand at stake! Surely thou canst understand!
- **Rozmowa po synchronizacji 2:** Our Office has particularly low tolerance for dickheads who like to dress themselves up as "selfless." Doubly so when the most selfish of them don't seem to realize that himself.
- **Bezczynność:** ... How long is that punk going to leech on our Office? Prithee, practice patience! Thou recallest Lady Outis's reassurance, dost thou not? He shall depart anon following this contract's completion.
- **Synchronizacja:** Hey, don't glare at us now. We just poked you to make sure. Heh heh, I had heard that thou wert supposed to be "nice"—I expect naught else but the maximum generosity from thee!
- **Wybór do składu:** ... Are you trying to pick a fight with me?
- **Wejście na etap:** I'll skewer you all.
- **Wybór w walce:** ... Don Quixote told you to talk to me, didn't she? Tell her I don't have time for chit-chat either!
- **Rozpoczęcie ataku:** Skewer!
- **Przełamanie wroga:** Let's make this quick.
- **Przełamanie:** Tsk, no help at all...
- **Pokonanie wroga:** You guys always end up on a skewer, anyway.
- **Własna śmierć:** What an... idiotic move...
- **Udana próba:** ... All in a day's work.
- **Nieudana próba:** ... Heard you the first time! C'mon, this *has* to be right...
- **Zwycięstwo:** Phew... That be one quest behind us! What sayest thou, young Sinclair, to a moment's respite? We still have some headaches to deal with, but... Eh, it's whatever at this point, right?
- **Zwycięstwo EX CLEAR:** They gave us some trouble, but— —verily, once accepted, no contract is beyond us! Yeah, this contract was also— —settled in the Wedgiest fashion! ARRRGH!!!!! Holy shit, can you stop cutting me off for one damn second?!
- **Porażka:** Damn punk... I knew he'd hightail it the moment shit hit the fan... Alas... 'twas an expected outcome, was it not...? Tsk, don't talk...! You're gonna lose more blood than insurance's willing to cover...
