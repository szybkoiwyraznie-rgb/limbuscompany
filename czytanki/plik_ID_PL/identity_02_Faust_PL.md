# Limbus Company — Faust: Identity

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

> Grzesznica, która opracowała silnik Mephistophelesa, autobusu Limbus Company.
> Twierdzi, że w całym Mieście nikt nie dorównuje jej wiedzą ani mądrością,
> i nie ma w tym przesady. Może pana razić jej postawa, jakby rozmawiała
> z Kierownikiem wyłącznie z konieczności. Ponieważ tę samą wyniosłość,
> skrywaną przed światem, okazuje wszystkim, nie ma szans na poprawę;
> zalecamy po prostu kiwnąć głową. To geniusz jak nikt inny, ale my
> nie wiemy, jak z niego korzystać. Może to pan odkryje?

## Katalog Identity

| Rzadkość | Identity                                 | Sezon                                                      | Grzech wyróżniony | Słowa kluczowe      |
| -------: | ---------------------------------------- | ---------------------------------------------------------- | ----------------- | ------------------- |
|        0 | Grzesznik LCB                            | Standard                                                   | Pycha             | —                   |
|       00 | Agent porządkowy 2. poziomu W Corp.      | Standard                                                   | Zazdrość          | Ładunek             |
|       00 | Ocalała pracownica Lobotomy Corporation  | Season 1: Orientation                                      | Żądza             | Rozerwanie, Oddech  |
|      000 | Dzierżąca                                | Season 1: Orientation                                      | Żądza             | Krwawienie          |
|       00 | Południowa Sekcja 4 Stowarzyszenia Zwei  | Standard                                                   | Zazdrość          | —                   |
|      000 | Południowa Sekcja 4 Stowarzyszenia Seven | Standard                                                   | Obżarstwo         | Rozerwanie          |
|      000 | Lobotomy E.G.O:: Żal                     | Walpurgisnacht - I                                         | Gniew             | Drżenie             |
|      000 | Zabójca Rodu Ostrza                      | Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości] | Pycha             | Oddech, Krwawienie  |
|       00 | Butler Wuthering Heights                 | Season 4: Clear All Cathy                                  | Pycha             | Zatonięcie          |
|      000 | Szef Biura MultiCrack                    | Season 4: Clear All Cathy [Morderstwo w Warp Expressie]    | Przygnębienie     | Ładunek             |
|      000 | LCE E.G.O:: Gwiazda Płomiennego Kwiatu   | Season 5: Oblivion [Okresowe Badania LCB]                  | Gniew             | Oparzenie           |
|      000 | Wataha Heishou - Przodownik Gałęzi Mao   | Season 6: Zàng Huā Yín                                     | Obżarstwo         | Rozerwanie          |
|      000 | Wschodnia Sekcja 3 Stowarzyszenia Shi    | Standard                                                   | Gniew             | Krwawienie, Oddech  |
|      000 | Prozelita Wskaziciela: [Karteczka]       | Season 7: Kumo no ito · oti on akA                         | Lenistwo          | Oddech, Zatonięcie  |
|      000 | Dom Pająków: Uczeń Serdecznego Palca     | Season 7: Kumo no ito · oti on akA                         | Obżarstwo         | Krwawienie, Ładunek |
|      000 | Fikser Biura Jutrzenka                   | Walpurgisnacht - IX                                        | Pycha             | Oparzenie, Drżenie  |

## Profile

### 0 Grzesznik LCB — Faust
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                          |
| Sezon                     | Standard                                                                   |
| HP                        | 84 (+2,9 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                      |
| Poziom obrony             | poziom +1                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 60% / 30% / 15%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | —                                                                          |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Cięcie w dół

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +7 |      1 |           −1 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +7 |      1 |           −1 |    1 |
|          4 | Pycha  | Uderzenie |          4 |         +7 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 1

#### Umiejętność 2 (×2): Cięcie w górę

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +4 |      2 |           −1 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +4 |      2 |           −1 |    1 |
|          4 | Lenistwo | Uderzenie |          5 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Poziomu Ataku 2

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Ataku 3

#### Umiejętność 3 (×1): Wiercące pchnięcie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Przebicie |          6 |         +2 |      2 |           −1 |    1 |
|          4 | Obżarstwo | Przebicie |          7 |         +2 |      2 |           −1 |    1 |

Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Mocy Ataku 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 1

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |
|          4 | Pycha   | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |

#### Pasywka bojowa: Analiza

*od ulepszenia 1; rezonans 2× Pycha*

Obrażenia zadawane celowi z negatywnym efektem +10%

#### Pasywka wsparcia: Obserwacja

*od ulepszenia 3; posiadane 3× Pycha*

Gdy 1 sojusznik z najwyższym maks. HP trafia atakiem: 25% szans, że nakłada: Spadek Poziomu Ataku 2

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
Standard · W Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 88 (+3,05 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Zazdrość                                                                   |
| Słowa kluczowe            | Ładunek                                                                    |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Obieg energii

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +6 |      1 |           −1 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +8 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +1)

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +2)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ładunek (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +2)

#### Umiejętność 2 (×2): Skok

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          4 |         +4 |      2 |           −1 |    1 |
|          3 | Przygnębienie | Uderzenie |          5 |         +4 |      2 |           −1 |    1 |
|          4 | Przygnębienie | Uderzenie |          6 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Zużywa: Ładunek (licznik 3): nakłada na następną turę: Spętanie 4

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Zużywa: Ładunek (licznik 3): nakłada na następną turę: Spętanie 4

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ładunek (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +3)  
Moneta 2: [Przy trafieniu] Zużywa: Ładunek (licznik 3): nakłada na następną turę: Spętanie 4

#### Umiejętność 3 (×1): Przeciążenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          6 |         +2 |      3 |           −1 |    1 |
|          4 | Gniew  | Uderzenie |          6 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 3: [Przy trafieniu] Zużywa: Ładunek (licznik 5): nakłada na następną turę: Spadek Mocy Ataku 2. Nakłada: Paraliż 3

*Od ulepszenia 4:* Jeśli Ładunek ma licznik co najmniej 5: siła starcia +2  
Moneta 3: [Przy trafieniu] Zużywa: Ładunek (licznik 5): nakłada na następną turę: Spadek Mocy Ataku 2. Nakłada: Paraliż 3

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |
|          4 | Zazdrość | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |

#### Pasywka bojowa: Samoładowanie

*od ulepszenia 2; posiadane 4× Zazdrość*

Po ataku zyskuje: Ładunek (licznik +1)

#### Pasywka bojowa: Samoładowanie

*od ulepszenia 4; posiadane 4× Zazdrość*

Po ataku: Ładunek (licznik +1)  
Po ataku licznik Ładunku losowego sojusznika +1

#### Pasywka wsparcia: Łączność radiowa

*od ulepszenia 3; posiadane 3× Zazdrość*

