# Limbus Company — Outis: Identity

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

> Grzesznica, która zależnie od umiejętności Kierownika może być znakomitą doradczynią.
> Ma jednak skłonność do wtrącania się we wszystko, dlatego zalecamy
> w miarę jej przytakiwać. W taktyce i wielu innych dziedzinach ma bogate
> doświadczenie, warto więc zasięgać jej rady. Dodatkowo zna się świetnie
> na technologiach Warsztatów, można jej więc powierzać drobne naprawy autobusu.
> [UWAGA] - W odróżnieniu od innych Grzeszników wgląd w jej przeszłość jest zabroniony.
> [UWAGA] - Proszę pilnować, by poza misją nie było słychać, jak obracają się trybiki w jej głowie.

## Katalog Identity

| Rzadkość | Identity                                           | Sezon                                                         | Grzech wyróżniony | Słowa kluczowe        |
| -------: | -------------------------------------------------- | ------------------------------------------------------------- | ----------------- | --------------------- |
|        0 | Grzesznik LCB                                      | Standard                                                      | Lenistwo          | Rozerwanie            |
|       00 | Zabójca Rodu Ostrza                                | Standard                                                      | Gniew             | Oddech                |
|       00 | Dyrektor G Corp.                                   | Season 1: Orientation                                         | Lenistwo          | Zatonięcie            |
|      000 | Dyrektor Południowej Sekcji 6 Stowarzyszenia Seven | Standard                                                      | Obżarstwo         | Rozerwanie            |
|      000 | Fikser Biura Trzonowiec                            | Season 2: Reminiscence [Specjalne Wydarzenie Listy Obecności] | Lenistwo          | Drżenie               |
|       00 | Południowa Sekcja 4 Stowarzyszenia Cinq            | Standard                                                      | Pycha             | Oddech                |
|      000 | Lobotomy E.G.O:: Zaczarowana Kula                  | Walpurgisnacht - II                                           | Pycha             | Oparzenie             |
|      000 | Chief Butler Wuthering Heights                     | Season 4: Clear All Cathy                                     | Pycha             | Zatonięcie            |
|       00 | Student pointylizmu Serdecznego Palca              | Standard                                                      | Żądza             | Krwawienie            |
|      000 | Szef porządkowych 3. poziomu W Corp.               | Standard                                                      | Pycha             | Ładunek, Rozerwanie   |
|      000 | Balwierz La Manchalandu                            | Season 5: Oblivion                                            | Obżarstwo         | Krwawienie            |
|      000 | Wataha Heishou - Gałąź Mao                         | Season 5: Oblivion [Nocne Zamiatanie]                         | Lenistwo          | Rozerwanie            |
|      000 | Poborca siłowy 3. klasy T Corp.                    | Season 6: Zàng Huā Yín [Czas Zabijania Czasu]                 | Pycha             | Drżenie               |
|      000 | Dowódca Zespołu 3 Awangardy Udjat LCA              | Season 7: Kumo no ito · oti on akA                            | Pycha             | Drżenie, Zatonięcie   |
|      000 | Dom Pająków: Ojciec Środkowego Palca               | Season 7: Kumo no ito · oti on akA                            | Żądza             | Oparzenie, Krwawienie |
|      000 | Szef Biura Klin                                    | Walpurgisnacht - X                                            | Żądza             | Drżenie, Oddech       |

## Profile

### 0 Grzesznik LCB — Outis
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                          |
| Sezon                     | Standard                                                                   |
| HP                        | 60 (+2,07 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Dobycie ostrza

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +1 |      3 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          3 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Nakłada: Rozerwanie 2

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 4:* Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 3: [Przy trafieniu orłem] Nakłada: Rozerwanie 1

#### Umiejętność 2 (×2): Cięcie od tyłu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +4 |      2 |           +3 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Pycha  | Cięcie |          5 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: Jeśli własna szybkość jest wyższa niż celu: obrażenia +10%  
Moneta 2: Jeśli własna szybkość jest wyższa niż celu: obrażenia +10%

*Od ulepszenia 2:* Moneta 1: Jeśli własna szybkość jest wyższa niż celu: obrażenia +20%  
Moneta 2: Jeśli własna szybkość jest wyższa niż celu: obrażenia +20%

#### Umiejętność 3 (×1): Przebijające pchnięcie

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          6 |        +14 |      1 |           +3 |    1 |
|          4 | Przygnębienie | Przebicie |          7 |        +14 |      1 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +20%

*Od ulepszenia 4:* Jeśli HP celu wynosi co najmniej 50%: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)

#### Obrona: Unik

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |
|          4 | Lenistwo | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |

#### Pasywka bojowa: Egzekutor

*od ulepszenia 1; posiadane 4× Lenistwo*

Gdy Poczytalność celu jest poniżej 0: obrażenia +10%

#### Pasywka wsparcia: Żołnierski duch

*od ulepszenia 3; posiadane 5× Lenistwo*

1 sojusznik o najwyższym aktualnym HP zadaje +30% obrażeń przy atakach na wrogów z Poczytalnością poniżej 0

#### Kwestie

- **Pozyskanie Tożsamości:** Nazywam się Outis. Proszę zapamiętać moje imię, Kierowniku.
- **Poranne powitanie:** Czy zjadł pan śniadanie, Kierowniku?! Wygląda pan dość mizernie, a zbilansowana dieta to podstawa!
- **Popołudniowe powitanie:** Ktoś taki jak pan, Kierowniku, nie powinien dopuszczać się czegoś tak żałosnego jak samotny posiłek! Zjem z panem!
- **Wieczorne powitanie:** Aby jutro przystąpić do zadań w dobrej formie, najlepiej wcześnie położyć się spać.
- **Rozmowa 1:** Owszem, jestem zajęta, ale jeśli Kierownik wezwie, natychmiast porzucę wszystko i się stawię.
- **Rozmowa 2:** Ile jest pan gotów poświęcić dla zwycięstwa, Kierowniku? Jak wiele… siebie jest pan w stanie porzucić?
- **Rozmowa 3:** Że też muszę wykonywać misje z żółtodziobami, którzy nie powąchali prochu… Ach, oczywiście nie mówię o panu, Kierowniku.
- **Bezczynność:** Kierowniku? Przy pańskich marnych zdolnościach bojowych chodzenie w pojedynkę jest niebezpieczne!
- **Wybór do składu:** Natychmiast wyruszam do boju.
- **Wejście na etap:** Outis przystępuje do walki.
- **Wybór w walce:** Ma pan do mnie sprawę, Kierowniku?
- **Rozpoczęcie ataku:** Zgodnie z rozkazem.
- **Przełamanie wroga:** Strategia przebiega zgodnie z planem.
- **Przełamanie:** Ugh!
- **Pokonanie wroga:** Dobra strategia.
- **Śmierć sojusznika:** Żółtodzioby. Typowe.
- **Udana próba:** Zwyciężyliśmy wyłącznie dzięki znakomitemu planowi.
- **Nieudana próba:** To mój błąd…
- **Zwycięstwo:** Jaaak zawsze! Oto nasz Kierownik!
- **Zwycięstwo EX CLEAR:** To zasługa w 99% rozkazów Kierownika, a w 1% moich umiejętności!
- **Porażka:** Jakkolwiek było, to nie jest wina ani pana, ani moja.

