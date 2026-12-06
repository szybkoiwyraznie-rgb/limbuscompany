# Limbus Company — Faust: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Zabójcza, ×0,5 = Odporna).
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Akta więźnia

> Grzesznica, która opracowała silnik Mephistophelesa, autobusu Limbus Company.
> Twierdzi, że w całym Mieście nikt nie dorównuje jej wiedzą ani mądrością,
> i nie ma w tym przesady. Może pana razić jej postawa, jakby rozmawiała
> z Kierownikiem wyłącznie z konieczności. Ponieważ tę samą wyniosłość,
> skrywaną przed światem, okazuje wszystkim, nie ma szans na poprawę;
> zalecamy po prostu kiwnąć głową. To geniusz jak nikt inny, ale my
> nie wiemy, jak z niego korzystać. Może to pan odkryje?

## Katalog Identity

| Rzadkość | Identity                                 |           Sezon | Grzech wyróżniony | Tagi                                                                   | Słowa kluczowe      |
| -------: | ---------------------------------------- | --------------: | ----------------- | ---------------------------------------------------------------------- | ------------------- |
|        0 | Grzesznik LCB                            |               0 | Pycha             | Limbus Company, LCB                                                    | —                   |
|       00 | Agent porządkowy 2. poziomu W Corp.      |               0 | Zazdrość          | W Corp.                                                                | Ładunek             |
|       00 | Ocalała pracownica Lobotomy Corporation  |               1 | Żądza             | Fikserzy, Oddział Lobotomy Corp., L Corp.                              | Rozerwanie, Oddech  |
|      000 | Dzierżąca                                |               1 | Żądza             | N Corp., Fanatyk N Corp.                                               | Krwawienie          |
|       00 | Południowa Sekcja 4 Stowarzyszenia Zwei  |               0 | Zazdrość          | Fikserzy, Stowarzyszenie Zwei                                          | —                   |
|      000 | Południowa Sekcja 4 Stowarzyszenia Seven |               0 | Obżar.            | Fikserzy, Stowarzyszenie Seven                                         | Rozerwanie          |
|      000 | Lobotomy E.G.O:: Żal                     | wydarzenie 9101 | Gniew             | Centrala Lobotomy Corp., Sprzęt E.G.O, L Corp.                         | Drżenie             |
|      000 | Zabójca Rodu Ostrza                      |               3 | Pycha             | Syndykat, Ród Ostrza                                                   | Oddech, Krwawienie  |
|       00 | Butler Wuthering Heights                 |               4 | Pycha             | Fikserzy, Wuthering Heights                                            | Zatonięcie          |
|      000 | Szef Biura MultiCrack                    |               4 | Przygnębienie     | Fikserzy, Mechaniczny Amalgamat, Biuro MultiCrack                      | Ładunek             |
|      000 | LCE E.G.O:: Gwiazda Płomiennego Kwiatu   |               5 | Gniew             | Sprzęt E.G.O, Limbus Company, LCE                                      | Oparzenie           |
|      000 | Wataha Heishou - Przodownik Gałęzi Mao   |               6 | Obżar.            | Wataha Heishou, Przodownik Watahy Heishou, Wataha Heishou - Gałąź Mao, | Rozerwanie          |
|          |                                          |                 |                   |   H Corp.                                                              |                     |
|      000 | Wschodnia Sekcja 3 Stowarzyszenia Shi    |               0 | Gniew             | Fikserzy, Stowarzyszenie Shi                                           | Krwawienie, Oddech  |
|      000 | Prozelita Wskaziciela: [Karteczka]       |               7 | Lenistwo          | Palce, Wskaziciel                                                      | Oddech, Zatonięcie  |
|      000 | Dom Pająków: Uczeń z Serdecznego Palca   |               7 | Obżar.            | Mechaniczny Amalgamat, Palce, Korporyzm, Serdeczny Palec, Dom Pająków  | Krwawienie, Ładunek |
|      000 | Fikser Biura Jutrzenka                   | wydarzenie 9109 | Pycha             | Fikserzy, Biuro Jutrzenka                                              | Oparzenie, Drżenie  |

## Profile

### 0 Grzesznik LCB — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                     |
| Sezon                     | 0                                                                     |
| HP                        | 84 (+2,9 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                 |
| Poziom obrony             | poziom +1                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×0,5 (Odporna), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 60% / 30% / 15%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Limbus Company, LCB                                                   |
| Słowa kluczowe            | —                                                                     |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Cięcie w dół

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +7 |      1 |           −1 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +7 |      1 |           −1 |    1 |
|          4 | Pycha  | Uderzenie |          4 |         +7 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 Paraliżu

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 1 Paraliżu

#### Umiejętność 2 (×2): Cięcie w górę

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +4 |      2 |           −1 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +4 |      2 |           −1 |    1 |
|          4 | Lenistwo | Uderzenie |          5 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada w następnej turze 2 Spadku Poziomu Ataku

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 3 Spadku Poziomu Ataku

#### Umiejętność 3 (×1): Wiercące pchnięcie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Przebicie |          6 |         +2 |      2 |           −1 |    1 |
|          4 | Obżar. | Przebicie |          7 |         +2 |      2 |           −1 |    1 |

Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Mocy Ataku  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Mocy Ataku

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |
|          4 | Pycha   | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |

#### Pasywka bojowa: Analiza

*od ulepszenia 1; rezonans 2× Pycha*

Zadaje +10% obrażeń celom z negatywnymi efektami

#### Pasywka wsparcia: Obserwacja

*od ulepszenia 3; posiadane 3× Pycha*

1 Sojusznik z najwyższym Maks. HP: przy trafieniu atakiem z 25% szansą nakłada 2 Spadku Poziomu Ataku

#### Kwestie

- **Pozyskanie Tożsamości:** Faust. Geniusz, jakiego spotyka się w życiu raz, jeśli w ogóle.
- **Poranne powitanie:** Od zawsze, gdy prześpię ponad trzy godziny, oczy same mi się otwierają. Sądziłam, że to zjawisko naturalne, lecz jak się okazuje, nie u wszystkich.
- **Popołudniowe powitanie:** Faust uważa krótką ekspozycję na światło słoneczne za czynność pożyteczną.
- **Wieczorne powitanie:** Nie zadaję sobie trudu, by mieć hobby, ale niegdyś lubiłam obserwować gwiazdy.
- **Rozmowa 1:** …Jeśli należy pan do osób, które najpierw wołają, a potem zastanawiają się, co powiedzieć, polecam korespondencję pisemną.
- **Rozmowa 2:** Rozważam dostosowanie poziomu rozmowy do poszczególnych Grzeszników. Powtarzanie czegoś dwa razy lub więcej jest nieefektywne.
- **Rozmowa 3:** Dante, to, że znam wszystkie odpowiedzi, nie znaczy, że odpowiem na każde pytanie.
- **Bezczynność:** Chwilowe odstępstwo mieści się w granicach tolerancji.
- **Wybór do składu:** Pójdę za panem.
- **Wejście na etap:** Gotowa do wymarszu.
- **Wybór w walce:** O co chodzi, Kierowniku?
- **Rozpoczęcie ataku:** Rozpoczynam działanie.
- **Przełamanie wroga:** Oto okazja.
- **Przełamanie:** Agh!
- **Pokonanie wroga:** Wynik oczywisty.
- **Śmierć sojusznika:** To nie było efektywne.
- **Udana próba:** Proszę nie przywiązywać się do sukcesu.
- **Nieudana próba:** Proszę nie rozpamiętywać porażki.
- **Zwycięstwo:** Czy jest jakiś powód, by się z tego cieszyć?
- **Zwycięstwo EX CLEAR:** Wynik nieco powyżej oczekiwań, jak widzę.
- **Porażka:** Nie wiązałam z tym wielkich nadziei.

### 00 Agent porządkowy 2. poziomu W Corp. — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 0                                                                     |
| HP                        | 88 (+3,05 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 60% / 30%                                                             |
| Grzech wyróżniony         | Zazdrość                                                              |
| Tagi                      | W Corp.                                                               |
| Słowa kluczowe            | Ładunek                                                               |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Obieg energii

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +6 |      1 |           −1 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +8 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Ładunku o 1

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika Ładunku

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje +2 Licznika Ładunku  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika Ładunku

#### Umiejętność 2 (×2): Skok

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          4 |         +4 |      2 |           −1 |    1 |
|          3 | Przygnębienie | Uderzenie |          5 |         +4 |      2 |           −1 |    1 |
|          4 | Przygnębienie | Uderzenie |          6 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładunku, aby w następnej turze nałożyć 4 Spętania

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładunku, aby w następnej turze nałożyć 4 Spętania

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Ładunku o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Ładunku o 3  
Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładunku, aby w następnej turze nałożyć 4 Spętania

#### Umiejętność 3 (×1): Przeciążenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          6 |         +2 |      3 |           −1 |    1 |
|          4 | Gniew  | Uderzenie |          6 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 3: [Przy Trafieniu] Zużywa 5 Licznika Ładunku, aby w następnej turze nałożyć 2 Spadku Mocy Ataku. Nakłada 3 Paraliżu

*Od ulepszenia 4:* Przy 5+ Licznikach Ładunku Moc Starcia +2  
Moneta 3: [Przy Trafieniu] Zużywa 5 Licznika Ładunku, aby w następnej turze nałożyć 2 Spadku Mocy Ataku. Nakłada 3 Paraliżu

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |
|          4 | Zazdrość | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |

#### Pasywka bojowa: Samoładowanie

*od ulepszenia 2; posiadane 4× Zazdrość*

Zyskuje 1 Licznik Ładunku na koniec ataku

#### Pasywka bojowa: Samoładowanie

*od ulepszenia 4; posiadane 4× Zazdrość*

po zakończeniu ataku, zyskuje +1 Licznik [Ładunek]  
po zakończeniu ataku, losowy sojusznik zyskuje +1 Licznik [Ładunek]

#### Pasywka wsparcia: Łączność radiowa

*od ulepszenia 3; posiadane 3× Zazdrość*

1 Sojusznik z najniższym Maks. HP: wartość zyskiwanych Liczników Ładunku +1

#### Kwestie

- **Pozyskanie Tożsamości:** Załatwię to… sprawnie.
- **Poranne powitanie:** Faust nie lubi podróży pociągiem. Nie zawsze to ciało musi zmieniać miejsce.
- **Popołudniowe powitanie:** Ważne, by przejrzeć istotę rzeczy. Pański zegar nie jest zegarem, tak jak pociąg Warp wcale nie wykonuje warpu.
- **Wieczorne powitanie:** Proszę nie puszczać plotek mimo uszu, Dante. Każda plotka zaczyna się od okruchu prawdy.
- **Rozmowa 1:** Prawdę mówiąc, Faust nie lubiła sprzątania. Wręcz przeciwnie.
- **Rozmowa 2:** Czy przy doskonałym wyniku droga nie ma znaczenia? Tak jak pan wskrzesza ich w zamian za śmiertelny ból.
- **Rozmowa 3:** W porównaniu ze mną nie zadaje pan wielu pytań o swoje położenie. A może po prostu postanowił pan je przyjąć?
- **Rozmowa po synchronizacji 1:** Kiedyś chciałabym zebrać wszystkie sekrety Miasta w jeden obraz. A potem spokojnie go kontemplować.
- **Rozmowa po synchronizacji 2:** Faust lubi przemierzać Miasto wzdłuż i wszerz. Nie ma do tego lepszego miejsca niż to.
- **Bezczynność:** …Najwyraźniej czasem znika bez słowa. Koniec nagrania.
- **Synchronizacja:** Zaczynam coraz lepiej rozumieć to miejsce.
- **Wybór do składu:** Tak, ruszajmy.
- **Wejście na etap:** Faust. Rozpoczynam walkę.
- **Wybór w walce:** W tej chwili jestem nieco zajęta.
- **Rozpoczęcie ataku:** Załatwię to sprawnie.
- **Przełamanie wroga:** Słabość zidentyfikowana.
- **Przełamanie:** Tch!
- **Pokonanie wroga:** Załatwione.
- **Śmierć sojusznika:** Oto dlaczego nie lubię pociągów.
- **Udana próba:** Faust, zadanie wykonane.
- **Nieudana próba:** Czyżby przez nadmierny pośpiech?
- **Zwycięstwo:** Następnym razem spróbujmy skończyć szybciej.
- **Zwycięstwo EX CLEAR:** Faust, kolejna operacja zakończona bezbłędnie.
- **Porażka:** Niektórzy wykonali zbędne ruchy.

### 00 Ocalała pracownica Lobotomy Corporation — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 1                                                                     |
| HP                        | 69 (+2,39 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                                 |
| Poziom obrony             | poziom −4                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Żądza                                                                 |
| Tagi                      | Fikserzy, Oddział Lobotomy Corp., L Corp.                             |
| Słowa kluczowe            | Rozerwanie, Oddech                                                    |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Pojedynczy cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +6 |      1 |           +3 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +6 |      1 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          3 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 Rozerwania

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa Licznik Oddechu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 Rozerwania

#### Umiejętność 2 (×2): Głębokie cięcia

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Przygnębienie | Przebicie |          4 |         +3 |      3 |           +3 |    1 |
|          4 | Przygnębienie | Przebicie |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Zyskuje w następnej turze 1 Oddechu  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 1 Oddechu  
Moneta 3: [Trafienie Awersem] Zyskuje 2 Pośpiechu w następnej turze

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 4 Pośpiechu w następnej turze

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 4 Pośpiechu w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze

#### Umiejętność 3 (×1): Łapanie okazji

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          4 |         +8 |      2 |           +3 |    1 |

Gdy ta jednostka nie otrzymała obrażeń w poprzedniej turze, Moc Monet +3  
Moneta 2: [Trafienie Awersem] Nakłada 5 Rozerwania

#### Obrona: Unik

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |
|          4 | Zazdrość | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |

#### Pasywka bojowa: Determinacja

*od ulepszenia 2; rezonans 2× Żądza*

Na początku następnej tury przy 4+ Liczniku Oddechu zyskuje 2 Pośpiechu

#### Pasywka wsparcia: Poparcie

*od ulepszenia 3; rezonans 2× Żądza*

1 Sojusznik z najniższym Maks. HP: Moc Końcowa Umiejętności obrony +2

#### Kwestie

- **Pozyskanie Tożsamości:** Tu Faust. Miło mi.
- **Poranne powitanie:** Wyrobiłam sobie nawyk wnikliwej obserwacji otoczenia. Wiem również, dokąd pan teraz zmierza.
- **Popołudniowe powitanie:** To korzystne, że jest pora, gdy wszyscy mogą się rozluźnić. Dbanie o zdrowie psychiczne bywa trudniejsze, niż się wydaje.
- **Wieczorne powitanie:** Przywykłam do ciemności. Spędziłam kiedyś 59 dni sama w ciasnym pokoju bez prądu.
- **Rozmowa 1:** Moje dawne miejsce pracy znajdowało się pod ziemią. Jedynym światłem było zimne, sztuczne oświetlenie.
- **Rozmowa 2:** Staram się zrozumieć większość praw rządzących światem… ale istnieją byty, których zrozumienie trzeba sobie odpuścić.
- **Rozmowa 3:** …Tam również był Kierownik. Choć nigdy nie rozmawiałam z nim tak, twarzą w twarz. To dla mnie obce… a jednak niezłe.
- **Rozmowa po synchronizacji 1:** Często bywało, że kolega, z którym wczoraj jadłam posiłek, następnego dnia był zwłokami do uprzątnięcia. Tu przynajmniej… tak nie jest. Tak, wcale nieźle.
- **Rozmowa po synchronizacji 2:** Nieznośny ból, potwory nie wiadomo czym będące, umierający koledzy… Nie tego się boję. Boję się…
- **Bezczynność:** Nagłe zniknięcie. Znam to.
- **Synchronizacja:** I tym razem się postaram.
- **Wybór do składu:** Jestem gotowa.
- **Wejście na etap:** Oby wszystko poszło dobrze.
- **Wybór w walce:** Czy popełniłam jakiś błąd?
- **Rozpoczęcie ataku:** Teraz się nie boję.
- **Przełamanie wroga:** Reszta należy do was.
- **Przełamanie:** Ach!
- **Pokonanie wroga:** Nie było strasznie.
- **Śmierć sojusznika:** Dobrze, że pan tu jest.
- **Udana próba:** Z przygotowaniem to łatwe.
- **Nieudana próba:** Po prostu do tego przywykłam.
- **Zwycięstwo:** Taka walka należy do łatwiejszych.
- **Zwycięstwo EX CLEAR:** Faust wszędzie się wyróżniała.
- **Porażka:** Szczęście, że istnieje coś takiego jak następna szansa.

### 000 Dzierżąca — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 1                                                                     |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 4–5 / 4–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom −1                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Żądza                                                                 |
| Tagi                      | N Corp., Fanatyk N Corp.                                              |
| Słowa kluczowe            | Krwawienie                                                            |
| Data aktualizacji         | 20230323                                                              |

#### Umiejętność 1 (×3): Szaleńczy śmiech

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |         +3 |      2 |           +4 |    1 |
|          3 | Zazdrość | Przebicie |          4 |         +3 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Wygrane Starcie] Cel traci 3 Poczytalności  
Moneta 1: [Trafienie Awersem] Nakłada 1 Gwoździa  
Moneta 2: [Przy Trafieniu] Nakłada 1 Krwawienia

*Od ulepszenia 2:* [Wygrane Starcie] Cel traci 3 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada 1 Gwoździa  
Moneta 2: [Przy Trafieniu] Nakłada 2 Krwawienia

#### Umiejętność 2 (×2): Zaciśnięcie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          4 |         +2 |      3 |           +4 |    1 |
|          3 | Żądza  | Przebicie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze Spojrzenie

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Paraliżu  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze Spojrzenie

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Paraliżu  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze Spojrzenie

#### Umiejętność 3 (×1): Rozprawa

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Uderzenie |          6 |         +2 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Po zabiciu wroga tą Umiejętnością sojusznicy odzyskują 10 Poczytalności i zyskują 1 Wzrost Obrażeń Przebicia i Uderzenia  
Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Trafienie Awersem] Nakłada 2 Gwoździ  
Moneta 3: Jeżeli cel posiada 5+ Gwoździ, Zadaje +50% obrażeń

*Od ulepszenia 4:* Po zabiciu wroga tą Umiejętnością sojusznicy odzyskują 10 Poczytalności i zyskują 1 Wzrost Obrażeń Przebicia i Uderzenia  
Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Trafienie Awersem] Nakłada 2 Gwoździ  
Moneta 3: Jeżeli cel posiada 5+ Gwoździ, Zadaje +70% obrażeń