1 sojusznik z najniższym maks. HP: zyskiwany licznik Ładunku +1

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
Season 1: Orientation · Fikserzy, Filia Lobotomy, L Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Rozerwanie, Oddech                                                         |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Pojedynczy cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +6 |      1 |           +3 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +6 |      1 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          3 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Oddech (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2

#### Umiejętność 2 (×2): Głębokie cięcia

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Przygnębienie | Przebicie |          4 |         +3 |      3 |           +3 |    1 |
|          4 | Przygnębienie | Przebicie |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Oddech 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Oddech 1  
Moneta 3: [Przy trafieniu orłem] Zyskuje na następną turę: Przyspieszenie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Oddech 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Oddech 1  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 4

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Oddech 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Oddech 1  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 4  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: Oddech 1

#### Umiejętność 3 (×1): Łapanie okazji

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          4 |         +8 |      2 |           +3 |    1 |

Bez obrażeń otrzymanych w poprzedniej turze: moc monety +3  
Moneta 2: [Przy trafieniu orłem] Nakłada: Rozerwanie 5

#### Obrona: Unik

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |
|          4 | Zazdrość | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |

#### Pasywka bojowa: Determinacja

*od ulepszenia 2; rezonans 2× Żądza*

Jeśli na początku następnej tury licznik Oddechu wynosi co najmniej 4, zyskuje: Przyspieszenie 2

#### Pasywka wsparcia: Poparcie

*od ulepszenia 3; rezonans 2× Żądza*

1 sojusznik z najniższym maks. HP: moc końcowa umiejętności obronnej +2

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
Season 1: Orientation · N Corp., Fanatyk N Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 4–5 / 4–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20230323                                                                   |

#### Umiejętność 1 (×3): Szaleńczy śmiech

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |         +3 |      2 |           +4 |    1 |
|          3 | Zazdrość | Przebicie |          4 |         +3 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Poczytalność celu -3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Gwoździe 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 1

*Od ulepszenia 2:* [Po wygranym starciu] Poczytalność celu -3  
Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 2

#### Umiejętność 2 (×2): Zaciśnięcie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          4 |         +2 |      3 |           +4 |    1 |
|          3 | Żądza  | Przebicie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: Gwoździe 3  
Moneta 3: [Przy trafieniu orłem] Nakłada na następną turę: Baczne Spojrzenie

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada: Gwoździe 3  
Moneta 3: [Przy trafieniu orłem] Nakłada na następną turę: Paraliż 1  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: Baczne Spojrzenie

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 2  
Moneta 2: [Przy trafieniu] Nakłada: Gwoździe 3  
Moneta 3: [Przy trafieniu orłem] Nakłada na następną turę: Paraliż 1  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: Baczne Spojrzenie

#### Umiejętność 3 (×1): Rozprawa

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Uderzenie |          6 |         +2 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Po zabiciu wroga nią: sojusznicy +10 Poczytalności i Wzrost Obrażeń od Przebicia i Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Gwoździe 2  
Moneta 3: Jeśli Gwoździe celu wynoszą co najmniej 5: obrażenia +50%

*Od ulepszenia 4:* Po zabiciu wroga nią: sojusznicy +10 Poczytalności i Wzrost Obrażeń od Przebicia i Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Gwoździe 2  
Moneta 3: Jeśli Gwoździe celu wynoszą co najmniej 5: obrażenia +70%

#### Obrona: Cóż za plugastwo

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |

[Po udanym uniku] Poczytalność celu -3

#### Pasywka bojowa: Gwizdy

*od ulepszenia 2; rezonans 4× Żądza*

Na początku walki 2 sojuszników z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.  
Jeśli cel to Fanatyk N Corp.: nakłada: Fanatyzm 1

#### Pasywka bojowa: Gwizdy

*od ulepszenia 4; rezonans 4× Żądza*

Na początku walki 2 sojuszników z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.  
Jeśli cel jest Fanatykiem N Corp., nakłada: Fanatyzm 2

#### Pasywka wsparcia: Szepty

*od ulepszenia 3; rezonans 3× Żądza*

Na początku walki 1 sojusznik z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.  
Jeśli cel to Fanatyk N Corp.: nakłada: Fanatyzm 1

#### Pasywka wsparcia: Szepty

*od ulepszenia 4; rezonans 3× Żądza*

Na początku walki 1 sojusznik z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.  
Jeśli cel jest Fanatykiem N Corp., nakłada: Fanatyzm 2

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
Standard · Fikserzy, Stowarzyszenie Zwei

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 82 (+2,82 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 4–5 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 55% / 20%                                                                  |
| Grzech wyróżniony         | Zazdrość                                                                   |
| Słowa kluczowe            | —                                                                          |
| Data aktualizacji         | 20230810                                                                   |

#### Umiejętność 1 (×3): Patrol

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Zazdrość | Przebicie |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Po przegranym starciu] Zyskuje: Wzrost Poziomu Obrony 2  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 2

*Od ulepszenia 2:* [Po przegranym starciu] Zyskuje: Wzrost Poziomu Obrony 3  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +2  
[Po przegranym starciu] Zyskuje: Wzrost Poziomu Obrony 3  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 2

#### Umiejętność 2 (×2): Ochrona klienta

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +2 |      3 |           −1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +3 |      3 |           −1 |    1 |
|          4 | Przygnębienie | Cięcie |          4 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Nakłada na sojusznika z najniższym procentem HP: Wzrost Poziomu Obrony 2 (maks. 3 razy na turę)  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 3: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 1

*Od ulepszenia 2:* [Przy użyciu] Nakłada na sojusznika z najniższym procentem HP: Wzrost Poziomu Obrony 3 (maks. 3 razy na turę)  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 5: siła starcia +1  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1

*Od ulepszenia 4:* [Przy użyciu] Nakłada na sojusznika z najniższym procentem HP: Wzrost Poziomu Obrony 4 (maks. 3 razy na turę)  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 5: siła starcia +2  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1

#### Umiejętność 3 (×1): Prawo i porządek

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          5 |         +5 |      2 |           −1 |    1 |
|          4 | Żądza  | Cięcie |          6 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 3:* Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 5: moc monety +1  
[Po wygranym starciu] Odzyskuje 2 pkt HP  
Moneta 2: Nakłada na następną turę na sojusznika z najniższym procentem HP: Przyspieszenie 1, Wzrost Poziomu Obrony 2

*Od ulepszenia 4:* Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 5: moc monety +1  
[Po wygranym starciu] Odzyskuje 4 pkt HP  
Moneta 2: Nakłada na następną turę na sojusznika z najniższym procentem HP: Przyspieszenie 1, Wzrost Poziomu Obrony 2  
Moneta 2: Jeśli cel to Fikser Stowarzyszenia Zwei: dodatkowo nakłada: Przyspieszenie 1, Wzrost Poziomu Obrony 1

#### Obrona: Garda

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +6 |      1 |           +2 |    1 |
|          4 | Przygnębienie | obrona: blok |         12 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 4:* [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +3

#### Pasywka bojowa: Ochrona terenu

*od ulepszenia 2; posiadane 4× Przygnębienie*

Na początku walki nakłada na sąsiednich sojuszników w panelu sterowania: Wzrost Poziomu Obrony 2

#### Pasywka bojowa: Ochrona terenu

*od ulepszenia 4; posiadane 4× Przygnębienie*

Na początku walki nakłada na sąsiednich sojuszników w panelu sterowania: Wzrost Poziomu Obrony 2  
Jeśli HP celu jest poniżej 50%: dodatkowo 2

#### Pasywka wsparcia: Przyjęto prośbę o ochronę

*od ulepszenia 3; rezonans 2× Przygnębienie*

Na początku walki nakłada na 1 sojusznika z najniższym procentem HP: Wzrost Poziomu Obrony 2  
Jeśli HP celu jest poniżej 50%: dodatkowo 2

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
Standard · Fikserzy, Stowarzyszenie Seven

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 76 (+2,4 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230907                                                                   |

#### Umiejętność 1 (×3): Analiza predykcyjna

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +3 |      2 |           +3 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 3

*Od ulepszenia 2:* Jeśli Rozerwanie celu wynosi co najmniej 3: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 3

*Od ulepszenia 4:* Moc monety +1 za każde 3 punkty Rozerwania celu (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 3

#### Umiejętność 2 (×2): Rozbiór celu

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 3  
Moneta 3: [Przy trafieniu] Jeśli Rozerwanie celu wynosi co najmniej 6, nakłada na następną turę: Analiza Słabości

*Od ulepszenia 2:* Jeśli Rozerwanie celu wynosi co najmniej 6: moc monety +1  
[Po wygranym starciu] Nakłada: Rozerwanie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 3: [Przy trafieniu] Jeśli Rozerwanie celu wynosi co najmniej 6, nakłada na następną turę: Analiza Słabości

*Od ulepszenia 4:* Moc monety +1 za każde 6 punktów Rozerwania celu (maks. 2)  
[Po wygranym starciu] Nakłada: Rozerwanie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 3: [Przy trafieniu] Jeśli Rozerwanie celu wynosi co najmniej 6, nakłada na następną turę: Analiza Słabości

#### Umiejętność 3 (×1): Profilowanie

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Obrażenia +10% za każde 3 punkty Rozerwania celu (maks. 20%)  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 3: [Po ataku] Jeśli cel wpada w stan przełamania lub ginie, zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Cięcia 1

*Od ulepszenia 4:* Obrażenia +10% za każde 3 punkty Rozerwania celu (maks. 50%)  
[Po wygranym starciu] Nakłada: Rozerwanie (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 3: [Po ataku] Jeśli cel wpada w stan przełamania lub ginie, zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Cięcia 1

#### Obrona: Załatwmy to szybko

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |
|          4 | Żądza   | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje na następną turę: Przyspieszenie 1 (maks. 3 na turę)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje na następną turę: Przyspieszenie 1 (maks. 3 na turę)

#### Pasywka bojowa: Zanim herbata ostygnie…

*od ulepszenia 2; posiadane 3× Obżarstwo*

Atak w Słaby punkt lub Podatność (odporność ponad 1): przed atakiem zyskuje Oddech równy Rozerwanie celu (maks. 20/turę)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 3; posiadane 4× Obżarstwo*

Gdy 1 najszybszy sojusznik atakuje typem, na który cel ma Podatność (odporność powyżej 1,5), obrażenia rosną proporcjonalnie do efektu Rozerwanie celu  
(1,5% za każdy punkt; maks. 15%)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 4; posiadane 4× Obżarstwo*

Gdy 1 najszybszy sojusznik atakuje typem, na który cel ma Słaby punkt lub Podatność (odporność powyżej 1), obrażenia rosną proporcjonalnie do efektu Rozerwanie celu  
(1,5% za każdy punkt; maks. 15%)  
Jeśli efekt działa na Fiksera Stowarzyszenia Seven: obrażenia rosną dodatkowo  
(0,5% za każdy punkt; maks. 5%)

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
Walpurgisnacht - I · Centrala Lobotomy, Ekwipunek E.G.O, L Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - I                                                         |
| HP                        | 82 (+2,82 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom +1                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35%                                                                  |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20231026                                                                   |

#### Umiejętność 1 (×3): Zaciskający się kaftan

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          4 |         +6 |      1 |           +3 |    1 |
|          3 | Lenistwo | Uderzenie |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +3)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Drżenie (licznik +3)  
[Po przegranym starciu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: Drżenie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +3)

#### Umiejętność 2 (×2): Metaliczny brzęk

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Drżenie (licznik +4)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 3: [Przy trafieniu] Nakłada: Drżenie 4

*Od ulepszenia 2:* [Na początku walki] Zużywa: Drżenie (licznik 5): waga ataku tej umiejętności +1  
[Przy użyciu] Zyskuje: Drżenie (licznik +4)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Drżenie (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 3: [Przy trafieniu] Nakłada: Drżenie 5  
Moneta 3: [Przy trafieniu orłem] Nakłada na następną turę: Osłabienie Monet Dodatnich 1

*Od ulepszenia 4:* [Na początku walki] Zużywa: Drżenie (licznik 5): waga ataku tej umiejętności +1  
[Przy użyciu] Zyskuje: Drżenie (licznik +4)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Drżenie (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 3: [Przy trafieniu] Nakłada: Drżenie 5  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: Osłabienie Monet Dodatnich 1

#### Umiejętność 3 (×1): Uwolniona przemoc

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Na początku walki] Zużywa: Drżenie (licznik 5): waga ataku tej umiejętności +1 (maks. +2)  
[Po przegranym starciu] Traci 20 pkt Poczytalności  
Obrażenia +3% za każdy negatywny efekt celu (maks. 15%)  
[Po zabiciu wroga] Zyskuje: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 20% końcowych obrażeń przełamania. (maks. 13)  
Moneta 2: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 20% końcowych obrażeń przełamania. (maks. 13)  
Moneta 3: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 20% końcowych obrażeń przełamania. (maks. 13)  
Licznik Drżenia -3

*Od ulepszenia 4:* [Na początku walki] Zużywa: Drżenie (licznik 5): waga ataku tej umiejętności +1 (maks. +2)  
[Po przegranym starciu] Traci 20 pkt Poczytalności  
Obrażenia +6% za każdy negatywny efekt celu (maks. 30%)  
[Po zabiciu wroga] Zyskuje: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 30% końcowych obrażeń przełamania. (maks. 20)  
Moneta 2: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 30% końcowych obrażeń przełamania. (maks. 20)  
Moneta 3: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Przy Wybuchu Drżenia zadaje obrażenia od Gniewu równe 30% końcowych obrażeń przełamania. (maks. 20)  
Licznik Drżenia -3

#### Obrona: Narastająca uraza

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |          9 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Drżenie (licznik +3)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Drżenie (licznik +6)

#### Pasywka bojowa: Wymuszony żal

*od ulepszenia 2; posiadane 6× Gniew*

- W starciu: jeśli cel ma co najmniej 3 negatywne efekty, siła starcia celu -1  
- Dopóki ta jednostka żyje, wróg, na którym następuje [Wybuch Drżenia], zyskuje: Spadek Poziomu Obrony 2 (maks. 1 raz na turę na wroga)  
- Skażenie umysłu: jeśli na koniec tury Poczytalność jest poniżej -25, zyskuje na następną turę: Spętanie 2, Wzrost Mocy Uderzenia 1

#### Pasywka bojowa: Wymuszony żal

*od ulepszenia 4; posiadane 6× Gniew*

- W starciu: siła starcia celu -1 za każde 3 negatywne efekty celu (maks. 2)  
- Dopóki ta jednostka żyje, wróg, na którym następuje [Wybuch Drżenia], zyskuje: Spadek Poziomu Obrony 2 (maks. 3 razy na turę na wroga)  
- Skażenie umysłu: jeśli na koniec tury Poczytalność jest poniżej -25, zyskuje na następną turę: Spętanie 2, Wzrost Mocy Uderzenia 1

#### Pasywka wsparcia: Praca represyjna

*od ulepszenia 3; posiadane 5× Gniew*

Gdy 1 najwolniejszy sojusznik jest w starciu, a cel ma co najmniej 3 negatywne efekty: siła starcia celu -1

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
Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości] · Syndykaty, Ród Ostrza

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości]                 |
| HP                        | 76 (+2,5 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Oddech, Krwawienie                                                         |
| Data aktualizacji         | 20240222                                                                   |

#### Umiejętność 1 (×3): Taniec ostrza w blasku księżyca

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +1 |      3 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 1

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Zyskuje: [Oddech] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 1

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi co najmniej 5: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Zyskuje: [Oddech] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 1

#### Umiejętność 2 (×2): Akupunktura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          4 |         +5 |      2 |           +2 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 2

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: Obrażenia krytyczne +30%  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spętanie 1  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 2

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi co najmniej 7: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: Obrażenia krytyczne +30%  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spętanie 1  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 2

#### Umiejętność 3 (×1): Rozsypane kwiaty czerwonej śliwy

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          5 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Obrażenia +3% za każdy punkt efektu [Czerwony Kwiat Śliwy] celu  
[Po wygranym starciu] Licznik efektu [Oddech] na sobie maleje o połowę; zyskuje: [Oddech] (wartość: tyle, o ile spadł; maks. 10)  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 5  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 5

*Od ulepszenia 4:* Obrażenia +3% za każdy punkt efektu [Czerwony Kwiat Śliwy] celu  
Moc monety +1 za każde 7 efektu [Oddech] na sobie (maks. 3)  
[Po wygranym starciu] Licznik efektu [Oddech] na sobie maleje o połowę; zyskuje: [Oddech] (wartość: tyle, o ile spadł; maks. 10)  
Przy trafieniu krytycznym tą umiejętnością [Czerwony Kwiat Śliwy] nie maleje  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 5  
Moneta 1: [Przy trafieniu krytycznym] Jeśli [Czerwony Kwiat Śliwy] celu wynosi 10, nakłada: Podatność na Cięcie 1  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Czerwony Kwiat Śliwy] 5  
Moneta 2: [Przy trafieniu krytycznym] Jeśli [Czerwony Kwiat Śliwy] celu wynosi 10, nakłada: Podatność na Cięcie 1

#### Obrona: Zbicie

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Przygnębienie | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Moc końcowa +1 za każde 4 efektu [Oddech] na sobie (maks. 3)

*Od ulepszenia 4:* [Przy użyciu] Moc końcowa +1 za każde 4 efektu [Oddech] na sobie (maks. 5)

#### Pasywka bojowa: Krew tryska jak kwiat śliwy

*od ulepszenia 2; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada: [Czerwony Kwiat Śliwy] 1. (maks. 3 razy)

#### Pasywka bojowa: Krew tryska jak kwiat śliwy

*od ulepszenia 4; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada: [Czerwony Kwiat Śliwy] 1. Jeśli [Czerwony Kwiat Śliwy] celu wynosi 10, zamiast tego nakłada: Spadek Poziomu Obrony 1 (maks. 6 razy)

#### Pasywka wsparcia: Sztych pełen tęsknoty

*od ulepszenia 3; posiadane 4× Pycha*

Gdy sojusznik o najwcześniejszej pozycji w składzie trafia krytycznie umiejętnością typu Cięcie, nakłada: Spadek Poziomu Obrony 1 (maks. 3 na turę na wroga)

#### Kwestie

- **Pozyskanie Tożsamości:** Noc przed wyprawą zawsze jest cicha. A w dodatku… księżyc właśnie wezbrał w pełni.
- **Poranne powitanie:** Dzień dobry. Dobra pora na skromny posiłek i filiżankę ciepłej herbaty. Nie ma potrzeby się spieszyć.
- **Popołudniowe powitanie:** Południowy trening odłożę na później. Lepiej teraz… przejrzeć księgę technik miecza i sprawdzić, czy czegoś nie pominęłam.
- **Wieczorne powitanie:** Księżyc lśni bielą. Jasno, bez cienia. Teraz jest właściwa pora.
- **Rozmowa 1:** Ćwiczyłam kiedyś sztukę cięcia płatków czerwonej śliwy rzuconych w powietrze. Czerwone płatki wirujące na wszystkie strony były doprawdy piękne. I dziś nieraz oglądam ten piękny widok. Choć jest nieco bardziej płynny.
- **Rozmowa 2:** Obsesja na punkcie miecza łączy każdego, kto należy do Rodu… Ale czas nauki ciałem mam już za sobą, więc teraz ćwiczę umysłem.
- **Rozmowa 3:** Czy patrząc na bieg ostrza, nie ma pan czasem wrażenia, że to bardziej dzieło sztuki niż technika walki? Płynnie, bez przerwy, na niebie jak na płótnie… Ach, no proszę. Na chwilę dałam się ponieść wyobraźni.
- **Rozmowa po synchronizacji 1:** To wszystko, Kurokumo? Jak na hołotę, która pod osłoną nocy zajęła teren pod samym naszym progiem, rozpraszacie się nader niedbale.
- **Rozmowa po synchronizacji 2:** Nawet nie pojmą, że sami stali się płatkami na wietrze. Wszyscy używamy tego samego narzędzia, “miecza”, a różnica klasy jest aż tak wyraźna.
- **Bezczynność:** Może pan nie ruszać się cały dzień. Porozmawiam jeszcze z księżycem.
- **Synchronizacja:** Dzisiejsza noc sprzyja tańcowi mieczy. Kwiaty rozkwitające na czubku ostrza, w którym odbija się księżyc, to widok przedni. Może pójdziemy podziwiać kwiaty?
- **Wybór do składu:** Wyruszamy, jak widzę.
- **Wejście na etap:** Pozwólmy kwiatom rozkwitnąć.
- **Wybór w walce:** Dobrze się pan bawi?
- **Rozpoczęcie ataku:** Hołota.
- **Przełamanie wroga:** W pełnym rozkwicie.
- **Przełamanie:** Hm.
- **Pokonanie wroga:** Niech zakwitnie.
- **Własna śmierć:** Czerwona śliwa… i we mnie… zakwita… jak widać.
- **Udana próba:** Nie było powodu, by coś poszło nie tak.
- **Nieudana próba:** To, że coś się psuje, też jest nieuniknione.
- **Zwycięstwo:** Rozproszyłam niesforne kwiaty. Rozejrzyjmy się teraz za miejscem, gdzie zamieszkamy.
- **Zwycięstwo EX CLEAR:** Kwiaty przekwitną, a w tym miejscu wykiełkuje nowe drzewo. Nie ulega wątpliwości, że wyrośnie z niego pień, który obroni nasz dom.
- **Porażka:** Jesteśmy… tułaczami bez celu, nasionami, które nie spadły na ziemię… Kiedy wreszcie zapuścimy korzenie?

### 00 Butler Wuthering Heights — Faust
Season 4: Clear All Cathy · Fikserzy, Wuthering Heights

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 4: Clear All Cathy                                                  |
| HP                        | 76 (+2,7 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Zatonięcie                                                                 |
| Data aktualizacji         | 20240404                                                                   |

#### Umiejętność 1 (×3): Konfiskata

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Nakłada: [Zatonięcie] 2

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

#### Umiejętność 2 (×2): Powitanie intruza

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +5 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Nakłada: [Zatonięcie] (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 5: siła starcia +1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 5: siła starcia +1  
[Przy użyciu] Jeśli [Zatonięcie] celu ma licznik co najmniej 3: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

#### Umiejętność 3 (×1): Gościnność, forma 4: Pieczęć serca

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +2 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 2  
Moneta 4: [Przy trafieniu] Jeśli cel ma efekt [Echo Dworu], nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu ma licznik co najmniej 5: moc monety +2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 2  
Moneta 4: [Przy trafieniu] Jeśli cel ma efekt [Echo Dworu], nakłada: [Zatonięcie] (licznik +3)

#### Obrona: Przygotowania do polowania

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Przygnębienie | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 10: moc monety +3

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 10: moc monety +7

#### Pasywka bojowa: Reakcja w stylu Butlera

*od ulepszenia 2; posiadane 4× Przygnębienie*

- Po wygranym starciu nakłada na cel: [Zatonięcie] 1 (3 razy na turę)

#### Pasywka bojowa: Reakcja w stylu Butlera

*od ulepszenia 4; posiadane 4× Przygnębienie*

- Po wygranym starciu nakłada na cel: [Zatonięcie] 1 (3 razy na turę)  
- Jeśli cel ma efekt [Echo Dworu], zamiast tego nakłada 3

#### Pasywka wsparcia: Trening na tamten dzień

*od ulepszenia 3; posiadane 4× Przygnębienie*

Gdy 1 sojusznik z najniższą Poczytalnością trafia cel z efektem [Zatonięcie] co najmniej 5, odzyskuje 2 pkt Poczytalności (4 razy na turę)

#### Pasywka wsparcia: Trening na tamten dzień

*od ulepszenia 4; posiadane 4× Przygnębienie*

Gdy 1 sojusznik z najniższą Poczytalnością trafia cel z efektem [Zatonięcie] co najmniej 5, odzyskuje 3 pkt Poczytalności (4 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Pozwolę sobie przeszkodzić. Oto popołudniowa herbata przygotowana przez nasz dom. Życzę miłego odpoczynku.
- **Poranne powitanie:** Na śniadanie przygotowaliśmy skromny krem custard i wino do niego. Po posiłku podamy także czarną herbatę, proszę więc delektować się spokojnie.
- **Popołudniowe powitanie:** Do tej rezydencji rzadko zagląda słońce. Zgodnie z poleceniem pani Outis mocniej rozpaliłam w piecu. Proszę podejść bliżej i się ogrzać.
- **Wieczorne powitanie:** Polecono przygotować pościel z kaczym puchem, która dobrze chroni przed chłodem. Zatem życzę spokojnej nocy. Nas wezwano na naradę w sprawie polowania.
- **Rozmowa 1:** Pani Outis wiele rozmawia z jaśnie panią w naszym imieniu. Bywa, że ta rozmowa ciągnie się bez przerwy aż do następnego dnia.
- **Rozmowa 2:** W piwnicy może być dziś… nieco głośno. Butlerzy będą zgrywać się przed polowaniem, proszę więc się nie niepokoić, gdyby dobiegał stamtąd szczęk ostrzy.
- **Rozmowa 3:** Herbatę parzymy z liści najwyższej klasy, dostarczanych przez Stowarzyszenie Devyat', w sposób, który ich zupełnie nie kruszy. To gatunek, który od pokoleń, nieprzerwanie, reprezentuje Wuthering Heights.
- **Rozmowa po synchronizacji 1:** Ach, czy było nieco głośno? Przepraszam. Tym razem nieproszony gość okazał się dość krewki… więc wyprowadzenie go sprawiło nam pewną trudność. Proszę o wyrozumiałość.
- **Rozmowa po synchronizacji 2:** Rzecz jasna, wszelkie zniszczenia i plamy powstałe przy przyjmowaniu nieproszonych gości usuną znakomici Butlerzy tej rezydencji, którzy odpowiadają wyłącznie za czystość. Pan nie musi się niczym martwić. Wszystko wróci do stanu sprzed zdarzenia.
- **Bezczynność:** …Jeśli przeszkadzam panu w rozmyślaniach, oddalę się na chwilę.
- **Synchronizacja:** …Goście, proszę tędy. Z całym szacunkiem, ci, których nie zaproszono… muszą niezwłocznie przejść procedurę opuszczenia terenu.
- **Wybór do składu:** Zawsze na wezwanie.
- **Wejście na etap:** Faust przyjmie gości.
- **Wybór w walce:** Czy coś panu nie odpowiada?
- **Rozpoczęcie ataku:** …Proszę tędy.
- **Przełamanie wroga:** Cóż za brak manier.
- **Przełamanie:** Hp…
- **Pokonanie wroga:** Proszę niezwłocznie opuścić teren.
- **Własna śmierć:** Przepraszam… pani Outis, jaśnie pani. Powierzonego mi zadania…
- **Udana próba:** To proste.
- **Nieudana próba:** Nie sądziłam, że wciąż mam braki…
- **Zwycięstwo:** Nieproszeni goście zostali obsłużeni. Do polowania w tamten dzień wciąż jednak czegoś brakuje. Uzupełnię to.
- **Zwycięstwo EX CLEAR:** Przyjęcie bez zarzutu. Z takim rozpędem… doprowadzimy do sukcesu także polowanie, które planuje Chief Butler.
- **Porażka:** Przepraszam. Wygląda na to, że w obsłudze wystąpił problem. …Następnym razem dołożę wszelkich starań, by nie przysparzać panu zmartwień.

### 000 Szef Biura MultiCrack — Faust
Season 4: Clear All Cathy [Morderstwo w Warp Expressie] · Fikserzy, Istota zespolona z maszyną, Biuro MultiCrack

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 4: Clear All Cathy [Morderstwo w Warp Expressie]                    |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Ładunek                                                                    |
| Data aktualizacji         | 20240808                                                                   |

#### Umiejętność 1 (×3): Uruchomienie 40Y-3

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zużywa: [Ładunek] (licznik 5): moc monety +1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Zużywa: [Ładunek] (licznik 5): moc monety +1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +3)

*Od ulepszenia 4:* [Przy użyciu] Zużywa: [Ładunek] (licznik 5): moc monety +2  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +3)

#### Umiejętność 2 (×2): Przepływ zwrotny ładunku

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      3 |           +4 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 5 i poniżej 10: zużywa HP równe 2 x (10 - obecny licznik efektu [Ładunek])% maks. HP, a licznik efektu [Ładunek] rośnie do 10  
[Przy użyciu] Zużywa: [Ładunek] (licznik 10): moc monety +1  
Moneta 3: Przy rezonansie 3 lub wyższym z udziałem tej umiejętności zużywa cały licznik efektu [Ładunek]; obrażenia +([Ładunek])% za każdy punkt licznika efektu [Ładunek] zużyty przez tę umiejętność (maks. 60%)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 5 i poniżej 10: zużywa HP równe 2 x (10 - obecny licznik efektu [Ładunek])% maks. HP, a licznik efektu [Ładunek] rośnie do 10  
[Przy użyciu] Zużywa: [Ładunek] (licznik 10): moc monety +1  
Moneta 3: Przy rezonansie 3 lub wyższym z udziałem tej umiejętności zużywa cały licznik efektu [Ładunek]; za każdy punkt licznika efektu [Ładunek] zużyty przez tę umiejętność obrażenia +([Ładunek] + 3)% (maks. 120%)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 5 i poniżej 10: zużywa HP równe 2 x (10 - obecny licznik efektu [Ładunek])% maks. HP, a licznik efektu [Ładunek] rośnie do 10  
[Przy użyciu] Zużywa: [Ładunek] (licznik 10): moc monety +2  
Moneta 3: Przy rezonansie 3 lub wyższym z udziałem tej umiejętności zużywa cały licznik efektu [Ładunek]; za każdy punkt licznika efektu [Ładunek] zużyty przez tę umiejętność obrażenia +([Ładunek] + 4)% (maks. 180%)

#### Umiejętność 3 (×1): Ładowanie 40Y-3

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli [Ładunek] wynosi co najmniej 2: moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek] + 4), maks. 7)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek] + 4), maks. 7)  
Moneta 4: Jeśli [Ładunek] wynosi co najmniej 3: obrażenia +4% za każdy punkt efektu [Ładunek] (maks. 20%)