### 00 Zabójca Rodu Ostrza — Outis
Standard · Syndykaty, Ród Ostrza

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 82 (+2,82 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oddech                                                                     |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Dobycie miecza

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +6 |      1 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 4

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi co najmniej 5: moc monety +1  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 4

#### Umiejętność 2 (×2): Akupunktura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          4 |         +4 |      2 |           +1 |    1 |
|          3 | Żądza  | Przebicie |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Obrażeń od Cięcia 1

*Od ulepszenia 2:* [Po wygranym starciu] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Obrażeń od Cięcia 2

*Od ulepszenia 4:* [Po wygranym starciu] Zyskuje: Oddech (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Obrażeń od Cięcia 2

#### Umiejętność 3 (×1): Nurkujący cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Cięcie |          6 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Jeśli HP celu jest poniżej 25%: moc końcowa +2  
Moneta 2: [Przy trafieniu krytycznym] Uszkadza 1. próg przełamania o wartość równą 20% zadanych obrażeń

*Od ulepszenia 4:* Jeśli HP celu jest poniżej 50%: moc końcowa +2  
Moneta 2: [Przy trafieniu krytycznym] Uszkadza 1. próg przełamania o wartość równą 20% zadanych obrażeń

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |
|          4 | Pycha   | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi co najmniej 6: moc monety +3

#### Pasywka bojowa: Opanowanie

*od ulepszenia 2; rezonans 2× Pycha*

Przy ataku na wroga z HP poniżej 25%: obrażenia +20%

#### Pasywka wsparcia: Dobijanie dla pewności

*od ulepszenia 3; posiadane 4× Pycha*

1 sojusznik o najwyższej Poczytalności zadaje +30% obrażeń przy atakach na wrogów z HP poniżej 25%

#### Kwestie

- **Pozyskanie Tożsamości:** Przybyłam tu, idąc z nurtem, i przetnę wszystko, co stanie mu na drodze.
- **Poranne powitanie:** Zwykle wstaję o świcie. Dopiero gdy stanę twarzą w twarz ze wschodzącym słońcem, czuję, że dzień się zaczął.
- **Popołudniowe powitanie:** Rodion… wciąż chce mi pokazać jakąś restaurację. To dla mnie obce, ale zdaje się, że niektórzy czerpią przyjemność także z jedzenia.
- **Wieczorne powitanie:** Kiedy chce się uporządkować myśli, pomaga spojrzenie w światło księżyca.
- **Rozmowa 1:** Jeśli przed panem stoi przeszkoda, proszę nie wahać się jej przeciąć. Nawet jeśli przyjdzie przy tym przeciąć własne serce, Kierowniku.
- **Rozmowa 2:** Nie lubię długich rozmów. Nie ma szczerszej rozmowy niż szczęk ostrzy.
- **Rozmowa 3:** Kto nosi miecz, siłą rzeczy staje się spokojny i szybki.
- **Rozmowa po synchronizacji 1:** Być tym, który prowadzi, to jak stanąć pośród bezkresnego morza. Bezradność i otchłań… a odwrotu nie ma.
- **Rozmowa po synchronizacji 2:** Jak daleko jest pan gotów się posunąć dla celu, Kierowniku? I jak wiele… jest pan w stanie oddać?
- **Bezczynność:** Technika tak dziś poszła naprzód, że plamy krwi znikają w mgnieniu oka. Jakby należało równie lekko zapominać o śmierci.
- **Synchronizacja:** Skoro pan tego pragnie… będę posłuszna.
- **Wybór do składu:** Zetnę ich.
- **Wejście na etap:** Czas skrzyżować ostrza.
- **Wybór w walce:** Proszę krótko.
- **Rozpoczęcie ataku:** Nie cofnę się.
- **Przełamanie wroga:** Wystarczy, by ciąć.
- **Przełamanie:** Mph!
- **Pokonanie wroga:** Owoc spokoju.
- **Śmierć sojusznika:** Ciężko panu, Kierowniku.
- **Udana próba:** Dobrze pan wie, jak używać ostrza.
- **Nieudana próba:** To moja wina, zaniedbałam ćwiczenia.
- **Zwycięstwo:** Widziałam drogę i tylko nią poszłam.
- **Zwycięstwo EX CLEAR:** Idąc z nurtem, ścięłam wszystkich.
- **Porażka:** Niczego nie żałuję.

### 00 Dyrektor G Corp. — Outis
Season 1: Orientation · G Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 76 (+2,6 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35%                                                                  |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Zatonięcie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Rozkaz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada na najwolniejszego sojusznika: Ochrona 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada na najwolniejszego sojusznika: Ochrona 2

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 5: moc umiejętności +2  
Moneta 1: [Przy trafieniu] Nakłada na najwolniejszego sojusznika: Ochrona 2

#### Umiejętność 2 (×2): Rozkaz natarcia

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          4 |        +10 |      1 |           −1 |    1 |
|          3 | Obżarstwo | Uderzenie |          5 |        +10 |      1 |           −1 |    1 |
|          4 | Obżarstwo | Uderzenie |          6 |        +10 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada na najwolniejszego sojusznika: Wzrost Obrażeń 1

*Od ulepszenia 2:* [Przy użyciu] Nakłada na najwolniejszego sojusznika: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu orłem] Nakłada na najwolniejszego sojusznika: Wzrost Obrażeń 2

*Od ulepszenia 4:* [Przy użyciu] Nakłada na najwolniejszego sojusznika: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Nakłada na najwolniejszego sojusznika: Wzrost Obrażeń 2

#### Umiejętność 3 (×1): Okrzyk bojowy

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          6 |        +16 |      1 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Ataku 2

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Mocy Ataku 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Zatonięcie 4

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |
|          4 | Lenistwo | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |

#### Pasywka bojowa: Podniesienie Morale

*od ulepszenia 2; rezonans 2× Lenistwo*

Na początku następnej tury nakłada na siebie i sojuszników sąsiadujących w tej turze na panelu sterowania: Przyspieszenie 2

#### Pasywka wsparcia: Determinacja

*od ulepszenia 3; posiadane 4× Lenistwo*

1 sojusznik o najwyższym aktualnym HP na początku walki zyskuje 1 losowy efekt: Wzrost Mocy Obrony 1, Wzrost Mocy Ataku 1 lub Ochrona 1

#### Kwestie

- **Pozyskanie Tożsamości:** Od tej chwili każdy, kto skrzywi się na mój widok, zostanie wydalony z szeregu.
- **Poranne powitanie:** W moim słowniku nie ma miejsca na zaspanie. Kto podczas wojny beztrosko się wyleguje, szybko ginie.
- **Popołudniowe powitanie:** Wszyscy tylko myślą, jak by się szwendać w poszukiwaniu jedzenia… Może trzymajmy w autobusie stały zapas racji polowych?
- **Wieczorne powitanie:** Od dawna nie przespałam porządnie nocy. Widziałam na własne oczy, że wystarczy na chwilę zamknąć oczy, a wszystko może obrócić się w ruinę.
- **Rozmowa 1:** Nie sądziłam, że go tu spotkam. Bohatera pola bitwy, który zniknął zaraz po wojnie…
- **Rozmowa 2:** Owadzie roje nie znają słowa “odwrót”. Szarżują bez cienia wahania i obgryzają nawet trupy.
- **Rozmowa 3:** Moi dawni podwładni… na jeden mój gest szarżowali tak długo, aż ze wszystkiego, co żyło, zostawały same skorupy. W przeciwieństwie do tych tutaj.
- **Rozmowa po synchronizacji 1:** Wciąż nie mogę przywyknąć do błękitnego nieba. Do tego, że mogę swobodnie oddychać. I że dzień nie zaczyna się od wrzasków i okrzyków.
- **Rozmowa po synchronizacji 2:** Słuchać rozkazów kogoś bez doświadczenia bojowego - w moim słowniku to było nie do przyjęcia. Ale… uczę się, że od każdej reguły są wyjątki.
- **Bezczynność:** Może zarządzić apel całego oddziału…
- **Synchronizacja:** Czołem! Dołożę wszelkich starań.
- **Wybór do składu:** Gotowa do natarcia!
- **Wejście na etap:** Liczę i tym razem na pańskie dowodzenie.
- **Wybór w walce:** Potrzebuje pan rady?
- **Rozpoczęcie ataku:** Nacieram.
- **Przełamanie wroga:** Znalazłam słaby punkt.
- **Przełamanie:** Tsk!
- **Pokonanie wroga:** Dokąd teraz?
- **Śmierć sojusznika:** Dziś apel całego oddziału.
- **Udana próba:** Znakomite dowodzenie.
- **Nieudana próba:** Nie każdy rozkaz może być doskonały.
- **Zwycięstwo:** Gorsi od owadzich rojów.
- **Zwycięstwo EX CLEAR:** Przyznaję. Pańskie umiejętności dowódcze dorównują moim.
- **Porażka:** Gdybym tylko miała naczelne dowództwo…

### 000 Dyrektor Południowej Sekcji 6 Stowarzyszenia Seven — Outis
Standard · Fikserzy, Stowarzyszenie Seven

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 86 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 5–6 / 5–7 / 5–8 / 5–8                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 60%                                                                        |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230406                                                                   |

#### Umiejętność 1 (×3): Analiza predykcyjna

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          5 |         +4 |      1 |           +0 |    1 |
|          3 | Obżarstwo | Uderzenie |          6 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* W starciu siła starcia celu -1  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Paraliż 1

*Od ulepszenia 2:* W starciu siła starcia celu -2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Paraliż 1

*Od ulepszenia 4:* W starciu siła starcia celu -2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Paraliż 1  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 1

#### Umiejętność 2 (×2): Dowodzenie w terenie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Lenistwo | Cięcie |          5 |         +5 |      2 |           +0 |    1 |

*Od ulepszenia 1:* W starciu siła starcia celu -1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Poziomu Obrony 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Rozerwanie (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę: Spadek Poziomu Obrony 2

*Od ulepszenia 2:* W starciu siła starcia celu -2  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Obrony 2  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Obrony 2

*Od ulepszenia 4:* W starciu siła starcia celu -2  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Obrony 2  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Obrony 2

#### Umiejętność 3 (×1): Wykorzystanie luki

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          6 |         +2 |      3 |           +0 |    1 |

*Od ulepszenia 3:* W starciu siła starcia celu -2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Ataku 2  
Moneta 3: [Przy trafieniu] Dodatkowe obrażenia od Cięcia równe 15% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: Analiza Słabości

*Od ulepszenia 4:* W starciu siła starcia celu -2  
Jeśli [Rozerwanie] celu wynosi co najmniej 7: moc monety +2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Poziomu Ataku 2  
Moneta 3: [Przy trafieniu] Dodatkowe obrażenia od Cięcia równe 15% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: Analiza Słabości

#### Obrona: Poprowadzę

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |         13 |         +4 |      1 |           +5 |    1 |
|          4 | Obżarstwo | obrona: blok |         13 |         +7 |      1 |           +5 |    1 |

[Przy użyciu] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Obrony 1

#### Pasywka bojowa: Rozpoznanie słabości

*od ulepszenia 2; rezonans 3× Obżarstwo*

Przy ataku typem, który jest słabym punktem celu lub na który cel ma Podatność: obrażenia +10%

#### Pasywka wsparcia: Wymiana informacji

*od ulepszenia 3; posiadane 4× Obżarstwo*

Gdy 1 najszybszy sojusznik atakuje typem, który jest słabym punktem celu lub na który cel ma Podatność: jego obrażenia +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Hm, tu Outis. Masz jakąś sprawę?
- **Poranne powitanie:** To pora przygotowań do pracy, więc niewiele mogę teraz dla ciebie zrobić… No dobrze, posłucham.
- **Popołudniowe powitanie:** Obiad? Ach, zostaw tam. Jestem zajęta czytaniem… Ach, chodziło o to, żeby wyjść razem coś zjeść? Wybacz, nie mam czasu.
- **Wieczorne powitanie:** Nie martw się o mnie, wyjdź z pracy przede mną. Przełożony powinien brać na siebie trudne sprawy, to oczywiste.
- **Rozmowa 1:** Mógłbyś kupić mi filiżankę czarnej herbaty? Zapłać tym. Kup i coś dla siebie.
- **Rozmowa 2:** Nie mogę ci poświęcić wiele czasu… ale skoro tak czekasz, to posłucham. O co chodzi?
- **Rozmowa 3:** Praca w terenie nie jest zła… ale za biurkiem jednak czuję się pewniej.
- **Rozmowa po synchronizacji 1:** Choć Sekcja 6 jest na samym dole, ma sporo cennych ludzi. Ostatnio wpadło mi w oko kilka talentów… I gust do napojów mamy podobny.
- **Rozmowa po synchronizacji 2:** …Więc, ponieważ ufam ci szczególnie, chciałabym poznać twoje zdanie. …Przysnąłeś? Hm, widać praca dała ci w kość. Dam ci specjalne pół dnia wolnego, idź odpocznij. Porozmawiamy, jak dojdziesz do siebie.
- **Bezczynność:** Tu Outis, dyrektor Południowej Sekcji 6. Chwilowo mnie nie ma, więc w ważnej sprawie proszę zostawić wiadomość po sygnale.
- **Synchronizacja:** Czyli więcej pracy w terenie… No dobrze. Dowodzenie w terenie to też doświadczenie.
- **Wybór do składu:** Potrzebny dowódca w terenie?
- **Wejście na etap:** …Chodźmy.
- **Wybór w walce:** O co chodzi, masz jakieś uwagi?
- **Rozpoczęcie ataku:** Sama się tym zajmę.
- **Przełamanie wroga:** Same luki.
- **Przełamanie:** Kh…
- **Pokonanie wroga:** Padł.
- **Własna śmierć:** Jednak… teren to nie dla mnie…
- **Udana próba:** Przewidziany wynik.
- **Nieudana próba:** Przewidywania… chybione.
- **Zwycięstwo:** Przyjemny spacerek. Wracam za biurko.
- **Zwycięstwo EX CLEAR:** Rozszalałam się bardziej, niż myślałam… Szkoda takich umiejętności, by marnowały się za biurkiem.
- **Porażka:** Tsk… Już… tak zardzewiałam.

### 000 Fikser Biura Trzonowiec — Outis
Season 2: Reminiscence [Specjalne Wydarzenie Listy Obecności] · Fikserzy, Biuro Trzonowiec

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 2: Reminiscence [Specjalne Wydarzenie Listy Obecności]              |
| HP                        | 68 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20231004                                                                   |

#### Umiejętność 1 (×3): Zaczekaj!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          4 |         +6 |      1 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +7 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Gdy ta umiejętność zostanie odrzucona: licznik Drżenia na sobie +3  
Moneta 1: [Przy trafieniu orłem] Obniża własny próg przełamania o wartość licznika Drżenia na sobie (maks. 10)

*Od ulepszenia 2:* Po odrzuceniu tej umiejętności: licznik Drżenia na sobie +4  
[Przy użyciu] Licznik Drżenia na sobie +2  
Przy liczniku Drżenia 6+: moc końcowa +1  
Moneta 1: [Przy trafieniu] Obniża własny próg przełamania o wartość licznika Drżenia na sobie (maks. 10)

*Od ulepszenia 4:* Po odrzuceniu tej umiejętności: licznik Drżenia na sobie +4  
[Przy użyciu] Licznik Drżenia na sobie +2  
Przy liczniku Drżenia 6+: moc końcowa +2  
Moneta 1: [Przy trafieniu] Obniża własny próg przełamania o wartość licznika Drżenia na sobie (maks. 10)

#### Umiejętność 2 (×2): Rozpłatanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          2 |         +5 |      3 |           +4 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich swoich slotów umiejętności  
Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Drżenie 1  
Moneta 3: [Przy trafieniu] Jeśli licznik Drżenia na sobie wynosi co najmniej 6, wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1

*Od ulepszenia 2:* Po odrzuceniu, zyskuje: Wzrost Poziomu Ataku 1  
[Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich swoich slotów  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 1  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 1  
Moneta 3: [Przy trafieniu] Jeśli licznik Drżenia na sobie wynosi co najmniej 6, wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1

*Od ulepszenia 4:* Po odrzuceniu, zyskuje: Wzrost Poziomu Ataku 1  
[Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich swoich slotów  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 2  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 2  
Moneta 3: [Przy trafieniu] Jeśli licznik Drżenia na sobie wynosi co najmniej 6, wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1

#### Umiejętność 3 (×1): Śmiała decyzja

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Odrzuca umiejętności ze wszystkich swoich slotów umiejętności, zaczynając od najwyższej rangi.  
Zużywa licznik Drżenia (10), by zyskać: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 4  
Moneta 1: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto licznik Drżenia: licznik Drżenia +3  
Moneta 2: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1  
Moneta 3: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1  
Moneta 4: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1

*Od ulepszenia 4:* [Przy użyciu] Odrzuca umiejętności ze wszystkich swoich slotów umiejętności, zaczynając od najwyższej rangi.  
Zużywa licznik Drżenia (10), by zyskać: moc monety +2  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 4  
Moneta 1: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto licznik Drżenia: licznik Drżenia +3  
Moneta 2: [Przy trafieniu] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1  
Moneta 3: [Przy trafieniu] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1  
Moneta 4: [Przy trafieniu] Wywołuje: Wybuch Drżenia. Licznik Drżenia celu -1

#### Obrona: Lek na kaca

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +5 |      1 |           +0 |    1 |
|          4 | Lenistwo | obrona: blok |         12 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich swoich slotów umiejętności

*Od ulepszenia 4:* [Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich swoich slotów umiejętności

#### Pasywka bojowa: Pijackie przechwałki

*od ulepszenia 2; posiadane 5× Lenistwo*

Przy Wybuchu Drżenia na wrogu zadaje obrażenia od Lenistwa równe 30% obrażeń przełamania (maks. 20, z zaokrągleniem w dół)

#### Pasywka wsparcia: Kij i marchewka

*od ulepszenia 3; posiadane 3× Lenistwo*

1 sojusznik o najwyższym liczniku Drżenia zyskuje +1 do licznika Drżenia otrzymywanego z efektów umiejętności

#### Kwestie

- **Pozyskanie Tożsamości:** Ach… o co chodzi? Głowa mi huczy, mów trochę wolniej.
- **Poranne powitanie:** Ugh… wciąż kac… Ach, zlecenie? Wybacz, ale poproś kogoś innego w biurze… ueh.
- **Popołudniowe powitanie:** Fuu, wreszcie wracam do siebie. Dziś obiad bez kieliszka do posiłku.
- **Wieczorne powitanie:** Ach, wieczorem mam umówione spotkanie. Wybacz. …Czy nie chodzi o picie? A co mam zrobić! To ważne spotkanie z kontrahentem.
- **Rozmowa 1:** Czasem trzeba podjąć śmiałą decyzję.
- **Rozmowa 2:** O przyjaciół warto dbać. Nigdy nie wiadomo, kiedy i gdzie się przydadzą. …Interesowność? Nic nie rozumiesz. Nie chodziło mi wyłącznie o pieniądze.
- **Rozmowa 3:** Ech… Już się martwię. Do tego zlecenia trzeba jechać pociągiem Warp, a w nim zawsze mnie mdli… Tsk, nawet bez picia mnie mdli!
- **Rozmowa po synchronizacji 1:** Ja też, przynajmniej w walce, bywam ostrożna. Patrz. W takiej chwili zamiast od razu rozpłatać wroga, spokojnie blokuję, a potem! Załatwiam.
- **Rozmowa po synchronizacji 2:** W Zaułkach takie walki to była codzienność. Dlatego jeśli nie ma potrzeby się wychylać, wolałabym zostawić to tamtym dwóm… Ale cóż, nie wszystko idzie po mojej myśli.
- **Bezczynność:** Woda… muszę się napić wody…
- **Synchronizacja:** Nie wydaje mi się, żebym aż ja musiała się wtrącać… ale cóż, skoro prosisz. Zgoda.
- **Wybór do składu:** Ach… ruszamy?
- **Wejście na etap:** Z-zaraz. Powoli…
- **Wybór w walce:** Co, jakiś problem?
- **Rozpoczęcie ataku:** To co, zabawimy się?
- **Przełamanie wroga:** Ach~ Nie wyczułam siły…
- **Przełamanie:** Tch.
- **Pokonanie wroga:** Ciężko! Fuu, więc lepiej sam się dobrze uchylaj.
- **Własna śmierć:** Ach… za bardzo rzuciłam się sama… Głupio… wyszło.
- **Udana próba:** Hm? Jakoś bez polotu…
- **Nieudana próba:** Cholera… trzeba było najpierw wytrzeźwieć.
- **Zwycięstwo:** Ot, efekt rozsądnie użytej siły. Nieźle, co?
- **Zwycięstwo EX CLEAR:** Mam opowieść na następną popijawę. Wszystko perfekcyjnie… Hi, hi.
- **Porażka:** To niemożliwe… Ha, przeze mnie?

### 00 Południowa Sekcja 4 Stowarzyszenia Cinq — Outis
Standard · Fikserzy, Stowarzyszenie Cinq

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 82 (+2,82 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Oddech                                                                     |
| Data aktualizacji         | 20231221                                                                   |

#### Umiejętność 1 (×3): Marche

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Pycha  | Przebicie |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 2  
Moneta 1: [Przy trafieniu orłem] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Zyskuje: [Oddech] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 2  
[Przy użyciu] W następnej turze ten slot zyskuje: [Prowokacja] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 2  
[Przy użyciu] W następnej turze ten slot zyskuje: [Prowokacja] 3  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] (licznik +1)

#### Umiejętność 2 (×2): Punition

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          3 |         +5 |      2 |           −1 |    1 |
|          3 | Przygnębienie | Przebicie |          4 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 2:* Jeśli własna szybkość jest wyższa niż celu: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
[Przy użyciu] W następnej turze ten slot zyskuje: [Prowokacja] 2  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 2

*Od ulepszenia 4:* Jeśli własna szybkość jest wyższa niż celu: moc monety +2  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
[Przy użyciu] W następnej turze ten slot zyskuje: [Prowokacja] 4  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 2

#### Umiejętność 3 (×1): Balestra Fente

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          8 |        +14 |      1 |           −1 |    1 |

*Od ulepszenia 3:* Jeśli [Oddech] na sobie wynosi 7+: moc końcowa +2  
[Po wygranym starciu] Zyskuje efekt [Oddech] równy liczbie starć (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyzwanie na Pojedynek - Outis]  
Moneta 1: [Przy trafieniu] Nakłada na następną turę na 2 najwolniejszych sojuszników: Przyspieszenie 1  
Moneta 1: [Przy trafieniu krytycznym] Obrażenia krytyczne +50%

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi 7+: moc końcowa +4  
[Po wygranym starciu] Zyskuje efekt [Oddech] równy liczbie starć (maks. 10)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyzwanie na Pojedynek - Outis]  
Moneta 1: [Przy trafieniu] Nakłada na następną turę na 2 najwolniejszych sojuszników: Przyspieszenie 2  
Moneta 1: [Przy trafieniu krytycznym] Obrażenia krytyczne +70%

#### Obrona: Retraite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Pycha   | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Jeśli własna szybkość jest wyższa niż atakującego: moc monety +1  
[Po udanym uniku] Zyskuje: [Oddech] 1 (maks. 5)

*Od ulepszenia 4:* Im większa przewaga szybkości nad atakującym, tym wyższa moc monety (+1 za każdy 1 pkt różnicy szybkości, maks. 3)  
[Po udanym uniku] Zyskuje: [Oddech] 1 (maks. 10)

#### Pasywka bojowa: Zbicie

*od ulepszenia 2; posiadane 3× Pycha*

Po udanym uniku zyskuje na następną turę: [Przyspieszenie] 1 (maks. 3 razy)

#### Pasywka bojowa: Zbicie

*od ulepszenia 4; posiadane 3× Pycha*

Po udanym uniku zyskuje na następną turę: [Przyspieszenie] 1 i obniża własny próg przełamania o 5 (maks. 3 razy)

#### Pasywka wsparcia: Rada mentora

*od ulepszenia 3; rezonans 3× Pycha*

Jeśli szybkość 1 najszybszego sojusznika jest wyższa niż wszystkich wrogów: siła starcia tego sojusznika +1

#### Pasywka wsparcia: Rada mentora

*od ulepszenia 4; rezonans 3× Pycha*

Jeśli szybkość 1 najszybszego sojusznika jest wyższa niż wszystkich wrogów: siła starcia tego sojusznika +1  
Jeśli sojusznik objęty efektem jest Fikserem Stowarzyszenia Cinq: obrażenia od Przebicia tej postaci +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Przyjmij wyzwanie. Albo uciekaj w niesławie.
- **Poranne powitanie:** Czy noc minęła panu spokojnie? Wybaczy pan krótkie powitanie. Zaraz mam kolejne zajęcia.
- **Popołudniowe powitanie:** Aha, zamierza pan zjeść obiad tutaj. Proste i szybkie, ale wykwintne jednodaniowe posiłki mają swój urok. W takim razie pozwolę sobie już wstać.
- **Wieczorne powitanie:** Udaje się pan na spoczynek. Proszę dobrze wypocząć.
- **Rozmowa 1:** Patrol… to nie jest. W zaułkach zawsze znajdą się chętni na pojedynek w zastępstwie, więc po prostu krążę w celach handlowych.
- **Rozmowa 2:** W walce każdy ruch ma znaczenie… ale ja uważam, że najważniejsze jest jedno starcie. To jedno, w które wkłada się szczere postanowienie, by przebić przeciwnika na wylot.
- **Rozmowa 3:** Walka z wieloma przeciwnikami naraz jest wprawdzie daleka od naszego stylu. Ale jeśli będą nadciągać gęsiego wąskim zaułkiem, poradzę sobie z każdą ich liczbą.
- **Rozmowa po synchronizacji 1:** Sztuka nie polega wyłącznie na władaniu mieczem. Często przychodzi walczyć z wrogiem tak bliskim, że długie ostrze tylko zawadza. Na taką okazję trzeba mieć w zanadrzu choć jedną tajną technikę.
- **Rozmowa po synchronizacji 2:** Gdy wróg rzuca się na mnie rozjuszony, to jest właśnie największa szansa. Mogę bowiem obrócić jego własną siłę przeciw niemu. I to bez żadnego wysiłku.
- **Bezczynność:** Jeśli nie ma pan szczególnej sprawy… oddalę się na chwilę.
- **Synchronizacja:** Jeśli zechce mnie pan docenić, będzie to dla mnie zaszczyt. Nadal postaram się pana nie rozczarować.
- **Wybór do składu:** Zawsze w gotowości.
- **Wejście na etap:** Gdzie jest mój przeciwnik?!
- **Wybór w walce:** … Teraz jestem zajęta.
- **Rozpoczęcie ataku:** Idealny dystans.
- **Przełamanie wroga:** Hmf, przewidywalne.
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Oto moje zwycięstwo.
- **Własna śmierć:** Khh… Cóż za… hańba…
- **Udana próba:** Hm, nie był to trudny fortel.
- **Nieudana próba:** … Takiego pojedynku nie przewidziałam…
- **Zwycięstwo:** Czysty pojedynek. Wszyscy zamilkli wobec tego miecza.
- **Zwycięstwo EX CLEAR:** Gdyby uwiecznić ten pojedynek na płótnie, z pewnością powstałoby arcydzieło.
- **Porażka:** Przyjęcie wyniku z godnością to także etykieta pojedynkującego się… prawda?

### 000 Lobotomy E.G.O:: Zaczarowana Kula — Outis
Walpurgisnacht - II · Centrala Lobotomy, Ekwipunek E.G.O, L Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - II                                                        |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −3                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20240111                                                                   |

#### Umiejętność 1 (×3): Zapłon

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Gniew  | Uderzenie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: [Czarny Płomień] 1  
Moneta 2: [Przy trafieniu] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

*Od ulepszenia 2:* Za każde 3 punkty efektu [Oparzenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: [Czarny Płomień] 1  
Moneta 2: [Przy trafieniu] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

*Od ulepszenia 4:* Za każde 3 punkty efektu [Oparzenie] celu: moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Czarny Płomień] 1  
Moneta 2: [Przy trafieniu] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

#### Umiejętność 2 (×2): Detonacja zaczarowanej kuli

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Jeśli [Zaczarowana Kula] wynosi mniej niż 4: [Zaczarowana Kula] +1, a na następną turę nakłada efekt [Czarny Płomień] o wartości efektu [Zaczarowana Kula]  
Moneta 2: [Przy trafieniu orłem] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

*Od ulepszenia 2:* Za każde 6 punktów efektu [Oparzenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Jeśli [Zaczarowana Kula] wynosi mniej niż 4: [Zaczarowana Kula] +1, a na następną turę nakłada efekt [Czarny Płomień] o wartości efektu [Zaczarowana Kula]  
Moneta 2: [Przy trafieniu] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

*Od ulepszenia 4:* Za każde 6 punktów efektu [Oparzenie] celu: moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Jeśli [Zaczarowana Kula] wynosi mniej niż 4: [Zaczarowana Kula] +1, a na następną turę nakłada efekt [Czarny Płomień] o wartości efektu [Zaczarowana Kula]  
Moneta 2: [Przy trafieniu] Nakłada efekt [Oparzenie] o wartości efektu [Czarny Płomień] celu

#### Umiejętność 3 (×1): Strzał zaczarowaną kulą

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |         15 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Obrażenia +0,5% za każdy punkt wartości efektu [Oparzenie] celu (maks. 15%)  
  
[Przed atakiem] [Zaczarowana Kula] +1  
- Traci Poczytalność równą ([Zaczarowana Kula] - 1) x 5  
- Waga ataku zmienia się na wartość efektu [Zaczarowana Kula]  
- Przy Poczytalności 10 lub mniejszej z 50% szansą atakuje na oślep  
  
[Po ataku] Jeśli [Zaczarowana Kula] wynosi 7, zeruje się (liczy się jako zużycie ostatniej kuli)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę efekt [Czarny Płomień] o wartości efektu [Zaczarowana Kula]

*Od ulepszenia 4:* Obrażenia +1% za każdy punkt wartości efektu [Oparzenie] celu (maks. 30%)  
  
[Przed atakiem] [Zaczarowana Kula] +1  
- Traci Poczytalność równą ([Zaczarowana Kula] - 1) x 5  
- Waga ataku zmienia się na wartość efektu [Zaczarowana Kula]  
- Przy Poczytalności 10 lub mniejszej z 50% szansą atakuje na oślep  
  
[Po ataku] Jeśli [Zaczarowana Kula] wynosi 7, zeruje się (liczy się jako zużycie ostatniej kuli)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę efekt [Czarny Płomień] o wartości efektu [Zaczarowana Kula]

#### Obrona: Cena kuli

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |
|          4 | Pycha   | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] [Zaczarowana Kula] +1 (1 raz na turę)  
[Na koniec umiejętności] Traci Poczytalność równą wartości efektu [Zaczarowana Kula]

*Od ulepszenia 4:* [Przy użyciu] [Zaczarowana Kula] +1 (1 raz na turę)  
[Przy użyciu] Moc końcowa rośnie o ([Zaczarowana Kula] x 2)  
[Na koniec umiejętności] Traci Poczytalność równą wartości efektu [Zaczarowana Kula]

#### Pasywka bojowa: Fajka strzelca

*od ulepszenia 2; posiadane 3× Pycha*

Jeśli poziom obrony głównego celu jest obniżony o co najmniej 4: przed atakiem zyskuje efekt [Oddech] o wartości ([Oparzenie] głównego celu / 2) (maks. 20 na turę)

#### Pasywka bojowa: Fajka strzelca

*od ulepszenia 4; posiadane 3× Pycha*

Jeśli poziom obrony głównego celu jest obniżony o co najmniej 4: przed atakiem zyskuje efekt [Oddech] o wartości efektu [Oparzenie] głównego celu (maks. 20 na turę)

#### Pasywka wsparcia: Praca na zlecenie

*od ulepszenia 3; rezonans 3× Pycha*

Obrażenia umiejętności E.G.O 1 sojusznika o najwyższej Poczytalności +10%

#### Pasywka wsparcia: Praca na zlecenie

*od ulepszenia 4; rezonans 3× Pycha*

Obrażenia umiejętności E.G.O 1 sojusznika o najwyższej Poczytalności +10%  
Jeśli umiejętność E.G.O zużywa co najmniej 7 zasobów E.G.O: dodatkowo obrażenia +5%

#### Kwestie

- **Pozyskanie Tożsamości:** Proszę nie stawać przede mną. Chyba że chce pan zostać jednym z celów kuli, w której mieszka diabeł.
- **Poranne powitanie:** Proszę nie przywykać do porannej ciszy. Zaraz rozlegnie się huk kuli przebijającej szybę izolatki.
- **Popołudniowe powitanie:** W innych działach cięte i szarpane rany uchodzą chyba za swego rodzaju ordery. Czcze gadanie. W tym dziale orderem jest już samo przetrwanie.
- **Wieczorne powitanie:** Po zgaszeniu świateł trzeba być jeszcze czujniejszym. To coś mierzy do nas nawet w ciemności.
- **Rozmowa 1:** Gdybym tu nie trafiła, kto wie, czy nie zostałabym żołnierzem jakiegoś Skrzydła. Kiedy wszyscy uciekali z krzykiem, ja z rozgrzaną bronią w ręku uczyłam się precyzyjnie mierzyć w tutejszą ciemność, gęstą od chemicznego dymu.
- **Rozmowa 2:** Jako szefowa Zespołu Szkoleniowego uczę tylko jednego. Że tutaj nie wolno ufać ludzkiemu rozumowi. Nawet mojemu.
- **Rozmowa 3:** Podobno niektórzy z zespołu podziwiają mnie jak bohaterkę, a inni boją się mnie jak bezdusznej, zimnej zabójczyni. Zabawne, prawda? A ja zawsze tylko wykonywałam rozkazy Kierownika.
- **Rozmowa po synchronizacji 1:** Najbardziej wahałam się przy tym, jak nazwać to, w co mierzy moja lufa. Myśl, że kula przebije im serce i przestrzeli skroń, w końcu psuła mi celność… Po rozmowie z panią Hod zmieniłam zdanie. To, w co mierzy ta lufa, to tylko… cele.
- **Rozmowa po synchronizacji 2:** Wiem. Kiedyś skończą się kule, a ostatnia poleci w moją głowę. I trafi bezboleśnie, w sam środek. Tak jak wszystko, w co kiedykolwiek mierzyłam.
- **Bezczynność:** Ciekawe, czy od tych kul płaci się podatek. Czy to, co pochodzi od Anomalii, nie podlega ograniczeniom, czy też Lobotomy płaci i za to.
- **Synchronizacja:** Przypomina mi się, jak to coś zaproponowało mi umowę.
- **Wybór do składu:** Zawsze jestem gotowa.
- **Wejście na etap:** Pora, by posypały się łuski.
- **Wybór w walce:** Celuję. Proszę szybko mówić, o co chodzi…
- **Rozpoczęcie ataku:** Dla jednego doskonałego strzału.
- **Przełamanie wroga:** Trafienie.
- **Przełamanie:** Khh…
- **Pokonanie wroga:** Spokojnie, nie będzie bolało.
- **Własna śmierć:** …Umowa na tym się nie skończy…
- **Udana próba:** Wszak ta kula trafi we wszystko.
- **Nieudana próba:** Choć teraz wygląda to na pudło, kula wróci. Taka jest umowa.
- **Zwycięstwo:** Kule będą się tworzyć dalej, a spust będzie dalej naciskany.
- **Zwycięstwo EX CLEAR:** Jeśli Kierownik rozkaże, kula przebije wszystko, wszędzie i każdego. Nawet ukochaną osobę.
- **Porażka:** Widać w mojej lufie wciąż zostało jakieś niewytłumaczalne wahanie.

### 000 Chief Butler Wuthering Heights — Outis
Season 4: Clear All Cathy · Fikserzy, Wuthering Heights

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 4: Clear All Cathy                                                  |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −3                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Zatonięcie                                                                 |
| Data aktualizacji         | 20240328                                                                   |

#### Umiejętność 1 (×3): Pukanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 7: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 5: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

#### Umiejętność 2 (×2): Ścieranie kurzu

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Przygnębienie | Uderzenie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 2:* [Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* [Przy użyciu] Przy [Zatonięcie] celu 5+: moc monety +1  
[Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2

#### Umiejętność 3 (×1): Jak pani rozkaże

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* [Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 3  
Moneta 4: [Przy trafieniu] Cel z efektem [Echo Dworu]: obrażenia od Przygnębienia równe połowie mocy [Zatonięcie] celu (maks. 20)

*Od ulepszenia 4:* [Przy użyciu] Przy [Zatonięcie] celu 7+: moc monety +1  
[Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Echo Dworu] 3  
Moneta 4: [Przy trafieniu] Cel z efektem [Echo Dworu]: obrażenia od Przygnębienia równe mocy [Zatonięcie] celu (maks. 30)

#### Obrona: Bezczelny głupiec…!

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          3 |        +10 |      1 |           −3 |    1 |
|          4 | Przygnębienie | obrona: unik |          4 |        +10 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Po udanym uniku] Nakłada: [Zatonięcie] 1 (maks. 3 razy na turę)

*Od ulepszenia 4:* [Po udanym uniku] Nakłada: [Zatonięcie] 1 (maks. 6 razy na turę)

#### Pasywka bojowa: Głos pani…!

*od ulepszenia 2; rezonans 3× Przygnębienie*

- W starciu z celem o Poczytalności poniżej -25: siła starcia +1, obrażenia +10%  
- Obrażenia zadawane celom z efektem [Echo Dworu] +15%  
- Po wygranym starciu z wszystkimi monetami odzyskuje 10 pkt Poczytalności. Gdy Poczytalność jest już maksymalna, zyskuje na następną turę: [Wzrost Poziomu Ataku] 2 (2 razy na turę)

#### Pasywka bojowa: Głos pani…!

*od ulepszenia 4; rezonans 3× Przygnębienie*

- W starciu z celem o Poczytalności poniżej 0: siła starcia +1, obrażenia +20%  
- Obrażenia zadawane celom z efektem [Echo Dworu] +30%  
- Po wygranym starciu z wszystkimi monetami odzyskuje 10 pkt Poczytalności. Gdy Poczytalność jest już maksymalna, zyskuje na następną turę: [Wzrost Poziomu Ataku] 3 (2 razy na turę)

#### Pasywka wsparcia: Szkolenie Butlerów

*od ulepszenia 3; posiadane 4× Przygnębienie*

Gdy 1 sojusznik o najwyższej Poczytalności prowadzi starcie z celem o Poczytalności poniżej -25: siła starcia +1

#### Kwestie

- **Pozyskanie Tożsamości:** Czy otrzepał pan porządnie błoto z butów? Usilnie radzę, by w tej rezydencji nie dotykał pan bez mojego pozwolenia ani jednego mebla.
- **Poranne powitanie:** Pora dać tej rezydencji odetchnąć. No już, rozsunąć zasłony. Na oścież, żeby porywisty wiatr i garść słońca dotarły aż do jej płuc.
- **Popołudniowe powitanie:** Jeśli jest panu zimno, proszę ogrzać się przy tym kominku. To zapewne jedyne miejsce w tej rezydencji, w którym może pan zaznać ciepła.
- **Wieczorne powitanie:** Szaleje burza. Dlatego zostawię okno otwarte. Wtedy jaśnie pani… słowa jaśnie pani będzie słychać wyraźniej.
- **Rozmowa 1:** Jeśli czegoś pan szuka, proszę mi powiedzieć. Rozmieszczenie każdej sztuki zastawy i każdego mebla w tym miejscu mam w garści.
- **Rozmowa 2:** Dwie i pół łyżeczki syropu, temperatura umiarkowanie letnia, dokumenty na dziś leżą na biurku. Do polowania na szalonego wilka zostało niewiele, a my wszyscy, co do jednego, jesteśmy gotowi.
- **Rozmowa 3:** Wszyscy moi poprzednicy spoczywają pod tą rezydencją. Ta bezterminowa umowa wydaje się nie mieć końca, lecz z pewnością nadejdzie dzień jej wypełnienia.
- **Rozmowa po synchronizacji 1:** Czasem z głębi tej ziemi przychodzi nieznośne pragnienie… lecz znoszę je dla dnia, w którym zostanę wynagrodzona. Jakaż to będzie rozkosz, gdy po wszystkich udrękach wreszcie przełknę ten jeden łyk…
- **Rozmowa po synchronizacji 2:** Jesteśmy istotami, które zawarły umowę z ziemią, na której stoi ta rezydencja. Dopóki ta umowa nie zostanie wypełniona, nic nie śmie nas powstrzymać. Ani nawałnica, ani pioruny, ani ten przeklęty wilk.
- **Bezczynność:** Od chwili, gdy postawił pan stopę w tej rezydencji, jaśnie pani wyczuje pana, gdziekolwiek się pan ukryje.
- **Synchronizacja:** Ach, to dar od jaśnie pani. Przyjmuję go z wdzięcznością.
- **Wybór do składu:** Zdaje się, że pora przyjąć nieproszonych gości.
- **Wejście na etap:** Wrócę przed następnym obiadem.
- **Wybór w walce:** Czy coś panu nie odpowiada?
- **Rozpoczęcie ataku:** Jeśli ktoś choćby czubkiem palca tknie tę ziemię i jaśnie panią…
- **Przełamanie wroga:** Nieproszony gość ma leżeć płasko.
- **Przełamanie:** Słyszę… ten szum wody wzywający mnie z dołu…
- **Pokonanie wroga:** Wszystko, czego nie zaproszono, zostanie uprzątnięte.
- **Własna śmierć:** Nie, jeszcze nie… nie przed tym jednym łykiem tej wody…
- **Udana próba:** Wykonane zgodnie z poleceniem.
- **Nieudana próba:** To mój błąd, przepraszam. …Jaśnie pani.
- **Zwycięstwo:** Dobrze, wracamy do Wuthering Heights. Mamy w rezydencji mnóstwo zaległej pracy.
- **Zwycięstwo EX CLEAR:** Patrzy pani, jaśnie pani. Dziękuję za pochwałę. Nieproszeni goście zostali uprzątnięci co do jednego.
- **Porażka:** Zabrakło… szkolenia i przygotowania. Przepraszam, jaśnie pani.

### 00 Student pointylizmu Serdecznego Palca — Outis
Standard · Palce, Student, Pointylizm, Serdeczny Palec

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 69 (+2,26 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20240516                                                                   |

#### Umiejętność 1 (×3): Kropkowanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Żądza  | Przebicie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* Jeśli [Krwawienie] celu wynosi co najmniej 6: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi 6+: siła starcia +1  
Jeśli [Krwawienie] celu wynosi 10+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

#### Umiejętność 2 (×2): Krwawy obraz

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          4 |         +4 |      2 |           +0 |    1 |
|          3 | Gniew  | Przebicie |          5 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] 20% szans na 1 ponowne użycie monety. Szansa +20% za każdy negatywny efekt celu  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 2:* Jeśli [Krwawienie] celu wynosi co najmniej 6: siła starcia +1  
Moneta 2: [Przy trafieniu] 20% szans na 1 ponowne użycie monety. Szansa +20% za każdy negatywny efekt celu  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Gdy własny efekt monety powtarza monetę, nakładany licznik efektu [Krwawienie] +1

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: siła starcia +2  
Moneta 2: [Przy trafieniu] 40% szans na ponowne użycie monety. Szansa +20% za każdy negatywny efekt celu (maks. 2 ponowne użycia na umiejętność)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Gdy własny efekt monety powtarza monetę, nakładany licznik efektu [Krwawienie] +1

#### Umiejętność 3 (×1): Kontrola dzieła

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Przebicie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Obrażenia +10% za każdy negatywny efekt celu (maks. 30%)  
[Przy użyciu] Nakłada na następną turę na sojuszników sąsiadujących na panelu sterowania: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada 1 losowy efekt spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] (wartość 3)  
Moneta 2: [Po ataku] Jeśli cel wpadł w stan przełamania lub zginął, nakłada na następną turę na 1 innego sojusznika o najwyższej Poczytalności: [Wzrost Obrażeń od Przebicia] 1

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Obrażenia +12,5% za każdy negatywny efekt celu (maks. 50%)  
[Przy użyciu] Nakłada na następną turę na sojuszników sąsiadujących na panelu sterowania: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada 1 losowy efekt spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] (wartość 3)  
Moneta 2: [Po ataku] Jeśli cel został przełamany lub zginął, nakłada na następną turę na 1 innego sojusznika o najwyższej Poczytalności: [Wzrost Obrażeń od Przebicia] 1. Jeśli cel należy do Palca Serdecznego, dodatkowo nakłada: [Wzrost Mocy Przebicia] 1

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Żądza   | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety +3

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety +7

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 1*

Ta Tożsamość jest traktowana wyłącznie jako nakładająca efekt [Krwawienie]. Umiejętności losowo nakładające [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] nie są przez ten efekt uznawane za umiejętności nakładające te słowa kluczowe.

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 2*

Ta Tożsamość jest traktowana wyłącznie jako nakładająca efekt [Krwawienie]. Umiejętności losowo nakładające [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] nie są przez ten efekt uznawane za umiejętności nakładające te słowa kluczowe.

#### Pasywka bojowa: Mnogość kropek

*od ulepszenia 2; posiadane 4× Żądza*

Na początku walki nakłada na 1 wroga z najmniejszą liczbą negatywnych efektów 1 losowy efekt spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] (wartość 2)  
(w skupionej walce liczone według części)

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 4*

Ta Tożsamość jest traktowana wyłącznie jako nakładająca efekt [Krwawienie]. Umiejętności losowo nakładające [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] nie są przez ten efekt uznawane za umiejętności nakładające te słowa kluczowe.

#### Pasywka bojowa: Mnogość kropek

*od ulepszenia 4; posiadane 4× Żądza*

Na początku walki nakłada na 2 wrogów z najmniejszą liczbą negatywnych efektów 1 losowy efekt spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie], [Zatonięcie] (wartość 2)  
(w skupionej walce liczone według części)

#### Pasywka wsparcia: Szkic

*od ulepszenia 3; posiadane 4× Żądza*

Gdy 1 sojusznik o najniższej Poczytalności zabije wroga z efektem [Krwawienie], odzyskuje 4 pkt Poczytalności.  
Za każdy negatywny efekt celu dodatkowo 1 pkt (maks. 4; aktywuje się maks. 1 raz na turę)

#### Pasywka wsparcia: Szkic

*od ulepszenia 4; posiadane 4× Żądza*

Gdy 1 sojusznik o najniższej Poczytalności zabije wroga z efektem [Krwawienie], odzyskuje 4 pkt Poczytalności.  
Za każdy negatywny efekt celu dodatkowo 1 pkt (maks. 4; aktywuje się maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Ocena: F. Odwołań nie przyjmuję.
- **Poranne powitanie:** Nie hałasuj od samego rana.
- **Popołudniowe powitanie:** Z tego obrazu nic nie będzie. Haa… Chodźmy się przewietrzyć. O tej porze zawsze tępieje mi głowa.
- **Wieczorne powitanie:** Dopóki nie skończymy powierzonej pracy, nikt nie idzie spać. Choćby trzeba było zarwać noc, macie to ukończyć.
- **Rozmowa 1:** Zrelacjonuj mi, co potrafisz. Dowodzenie i… doradztwo… No proszę. Nie będzie łatwo. Tak czy owak, na gapę nikt się tu nie prześlizgnie. Masz z całych sił dołożyć się do dzieła.
- **Rozmowa 2:** Nie nosimy bieli dlatego, że nie wiemy, jak łatwo się brudzi. Po ukończeniu dzieła ubranie umazane wszelkimi kolorami samo jest sztuką wartą podziwiania.
- **Rozmowa 3:** W projekcie grupowym jeden na pięciu członków zespołu to beznadziejny śmieć. Tutaj, proporcjonalnie, będzie ich dwóch albo trzech.
- **Rozmowa po synchronizacji 1:** Kropki stawiane farbą to nie wszystko. Dziury, rany, spojrzenia, drut kolczasty. Świat jest pełen punktów.
- **Rozmowa po synchronizacji 2:** Chwila. Stój tam, gdzie stoisz. Hm… wystarczą trzy dziury w okolicy serca? Wyszłoby z tego całkiem niezłe dzieło… Czemu uciekasz? Wszyscy do mnie, łapać go, wykonać!
- **Bezczynność:** Straciłeś ostrość? Patrz tutaj.
- **Synchronizacja:** Rozumiesz estetykę światła i cienia, które tworzą zebrane punkty? Jeśli nie, to od tej chwili masz to sobie przyswoić.
- **Wybór do składu:** Wybór w punkt. Teraz dobierz do mnie zespół na moim poziomie.
- **Wejście na etap:** Zbiórka. Czas omówić nasze dzieło.
- **Wybór w walce:** Obmyślam dzieło, więc do rzeczy.
- **Rozpoczęcie ataku:** Rozsądna propozycja. Tak zrobimy.
- **Przełamanie wroga:** Szkic gotowy. Szybko nakładać farbę.
- **Przełamanie:** Khh…
- **Pokonanie wroga:** Dzieło ukończone. Omówimy je po powrocie.
- **Własna śmierć:** Źle… dobrałam zespół…
- **Udana próba:** Dzięki mnie wszyscy dostaną dobrą ocenę.
- **Nieudana próba:** …W sztuce trzeba przejść przez takie udręki.
- **Zwycięstwo:** Na ocenę: B. Całkiem niezła walka.
- **Zwycięstwo EX CLEAR:** A+. Walka godna artysty.
- **Porażka:** …Jeśli to dowodzenie uznać za dzieło, to jest oblane.

### 000 Szef porządkowych 3. poziomu W Corp. — Outis
Standard · W Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 70 (+2,32 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Ładunek, Rozerwanie                                                        |
| Data aktualizacji         | 20240725                                                                   |

#### Umiejętność 1 (×3): Fala

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +3 |      2 |           +0 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ładunek] na sobie ma licznik co najmniej 4: siła starcia +1  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 4: moc bazowa +1  
[Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 6: siła starcia +1  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Ładunek] ma licznik co najmniej 4: moc bazowa +1  
[Przy użyciu] Za każde 5 pkt licznika efektu [Ładunek] na sobie: siła starcia +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)

#### Umiejętność 2 (×2): Naładowany skok

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Zazdrość | Uderzenie |          5 |         +5 |      2 |           +0 |    1 |
|          4 | Zazdrość | Uderzenie |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zużywa: [Ładunek] (licznik 6), by zyskać: moc bazowa +1  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1

*Od ulepszenia 2:* [Przy użyciu] Zużywa: [Ładunek] (licznik 6), by zyskać: moc bazowa +1  
- Po zużyciu licznika efektu [Ładunek] nakłada na siebie i 2 sojuszników o najniższym liczniku efektu [Ładunek] efekt [Pole Siłowe Ładunku] o wartości ([Ładunek] + 1) (maks. 7, 1 raz na turę)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Przy trafieniu orłem] Jeśli przy użyciu umiejętności zużyto licznik efektu [Ładunek], nakłada na następną turę: [Spętanie] 2

*Od ulepszenia 4:* [Przy użyciu] Zużywa: [Ładunek] (licznik 6), by zyskać: moc monety +1  
- Po zużyciu licznika efektu [Ładunek] nakłada na siebie i 2 sojuszników o najniższym liczniku efektu [Ładunek] efekt [Pole Siłowe Ładunku] o wartości ([Ładunek] + 2) (maks. 8, maks. 2 razy na turę)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto licznik efektu [Ładunek], nakłada na następną turę: [Spętanie] 2

#### Umiejętność 3 (×1): Rozdarcie wymiaru

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          4 |         +3 |      4 |           +0 |    1 |

*Od ulepszenia 3:* [Na początku walki] Nakłada na siebie i sojuszników z efektem [Ładunek] w liczbie równej najwyższemu rezonansowi efekt [Obciążenie] o wartości efektu [Ładunek]  
(maks. 5 celów poza sobą)  
[Przy użyciu] Jeśli [Ładunek] wynosi co najmniej 2, a licznik efektu [Ładunek] co najmniej 7 i mniej niż 15: zużywa cały licznik efektu [Ładunek], by zyskać: moc monety +1  
[Przy użyciu] Zużywa: [Ładunek] (licznik 15), by zyskać: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 4: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto 15 licznika efektu [Ładunek], nakłada: [Rozerwanie] 2  
Moneta 4: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +(5 - [Ładunek])) (min. 0)

*Od ulepszenia 4:* [Na początku walki] Nakłada na siebie i sojuszników z efektem [Ładunek] w liczbie równej najwyższemu rezonansowi efekt [Obciążenie] o wartości efektu [Ładunek]  
(maks. 5 celów poza sobą)  
[Przy użyciu] Jeśli [Ładunek] wynosi co najmniej 2, a licznik efektu [Ładunek] co najmniej 7 i mniej niż 15: zużywa cały licznik efektu [Ładunek], by zyskać: moc monety +2  
[Przy użyciu] Zużywa: [Ładunek] (licznik 15), by zyskać: moc monety +2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 4: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto 15 licznika efektu [Ładunek], nakłada: [Rozerwanie] 3  
Moneta 4: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +(5 - [Ładunek])) (min. 0)