#### Obrona: Cóż za plugastwo

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |

[Udany Unik] Cel traci 3 Poczytalności

#### Pasywka bojowa: Gwizdy

*od ulepszenia 2; rezonans 4× Żądza*

Na początku walki odzyskuje 15 Poczytalności dla 2 sojuszników z najniższą Poczytalnością.  
Jeżeli celem jest Fanatyk N Corp., nakłada 1 Fanatyzmu

#### Pasywka bojowa: Gwizdy

*od ulepszenia 4; rezonans 4× Żądza*

na początku walki: przywraca 15 Poczytalności 2 sojusznikom z najniższą Poczytalnością.  
jeżeli sojusznik jest Fanatykiem N Corp., nakłada dodatkowo 2 [Fanatyzm]

#### Pasywka wsparcia: Szepty

*od ulepszenia 3; rezonans 3× Żądza*

Na początku walki odzyskuje 15 Poczytalności dla 1 sojusznika z najniższą Poczytalnością.  
Jeżeli celem jest Fanatyk N Corp., nakłada 1 Fanatyzmu

#### Pasywka wsparcia: Szepty

*od ulepszenia 4; rezonans 3× Żądza*

na początku walki: przywraca 15 Poczytalności 1 sojusznikowi z najniższą Poczytalnością.  
jeżeli sojusznik jest Fanatykiem N Corp., nakłada 2 [Fanatyzm]

#### Kwestie

- **Pozyskanie Tożsamości:** Przyłączy się pan…? Do wielkiego dzieła oczyszczenia z plugastwa?
- **Poranne powitanie:** Przybył pan w samą porę na kazanie! Hu, hu, cóż za gorliwość.
- **Popołudniowe powitanie:** Ach… na zewnątrz jest teraz pora obiadowa? Hi, hi… Zupełnie mnie to nie obchodzi.
- **Wieczorne powitanie:** Nadeszła godzina oczyszczenia… godzina, by oderwać plugastwo od czystej ziemi.
- **Rozmowa 1:** Trzeba przyjąć ból! Dopiero gdy się go przekroczy… można narodzić się na nowo.
- **Rozmowa 2:** Proszę iść za Faust… Znajdzie się pan w moim uścisku… Hi, hi.
- **Rozmowa 3:** Człowiek to ciało i krew… i kości. Cała reszta to plugastwo. …Pańską maskę mogę przeoczyć. To nic innego jak odzienie.
- **Rozmowa po synchronizacji 1:** Czy pan… nie zmywa tego, co przylgnie do dłoni? Hi, hi… No właśnie. Zmywanie plugastwa to rzecz naturalna.
- **Rozmowa po synchronizacji 2:** Firma… nie zawsze ma rację. Czasem… trzeba samemu wytyczyć sobie drogę, nieprawdaż?
- **Bezczynność:** Zatrzymał pan Faust, nie mając nic do powiedzenia…? Hm, tym razem puszczę to płazem.
- **Synchronizacja:** Wyżej… jeszcze wyżej! Ku… czystszemu ciału… Hu, hu!
- **Wybór do składu:** Z młotem w dłoni.
- **Wejście na etap:** Oby to miejsce było godne Faust.
- **Wybór w walce:** Spowiedź później.
- **Rozpoczęcie ataku:** Oczyszczenie!
- **Przełamanie wroga:** Z prochu…
- **Przełamanie:** …Mój Boże.
- **Pokonanie wroga:** …w proch!
- **Własna śmierć:** Jeszcze… nie stałam się… pełna…
- **Udana próba:** Oczywiście!
- **Nieudana próba:** …Co?
- **Zwycięstwo:** Oczyszczenie skończone…? He, he.
- **Zwycięstwo EX CLEAR:** Ku najczystszemu światu!
- **Porażka:** Porażka…? Nie do wiary. Gdzie są moje młoty?

### 00 Południowa Sekcja 4 Stowarzyszenia Zwei — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 0                                                                     |
| HP                        | 82 (+2,82 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 4–5 / 4–6 / 4–6                                                 |
| Poziom obrony             | poziom +2                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 55% / 20%                                                             |
| Grzech wyróżniony         | Zazdrość                                                              |
| Tagi                      | Fikserzy, Stowarzyszenie Zwei                                         |
| Słowa kluczowe            | —                                                                     |
| Data aktualizacji         | 20230810                                                              |

#### Umiejętność 1 (×3): Patrol

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Zazdrość | Przebicie |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przegrane Starcie] Zyskuje 2 Wzrosty Poziomu Obrony  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

*Od ulepszenia 2:* [Przegrane Starcie] Zyskuje 3 Wzrosty Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa w następnej turze Prowokację slotu tej Umiejętności o 2  
[Przegrane Starcie] Zyskuje 3 Wzrosty Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

#### Umiejętność 2 (×2): Ochrona klienta

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +2 |      3 |           −1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +3 |      3 |           −1 |    1 |
|          4 | Przygnębienie | Cięcie |          4 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Nakłada 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Moneta 1: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

*Od ulepszenia 2:* [Przy Użyciu] Nakłada 3 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Przy 5+ Wzrostach Poziomu Obrony Moc Starcia +1  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

*Od ulepszenia 4:* [Przy Użyciu] Nakłada 4 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Przy 5+ Wzrostach Poziomu Obrony Moc Starcia +2  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

#### Umiejętność 3 (×1): Prawo i porządek

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          5 |         +5 |      2 |           −1 |    1 |
|          4 | Żądza  | Cięcie |          6 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 3:* Przy 5+ Wzrostach Poziomu Obrony Moc Monet +1  
[Wygrane Starcie] Odzyskuje 2 HP  
Moneta 2: Nakłada w następnej turze 1 Pośpiechu i 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP

*Od ulepszenia 4:* Przy 5+ Wzrostach Poziomu Obrony Moc Monet +1  
[Wygrane Starcie] Odzyskuje 4 HP  
Moneta 2: Nakłada w następnej turze 1 Pośpiechu i 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP  
Moneta 2: Jeżeli celem jest Fikser Stowarzyszenia Zwei, nakłada dodatkowo 1 Pośpiechu i 1 Wzrost Poziomu Obrony

#### Obrona: Garda

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +6 |      1 |           +2 |    1 |
|          4 | Przygnębienie | obrona: blok |         12 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa w następnej turze Prowokację slotu tej Umiejętności o 3

#### Pasywka bojowa: Ochrona terenu

*od ulepszenia 2; posiadane 4× Przygnębienie*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na sojuszników po obu stronach w Panelu Sterowania

#### Pasywka bojowa: Ochrona terenu

*od ulepszenia 4; posiadane 4× Przygnębienie*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na sojuszników po obu stronach w Panelu Sterowania.  
Jeżeli ich HP jest poniżej 50%, nakłada dodatkowo 2 Wzrosty Poziomu Obrony

#### Pasywka wsparcia: Przyjęto prośbę o ochronę

*od ulepszenia 3; rezonans 2× Przygnębienie*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na 1 sojusznika z najniższym procentem HP.  
Jeżeli jego HP jest poniżej 50%, nakłada dodatkowo 2 Wzrosty Poziomu Obrony

#### Kwestie

- **Pozyskanie Tożsamości:** Faust, odebrano. Udaję się tam, skąd przyszła prośba o ochronę.
- **Poranne powitanie:** Bezpieczny poranek. Dziś również dołożymy wszelkich starań o bezpieczeństwo terenu. Miłego dnia.
- **Popołudniowe powitanie:** Melduję, że południowy patrol również nie wykazał problemów. Ach… o posiłek nie trzeba się martwić. Kiedy Faust je, patrolem zajmuje się druga osoba z jej pary. Ach, to również talent z Sekcji 4, więc nie ma powodu do obaw. Choć Faust jest lepsza.
- **Wieczorne powitanie:** Nocą… proszę w miarę możliwości trzymać się bliżej Faust. Pole widzenia się zawęża, więc ochrona może reagować wolniej niż za dnia.
- **Rozmowa 1:** Ochrona terenu wymaga wielu ludzi i umiejętności każdego z nich. Trzeba przecież obsadzić cały teren objęty umową. Dlatego jest kosztowna… ale skuteczność możemy zagwarantować.
- **Rozmowa 2:** Przy ochronie terenu w miarę możliwości działamy w cywilnych ubraniach. Kto nie rzuca się w oczy, łatwiej wyłapie tych, którzy czyhają na chronionych.
- **Rozmowa 3:** Nie wszyscy w Zwei zajmują się ochroną terenu. Oczywiście nasza Sekcja 4 również nie zajmuje się wyłącznie nią.
- **Rozmowa po synchronizacji 1:** Zwykle tę umowę zawiera się, gdy chronionych osób jest wiele. Tym samym… oczekuje się od nas ochrony klientów przed wieloma wrogami. Faust również.
- **Rozmowa po synchronizacji 2:** Pyta pan, czy ta praca jest ciężka? Nie zastanawiałam się nad tym specjalnie. Faust myśli wyłącznie o bezpieczeństwie chronionych.
- **Bezczynność:** Jeśli nie ma szczególnej sprawy, wolałabym zająć się następnym patrolem z grafiku.
- **Synchronizacja:** Rozumiem. To słuszne, by osoba bardziej kompetentna odpowiadała za większy teren. Liczę na współpracę.
- **Wybór do składu:** Gotowa.
- **Wejście na etap:** Prośba o ochronę, odebrano.
- **Wybór w walce:** W innym sektorze też są problemy?
- **Rozpoczęcie ataku:** Chronię.
- **Przełamanie wroga:** Raczej się nie ruszy.
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Wyeliminowano siły wroga.
- **Własna śmierć:** Proszę… się nie martwić. Inni… klienta…
- **Udana próba:** Takie problemy są proste.
- **Nieudana próba:** Problem nie dla Faust, jak widać.
- **Zwycięstwo:** Zadanie ochrony wykonane. Wracajmy do patrolu.
- **Zwycięstwo EX CLEAR:** Wszystkie przewidywane problemy na tym terenie rozwiązane. Na dziś kończymy patrol.
- **Porażka:** Nic… mi nie jest. Nie jestem jedyną tarczą Zwei. Co do rozwiązania umowy, proszę to jeszcze dobrze przemyśleć…