*Od ulepszenia 4:* Moc monety +1 za każdy punkt efektu [Ładunek] (maks. 4)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek] + 5), maks. 8)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek] + 5), maks. 8)  
Moneta 4: Jeśli [Ładunek] wynosi co najmniej 3: obrażenia +8% za każdy punkt efektu [Ładunek] (maks. 40%)  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: Podatność na Zazdrość 1  
- Jeśli [Ładunek] wynosi co najmniej 2: dodatkowo 1

#### Obrona: Ładowanie

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Zazdrość | obrona: blok |         12 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Ładunek] (licznik +2) (2 razy na turę)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Ładunek] (licznik +4) (2 razy na turę)

#### Pasywka bojowa: Rozbiór prądem

*od ulepszenia 2; posiadane 3× Zazdrość*

Za każde łącznie zużyte w walce 10 licznika efektu [Ładunek] zyskuje: [Ładunek] 1  
Jeśli [Ładunek] wynosi co najmniej 2: obrażenia +([Ładunek] x 3)% (maks. 15%)  
  
Po zabiciu wroga ta jednostka i 1 sojusznik z najniższym licznikiem efektu [Ładunek] zyskują: [Ładunek] (licznik +[Ładunek]) (maks. 3; pierwszeństwo: sojusznicy, których umiejętności zużywają lub same dają efekt [Ładunek])

#### Pasywka bojowa: Rozbiór prądem

*od ulepszenia 4; posiadane 3× Zazdrość*

Za każde łącznie zużyte w walce 10 licznika efektu [Ładunek] zyskuje: [Ładunek] 1  
Jeśli [Ładunek] wynosi co najmniej 2: obrażenia +([Ładunek] x 3)% (maks. 15%)  
- Jeśli HP celu jest poniżej 50%: dodatkowo +([Ładunek] x 5)% (maks. 25%)  
  
Po zabiciu wroga ta jednostka i 2 sojuszników z najniższym licznikiem efektu [Ładunek] zyskują: [Ładunek] (licznik +(2 + [Ładunek])) (maks. 5; pierwszeństwo: sojusznicy, których umiejętności zużywają lub same dają efekt [Ładunek])

#### Pasywka wsparcia: Pomocniczy prąd rozbiórkowy

*od ulepszenia 3; posiadane 5× Zazdrość*

Gdy 1 sojusznik z najniższym licznikiem efektu [Ładunek] zabija wroga, zyskuje: [Ładunek] (licznik +2) (1 raz na turę; pierwszeństwo: sojusznicy, których umiejętności zużywają lub same dają efekt [Ładunek])

#### Pasywka wsparcia: Pomocniczy prąd rozbiórkowy

*od ulepszenia 4; posiadane 5× Zazdrość*

Gdy 1 sojusznik z najniższym licznikiem efektu [Ładunek] zabija wroga, zyskuje: [Ładunek] (licznik +3) (1 raz na turę; pierwszeństwo: sojusznicy, których umiejętności zużywają lub same dają efekt [Ładunek])

#### Kwestie

- **Pozyskanie Tożsamości:** Ten plan ma liczne wady, ale Faust sprawi, że z dziurawego jak sito stanie się bez skazy.
- **Poranne powitanie:** Na poranną kawę zawsze mogę wygospodarować jedną rękę. W końcu zostają mi jeszcze trzy…
- **Popołudniowe powitanie:** Jeśli płacili państwo kartą biura, proszę koniecznie oddawać paragony. Jeśli nadal będą ginąć, zmienię zasady i lunch będą państwo opłacać z własnej kieszeni.
- **Wieczorne powitanie:** Proteza nie boli, choćby pracować do zmierzchu. …Choć gdy zacznie skrzypieć, trzeba będzie oddać ją do serwisu.
- **Rozmowa 1:** Jeśli rozważa pan protezę jeszcze czegoś poza głową, polecam protezy nóg model G10 z certyfikatem Stowarzyszenia Tres. Z dobrymi nogami i pan zdoła szybko uciec, gdy zrobi się niebezpiecznie.
- **Rozmowa 2:** Bilety na pociąg Warp w obie strony opłaciłam z własnych pieniędzy. “Faust” zarezerwowała pierwszą klasę. Nadal nie wiem, czemu pierwszą, a nie drugą. Ale “Faust” zapewne wie.
- **Rozmowa 3:** Rozważałam też protezę całego ciała… ale nie byłam w stanie udźwignąć kosztów i ryzyka wymiany na lepszą, więc z niej zrezygnowałam. Zdaniem Faust bardziej efektywne jest stopniowe ulepszanie protez częściowych, które łatwo wymienić.
- **Rozmowa po synchronizacji 1:** Wielkim mieczem tych rozmiarów może władać każdy. Wystarczą pieniądze, trochę czasu na oswojenie i zaufany Warsztat, a można nim wywijać z dnia na dzień. Oczywiście jaki styl walki się z nim obierze, to już sprawa indywidualna.
- **Rozmowa po synchronizacji 2:** Ciało zastąpione protezami w większości nie czuje bólu. Dlatego my, Fikserzy z protezami, nie boimy się cierpienia ani ran. Choć kosztuje to więcej niż zwykłe leczenie.
- **Bezczynność:** Zawołać, a potem bez słowa zniknąć. Nieefektywne zachowanie.
- **Synchronizacja:** Cel zlecenia zneutralizowany. Skrupulatne przygotowania do tego zlecenia wyjazdowego znów się opłaciły.
- **Wybór do składu:** Przygotowania zakończone. Ruszajmy.
- **Wejście na etap:** Model 40Y-3 naładowany. Gotowa do walki.
- **Wybór w walce:** Zapomniał pan o planie?
- **Rozpoczęcie ataku:** Zasięg ataku potwierdzony.
- **Przełamanie wroga:** Efektywnie…
- **Przełamanie:** Ech…
- **Pokonanie wroga:** …Zneutralizowany.
- **Własna śmierć:** Jestem… ubezpieczona…
- **Udana próba:** Zgodnie z obliczeniami Faust.
- **Nieudana próba:** Wkradł się błąd, jak widzę.
- **Zwycięstwo:** Takie zwycięstwo to rzecz oczywista. Działaliśmy przecież zgodnie z wiedzą Faust.
- **Zwycięstwo EX CLEAR:** Zlecenie wykonane przed terminem. To zasługa wybitnych zdolności moich i “Faust”, ale i państwa wysiłki nie były najgorsze.
- **Porażka:** Wyprawa zakończyła się porażką. Po odwrocie trzeba wymienić uszkodzone protezy i przygotować się od nowa.

### 000 LCE E.G.O:: Gwiazda Płomiennego Kwiatu — Faust
Season 5: Oblivion [Okresowe Badania LCB] · Ekwipunek E.G.O, Limbus Company, LCE

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion [Okresowe Badania LCB]                                  |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 50% / 20%                                                                  |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20250123                                                                   |

#### Umiejętność 1 (×3): Zapłon

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10: obrażenia +10%  
[Przy użyciu] Zyskuje: [Oparzenie] 7, [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Oparzenie] 2

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10: obrażenia +10%  
[Przy użyciu] Zyskuje: [Oparzenie] 7, [Oparzenie] (licznik +1)  
[Przy użyciu] Jeśli suma własnego efektu [Oparzenie] i efektu [Oparzenie] celu wynosi co najmniej 10: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10, dodatkowo nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Oparzenie] 2

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10: obrażenia +10%  
[Przy użyciu] Zyskuje: [Oparzenie] 7, [Oparzenie] (licznik +1)  
[Przy użyciu] Moc monety +1 za każde 10 sumy własnego efektu [Oparzenie] i efektu [Oparzenie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10, dodatkowo nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Zyskuje: [Oparzenie] 2

#### Umiejętność 2 (×2): E.G.O: Gwiazda Płomiennego Kwiatu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Pycha  | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Jeśli [Oparzenie] na sobie wynosi co najmniej 10: obrażenia +10%  
[Przy użyciu] Zyskuje: [Oparzenie] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 2

*Od ulepszenia 2:* Obrażenia +10% za każde 10 efektu [Oparzenie] na sobie (maks. 20%)  
[Przy użyciu] Zyskuje: [Oparzenie] (licznik +4)  
[Przy użyciu] Jeśli suma własnego efektu [Oparzenie] i efektu [Oparzenie] celu wynosi co najmniej 4: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 3

*Od ulepszenia 4:* Obrażenia +10% za każde 10 efektu [Oparzenie] na sobie (maks. 20%)  
[Przy użyciu] Zyskuje: [Oparzenie] (licznik +4)  
[Przy użyciu] Moc monety +1 za każde 4 sumy własnego efektu [Oparzenie] i efektu [Oparzenie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu całą monetą] Nakłada: [Oparzenie] 3  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu wynosi co najmniej 15, nakłada: [Oparzenie] (licznik +2)

#### Umiejętność 3 (×1): Wiedziona ku płomieniom

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Na początku walki] Zyskuje: [Oparzenie] 7, [Oparzenie] (licznik +1)  
[Przed użyciem] Jeśli [Oparzenie] na sobie wynosi co najmniej 30, aktywuje się jako ‘Pełne zestrojenie z G.P.K. [Degradująca Korozja]’  
Obrażenia +7,5% za każde 5 efektu [Oparzenie] na sobie (maks. 30%)  
[Przy użyciu] Jeśli suma własnego efektu [Oparzenie] i efektu [Oparzenie] celu wynosi co najmniej 10: moc bazowa +1  
[Przy użyciu] Jeśli utracone HP wynosi co najmniej 30%: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3