#### Obrona: Rozłożenie plazmy

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Pycha   | obrona: blok |         10 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Za każde 2 pkt licznika efektu [Ładunek] na sobie: moc bazowa +1 (maks. 5)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2) (maks. 2 razy na turę)

*Od ulepszenia 4:* [Przy użyciu] Za każdy punkt licznika efektu [Ładunek]: moc bazowa +1 (maks. 10)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2) (maks. 3 razy/turę)

#### Pasywka bojowa: Przeciążenie / Rozkaz sprzątania

*od ulepszenia 2; posiadane 3× Zazdrość*

Za każde łącznie zużyte w walce 10 licznika efektu [Ładunek] na sobie zyskuje: [Ładunek] 1  
Na koniec tury nakłada na następną turę na pracowników W Corp. o liczbie równej efektowi [Ładunek] (wliczając siebie, od ostatniej pozycji w składzie): [Wzrost Siły Starcia] 1 (maks. 5 celów)

#### Pasywka wsparcia: Załamanie

*od ulepszenia 3; rezonans 4× Zazdrość*

Na początku tury: obrażenia umiejętności, które zużyły co najmniej 7 licznika efektu [Ładunek], 1 sojusznika o najwyższym liczniku efektu [Ładunek] +10% (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Rozpoczynam porządkowanie pociągu. Wszyscy pasażerowie mają wrócić na swoje miejsca.
- **Poranne powitanie:** Do pracy przychodzę zwykle na czczo. Do widoku pasażerów można przywyknąć, ale do zapachu w pociągu jakoś nie sposób…
- **Popołudniowe powitanie:** Na obiad jadam zwykle firmowy lunchbox sprzedawany na stacjach pociągu Warp. Podobno najlepsze są te z peronu przy centrali. Jeśli nadarzy się okazja, gorąco polecam.
- **Wieczorne powitanie:** Może pan już iść, Kierowniku… Ja dziś znów pracuję do ostatniego… nie, do pierwszego porannego pociągu…
- **Rozmowa 1:** Po niedawnych niefortunnych wypadkach obniżono ceny biletów i zwiększono liczbę zwykłych pasażerów… a przy okazji do sprzątania jest kilka razy więcej.
- **Rozmowa 2:** Patrzcie uważnie. Gdy w pociągu, który przyjechał, pasażerowie zabarykadują drzwi i się okopią… skutecznie jest wyrwać drzwi rozdarciem przestrzeni i wejść. Ale rozdarcia przestrzeni używać tylko wtedy, gdy pociąg stoi.
- **Rozmowa 3:** Nasza robota to dokładnie rozpoznać materiał genetyczny, zebrać kawałki i odstawić pasażerów na miejsca. Obezwładnianie pasażerów to tylko czynność dodatkowa.
- **Rozmowa po synchronizacji 1:** Zdarzają się agenci porządkowi, którzy uważają, że nie nadają się do tej pracy… Ale przywódca musi umieć poprowadzić także takich, którym brak zapału. Zwłaszcza że tacy nie mają niepotrzebnych myśli, więc później często okazują się przydatni.
- **Rozmowa po synchronizacji 2:** Nie musi pan tak się brzydzić tym, co widać w pociągu. Praca Skrzydła… zwykle tak właśnie wygląda. Jeśli trudno panu patrzeć, lepiej przejść się gdzie indziej. Podczas sprzątania nie zobaczy pan nic poza kawałkami mięsa.
- **Bezczynność:** …Codziennie wsiadam do pociągu, a wrócić wciąż nie mogę.
- **Synchronizacja:** Droga powrotna…! Kh… wciąż jest wyboista.
- **Wybór do składu:** Agenci porządkowi, na pozycje. Zaraz zaczynamy sprzątanie pociągu.
- **Wejście na etap:** Rękawice fali wymiarowej naładowane.
- **Wybór w walce:** Odpowiem po uporządkowaniu tego wagonu.
- **Rozpoczęcie ataku:** Kontrola ładunku. Sprzątnąć ich za jednym zamachem.
- **Przełamanie wroga:** Pasażer unieszkodliwiony.
- **Przełamanie:** Hp…
- **Pokonanie wroga:** Obezwładnianie zakończone. Przygotować odtwarzanie pasażera.
- **Własna śmierć:** W końcu, na tej tułaczej drodze… tak…
- **Udana próba:** Każdemu osobiście kazałam przyswoić regulamin… Taki wynik to oczywistość.
- **Nieudana próba:** …Regulamin wymaga poprawek.
- **Zwycięstwo:** Sprzątanie zakończone. Od tej chwili wobec pasażerów zachowujemy się, jakby nic się nie stało. O wszystkim, co widzieliście i słyszeliście, milczeć.
- **Zwycięstwo EX CLEAR:** Sprzątanie skończyło się wcześniej, niż przewidywano. Raport napiszę sama, a wy odpocznijcie przed następnym sprzątaniem.
- **Porażka:** …Sprzątanie nieudane, ładunek sprzętu na zerze. Nie ma… jak wrócić…

### 000 Balwierz La Manchalandu — Outis
Season 5: Oblivion · Krwiopijcy, Trzeci krewniacy, La Manchaland

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion                                                         |
| HP                        | 73 (+2,23 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20241017                                                                   |

#### Umiejętność 1 (×3): Szycie

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Trafienia tą umiejętnością odzyskują HP równe 10% zadanych obrażeń HP (maks. 10)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 40). Za każde 8 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* Trafienia tą umiejętnością odzyskują HP równe 10% zadanych obrażeń HP (maks. 10)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 40). Za każde 8 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] (licznik +2)  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Cel z efektem [Cel Szycia]: nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Cel z efektem [Cel Szycia]: nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* Trafienia tą umiejętnością odzyskują HP równe 10% zadanych obrażeń HP (maks. 10)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 40). Za każde 8 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] (licznik +2)  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Cel z efektem [Cel Szycia]: nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Cel z efektem [Cel Szycia]: nakłada: [Krwawienie] (licznik +1)