### 000 Południowa Sekcja 4 Stowarzyszenia Seven — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 0                                                                     |
| HP                        | 76 (+2,4 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Obżar.                                                                |
| Tagi                      | Fikserzy, Stowarzyszenie Seven                                        |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20230907                                                              |

#### Umiejętność 1 (×3): Analiza predykcyjna

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +3 |      2 |           +3 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 3 Rozerwania

*Od ulepszenia 2:* Jeżeli cel ma 3+ Rozerwania, Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozerwania

*Od ulepszenia 4:* Moc Monet +1 za każde 3 Rozerwania na celu (maks. 2)  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozerwania

#### Umiejętność 2 (×2): Rozbiór celu

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 3 Rozerwania  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozerwania, nakłada w następnej turze Analizę Słabości

*Od ulepszenia 2:* Jeżeli cel ma 6+ Rozerwania, Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik Rozerwania celu o 3  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozerwania, nakłada w następnej turze Analizę Słabości

*Od ulepszenia 4:* Moc Monet +1 za każde 6 Rozerwania na celu (maks. 2)  
[Wygrane Starcie] Zwiększa Licznik Rozerwania celu o 3  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozerwania, nakłada w następnej turze Analizę Słabości

#### Umiejętność 3 (×1): Profilowanie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Zadaje +10% obrażeń za każde 3 Rozerwania na celu (maks. 20%)  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 3: [Koniec Ataku] Jeżeli cel zostanie Przełamany lub zginie, zyskuje w następnej turze 1 Pośpiechu i 1 Wzrost Mocy Cięcia

*Od ulepszenia 4:* Zadaje +10% obrażeń za każde 3 Rozerwania na celu (maks. 50%)  
[Wygrane Starcie] Zwiększa Licznik Rozerwania celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozerwania  
Moneta 3: [Koniec Ataku] Jeżeli cel zostanie Przełamany lub zginie, zyskuje w następnej turze 1 Pośpiechu i 1 Wzrost Mocy Cięcia

#### Obrona: Załatwmy to szybko

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |
|          4 | Żądza   | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje w następnej turze 1 Pośpiechu (maks. 3 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje w następnej turze 1 Pośpiechu (maks. 3 razy na turę)

#### Pasywka bojowa: Zanim herbata ostygnie…

*od ulepszenia 2; posiadane 3× Obżar.*

Gdy atakuje atrybutem Słabości lub Wrażliwości (przy odporności powyżej 1), zyskuje przed atakiem Oddech w liczbie Rozerwania celu (maks. 20 na turę)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 3; posiadane 4× Obżar.*

1 Sojusznik z najwyższą Szybkością: gdy atakuje atrybutem Wrażliwości (przy odporności powyżej 1.5), zadaje obrażenia proporcjonalnie do Rozerwania celu  
(Za każde 1 Rozerwanie 1.5%. Maks. 15%)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 4; posiadane 4× Obżar.*

1 Sojusznik z najwyższą Szybkością: gdy atakuje atrybutem Słabości lub Wrażliwości (przy odporności powyżej 1), zadaje obrażenia proporcjonalnie do Rozerwania celu  
(Za każde 1 Rozerwanie 1.5%. Maks. 15%)  
Jeżeli sojusznik, który otrzymał ten efekt, jest Fikserem Stowarzyszenia Seven, zadaje dodatkowe obrażenia  
(Za każde 1 Rozerwanie 0.5%. Maks. 5%)

#### Kwestie

- **Pozyskanie Tożsamości:** Zapraszam. Zamówienia przyjmuję tutaj.
- **Poranne powitanie:** Nie ma pory, by w tym miejscu nie było tłoku, ale najciaśniej jest właśnie teraz. Bez herbaty, która budzi poranek, cały dzień byłby rozkojarzony.
- **Popołudniowe powitanie:** Przerwa na herbatę, by na chwilę ochłonąć, to z punktu widzenia wydajności pracy decyzja najrozsądniejsza. Zamówienia przyjmuję tutaj.
- **Wieczorne powitanie:** Dla członków Stowarzyszenia na nocnej zmianie przyjmujemy zamówienia do późna. Jeśli ma pan wolne, może herbata z odrobiną sherry albo brandy?
- **Rozmowa 1:** Tę kafejkę prowadzą sami ci członkowie Stowarzyszenia Seven, którzy kochają herbatę bardziej niż ktokolwiek. Wszyscy pracują tu ochotniczo, a gdy nie mają dyżuru, wracają do zwykłych zadań Stowarzyszenia. Ach, cały dochód idzie oczywiście na lepsze liście i lepsze dzbanki.
- **Rozmowa 2:** Mleko! …Uprzejmie zalecamy, by w miarę możliwości wlać je do filiżanki przed herbatą.
- **Rozmowa 3:** Lód…? Ach. Przykro mi, ale mrożonej herbaty nie podajemy. …Jeśli nie sprawi to kłopotu, czy mogę poświęcić chwilę na wyjaśnienie, dlaczego czarną herbatę należy pić gorącą?
- **Rozmowa po synchronizacji 1:** Ach. W tej chwili wykonuję inne zadanie. Rozmowy o herbacie z panem zawsze sprawiają mi przyjemność, ale odłóżmy to na chwilę.
- **Rozmowa po synchronizacji 2:** Precyzja w wykonywaniu zadań i talent do parzenia herbaty bez obcych posmaków. Faust uważa pogodzenie tych dwóch rzeczy za priorytet.
- **Bezczynność:** Zbyt długie parzenie liści to jak pozwolić, by wypłynęły obce posmaki. Zalecam tego unikać.
- **Synchronizacja:** Tak, z przyjemnością. Jeśli potrzebne są umiejętności Faust, proszę wzywać o każdej porze. Ach, z wyjątkiem pory herbaty.
- **Wybór do składu:** Zamówienie ekspresowe?
- **Wejście na etap:** Spotkajmy się na miejscu.
- **Wybór w walce:** Zanim herbata wystygnie.
- **Rozpoczęcie ataku:** Czysto.
- **Przełamanie wroga:** …Jak pokruszone liście czarnej herbaty.
- **Przełamanie:** Ach…
- **Pokonanie wroga:** Więcej informacji z tego nie będzie.
- **Własna śmierć:** Ha… Nie ma kto… przejąć… mojej następnej zmiany w kafejce…
- **Udana próba:** Efekt drobiazgowej obserwacji.
- **Nieudana próba:** …Patrzyłam, ale nie obserwowałam.
- **Zwycięstwo:** Zadanie zakończone sukcesem. Ach, mam zaraz zmianę w kafejce. Pozwolę sobie odejść.
- **Zwycięstwo EX CLEAR:** Herbata z mlekiem. Nie mieszać, delikatnie nalać, proszę. Jednak najlepsza jest herbata, którą zaparzy ktoś inny.
- **Porażka:** Nie poszło zgodnie z zamierzeniem… Pewnie przez niedobór herbaty. Zróbmy przerwę na herbatę i spróbujmy ponownie.

### 000 Lobotomy E.G.O:: Żal — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | wydarzenie 9101                                                       |
| HP                        | 82 (+2,82 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                                 |
| Poziom obrony             | poziom +1                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35%                                                             |
| Grzech wyróżniony         | Gniew                                                                 |
| Tagi                      | Centrala Lobotomy Corp., Sprzęt E.G.O, L Corp.                        |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20231026                                                              |

#### Umiejętność 1 (×3): Zaciskający się kaftan

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          4 |         +6 |      1 |           +3 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Drżenia

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika Drżenia

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 3  
[Przegrane Starcie] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Drżenia o 3  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika Drżenia

#### Umiejętność 2 (×2): Metaliczny brzęk

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 4  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 4 Drżenia

*Od ulepszenia 2:* [Początek Walki] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1  
[Przy Użyciu] Zwiększa własny Licznik Drżenia o 4  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik Drżenia o 1  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 5 Drżenia  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Osłabienie Monet Plus

*Od ulepszenia 4:* [Początek Walki] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1  
[Przy Użyciu] Zwiększa własny Licznik Drżenia o 4  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik Drżenia o 1  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 5 Drżenia  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 Osłabienie Monet Plus

#### Umiejętność 3 (×1): Uwolniona przemoc

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Początek Walki] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)  
[Przegrane Starcie] Traci 20 Poczytalności  
Zadaje +3% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 15%)  
[Przy Zabiciu] Zwiększa własny Licznik Drżenia o 2  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)  
Moneta 2: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)  
Moneta 3: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)  
Zmniejsza Licznik Drżenia o 3

*Od ulepszenia 4:* [Początek Walki] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)  
[Przegrane Starcie] Traci 20 Poczytalności  
Zadaje +6% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Zabiciu] Zwiększa własny Licznik Drżenia o 2  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)  
Moneta 2: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)  
Moneta 3: [Przy Trafieniu] Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)  
Zmniejsza Licznik Drżenia o 3

#### Obrona: Narastająca uraza

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |          9 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 3

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Drżenia o 6

#### Pasywka bojowa: Wymuszony żal

*od ulepszenia 2; posiadane 6× Gniew*

- Podczas Starcia: jeżeli cel ma 3+ rodzajów negatywnych efektów, Moc Starcia celu -1  
- Dopóki ta jednostka żyje, wróg dotknięty [Wybuch Drżenia] zyskuje 2 Spadki Poziomu Obrony (maks. 1 raz na turę na wroga)  
- Skażenie Umysłu: jeżeli na koniec tury Poczytalność jest poniżej -25, zyskuje w następnej turze 2 Spętania i 1 Wzrost Mocy Uderzenia

#### Pasywka bojowa: Wymuszony żal

*od ulepszenia 4; posiadane 6× Gniew*

- Podczas Starcia: Moc Starcia celu -1 za każde 3 rodzaje negatywnych efektów (maks. -2 Moc Starcia)  
- Dopóki ta jednostka żyje, wróg dotknięty [Wybuch Drżenia] zyskuje 2 Spadki Poziomu Obrony (maks. 3 razy na turę na wroga)  
- Skażenie Umysłu: jeżeli na koniec tury Poczytalność jest poniżej -25, zyskuje w następnej turze 2 Spętania i 1 Wzrost Mocy Uderzenia

#### Pasywka wsparcia: Praca represyjna

*od ulepszenia 3; posiadane 5× Gniew*

Gdy 1 Sojusznik z najniższą Szybkością prowadzi Starcie, jeżeli jego cel ma 3+ rodzajów negatywnych efektów, Moc Starcia celu -1

#### Kwestie

- **Pozyskanie Tożsamości:** Rozpoczynam pracę z Anomalią w izolatce, T-01-54.
- **Poranne powitanie:** Ach, dzień dobry, Kierowniku. Jeśli przygotuje pan kolejność dzisiejszych prac z Anomaliami, przekażę ją zespołowi.
- **Popołudniowe powitanie:** Personel biurowy chyba zbiera się zgodnie na wspólny posiłek. My, kadra kierownicza Zespołu Kontroli, nie jadamy specjalnie w grupach… Czy pani Malkuth by tego chciała?
- **Wieczorne powitanie:** Dzisiejsze prace ukończone w 95%. Wygląda na to, że osiągniemy planowany PE-BOX. Dziękuję za dzisiejszy trud.
- **Rozmowa 1:** Chodzi o “Porzuconego Mordercę”? Cechą charakterystyczną jest to, że nie preferuje szczególnie żadnej pracy. Ach, pracy Represji wydaje się lepiej unikać.
- **Rozmowa 2:** Jeśli zajmie się nim pracownik, który rozumie pracę z Anomaliami, nie powinno być większych problemów. Jednak zły wynik pracy prowadzi do ucieczki Anomalii… Proszę o tym pamiętać.
- **Rozmowa 3:** Przydzielony E.G.O Suit wydaje się całkiem używalny. Jest słaby na obrażenia WHITE, więc pracownicy o wątłej psychice skarżą się czasem, że czują, jakby ten kaftan ich ściskał…
- **Rozmowa po synchronizacji 1:** E.G.O Gift, który nie wiadomo kiedy się pojawił, jest mniej uciążliwy, niż się spodziewałam.
- **Rozmowa po synchronizacji 2:** Jakie to uczucie, gdy głowa zmienia się w żelazo? Czy za każdym razem, gdy miażdżę wroga tym młotem, czuje się, jakby walono w jego głowę?
- **Bezczynność:** …Znowu odgłos uderzania głową…
- **Synchronizacja:** Faust, szefowa Zespołu Kontroli, kadra kierownicza. Zgodnie z rozkazem Kierownika przystępuję do tłumienia Próby Zielonego Świtu.
- **Wybór do składu:** Gotowa.
- **Wejście na etap:** Przygotowuję się do tłumienia.
- **Wybór w walce:** Potrzebna jest inna praca?
- **Rozpoczęcie ataku:** Potwierdzam zbiegły obiekt.
- **Przełamanie wroga:** Obiekt chyba słabnie.
- **Przełamanie:** Och…
- **Pokonanie wroga:** Zbiegły obiekt zneutralizowany.
- **Własna śmierć:** Praca tłumienia nieudana…
- **Udana próba:** Całkiem niezłe zajęcie jako zadanie poboczne.
- **Nieudana próba:** Nieodpowiednia praca z Anomalią… Trzeba to zapisać w dzienniku.
- **Zwycięstwo:** Na tym możemy zakończyć tłumienie. Wracam do pracy z Anomaliami.
- **Zwycięstwo EX CLEAR:** Stłumiono. Radzę przywyknąć do alarmów. Faust wie, że do 50. dnia zostało jeszcze wiele dni.
- **Porażka:** Zespół Kontroli nie zdołał stłumić. Prośba o wsparcie do kolejnego działu…