*Od ulepszenia 4:* [Na początku walki] Zyskuje: [Oparzenie] 7, [Oparzenie] (licznik +1)  
[Przed użyciem] Jeśli [Oparzenie] na sobie wynosi co najmniej 30, aktywuje się jako ‘Pełne zestrojenie z G.P.K. [Degradująca Korozja]’  
Obrażenia +12,5% za każde 5 efektu [Oparzenie] na sobie (maks. 50%)  
[Przy użyciu] Moc bazowa +1 za każde 10 sumy własnego efektu [Oparzenie] i efektu [Oparzenie] celu (maks. 2)  
[Przy użyciu] Moc monety +1 za każde 30% utraconego HP (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3

#### Umiejętność 4 (×0): Pełne zestrojenie z G.P.K. [Degradująca Korozja]

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 1:* Po ataku tą umiejętnością ginie.  
- Jeśli podczas jej użycia HP spadnie do 1, pozostaje równe 1.  
[Przy użyciu] Obrażenia +7,5% za każde 5 efektu [Oparzenie] na sobie (maks. 30%)  
[Przy użyciu] Jeśli suma własnego efektu [Oparzenie] i efektu [Oparzenie] celu wynosi co najmniej 10: moc bazowa +1  
[Przy użyciu] Moc monety +1 za każde 30% utraconego HP (maks. 2)  
[Przed atakiem] Waga ataku +1 za każde 20% utraconego HP (maks. 2)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Obrażenia +10% za każde 20% utraconego HP (maks. 30%)

*Od ulepszenia 4:* Po ataku tą umiejętnością ginie.  
- Jeśli podczas jej użycia HP spadnie do 1, pozostaje równe 1.  
[Przy użyciu] Obrażenia +12,5% za każde 5 efektu [Oparzenie] na sobie (maks. 50%)  
[Przy użyciu] Moc bazowa +1 za każde 10 sumy własnego efektu [Oparzenie] i efektu [Oparzenie] celu (maks. 2)  
[Przy użyciu] Moc monety +1 za każde 30% utraconego HP (maks. 3)  
[Przed atakiem] Waga ataku +1 za każde 20% utraconego HP (maks. 4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Obrażenia +10% za każde 20% utraconego HP (maks. 30%)

#### Obrona: Podniosę zestrojenie z G.P.K. i zrezonuję.

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           −2 |    1 |
|          4 | Gniew   | obrona: unik |          4 |        +10 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] [Oparzenie] na sobie -5 (1 raz na turę)  
[Po udanym uniku] [Oparzenie] na sobie -5 (1 raz na turę)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 10: moc monety +3  
[Przy użyciu] [Oparzenie] na sobie -5 (1 raz na turę)  
[Po udanym uniku] [Oparzenie] na sobie -5 (1 raz na turę)

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 1*

Obrażenia od efektu [Oparzenie] nie wywołują przełamania ani nie obniżają HP poniżej 1.

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 2*

Obrażenia od efektu [Oparzenie] nie wywołują przełamania ani nie obniżają HP poniżej 1.

#### Pasywka bojowa: Ćma lgnąca do ognia

*od ulepszenia 2; posiadane 3× Gniew*

Jeśli na początku walki utracone HP wynosi co najmniej 80%, a [Oparzenie] jest poniżej 30, zyskuje: [Oparzenie] do wartości 30. (1 raz na etap)  
  
Na koniec tury za każde 6 efektu [Oparzenie] na sobie zyskuje na następną turę: [Wzrost Poziomu Ataku] 1 (maks. 5)  
  
Po śmierci:  
- Nakłada na wszystkich wrogów: [Oparzenie] 2. Rozdziela między nich własny efekt [Oparzenie] (maks. 3 na wroga)  
- Zyskuje po 2 zasoby E.G.O z 2 najsłabiej zgromadzonych typów  
  
Jeśli śmierć następuje wskutek umiejętności ‘Pełne zestrojenie z G.P.K. [Degradująca Korozja]’, efekt jest wzmocniony:  
- Nakłada na wszystkich wrogów: [Oparzenie] 3. Rozdziela między nich własny efekt [Oparzenie] (maks. 5 na wroga)  
- Zyskuje po 2 zasoby E.G.O z 2 najsłabiej zgromadzonych typów  
- Jeśli [Oparzenie] na sobie ma co najmniej 30, nakłada na 1 jednostkę wchodzącą z rezerwy: [Wzrost Poziomu Ataku] 3

#### Pasywka wsparcia: Resztki żaru

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 sojusznik z najniższą Poczytalnością nakłada efekt [Oparzenie] efektem trafienia umiejętności podstawowej, nakłada dodatkowo: [Oparzenie] 2 (maks. 3 razy)  
- Jeśli [Oparzenie] celu tego ciosu wynosi co najmniej 30, zamiast tego nakłada: [Oparzenie] (licznik +1) (maks. 3 razy)

#### Kwestie

- **Pozyskanie Tożsamości:** Zagrożenie bojowe ze strony obiektu dość wysokie, jednak z uwzględnieniem skłonności do samozniszczenia w określonych sytuacjach… Ćma Płomiennego Kwiatu, ostateczna klasyfikacja: WAW-5.
- **Poranne powitanie:** Na przedpołudnie zaplanowano sprawdzenie skali postępu Zniekształceń, kontrolę liczebności Peccatula i prace przy izolacji Anomalii. Dzisiejszy dzień również zapowiada się dość pracowicie.
- **Popołudniowe powitanie:** Zespół After z Działu Sprzątania pochwycił nową Anomalię. Jest w drodze. Porę obiadową… lepiej będzie przeznaczyć na badania nad nową Anomalią.
- **Wieczorne powitanie:** Panie Yi Sangu, zapał jest godny pochwały, ale zbyt późne kładzenie się spać źle wpływa na efektywność badań. LCE stawia na to, by badacze wychodzili o czasie… Cóż. Najwyraźniej to i tak na nic. C-chwileczkę, proszę nie gasić światła. Jeszcze…
- **Rozmowa 1:** Hm. Gdyby kryterium były kompetencje, głównym badaczem LCE powinna być Faust. Po prostu… to nie jest miejsce dla mnie takiej, jaka jestem teraz.
- **Rozmowa 2:** Do Zniekształceń czy Anomalii, o ile nie jest się geniuszem miary Faust, nie należy podchodzić z samą statystyką i teorią. Potrzeba intuicji, która odczytuje prądy czasu, zapału do nauki… i odrobiny szczęścia.
- **Rozmowa 3:** Od Enkefaliny pozyskiwanej w postaci PE-Boxów po badaczy wywodzących się z upadłych filii… Śmiało można rzec, że LCE jest faktycznym spadkobiercą Lobotomy Corporation. Na razie mamy dość pracy z podążaniem jej śladem, ale niebawem nadejdzie dzień, gdy ją wyprzedzimy.
- **Rozmowa po synchronizacji 1:** Skrzydła nie są częścią ludzkiego ciała, więc przy pierwszych lotach w tym E.G.O nie obyło się bez wielu prób i błędów. Gdy o tym myślę… sufit w sektorze eksperymentalnym mógłby być nieco wyżej.
- **Rozmowa po synchronizacji 2:** Badacze, którzy zebrali się w LCE, w większości przybyli w pogoni za nową wiedzą. Niczym rój ciem zwabionych światłem. Faust też. Może i to E.G.O przydzielono jej z tego samego powodu.
- **Bezczynność:** …Jeśli zakończył pan obserwację, zalecam wyłączyć terminal.
- **Synchronizacja:** Kto, zwabiony migotliwym ogniem, podejdzie bliżej, spłonie bez śladu.
- **Wybór do składu:** Jaki to eksperyment tym razem?
- **Wejście na etap:** Typ obiektu potwierdzony.
- **Wybór w walce:** Proszę nie podchodzić. Ten płomień może się rozprzestrzenić dowolnie daleko.
- **Rozpoczęcie ataku:** Przystępuję do represji obiektu.
- **Przełamanie wroga:** Rozpad formy potwierdzony.
- **Przełamanie:** Hn…
- **Pokonanie wroga:** Obiekt. Spopielony.
- **Własna śmierć:** Ten eksperyment… się nie powiedzie…
- **Udana próba:** Eksperyment udany. Wynik zgodny z przewidywaniami.
- **Nieudana próba:** …Wykryto zmienną. Potrzebna będzie nowa hipoteza.
- **Zwycięstwo:** Koniec eksperymentu. Brak postępu względem wcześniejszych badań. To nie porażka, ale nie można też mówić o sukcesie.
- **Zwycięstwo EX CLEAR:** Stopień zespolenia z E.G.O w normie. Wyodrębnianie wzorców zachowań obiektu zakończone. Przy takim wyniku można przejść do kolejnych badań.
- **Porażka:** …Uszkodzenie E.G.O::Gwiazda Płomiennego Kwiatu: 70%. Dalsze prowadzenie eksperymentu niemożliwe. Ten eksperyment… wymaga nieco więcej przygotowań.

### 000 Wataha Heishou - Przodownik Gałęzi Mao — Faust
Season 6: Zàng Huā Yín · Heishou, Przodownik Heishou, Wataha Heishou - Gałąź Mao, H Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 6: Zàng Huā Yín                                                     |
| HP                        | 76 (+3,19 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20250522                                                                   |

#### Umiejętność 1 (×3): Błyskawiczny krok [瞬步]

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)

*Od ulepszenia 4:* Jeśli własna szybkość jest o co najmniej 3 większa niż szybkość celu: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)

#### Umiejętność 2 (×2): Utoruję drogę, mój panie.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +6 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: Jeśli cel ma efekt [Wyrok [Pęd]] lub [Wyrok [Rozłam]]: obrażenia +30%

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: Jeśli cel ma efekt [Wyrok [Pęd]] lub [Wyrok [Rozłam]]: obrażenia +30%

*Od ulepszenia 4:* Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x wartość efektu [Ostrze Gwiazdy Dociekań Niebios] na sobie)% (maks. 50%)  
Jeśli własna szybkość jest o co najmniej 3 większa niż szybkość celu: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: Jeśli cel ma efekt [Wyrok [Pęd]] lub [Wyrok [Rozłam]]: obrażenia +50%

#### Umiejętność 3 (×1): Bez śladu dla oczu i uszu.

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Cięcie |          5 |         +3 |      3 |           +3 |    1 |
|          4 | Obżarstwo | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Jeśli własna szybkość jest o co najmniej 2 większa niż szybkość celu: moc monety +1  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przed użyciem] Jeśli [Ostrze Gwiazdy Dociekań Niebios] wynosi co najmniej 10, aktywuje się jako ‘Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur’  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: Przy szybkości co najmniej 10: obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 3: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)

*Od ulepszenia 4:* Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Im większa przewaga szybkości nad celem, tym większa moc monety (+1 za każde 2 pkt różnicy; maks. 2)  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przed użyciem] Jeśli [Ostrze Gwiazdy Dociekań Niebios] wynosi co najmniej 10, aktywuje się jako ‘Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur’  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15: moc monety +1  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: Przy szybkości co najmniej 10: obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 3: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Wyrok [Pęd]]

#### Umiejętność 4 (×0): Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur [雲解顯現]

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Cięcie |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżarstwo | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Jeśli własna szybkość jest o co najmniej 2 większa niż szybkość celu: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15: moc monety +1  
[Przy użyciu] Przy szybkości co najmniej 10 zyskuje: [Oddech] 20; jeśli [Oddech] na sobie ma licznik poniżej 4, uzupełnia [Oddech] (licznik do 4)  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po ataku] Zużywa: [Ostrze Gwiazdy Dociekań Niebios] 10  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Rozłam]]  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: Przy szybkości co najmniej 10: obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 3: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Wyrok [Rozłam]]

*Od ulepszenia 4:* Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Im większa przewaga szybkości nad celem, tym większa moc monety (+1 za każde 2 pkt różnicy; maks. 2)  
[Przy użyciu] Za każde 10 punktów efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Przy szybkości co najmniej 10 zyskuje: [Oddech] 20; jeśli [Oddech] na sobie ma licznik poniżej 4, uzupełnia [Oddech] (licznik do 4)  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po ataku] Zużywa: [Ostrze Gwiazdy Dociekań Niebios] 10  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Rozłam]]  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: Przy szybkości co najmniej 10: obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 3: [Przy trafieniu] Przy szybkości co najmniej 10: ponowne użycie monety (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Wyrok [Rozłam]]  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Wyrok [Pęd]]

#### Obrona: Wedle rozkazu.

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przy użyciu] Za każde łącznie utracone w tej walce 10% HP poziom ataku tej umiejętności +1 (maks. 6; liczone od maks. HP w chwili aktywacji)  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przy użyciu] Za każde łącznie utracone w tej walce 10% HP poziom ataku tej umiejętności +1 (maks. 6; liczone od maks. HP w chwili aktywacji)  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Przy użyciu] Im większa przewaga szybkości nad celem, tym większa moc bazowa (+1 za każde 2 pkt różnicy; maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

#### Obrona: Błyskawiczna osłona [超速護衛]

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: blok |          4 |         +8 |      1 |           +2 |    1 |
|          4 | Obżarstwo | obrona: blok |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
Umiejętność tylko dla efektu [Osłanianie]  
[Przed użyciem] Jeśli [Ostrze Gwiazdy Dociekań Niebios] wynosi co najmniej 10, aktywuje się jako ‘Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur’  
[Przy użyciu] Za każde łącznie utracone w tej walce 10% HP poziom obrony tej umiejętności +1 (maks. 6; liczone od maks. HP w chwili aktywacji)  
[Przy użyciu] Do końca tej umiejętności obrażenia nie wprowadzają w stan przełamania  
[Przy użyciu] Zyskuje: [Ochrona] 2 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
Umiejętność tylko dla efektu [Osłanianie]  
[Przed użyciem] Jeśli [Ostrze Gwiazdy Dociekań Niebios] wynosi co najmniej 10, aktywuje się jako ‘Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur’  
[Przy użyciu] Za każde łącznie utracone w tej walce 10% HP poziom obrony tej umiejętności +1 (maks. 6; liczone od maks. HP w chwili aktywacji)  
[Przy użyciu] Do końca tej umiejętności obrażenia nie wprowadzają w stan przełamania  
[Przy użyciu] Zyskuje: [Ochrona] 2 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

#### Obrona: 1021207

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | obrona: kontra |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżarstwo | obrona: kontra |          5 |         +4 |      3 |           +4 |    1 |

#### Pasywka bojowa: Gwiazda Dociekań Niebios [天究星]

*od ulepszenia 1*

Gdy wartość efektu [Wyrok [Rozłam]] spadnie do 0 i efekt zniknie, nakłada: [Znak Rozpadu]

#### Pasywka bojowa: 1021202

*od ulepszenia 1*



#### Pasywka bojowa: Gwiazda Dociekań Niebios [天究星]

*od ulepszenia 2*

Gdy wartość efektu [Wyrok [Rozłam]] spadnie do 0 i efekt zniknie, nakłada: [Znak Rozpadu]

#### Pasywka bojowa: Mutacja Heishou [Mao] / Przodownik Gałęzi Mao

*od ulepszenia 2; posiadane 5× Obżarstwo*

Jeśli własna szybkość jest większa niż szybkość celu: zadawane obrażenia +2% za każdy punkt różnicy szybkości (maks. 10%)  
  
Każdorazowo, gdy sojusznik w walce wywoła efekt Wyroku, zyskuje: [Ostrze Gwiazdy Dociekań Niebios] 1 (maks. 5 razy na turę)  
- Jeśli wywoła go ta jednostka, zyskuje dodatkowo: [Ostrze Gwiazdy Dociekań Niebios] 1  
Po aktywacji efektu [Osłanianie] zyskuje: [Ostrze Gwiazdy Dociekań Niebios] 5

#### Pasywka bojowa: 1021202

*od ulepszenia 2*



#### Pasywka wsparcia: Błyskawiczne ostrze [快刀]

*od ulepszenia 3; rezonans 4× Obżarstwo*

Gdy najszybszy sojusznik zada obrażenia od efektu [Rozerwanie], zyskuje na następną turę: [Wzrost Poziomu Ataku] 1 (maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Ta odpowiedź wystarczy, mój panie.
- **Poranne powitanie:** Oto wynik zadania powierzonego ubiegłej nocy. Wszystko spełniło się zgodnie z wolą.
- **Popołudniowe powitanie:** Nie od razu pojmę wszystkie nauki mojego pana, lecz zanim zajdzie słońce, uczynię je swoimi. Faust jest w tym biegła.
- **Wieczorne powitanie:** Moja racja bytu to znikać wraz z nocnym blaskiem księżyca. Lecz jeśli mój pan mnie wezwie, stanę przy nim, gdy księżyc skryje się za chmurą.
- **Rozmowa 1:** Na cóż się zdaje uczenie się i pytanie? Był czas, gdy się nad tym głowiłam. Gdyby nie mój pan… wciąż żyłabym nie jako Faust, lecz jako zwykły pospolity człowiek.
- **Rozmowa 2:** Heishou może być tylko narzędziem, ale Faust nie. I jako Heishou z Gałęzi Mao, i jako członkini Małego Palca… odzyskawszy imię, jestem wiernym mieczem mojego pana i pilną uczennicą.
- **Rozmowa 3:** Łączenie się z Gesellschaft jest… konieczne, lecz niechętnie to czynię. Oni wciąż chcą mi coś przekazać, a mnie i tak trzeba czasu, by przetrawić nauki mojego pana. Lecz w imię nauki trzeba znieść i odrobinę niechęci.
- **Rozmowa po synchronizacji 1:** Objawienie Morza Chmur. Mój pan powierzył mi cugle, więc Mao mają natychmiast iść za mną.
- **Rozmowa po synchronizacji 2:** Mój pan wielokrotnie powtarzał, że prawy człowiek nie stawia siły na pierwszym miejscu. Ale… jeśli nawet ja, u której miecz wyprzedza słowa, zmierzam ku prawości, czyż i to nie jest Drogą?
- **Bezczynność:** Nie żywię urazy ani pożądliwości, więc i ja jestem chyba jedną ze szlachetnych osób. Mój panie… proszę się nie śmiać.
- **Synchronizacja:** Pojęłam, jaką wolę mój pan chce spełnić. Teraz pozostaje tylko szybko wcielić tę prawość w czyn.
- **Wybór do składu:** Jeśli to dla ustanowienia prawości.
- **Wejście na etap:** Przodowniczka wyrusza.
- **Wybór w walce:** Proszę rozkazywać bez wahania.
- **Rozpoczęcie ataku:** Nie można się sprzeciwić. Nie powstrzymacie mnie.
- **Przełamanie wroga:** Daremne.
- **Przełamanie:** …Doprawdy.
- **Pokonanie wroga:** Teraz się opamiętaj.
- **Własna śmierć:** …Proszę poprawić mi kapelusz. Tak. To… wystarczy…
- **Udana próba:** Czasem miecz rozwiązuje problem.
- **Nieudana próba:** Nie rozpoznałam układu sił.
- **Zwycięstwo:** Nigdy nie ma końca bez jednej skazy. Lecz jeśli dąży się, by się do niego zbliżyć, problemu też nie będzie.
- **Zwycięstwo EX CLEAR:** Dziś nie miałam się czego wstydzić. Przyłożyłam rękę do ustanowienia prawości, więc jutro będę mogła żyć z podniesionym czołem.
- **Porażka:** …Czym to się różni od dawnych dni, gdy byłam pospolitym człowiekiem? …Wstyd mi przed wschodzącym słońcem.

### 000 Wschodnia Sekcja 3 Stowarzyszenia Shi — Faust
Standard · Fikserzy, Stowarzyszenie Shi

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 60 (+2,82 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 50% / 20%                                                            |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Krwawienie, Oddech                                                         |
| Data aktualizacji         | 20251009                                                                   |

#### Umiejętność 1 (×3): Rozcięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Oddech] na sobie + [Krwawienie] celu wynosi co najmniej 4: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Oddech] na sobie + [Krwawienie] celu wynosi co najmniej 4: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2

#### Umiejętność 2 (×2): Zajęcie pozycji

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: obrażenia +11% (maks. 44%)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 2

*Od ulepszenia 2:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oddech] na sobie i [Krwawienie] celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: obrażenia +11% (maks. 44%)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 2

*Od ulepszenia 4:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oddech] na sobie i [Krwawienie] celu: siła starcia +1 (maks. 4)  
[Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: obrażenia +11% (maks. 44%)  
[Przy użyciu] Za każdy zużyty punkt efektu [Strzała - Shi]: obrażenia +11% (maks. 44%)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2

#### Umiejętność 3 (×1): Lśniący łuk

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          4 |         +2 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oddech] na sobie i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: obrażenia +11% (maks. 44%)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 1: [Przy trafieniu krytycznym] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 4: [Przy trafieniu krytycznym] Nakłada na następną turę: [Spadek Poziomu Obrony] 1 (1 raz na turę)

*Od ulepszenia 4:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oddech] na sobie i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: obrażenia +11% (maks. 44%)  
[Przy użyciu] Za każdy zużyty punkt efektu [Strzała - Shi]: obrażenia +11% (maks. 44%)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 1: [Przy trafieniu krytycznym] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 4: [Przy trafieniu krytycznym] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)