#### Umiejętność 2 (×2): Obcięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Żądza  | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Trafienia tą umiejętnością odzyskują HP równe 10% zadanych obrażeń HP (maks. 20)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 60). Za każde 6 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Jeśli [Krwawe Ostrza Nożyc] na sobie wynosi co najmniej 10, nakłada na następną turę: [Cel Szycia] 1

*Od ulepszenia 2:* Trafienia tą umiejętnością odzyskują HP równe 20% zadanych obrażeń HP (maks. 20)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 60). Za każde 6 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] 5  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Jeśli [Krwawe Ostrza Nożyc] na sobie wynosi co najmniej 10, nakłada na następną turę: [Cel Szycia] 1

*Od ulepszenia 4:* Trafienia tą umiejętnością odzyskują HP równe 20% zadanych obrażeń HP (maks. 20)  
[Przy użyciu] Zużywa: [Krwawa Uczta] (maks. 60). Za każde 6 zużytych punktów efektu [Krwawa Uczta] zyskuje: [Krwawe Ostrza Nożyc] 1  
- Bez zużycia efektu [Krwawa Uczta] zyskuje: [Krwawienie] 5  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Cel Szycia], nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Cel Szycia] 1

#### Umiejętność 3 (×1): Uszyję ci nową suknię!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Trafienia tą umiejętnością odzyskują HP równe 30% zadanych obrażeń HP (maks. 20)  
[Przed atakiem] Jeśli [Krwawe Ostrza Nożyc] wynosi co najmniej 10: waga ataku +1  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 5: moc monety +1  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: siła starcia +1 (maks. 2)  
[Po ataku] Za każdy dodany punkt wagi ataku zużywa: [Krwawe Ostrza Nożyc] 15  
[Po ataku] Po śmierci celu: [Krwawa Uczta] +10. Odzyskuje połowę efektu [Krwawe Ostrza Nożyc] zużytego przez tę umiejętność (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Przy trafieniu] Jeśli [Krwawe Ostrza Nożyc] wynosi co najmniej 10: obrażenia +([Krwawe Ostrza Nożyc] x 2)% (maks. 38%)  
- Jeśli [Krwawe Ostrza Nożyc] wynosi co najmniej 20: zamiast tego obrażenia +([Krwawe Ostrza Nożyc] x 3)% (maks. 90%)

*Od ulepszenia 4:* Trafienia tą umiejętnością odzyskują HP równe 30% zadanych obrażeń HP (maks. 20)  
[Przed atakiem] Jeśli [Krwawe Ostrza Nożyc] wynosi co najmniej 10: waga ataku +1  
- Jeśli [Krwawe Ostrza Nożyc] wynosi co najmniej 20: zamiast tego waga ataku +2  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 5: moc monety +1  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: siła starcia +1 (maks. 2)  
[Po ataku] Za każdy dodany punkt wagi ataku zużywa: [Krwawe Ostrza Nożyc] 10  
[Po ataku] Po śmierci celu: [Krwawa Uczta] +20. Odzyskuje połowę efektu [Krwawe Ostrza Nożyc] zużytego przez tę umiejętność (1 raz na turę)  
- Jeśli cel ma efekt [Cel Szycia]: dodatkowo [Krwawa Uczta] +20 i zyskuje: [Krwawe Ostrza Nożyc] 5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Przy trafieniu] Przy [Krwawe Ostrza Nożyc] 10+: obrażenia +([Krwawe Ostrza Nożyc] x 3)% (maks. 57%)  
- Przy [Krwawe Ostrza Nożyc] 20+: zamiast tego obrażenia +([Krwawe Ostrza Nożyc] x 4)% (maks. 120%)

#### Obrona: Cóż za brak manier!

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          5 |         +6 |      1 |           +0 |    1 |
|          4 | Obżarstwo | obrona: kontra |          7 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Przy [Krwawe Ostrza Nożyc] 10+: moc bazowa +1  
[Przy użyciu] Przy [Krwawienie] na sobie 5+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Przy [Krwawe Ostrza Nożyc] 10+: moc bazowa +1  
- [Krwawe Ostrza Nożyc] 20+: zamiast tego +2  
[Przy użyciu] Co 5 pkt efektu [Krwawienie]: moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 1*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 2*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: TO NIE TEN STRÓJ!!!

*od ulepszenia 2; rezonans 3× Żądza*

Przy trafieniu: za każde 10 punktów efektu [Łącznie Zużyta Krwawa Uczta] na sobie obrażenia +1% (maks. 20%)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 4*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: TO NIE TEN STRÓJ!!!

*od ulepszenia 4; rezonans 3× Żądza*

W starciu z [Cel Szycia] siła starcia +1.  
Przy trafieniu: za każde 10 punktów efektu [Łącznie Zużyta Krwawa Uczta] na sobie obrażenia +1,5% (maks. 30%)  
Przy trafieniu: obrażenia +0,5% za każdy punkt efektu [Krwawienie] celu (maks. 10%)

#### Pasywka wsparcia: Twarda Krew Don Quixote, forma 8 - Nożyce

*od ulepszenia 3; posiadane 5× Żądza*