### 000 Zabójca Rodu Ostrza — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 3                                                                     |
| HP                        | 76 (+2,5 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Syndykat, Ród Ostrza                                                  |
| Słowa kluczowe            | Oddech, Krwawienie                                                    |
| Data aktualizacji         | 20240222                                                              |

#### Umiejętność 1 (×3): Taniec ostrza w blasku księżyca

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +1 |      3 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Przy 5+ [Oddech] Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

#### Umiejętność 2 (×2): Akupunktura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          4 |         +5 |      2 |           +2 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spętania  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Przy 7+ [Oddech] Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spętania  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

#### Umiejętność 3 (×1): Rozsypane kwiaty czerwonej śliwy

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          5 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Zadaje +3% obrażeń za każdy 1 [Czerwony Kwiat Śliwy] na celu  
[Wygrane Starcie] Zużywa połowę własnego Licznika [Oddech], po czym zyskuje [Oddech] w liczbie zużytego Licznika (maks. 10)  
Moneta 1: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 2: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Zadaje +3% obrażeń za każdy 1 [Czerwony Kwiat Śliwy] na celu  
Moc Monet +1 za każde 7 [Oddech] (maks. 3)  
[Wygrane Starcie] Zużywa połowę własnego Licznika [Oddech], po czym zyskuje [Oddech] w liczbie zużytego Licznika (maks. 10)  
Trafienia krytyczne tą Umiejętnością nie zużywają [Czerwony Kwiat Śliwy]  
Moneta 1: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 1: [Trafienie Krytyczne] Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada 1 Wrażliwość na Cięcie  
Moneta 2: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 2: [Trafienie Krytyczne] Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada 1 Wrażliwość na Cięcie

#### Obrona: Zbicie

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Przygnębienie | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Moc Końcowa +1 za każde 4 [Oddech] (maks. 3)

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 [Oddech] (maks. 5)

#### Pasywka bojowa: Krew tryska jak kwiat śliwy

*od ulepszenia 2; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada 1 [Czerwony Kwiat Śliwy] (maks. 3 razy)

#### Pasywka bojowa: Krew tryska jak kwiat śliwy

*od ulepszenia 4; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada 1 [Czerwony Kwiat Śliwy]. Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada zamiast tego 1 Spadek Poziomu Obrony (maks. 6 razy)

#### Pasywka wsparcia: Sztych pełen tęsknoty

*od ulepszenia 3; posiadane 4× Pycha*

Gdy sojusznik z pierwszą kolejnością przydziału trafi krytycznie Umiejętnością Cięcia, nakłada 1 Spadek Poziomu Obrony (maks. 3 razy na turę na wroga)

#### Kwestie

- **Pozyskanie Tożsamości:** A night before a battle is always so silent. Ah, and the moon has waxed full tonight, too.
- **Poranne powitanie:** Good morning. This is an opportune time for a modest meal and a warm cup of tea. There is no need for urgency.
- **Popołudniowe powitanie:** I plan to postpone my noon training until next time. I... believe that it is best that I review my book of techniques to ensure that I have not left anything behind.
- **Wieczorne powitanie:** The pale moon glimmers white. With no trace of shadows, bright. Now is the time most apt.
- **Rozmowa 1:** I once trained my precision by casting the red plum petals under the starry sky... and rending them before they hit the floor. The sight of scattering red petals was... I daresay that it was quite beautiful. I witness that beauty still, from time to time. The only difference is that the petals are more liquid than solid.
- **Rozmowa 2:** Obsession with the blade is a shared passion among those who are a part of the Lineage. But I believe that I am past the stage of learning via muscle memory. Now, I train with my mind.
- **Rozmowa 3:** Witness the whirling arc of the blade. Does it not resemble art beyond the realms of martial techniques? Let the sky be the paper upon which my blade draws an arc that breaks not... Ah, I seem to have lost myself for a moment.
- **Rozmowa po synchronizacji 1:** After going through so much trouble to advance before our gates under the cover of night... is this all you could muster, Kurokumo Clan? You scatter so helplessly.
- **Rozmowa po synchronizacji 2:** They will not, to their last moments of consciousness, understand that they have become naught but red petals blowing in the wind. Though our tools are much alike, I remain a step above them still.
- **Bezczynność:** You may remain still all day. I shall converse with the moon.
- **Synchronizacja:** This is a good night to engage in a dance of blades. Particularly exquisite are the flowers blossoming from the tip of a moon-dipped blade. Why not go and appreciate the petals?
- **Wybór do składu:** So we march.
- **Wejście na etap:** Let the flowers bloom.
- **Wybór w walce:** Are you enjoying yourself?
- **Rozpoczęcie ataku:** Scoundrels.
- **Przełamanie wroga:** Let it blossom.
- **Przełamanie:** Mmm.
- **Pokonanie wroga:** Like a bed of flowers.
- **Własna śmierć:** So... the red plum blossom... blooms from me all the same...
- **Udana próba:** No cause for it to be amiss.
- **Nieudana próba:** It was fated to be amiss.
- **Zwycięstwo:** I have cast the unsightly flowers from here. Let us see where we will now reside.
- **Zwycięstwo EX CLEAR:** When the flowers wither, a new tree shall take root here. It will grow to be a pillar that will protect our home. I am certain of that.
- **Porażka:** We are... wanderers without destinations. Seeds without soil to take root in... When will our home be found?

### 00 Butler Wuthering Heights — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 4                                                                     |
| HP                        | 76 (+2,7 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −1                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Fikserzy, Wuthering Heights                                           |
| Słowa kluczowe            | Zatonięcie                                                            |
| Data aktualizacji         | 20240404                                                              |

#### Umiejętność 1 (×3): Konfiskata

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada 2 [Zatonięcie]

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 6+ [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

#### Umiejętność 2 (×2): Powitanie intruza

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +5 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Zwiększa Licznik [Zatonięcie] o 2

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Starcia +1  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Starcia +1  
[Przy Użyciu] Jeżeli cel ma 3+ Licznik [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]

#### Umiejętność 3 (×1): Gościnność, forma 4: Pieczęć serca

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +2 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zwiększa Licznik [Zatonięcie] o 3

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ Licznik [Zatonięcie], Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zwiększa Licznik [Zatonięcie] o 3

#### Obrona: Przygotowania do polowania

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Przygnębienie | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 10+ [Zatonięcie], Moc Monet +3

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 10+ [Zatonięcie], Moc Monet +7

#### Pasywka bojowa: Reakcja w stylu Butlera

*od ulepszenia 2; posiadane 4× Przygnębienie*

- Po wygranym Starciu nakłada na cel 1 [Zatonięcie] (3 razy na turę)

#### Pasywka bojowa: Reakcja w stylu Butlera

*od ulepszenia 4; posiadane 4× Przygnębienie*

- Po wygranym Starciu nakłada na cel 1 [Zatonięcie] (3 razy na turę)  
- Jeżeli cel ma [Echa Rezydencji], nakłada zamiast tego 3 [Zatonięcie]

#### Pasywka wsparcia: Trening na tamten dzień

*od ulepszenia 3; posiadane 4× Przygnębienie*

Gdy 1 Sojusznik z najniższą Poczytalnością trafi wroga z 5+ [Zatonięcie], odzyskuje 2 Poczytalności (4 razy na turę)

#### Pasywka wsparcia: Trening na tamten dzień

*od ulepszenia 4; posiadane 4× Przygnębienie*

Gdy 1 Sojusznik z najniższą Poczytalnością trafi wroga z 5+ [Zatonięcie], odzyskuje 3 Poczytalności (4 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Excuse me. Here is a cup of afternoon tea, courtesy of this house. Please, enjoy your time here.
- **Poranne powitanie:** We have prepared a simple spread of custard and a glass of wine for your breakfast. Please relax and enjoy; a cup of black tea will be provided after this meal.
- **Popołudniowe powitanie:** This manor rarely gets any sunlight. Fuel has been added to the wood stove as per Chief Butler Outis' orders. Warm yourself by the flame, if you will.
- **Wieczorne powitanie:** A warm, thick duck-down bedding has been prepared in anticipation of the cold. Please have a restful night. We must depart to join a meeting regarding a hunt.
- **Rozmowa 1:** Chief Butler Outis converses day and night with the Mistress in our stead. Some nights, her communication with the mistress lasts until sunrise.
- **Rozmowa 2:** You may hear some... commotion coming from the basement. The Butlers are training in preparation for the hunt; please do not allow the sounds of clashing metal to worry your mind.
- **Rozmowa 3:** This tea is prepared using leaves delivered to this location by the Devyat' Association, which are then infused directly without being broken. It would be no hyperbole to say that this tea variety represents the utmost excellence of Wuthering Heights that has been passed down through the generations.
- **Rozmowa po synchronizacji 1:** Ah, has the noise disturbed you? Our sincere apologies. An uninvited guest had appeared on the premises... and it took the Butlers quite the effort to persuade them to leave the premises. Please, do understand.
- **Rozmowa po synchronizacji 2:** Naturally, any and all damages or stains incurred in response to the uninvited guests will be taken care of by the excellent cleaning-expert Butlers of this manor. There is no need for the Master to worry; it will all be returned to as it was before.
- **Bezczynność:** ... If my presence disturbs your deliberation, then the room will be vacated for your sole use.
- **Synchronizacja:** ... Come this way, dear guests. For any and all uninvited guests, though we sincerely apologize for this impudence, we must ask you to immediately vacate the premises.
- **Wybór do składu:** Always ready to be summoned.
- **Wejście na etap:** Faust will receive the guests.
- **Wybór w walce:** Is something not to your liking?
- **Rozpoczęcie ataku:** ... This way, please.
- **Przełamanie wroga:** How ill-mannered.
- **Przełamanie:** Hup...
- **Pokonanie wroga:** Please vacate the premises. Immediately.
- **Własna śmierć:** My deepest apologies, Lady Outis, Mistress. I have failed to complete my... duties...
- **Udana próba:** Effortless.
- **Nieudana próba:** These deficiencies were unexpected...
- **Zwycięstwo:** The uninvited guests have been properly taken care of. A few possible points of failure for the hunt have been identified. They will be addressed.
- **Zwycięstwo EX CLEAR:** A perfect response. Let this success inspire us to lead the Chief Butler's hunt to victory.
- **Porażka:** My most sincere apologies; our response was far from acceptable. ... I shall try my utmost to not disappoint you.

### 000 Szef Biura MultiCrack — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 4                                                                     |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −1                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Przygnębienie                                                         |
| Tagi                      | Fikserzy, Mechaniczny Amalgamat, Biuro MultiCrack                     |
| Słowa kluczowe            | Ładunek                                                               |
| Data aktualizacji         | 20240808                                                              |

#### Umiejętność 1 (×3): Uruchomienie 40Y-3

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zużywa 5 Licznika [Ładunek], aby zyskać Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2

*Od ulepszenia 2:* [Przy Użyciu] Zużywa 5 Licznika [Ładunek], aby zyskać Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 3

*Od ulepszenia 4:* [Przy Użyciu] Zużywa 5 Licznika [Ładunek], aby zyskać Moc Monet +2  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 3

#### Umiejętność 2 (×2): Przepływ zwrotny ładunku

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      3 |           +4 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli Licznik [Ładunek] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładunek])% Maks. HP, aby zwiększyć Licznik [Ładunek] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładunek], aby zyskać Moc Monet +1  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładunek] i zadaje +([Ładunek])% obrażeń za każdy 1 [Ładunek] zużyty tą Umiejętnością (maks. 60%)

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli Licznik [Ładunek] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładunek])% Maks. HP, aby zwiększyć Licznik [Ładunek] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładunek], aby zyskać Moc Monet +1  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładunek] i zadaje obrażenia +([Ładunek] + 3)% za każdy 1 [Ładunek] zużyty tą Umiejętnością (maks. 120%)

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli Licznik [Ładunek] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładunek])% Maks. HP, aby zwiększyć Licznik [Ładunek] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładunek], aby zyskać Moc Monet +2  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładunek] i zadaje obrażenia +([Ładunek] + 4)% za każdy 1 [Ładunek] zużyty tą Umiejętnością (maks. 180%)

#### Umiejętność 3 (×1): Ładowanie 40Y-3

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Przy 2+ [Ładunek] Moc Monet +2  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o ([Ładunek] + 4) (maks. 7)  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o ([Ładunek] + 4) (maks. 7)  
Moneta 4: Przy 3+ [Ładunek] zadaje +4% obrażeń za każdy 1 [Ładunek] (maks. 20%)

*Od ulepszenia 4:* Moc Monet +1 za każdy 1 [Ładunek] (maks. 4)  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o ([Ładunek] + 5) (maks. 8)  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o ([Ładunek] + 5) (maks. 8)  
Moneta 4: Przy 3+ [Ładunek] zadaje +8% obrażeń za każdy 1 [Ładunek] (maks. 40%)  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 1 Wrażliwość na Zazdrość  
- Przy 2+ [Ładunek] nakłada dodatkowo 1 Wrażliwość na Zazdrość

#### Obrona: Ładowanie

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Zazdrość | obrona: blok |         12 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Ładunek] o 2 (2 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik [Ładunek] o 4 (2 razy na turę)

#### Pasywka bojowa: Rozbiór prądem

*od ulepszenia 2; posiadane 3× Zazdrość*

Za każde łączne zużycie 10 własnego Licznika [Ładunek] podczas walki zyskuje 1 [Ładunek]  
Przy 2+ [Ładunek] zadaje +([Ładunek] x 3)% obrażeń (maks. 15%)  
  
Przy zabiciu wroga ta jednostka i 1 Sojusznik z najniższym Licznikiem [Ładunek] zyskują Licznik [Ładunek] równy [Ładunek] (maks. 3; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładunek])

#### Pasywka bojowa: Rozbiór prądem

*od ulepszenia 4; posiadane 3× Zazdrość*

Za każde łączne zużycie 10 własnego Licznika [Ładunek] podczas walki zyskuje 1 [Ładunek]  
Przy 2+ [Ładunek] zadaje +([Ładunek] x 3)% obrażeń (maks. 15%)  
- Jeżeli cel ma poniżej 50% HP, zadaje dodatkowo +([Ładunek] x 5)% obrażeń (maks. 25%)  
  
Przy zabiciu wroga ta jednostka i 2 Sojuszników z najniższym Licznikiem [Ładunek] zyskują Licznik [Ładunek] równy (2 + [Ładunek]) (maks. 5; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładunek])

#### Pasywka wsparcia: Pomocniczy prąd rozbiórkowy

*od ulepszenia 3; posiadane 5× Zazdrość*

Gdy 1 Sojusznik z najniższym Licznikiem [Ładunek] zabije wroga, zyskuje 2 Licznika [Ładunek] (1 raz na turę; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładunek])

#### Pasywka wsparcia: Pomocniczy prąd rozbiórkowy

*od ulepszenia 4; posiadane 5× Zazdrość*

Gdy 1 Sojusznik z najniższym Licznikiem [Ładunek] zabije wroga, zyskuje 3 Licznika [Ładunek] (1 raz na turę; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładunek])

#### Kwestie

- **Pozyskanie Tożsamości:** While there are numerous deficiencies and points of failure to this plan, Faust will hone it into utter, unfailing perfection.
- **Poranne powitanie:** An arm can always be spared for a cup of coffee in the morning. There are three more arms to utilize, after all.
- **Popołudniowe powitanie:** Please remember to submit the receipts after using a corporate credit card. This Office may no longer provide a lunch budget should the employees continuously fail to submit their receipts.
- **Wieczorne powitanie:** The prosthetic body does not feel muscular pain, even if it were to be put to work from sunrise to sunset. ... However, a regular maintenance may be needed to prevent creaking.
- **Rozmowa 1:** If you would ever consider replacing more parts of your body than your head with prostheses, a good recommendation would be the Tres Association certified G10 model prosthetic legs. A high-performance ambulatory apparatus is very useful for making oneself scarce from high-risk situations.
- **Rozmowa 2:** The WARP train round trip ticket has been purchased via private funds, with Faust reserving a first class seat. I do not yet know why the first class ticket has been purchased instead of the economy class ticket; however, Faust must know of the reason.
- **Rozmowa 3:** A whole-body prosthetic has been considered, yes. ... However, the upgrade budget for higher-quality prosthetics and the related risks were too significant to be followed through. Faust believed it would be more efficient to slowly upgrade this body toward an increasingly stronger partial prosthetic.
- **Rozmowa po synchronizacji 1:** A greatsword of this size can be wielded by any individual as long as they possess sufficient budget, enough time to acclimatize, and the work of a trusted workshop. Of course, it is up to each individual as to what kind of combat style they wish to employ.
- **Rozmowa po synchronizacji 2:** Prosthetic bodies are rarely installed with pain receptors. Therefore, Fixers such as ourselves who utilize prosthetic bodies do not fear pain or injury. ... It is much more expensive to fix a prosthetic than it is to heal flesh, however.
- **Bezczynność:** To summon someone and not address them is a highly inefficient action.
- **Synchronizacja:** The contract target has been taken care of. The meticulous preparation for this contract expedition has certainly borne fruit.
- **Wybór do składu:** All preparations have been made. Let us depart.
- **Wejście na etap:** Model 40Y-3 fully charged. Ready for deployment.
- **Wybór w walce:** Have you forgotten the plan?
- **Rozpoczęcie ataku:** Attack range confirmed.
- **Przełamanie wroga:** Efficiently...
- **Przełamanie:** Eee…
- **Pokonanie wroga:** ... dispatched.
- **Własna śmierć:** I have... insurance...
- **Udana próba:** As per Faust's calculations.
- **Nieudana próba:** There was an error.
- **Zwycięstwo:** A predictable victory, guided by Faust's knowledge.
- **Zwycięstwo EX CLEAR:** This contract was completed far ahead of schedule. A majority of credit would go to Faust and my expertise, but your effort was at an acceptable level as well.
- **Porażka:** This expedition was a failure. Expeditious retreat and prosthetic replacement are necessary before we prepare for the expedition once again.

### 000 LCE E.G.O:: Gwiazda Płomiennego Kwiatu — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 5                                                                     |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −1                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 50% / 20%                                                             |
| Grzech wyróżniony         | Gniew                                                                 |
| Tagi                      | Sprzęt E.G.O, Limbus Company, LCE                                     |
| Słowa kluczowe            | Oparzenie                                                             |
| Data aktualizacji         | 20250123                                                              |

#### Umiejętność 1 (×3): Zapłon

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Przy 10+ [Oparzenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Oparzenie] i zwiększa własny Licznik [Oparzenie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oparzenie]

*Od ulepszenia 2:* [Przy Użyciu] Przy 10+ [Oparzenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Oparzenie] i zwiększa własny Licznik [Oparzenie] o 1  
[Przy Użyciu] Przy 10+ ([Oparzenie] własnej + [Oparzenie] celu) Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Przy 10+ [Oparzenie] nakłada dodatkowo 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oparzenie]

*Od ulepszenia 4:* [Przy Użyciu] Przy 10+ [Oparzenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Oparzenie] i zwiększa własny Licznik [Oparzenie] o 1  
[Przy Użyciu] Moc Monet +1 za każde 10 ([Oparzenie] własnej + [Oparzenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Przy 10+ [Oparzenie] nakłada dodatkowo 3 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oparzenie]

#### Umiejętność 2 (×2): E.G.O: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Pycha  | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Przy 10+ [Oparzenie] zadaje +10% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Oparzenie] o 4  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 2 [Oparzenie]

*Od ulepszenia 2:* Zadaje +10% obrażeń za każde 10 [Oparzenie] (maks. 20%)  
[Przy Użyciu] Zwiększa własny Licznik [Oparzenie] o 4  
[Przy Użyciu] Przy 4+ ([Oparzenie] własnej + [Oparzenie] celu) Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 3 [Oparzenie]

*Od ulepszenia 4:* Zadaje +10% obrażeń za każde 10 [Oparzenie] (maks. 20%)  
[Przy Użyciu] Zwiększa własny Licznik [Oparzenie] o 4  
[Przy Użyciu] Moc Monet +1 za każde 4 ([Oparzenie] własnej + [Oparzenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 3 [Oparzenie]  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 15+ [Oparzenie], zwiększa Licznik [Oparzenie] celu o 2

#### Umiejętność 3 (×1): Wiedziona ku płomieniom

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Początek Walki] Zyskuje 7 [Oparzenie] i zwiększa własny Licznik [Oparzenie] o 1  
[Przed Użyciem] Przy 30+ [Oparzenie] zamiast tego uruchamia „Pełne zestrojenie z G.P.K. [Degradująca Korozja]”  
Zadaje +7.5% obrażeń za każde 5 [Oparzenie] (maks. 30%)  
[Przy Użyciu] Przy 10+ ([Oparzenie] własnej + [Oparzenie] celu) Moc Bazowa +1  
[Przy Użyciu] Jeżeli brakuje tej jednostce 30%+ HP, Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]

*Od ulepszenia 4:* [Początek Walki] Zyskuje 7 [Oparzenie] i zwiększa własny Licznik [Oparzenie] o 1  
[Przed Użyciem] Przy 30+ [Oparzenie] zamiast tego uruchamia „Pełne zestrojenie z G.P.K. [Degradująca Korozja]”  
Zadaje +12.5% obrażeń za każde 5 [Oparzenie] (maks. 50%)  
[Przy Użyciu] Moc Bazowa +1 za każde 10 ([Oparzenie] własnej + [Oparzenie] celu) (maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]

#### Umiejętność 4 (×0): Pełne zestrojenie z G.P.K. [Degradująca Korozja]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 1:* Ta jednostka umiera po zakończeniu ataku tą Umiejętnością.  
- Jeżeli podczas używania tej Umiejętności HP spadnie do 1, pozostaje na poziomie 1 do końca działania Umiejętności.  
[Przy Użyciu] Zadaje +7.5% obrażeń za każde 5 [Oparzenie] (maks. 30%)  
[Przy Użyciu] Przy 10+ ([Oparzenie] własnej + [Oparzenie] celu) Moc Bazowa +1  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)  
[Przed Atakiem] Waga ataku +1 za każde 20% brakującego HP tej jednostki (maks. 2)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zadaje +10% obrażeń za każde 20% brakującego HP tej jednostki (maks. 30%)