#### Umiejętność 4 (×0): Lśnienie łuku

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* [Wyklucza starcie]  
Efekty zewnętrzne nie pozwalają użyć jej ponownie  
Za każdy pkt efektu [Namierzanie Celu]: obrażenia +24% (maks. 72%)  
Za każdy pkt efektu [Namierzanie Celu]: obrażenia krytyczne +24% (maks. 72%)  
- Jeśli [Namierzanie Celu] wynosi 4: zamiast dwóch powyższych efektów obrażenia krytyczne +444%  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 4: moc bazowa +2  
[Przy użyciu] Za każdy pkt efektu [Namierzanie Celu]: moc monety +2 (maks. 4)  
[Przy użyciu] Za każdy pkt efektu [Namierzanie Celu] zyskuje: [Oddech] 5  
[Po ataku] [Oddech]: -([Namierzanie Celu] x 5)  
[Po ataku] Usuwa: [Postawa Snajperska], usuwa: [Namierzanie Celu]  
Moneta 1: [Przy trafieniu] Nakłada: [Utkwiona Strzała] 1; po udanym nałożeniu [Strzała - Shi] -1  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: [Kres Życia] 1

*Od ulepszenia 4:* [Wyklucza starcie]  
Efekty zewnętrzne nie pozwalają użyć jej ponownie  
Za każdy pkt efektu [Namierzanie Celu]: obrażenia +48% (maks. 144%)  
Za każdy pkt efektu [Namierzanie Celu]: obrażenia krytyczne +48% (maks. 144%)  
- Jeśli [Namierzanie Celu] wynosi 4: zamiast dwóch powyższych efektów obrażenia krytyczne +444%  
[Przy użyciu] Za każde 4 punkty efektu [Oddech] na sobie: moc bazowa +2 (maks. 10)  
[Przy użyciu] Za każdy pkt efektu [Namierzanie Celu]: moc monety +4 (maks. 10)  
[Przy użyciu] Za każdy pkt efektu [Namierzanie Celu] zyskuje: [Oddech] 5  
[Po ataku] [Oddech]: -(([Namierzanie Celu] - 1) x 5)  
[Po ataku] Usuwa: [Postawa Snajperska], usuwa: [Namierzanie Celu]  
Moneta 1: [Przy trafieniu] Nakłada: [Utkwiona Strzała] 1; po udanym nałożeniu [Strzała - Shi] -1  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: [Kres Życia] 1  
Moneta 1: [Po zabiciu wroga trafieniem krytycznym] Zyskuje: [Oddech] (licznik +4)

#### Obrona: Rozłożenie łukoostrza

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |
|          3 | Żądza   | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |

*Od ulepszenia 3:* Jeśli nie ma na sobie efektu [Strzała - Shi], aktywuje się jako ‘Unik’  
  
[Na początku walki] Jeśli planowane jest użycie umiejętności ‘Lśnienie łuku’, zmienia się w ‘Unik’  
[Na początku walki] Jeśli ma na sobie efekt [Postawa Snajperska], zyskuje na tę turę Tarczę równą (36 / wartość efektu [Namierzanie Celu]) (1 raz na turę)  
  
[Na koniec tury] Jeśli ma na sobie efekt [Postawa Snajperska] i w tej turze nie użyto umiejętności ataku, zyskuje na następną turę: [Namierzanie Celu] 1 (1 raz na turę)  
[Na koniec tury] Jeśli nie ma na sobie efektu [Postawa Snajperska], a [Strzała - Shi] wynosi co najmniej 1, zyskuje na następną turę: [Postawa Snajperska], [Namierzanie Celu] 1 (1 raz na turę)

*Od ulepszenia 4:* Jeśli nie ma na sobie efektu [Strzała - Shi], aktywuje się jako ‘Unik’  
  
[Na początku walki] Jeśli planowane jest użycie umiejętności ‘Lśnienie łuku’, zmienia się w ‘Unik’  
[Na początku walki] Jeśli ma na sobie efekt [Postawa Snajperska], zyskuje na tę turę Tarczę równą (60 / wartość efektu [Namierzanie Celu]) (1 raz na turę)  
  
[Na koniec tury] Jeśli ma na sobie efekt [Postawa Snajperska] i w tej turze nie użyto umiejętności ataku, zyskuje na następną turę: [Namierzanie Celu] 1 (1 raz na turę)  
[Na koniec tury] Jeśli nie ma na sobie efektu [Postawa Snajperska], a [Strzała - Shi] wynosi co najmniej 1, zyskuje na następną turę: [Postawa Snajperska], [Namierzanie Celu] 1 (1 raz na turę)

#### Obrona: Unik

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: unik |          4 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Po udanym uniku] Zyskuje: [Oddech] (licznik +1) (2 razy na turę)

*Od ulepszenia 4:* [Po udanym uniku] Zyskuje: [Oddech] (licznik +1) (3 razy na turę)

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 2; posiadane 3× Żądza*

Jeśli [Strzała - Shi] na sobie wynosi 4: gdy zyskuje moc efektu [Oddech] z efektów podstawowych umiejętności ataku, zyskuje też: [Oddech] (licznik +1) (2 razy na walkę; limit odnawia się, gdy [Strzała - Shi] spadnie do 3)  
Po użyciu umiejętności ‘Lśnienie łuku’ przy [Namierzanie Celu] co najmniej 2 zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 1

#### Pasywka bojowa: Strzał snajperski - łuk

*od ulepszenia 3*

Jeśli ma na sobie efekt [Postawa Snajperska], na początku walki używa podstawowej umiejętności ataku z pierwszego od lewej slotu jako ‘Lśnienie łuku’.  
- Jeśli przy aktywacji tego efektu [Namierzanie Celu] ma maks. wartość, a w panelu sterowania i rezerwowych slotach umiejętności nie ma Umiejętności 3,   
umiejętność obronna z pierwszego od lewej slotu liczy się jako Umiejętność 3 i zmienia się w ‘Lśnienie łuku’  
  
Zależnie od użytej podstawowej umiejętności ataku działa jeden z efektów (typ grzechu zgodny z użytą umiejętnością)  
- Umiejętność 1: moc bazowa +1, obrażenia +11%  
- Umiejętność 2: moc bazowa +1, moc monety +1, obrażenia +22%  
- Umiejętność 3: moc bazowa +4, moc monety +4, obrażenia +44%  
  
* Jeśli walka rozpoczyna się z założoną umiejętnością E.G.O, [Postawa Snajperska] znika i ‘Lśnienie łuku’ nie zostaje użyte.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 3; posiadane 3× Żądza*

Jeśli [Strzała - Shi] na sobie wynosi 4: gdy zyskuje moc efektu [Oddech] z efektów podstawowych umiejętności ataku, zyskuje też: [Oddech] (licznik +1) (2 razy na walkę; limit odnawia się, gdy [Strzała - Shi] spadnie do 3)  
Po użyciu umiejętności ‘Lśnienie łuku’ przy [Namierzanie Celu] co najmniej 2 zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 1

#### Pasywka bojowa: Strzał snajperski - łuk

*od ulepszenia 4*

Jeśli ma na sobie efekt [Postawa Snajperska], na początku walki używa podstawowej umiejętności ataku z pierwszego od lewej slotu jako ‘Lśnienie łuku’.  
- Jeśli przy aktywacji tego efektu [Namierzanie Celu] ma maks. wartość, a w panelu sterowania i rezerwowych slotach umiejętności nie ma Umiejętności 3,   
umiejętność obronna z pierwszego od lewej slotu liczy się jako Umiejętność 3 i zmienia się w ‘Lśnienie łuku’  
  
Zależnie od użytej podstawowej umiejętności ataku działa jeden z efektów (typ grzechu zgodny z użytą umiejętnością)  
- Umiejętność 1: moc bazowa +1, obrażenia +11%  
- Umiejętność 2: moc bazowa +1, moc monety +1, obrażenia +22%  
- Umiejętność 3: moc bazowa +4, moc monety +4, obrażenia +44%  
  
* Jeśli walka rozpoczyna się z założoną umiejętnością E.G.O, [Postawa Snajperska] znika i ‘Lśnienie łuku’ nie zostaje użyte.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 4; posiadane 3× Żądza*

Jeśli [Strzała - Shi] na sobie wynosi 4: gdy zyskuje moc efektu [Oddech] z efektów podstawowych umiejętności ataku, zyskuje też: [Oddech] (licznik +1) (3 razy na walkę; limit odnawia się, gdy [Strzała - Shi] spadnie do 3)  
Po użyciu umiejętności ‘Lśnienie łuku’ przy [Namierzanie Celu] co najmniej 2 zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 2

#### Pasywka wsparcia: W sam środek tarczy

*od ulepszenia 3; rezonans 4× Żądza*

Na koniec tury nakłada na następną turę: [Wzrost Obrażeń od Przebicia] 1 na 1 sojusznika, który w tej walce nałożył na wrogów najwięcej mocy efektu [Krwawienie] umiejętnościami i pasywkami (łącznie z umiejętnościami E.G.O; przy równej ilości nałożonego efektu [Krwawienie] decyduje wcześniejsza pozycja w składzie; nie aktywuje się, jeśli w tej turze nikt nie nałożył mocy efektu [Krwawienie])

#### Kwestie

- **Pozyskanie Tożsamości:** Deszcz zacina, zamęt; w zaułkach śpieszne kroki. …I one już ucichły.
- **Poranne powitanie:** Że Stowarzyszenie pracuje wyłącznie nocą, to tylko plotka. Szukamy po prostu pory stosownej dla celu. Istniejemy także pomiędzy wątłym światłem a zapachem świtu.
- **Popołudniowe powitanie:** Może zrobi pan sobie chwilę przerwy na herbatę? Nawet w natłoku pracy odpoczynek jest ważny. Kto przeoczy tę drobną prawdę… prędzej czy później chybi życia, którego chybić nie powinien.
- **Wieczorne powitanie:** Noc zapadła głęboko. Proszę bez potrzeby nie wychodzić i odpocząć. …O tej porze Faust wolałaby spotykać tylko jeden rodzaj istot. Ruchome cele.
- **Rozmowa 1:** Na skrytobójstwo nie ma jednej właściwej recepty. Miecz, strzała, a nawet kamień leżący na ziemi mogą być znakomitym narzędziem. Każdy oddział dobiera i stosuje broń stosownie do swoich warunków. U nas tak się składa, że jest to łukomiecz.
- **Rozmowa 2:** Czy podaż nie jest zbyt mała wobec popytu… Faust myśli podobnie. W Mieście, niczym ta ulewa, sypie się gradem uraz. …Tym bardziej nic nie poradzić na to, że tych, którzy potrafią wykonać tę pracę, jest niewielu.
- **Rozmowa 3:** Strzała wypuszczona prawidłowo zawsze trafia. Jeśli nie trafiła, znaczy to, że strzelec żywił wobec celu zbędne uczucia. Cel nie ma twarzy, wspomnień, rodziny ani przyjaciół. Kto by to wszystko w nim dostrzegał, ten do tej pracy się nie nadaje.
- **Rozmowa po synchronizacji 1:** W Mieście pełnym wszelkich nierówności jedno jest pewne: śmierć przychodzi do wszystkich po równo. Do żebraka klęczącego na mokrej ziemi… i do lichwiarza, który patrzy na niego z góry i wrzeszczy na całe gardło. …Dwa zlecenia wykonane.
- **Rozmowa po synchronizacji 2:** Są oczywiście miejsca, gdzie łuk się nie sprawdza. Wtedy po prostu tnę tym ostrzem. Z zabójcą, który swobodnie walczy i z bliska, i z daleka… trudno sobie poradzić.
- **Bezczynność:** …Posłucha pan razem ze mną?
- **Synchronizacja:** Nałożyć strzałę, wypuścić. Wtedy w celu powstaje dziura i cel wkrótce pada. Prosta praca, nic więcej. Pudło nie może się zdarzyć.
- **Wybór do składu:** Wyznaczono cel?
- **Wejście na etap:** Uchiokoshi.
- **Wybór w walce 1:** Czekam na właściwą chwilę.
- **Wybór w walce 2:** …Celuję.
- **Rozpoczęcie ataku:** Niech pochłonie cię szum deszczu.
- **Przełamanie wroga:** Przeszyte płuco.
- **Przełamanie:** Hm…
- **Pokonanie wroga:** Trafiony.
- **Własna śmierć:** Równość dosięgła… i mnie. Nic więcej.
- **Udana próba:** Dla zabójcy to zbyt elementarne.
- **Nieudana próba:** …Za wysoko trzymałam łuk.
- **Zwycięstwo:** Zlecenie wykonane. Szkoda, że na koniec musiałam przejść do walki wręcz… ale jak zawsze obyło się bez świadków.
- **Zwycięstwo EX CLEAR:** Wśród strug ulewy spadającej z nieba kryły się strzały. Zginęli, nie wiedząc nawet, skąd spadł na nich ten grad. Taka jest sztuka zabijania Wschodu.
- **Porażka:** Walczyłam, karmiąc cięciwę własną krwią… lecz nie sprzyjała mi ani okazja, ani szczęście. Niewykonane zlecenie to śmierć… Poślizgnęłam się na granicy śmierci, więc tu dokonam żywota…