Gdy 1 najszybszy sojusznik po zakończeniu ataku zabije wroga, odzyskuje 10 pkt HP (maks. 2 razy na turę)  
Gdy 1 najszybszy sojusznik po zakończeniu ataku zabije wroga, przez następną turę przy nakładaniu mocy efektu [Krwawienie] z efektów umiejętności i monet: licznik efektu [Krwawienie] +1 (maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Dobrze, że jesteś. Teraz pokażę ci osobiście, czym jest prawdziwy strój… Możesz się cieszyć.
- **Poranne powitanie:** Nie rozleniwiajcie się tylko dlatego, że parada jest w nocy. Ty tam, pruje ci się szew. Zaraz zaszyję, więc stój i nigdzie nie odchodź. Śniadania nie będzie.
- **Popołudniowe powitanie:** Batoniki z krwi… Wolę głodować, niż żuć tę tekturę. Ach! Lepiej sprawdź ze mną stanowisko strzeleckie. Jeszcze nie widziałam nikogo, kto by pobił mój wynik.
- **Wieczorne powitanie:** Hm… Dobrze. Bardzo pięknie. Kiedy widzę moje kostiumy i maski przechadzające się nocnymi ulicami, całe zmęczenie znika. …Chwila, tamten znowu założył ubranie na lewą stronę…
- **Rozmowa 1:** Stanowisko pierwszego balwierza zajmuję, bo mam wybitne umiejętności. Jestem tylko Trzecią krewniaczką, ale pod względem kunsztu nikt w tej Rodzinie mi nie dorówna… Ach, to nie jest wyzwanie rzucone Ojcu, proszę nie zrozumieć mnie źle.
- **Rozmowa 2:** Żeby przyszyć to bezpośrednio do skóry, potrzeba mocnej, wytrzymałej nici… nie, lepiej od razu rzemienia. Haa… A nie można użyć byle jakiej skóry. Będę musiała sama jej poszukać.
- **Rozmowa 3:** Chwila… Kto wczoraj doglądał atrakcji?! Trafiłam, a tarcza się nie przewraca! Myślicie, że skoro Ojciec nie patrzy, można się obijać?!
- **Rozmowa po synchronizacji 1:** Ciach, ciach. Każdy strzępek materiału, który odstaje jak zadziorek, trzeba odciąć. Tak samo gości, którzy nie pasują do Karnawału. Nie są warci nawet ścinka.
- **Rozmowa po synchronizacji 2:** Ha! Ha, ha, ha, ha! Aż mnie śmiech bierze! W takim niestosownym stroju chcieć się bawić w atrakcji, którą stworzyłam?! Zabiję… nie. Stój spokojnie. Sama cię przytnę i nauczę, czym jest etykieta!
- **Bezczynność:** To jest mój dom. Byłam w drodze do domu… nie, tu jest moja Rodzina, tu są Ojciec i Dzieci.
- **Synchronizacja:** Przygotowania do parady skończone? Kostiumy? Dekoracje sceny? Ha… Mięczaki. Ostatni przegląd robię ja!
- **Wybór do składu:** Wołałeś mnie?
- **Wejście na etap:** Czas na Karnawał.
- **Wybór w walce:** Hm? Odpadł rzemień, którym przyszyłam ci maskę?
- **Rozpoczęcie ataku:** Hołotę się odcina!
- **Przełamanie wroga:** Ha. Szew puścił?
- **Przełamanie:** Tsk…
- **Pokonanie wroga:** Nie warto cię cerować. Rozleć się.
- **Własna śmierć:** Z-zostawcie mi maskę…! Zabij… cie mnie…
- **Udana próba:** Hm. Oczywiście najlepszy wynik jest mój.
- **Nieudana próba:** …Czemu ta atrakcja nie działa?
- **Zwycięstwo:** Parada przebiegła bez zakłóceń, ale… widziałam kilka niechlujnych strojów. Chyba mówiłam, że nie pozwolę, by moje kostiumy tak się prezentowały…!
- **Zwycięstwo EX CLEAR:** Parada godna samego Karnawału… Hm. Kostium gwiazdy wieczoru prezentuje się dziś wyjątkowo okazale. Ciekawe, czyje to dzieło?
- **Porażka:** Wszystko! Kompletnie! Do niczego! Wstyd mi wracać do domu… Ach… czy w ogóle został mi jeszcze dom, do którego mogę wrócić?

### 000 Wataha Heishou - Gałąź Mao — Outis
Season 5: Oblivion [Nocne Zamiatanie] · Heishou, Wataha Heishou - Gałąź Mao, H Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion [Nocne Zamiatanie]                                      |
| HP                        | 69 (+2,34 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom −3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20250320                                                                   |

#### Umiejętność 1 (×3): Błyskawiczny krok [瞬步]

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Przy szybkości 12+: 1 ponowne użycie monety (1 raz na umiejętność)

*Od ulepszenia 4:* Jeśli własna szybkość jest wyższa niż celu o co najmniej 3: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Przy szybkości 10+: 1 ponowne użycie monety (1 raz na umiejętność)

#### Umiejętność 2 (×2): Zabójcze pchnięcie [刺殺]

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Obżarstwo | Cięcie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 6: moc monety +1  
Moneta 2: Jeśli własna szybkość wynosi co najmniej 10: obrażenia +10%  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Przy [Rozerwanie] celu 4+: moc monety +1  
[Przy ataku jednostronnym] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: Jeśli własna szybkość wynosi co najmniej 10: obrażenia +20%  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

*Od ulepszenia 4:* Jeśli własna szybkość jest wyższa niż celu o co najmniej 3: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 4: moc monety +1  
[Przy ataku jednostronnym] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Przyspieszenie] 1 (2 razy na turę)  
Moneta 2: Jeśli własna szybkość wynosi co najmniej 10: obrażenia +30%  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

#### Umiejętność 3 (×1): Rzeźnicze ostrze z wyrytą klątwą [刻呪殺劍]

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeśli własna szybkość jest wyższa niż celu: obrażenia rosną o (różnica szybkości wobec celu x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Jeśli własna szybkość jest wyższa niż celu o co najmniej 2: moc monety +1  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Przy ataku jednostronnym] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Jeśli własna szybkość wynosi co najmniej 10, ponownie używa monety (1 raz) (1 raz na umiejętność)

*Od ulepszenia 4:* Jeśli własna szybkość jest wyższa niż celu: obrażenia rosną o (różnica szybkości wobec celu x moc efektu [Rozerwanie] celu)% (maks. 50%)  
Im większa przewaga szybkości nad celem, tym wyższa moc monety (+1 za każde 2 różnicy szybkości, maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15: moc monety +1  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Przy ataku jednostronnym] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Pęd]]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Jeśli własna szybkość wynosi co najmniej 10, ponownie używa monety (1 raz) (1 raz na umiejętność)  
Moneta 3: [Ponowne użycie: trafienie] Nakłada: [Wyrok [Pęd]]

#### Obrona: Częściowa mutacja Heishou

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          5 |         +7 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Przy użyciu] Jeśli własna szybkość jest wyższa niż celu o co najmniej 2: moc bazowa +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Przy użyciu] Zyskuje: [Siła Nóg [Mao]] 3  
[Przy użyciu] Im większa przewaga szybkości nad celem, tym wyższa moc bazowa (+1 za każde 2 różnicy szybkości, maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)

#### Pasywka bojowa: Mutacja Heishou [Mao]

*od ulepszenia 2; posiadane 3× Obżarstwo*

Jeśli ma efekt [Siła Nóg [Mao]], a cel ma efekt [Wyrok [Pęd]]: zadawane obrażenia +5% za każdy punkt efektu [Siła Nóg [Mao]] (maks. 15%)

#### Pasywka wsparcia: Zajęcze stado

*od ulepszenia 3; rezonans 3× Obżarstwo*

Gdy 1 najszybszy sojusznik atakuje cel z efektem [Rozerwanie], jego zadawane obrażenia +10%  
Zyskuje na następną turę: [Przyspieszenie] 1 (maks. 1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Zając nie potrzebuje imienia. Jestem tylko bestią w cieniu, niczym więcej.
- **Poranne powitanie:** Jeśli mnie nie wezwiesz, póki świeci słońce, jest tak, jakby mnie nie było. Racz, mój panie, oddać się swoim sprawom.
- **Popołudniowe powitanie:** Powiadają, że obiad podany. Zgodnie z twoim słowem, by przygotować się na starcie w trakcie posiłku, skryję się w cieniu.
- **Wieczorne powitanie:** Wszyscy na pozycjach. Wystarczy najmniejszy znak, a stado zajęcy przesłoni cały blask księżyca. I będzie to ostatnie światło, jakie ujrzą oczy wrogów.
- **Rozmowa 1:** Ośmielę się udzielić ci rady, mój panie: trzymaj nas blisko jako narzędzia, lecz z dala od serca. Bestie żyjące w cieniu są wierne jedynie temu, kogo ustanowiono panem, nie człowiekowi.
- **Rozmowa 2:** Gdy padnie jeden, w jego miejsce stanie dwóch. A nawet pojmani, po prostu znikamy; nigdy nie słyszeliśmy twoich słów, panie, i nigdy nie widzieliśmy twoich czynów.
- **Rozmowa 3:** Inni Heishou mnie nie obchodzą. Wszystko, co trzeba, już o nich wiem. Ile watah Heishou trzymasz, mój panie, i kim każdy z nich jest… nie musisz mi mówić. Nawet gdybym usłyszała, będzie to tylko chwilowy teatr cieni, a ja znów stanę się tą, która nic nie wie.
- **Rozmowa po synchronizacji 1:** Mój panie, zdaje się, że tu już skończone. Inne zające krążą po budynku, sprawdzając, czy zostało jeszcze coś do rozszarpania. Jeśli nie masz więcej rozkazów, oddalę się… lecz będę uważnie wypatrywać, czy nie kryje się gdzieś jeszcze jakaś bestia.
- **Rozmowa po synchronizacji 2:** W mroku nocy przewagę mają bestie. …Rozumiesz? Od chwili, gdy zając na ciebie spojrzał, nić twojego życia była przecięta.
- **Bezczynność:** …
- **Synchronizacja:** Wskazany wróg został zgładzony. Czy wskażesz mi, dokąd mam skoczyć teraz?
- **Wybór do składu:** Przyjmuję rozkaz.
- **Wejście na etap:** Pod osłoną nocy.
- **Wybór w walce:** Mój pan raczył tu przybyć… Nie, mów, panie.
- **Rozpoczęcie ataku:** Zetnę.
- **Przełamanie wroga:** Żałośnie skowyczy.
- **Przełamanie:** …Khh.
- **Pokonanie wroga:** Pora z tym skończyć.
- **Własna śmierć:** Choćbym… zginęła… Mao…
- **Udana próba:** Prosty rozkaz.
- **Nieudana próba:** …Poszukajmy zająca, który lepiej się do tego nada.
- **Zwycięstwo:** Rozkaz wykonany. Gałąź Mao poniosła ciężkie straty, ale nie musisz się tym kłopotać, mój panie. Ilu ubyło, tylu znów pokaże twarz w Mao.
- **Zwycięstwo EX CLEAR:** Cień ich okrył. Gdy przejdą Zamiatacze i nastanie dzień, ci, którzy zechcą szukać śladów zmarłych, niczego nie znajdą. Bo gdy zaświeci słońce, cień się cofa.
- **Porażka:** Moja porażka nie jest porażką Heishou. Ja także jestem tylko jedną z wielu bestii, nikim. Wkrótce zjawi się kolejne stado bestii, by przykryć tę porażkę.

### 000 Poborca siłowy 3. klasy T Corp. — Outis
Season 6: Zàng Huā Yín [Czas Zabijania Czasu] · T Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 6: Zàng Huā Yín [Czas Zabijania Czasu]                              |
| HP                        | 73 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20250731                                                                   |

#### Umiejętność 1 (×3): Przygotowanie do poboru

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +3 |      2 |           +1 |    1 |
|          4 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
[Przy użyciu] Przy [Drżenie] celu 6+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +3)  
[Przy użyciu] Przy [Drżenie] celu 6+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

#### Umiejętność 2 (×2): Moduł mikrownękowy T Corp.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Lenistwo | Uderzenie |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 3, wywołuje: [Wybuch Drżenia] (1 raz). [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +3)  
[Przy użyciu] Przy [Drżenie] celu 6+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 10: zużywa 4 punkty efektu [Drżenie] celu, a [Drżenie] celu i na sobie: licznik +2  
Moneta 3: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy] ani [Splątanie Amplitud]: zużywa 3 licznika efektu [Drżenie] na sobie i wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Łańcuch])  
Moneta 3: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 3, wywołuje: [Wybuch Drżenia] (1 raz). [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +4)  
[Przy użyciu] Przy [Drżenie] celu 6+: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 10: zużywa 4 punkty efektu [Drżenie] celu, a [Drżenie] celu i na sobie: licznik +2  
Moneta 3: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia tej monety +60%  
Moneta 3: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy] ani [Splątanie Amplitud]: zużywa 3 licznika efektu [Drżenie] na sobie i wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Łańcuch])  
Moneta 3: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 3, wywołuje: [Wybuch Drżenia] (1 raz). [Drżenie] celu: licznik -1

#### Umiejętność 3 (×1): Pełna aktywacja buławy poborczej T-3

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeśli cel ma efekt [Odroczenie Czasu]: obrażenia +30%  
[Przy użyciu] Jeśli [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Po ataku] [Pożyczony Czas] na sobie znika  
[Po ataku] Zyskuje: [Egzekucja Poboru Siłowego] (1 raz na walkę)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zużywa do 3 punktów efektu [Drżenie] celu  
- Licznik Drżenia na sobie +(zużyte [Drżenie] x 2)  
- Nakłada na następną turę efekt [Spętanie] o wartości (zużyte [Drżenie] - 1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 3, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy rzucie monetą] Zużywa cały licznik efektu [Drżenie] na sobie  
- Za każde 5 zużytego licznika efektu [Drżenie]: moc monety +1 (maks. 5)  
- Za każdy 1 zużytego licznika efektu [Drżenie]: obrażenia +1% (maks. 50%)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], wywołuje: [Wybuch Drżenia]  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], nakłada: [Odroczenie Czasu] 2

*Od ulepszenia 4:* Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia +30%  
Jeśli cel ma efekt [Odroczenie Czasu]: obrażenia +30%  
[Przy użyciu] Za każde 6 punktów efektu [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli cel ma efekt [Spętanie]: siła starcia +1  
[Po ataku] [Pożyczony Czas] na sobie znika  
[Po ataku] Zyskuje: [Egzekucja Poboru Siłowego] (1 raz na walkę)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zużywa do 3 punktów efektu [Drżenie] celu  
- Licznik Drżenia na sobie +(zużyte [Drżenie] x 2)  
- Na następną turę: [Spętanie] (zużyte [Drżenie] - 1)  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu ma licznik co najmniej 3, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy rzucie monetą] Zużywa cały licznik efektu [Drżenie] na sobie  
- Za każde 4 zużytego licznika [Drżenie]: moc monety +1 (maks. 5)  
- Za każdy 1 zużytego licznika [Drżenie]: obrażenia +2% (maks. 100%)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], wywołuje: [Wybuch Drżenia]  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], nakłada: [Odroczenie Czasu] 2

#### Obrona: Pożyczony czas - mikrownęka

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          2 |         +8 |      1 |           +3 |    1 |
|          4 | Lenistwo | obrona: blok |          3 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Bez efektu [Pożyczony Czas]: na koniec tury zyskuje: [Pożyczony Czas] 4 (1 raz na turę)  
[Po wygranym starciu] [Drżenie] celu i na sobie: licznik +2  
[Po przegranym starciu] Zyskuje: [Drżenie] (licznik +4)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] Bez efektu [Pożyczony Czas]: na koniec tury zyskuje: [Pożyczony Czas] 4 (1 raz na turę)  
[Po wygranym starciu] [Drżenie] celu i na sobie: licznik +2  
[Po przegranym starciu] Zyskuje: [Drżenie] (licznik +4)  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Złoty czas - mikrownęka

*od ulepszenia 2; posiadane 5× Lenistwo*

Gdy na koniec tury HP wynosi od 10% do 20%, natychmiast odzyskuje 80% maks. HP i wychodzi z przełamania (1 raz na walkę)  
  
Jeśli ma efekt [Pożyczony Czas]: moc końcowa własnych umiejętności +1

#### Pasywka wsparcia: Sprawne wykonywanie obowiązków służbowych

*od ulepszenia 3; posiadane 5× Lenistwo*

Gdy 1 najszybszy sojusznik atakuje cel w stanie przełamania, obrażenia +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Na mowę obrończą macie trzydzieści jeden sekund. Według centralnej wieży zegarowej T Corp. Ani chwili dłużej.
- **Poranne powitanie:** Nie ma nic bardziej bezsensownego niż dzielenie dnia na ranek, południe i wieczór. I tak… mój ranek jest dłuższy niż wasze dni razem wzięte, wy dłużnicy z grubymi zaległościami.
- **Popołudniowe powitanie:** Moja przerwa obiadowa trwa trzy godziny i dwadzieścia minut, żeby w tym zabieganym życiu zapewnić mi minimum czasu na kontakty towarzyskie. Choć dla kogoś to może być śniadanie, a dla kogoś kolacja.
- **Wieczorne powitanie:** Bez obaw. Moja noc jest długa. W społeczeństwie, w którym czas jest kapitałem, to, że noce mają różną długość, to nie niczyja wina, tylko twoja. Żyj pracowiciej.
- **Rozmowa 1:** Ej, odkładasz regularnie na lokatę czasową, jak mówiłam? Nie wydawaj czasu na żałosne wylegiwanie się. Jasne? Czasu nigdy nie ma wtedy, kiedy jest potrzebny.
- **Rozmowa 2:** Ci, którzy w zorganizowany sposób nielegalnie obracają czasem, wymagają szczególnego poboru… Dlatego istnieje pobór siłowy. Poborcy, którzy z łatwością poskromią nawet całą bandę napierającą zrabowanym czasem. To… właśnie my.
- **Rozmowa 3:** Ten kapelusz to oznaka statusu… Im wyższa klasa pracownika, tym wyższy i dłuższy kapelusz, tak jak rośnie jego pozycja. Jest w tym rzecz jasna i głębszy sens: wytworny pracownik wysokiej klasy potrafi przeprowadzić pobór, nie gubiąc kapelusza.
- **Rozmowa po synchronizacji 1:** …No tak. To znaczy, że wciąż mam braki. Niby się nie męczę, a zgubiłam kapelusz. Przynajmniej to zadanie… nie okaże się stratą czasu.
- **Rozmowa po synchronizacji 2:** Ha, sejf czasowy? Myśleliście, że jak schowacie go za ramą obrazu, to nikt nie zauważy? Widać to bez czasoprzestrzennego miernika. Trzymać przemycone zegarki w takim tanim sejfie… To pewnie dlatego, że łamią Tabu. Wyjątkowi głupcy.
- **Bezczynność:** Nie zwracaj na mnie uwagi. Nawet teraz, kiedy nic nie mówisz, cały czas załatwiam sprawy. Hm, mam już za sobą cztery pobory.
- **Synchronizacja:** Sprawić, żebym zgubiła kapelusz… Brawo. Poborca model T3 - buława, pełne rozłożenie.
- **Wybór do składu:** Ruszamy od razu. Nawet w tej chwili czas przecieka.
- **Wejście na etap:** Pora poboru.
- **Wybór w walce:** WTrakciePrzyspieszeniaRozmowaNaNicSięNieZda.
- **Rozpoczęcie ataku:** Uprawnione wykonywanie czynności służbowych.
- **Przełamanie wroga:** Już się zacinasz?
- **Przełamanie:** Kh, czas…
- **Pokonanie wroga:** Hm… całkiem stanąłeś? Zaległy czas pobrany w całości, więc bez znaczenia.
- **Własna śmierć:** To niemożliwe… Czas, który odkładałam… na tamten dzień… nawet go nie wydałam…
- **Udana próba:** Mądre polecenie służbowe. Zaoszczędziłam dzięki niemu czas, więc wyrażam wdzięczność.
- **Nieudana próba:** Najbardziej szkoda czasu na coś takiego… Chciałoby się tylko przewinąć.
- **Zwycięstwo:** Cały potrzebny czas został pobrany. Ach, mam kolejne zadanie poboru. Ach, zapomniałam powiedzieć. Raport zostawiam tobie. Nie, proszę, już jest. Uznałam, że zamiast tracić czas na martwienie się, czy napiszesz go porządnie, lepiej napisać go samej.
- **Zwycięstwo EX CLEAR:** Zwycięzca zarządza czasem, a przegrany daje się czasowi wlec. To zdanie z porannej gazety, którą czytałam w drodze do pracy. Hm, czyż nie w samą porę?
- **Porażka:** Dla was… jutro nie nadejdzie… Kiedy przyjdą Odcinacze przyszłości 4. klasy… wasze jutro na pewno zostanie rozdarte…!