*Od ulepszenia 4:* Ta jednostka umiera po zakończeniu ataku tą Umiejętnością.  
- Jeżeli podczas używania tej Umiejętności HP spadnie do 1, pozostaje na poziomie 1 do końca działania Umiejętności.  
[Przy Użyciu] Zadaje +12.5% obrażeń za każde 5 [Oparzenie] (maks. 50%)  
[Przy Użyciu] Moc Bazowa +1 za każde 10 ([Oparzenie] własnej + [Oparzenie] celu) (maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 3)  
[Przed Atakiem] Waga ataku +1 za każde 20% brakującego HP tej jednostki (maks. 4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zadaje +10% obrażeń za każde 20% brakującego HP tej jednostki (maks. 30%)

#### Obrona: Podniosę zestrojenie z G.P.K. i zrezonuję.

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           −2 |    1 |
|          4 | Gniew   | obrona: unik |          4 |        +10 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Traci 5 [Oparzenie] (1 raz na turę)  
[Udany Unik] Traci 5 [Oparzenie] (1 raz na turę)

*Od ulepszenia 4:* [Przy Użyciu] Przy 10+ [Oparzenie] Moc Monet +3  
[Przy Użyciu] Traci 5 [Oparzenie] (1 raz na turę)  
[Udany Unik] Traci 5 [Oparzenie] (1 raz na turę)

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 1*

Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Oparzenie].

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 2*

Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Oparzenie].

#### Pasywka bojowa: Ćma lgnąca do ognia

*od ulepszenia 2; posiadane 3× Gniew*

Na początku walki, jeżeli brakuje tej jednostce 80%+ HP i [Oparzenie] jest poniżej 30, zyskuje [Oparzenie] do 30. (1 raz na spotkanie)  
  
Na koniec tury zyskuje w następnej turze 1 [Wzrost Poziomu Ataku] za każde 6 [Oparzenie] (maks. 5)  
  
Po śmierci uruchamia następujące efekty:  
- Nakłada 2 [Oparzenie] na wszystkich wrogów i dzieli własne [Oparzenie] między nich (maks. 3 na wroga)  
- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie  
  
Jeżeli ta jednostka umarła wskutek efektu Umiejętności „Pełne zestrojenie z G.P.K. [Degradująca Korozja]”, efekt jest wzmocniony:  
- Nakłada 3 [Oparzenie] na wszystkich wrogów i dzieli własne [Oparzenie] między nich (maks. 5 na wroga)  
- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie  
- Jeżeli ta jednostka miała 30+ [Oparzenie], nakłada 3 [Wzrost Poziomu Ataku] na 1 Sojusznika wchodzącego z rezerwy

#### Pasywka wsparcia: Resztki żaru

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 Sojusznik z najniższą Poczytalnością nakłada [Oparzenie] efektem trafienia Umiejętności podstawowej, nakłada dodatkowo 2 [Oparzenie] (maks. 3 razy)  
- Jeżeli atakowany cel ma 30+ [Oparzenie], zamiast tego zwiększa Licznik [Oparzenie] o 1 (maks. 3 razy)

#### Kwestie

- **Pozyskanie Tożsamości:** Subject's engagement threat level: moderately high. However, considering its self-destructive nature under specific circumstances... Ardor Blossom Moth final designation: WAW-5.
- **Poranne powitanie:** The following tasks must be completed this morning: Distortion progression rate check, Peccatula population inspection, and Abnormality containment work. There is much to be done today.
- **Popołudniowe powitanie:** The After Team of the Clearance department has captured a new Abnormality, which is currently en route to this facility. It may be best that we replace today's allotted lunchtime with... research time for the new Abnormality.
- **Wieczorne powitanie:** Yi Sang. Your passion is admirable, but delayed bedtime may adversely affect the efficacy of your research contributions. LCE promotes the timely departure of its employees— ... Well, I don't suppose mere words will make him budge. J-just a moment, I implore you to leave the lights on for now. There is still much—
- **Rozmowa 1:** Mm. If merit were to be the sole criterion by which one's aptitude for the LCE Chief researcher position may be measured, then that role would have rightly gone to Faust. Yet... that is simply not my place to be as I am now.
- **Rozmowa 2:** Unless one is a genius of Faust's caliber, one mustn't approach Distortions and Abnormalities equipped with only basic statistics and theories. The other ingredients include intuition to be able to identify and read the trends, passion for the academics, and... some luck.
- **Rozmowa 3:** LCE extracts Enkephalin in PE-Box forms and even employs a former L Corp. branch researcher... It would be no hyperbole to say that LCE has, in every way that matters, succeeded Lobotomy Corporation. Though we are still quite busy playing catch-up, we will one day surpass them.
- **Rozmowa po synchronizacji 1:** Given that wings were not originally a part of the human set of limbs, the very first attempts at flight with this E.G.O gear resulted in several... trials and errors. Using this experience as a lesson, perhaps it would be wise to raise the ceilings of the experiment sector somewhat.
- **Rozmowa po synchronizacji 2:** Most researchers here at the LCE were enticed by the promise of new knowledge—like moths drawn to a flicker of flame. So was Faust. Perhaps that explains the assignment of this E.G.O.
- **Bezczynność:** ... If you have completed your observation, it is recommended that you turn off the device.
- **Synchronizacja:** Those enticed by the lapping flames will be incinerated without a trace.
- **Wybór do składu:** What kind of experiment is it, this time?
- **Wejście na etap:** Subject type identified.
- **Wybór w walce:** Keep your distance. This flame spreads far.
- **Rozpoczęcie ataku:** Proceeding with subject repression.
- **Przełamanie wroga:** Structural integrity collapse confirmed.
- **Przełamanie:** Hngh...
- **Pokonanie wroga:** Subject incinerated.
- **Własna śmierć:** This experiment... will be a failure...
- **Udana próba:** Experiment success. As expected.
- **Nieudana próba:** ... New variable identified. The hypothesis will have to be updated.
- **Zwycięstwo:** Experiment complete. No progress from the preceding research data. Not a failure, but this can hardly be deemed a success.
- **Zwycięstwo EX CLEAR:** E.G.O Synchronization rate normal. Subject behavior pattern extraction complete. Progressing to the next research seems viable at this level of success.
- **Porażka:** ... E.G.O:Ardor Blossom Star damage level at 70%. Experiment continuation is infeasible. ... Further preparation seems necessary before the continuation of this experiment.

### 000 Wataha Heishou - Przodownik Gałęzi Mao — Faust

| Parametr                  | Wartość bazowa                                                                 |
| ------------------------- | ------------------------------------------------------------------------------ |
| Rzadkość                  | 000                                                                            |
| Sezon                     | 6                                                                              |
| HP                        | 76 (+3,19 za poziom)                                                           |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 4–7 / 4–7                                                          |
| Poziom obrony             | poziom +3                                                                      |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza)          |
| Progi Przełamania (HP)    | 50%                                                                            |
| Grzech wyróżniony         | Obżar.                                                                         |
| Tagi                      | Wataha Heishou, Przodownik Watahy Heishou, Wataha Heishou - Gałąź Mao, H Corp. |
| Słowa kluczowe            | Rozerwanie                                                                     |
| Data aktualizacji         | 20250522                                                                       |

#### Umiejętność 1 (×3): Błyskawiczny krok

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 6+ [Rozerwanie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa od celu o 3 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

#### Umiejętność 2 (×2): Utoruję drogę, mój panie.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +6 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +30% obrażeń

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Zyskuje w następnej turze 2 [Pośpiech] (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +30% obrażeń

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x własne [Ostrze Gwiazdy Dociekań Niebios])% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 3 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Zyskuje w następnej turze 2 [Pośpiech] (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +50% obrażeń

#### Umiejętność 3 (×1): Bez śladu dla oczu i uszu.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +3 |      3 |           +3 |    1 |
|          4 | Obżar. | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 2 lub więcej, Moc Monet +1  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Dociekań Niebios] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Zyskuje Moc Monet zależnie od przewagi Szybkości (Moc Monet +1 za każde 2 różnicy Szybkości; maks. 2)  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Dociekań Niebios] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]

#### Umiejętność 4 (×0): Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżar. | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 2 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Przy 10+ Szybkości zyskuje 20 [Oddech]; jeżeli Licznik [Oddech] jest poniżej 4, zyskuje Licznik [Oddech] do maks. 4  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 2  
[Koniec Ataku] Zużywa 10 [Ostrze Gwiazdy Dociekań Niebios]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Zyskuje Moc Monet zależnie od przewagi Szybkości (Moc Monet +1 za każde 2 różnicy Szybkości; maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 10 [Rozerwanie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Szybkości zyskuje 20 [Oddech]; jeżeli Licznik [Oddech] jest poniżej 4, zyskuje Licznik [Oddech] do maks. 4  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozerwanie] o 2  
[Koniec Ataku] Zużywa 10 [Ostrze Gwiazdy Dociekań Niebios]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]

#### Obrona: Wedle rozkazu.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Ataku za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

*Od ulepszenia 4:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Ataku za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Przy Użyciu] Zyskuje Moc Bazową zależnie od przewagi Szybkości (Moc Bazowa +1 za każde 2 różnicy Szybkości; maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

#### Obrona: Błyskawiczna osłona

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: blok |          4 |         +8 |      1 |           +2 |    1 |
|          4 | Obżar. | obrona: blok |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Dociekań Niebios] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia  
[Przy Użyciu] Zyskuje 2 [Ochrona] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Dociekań Niebios] zamiast tego uruchamia „Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur”  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia  
[Przy Użyciu] Zyskuje 2 [Ochrona] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: 1021207

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | obrona: kontra |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżar. | obrona: kontra |          5 |         +4 |      3 |           +4 |    1 |

#### Pasywka bojowa: Gwiazda Dociekań Niebios

*od ulepszenia 1*

Gdy Licznik [Obrzęd Śmierci 【Szczelina】] spadnie do 0 i efekt wygaśnie, zyskuje [Znak Rozkładu]

#### Pasywka bojowa: 1021202

*od ulepszenia 1*



#### Pasywka bojowa: Gwiazda Dociekań Niebios

*od ulepszenia 2*

Gdy Licznik [Obrzęd Śmierci 【Szczelina】] spadnie do 0 i efekt wygaśnie, zyskuje [Znak Rozkładu]

#### Pasywka bojowa: Mutacja Heishou [Mao] / Przodownik Gałęzi Mao

*od ulepszenia 2; posiadane 5× Obżar.*

Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +2% obrażeń za każde 1 różnicy Szybkości (maks. 10%)  
  
Za każdym razem, gdy sojusznik uruchomi Obrzęd Śmierci podczas walki, zyskuje 1 [Ostrze Gwiazdy Dociekań Niebios] (maks. 5 razy na turę)  
- Jeżeli ta jednostka go uruchomiła, zyskuje dodatkowo 1 [Ostrze Gwiazdy Dociekań Niebios]  
Przy uruchomieniu efektu [Obrona Wsparcia] zyskuje 5 [Ostrze Gwiazdy Dociekań Niebios]

#### Pasywka bojowa: 1021202

*od ulepszenia 2*



#### Pasywka wsparcia: Błyskawiczne ostrze

*od ulepszenia 3; rezonans 4× Obżar.*

Gdy sojusznik z najwyższą Szybkością zadaje obrażenia [Rozerwanie], zyskuje w następnej turze 1 [Wzrost Poziomu Ataku] (maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** That answer will suffice, my lord.
- **Poranne powitanie:** The outcome of the night's assignment can be reviewed here. All has been done as willed.
- **Popołudniowe powitanie:** Though there is no immediate path toward learning all of my lord's teachings, I will attempt to acquire them in full while the sun shines. It is Faust's expertise.
- **Wieczorne powitanie:** My purpose is to fade with the night's glint of the moon. Yet, should I be summoned, I shall stand by my lord as the moon shelters behind the clouds.
- **Rozmowa 1:** What use is there to learning, to questioning...? A conundrum that had once harrowed my mind. Were it not for my lord... I would have been a mere ordinary human, not Faust.
- **Rozmowa 2:** A Heishou may be but a tool... but Faust is different. As a beast of the Heishou - Mao Branch... as a Pinky... I am, with my name restored, a loyal blade and a devoted disciple of my lord.
- **Rozmowa 3:** Accessing the Gesellschaft is... necessary, but I do so with reluctance. They attempt again and again to instruct and enlighten me, but gaining an understanding of my lord's teachings already consumes a majority of my days. ... Yet, one must face their disinclinations for the pursuit of learning.
- **Rozmowa po synchronizacji 1:** Cloudsplitting Manifestation(雲解顯現). Beasts of the Mao must follow in my wake, for my lord has bestowed me the leash.
- **Rozmowa po synchronizacji 2:** My lord has impressed upon us many times that the righteous do not make weapons of their might. Yet... even I, a brute whose blade swings before her lips speak, persevere toward righteousness... perhaps that is a road, a way(道) for one to walk down.
- **Bezczynność:** I must be one of the great humans as well, as I have no resentment or covetousness in me. ... My lord, do not laugh.
- **Synchronizacja:** Your will is understood; that vision of righteousness shall swiftly be realized.
- **Wybór do składu:** To restore the righteousness that was lost.
- **Wejście na etap:** Adept Heishou, into the fray.
- **Wybór w walce:** Command without hesitation.
- **Rozpoczęcie ataku:** Futility inheres in impossibility(不可違也). I will not be restrained.
- **Przełamanie wroga:** Futile.
- **Przełamanie:** ... Indeed.
- **Pokonanie wroga:** Find your enlightenment, now.
- **Własna śmierć:** ... Please straighten my bamboo hat. Yes. That is... enough...
- **Udana próba:** There are times when a blade has the makings of a solution.
- **Nieudana próba:** Failed to read the situation at hand.
- **Zwycięstwo:** Perpetual flawlessness is an impossibility. Yet, perseverance in that infinite approach to perfection makes this a non-issue.
- **Zwycięstwo EX CLEAR:** Today was a day of no shame, for I have made my contributions to bringing about righteousness. I shall face tomorrow with pride.
- **Porażka:** ... The rising sun brings me shame. ... My display of incompetence today was no different from my years as an ordinary human.

### 000 Wschodnia Sekcja 3 Stowarzyszenia Shi — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 0                                                                     |
| HP                        | 60 (+2,82 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −1                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 50% / 20%                                                       |
| Grzech wyróżniony         | Gniew                                                                 |
| Tagi                      | Fikserzy, Stowarzyszenie Shi                                          |
| Słowa kluczowe            | Krwawienie, Oddech                                                    |
| Data aktualizacji         | 20251009                                                              |

#### Umiejętność 1 (×3): Rozcięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 1 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* [Przy Użyciu] Przy 4+ (suma własnej [Oddech] i [Krwawienie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Przy 4+ (suma własnej [Oddech] i [Krwawienie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Umiejętność 2 (×2): Zajęcie pozycji

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 2:* [Przy Użyciu] Moc Starcia +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Moc Starcia +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 4)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zadaje +11% obrażeń za każdy 1 zużyty [Strzała - Shi] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Umiejętność 3 (×1): Lśniący łuk

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          4 |         +2 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Moc Monet +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 1: [Trafienie Krytyczne] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] Zwiększa Licznik [Krwawienie] celu o 1  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 4: [Trafienie Krytyczne] Nakłada w następnej turze 1 [Spadek Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* [Przy Użyciu] Moc Monet +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zadaje +11% obrażeń za każdy 1 zużyty [Strzała - Shi] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 1: [Trafienie Krytyczne] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Trafienie Krytyczne] Zwiększa Licznik [Krwawienie] celu o 1  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 4: [Trafienie Krytyczne] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)