### 000 Prozelita Wskaziciela: [Karteczka] — Faust
Season 7: Kumo no ito · oti on akA · Palce, Wskaziciel

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 57 (+2,69 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +1                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Oddech, Zatonięcie                                                         |
| Data aktualizacji         | 20251231                                                                   |

#### Umiejętność 1 (×3): Niezawodnie, jak żąda Nakaz

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Jeśli ma efekt [Znak Nakazu]: obrażenia +10%  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 2:* Jeśli ma efekt [Znak Nakazu]: obrażenia +10%  
Jeśli [Oddech] na sobie + [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 4:* Jeśli ma efekt [Znak Nakazu]: siła starcia +1, obrażenia +20%  
[Oddech] na sobie + [Zatonięcie] celu: moc monety +1 za każde 6 (maks. 2)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] 1

#### Umiejętność 2 (×2): Wykonuję Nakaz i znów wykonuję

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Jeśli ma efekt [Znak Nakazu]: siła starcia +1  
[Przy użyciu] Zyskuje: [Oddech] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 2:* Jeśli ma efekt [Znak Nakazu]: siła starcia +1  
Jeśli [Oddech] na sobie + [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] 3, zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 4:* Jeśli ma efekt [Znak Nakazu]: moc końcowa +1  
[Oddech] na sobie + [Zatonięcie] celu: moc monety +1 za każde 6 (maks. 2)  
[Przy użyciu] Zyskuje: [Oddech] 3, zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] (licznik +2)

#### Umiejętność 3 (×1): Zgodnie z Nakazem zlikwiduję cię.

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Przygnębienie | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli ma efekt [Znak Nakazu]: obrażenia krytyczne +20%  
Jeśli [Oddech] na sobie + [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
[Na początku walki] Jeśli [Błogosławieństwo Nakazu] wynosi co najmniej 6, wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: Za każdy pkt efektu [Błogosławieństwo Nakazu]: obrażenia +2,5% (maks. 20%)  
- Jeśli [Błogosławieństwo Nakazu] wynosi 9: zamiast tego obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] (licznik +2)

*Od ulepszenia 4:* Jeśli ma efekt [Znak Nakazu]: moc końcowa +1, obrażenia krytyczne +30%  
[Oddech] na sobie + [Zatonięcie] celu: moc monety +1 za każde 6 (maks. 2)  
[Na początku walki] Jeśli [Błogosławieństwo Nakazu] wynosi co najmniej 6, wszystkie monety zmieniają się: [Niezniszczalna Moneta] i obrażenia +30%  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
- Zyskuje Oddech o wartości ([Błogosławieństwo Nakazu]/3) (z zaokrągleniem w dół)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: Za każdy pkt efektu [Błogosławieństwo Nakazu]: obrażenia +5% (maks. 40%)  
- Jeśli [Błogosławieństwo Nakazu] wynosi 9: zamiast tego obrażenia +60%  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada: [Zatonięcie] (licznik +3)

#### Obrona: Tkanina utkana z Nakazów nadanych przez Nakaz

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |          3 |         +2 |      3 |           +2 |    1 |
|          4 | Przygnębienie | obrona: kontra |          3 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Za każde 3 pkt efektu [Błogosławieństwo Nakazu]: moc końcowa +1 (maks. 3)  
[Na początku walki] Zyskuje Tarczę równą 10% maks. HP (1 raz na turę)  
- Za każde 5 pkt efektu [Karma] Tarcza z tego efektu jest mniejsza o 1%; jeśli [Karma] wynosi co najmniej 50, nie zyskuje Tarczy  
[Przy użyciu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 4:* Za każde 3 pkt efektu [Błogosławieństwo Nakazu]: moc końcowa +1, obrażenia +10% (odpowiednio maks. 3, maks. 30%)  
[Na początku walki] Zyskuje Tarczę równą 15% maks. HP (1 raz na turę)  
- Za każde 5 pkt efektu [Karma] Tarcza z tego efektu jest mniejsza o 1,5%; jeśli [Karma] wynosi co najmniej 50, nie zyskuje Tarczy  
[Przy użyciu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1

#### Pasywka bojowa: Nakaz przekazany na karteczkach

*od ulepszenia 1*

Na początku tury:  
- Zależnie od wartości efektu [Błogosławieństwo Nakazu] na sobie zyskuje: [Nakaz [Karteczka] I] / [Nakaz [Karteczka] II] / [Nakaz [Karteczka] III] /[Nakaz [Karteczka] IV]  
- Nakłada na 1 losowego wroga: [Cel Nakazu] (w skupionej walce: na część)  
- Nakłada na własne podstawowe umiejętności ataku w panelu sterowania: [Znak Nakazu] (1 na slot, maks. 2)  
· Jeśli [Błogosławieństwo Nakazu] wynosi co najmniej 6: najpierw na Umiejętność 3  
- W stanie przełamania, unieruchomienia, paniki lub Korozji E.G.O powyższe efekty i wykonanie efektu [Nakaz] nie mają zastosowania

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 1*

Jeśli w tej turze nastąpiło wykonanie efektu [Nakaz]:  
na koniec tury odzyskuje 4 pkt Poczytalności i zyskuje: [Błogosławieństwo Nakazu] 1 (1 raz na turę)  
- Jeśli przy wykonywaniu efektu [Nakaz] główny cel ma efekt [Cel Nakazu]:  
zamiast tego odzyskuje 8 pkt Poczytalności i zyskuje: [Błogosławieństwo Nakazu] 3  
  
Jeśli w tej turze bez wykonania efektu [Nakaz]:  
na koniec tury zyskuje: [Karma] 5  
- Jeśli [Błogosławieństwo Nakazu] wynosi 9, nie zyskuje: [Karma]  
- Jeśli na początku walki nastąpiła próba wykonania efektu [Nakaz], lecz w trakcie walki cel przestał być możliwy do namierzenia, nie zyskuje: [Karma]

#### Pasywka bojowa: Nakaz przekazany na karteczkach

*od ulepszenia 2*

Na początku tury:  
- Zależnie od wartości efektu [Błogosławieństwo Nakazu] na sobie zyskuje: [Nakaz [Karteczka] I] / [Nakaz [Karteczka] II] / [Nakaz [Karteczka] III] /[Nakaz [Karteczka] IV]  
- Nakłada na 1 losowego wroga: [Cel Nakazu] (w skupionej walce: na część)  
- Nakłada na własne podstawowe umiejętności ataku w panelu sterowania: [Znak Nakazu] (1 na slot, maks. 2)  
· Jeśli [Błogosławieństwo Nakazu] wynosi co najmniej 6: najpierw na Umiejętność 3  
- W stanie przełamania, unieruchomienia, paniki lub Korozji E.G.O powyższe efekty i wykonanie efektu [Nakaz] nie mają zastosowania

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 2*

Jeśli w tej turze nastąpiło wykonanie efektu [Nakaz]:  
na koniec tury odzyskuje 4 pkt Poczytalności i zyskuje: [Błogosławieństwo Nakazu] 1 (1 raz na turę)  
- Jeśli przy wykonywaniu efektu [Nakaz] główny cel ma efekt [Cel Nakazu]:  
zamiast tego odzyskuje 8 pkt Poczytalności i zyskuje: [Błogosławieństwo Nakazu] 3  
  
Jeśli w tej turze bez wykonania efektu [Nakaz]:  
na koniec tury zyskuje: [Karma] 5  
- Jeśli [Błogosławieństwo Nakazu] wynosi 9, nie zyskuje: [Karma]  
- Jeśli na początku walki nastąpiła próba wykonania efektu [Nakaz], lecz w trakcie walki cel przestał być możliwy do namierzenia, nie zyskuje: [Karma]

#### Pasywka bojowa: Ostrze Prozelity

*od ulepszenia 2; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Przygnębienie*

Za każdy pkt efektu [Błogosławieństwo Nakazu] na sobie obrażenia umiejętności z efektem [Znak Nakazu] +2% (maks. 16%)  
- Jeśli [Błogosławieństwo Nakazu] wynosi 9: zamiast tego obrażenia umiejętności podstawowych +20%  
  
Gdy umiejętność podstawowa trafia cel z efektem [Cel Nakazu],  
zyskuje: [Oddech] 1 i nakłada: [Zatonięcie] 1 (1 raz na turę)  
- Za każde 3 pkt efektu [Błogosławieństwo Nakazu] liczba aktywacji na turę +1 (maks. 2)  
  
Jeśli [Błogosławieństwo Nakazu] wynosi 9: nakładana przez umiejętności podstawowe moc efektu [Zatonięcie] +1, zyskiwana moc efektu [Oddech] +1

#### Pasywka wsparcia: Tak, jak prowadzi Nakaz…

*od ulepszenia 3; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Przygnębienie*

Efekt działa na Tożsamość o najwcześniejszej pozycji w składzie  
- Jeśli jest Tożsamość należąca do Wskaziciela, ma ona pierwszeństwo  
  
Jeśli na początku walki slot wroga wskazany pierwszą od lewej umiejętnością w panelu sterowania tej Tożsamości wskazują też inni sojusznicy, obrażenia tej umiejętności +5% za każdą inną osobę celującą w ten slot  
(maks. 15%; działa, gdy ta Tożsamość i sojusznicy obierają go za główny cel podstawowymi umiejętnościami ataku)

#### Kwestie

- **Pozyskanie Tożsamości:** Można być ciekawym woli Nakazu. Ale niezależnie od wątpliwości Nakaz musi zostać wykonany. Jest absolutny, więc po prostu się go wykonuje.
- **Poranne powitanie:** Rano wypijam litr soku. A zanim wyruszę za Pełnomocnikiem, porządnie się rozgrzewam. To Nakaz bez terminu, więc wykonuję go nieustannie.
- **Popołudniowe powitanie:** …Czas minął. Termin upływał w południe. …Niestety, jest pan piątą osobą spośród wczorajszych spotkanych, która uśmiechnęła się na mój widok, więc odetnę panu lewy płatek ucha. Nie radzę stawiać oporu. W takich przypadkach zwykle przychodził nowy Nakaz, z jeszcze szerszym zakresem cięcia.
- **Wieczorne powitanie:** ‘Przetnij trzykrotnie światło nocnych ulic Zaułków. Termin: sześć miesięcy.’ …Wciąż zastanawiam się, jak wykonać ten Nakaz. Dlatego co noc krążę po zaułkach pełnych neonów i rozmyślam.
- **Rozmowa 1:** Mówi się, że wola Nakazu to wola Miasta, a wola Miasta to wola Nakazu. Czy tak jest naprawdę, trudno orzec, ale nawet jeśli, to tak jak Faust nie musi mnie rozumieć, tak i ja nie muszę rozumieć woli Nakazu. Jego wartość leży po prostu w wykonaniu.
- **Rozmowa 2:** Czasem myślę, że Nakaz i Faust są sobie naprawdę bliscy. Nakaz, który za sprawą Posłańców pilnie wędruje po całym Mieście, przypomina czasy, gdy szło się za ciekawością. Pora już skończyć z takimi chwilami. Kto idzie za Nakazem, ten w naturalny sposób pojmie wolę Miasta.
- **Rozmowa 3:** Faust chyba nie rozumieją, że gromadzenie wiedzy i rozumienie są w Mieście ostatecznie bez znaczenia. Może dlatego było kilka prób odebrania mi uprawnień dostępu… ale się nie powiodły. Zapewne i to jest wola Nakazu.
- **Rozmowa po synchronizacji 1:** Zwykle wskazuje się coś palcem wskazującym. Wskaziciel jest Wskazicielem zapewne dlatego, że Nakaz wskazuje nam, dokąd mamy iść. Nic z tego nie jest przypadkiem. Choćby ludzie zbierali się w gromady, by opierać się Nakazowi, i to należy do woli Nakazu.
- **Rozmowa po synchronizacji 2:** Nie wyczekuję chwili, w której dostanę rolę Pełnomocnika czy Posłańca. O takich rzeczach nie decyduje wola Faust. Ścinanie tych tutaj, otrzymywanie Nakazów. Jakąkolwiek rolę we Wskazicielu bym dostała, to ta sama praca.
- **Bezczynność:** Hm. Rozszczepienie światła w wielościennym lustrze… To chyba nie jest właściwa interpretacja Nakazu.
- **Synchronizacja:** Nowy Nakaz. ‘Zetnij siedmioro mieszkańców Zaułków, którzy stawią opór, gdy przyłoży się im ostrze do szyi.’ Tyle samo, ile was. Zatem przystępuję.
- **Wybór do składu:** Nakaz przyjęty.
- **Wejście na etap:** Tam, dokąd wskazuje Nakaz.
- **Wybór w walce:** Rozmowa nie narusza Nakazu.
- **Rozpoczęcie ataku:** Zgodnie z Nakazem, cięcie.
- **Przełamanie wroga:** Chwileczkę, muszę jeszcze przeciąć pięć razy.
- **Przełamanie:** Mhm…
- **Pokonanie wroga:** Wykonano.
- **Własna śmierć:** Nie było Nakazu… by umrzeć… Więc… czyja to… wola…
- **Udana próba:** Wypełniono.
- **Nieudana próba:** Nakaz kazał mi tu ponieść porażkę.
- **Zwycięstwo:** Ci, którzy nie wypełnili Nakazu, są po kolei usuwani. Jest tylko drobne opóźnienie w wykonaniu ‘Obetnij 663 włosy, włóż je do koperty i wrzuć do bramki numer 3.’… Nie ma powodu do zmartwień.
- **Zwycięstwo EX CLEAR:** Nakaz został wykonany. Był tak jasny, że nie wymagał ani chwili namysłu, więc i wykonanie było łatwe. Wielu stawiało nam opór, ale jak pan widział, nie miało to znaczenia.
- **Porażka:** …Nie uważam, że to porażka Nakazu. Porażkę poniosłam tylko ja. I moja porażka zapewne też była częścią planu Nakazu. Wkrótce przybędzie Prozelita lub Pełnomocnik, który mnie zastąpi, a ja, która zawiodłam, po prostu zniknę z Miasta. I cały ten wynik był zapewne kierunkiem, który wskazał Nakaz.

### 000 Dom Pająków: Uczeń Serdecznego Palca — Faust
Season 7: Kumo no ito · oti on akA · Istota zespolona z maszyną, Palce, Korporyzm, Serdeczny Palec, Dom Pająków

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 92 (+3,19 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–4 / 3–5 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 50% / 30%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie, Ładunek                                                        |
| Data aktualizacji         | 20260402                                                                   |

#### Umiejętność 1 (×3): Ubój - żebra

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Umiejętność tylko dla efektu [Iron Maiden]  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

*Od ulepszenia 2:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

#### Umiejętność 2 (×2): Fascia głoduje

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

*Od ulepszenia 2:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każdy negatywny efekt celu: siła starcia +1 (maks. 2)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 4)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

#### Umiejętność 3 (×1): Stłamszone ciało

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik maks. 20) i działa:  
- Moc końcowa +2  
- Za każdy zużyty punkt: obrażenia +3%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Obrażeń] 1 (1 raz na turę)  
Moneta 4: Za każdy negatywny efekt celu: obrażenia +5% (maks. 30%)  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Iron Maiden]  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik maks. 20) i działa:  
- Moc końcowa +2  
- Za każdy zużyty punkt: obrażenia +3%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Obrażeń] 1 (1 raz na turę)  
Moneta 4: Za każdy negatywny efekt celu: obrażenia +5% (maks. 30%)  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Umiejętność 4 (×0): Ubój - żebra

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