### 000 Dowódca Zespołu 3 Awangardy Udjat LCA — Outis
Season 7: Kumo no ito · oti on akA · Limbus Company, LCA

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 73 (+2,85 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Drżenie, Zatonięcie                                                        |
| Data aktualizacji         | 20251231                                                                   |

#### Umiejętność 1 (×3): Szermierka khopeshem

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Za każde 6 pkt sumy efektów [Zatonięcie] i [Drżenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Za każde 6 pkt sumy efektów [Zatonięcie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli ma efekt [Oko Udjat [Awangarda]]: siła starcia +1  
[Po wygranym starciu] Nakłada: [Pęknięcie Sheut] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: [Ochrona] 1 (1 raz na turę)

#### Umiejętność 2 (×2): Cięcie mirażu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +5  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
[Przy użyciu] Za każde 6 sumy efektów [Zatonięcie] i [Drżenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
[Przy użyciu] Za każde 6 sumy efektów [Zatonięcie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli ma efekt [Oko Udjat [Awangarda]]: siła starcia +2, obrażenia +30%  
[Po wygranym starciu] Nakłada: [Pęknięcie Sheut] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Zyskuje na następną turę: [Ochrona] 1 (1 raz na turę)

#### Umiejętność 3 (×1): Awangarda dokończy dzieła

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          6 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu +8  
[Przy użyciu] Za każdy punkt efektu [Nabój Pęknięcia LCA] zużywany przez tę umiejętność: moc bazowa +1  
[Po ataku] Zyskuje na następną turę: [Ochrona] 2 (1 raz na turę)  
[Po ataku] Jeśli [Nabój Pęknięcia LCA] wynosi 2 lub mniej, wywołuje: [Przeładowanie] (5 razy na walkę)  
Moneta 1: Zużywa: [Nabój Pęknięcia LCA] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Błękitny Piasek] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Osłabienie Odporności na Przygnębienie] 1 (1 raz na turę)  
Moneta 3: Zużywa: [Nabój Pęknięcia LCA] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Jeśli ma efekt [Oko Udjat [Awangarda]]: obrażenia +50%  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +8  
[Przy użyciu] Jeśli suma efektów [Zatonięcie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Za każdy punkt efektu [Nabój Pęknięcia LCA] zużywany przez tę umiejętność: moc bazowa +1  
[Po ataku] Zyskuje na następną turę: [Ochrona] 2 (1 raz na turę)  
[Po ataku] Jeśli [Nabój Pęknięcia LCA] wynosi 2 lub mniej, wywołuje: [Przeładowanie] (5 razy na walkę)  
Moneta 1: Zużywa: [Nabój Pęknięcia LCA] 2  
Moneta 1: Obrażenia +(zużyta wartość efektu [Nabój Pęknięcia LCA] x 30)%  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Błękitny Piasek] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Osłabienie Odporności na Przygnębienie] 1 (1 raz na turę)  
Moneta 3: Zużywa: [Nabój Pęknięcia LCA] 2  
Moneta 3: Obrażenia +(zużyta wartość efektu [Nabój Pęknięcia LCA] x 30)%  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli cel ma Poczytalność, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Jeśli Poczytalność celu jest poniżej 0, nakłada: [Podatność na Przygnębienie] 1 (1 raz na turę)

#### Obrona: Zebranie się w sobie

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Zatonięcie] 3 (3 razy na turę)  
[Przy użyciu] Za każdy punkt efektu [Ochrona] na sobie zyskuje Tarczę równą 5% maks. HP (maks. 15%, 1 raz na turę)

*Od ulepszenia 4:* Dopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: [Zatonięcie] 3 (3 razy na turę)  
[Przy użyciu] Jeśli ma efekt [Oko Udjat [Awangarda]], zyskuje: [Ochrona] 1 (1 raz na turę)  
[Przy użyciu] Za każdy punkt efektu [Ochrona] na sobie zyskuje Tarczę równą 5% maks. HP (maks. 15%, 1 raz na turę)

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 1*

Na początku tury, jeśli któryś wróg ma efekt zmieniający rodzaj paniki, zyskuje: [Oko Udjat [Awangarda]] 1  
  
Mając efekt [Oko Udjat [Awangarda]], przy trafieniu podstawową umiejętnością ataku nakłada: [Pęknięcie Sheut] 1 (maks. 15 na turę)  
  
Suma wartości efektu [Ochrona] zyskanej z własnych umiejętności podstawowych i efektu [Oko Udjat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 2*

Na początku tury, jeśli któryś wróg ma efekt zmieniający rodzaj paniki, zyskuje: [Oko Udjat [Awangarda]] 1  
  
Mając efekt [Oko Udjat [Awangarda]], przy trafieniu podstawową umiejętnością ataku nakłada: [Pęknięcie Sheut] 1 (maks. 15 na turę)  
  
Suma wartości efektu [Ochrona] zyskanej z własnych umiejętności podstawowych i efektu [Oko Udjat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Oddział awangardy

*od ulepszenia 2; rezonans 3× Przygnębienie*

Za każdy punkt efektu [Ochrona] na sobie: obrażenia +5% (maks. 15%)  
  
Na początku walki zyskuje: [Oko Udjat [Awangarda]] 2

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 3*

Na początku tury, jeśli któryś wróg ma efekt zmieniający rodzaj paniki, zyskuje: [Oko Udjat [Awangarda]] 1  
  
Mając efekt [Oko Udjat [Awangarda]], przy trafieniu podstawową umiejętnością ataku nakłada: [Pęknięcie Sheut] 1 (maks. 15 na turę)  
- Jeśli zużyto efekt [Nabój Pęknięcia LCA], nakłada dodatkowo tyle, ile wynosi zużyta wartość efektu [Nabój Pęknięcia LCA]  
  
Suma wartości efektu [Ochrona] zyskanej z własnych umiejętności podstawowych i efektu [Oko Udjat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Oddział awangardy

*od ulepszenia 3; rezonans 3× Przygnębienie*

Za każdy punkt efektu [Ochrona] na sobie: obrażenia +5% (maks. 15%)  
  
Na początku walki zyskuje: [Oko Udjat [Awangarda]] 2

#### Pasywka wsparcia: Sokole oko

*od ulepszenia 3; rezonans 3× Przygnębienie*

Na początku walki nakłada na 1 sojusznika z najniższym odsetkiem HP na następną turę: [Ochrona] 1

#### Kwestie

- **Pozyskanie Tożsamości:** Blokada fal radiowych: wadliwa. Awaryjny stop ekranujący… też wadliwy. Regulator ciśnienia karabinu… ha. To też wadliwe.
- **Poranne powitanie:** Meldunek dostałam zaraz po przebudzeniu. Zespół zwiadowczy wpadł w pajęczynę i bezradnie zginął do nogi. Trzeba się szybko przygotować. Jak wywabić te sprytne pająki z domu… na to musimy znaleźć odpowiedź.
- **Popołudniowe powitanie:** Koniec ćwiczeń. Prezes zostawił w skrzynce konserwującej specjalny posiłek. Jeśli mimo to ktoś zamierza jeść na mieście, niech teraz podniesie rękę. …Dobrze. Zamelduję zero osób pomijających posiłek.
- **Wieczorne powitanie:** Podczas nocnego dyżuru wolno zdjąć hełmy, ale uzbrojenie macie utrzymać w pełnej gotowości. W takim okresie, gdy firma się rozrasta… nie wiadomo, jakie wrogie siły mogą się wmieszać.
- **Rozmowa 1:** Furusiyya to podręcznik szkoleniowy, w którym opisano rozmaite sytuacje bojowe możliwe w Mieście i sposoby postępowania w każdej z nich. Wykujcie go co do litery, przyswójcie całym ciałem… a bardzo wam pomoże w przyszłych operacjach. Nawiasem mówiąc, ja, wasz dowódca… heh. Wykułam wszystkie tomy w trzy dni.
- **Rozmowa 2:** Oceniania sytuacji na froncie i dowodzenia wielkimi armiami miałam aż do znudzenia. Dlatego… teraz wolę tego unikać. Kierowanie taką małą grupą bardziej mi teraz odpowiada. Nagroda będzie mniejsza, ale i odpowiedzialność też.
- **Rozmowa 3:** Jeśli coś jest potrzebne do misji, nie przejmujcie się takimi drobiazgami jak cena. Spiszcie wszystko, co przyjdzie wam do głowy, i zameldujcie… Khm. Nie, meldować nie trzeba. Wystarczy wypełnić papiery i zostawić w biurze. Haa… nawyków z tamtych czasów nijak nie mogę się pozbyć.
- **Rozmowa po synchronizacji 1:** Jeśli ludzie z Limbus Company mają problem, którego sami nie rozwiążą, a ten problem należy do tych, które da się rozwiązać siłą… czy to Zamiatacze, czy Palce, czy łowcy Tabu ze Skrzydeł… zwykle rozwiązujemy go my.
- **Rozmowa po synchronizacji 2:** Po zakończeniu Wojny Dymnej, gdy tułałam się, nie mogąc znaleźć sobie miejsca, Biuro Udjat złożyło mi propozycję. Ogromne pieniądze i obietnica pomocy w drodze do domu, w którą kiedyś wyruszę… Nie miałam powodu odmawiać.
- **Bezczynność:** …Skoro dziś wyjątkowo spokojnie, to może… …Tsk. Jeszcze wykrakam.
- **Synchronizacja:** Udjat Khamsa, Sitta, ze mną do lewego sektora. Talata, Ashara, obchodzicie budynek szerokim łukiem od tyłu. Reszta utrzymuje obecną pozycję. Naciskać cel według własnego uznania.
- **Wybór do składu:** Fuu. Tu Awangarda LCA, Udjat. Sprawdzenie łączności.
- **Wejście na etap:** Gotowi do szturmu.
- **Wybór w walce:** Nie trzeba mówić, już znalazłam lukę. Oko Udjat… nie przeoczy słabych punktów w obronie sojuszników.
- **Rozpoczęcie ataku:** Zamknąć okrążenie.
- **Przełamanie wroga:** Zgodnie z przewidywaniami…
- **Przełamanie:** Kh… ten schemat…
- **Pokonanie wroga:** Jednostka wroga zneutralizowana… Strzał kontrolny.
- **Własna śmierć:** Tu… fuu. Nic. Wszyscy, kontynuować… walkę…
- **Udana próba:** Pozycja zabezpieczona. Przechodzimy do następnego punktu.
- **Nieudana próba:** Nie udało się zająć pozycji… ale cel się nie zmienia.
- **Zwycięstwo:** Zwiadowcy ponieśli straty… ale operacja przebiegła zgodnie z planem, więc nie ma problemu. Wycofujemy się. Resztę zostawimy Działowi Sprzątania.
- **Zwycięstwo EX CLEAR:** Choćby był to oficer Palców, który wspiął się niegdyś do rangi Gwiazdy Miasta, teraz to tylko przeżytek, któremu minął czas. …Tu Awangarda LCA, Udjat. Cel operacji osiągnięty. Zwłoki zabierzemy i przekażemy działowi badawczemu.
- **Porażka:** Przecież wszystko sprawdziłam, to… kh! Na nich nie da się iść z uszkodzoną bronią! Do wszystkich Udjat: celu nie da się pokonać! Wszyscy się wycofać!

### 000 Dom Pająków: Ojciec Środkowego Palca — Outis
Season 7: Kumo no ito · oti on akA · Palce, Wielka Siostra, Dom Pająków, Środkowy Palec

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 91 (+3,24 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 75%                                                                        |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Oparzenie, Krwawienie                                                      |
| Data aktualizacji         | 20260528                                                                   |

#### Umiejętność 1 (×3): Deptanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +2 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          4 | Żądza  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 3:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Wypatroszę cię jak rybę’  
[Przy użyciu] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], nakłada na następną turę: [Spętanie] 1 (1 raz na turę)

*Od ulepszenia 4:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Wypatroszę cię jak rybę’  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], 2. moneta zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zadaje 5 pkt obrażeń przełamania  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], nakłada na następną turę: [Spętanie] 1 (1 raz na turę)

#### Umiejętność 2 (×2): Nie daj się złamać byle czemu!

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Zazdrość | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 3:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Kosa w bebechy’  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć] , przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], zadaje obrażenia od Uderzenia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 20%)

*Od ulepszenia 4:* Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Kosa w bebechy’  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] Począwszy od 3. monety tyle monet, ile wynosi efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] na sobie, zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Paraliż] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], zadaje obrażenia od Uderzenia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 20%)

#### Umiejętność 3 (×1): Stempel zemsty

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Za każde 4 sumy efektów [Oparzenie] i [Krwawienie] celu: moc końcowa +1 (maks. 3)  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Doraźna egzekucja’  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)  
[Przy użyciu] Za każdy punkt efektu [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] na sobie: moc końcowa +1 (maks. 3)  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Po ataku] Zużywa w całości: [Środkowy Palec - Uraza]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* Za każde 4 sumy efektów [Oparzenie] i [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Jeśli liczba pełnych rezonansów Zazdrości wynosi co najmniej 6: moc monety +1  
[Przed użyciem] Jeśli miecz ma efekt [Lævateinn], aktywuje się jako ‘Doraźna egzekucja’  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)  
[Przy użyciu] Za każdy punkt efektu [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] na sobie: moc końcowa +1 (maks. 3)  
[Przy użyciu] Począwszy od 3. monety tyle monet, ile wynosi efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] na sobie, zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą tej umiejętności nakłada dodatkowo efekt [Oparzenie] o wartości równej efektowi [Krwawienie] nakładanemu przez tę umiejętność  
[Po ataku] Zużywa w całości: [Środkowy Palec - Uraza]  
[Po ataku] Jeśli tej umiejętności użyto jako Kontry, zyskuje na następną turę: [Wzrost Obrażeń od Uderzenia] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Umiejętność 4 (×0): Wypatroszę cię jak rybę

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      2 |           +3 |    1 |
|          4 | Zazdrość | Uderzenie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Lævateinn]  
Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zadaje 5 pkt obrażeń przełamania  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 4, [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], nakłada na następną turę: [Spętanie] 1 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Lævateinn]  
Za każde 6 sumy efektów [Oparzenie] i [Krwawienie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], przy trafieniu monetą tej umiejętności nakłada: [Krwawienie] 1  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zadaje 10 pkt obrażeń przełamania  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 4, [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], nakłada na następną turę: [Spętanie] 1, [Paraliż] 1 (1 raz na turę)

#### Umiejętność 5 (×0): Kosa w bebechy [Lævateinn]

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          2 |         +3 |      5 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          3 |         +3 |      5 |           +4 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Lævateinn]  
Jeśli suma efektów [Oparzenie] i [Krwawienie] celu wynosi co najmniej 4: moc końcowa +1  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1 (1 raz na turę)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Lævateinn]  
Jeśli suma efektów [Oparzenie] i [Krwawienie] celu wynosi co najmniej 4: moc końcowa +1  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu +5  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1, [Paraliż] 1 (1 raz na turę)

#### Umiejętność 6 (×0): Doraźna egzekucja [Lævateinn]

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      5 |           +5 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +3 |      5 |           +5 |    1 |

*Od ulepszenia 3:* Umiejętność tylko dla efektu [Lævateinn]  
Za każde 4 sumy efektów [Oparzenie] i [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Obrażenia rosną o sumę efektów [Oparzenie] i [Krwawienie] celu w procentach (maks. 20%)  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]]: moc monety +1  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
[Po ataku] Zużywa w całości: [Środkowy Palec - Uraza]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy trafieniu] Zadaje obrażenia od Przebicia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)  
Moneta 5: [Przy trafieniu] Zadaje obrażenia od Uderzenia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)

*Od ulepszenia 4:* Umiejętność tylko dla efektu [Lævateinn]  
Za każde 4 sumy efektów [Oparzenie] i [Krwawienie] celu: moc końcowa +1 (maks. 3)  
Obrażenia rosną o sumę efektów [Oparzenie] i [Krwawienie] celu w procentach (maks. 40%)  
[Przy użyciu] Poziom ataku tej umiejętności rośnie o najwyższy rezonans (maks. 6)  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]]: moc monety +1  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], przy trafieniu monetą tej umiejętności nakłada: [Krwawienie] 1  
[Przed atakiem] Zyskuje efekt [Oparzenie] o wartości równej liczbie monet tej umiejętności  
[Po ataku] Traci 5 pkt Poczytalności  
[Po ataku] Zużywa w całości: [Środkowy Palec - Uraza]  
[Po ataku] Jeśli tej umiejętności użyto jako Kontry, zyskuje na następną turę: [Wzrost Obrażeń od Uderzenia] 1 (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 3: [Przy trafieniu] Zadaje obrażenia od Cięcia równe (suma efektów [Oparzenie] i [Krwawienie] celu x 2)% końcowych obrażeń tej monety (maks. 50%)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 4: [Przy trafieniu] Zadaje obrażenia od Cięcia równe (suma efektów [Oparzenie] i [Krwawienie] celu x 2)% końcowych obrażeń tej monety (maks. 50%)  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: [Przy trafieniu] Zadaje obrażenia od Przebicia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)  
Moneta 5: [Przy trafieniu] Zadaje obrażenia od Uderzenia równe (suma efektów [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)

#### Umiejętność 7 (×0): Pora rozpakować!

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 1:* Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
[Po ataku] Miecz przechodzi w następny stan  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Zadaje 10 pkt obrażeń przełamania  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Podatność na Zazdrość] 2