#### Umiejętność 4 (×0): Lśnienie łuku

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* [Niestarciowy]  
Zewnętrzne efekty nie mogą ponownie uruchomić tej Umiejętności  
Zadaje +24% obrażeń za każdy 1 [Namierzenie Celu] (maks. 72%)  
Zadaje +24% obrażeń przy trafieniu krytycznym za każdy 1 [Namierzenie Celu] (maks. 72%)  
- Przy 4 [Namierzenie Celu] zamiast dwóch powyższych efektów zadaje +444% obrażeń przy trafieniu krytycznym  
[Przy Użyciu] Przy 4+ [Oddech] Moc Bazowa +2  
[Przy Użyciu] Moc Monet +2 za każdy 1 [Namierzenie Celu] (maks. 4)  
[Przy Użyciu] Zyskuje 5 [Oddech] za każdy 1 [Namierzenie Celu]  
[Koniec Ataku] Traci ([Namierzenie Celu] x 5) [Oddech]  
[Koniec Ataku] Usuwa [Postawa Snajperska] i [Namierzenie Celu]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Wbita Strzała]; przy pomyślnym nałożeniu traci 1 [Strzała - Shi]  
Moneta 1: [Przy Zabiciu] Zyskuje w następnej turze 1 [Kres Życia]

*Od ulepszenia 4:* [Niestarciowy]  
Zewnętrzne efekty nie mogą ponownie uruchomić tej Umiejętności  
Zadaje +48% obrażeń za każdy 1 [Namierzenie Celu] (maks. 144%)  
Zadaje +48% obrażeń przy trafieniu krytycznym za każdy 1 [Namierzenie Celu] (maks. 144%)  
- Przy 4 [Namierzenie Celu] zamiast dwóch powyższych efektów zadaje +444% obrażeń przy trafieniu krytycznym  
[Przy Użyciu] Moc Bazowa +2 za każde 4 [Oddech] (maks. 10)  
[Przy Użyciu] Moc Monet +4 za każdy 1 [Namierzenie Celu] (maks. 10)  
[Przy Użyciu] Zyskuje 5 [Oddech] za każdy 1 [Namierzenie Celu]  
[Koniec Ataku] Traci (([Namierzenie Celu] - 1) x 5) [Oddech]  
[Koniec Ataku] Usuwa [Postawa Snajperska] i [Namierzenie Celu]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Wbita Strzała]; przy pomyślnym nałożeniu traci 1 [Strzała - Shi]  
Moneta 1: [Przy Zabiciu] Zyskuje w następnej turze 1 [Kres Życia]  
Moneta 1: [Zabójstwo Krytyczne Wroga] Zwiększa własny Licznik [Oddech] o 4

#### Obrona: Rozłożenie łukoostrza

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |
|          3 | Żądza   | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |

*Od ulepszenia 3:* Jeżeli ta jednostka nie ma [Strzała - Shi], zamiast tego uruchamia „Unik”  
  
[Początek Walki] Jeżeli ma zostać użyty „Błysk Łuku”, zamiast tego używa „Uniku”  
[Początek Walki] Jeżeli ta jednostka ma [Postawa Snajperska], zyskuje Tarczę równą (36 / stos [Namierzenie Celu]) na tę turę (1 raz na turę)  
  
[Koniec Tury] Jeżeli ta jednostka ma [Postawa Snajperska] i nie użyła w tej turze Umiejętności ataku, zyskuje w następnej turze 1 [Namierzenie Celu] (1 raz na turę)  
[Koniec Tury] Jeżeli ta jednostka nie ma [Postawa Snajperska] i ma 1+ [Strzała - Shi], zyskuje w następnej turze po 1 [Postawa Snajperska] i [Namierzenie Celu] (1 raz na turę)

*Od ulepszenia 4:* Jeżeli ta jednostka nie ma [Strzała - Shi], zamiast tego uruchamia „Unik”  
  
[Początek Walki] Jeżeli ma zostać użyty „Błysk Łuku”, zamiast tego używa „Uniku”  
[Początek Walki] Jeżeli ta jednostka ma [Postawa Snajperska], zyskuje Tarczę równą (60 / stos [Namierzenie Celu]) na tę turę (1 raz na turę)  
  
[Koniec Tury] Jeżeli ta jednostka ma [Postawa Snajperska] i nie użyła w tej turze Umiejętności ataku, zyskuje w następnej turze 1 [Namierzenie Celu] (1 raz na turę)  
[Koniec Tury] Jeżeli ta jednostka nie ma [Postawa Snajperska] i ma 1+ [Strzała - Shi], zyskuje w następnej turze po 1 [Postawa Snajperska] i [Namierzenie Celu] (1 raz na turę)

#### Obrona: Unik

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: unik |          4 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Udany Unik] Zwiększa własny Licznik [Oddech] o 1 (2 razy na turę)

*Od ulepszenia 4:* [Udany Unik] Zwiększa własny Licznik [Oddech] o 1 (3 razy na turę)

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 2; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (2 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia]

#### Pasywka bojowa: Strzał snajperski - łuk

*od ulepszenia 3*

Jeżeli ta jednostka jest w stanie [Postawa Snajperska], zamienia skrajnie lewą podstawową Umiejętność ataku na „Błysk Łuku” i używa jej na początku walki.  
- Jeżeli przy uruchomieniu tego efektu [Namierzenie Celu] osiąga maksimum, a Umiejętność 3 nie ma ani w Panelu Sterowania, ani w rezerwowym slocie Umiejętności,  
umiejętność obrony w skrajnie lewym slocie jest traktowana jako Umiejętność 3 i zamieniana na „Błysk Łuku”  
  
Zależnie od użytej podstawowej Umiejętności ataku stosuje poniższe efekty (atrybut Grzechu pochodzi z użytej Umiejętności)  
- Umiejętność 1: Moc Bazowa +1, obrażenia +11%  
- Umiejętność 2: Moc Bazowa +1, Moc Monet +1, obrażenia +22%  
- Umiejętność 3: Moc Bazowa +4, Moc Monet +4, obrażenia +44%  
  
※ Jeżeli na początku walki wyposażono Umiejętność E.G.O, [Postawa Snajperska] zostaje zdjęty, a „Błysk Łuku” nie jest używany.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 3; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (2 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia]

#### Pasywka bojowa: Strzał snajperski - łuk

*od ulepszenia 4*

Jeżeli ta jednostka jest w stanie [Postawa Snajperska], zamienia skrajnie lewą podstawową Umiejętność ataku na „Błysk Łuku” i używa jej na początku walki.  
- Jeżeli przy uruchomieniu tego efektu [Namierzenie Celu] osiąga maksimum, a Umiejętność 3 nie ma ani w Panelu Sterowania, ani w rezerwowym slocie Umiejętności,  
umiejętność obrony w skrajnie lewym slocie jest traktowana jako Umiejętność 3 i zamieniana na „Błysk Łuku”  
  
Zależnie od użytej podstawowej Umiejętności ataku stosuje poniższe efekty (atrybut Grzechu pochodzi z użytej Umiejętności)  
- Umiejętność 1: Moc Bazowa +1, obrażenia +11%  
- Umiejętność 2: Moc Bazowa +1, Moc Monet +1, obrażenia +22%  
- Umiejętność 3: Moc Bazowa +4, Moc Monet +4, obrażenia +44%  
  
※ Jeżeli na początku walki wyposażono Umiejętność E.G.O, [Postawa Snajperska] zostaje zdjęty, a „Błysk Łuku” nie jest używany.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 4; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (3 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 2 [Wzrost Obrażeń Cięcia]

#### Pasywka wsparcia: W sam środek tarczy

*od ulepszenia 3; rezonans 4× Żądza*

Na koniec tury nakłada w następnej turze 1 [Wzrost Obrażeń Przebicia] na sojusznika, który w tej walce nałożył najwięcej Mocy [Krwawienie] na wrogów Umiejętnościami i Pasywkami (łącznie z Umiejętnościami E.G.O; przy remisie wygrywa Tożsamość wcześniejsza w kolejności przydziału; nie uruchamia się, jeżeli nikt nie nałożył Mocy [Krwawienie] w tej turze)

#### Kwestie

- **Pozyskanie Tożsamości:** Rain pelts awake hearts, Alleyways puddle with steps; The rest is silence.
- **Poranne powitanie:** It is an unfounded rumor that the Association operates only at night; there is no specific time during which we carry out our operations, as they are practicality-based decisions that vary for each target. We also exist in the liminal space between the first light and the early scent of dawn.
- **Popołudniowe powitanie:** Will you not take a moment to imbibe a cup of tea? One must never forget to take breaks, even when swamped by continuous work. By disregarding this simple fact, one may even be forced to let live a life that was not supposed to see tomorrow.
- **Wieczorne powitanie:** The hour is late. Rest, and do not unnecessarily expose yourself to the night air. ... Faust prefers to see only one type of life at this hour: moving targets.
- **Rozmowa 1:** There is no single correct answer to assassinations. Anything—a sword, an arrow, or even a pebble on the ground—can be an effective tool for the task. Each branch has simply chosen different weapons that fit their environs better. And for us, it happens to be the bowblade.
- **Rozmowa 2:** One may wonder if the supply is far behind demand in this business... and so does Faust, to a degree. Resentment floods the City like this pouring rain, after all. ... Which is why... it cannot be helped that only a few can carry out the deed.
- **Rozmowa 3:** A straight shot will always strike true. If it hasn't, there can be only one explanation: an excessive, unnecessary attachment to the target. The target has no face, no history, no family or friends. Those who see them have no place in this business.
- **Rozmowa po synchronizacji 1:** Even in the City of inequities, one thing remains fair: death. Fairness for the beggar who kneels over the wet pavement... and for the loan shark who disparages him from above. ... Both contracts completed.
- **Rozmowa po synchronizacji 2:** Bows are not universally applicable tools, of course, and that is why it has a blade as well. An assassin equipped for both ranged and melee combat makes for a rather... formidable opponent.
- **Bezczynność:** ... Will you listen to the rain, together?
- **Synchronizacja:** Nock the arrow, pull, loose—it punches through the target, felling it. It is simple, manual labor with very little chance of error.
- **Wybór do składu:** Has the target been designated?
- **Wejście na etap:** Uchiokoshi.
- **Wybór w walce 1:** Waiting for the right moment.
- **Wybór w walce 2:** ... Target locked.
- **Rozpoczęcie ataku:** Let the pelting rain bury you.
- **Przełamanie wroga:** Clean shot through the lung.
- **Przełamanie:** Hm…
- **Pokonanie wroga:** Bullseye.
- **Własna śmierć:** Again, fairness is simply a universal concept—even... for me.
- **Udana próba:** Elementary work for an assassin.
- **Nieudana próba:** ... Aimed too high.
- **Zwycięstwo:** Contract fulfilled. While having to resort to melee was regrettable... as always, there were no witnesses.
- **Zwycięstwo EX CLEAR:** The pelting raindrops shroud the falling arrows, and they will die in the downpour without knowing what killed them. This is how the eastern branch kills.
- **Porażka:** Though I infused this bow with my very own blood... neither opportunity nor luck were on my side. As a failure to complete a contract results in death... this shall be my end, for I have slipped to the wrong side of the boundary of death.

### 000 Prozelita Wskaziciela: [Karteczka] — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 7                                                                     |
| HP                        | 57 (+2,69 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +1                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 60% / 30%                                                             |
| Grzech wyróżniony         | Lenistwo                                                              |
| Tagi                      | Palce, Wskaziciel                                                     |
| Słowa kluczowe            | Oddech, Zatonięcie                                                    |
| Data aktualizacji         | 20251231                                                              |

#### Umiejętność 1 (×3): Niezawodnie, jak żąda Nakaz

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +10% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 2:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +10% obrażeń  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1 i zadaje +20% obrażeń  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Trafienie Krytyczne] Nakłada 1 [Zatonięcie]

#### Umiejętność 2 (×2): Wykonuję Nakaz i znów wykonuję

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1  
[Przy Użyciu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 2:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Oddech] i zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Końcowa +1  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 3 [Oddech] i zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 2

#### Umiejętność 3 (×1): Zgodnie z Nakazem zlikwiduję cię.

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Przygnębienie | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +20% obrażeń przy trafieniu krytycznym  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Początek Walki] Przy 6+ [Łaska Nakazu] wszystkie Monety tej Umiejętności zmieniają się w [Moneta Niezniszczalna]  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: Zadaje +2.5% obrażeń za każdy 1 [Łaska Nakazu] (maks. 20%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 2

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Końcowa +1 i zadaje +30% obrażeń przy trafieniu krytycznym  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Początek Walki] Przy 6+ [Łaska Nakazu] wszystkie Monety tej Umiejętności zmieniają się w [Moneta Niezniszczalna] i zadaje +30% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
- Zyskuje Oddech równy ([Łaska Nakazu]/3) (zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: Zadaje +5% obrażeń za każdy 1 [Łaska Nakazu] (maks. 40%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +60% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 3

#### Obrona: Tkanina utkana z Nakazów nadanych przez Nakaz

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |          3 |         +2 |      3 |           +2 |    1 |
|          4 | Przygnębienie | obrona: kontra |          3 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moc Końcowa +1 za każde 3 [Łaska Nakazu] (maks. 3)  
[Początek Walki] Zyskuje Tarczę równą 10% Maks. HP (1 raz na turę)  
- Za każde 5 [Karma] wartość Tarczy uzyskiwanej tym efektem maleje o 1%; przy 50+ [Karma] nie zyskuje Tarczy  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Moc Końcowa +1 i zadaje +10% obrażeń za każde 3 [Łaska Nakazu] (maks. odpowiednio 3 i 30%)  
[Początek Walki] Zyskuje Tarczę równą 15% Maks. HP (1 raz na turę)  
- Za każde 5 [Karma] wartość Tarczy uzyskiwanej tym efektem maleje o 1.5%; przy 50+ [Karma] nie zyskuje Tarczy  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

#### Pasywka bojowa: Nakaz przekazany na karteczkach

*od ulepszenia 1*

Na początku tury  
- Zyskuje [Nakaz [Kartka] I] / [Nakaz [Kartka] II] / [Nakaz [Kartka] III] / [Nakaz [Kartka] IV] zależnie od własnej wartości [Łaska Nakazu]  
- Nakłada [Cel Nakazu] na 1 losowego wroga (w walce skupionej: na część ciała)  
- Nakłada [Znak Nakazu] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)  
· Przy 6+ [Łaska Nakazu] efekt nakłada najpierw na Umiejętność 3  
- Jeżeli ta jednostka jest Przełamana, Niezdolna do działania, w Panice lub w Korozji E.G.O, żaden z powyższych efektów ani warunek wykonania [Nakaz] nie działa

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 1*

Na koniec tury: jeżeli [Nakaz] został wykonany w tej turze, odzyskuje 4 Poczytalności i zyskuje 1 [Łaska Nakazu] (1 raz na turę)  
- Jeżeli przy wykonywaniu [Nakaz] główny cel ma [Cel Nakazu], zamiast tego odzyskuje 8 Poczytalności i zyskuje 3 [Łaska Nakazu]  
  
Na koniec tury: jeżeli [Nakaz] nie został wykonany w tej turze, zyskuje 5 [Karma]  
- Przy 9 [Łaska Nakazu] nie zyskuje [Karma]  
- Jeżeli ta jednostka próbowała wykonać [Nakaz] na początku walki, ale nie mogła namierzyć celu podczas walki, nie zyskuje [Karma]

#### Pasywka bojowa: Nakaz przekazany na karteczkach

*od ulepszenia 2*

Na początku tury  
- Zyskuje [Nakaz [Kartka] I] / [Nakaz [Kartka] II] / [Nakaz [Kartka] III] / [Nakaz [Kartka] IV] zależnie od własnej wartości [Łaska Nakazu]  
- Nakłada [Cel Nakazu] na 1 losowego wroga (w walce skupionej: na część ciała)  
- Nakłada [Znak Nakazu] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)  
· Przy 6+ [Łaska Nakazu] efekt nakłada najpierw na Umiejętność 3  
- Jeżeli ta jednostka jest Przełamana, Niezdolna do działania, w Panice lub w Korozji E.G.O, żaden z powyższych efektów ani warunek wykonania [Nakaz] nie działa

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 2*