*Od ulepszenia 2:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Za każdy negatywny efekt celu: obrażenia +5% (maks. 20%)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Za każdy negatywny efekt celu: obrażenia +10% (maks. 30%)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Poziomu Obrony] 2 (1 raz na turę)

#### Umiejętność 5 (×0): Pora na posiłek, Fascio

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

*Od ulepszenia 2:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Za każdy negatywny efekt celu: obrażenia +5% (maks. 20%)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Za każdy negatywny efekt celu: obrażenia +10% (maks. 30%)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] celu: moc końcowa +1 (maks. 4)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje: [Materiał z Ciała] (licznik +4)

#### Umiejętność 6 (×0): Wyzwolenie stłamszonego ciała

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +5 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
[Przy użyciu] Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +30% (w skupionej walce liczone wg części)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] głównego celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik maks. 20) i działa:  
- Moc końcowa +2  
- Za każdy zużyty punkt: obrażenia +1%  
- Jeśli [Materiał z Ciała] wynosi co najmniej 3/5: waga ataku +1/+2  
- Wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Obrażeń] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 1 (1 raz na turę)  
Moneta 4: Za każdy negatywny efekt celu: obrażenia +5% (maks. 30%)  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
[Przy użyciu] Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +30% (w skupionej walce liczone wg części)  
[Przy użyciu] Za każde 4 pkt efektu [Krwawienie] głównego celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik maks. 20) i działa:  
- Moc końcowa +2  
- Za każdy zużyty punkt: obrażenia +1%  
- Jeśli [Materiał z Ciała] wynosi co najmniej 3/5: waga ataku +1/+2  
- Wszystkie monety zmieniają się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Obrażeń] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 1 (1 raz na turę)  
Moneta 4: Za każdy negatywny efekt celu: obrażenia +5% (maks. 30%)  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Obrona: Przygotowania do wystawy

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          3 |        +10 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |          4 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
Umiejętność tylko dla efektu [Iron Maiden]  
[Po wygranym starciu] [Krwawienie] atakującego: licznik +1 (maks. 2 razy na turę)  
[Po wygranym starciu] Zadaje atakującemu obrażenia od Przebicia równe mocy efektu [Krwawienie] atakującego (maks. 20)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
Umiejętność tylko dla efektu [Iron Maiden]  
[Po wygranym starciu] [Krwawienie] atakującego: licznik +2 (maks. 2 razy na turę)  
[Po wygranym starciu] Zadaje atakującemu obrażenia od Przebicia równe (mocy efektu [Krwawienie] atakującego x 2) (maks. 30)  
Moneta 1: [Niezniszczalna Moneta]

#### Obrona: Wystawa się zaczyna

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Po udanym uniku] Nakłada na następną turę na atakującego: [Spętanie] 1 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Po udanym uniku] Nakłada na następną turę na atakującego: [Spętanie] 1 (1 raz na turę)  
[Po udanym uniku] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)

#### Obrona: Żadnego wandalizmu, proszę.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | obrona: kontra |          3 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Umiejętność tylko dla efektu [Osłanianie]  
Za każdy negatywny efekt celu: obrażenia +5% (maks. 20%)  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Zrzucone Więzy - Twórczy Trans]  
Umiejętność tylko dla efektu [Osłanianie]  
Za każdy negatywny efekt celu: obrażenia +10% (maks. 30%)  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Materiał z Ciała] na sobie ma licznik co najmniej 10, zużywa: [Materiał z Ciała] (licznik 5) i działa:  
- Siła starcia +1  
- Ostatnia moneta zmienia się: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie [Materiał z Ciała] na sobie: licznik +(liczba sojuszników Serdecznego Palca na polu walki x 2) (maks. 10)  
  
Po umiejętności, która zadała obrażenia HP lub Tarczy, zyskuje: [Materiał z Ciała] (licznik +5)  
- Jeśli cel zginął, dodatkowo licznik +3  
  
Za każde łącznie zużyte w walce 10 licznika efektu [Materiał z Ciała] zyskuje: [Materiał z Ciała] 1  
- Gdy w ten sposób moc efektu [Materiał z Ciała] osiągnie co najmniej 2, zyskuje: [Tytuł Dzieła: Fascia]  
  
Podstawowe umiejętności ataku i kontra podejmująca starcie liczą się jako umiejętności zyskujące licznik efektu [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie zyskuje: [Iron Maiden]  
  
Jeśli na koniec tury ma efekt [Tytuł Dzieła: Fascia], [Iron Maiden] znika, a jednostka zyskuje: [Zrzucone Więzy - Twórczy Trans] (1 raz na walkę)  
- W stanie przełamania: przełamanie znika (poza wymuszonym)

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie [Materiał z Ciała] na sobie: licznik +(liczba sojuszników Serdecznego Palca na polu walki x 2) (maks. 10)  
  
Po umiejętności, która zadała obrażenia HP lub Tarczy, zyskuje: [Materiał z Ciała] (licznik +5)  
- Jeśli cel zginął, dodatkowo licznik +3  
  
Za każde łącznie zużyte w walce 10 licznika efektu [Materiał z Ciała] zyskuje: [Materiał z Ciała] 1  
- Gdy w ten sposób moc efektu [Materiał z Ciała] osiągnie co najmniej 2, zyskuje: [Tytuł Dzieła: Fascia]  
  
Podstawowe umiejętności ataku i kontra podejmująca starcie liczą się jako umiejętności zyskujące licznik efektu [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie zyskuje: [Iron Maiden]  
  
Jeśli na koniec tury ma efekt [Tytuł Dzieła: Fascia], [Iron Maiden] znika, a jednostka zyskuje: [Zrzucone Więzy - Twórczy Trans] (1 raz na walkę)  
- W stanie przełamania: przełamanie znika (poza wymuszonym)

#### Pasywka bojowa: Natchnienie z krytyki

*od ulepszenia 2; posiadane 4× Żądza*

Działanie efektu [Melodia Rozbrzmiewająca w Ciele] zwiększające szybkość, siłę starcia i obrażenia jest podwojone  
  
Jeśli przy trafieniu umiejętność ataku nałożyła negatywny efekt, po ataku odzyskuje 4 pkt Poczytalności (2 razy na turę)

#### Pasywka bojowa: Fascia, moje cenne dzieło

*od ulepszenia 4*

Przy pierwszym pojawieniu się na etapie [Materiał z Ciała] na sobie: licznik +(liczba sojuszników Serdecznego Palca na polu walki x 2) (maks. 10)  
  
Po umiejętności, która zadała obrażenia HP lub Tarczy, zyskuje: [Materiał z Ciała] (licznik +5)  
- Jeśli cel zginął, dodatkowo licznik +3  
  
Za każde łącznie zużyte w walce 10 licznika efektu [Materiał z Ciała] zyskuje: [Materiał z Ciała] 1  
- Gdy w ten sposób moc efektu [Materiał z Ciała] osiągnie co najmniej 2, zyskuje: [Tytuł Dzieła: Fascia]  
  
Podstawowe umiejętności ataku i kontra podejmująca starcie liczą się jako umiejętności zyskujące licznik efektu [Ładunek]

#### Pasywka bojowa: Zbroja ochrony i tłamszenia

*od ulepszenia 4*

Przy pierwszym pojawieniu się na etapie zyskuje: [Iron Maiden]  
  
Jeśli na koniec tury ma efekt [Tytuł Dzieła: Fascia], [Iron Maiden] znika, a jednostka zyskuje: [Zrzucone Więzy - Twórczy Trans] (1 raz na walkę)  
- W stanie przełamania: przełamanie znika (poza wymuszonym)

#### Pasywka bojowa: Natchnienie z krytyki

*od ulepszenia 4; posiadane 4× Żądza*

Działanie efektu [Melodia Rozbrzmiewająca w Ciele] zwiększające szybkość, siłę starcia i obrażenia jest podwojone  
  
Jeśli przy trafieniu umiejętność ataku nałożyła negatywny efekt, po ataku odzyskuje 4 pkt Poczytalności (2 razy na turę)  
- Jeśli po tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [Wzrost Obrażeń od Cięcia] 1 (1 raz na turę)

#### Pasywka wsparcia: Iron Maiden - Kolce

*od ulepszenia 3; posiadane 1× Żądza, posiadane 2× Zazdrość*

Gdy sojusznik, który w tej turze ma założoną umiejętność obronną, przyjmuje cios, nakłada na atakującego: [Krwawienie] 4 (2 razy na turę)  
- Jeśli ma on już efekt [Krwawienie], zamiast tego [Krwawienie] atakującego: licznik +2

#### Kwestie

- **Pozyskanie Tożsamości:** Już nie śpisz, Fascia? Faust czekała na ciebie, bo chce ci przedstawić nowego przyjaciela. I jak? Ma wspaniałe mięso, prawda?
- **Poranne powitanie:** Fascia to śpioch. Proszę więc nie szukać Faust o zbyt wczesnej porze.
- **Popołudniowe powitanie:** ‘Critique’ odwołano, więc został wolny czas. Fascia, jak twoim zdaniem spędzić go twórczo? Hm… Tak. Hm, hm. Faust też tak uważa.
- **Wieczorne powitanie:** Gdy gaśnie światło słońca i spada natężenie oświetlenia, przychodzą nowe pomysły, inne niż dotąd. To pora, gdy jaskrawoczerwone narządy przechodzą w matowy brąz, a bryłowatość, którą ścinał cień, wraca do nieskazitelnej czystości… Ach, więc tak…! Zadanie nie polegało na poprawianiu dzieła, tylko na poprawieniu światła…!
- **Rozmowa 1:** Miło mi. Może spędzimy trochę czasu, żeby się lepiej poznać? To wcale nie takie trudne, nawet jeśli nie jest się geniuszem jak Faust. Wystarczy podzielić się tym, co się lubi i czym się zajmuje w wolnym czasie… Ach… opowieści o Fikserach i Nakazach przekroczyły już limit pamięci, więc wolałabym coś innego.
- **Rozmowa 2:** Jeśli to nie kłopot, czy mógłby pan podarować Faust kawałek mózgu? Bliscy ludzie przecież wymieniają się prezentami. Chciałabym nakarmić Fascię nowym mózgiem. Mózgu Faust dostała już kilka kawałków. Gdybym odcięła więcej, mogłabym stracić Faust… Proszę.
- **Rozmowa 3:** Estetyka polega na tym, że to, co widać, jest wszystkim, ale właśnie dlatego, że to tak oczywiste, łatwo przeoczyć jej wartość. Dlatego Faust wykonała zbroję okrywającą całe ciało. Po części, by ukryć wstydliwość Fascii, ale… także dla podwójnej estetyki: ociężałości ruchów w zbroi i swobody oraz piękna ciała, które ukazują się, dopiero gdy się ją zdejmie. Różnica, kontrast, gdy to, co niewidoczne, staje się widoczne… czuje pan?
- **Rozmowa po synchronizacji 1:** No dobrze, może zbliżymy się do siebie jeszcze bardziej? Porozmawiajmy razem o pięknie rozbioru, a pan oceni mój korpus. Proszę o chłodną i obiektywną ocenę. Faust jest ciekawa, co jeszcze należy poprawić.
- **Rozmowa po synchronizacji 2:** Fascia. Proszę bić mocniej. Im szybciej krąży krew w twoim ciele, tym prędzej zgłodniejesz. Dziś jest dzień uczty. Jedz mięso bez ustanku i tyj. Tym piękniejszym dziełem się staniesz.
- **Bezczynność:** …Fascia potrzebuje odpoczynku. Może Faust również.
- **Synchronizacja:** Proszę wsłuchać się uważnie. W bicie serca Fascii. W ten dźwięk tętniącego życia!
- **Wybór do składu:** To drżenie… Fascia też nie może się doczekać?
- **Wejście na etap:** Spotkanie krytyków, jakie to ekscytujące.
- **Wybór w walce:** Proszę podziwiać z pewnej odległości, wyłącznie wzrokiem.
- **Rozpoczęcie ataku:** Przyszło natchnienie.
- **Przełamanie wroga:** Grubość naczyń krwionośnych. Niezła.
- **Przełamanie:** Boisz się, Fascia?
- **Pokonanie wroga:** Dopiero teraz się zaprzyjaźniliśmy.
- **Własna śmierć:** Fa… scia…
- **Udana próba:** Che bello. Wyborne.
- **Nieudana próba:** Non è bello. Nie jest piękne.
- **Zwycięstwo:** Odnoszę wrażenie, że to była ocena ledwie dostateczna. Ale to spotkanie nie przyniosło żadnego postępu ani wskazówek do poprawy. A Fascia na pewno chce jak najszybciej stać się ukończona… Lepiej będzie wrócić i poćwiczyć szkice na zabalsamowanych ciałach.
- **Zwycięstwo EX CLEAR:** Tym razem Faust naprawdę ukończyła doskonałe arcydzieło, które nawet Maestro będzie musiał uznać. Hm, hm. Fascia mówi, że zgadza się z Faust.
- **Porażka:** Faust chciała się tylko z panem zaprzyjaźnić… Czy tak ma się skończyć sztuka Faust? Ach… przepraszam, Fascia… że nie zdołałam cię ukończyć…

### 000 Fikser Biura Jutrzenka — Faust
Walpurgisnacht - IX · Fikserzy, Biuro Jutrzenka

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - IX                                                        |
| HP                        | 66 (+2,88 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 55% / 25%                                                                  |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Oparzenie, Drżenie                                                         |
| Data aktualizacji         | 20260709                                                                   |

#### Umiejętność 1 (×3): Błysk świtu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]: siła starcia +1 (maks. 2)  
[Przy użyciu] Jeśli [Trumna Ognistych Motyli] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 2:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]: siła starcia +1 (maks. 2)  
[Przy użyciu] Jeśli [Trumna Ognistych Motyli] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 4:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Trumna Ognistych Motyli] 4  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]: siła starcia +1 (maks. 3)  
[Przy użyciu] Jeśli [Trumna Ognistych Motyli] wynosi co najmniej 20: 1 ponowne użycie ostatniej monety  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2, [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

#### Umiejętność 2 (×2): Cięcie motyla

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- Siła starcia +1 (maks. 2)  
- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Oparzenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (1 raz na umiejętność)

*Od ulepszenia 2:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Trumna Ognistych Motyli] 3  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- Siła starcia +1 (maks. 2)  
- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)  
Moneta 1: [Przy trafieniu] Jeśli [Trumna Ognistych Motyli] wynosi co najmniej 10:  
- [Oparzenie] celu: licznik +1  
- [Drżenie] celu: licznik +1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Oparzenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (1 raz na umiejętność)