*Od ulepszenia 3:* Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów  
[Przy użyciu] Jeśli ma efekt [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]], każde trafienie monetą tej umiejętności zadaje obrażenia od Cięcia równe 25% końcowych obrażeń monety  
[Po ataku] Miecz przechodzi w następny stan  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Zadaje 10 pkt obrażeń przełamania  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Podatność na Zazdrość] 2

#### Umiejętność 8 (×0): Grzeczna córcia. Nie zapomnę ci poświęcenia dla rodziny.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |         16 |         +2 |      1 |           +4 |    2 |

Umiejętność tylko dla efektu [Lævateinn]  
[Wyklucza starcie]  
[Nie można zmienić celu]  
Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów i nie uruchamia ona umiejętności obronnych  
Za każde 4 sumy efektów [Oparzenie] i [Krwawienie] głównego celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Za każdy punkt efektu [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] na sobie: moc końcowa +1, obrażenia +10% (maks. 3, 100%)  
[Przy użyciu] Jeśli wśród celów jest Uczeń Środkowego Palca z Domu Pająków Ishmael: obrażenia +100%  
[Po ataku] Zużywa w całości: [Środkowy Palec - Uraza], zyskuje: [Środkowy Palec - Uraza] 5  
[Po ataku] Jeśli sojusznik będący celem ataku ginie, zyskuje: [Środkowy Palec - Uraza] 10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Jeśli odporność celu na Uderzenie jest poniżej Normy (1,0), liczy się jak Norma (1,0)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3, [Oparzenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3, [Krwawienie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Uderzenia równe 100% końcowych obrażeń tej monety

#### Umiejętność 9 (×0): 1111510

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | obrona: kontra |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Zazdrość | obrona: kontra |          4 |         +3 |      4 |           +4 |    1 |

#### Umiejętność 10 (×0): 1111511

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | obrona: kontra |          3 |         +3 |      5 |           +5 |    1 |
|          4 | Zazdrość | obrona: kontra |          4 |         +3 |      5 |           +5 |    1 |

#### Obrona: Złamanie zasad

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Zazdrość | obrona: kontra |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje Tarczę równą 15% utraconego HP (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Obniża własny próg przełamania o 5

*Od ulepszenia 4:* [Na początku walki] Jeśli suma pełnych rezonansów Zazdrości wynosi co najmniej 6, kontruje przez ‘Stempel zemsty’ lub ‘Doraźna egzekucja’ (od lewego slotu panelu. Maks. 2 razy na turę)  
[Na początku walki] Zyskuje Tarczę równą 30% utraconego HP (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Obniża własny próg przełamania o 10

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 1*

Ta Tożsamość liczy się jako nakładająca: [Oparzenie], [Krwawienie].  
Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], umiejętności nakładające [Krwawienie] liczą się przez to jako umiejętności nakładające [Oparzenie] i [Krwawienie].

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie zyskuje: [Zapieczętowany Miecz]  
  
Jeśli HP jest poniżej 80%, po zakończeniu własnej umiejętności atakuje jednostronnie przez ‘Pora rozpakować!’ i zmienia [Zapieczętowany Miecz] na: [Zdjęta Pierwsza Pieczęć]

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 1*

Jeśli na polu walki jest Uczeń Środkowego Palca z Domu Pająków Ishmael, działają poniższe efekty  
- Po wygranym starciu zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; jeśli to pierwsza użyta w tej turze umiejętność, dodatkowo 1)  
- Po trafieniu umiejętnością zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; nie przy zniszczonej monecie)  
  
[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]  
- Gdy Ishmael wygrywa starcie, zyskuje: [Pochwała!] 1 (1 raz na turę; jeśli to pierwsza użyta przez nią w tej turze umiejętność, dodatkowo 1)  
- Gdy Ishmael trafia umiejętnością, zyskuje: [Pochwała!] 1 (1 raz na turę; nie przy zniszczonej monecie; jeśli to Umiejętność 3 użyta jako Kontra, dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 1*

Gdy na początku etapu jest martwa lub ginie w walce, Ryōshū, Ostrze Domu Pająków, zyskuje:  
- Zyskuje: [Splątanie] 1  
- Otrzymywane obrażenia -20%  
- Po przyjęciu ciosu zyskuje: [Wzrost Poziomu Ataku] 1 (2 razy na turę)

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 2*

Ta Tożsamość liczy się jako nakładająca: [Oparzenie], [Krwawienie].  
Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], umiejętności nakładające [Krwawienie] liczą się przez to jako umiejętności nakładające [Oparzenie] i [Krwawienie].

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie zyskuje: [Zapieczętowany Miecz]  
  
Jeśli HP jest poniżej 80%, po zakończeniu własnej umiejętności atakuje jednostronnie przez ‘Pora rozpakować!’ i zmienia [Zapieczętowany Miecz] na: [Zdjęta Pierwsza Pieczęć]

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 2*

Jeśli na polu walki jest Uczeń Środkowego Palca z Domu Pająków Ishmael, działają poniższe efekty  
- Po wygranym starciu zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; jeśli to pierwsza użyta w tej turze umiejętność, dodatkowo 1)  
- Po trafieniu umiejętnością zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; nie przy zniszczonej monecie)  
  
[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]  
- Gdy Ishmael wygrywa starcie, zyskuje: [Pochwała!] 1 (1 raz na turę; jeśli to pierwsza użyta przez nią w tej turze umiejętność, dodatkowo 1)  
- Gdy Ishmael trafia umiejętnością, zyskuje: [Pochwała!] 1 (1 raz na turę; nie przy zniszczonej monecie; jeśli to Umiejętność 3 użyta jako Kontra, dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 2*

Gdy na początku etapu jest martwa lub ginie w walce, Ryōshū, Ostrze Domu Pająków, zyskuje:  
- Zyskuje: [Splątanie] 1  
- Otrzymywane obrażenia -20%  
- Po przyjęciu ciosu zyskuje: [Wzrost Poziomu Ataku] 1 (2 razy na turę)

#### Pasywka bojowa: Księga zemsty - klauzula specjalna Domu Pająków

*od ulepszenia 2; posiadane 3× Zazdrość*

Na koniec tury  
- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń sojusznikom: [Cel Zemsty]  
- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń tej jednostce: [Księga Zemsty [Dom Pająków]]  
  
Na początku walki za każdy rezonans Zazdrości zyskuje: [Środkowy Palec - Uraza] 1 (maks. 7)  
  
W walce zyskuje [Środkowy Palec - Uraza] 2, gdy:  
- przyjmie cios od umiejętności innej postaci (2 razy na turę)  
- Uczeń Środkowego Palca z Domu Pająków Ishmael przyjmie cios od umiejętności innej postaci (1 raz na turę)  
  
W walce zyskuje [Środkowy Palec - Uraza] 1, gdy (bez tej jednostki i Ucznia Środkowego Palca z Domu Pająków Ishmael):  
- sojusznik ze Środkowego Palca przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)  
- sojusznik z Domu Pająków przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)  
  
Zyskując [Środkowy Palec - Uraza], jeśli cel ma efekt [Cel Zemsty], zyskuje dodatkowo 1  
  
Za każde 5 zużytych punktów efektu [Środkowy Palec - Uraza] zyskuje: [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] 1  
  
[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]  
Gdy Ojciec Środkowego Palca z Domu Pająków Outis przyjmuje cios od umiejętności innej postaci, Ishmael zyskuje: [Środkowy Palec - Uraza] 2 (1 raz na turę)

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 3*

Ta Tożsamość liczy się jako nakładająca: [Oparzenie], [Krwawienie].  
Jeśli miecz ma efekt [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], umiejętności nakładające [Krwawienie] liczą się przez to jako umiejętności nakładające [Oparzenie] i [Krwawienie].

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 3*

Przy pierwszym pojawieniu się na etapie zyskuje: [Zapieczętowany Miecz]  
  
Po uzyskaniu efektu kolejnego stopnia miecza zyskuje: [Rosnący Zapał] w wartości:  
- [Zapieczętowany Miecz]: 1  
- [Zdjęta Pierwsza Pieczęć]: 2  
- [Zdjęta Druga Pieczęć]: 2  
  
[Rosnący Zapał]: wartość -1 (1 raz na turę), gdy:  
- używa umiejętności ‘Stempel zemsty’ (także jako Kontry)  
- suma pełnych rezonansów Zazdrości wynosi co najmniej 6 (na koniec tej tury)  
  
Jeśli [Rosnący Zapał] wynosi 0, po zakończeniu własnej umiejętności atakuje jednostronnie przez ‘Pora rozpakować!’  
- Jeśli na koniec tury [Rosnący Zapał] wynosi 0, a w tej turze nie użyto ‘Pora rozpakować!’, używa jej na początku walki w następnej turze  
- Gdy miecz ma efekt [Zapieczętowany Miecz] i HP jest poniżej 80%, używa tej umiejętności bez względu na [Rosnący Zapał]  
  
Gdy HP wynosi 50% lub mniej, zyskuje: [Niedorzeczny Hart Ducha] 3 (1 raz na walkę)  
  
Przy pierwszym przełamaniu w walce na koniec tury przełamanie znika i zyskuje: [Środkowy Palec - Uraza] 15 (nie dotyczy wymuszonego przełamania)  
  
Jeśli na początku tury [Środkowy Palec - Uraza] wynosi 15, 1 podstawowa umiejętność w slocie panelu sterowania zmienia się w ‘Stempel zemsty’ lub ‘Doraźna egzekucja’ (3 razy na walkę)  
- Dotyczy tylko dolnej umiejętności pierwszego slotu od lewej  
- Nie działa, jeśli ten slot już ma tę umiejętność

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 3*

Jeśli na polu walki jest Uczeń Środkowego Palca z Domu Pająków Ishmael, działają poniższe efekty  
- Po wygranym starciu zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; jeśli to pierwsza użyta w tej turze umiejętność, dodatkowo 1)  
- Po trafieniu umiejętnością zyskuje: [Patrz uważnie, córcia!] 1 (1 raz na turę; nie przy zniszczonej monecie)  
  
[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]  
- Gdy Ishmael wygrywa starcie, zyskuje: [Pochwała!] 1 (1 raz na turę; jeśli to pierwsza użyta przez nią w tej turze umiejętność, dodatkowo 1)  
- Gdy Ishmael trafia umiejętnością, zyskuje: [Pochwała!] 1 (1 raz na turę; nie przy zniszczonej monecie; jeśli to Umiejętność 3 użyta jako Kontra, dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 3*

Gdy na początku etapu jest martwa lub ginie w walce, Ryōshū, Ostrze Domu Pająków, zyskuje:  
- Zyskuje: [Splątanie] 1  
- Otrzymywane obrażenia -20%  
- Po przyjęciu ciosu zyskuje: [Wzrost Poziomu Ataku] 1 (2 razy na turę)

#### Pasywka bojowa: Córcia… dzięki.

*od ulepszenia 3*

Jeśli ma efekt [Lævateinn], gdy sojusznik z HP poniżej 20% przegrywa starcie z wrogiem, używa ‘Grzeczna córcia. Nie zapomnę ci poświęcenia dla rodziny.’ z tym wrogiem jako głównym i tym sojusznikiem jako pobocznym celem (1 raz na walkę)  
- Dla Ucznia Środkowego Palca z Domu Pająków Ishmael próg HP wynosi 30%  
  
Po zabiciu tą umiejętnością sojusznika ze Środkowego Palca zyskuje na następną turę: [Wzrost Obrażeń od Zazdrości] 1  
- Po zabiciu Ucznia Środkowego Palca z Domu Pająków Ishmael zamiast tego zyskuje na następną turę: [Zemsta za Rodzinę]

#### Pasywka bojowa: Księga zemsty - klauzula specjalna Domu Pająków

*od ulepszenia 3; posiadane 3× Zazdrość*

Na koniec tury  
- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń sojusznikom: [Cel Zemsty]  
- Nakłada na 1 wroga, który w tej turze zadał umiejętnościami najwięcej obrażeń tej jednostce: [Księga Zemsty [Dom Pająków]]  
  
Na początku walki za każdy rezonans Zazdrości zyskuje: [Środkowy Palec - Uraza] 1 (maks. 7)  
  
W walce zyskuje [Środkowy Palec - Uraza] 2, gdy:  
- przyjmie cios od umiejętności innej postaci (2 razy na turę)  
- Uczeń Środkowego Palca z Domu Pająków Ishmael przyjmie cios od umiejętności innej postaci (1 raz na turę)  
  
W walce zyskuje [Środkowy Palec - Uraza] 1, gdy (bez tej jednostki i Ucznia Środkowego Palca z Domu Pająków Ishmael):  
- sojusznik ze Środkowego Palca przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)  
- sojusznik z Domu Pająków przyjmie cios od umiejętności innej postaci (1 raz na turę na Tożsamość)  
  
Zyskując [Środkowy Palec - Uraza], jeśli cel ma efekt [Cel Zemsty], zyskuje dodatkowo 1  
  
Za każde 5 zużytych punktów efektu [Środkowy Palec - Uraza] zyskuje: [Środkowy Palec - Tatuaż Zemsty [Wielka Siostra]] 1  
  
[Efekt tylko dla: Uczeń Środkowego Palca z Domu Pająków Ishmael]  
Gdy Ojciec Środkowego Palca z Domu Pająków Outis przyjmuje cios od umiejętności innej postaci, Ishmael zyskuje: [Środkowy Palec - Uraza] 2 (1 raz na turę)

#### Pasywka wsparcia: Kto ruszył rodzinę?

*od ulepszenia 3; rezonans 4× Zazdrość*

Na początku walki nakłada na sojuszników z wyposażoną Kontrą: [Wzrost Obrażeń] 1, [Ochrona] 1 (maks. 2 razy na walkę, bez Kontry podejmującej starcie)  
- Jeśli objęty sojusznik należy do Środkowego Palca, zamiast tego nakłada: [Wzrost Obrażeń od Zazdrości] 2, [Ochrona] 2

#### Kwestie

- **Pozyskanie Tożsamości:** Córcia! Mama mówiła, prawda? Jak coś ci się nie podoba! Mów od razu!
- **Poranne powitanie:** Córcia. Dziś masz wolne, prawda? Filmiki z Fikserami… to możesz nagrać i obejrzeć później, nie? Hm… Dzisiaj gramy w Kriegsspiel. Przygotujesz wcześniej figurki i mapę, żebyśmy mogły zacząć od razu, jak mama wróci z egzekucji? Hhha-ha-ha! No właśnie. To jest moja córcia.
- **Popołudniowe powitanie:** Odrabiać znowu samej lekcje po takiej przerwie to było nudziarstwo, ale jak córcia pomaga, to jakoś lepiej. Szybko skończymy. Hm… Magazyn o Fikserach i komiksy, o które prosiła córcia, mam, owoców dla chorej córci też chyba wystarczy… Heh. Już widzę, jak się ucieszy.
- **Wieczorne powitanie:** …Mama nie śpi. Hop. Jest transmisja na żywo z Fikserami, którą chcesz zobaczyć? Hm. Jak tylko skończę oglądać to, co oglądam, możesz włączyć, co chcesz. Za godzinę koniec, dobrze?
- **Rozmowa 1:** Podle, mówisz. Widać ta gnida nic ci o mnie nie mówiła. Myślałeś, że Środkowy Palec będzie się bił jeden na jeden jak Fikserzy ze Stowarzyszenia Cinq? Hhha-ha-ha! No to pech! Ja tu akurat lubię takie zadymy, gdzie wszyscy tłuką się naraz!
- **Rozmowa 2:** To Żelazo Kruszone. Nogi ma dziwne, ale to jedna z figurek serii Żelazne Zastępy. A to Żelazo Kute. Oczywiście, że to Żelazne Zastępy. …Córcia, mówiłam ci chyba, że Żelazo Meteorytowe wygląda jak Żelazne Zastępy i bywa tak nazywane, ale Żelaznymi Zastępami nie jest. Haa… Odłóż na półkę po drugiej stronie.
- **Rozmowa 3:** Czy na południu nie ma za dużo paskudnych zemst? Niektóre wyglądają nawet na dzieła. …Po tamtym zdarzeniu chyba nie ma tam nikogo, kto mógłby odbyć pielgrzymkę lojalności. Ha. Nie ma rady. Dla rodziny ta oto Wielka Siostra musi sama wkroczyć do akcji.
- **Rozmowa po synchronizacji 1:** Hm… Dowodów rzeczowych pewnie nie ma. W moich zeznaniach… też nic się nie kłóci. A mimo to… mnie podejrzewają? Ha. No i co z tego, że trochę podejrzewają? Ten legendarny miecz… trafił w moje ręce.
- **Rozmowa po synchronizacji 2:** Dla innych członków rodziny poświęcić się trochę nie boli. Skoro więc ja byłam szczera wobec rodziny, to chyba oczywiste, że i Brat, i Siostra, i młodsi, i córcia też powinni znieść dla mnie małe poświęcenie, nie? To przecież… lojalność.
- **Bezczynność:** Jeden, dwa, trzy… Tsk. Komu oni to chcą wcisnąć. Jakby nie było, jestem Wielką Siostrą, mogli włożyć z dziesięć banknotów na zapas.
- **Synchronizacja:** …Dobra robota, córcia!
- **Wybór do składu:** Zobaczmy. Zgodnie z przepisem szczególnym w sprawie Domu Pająków…
- **Wejście na etap:** Nie ma co sprawdzać, egzekucja!
- **Wybór w walce:** Złowróżbny dźwięk… Mam złe przeczucie. Nie tracić czujności.
- **Rozpoczęcie ataku:** Tam jest kill zone!
- **Przełamanie wroga:** To wszystkie gimmicki, jakie przygotowałeś?
- **Przełamanie:** Ha-ha! Dawno się tak nie zasapałam!
- **Pokonanie wroga:** To koniec!
- **Własna śmierć:** …Mojego miecza… nie zabierzesz… nigdy…
- **Udana próba:** Heh. Dlatego jak się ma dobre ciało, nie trzeba ruszać głową.
- **Nieudana próba:** W Mieście taka porażka to żadna tragedia.
- **Zwycięstwo:** Na koniec bez krzty wyczucia. Gdybym wiedziała, że to taka marna strategia, nawet bym się z tobą nie bawiła. Kończmy. Robi się nudno.
- **Zwycięstwo EX CLEAR:** Hhha-ha-ha-ha! I jak, córcia? Mama jest najlepsza, nie?
- **Porażka:** Taki gimmick to chyba trochę podłe? Tsk. Teraz jestem zajęta, więc tylko zapiszę to w księdze. Ty… nie podskakuj za bardzo.