Na koniec tury: jeżeli [Nakaz] został wykonany w tej turze, odzyskuje 4 Poczytalności i zyskuje 1 [Łaska Nakazu] (1 raz na turę)  
- Jeżeli przy wykonywaniu [Nakaz] główny cel ma [Cel Nakazu], zamiast tego odzyskuje 8 Poczytalności i zyskuje 3 [Łaska Nakazu]  
  
Na koniec tury: jeżeli [Nakaz] nie został wykonany w tej turze, zyskuje 5 [Karma]  
- Przy 9 [Łaska Nakazu] nie zyskuje [Karma]  
- Jeżeli ta jednostka próbowała wykonać [Nakaz] na początku walki, ale nie mogła namierzyć celu podczas walki, nie zyskuje [Karma]

#### Pasywka bojowa: Ostrze Prozelity

*od ulepszenia 2; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Przygnębienie*

Zadaje +2% obrażeń Umiejętnościami z [Znak Nakazu] za każdy 1 [Łaska Nakazu] (maks. 16%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +20% obrażeń podstawowymi Umiejętnościami  
  
Przy trafieniu podstawową Umiejętnością w cel z [Cel Nakazu], zyskuje 1 [Oddech] i nakłada 1 [Zatonięcie] (1 raz na turę)  
- Za każde 3 [Łaska Nakazu] liczba uruchomień tego efektu na turę rośnie o 1 (maks. 2)  
  
Przy 9 [Łaska Nakazu] podstawowe Umiejętności nakładają +1 więcej Mocy Zatonięcia, a ta jednostka zyskuje +1 więcej Mocy Oddechu

#### Pasywka wsparcia: Tak, jak prowadzi Nakaz…

*od ulepszenia 3; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Przygnębienie*

Efekt stosuje do Tożsamości pierwszej w kolejności przydziału  
- Najpierw Tożsamości frakcji Wskaziciela  
  
Na początku walki, jeżeli inni sojusznicy namierzyli ten sam slot wroga, co skrajnie lewa Umiejętność tej jednostki w Panelu Sterowania, ta Umiejętność zadaje +5% obrażeń za każdego 1 sojusznika namierzającego ten slot, nie licząc tej jednostki  
(maks. 15%; działa, gdy ta jednostka i sojusznicy namierzają główny cel podstawową Umiejętnością ataku)

#### Kwestie

- **Pozyskanie Tożsamości:** You may brood over curiosities regarding the Will of the Prescript, yet inquiry bears no weight in its execution. What is absolute can only be obeyed.
- **Poranne powitanie:** I drink a liter of juice in the morning and warm up before I set out to escort the Proxies. This Prescript has no defined time limit—thus, I remain in perpetual execution of it.
- **Popołudniowe powitanie:** ... The appointed time has lapsed. The Prescript's deadline was until noon. ... It's unfortunate, but you were the fifth person who smiled at me among all the people I encountered yesterday, so I must proceed by severing your left earlobe. Resistance is ill-advised. Such cases, with prevailing regularity, result in new Prescripts that dictate deeper and broader excision of the flesh.
- **Wieczorne powitanie:** "Split the nocturnal lights of the Backstreets thrice before 6 months pass." ... I have yet to determine the exact method of carrying out this Prescript. And so each night, I pace the neon-lit alleys in nocturnal contemplation.
- **Rozmowa 1:** It is said that the Will of the Prescript and the Will of the City are one and the same. Whether this is true or not, the Prescript's intent is not to be fathomed—just as my following the Prescript does not require Faust's understanding. The true value of things lies solely in undertaking and fulfilling the Prescript.
- **Rozmowa 2:** At times, the Prescript feels reminiscent of Faust. Through its Messengers, the Prescript busily wends its way through the City, as Faust once did in pursuit of curiosity. But such moments must now be set aside. Follow where the Prescript leads, and the Will of the City shall reveal itself in due course.
- **Rozmowa 3:** Faust seems blind to the reality that the accumulation and interpretation of knowledge is ultimately futile within the City. Perhaps that nescience explains their attempts to seize my access rights... that failed at every turn. That, too, must be the Will of the Prescript.
- **Rozmowa po synchronizacji 1:** The index finger points; as does the Prescript that indicates the path we must tread. That is what gives the Index its name. None of this is mere happenstance. Even should individuals unite in defiance of the Prescript, such resistance falls within the Will of the Prescript.
- **Rozmowa po synchronizacji 2:** To be appointed a Proxy or a Messenger holds no particular appeal for Faust; such things are not for Faust to decide. Cutting these people down, receiving the Prescript, assuming any role within the Index—it is all the same.
- **Bezczynność:** Hmm. Refraction of light through a polygonal mirror... This cannot be an appropriate interpretation of the Prescript to "split the lights."
- **Synchronizacja:** A new Prescript has arrived: "Behead seven dwellers of the Backstreets who resist when a blade touches their throat." The tally aligns—seven of you stand before me. I shall commence.
- **Wybór do składu:** The Prescript is received.
- **Wejście na etap:** To where the Prescript points.
- **Wybór w walce:** To converse is not a violation of the Prescript.
- **Rozpoczęcie ataku:** As the Prescript commands—my blade strikes.
- **Przełamanie wroga:** Please hold. You are to be cleaved five more times.
- **Przełamanie:** Nngh...
- **Pokonanie wroga:** It is done.
- **Własna śmierć:** Did the Prescript... point toward death...? If not... whose will... could this be...?
- **Udana próba:** It is concluded.
- **Nieudana próba:** The Prescript has demanded this failure.
- **Zwycięstwo:** Those who have neglected to carry out the Prescript are being taken care of in order. The process is slightly delayed as I perform the following task: "Shear 663 strands of hair and enclose them in an envelope, to be deposited at Ticket Gate 3." There is no cause for concern.
- **Zwycięstwo EX CLEAR:** The Prescript has been carried out. Its clarity made its execution simple and convenient. Though there were many who resisted, their defiance proved meaningless, as you have witnessed.
- **Porażka:** ... I do not deem this a failure of the Prescript—it is I who have failed, and that, too, is part of the Prescript's design. I am but a speck that will fade from the City, and soon, another Proselyte or Proxy will arrive to take my place. Such must be the direction to which the Prescript points.

### 000 Dom Pająków: Uczeń z Serdecznego Palca — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 7                                                                     |
| HP                        | 92 (+3,19 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–4 / 3–5 / 3–6 / 3–6                                                 |
| Poziom obrony             | poziom +2                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 50% / 30%                                                             |
| Grzech wyróżniony         | Obżar.                                                                |
| Tagi                      | Mechaniczny Amalgamat, Palce, Korporyzm, Serdeczny Palec, Dom Pająków |
| Słowa kluczowe            | Krwawienie, Ładunek                                                   |
| Data aktualizacji         | 20260402                                                              |

#### Umiejętność 1 (×3): Ubój - żebra

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Iron Maiden]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

#### Umiejętność 2 (×2): Fascia głoduje

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 4)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

#### Umiejętność 3 (×1): Stłamszone ciało

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +3% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +3% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

#### Umiejętność 4 (×0): Ubój - żebra

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

#### Umiejętność 5 (×0): Pora na posiłek, Fascio

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 4)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

#### Umiejętność 6 (×0): Wyzwolenie stłamszonego ciała

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +5 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Zadaje +30% obrażeń za każdego 1 nadmiarowego celu ataku ponad wagę ataku tej Umiejętności (w walce skupionej: liczy się części ciała)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na głównym celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +1% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
- Przy 3+/5+ [Materiał Biologiczny] Waga ataku +1/+2  
- Wszystkie Monety tej Umiejętności stają się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Zadaje +30% obrażeń za każdego 1 nadmiarowego celu ataku ponad wagę ataku tej Umiejętności (w walce skupionej: liczy się części ciała)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na głównym celu (maks. 3)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +1% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
- Przy 3+/5+ [Materiał Biologiczny] Waga ataku +1/+2  
- Wszystkie Monety tej Umiejętności stają się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

#### Obrona: Przygotowania do wystawy

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          3 |        +10 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |          4 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Iron Maiden]  
[Wygrane Starcie] Zwiększa Licznik [Krwawienie] atakującego o 1 (maks. 2 razy na turę)  
[Wygrane Starcie] Zadaje atakującemu obrażenia Przebicia równe jego Mocy [Krwawienie] (maks. 20 obrażeń)  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Iron Maiden]  
[Wygrane Starcie] Zwiększa Licznik [Krwawienie] atakującego o 2 (maks. 2 razy na turę)  
[Wygrane Starcie] Zadaje atakującemu obrażenia Przebicia równe (Moc [Krwawienie] atakującego x 2) (maks. 30 obrażeń)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: Wystawa się zaczyna

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Udany Unik] Nakłada w następnej turze 1 [Spętanie] na atakującego (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Udany Unik] Nakłada w następnej turze 1 [Spętanie] na atakującego (1 raz na turę)  
[Udany Unik] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)

#### Obrona: Żadnego wandalizmu, proszę.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | obrona: kontra |          3 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* [Kontra Starciowa]  
Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Monet +1 za każde 6 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Przełamana, dochodzi do siebie z Przełamania (nie licząc wymuszonego Przełamania)

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Przełamana, dochodzi do siebie z Przełamania (nie licząc wymuszonego Przełamania)

#### Pasywka bojowa: Natchnienie z krytyki

*od ulepszenia 2; posiadane 4× Żądza*

Efekty [Melodia Drgającego Ciała] zwiększające Szybkość, Moc Starcia i obrażenia działają 2 razy silniej  
  
Przy trafieniu: jeżeli ta Umiejętność ataku nałożyła negatywny efekt, odzyskuje 4 Poczytalności na koniec ataku (2 razy na turę)

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 4*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 4*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Przełamana, dochodzi do siebie z Przełamania (nie licząc wymuszonego Przełamania)

#### Pasywka bojowa: Natchnienie z krytyki

*od ulepszenia 4; posiadane 4× Żądza*

Efekty [Melodia Drgającego Ciała] zwiększające Szybkość, Moc Starcia i obrażenia działają 2 razy silniej  
  
Przy trafieniu: jeżeli ta Umiejętność ataku nałożyła negatywny efekt, odzyskuje 4 Poczytalności na koniec ataku (2 razy na turę)  
- Jeżeli Poczytalność tej jednostki jest pełna, odzyskując Poczytalność tym efektem zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)

#### Pasywka wsparcia: Iron Maiden - kolce

*od ulepszenia 3; posiadane 1× Żądza, posiadane 2× Zazdrość*

Gdy w tej turze sojusznik z wyposażoną Umiejętnością obrony zostanie trafiony, nakłada 4 [Krwawienie] na atakującego (2 razy na turę)  
- Jeżeli atakujący ma już [Krwawienie], zamiast tego zwiększa jego Licznik [Krwawienie] o 2

#### Kwestie

- **Pozyskanie Tożsamości:** Have you woken up, Fascia? Faust has been waiting—there is a new friend Faust wants to introduce to Fascia. How is it? Such a splendid piece of corpus our new friend has, yes?
- **Poranne powitanie:** Fascia is a sleepyhead. Please refrain from visiting Faust in the early hours.
- **Popołudniowe powitanie:** The critique session has been canceled—now there is some time left. How would you propose we spend this leisure in a more creative manner, Fascia? Hmm... Yes. *chuckle* Faust is in agreement.
- **Wieczorne powitanie:** When sunlight fades and luminous intensity attenuates, new ideas, untethered from prior renderings, begin to articulate themselves. It is a time when bright-red organs desaturate into earthen brown, and their three-dimensionality, released from chiaroscuro, returns to a state of unmediated neutrality... Ah, of course...! The assignment was never about amending the work, but light itself!
- **Rozmowa 1:** A pleasure. Would you be willing to spend some time getting to know each other? Surely it won't be too hard to become friends—even for those who aren't geniuses like Faust. It's as simple as sharing the things we love, our hobbies, our dreams... yes, such things should be enough. Ah, but preferably, something that excludes Fixer stories and the Prescripts. There has been an overload of such tales lately.
- **Rozmowa 2:** If it's not too much trouble, could you gift a piece of your brain to Faust? Friends are supposed to exchange gifts, aren't they? Faust wishes to give Fascia a fresh taste of an unfamiliar brain, you see. She's already had a few slices of Faust's own, and carving away more would risk losing Faust... Please, your generosity would be most welcome.
- **Rozmowa 3:** Aesthetics concerns itself entirely with the visible, yet this self-evident familiarity often invites neglect that overlooks the inherent significance of what is seen. It is because of this that Faust forged this panoply. Not merely to provide a veil behind which the bashful Fascia might reside, but also to stage a dual aesthetic: the weighted inertia of the armored body against the beautiful liberation of the repressed flesh upon shedding the encasement. The thrill of the gap that arises when the unseen becomes seen... does it resonate with you?
- **Rozmowa po synchronizacji 1:** Now then, shall we deepen our friendship one step further? Let us examine the artistry of anatomization together as you critique the assembly that forms my body. A candid, impartial assessment would be most welcome—Faust is eager to identify areas for further refinement.
- **Rozmowa po synchronizacji 2:** Let the cadence of your heartbeat surge, Fascia. As your blood quickens, so too will hunger. Today is a day that calls for a feast. Please eat up—there is no need to hold yourself back. Grow corpulent with each piece of corpus consumed. Such excess will elevate you into a more beautiful composition.
- **Bezczynność:** ... Fascia needs rest. Perhaps Faust does, too.
- **Synchronizacja:** Focus your ears and listen. Listen to Fascia's heartbeat... this pulsating sound of life!
- **Wybór do składu:** This quivering... Are you excited too, Fascia?
- **Wejście na etap:** A critique salon! Exhilarating prospect.
- **Wybór w walce:** Please observe from a distance—it's for viewing only.
- **Rozpoczęcie ataku:** A spark of inspiration.
- **Przełamanie wroga:** These blood vessels are sufficiently thick. Not bad at all.
- **Przełamanie:** Are you afraid, Fascia?
- **Pokonanie wroga:** Only now have we become friends.
- **Własna śmierć:** Fa... scia...
- **Udana próba:** Che bello. Exquisite.
- **Nieudana próba:** Non è bello. Devoid of beauty.
- **Zwycięstwo:** The artwork is only a borderline pass at best; however, the critique salon this time around yielded neither improvement nor insight for further refinement. Fascia is anxious to reach completion... Perhaps it will be more fruitful to return and work on practice pieces among embalmed corpora.
- **Zwycięstwo EX CLEAR:** At long last, Faust has completed the masterpiece that even the Maestro will have no choice but to approve. *chuckle* Oh, Fascia also agrees with Faust.
- **Porażka:** Faust only wished to be friends with you... Is this where the curtains are drawn upon Faust's art? Ah... Sorry, Fascia... Faust was in too much of a hurry...