*Od ulepszenia 4:* [Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Trumna Ognistych Motyli] 6  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- Siła starcia +1 (maks. 3)  
- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)  
Moneta 1: [Przy trafieniu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- [Oparzenie] celu: licznik +1 (maks. 2)  
- [Drżenie] celu: licznik +1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Nakłada: [Oparzenie] 1  
Moneta 2: [Ponowne użycie: trafienie] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (1 raz na umiejętność)

#### Umiejętność 3 (×1): Wyrzut

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* [Przed użyciem] Jeśli [Trumna Ognistych Motyli] wynosi 30, aktywuje się jako ‘Wyrzut - samo południe’ (1 raz na turę)  
[Przy użyciu] Jeśli suma efektów [Oparzenie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje: [Trumna Ognistych Motyli] 5  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- Siła starcia +1 (maks. 2)  
- [Oparzenie] celu: licznik +1 (maks. 2)  
- [Drżenie] celu: licznik +1 (maks. 2)  
- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (2 razy na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* [Przed użyciem] Jeśli [Trumna Ognistych Motyli] wynosi 30, aktywuje się jako ‘Wyrzut - samo południe’ (1 raz na turę)  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Trumna Ognistych Motyli] 8  
[Przy użyciu] Za każde 10 pkt efektu [Trumna Ognistych Motyli]:  
- Siła starcia +1 (maks. 3)  
- [Oparzenie] celu: licznik +1 (maks. 3)  
- [Drżenie] celu: licznik +1 (maks. 3)  
- 1 ponowne użycie ostatniej monety (maks. 2 razy na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 2: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (3 razy na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Oparzenie] 1

#### Umiejętność 4 (×0): Wspólne natarcie

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          2 | Obżarstwo | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Obżarstwo | Cięcie |          4 |         +3 |      2 |           +1 |    1 |

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1) (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1) (2 razy na turę)

*Od ulepszenia 3:* [Przy użyciu] Za każdy pkt efektu [Trumna Ognistych Motyli]: obrażenia +1% (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1) (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1) (2 razy na turę)

*Od ulepszenia 4:* [Przy użyciu] Efekt [Trumna Ognistych Motyli] zależnie od wartości:  
- Za każdy punkt: obrażenia +2% (maks. 60%)  
- Za każde 10 pkt: moc końcowa +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1) (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1) (2 razy na turę)

#### Umiejętność 5 (×0): Wyrzut - samo południe

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
Przy każdym trafieniu tą umiejętnością w cel:  
- Nakłada: [Oparzenie] 1 lub [Drżenie] 1  
- Jeśli cel nie ma efektu [Drżenie - Żar], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar]) (1 raz na cel)  
[Przy użyciu]  
- Siła starcia +3  
- Jeśli suma efektów [Oparzenie] i [Drżenie] głównego celu wynosi co najmniej 6: moc monety +1, siła starcia +2  
- [Oparzenie] wszystkich celów: licznik +2  
- [Drżenie] wszystkich celów: licznik +2  
[Po ataku]  
- Nakłada na następną turę na wszystkie trafione cele: [Spadek Mocy] 1 (1 raz na turę)  
- Zyskuje: [Zmysł Walki] 1  
- Zyskuje: [Przegrzana Trumna] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Ponowne użycie tej monety (maks. 2 razy)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Licznik Drżenia celu -1 (2 razy na umiejętność)

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
Obrażenia +(suma mocy efektu [Oparzenie] na sobie i na celu)% (maks. 20%, osobno dla każdego celu)  
Przy każdym trafieniu tą umiejętnością w cel:  
- Nakłada: [Oparzenie] 1 lub [Drżenie] 1  
- Jeśli cel nie ma efektu [Drżenie - Żar], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar]) (1 raz na cel)  
[Przy użyciu]  
- Siła starcia +3  
- Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] głównego celu: moc monety +1, siła starcia +2 (odpowiednio maks. 2 i 4)  
- [Oparzenie] wszystkich celów: licznik +3  
- [Drżenie] wszystkich celów: licznik +3  
[Po ataku]  
- Nakłada na następną turę na wszystkie trafione cele: [Spadek Mocy] 1 (1 raz na turę)  
- Zyskuje: [Zmysł Walki] 1  
- Zyskuje: [Przegrzana Trumna] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Ponowne użycie tej monety (maks. 2 razy)  
Moneta 3: Jeśli ma efekt [Zmysł Walki]: obrażenia +(moc efektu [Oparzenie] celu / 2)% (maks. 20%)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Licznik Drżenia celu -1 (3 razy na umiejętność)

#### Obrona: Piętno

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          3 |         +4 |      2 |           +1 |    1 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 5: moc monety +1  
[Przy użyciu] [Oparzenie] na sobie: -5 (1 raz na turę)  
[Po wygranym starciu] [Oparzenie] na sobie: -3 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1 (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1 (2 razy na turę)

*Od ulepszenia 3:* [Kontra podejmująca starcie]  
[Przed użyciem] Jeśli [Trumna Ognistych Motyli] wynosi 30, aktywuje się jako ‘Rozczłonkowanie w samo południe’ (1 raz na turę)  
- Ten efekt nie działa, jeśli ma efekt [Przegrzana Trumna]  
[Przy użyciu] Jeśli [Oparzenie] na sobie wynosi co najmniej 5: moc monety +1  
[Przy użyciu] [Oparzenie] na sobie: -5 (1 raz na turę)  
[Po wygranym starciu] [Oparzenie] na sobie: -3 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1 (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1 (2 razy na turę)

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Trumna Ognistych Motyli] 6 (1 raz na walkę)  
[Przed użyciem] Jeśli [Trumna Ognistych Motyli] wynosi 30, aktywuje się jako ‘Rozczłonkowanie w samo południe’ (1 raz na turę)  
- Ten efekt nie działa, jeśli ma efekt [Przegrzana Trumna]  
[Przy użyciu] Za każde 5 pkt efektu [Oparzenie] na sobie: moc monety +1 (maks. 2)  
[Przy użyciu] [Oparzenie] na sobie: -5 (1 raz na turę)  
[Po wygranym starciu] [Oparzenie] na sobie: -3 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1 (2 razy na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1 (2 razy na turę)

#### Obrona: Rozczłonkowanie w samo południe

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | obrona: kontra |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
Obrażenia +(odsetek utraconego HP / 2)% (maks. 25%)  
Przy każdym trafieniu tą umiejętnością w cel:  
- Nakłada: [Oparzenie] 1 lub [Drżenie] 1  
- Jeśli cel nie ma efektu [Drżenie - Żar], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar]) (1 raz na cel)  
[Przy użyciu]  
- Siła starcia +3  
- Jeśli suma efektów [Oparzenie] i [Drżenie] głównego celu wynosi co najmniej 6: moc monety +1, siła starcia +2  
- [Oparzenie] wszystkich celów: licznik +2  
- [Drżenie] wszystkich celów: licznik +2  
[Po ataku]  
- Zużywa do 30 pkt efektu [Oparzenie] i odzyskuje HP równe (5 + zużyta wartość efektu [Oparzenie])% maks. HP (maks. 35%)  
- Zużywa w całości: [Trumna Ognistych Motyli]  
- Zyskuje: [Zmysł Walki] 3  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Ponowne użycie tej monety (maks. 2 razy)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Licznik Drżenia celu -1 (2 razy na umiejętność)

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
Obrażenia +(odsetek utraconego HP)% (maks. 50%)  
Obrażenia +(moc efektu [Oparzenie] celu)% (maks. 20%, osobno dla każdego celu)  
Przy każdym trafieniu tą umiejętnością w cel:  
- Nakłada: [Oparzenie] 1 lub [Drżenie] 1  
- Jeśli cel nie ma efektu [Drżenie - Żar], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar]) (1 raz na cel)  
[Przy użyciu]  
- Siła starcia +3  
- Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] głównego celu: moc monety +1, siła starcia +2 (odpowiednio maks. 2 i 4)  
- [Oparzenie] wszystkich celów: licznik +3  
- [Drżenie] wszystkich celów: licznik +3  
[Po ataku]  
- Zużywa do 30 pkt efektu [Oparzenie] i odzyskuje HP równe (20 + zużyta wartość efektu [Oparzenie])% maks. HP (maks. 50%)  
- Zużywa w całości: [Trumna Ognistych Motyli]  
- Zyskuje: [Zmysł Walki] 3  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Ponowne użycie tej monety (maks. 2 razy)  
Moneta 3: Jeśli ma efekt [Zmysł Walki]: obrażenia +(moc efektu [Oparzenie] celu)% (maks. 20%)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. Licznik Drżenia celu -1 (3 razy na umiejętność)

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie zyskuje: [Trumna Ognistych Motyli] 0  
  
Obrażenia od efektu [Oparzenie] nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Poniżej 50% HP efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 1*

Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Samo Południe]  
- Jeśli Faust, Fikserka Biura Jutrzenka, nie żyje, na początku tury [Samo Południe] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Samotne Południe]

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie zyskuje: [Trumna Ognistych Motyli] 0  
  
Obrażenia od efektu [Oparzenie] nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Poniżej 50% HP efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 2*

Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Samo Południe]  
- Jeśli Faust, Fikserka Biura Jutrzenka, nie żyje, na początku tury [Samo Południe] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Warsztat Stigma]

*od ulepszenia 2; posiadane 3× Gniew*

Gdy inna Tożsamość Biura Jutrzenka spełni poniższy warunek,  
Faust, Fikserka Biura Jutrzenka, używa umiejętności ‘Wspólne natarcie’ (1 raz na turę na Tożsamość)  
- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa go na ten cel  
(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)  
- Po ataku umiejętnością ‘Ostrze rozcinające świt’ lub ‘Brzask’ Gregora, szefa Biura Jutrzenka, albo  
‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka, używa go na trafionego wroga (najpierw przełamane cele)  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki,  
przy trafieniu monetą ponownego użycia podstawowej umiejętności Faust, Fikserki Biura Jutrzenka,  
zadaje dodatkowe obrażenia od Gniewu równe mocy efektu [Oparzenie] wroga (maks. 10, maks. 20 na turę)  
- Liczy się to jako aktywacja efektu [Oparzenie]

#### Pasywka bojowa: Termoodporny płaszcz

*od ulepszenia 3*

Przy pierwszym pojawieniu się na etapie zyskuje: [Trumna Ognistych Motyli] 0  
  
Obrażenia od efektu [Oparzenie] nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Poniżej 50% HP efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Senior

*od ulepszenia 3*

Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Samo Południe]  
- Jeśli Faust, Fikserka Biura Jutrzenka, nie żyje, na początku tury [Samo Południe] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Warsztat Stigma]

*od ulepszenia 3; posiadane 3× Gniew*

Na początku walki, mając efekt [Zmysł Walki], zyskuje: [Trumna Ognistych Motyli] (wartość x 3)  
  
Gdy Tożsamość z Biura Jutrzenka (inna niż ta) spełni poniższe warunki,  
Faust, Fikserka Biura Jutrzenka, używa ‘Wspólnego natarcia’ (1 raz na turę dla każdej Tożsamości)  
- Po ataku umiejętnością bazową, jeśli trafiony wróg zostanie przełamany: używa na tym celu  
(nie aktywuje się, jeśli przełamanie trwało już przed atakiem tej umiejętności)  
- Po ataku ‘Ostrzem rozcinającym świt’ lub ‘Brzaskiem’ Gregora, szefa Biura Jutrzenka, albo  
‘Piętnem’ lub ‘Płonącym ciosem’ Sinclaira, Fiksera Biura Jutrzenka: używa na trafionym wrogu (najpierw na przełamanym)  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki,  
trafienie ponownie użytą monetą umiejętności bazowej, której używa Faust, Fikserka Biura Jutrzenka,  
zadaje dodatkowo obrażenia od Gniewu równe mocy efektu [Oparzenie] wroga (maks. 10, maks. 20 na turę)  
- Liczy się to jako wywołanie efektu [Oparzenie]

#### Pasywka wsparcia: Samotny Fikser

*od ulepszenia 3; posiadane 3× Gniew, posiadane 3× Żądza*

Jeśli na początku walki żyje 1 Tożsamość (wliczając wszystkie rezerwowe),  
zyskuje ona: [Wzrost Poziomu Ataku] 3, [Wzrost Poziomu Obrony] 3

#### Kwestie

- **Pozyskanie Tożsamości:** Czarne igły… nieregularny wzór. Zgodnie z przewidywaniami Faust za tą sprawą stał chyba… właśnie on.
- **Poranne powitanie:** …Picie z samego rana ciepłej herbaty dla pobudzenia pracy żołądka jest wprawdzie zalecane ze względów zdrowotnych, ale… khe, khe, może spróbowałby pan czegoś innego, Gregor? …A jeśli pan stanowczo nie chce, to proszę przynajmniej przewietrzyć.
- **Popołudniowe powitanie:** Taki nagły wybuchowy atak w samo południe, na ruchliwej ulicy… Trudno uwierzyć, że to dzieje się naprawdę. Jakby… olbrzymi, nadęty balon pękł za jednym razem… Pękł balon zwany człowiekiem i rozsiał tysiące igieł. Czy tak… należy rozumieć to zjawisko?
- **Wieczorne powitanie:** Jeszcze pan nie wyszedł z pracy, Gregor? Och… ty też masz coś do zrobienia? Nie. Już skończyłam. Jeśli coś panu zostało, proszę to zostawić Faust. I tak dziś zostanę chyba trochę dłużej. Dzięki, ale… czemu specjalnie siedzisz do późna? Mam… pewną prywatną sprawę do sprawdzenia. Rezonator ogniskujący pnia mózgu… chcesz ustalić, skąd go wzięli? …Tak.
- **Rozmowa 1:** Tak. Trudno w to uwierzyć, ale… wygląda to tak, jakby magia naprawdę istniała. …Albo może to coś z Peryferiów, czego Faust jeszcze nie rozpoznała. W tej sprawie Faust być może będą musiały wspólnie się naradzić.
- **Rozmowa 2:** To, że igły wbite w ścianę topią mury budynku, to oczywiście poważny problem, ale… większym problemem jest chyba ich łańcuchowe działanie. Wystarczy, że igła ukłuje zwykłych mieszkańców spacerujących w pobliżu, a dochodzi do kolejnego wybuchu.
- **Rozmowa 3:** Powierzanie Faust tak prostej, powtarzalnej pracy oznacza wielką stratę jej możliwości. Sinclair, pańska umiejętność parzenia ziołowej herbaty jest bez wątpienia znakomita, ale… nie po to chyba został pan Fikserem. Proszę zająć się tym zadaniem. A nie dlatego, że tobie się nie chce? …Niepoważne uwagi nie pomogą mu się rozwijać, Gregor.
- **Rozmowa po synchronizacji 1:** Wczorajsza Obietnico… Faust wie. Że oprócz sprawy Tysiąca Igieł stoisz także za całą serią zdarzeń w Mieście. Twój kontrakt, o którym krążą pogłoski. Gdyby tylko uchwycić jakąś nić…
- **Rozmowa po synchronizacji 2:** Żeby dotrzeć do prawdy, którą Faust chce poznać… lepiej najpierw uporać się z czynszem za to biuro. Podobno samo to zlecenie w Bibliotece wystarczy, by przez trzy miesiące spokojnie opłacać astronomiczny czynsz w Gnieździe, więc rozprawmy się z nimi, a potem spokojnie poszukajmy. Prawdziwego oblicza tego demona.
- **Bezczynność:** Skorzystam z okazji i rozliczę wydatki biura. Sinclair, dla mnie herbata z mlekiem.
- **Synchronizacja:** Nie ma co przeciągać. Gregor, Sinclair. Zaczynajmy… od razu.
- **Wybór do składu:** Zlecenie tylko dla naszego biura?
- **Wejście na etap:** Zanim zacznie się natarcie, Faust wysunie się naprzód.
- **Wybór w walce:** Tu jest niebezpiecznie, więc proszę się nie forsować. Wystarczy wspierać z tyłu.
- **Rozpoczęcie ataku:** Wyrzut ostrzy.
- **Przełamanie wroga:** Nie było najgorzej.
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Po prostu nie umiał pan dobrze wykorzystać swoich umiejętności.
- **Własna śmierć:** Przyczyną jest zapewne niedostatek… Faust… nie, mój.
- **Udana próba:** Czasem odnoszę wrażenie, że tylko Faust utrzymuje to biuro.
- **Nieudana próba:** Za każdym razem tylko ja brałam odpowiedzialność, więc tym razem proszę was.
- **Zwycięstwo:** Na poziomie naszego biura… to powinno być błahe zlecenie… Uff, trzeba się zadowolić tym, że udało się wykonać choć część.
- **Zwycięstwo EX CLEAR:** Poszło gładko. Spodziewałam się, że będzie sporo kłopotu, ale… pewnie to także zasługa tego, że okazaliście się bardziej kompetentni, niż Faust sądziła. Może przy okazji odzyskamy też księgę Zwei.
- **Porażka:** Z przyjęcia w domu… nic chyba nie będzie, Gregor. Czy Sinclairowi… udało się wydostać…