### 000 Szef Biura Klin — Outis
Walpurgisnacht - X · Fikserzy, Biuro Klin

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - X                                                         |
| HP                        | 85 (+3,1 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–7 / 3–8 / 4–8 / 4–8                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 55%                                                                        |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Drżenie, Oddech                                                            |
| Data aktualizacji         | 20261112                                                                   |

#### Umiejętność 1 (×3): Błyskawiczne pchnięcia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          2 |         +2 |      3 |           +2 |    1 |
|          3 | Żądza  | Przebicie |          2 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu krytycznym] [Drżenie] celu: licznik +1

*Od ulepszenia 2:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu krytycznym] [Drżenie] celu: licznik +1

*Od ulepszenia 4:* [Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Jeśli [Biuro Klin] na sobie wynosi 3: moc końcowa +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu krytycznym] [Drżenie] celu: licznik +1

#### Umiejętność 2 (×2): Iskrząca włócznia

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin (wliczając tę): [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
[Przy użyciu] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Na początku walki] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin (wliczając tę): [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
[Przy użyciu] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją  
[Przy użyciu] Przy sumie mocy [Oddech] na sobie i [Drżenie] celu 6+: moc monety +1  
[Przy użyciu] Za każdy punkt efektu [Biuro Klin] na sobie: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na początku walki] Nakłada na wszystkie sojusznicze Tożsamości Biura Klin (wliczając tę): [Wzrost Obrażeń od Przebicia] 1 (1 raz na turę)  
[Przy użyciu] Jeśli niewyposażoną umiejętnością tego slotu są ‘Błyskawiczne pchnięcia’, odrzuca ją  
[Przy użyciu] Za każde 6 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każdy punkt efektu [Biuro Klin] na sobie: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 3 (×1): Wbicie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |        +10 |      1 |           +4 |    1 |
|          4 | Pycha  | Przebicie |         10 |        +12 |      1 |           +4 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 4 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
  
[Współdziałanie]: Gregor, szef Biura Jutrzenka  
- [Przy użyciu] Zyskuje: [Więź Brzasku] 1 (1 raz na umiejętność)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia tej monety +50%  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 100% końcowych obrażeń tej monety  
Moneta 1: [Współdziałanie]: Gregor, szef Biura Jutrzenka  
- Obrażenia +30%  
- [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)

*Od ulepszenia 4:* [Przy użyciu] Obrażenia +(moc efektu [Drżenie] x licznik efektu [Drżenie] celu)% (maks. 100%)  
[Przy użyciu] Obrażenia krytyczne +(moc efektu [Oddech] x licznik efektu [Oddech] na sobie)% (maks. 100%)  
[Przy użyciu] Za każde 4 pkt sumy mocy [Oddech] na sobie i mocy [Drżenie] celu: moc końcowa +1 (maks. 5)  
[Przy użyciu] Jeśli [Biuro Klin] na sobie wynosi 3: siła starcia +6  
[Przy użyciu] Zyskuje: [Oddech] 2  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
  
[Współdziałanie]: Gregor, szef Biura Jutrzenka  
- [Przy użyciu] Zyskuje: [Więź Brzasku] 1 (1 raz na umiejętność)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Jeśli cel ma efekt [Przekształcenie Amplitudy] lub [Splątanie Amplitud]: obrażenia tej monety +50%  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Przekształcenie Amplitudy], wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Przebicie] 2 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 100% końcowych obrażeń tej monety  
Moneta 1: [Współdziałanie]: Gregor, szef Biura Jutrzenka  
- Obrażenia +30%  
- [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)

#### Umiejętność 4 (×0): Szyk klina

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          5 |         +3 |      3 |           +5 |    1 |

[Wyklucza starcie]  
[Przy użyciu] Jeśli moc efektu [Oddech] na sobie wynosi co najmniej 8: moc monety +1  
[Przy użyciu] Jeśli moc efektu [Drżenie] celu wynosi co najmniej 8: moc końcowa +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3)  
[Po ataku]   
- Zużywa: [Zwycięski Impet] 25  
- Nakłada na następną turę na inne sojusznicze Tożsamości Biura Klin: [Wzrost Mocy Przebicia] 1  
- Zyskuje: [Więź Brzasku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Współdziałanie]: Don Quixote, Fikserka Biura Klin  
- Obrażenia +30%  
- Przy trafieniu ostatnią monetą wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Współdziałanie]: Sinclair, Fikser Biura Klin  
- Obrażenia +30%  
- Przy trafieniu ostatnią monetą wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 5 (×0): …Wszystkie jednostki, gotowość do zderzenia.

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |         +4 |      3 |           +6 |    1 |

[Przy użyciu] Za każde 8 pkt mocy efektu [Oddech] na sobie: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 8 pkt mocy efektu [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu]   
- Zyskuje: [Oddech] (licznik +3)  
- Waga ataku rośnie o liczbę innych zdolnych do działania sojuszniczych Tożsamości Biura Klin (maks. 2)  
[Przy użyciu] Obrażenia +60% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)  
[Po ataku]   
- Zużywa w całości: [Więź Brzasku]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Rozpad])  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 15% końcowych obrażeń tej monety  
Moneta 1: [Współdziałanie]: Faust, Fikserka Biura Jutrzenka  
- Obrażenia +20%  
- [Przy trafieniu] Nakłada: [Oparzenie] 3  
- [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 15% końcowych obrażeń tej monety  
Moneta 2: [Współdziałanie]: Don Quixote, Fikserka Biura Klin  
- Obrażenia krytyczne +20%  
- [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Współdziałanie]: Sinclair, Fikser Biura Klin  
- Obrażenia krytyczne +20%  
- [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 15% końcowych obrażeń tej monety  
Moneta 3: [Współdziałanie]: Gregor, szef Biura Jutrzenka  
- Obrażenia +20%  
- [Przy trafieniu] Nakłada: [Oparzenie] 2  
- [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
- [Przy trafieniu] Wywołuje efekt [Oparzenie] celu. [Oparzenie] celu: licznik -1

#### Umiejętność 6 (×0): Klin nadciągający za świtem

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |         +4 |      3 |           +6 |    1 |

[Przy użyciu] Za każde 8 pkt mocy efektu [Oddech] na sobie: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 8 pkt mocy efektu [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu]   
- Zyskuje: [Oddech] (licznik +3)  
- Waga ataku rośnie o liczbę innych zdolnych do działania sojuszniczych Tożsamości Biura Klin (maks. 2)  
[Przy użyciu] Obrażenia +60% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)  
[Po wygranym starciu] Wywołuje: [Splątanie Amplitud] (nowy rodzaj: [Drżenie - Rozpad])  
[Po ataku]   
- Zużywa w całości: [Więź Brzasku]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 20% końcowych obrażeń tej monety  
Moneta 1: [Współdziałanie]: Faust, Fikserka Biura Jutrzenka  
- Obrażenia +20%  
- [Przy trafieniu] Nakłada: [Oparzenie] 3  
- [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 1: [Współdziałanie]: Gregor, szef Biura Jutrzenka  
- Obrażenia +20%  
- [Przy trafieniu] Nakłada: [Oparzenie] 2  
- [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
- [Przy trafieniu] Wywołuje efekt [Oparzenie] celu. [Oparzenie] celu: licznik -1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 20% końcowych obrażeń tej monety  
Moneta 2: [Współdziałanie]: Don Quixote, Fikserka Biura Klin  
- Obrażenia krytyczne +20%  
- [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Współdziałanie]: Sinclair, Fikser Biura Klin  
- Obrażenia krytyczne +20%  
- [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: Obrażenia krytyczne +100%  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Zadaje obrażenia od Przebicia równe 20% końcowych obrażeń tej monety

#### Obrona: Złapanie oddechu

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje: [Osłanianie] 1 (2 razy na turę)  
[Po udanym uniku]  
- Zyskuje: [Oddech] 2 (3 razy na turę)  
- Zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Zyskuje: [Osłanianie] 1 (2 razy na turę)  
[Przy użyciu] Za każde 3 pkt mocy efektu [Oddech] na sobie: moc monety +1 (maks. 2)  
[Po udanym uniku]  
- Zyskuje: [Oddech] 2 (3 razy na turę)  
- Zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)

#### Obrona: Odsuń się.

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          5 |         +4 |      2 |           +3 |    1 |

[Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Osłanianie]  
[Przy użyciu] Za każde 20% utraconego HP: siła starcia +1 (maks. 4)  
[Przy użyciu]   
- Ta jednostka i sojusznik chroniony przez efekt [Osłanianie] odzyskują po 5 pkt Poczytalności  
- Zyskuje Tarczę równą 15% maks. HP (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2

#### Pasywka bojowa: Niezłomność

*od ulepszenia 1*

Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0, działają poniższe efekty (1 raz na walkę)  
- Nie otrzymuje tych obrażeń i do końca tury HP nie spada poniżej 1  
- Na koniec tury odzyskuje HP równe 50% maks. HP  
- Do końca tej walki otrzymywane obrażenia -20%

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 1*

Na początku tury, jeśli na polu walki są co najmniej 2 sojusznicze Tożsamości Biura Klin (wliczając tę), nakłada na wszystkie sojusznicze Tożsamości Biura Klin efekt [Biuro Klin] o wartości równej ich liczbie

#### Pasywka bojowa: Niezłomność

*od ulepszenia 2*

Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0, działają poniższe efekty (1 raz na walkę)  
- Nie otrzymuje tych obrażeń i do końca tury HP nie spada poniżej 1  
- Na koniec tury odzyskuje HP równe 50% maks. HP  
- Do końca tej walki otrzymywane obrażenia -20%

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 2*

Na początku tury, jeśli na polu walki są co najmniej 2 sojusznicze Tożsamości Biura Klin (wliczając tę), nakłada na wszystkie sojusznicze Tożsamości Biura Klin efekt [Biuro Klin] o wartości równej ich liczbie

#### Pasywka bojowa: Włócznictwo stylu Klina

*od ulepszenia 2; rezonans 3× Pycha*

Obrażenia przełamania od efektu [Wybuch Drżenia] z własnych umiejętności +10%  
Na początku walki zyskuje: [Wzrost Mocy Przebicia] 1, [Wzrost Obrażeń od Przebicia] 1

#### Pasywka bojowa: Niezłomność

*od ulepszenia 3*

Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0, działają poniższe efekty (1 raz na walkę)  
- Nie otrzymuje tych obrażeń i do końca tury HP nie spada poniżej 1  
- Na koniec tury odzyskuje HP równe 50% maks. HP  
- Do końca tej walki otrzymywane obrażenia -20%

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 3*

Na początku tury, jeśli na polu walki są co najmniej 2 sojusznicze Tożsamości Biura Klin (wliczając tę), nakłada na wszystkie sojusznicze Tożsamości Biura Klin efekt [Biuro Klin] o wartości równej ich liczbie

#### Pasywka bojowa: Wsparcie Klina

*od ulepszenia 3*

Gdy sojusznicza Tożsamość (wliczając tę) używa umiejętności, zyskuje: [Zwycięski Impet] 1 (1 raz na turę na Tożsamość)  
Gdy sojusznicza Tożsamość Biura Klin lub Biura Jutrzenka (wliczając tę) wygrywa starcie, zyskuje: [Zwycięski Impet] 2 (1 raz na turę na Tożsamość)  
  
Jeśli po ataku [Zwycięski Impet] wynosi co najmniej 25, używa ‘Szyk klina’ (1 raz na turę)

#### Pasywka bojowa: Świt - Klin

*od ulepszenia 3*

Gdy sojusznicza Tożsamość Gregor, szef Biura Jutrzenka, używa umiejętności ‘Brzask’, działa:  
- [Współdziałanie]: Outis, szef Biura Klin  
· [Przy użyciu] Obrażenia +30%  
· [Przy użyciu] [Więź Brzasku] sojuszniczej Tożsamości Outis, szefa Biura Klin: +1  
  
Na początku tury, zależnie od wartości efektu [Więź Brzasku], 1 podstawowa umiejętność zmienia się w jedną z poniższych  
- Przy [Więź Brzasku] równym 4: ‘…Wszystkie jednostki, gotowość do zderzenia.’  
- Przy [Więź Brzasku] równym 5: ‘Klin nadciągający za świtem’  
(Najpierw dolna umiejętność pierwszego slotu od lewej. Jeśli jest już wśród posiadanych, nie dochodzi nowa, lecz ta zostaje zastąpiona umiejętnością zgodną z wartością)

#### Pasywka bojowa: Włócznictwo stylu Klina

*od ulepszenia 3; rezonans 3× Pycha*

Obrażenia przełamania od efektu [Wybuch Drżenia] z własnych umiejętności +10%  
Na początku walki zyskuje: [Wzrost Mocy Przebicia] 1, [Wzrost Obrażeń od Przebicia] 1

#### Pasywka wsparcia: Lanca przyspieszenia

*od ulepszenia 3; rezonans 4× Pycha*

Obrażenia umiejętności typu Przebicie wszystkich sojuszników +5%

#### Kwestie

- **Pozyskanie Tożsamości:** Ten mój przyjaciel… zostawił mi na głowie niezły kłopot.
- **Poranne powitanie:** Tak jak mówił… ziołową herbatę parzysz, że aż miło. …Przydałoby się, żebyś był pożyteczny i do czegoś innego.
- **Popołudniowe powitanie:** Skoro już się żyje, czy nie lepiej sobie pomagać? To nic wielkiego. Gdy idziesz po coś na obiad, kup jeszcze jedną porcję dla kogoś, kto jest zajęty. Od tego zaczyna się współpraca.
- **Wieczorne powitanie:** Już ta godzina…? Ostatnio tyle zleceń załatwiałam w półmroku, że jak tylko zapada noc, nerwy mam napięte jak struny.
- **Rozmowa 1:** Don Quixote, Sinclair. Czas teraz na oglądanie żółtodzioba? Lepiej porządnie sprawdźcie sprzęt. Czy zasilanie działa, czy nic nie zawadza przy wymachu ręką. Że drobna nieuwaga decyduje w terenie o życiu… to chyba już dobrze wiecie.
- **Rozmowa 2:** Chcesz od razu wpaść do Biblioteki i odbić księgi towarzyszy? Talent do walki masz niezły, ale osąd marny. Póki maluchy się szykują, pooddychaj głęboko. Jeśli ta niecierpliwość będzie nam w walce kulą u nogi… ciebie przeszyję pierwszego.
- **Rozmowa 3:** Ostatecznie ani Stowarzyszenia, ani Skrzydła, ani Palce… nic nie wiedziały o Zniekształceniach. To, że mają związek z Biblioteką, to też tylko domysł bez podstaw… Hmm… Detektyw Zniekształceń. Trzeba było zapytać o cokolwiek tego podejrzanego typa.
- **Rozmowa po synchronizacji 1:** …Nie łudź się. Człowiek nie jest altruistą. Nawet oddanie życia za kogoś to tylko wymówka dla samego siebie. Ty chyba święcie wierzysz, że działasz dla dobra biura… ale ta głupia wiara w końcu przeżre ludzi wokół i doprowadzi ich do zguby.
- **Rozmowa po synchronizacji 2:** Tamtego dnia pierwszy raz zobaczyłam cyrk na własne oczy. Miejsce tajemnicze, a zarazem tak ponure, że ciarki przechodziły po plecach. Przedstawienie, które się tam zaczęło… było jak festyn w piekle. Ruchy bez żadnego wzorca, przewidywania co rusz chybiały, więc w każdej chwili trzeba było liczyć wszystko od nowa.
- **Bezczynność:** …Chwila wytchnienia, mówisz? Ha. Biuro Fikserów bez roboty to nie powód do radości.
- **Synchronizacja:** Czy nie za dużo informacji dałeś łowcy z Miasta? Nie ma już czego liczyć, więc przeszyję cię szybko i pewnie.
- **Wybór do składu:** Hej, maluchy. Wszystko gotowe? Jasne. Ma się rozumieć!
- **Wejście na etap:** Gdy w grę wchodzi życie, nie będzie czasu na grzeczności.
- **Wybór w walce:** Zgodnie z ustaleniami rozmowę zastępują sygnały ręczne. Nie podchodzić, skupić się na wrogu.
- **Rozpoczęcie ataku:** Zderzenie!
- **Przełamanie wroga:** Jeszcze żółtodziób.
- **Przełamanie:** Tsk. Już nie to, co dawniej.
- **Pokonanie wroga:** Oto skutek połowiczności.
- **Własna śmierć:** …Czyżby i mnie opuszczały już siły.
- **Udana próba:** W samo sedno.
- **Nieudana próba:** Ale bezmyślność.
- **Zwycięstwo:** Zdążyli już uciec… Cyrk o Ósmej okazał się bardziej kłopotliwy, niż przypuszczałam. Sprawy nie zamknęliśmy, ale mniej więcej wiemy, z czym mamy do czynienia… resztę załatwimy następnym razem.
- **Zwycięstwo EX CLEAR:** Skoro nikt mi nie dorównał, ręka jeszcze mi nie zardzewiała. He, teraz chyba jestem lepsza od tamtego przyjaciela. Maluchy, jeśli macie już księgi, kończymy i wracamy. Przepychanki zostawcie na potem.
- **Porażka:** …Urządzenie ewakuacyjne zadziałało… Ha, żeby teraz tak zmięknąć… I ja, i on… chyba jednak się zestarzeliśmy.