### 000 Fikser Biura Jutrzenka — Faust

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | wydarzenie 9109                                                       |
| HP                        | 66 (+2,88 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 55% / 25%                                                             |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Fikserzy, Biuro Jutrzenka                                             |
| Słowa kluczowe            | Oparzenie, Drżenie                                                    |
| Data aktualizacji         | 20260709                                                              |

#### Umiejętność 1 (×3): Błysk świtu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 2)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 2)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Drżenie] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 4 [Trumna Ognistych Motyli]  
[Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 3)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie] i zwiększa Licznik [Oparzenie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]

#### Umiejętność 2 (×2): Cięcie motyla

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1 (1 raz na Umiejętność)

*Od ulepszenia 2:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 3 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Przy 10+ [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Zwiększa Licznik [Oparzenie] o 1  
- Zwiększa Licznik [Drżenie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1 (1 raz na Umiejętność)

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Drżenie] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 6 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 3)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Zwiększa Licznik [Oparzenie] o 1 (maks. 2)  
- Zwiększa Licznik [Drżenie] o 1 (maks. 2)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Oparzenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1 (1 raz na Umiejętność)

#### Umiejętność 3 (×1): Wyrzut

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* [Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Wyrzut - samo południe” (1 raz na turę)  
[Przy Użyciu] Jeżeli cel ma 6+ (suma [Oparzenie] i [Drżenie]), Moc Monet +1  
[Przy Użyciu] Zyskuje 5 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Zwiększa Licznik [Oparzenie] celu o 1 (maks. 2)  
- Zwiększa Licznik [Drżenie] celu o 1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Drżenie - Żar]  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1 (2 razy na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Oparzenie]

*Od ulepszenia 4:* [Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Wyrzut - samo południe” (1 raz na turę)  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Oparzenie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 8 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 3)  
- Zwiększa Licznik [Oparzenie] celu o 1 (maks. 3)  
- Zwiększa Licznik [Drżenie] celu o 1 (maks. 3)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Drżenie]  
Moneta 2: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Drżenie - Żar]  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1 (3 razy na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Oparzenie]

#### Umiejętność 4 (×0): Wspólne natarcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          2 | Obżar. | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Obżar. | Cięcie |          4 |         +3 |      2 |           +1 |    1 |

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Drżenie] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 1 (2 razy na turę)

*Od ulepszenia 3:* [Przy Użyciu] Zadaje +1% obrażeń za każdy 1 [Trumna Ognistych Motyli] (maks. 30%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Drżenie] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 1 (2 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje następujące efekty zależnie od stosu [Trumna Ognistych Motyli]:  
- Zadaje +2% obrażeń za każdy 1 stos (maks. 60%)  
- Moc Końcowa +1 za każde 10 stosów (maks. 3)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Drżenie] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 1 (2 razy na turę)

#### Umiejętność 5 (×0): Wyrzut - samo południe

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Oparzenie] lub 1 [Drżenie]  
- Jeżeli cel nie ma [Drżenie - Żar], wywołuje [Konwersja Amplitudy] do [Drżenie - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Jeżeli główny cel ma 6+ (suma [Oparzenie] i [Drżenie]), Moc Monet +1 i Moc Starcia +2  
- Zwiększa Licznik [Oparzenie] wszystkich celów o 2  
- Zwiększa Licznik [Drżenie] wszystkich celów o 2  
[Koniec Ataku]  
- Nakłada w następnej turze 1 [Spadek Mocy] na wszystkich trafionych celów (1 raz na turę)  
- Zyskuje 1 [Wyczucie Walki]  
- Zyskuje 1 [Przegrzana Trumna]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik Drżenia celu o 1 (2 razy na Umiejętność)

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Zadaje +(suma Mocy [Oparzenie] tej jednostki i celu)% obrażeń (maks. 20%; liczone osobno dla każdego celu)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Oparzenie] lub 1 [Drżenie]  
- Jeżeli cel nie ma [Drżenie - Żar], wywołuje [Konwersja Amplitudy] do [Drżenie - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Moc Monet +1 i Moc Starcia +2 za każde 6 (suma [Oparzenie] i [Drżenie] głównego celu) (maks. odpowiednio 2 i 4)  
- Zwiększa Licznik [Oparzenie] wszystkich celów o 3  
- Zwiększa Licznik [Drżenie] wszystkich celów o 3  
[Koniec Ataku]  
- Nakłada w następnej turze 1 [Spadek Mocy] na wszystkich trafionych celów (1 raz na turę)  
- Zyskuje 1 [Wyczucie Walki]  
- Zyskuje 1 [Przegrzana Trumna]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: Jeżeli ta jednostka ma [Wyczucie Walki], zadaje +(Moc [Oparzenie] celu / 2)% obrażeń (maks. 20%)  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik Drżenia celu o 1 (3 razy na Umiejętność)

#### Obrona: Piętno

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          3 |         +4 |      2 |           +1 |    1 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Przy Użyciu] Przy 5+ [Oparzenie] Moc Monet +1  
[Przy Użyciu] Traci 5 [Oparzenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Oparzenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie] (2 razy na turę)

*Od ulepszenia 3:* [Kontra Starciowa]  
[Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Rozczłonkowanie w samo południe” (1 raz na turę)  
- Jeżeli ta jednostka ma [Przegrzana Trumna], ten efekt nie uruchamia się  
[Przy Użyciu] Przy 5+ [Oparzenie] Moc Monet +1  
[Przy Użyciu] Traci 5 [Oparzenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Oparzenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie] (2 razy na turę)

*Od ulepszenia 4:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 6 [Trumna Ognistych Motyli] (1 raz na spotkanie)  
[Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Rozczłonkowanie w samo południe” (1 raz na turę)  
- Jeżeli ta jednostka ma [Przegrzana Trumna], ten efekt nie uruchamia się  
[Przy Użyciu] Moc Monet +1 za każde 5 [Oparzenie] (maks. 2)  
[Przy Użyciu] Traci 5 [Oparzenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Oparzenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Oparzenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie] (2 razy na turę)

#### Obrona: Rozczłonkowanie w samo południe

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | obrona: kontra |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
Zadaje +(brakujące % HP tej jednostki / 2)% obrażeń (maks. 25%)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Oparzenie] lub 1 [Drżenie]  
- Jeżeli cel nie ma [Drżenie - Żar], wywołuje [Konwersja Amplitudy] do [Drżenie - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Jeżeli główny cel ma 6+ (suma [Oparzenie] i [Drżenie]), Moc Monet +1 i Moc Starcia +2  
- Zwiększa Licznik [Oparzenie] wszystkich celów o 2  
- Zwiększa Licznik [Drżenie] wszystkich celów o 2  
[Koniec Ataku]  
- Zużywa do 30 [Oparzenie] i odzyskuje HP równe (5 + zużyte [Oparzenie])% Maks. HP (maks. 35%)  
- Zużywa całe [Trumna Ognistych Motyli]  
- Zyskuje 3 [Wyczucie Walki]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik Drżenia celu o 1 (2 razy na Umiejętność)

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Zadaje +(brakujące % HP tej jednostki)% obrażeń (maks. 50%)  
Zadaje +(Moc [Oparzenie] celu)% obrażeń (maks. 20%; liczone osobno dla każdego celu)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Oparzenie] lub 1 [Drżenie]  
- Jeżeli cel nie ma [Drżenie - Żar], wywołuje [Konwersja Amplitudy] do [Drżenie - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Moc Monet +1 i Moc Starcia +2 za każde 6 (suma [Oparzenie] i [Drżenie] głównego celu) (maks. odpowiednio 2 i 4)  
- Zwiększa Licznik [Oparzenie] wszystkich celów o 3  
- Zwiększa Licznik [Drżenie] wszystkich celów o 3  
[Koniec Ataku]  
- Zużywa do 30 [Oparzenie] i odzyskuje HP równe (20 + zużyte [Oparzenie])% Maks. HP (maks. 50%)  
- Zużywa całe [Trumna Ognistych Motyli]  
- Zyskuje 3 [Wyczucie Walki]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: Jeżeli ta jednostka ma [Wyczucie Walki], zadaje +(Moc [Oparzenie] celu)% obrażeń (maks. 20%)  
Moneta 3: [Przy Trafieniu] [Wybuch Drżenia]. Zmniejsza Licznik Drżenia celu o 1 (3 razy na Umiejętność)

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Oparzenie]  
Otrzymuje -50% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 1*

Jeżeli na polu jest Fikser Biura Jutrzenka Sinclair, uruchamia następujące efekty:  
- Fikser Biura Jutrzenka Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Jutrzenka Faust jest pokonana, [Samo Południe] Fiksera Biura Jutrzenka Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Oparzenie]  
Otrzymuje -50% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 2*

Jeżeli na polu jest Fikser Biura Jutrzenka Sinclair, uruchamia następujące efekty:  
- Fikser Biura Jutrzenka Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Jutrzenka Faust jest pokonana, [Samo Południe] Fiksera Biura Jutrzenka Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Warsztat Stigma]

*od ulepszenia 2; posiadane 3× Gniew*

Jeżeli inne Tożsamości Biura Jutrzenka spełnią poniższe warunki, Fikserka Biura Jutrzenka Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)  
- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Przełamany, używa „Łączenia” na tym wrogu  
(Nie uruchamia się, jeżeli wróg był już Przełamany przed atakiem tej Umiejętności)  
- Na koniec ataku Umiejętności „Ostrze Rozcinające Brzask” i „Biały Brzask” Szefa Biura Jutrzenka Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Jutrzenka Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Przełamani)  
  
Jeżeli na polu jest Fikser Biura Jutrzenka Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Jutrzenka Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Oparzenie] namierzonego wroga (maks. 10, maks. 20 na turę)  
- Liczy się jako uruchomienie [Oparzenie]

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 3*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Oparzenie]  
Otrzymuje -50% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Oparzenie] (zaokrąglone w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 3*

Jeżeli na polu jest Fikser Biura Jutrzenka Sinclair, uruchamia następujące efekty:  
- Fikser Biura Jutrzenka Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Jutrzenka Faust jest pokonana, [Samo Południe] Fiksera Biura Jutrzenka Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Warsztat Stigma]

*od ulepszenia 3; posiadane 3× Gniew*

Na początku walki, gdy ta jednostka ma [Wyczucie Walki], zyskuje (stos x 3) [Trumna Ognistych Motyli]  
  
Jeżeli inne Tożsamości Biura Jutrzenka spełnią poniższe warunki, Fikserka Biura Jutrzenka Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)  
- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Przełamany, używa „Łączenia” na tym wrogu  
(Nie uruchamia się, jeżeli wróg był już Przełamany przed atakiem tej Umiejętności)  
- Na koniec ataku Umiejętności „Ostrze Rozcinające Brzask” i „Biały Brzask” Szefa Biura Jutrzenka Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Jutrzenka Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Przełamani)  
  
Jeżeli na polu jest Fikser Biura Jutrzenka Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Jutrzenka Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Oparzenie] namierzonego wroga (maks. 10, maks. 20 na turę)  
- Liczy się jako uruchomienie [Oparzenie]

#### Pasywka wsparcia: Samotny Fikser

*od ulepszenia 3; posiadane 3× Gniew, posiadane 3× Żądza*

Na początku walki, jeżeli na polu jest tylko 1 Tożsamość — łącznie z rezerwą —  
ta Tożsamość zyskuje 3 [Wzrost Poziomu Ataku] i 3 [Wzrost Poziomu Obrony]

#### Kwestie

- **Pozyskanie Tożsamości:** Black needles. Symbols of an irregular, atypical pattern. Faust has surmised correctly. The architect of this incident... appears to have been that individual.
- **Poranne powitanie:** Warm tea in the early morning is, from a medical perspective, recommended for the regulation of circadian rhythm and the stimulation of gastrointestinal tract reflexes.... *cough* However, may I recommend broadening your options to other forms of beverages, Herr Gregor? ... If you are opposed to the idea, then please consider giving the room some much-needed ventilation, at the very least.
- **Popołudniowe powitanie:** A surprise explosion of such nature in the very center of downtown at high noon... This incident hardly seems to reflect the ordinary reality of urban violence. Balloons, swollen far past their elastic tension would allow, popped synchronically and without warning—except, they were actually people swelling up and scattering thousands of needles in every direction. If the phenomenon is to be put into words... perhaps that would be the closest approximation.
- **Wieczorne powitanie:** You haven't clocked out yet, Herr Gregor? Not yet... You staying to clear some backlog, too? No. Though Faust has concluded all assigned tasks, she will not be calling it a day just yet—please feel free to share any remaining workload with Faust. Thanks, really... But what's got you sticking around this late when you don't have to? There is something... I would personally like to investigate. Lemme guess... Brainstem Focus Resonator, is it? You're trying to trace where it came from. ... Correct.
- **Rozmowa 1:** It strains the realm of believability... But this observation leads one to conjecture that "magic"—or what could crudely be described as such, at least—does exist... No, Faust would rather dignify the hypothesis that it involves something of Outskirts origin that has not yet been cataloged by Faust... for lack of a better explanation. Perhaps this matter calls Faust to confer with the other Fausts.
- **Rozmowa 2:** While it is undeniably problematic that embedded needles can dissolve the structural body of buildings... More hazardous would be the chain reaction they cause: civilians and passersby explode simply by being struck by those needles.
- **Rozmowa 3:** Entrusting this sort of rote drudgery to Faust is no less than a tremendous waste of her operational capacity. Sinclair, you certainly possess a remarkable ability in brewing ssanghwa-cha, but I trust that you did not register as a Fixer to be this Office's resident Grade 5 Tea-brewer. Please take over this task instead. You sure you're not just shirking your duties and offloading your work on him? ... Please stop with the absurd jokes, Herr Gregor. It does not contribute in any shape or form to Sinclair's progress as a Fixer.
- **Rozmowa po synchronizacji 1:** Yesterday's Promise... Faust knows that you are the mastermind behind not only the Thousand Needles, but also the series of incidents that have occurred throughout the City of late. All that's left is to gather a threadable clue on the rumored "contract" of which you are the point of origin...
- **Rozmowa po synchronizacji 2:** If Faust is to arrive at the truth she seeks... Settling this Office's monthly rent should be the priority. With our Office located in a Nest, the rent payable is astronomical... But Herr Gregor said that resolving this contract on the "Library" will keep us afloat for at least 3 months. Let us deal with these Librarians first and slowly pace the investigation into the true nature of the demon.
- **Bezczynność:** There is sufficient time to spare. I will finalize our expense calculations in the meantime. Sinclair? Milk tea for me, please.
- **Synchronizacja:** Let us cut the conversation short, shall we? Herr Gregor, Sinclair... Let us proceed at once.
- **Wybór do składu:** Has this request been assigned exclusively to our Office?
- **Wejście na etap:** Faust shall launch a preemptive strike before the opponents begin their offensive.
- **Wybór w walce:** This place offers many hazards. There is no need to overdo it—please stay behind and focus on providing support.
- **Rozpoczęcie ataku:** Ejecting blades.
- **Przełamanie wroga:** Not a bad attempt.
- **Przełamanie:** Hngh...
- **Pokonanie wroga:** Suffice it to say that you could not capitalize on your skills.
- **Własna śmierć:** The fault lies... in Faust's—no, my ineptitude...
- **Udana próba:** At times, it feels as though Faust is the only working member who sustains this Office.
- **Nieudana próba:** Every responsibility has been mine thus far. I would like to entrust this one to you.
- **Zwycięstwo:** This should have been a trivial enough request... for an Office of our level to handle. *sigh* In any case, we did manage to accomplish at least some part of the objective. Limited satisfaction would be permissible.
- **Zwycięstwo EX CLEAR:** This ended smoothly, without overstrenuous complications initially anticipated... An outcome that may be attributed to your competence that Faust had possibly underestimated. Let us utilize this opportunity and retrieve the Book of Zwei Association per the request.
- **Porażka:** The house party... will have to be canceled, Herr Gregor. Sinclair... I wonder if he has made his escape unharmed...
