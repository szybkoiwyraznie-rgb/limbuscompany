# Limbus Company — Outis: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Zabójcza, ×0,5 = Odporna).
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

| Rzadkość | Identity                                           |           Sezon | Grzech wyróżniony | Tagi                                                | Słowa kluczowe        |
| -------: | -------------------------------------------------- | --------------: | ----------------- | --------------------------------------------------- | --------------------- |
|        0 | Grzesznik LCB                                      |               0 | Lenistwo          | Limbus Company, LCB                                 | Rozerwanie            |
|       00 | Zabójca Rodu Ostrza                                |               0 | Gniew             | Syndykat, Ród Ostrza                                | Oddech                |
|       00 | Dyrektor G Corp.                                   |               1 | Lenistwo          | G Corp.                                             | Zatonięcie            |
|      000 | Dyrektor Południowej Sekcji 6 Stowarzyszenia Seven |               0 | Obżar.            | Fikserzy, Stowarzyszenie Seven                      | Rozerwanie            |
|      000 | Fikser Biura Trzonowiec                            |               2 | Lenistwo          | Fikserzy, Biuro Trzonowiec                          | Drżenie               |
|       00 | Południowa Sekcja 4 Stowarzyszenia Cinq            |               0 | Pycha             | Fikserzy, Stowarzyszenie Cinq                       | Oddech                |
|      000 | Lobotomy E.G.O:: Zaczarowana Kula                  | wydarzenie 9102 | Pycha             | Centrala Lobotomy Corp., Sprzęt E.G.O, L Corp.      | Oparzenie             |
|      000 | Chief Butler Wuthering Heights                     |               4 | Pycha             | Fikserzy, Wuthering Heights                         | Zatonięcie            |
|       00 | Student pointylizmu Serdecznego Palca              |               0 | Żądza             | Palce, Student, Szkoła Pointylizmu, Serdeczny Palec | Krwawienie            |
|      000 | Szef porządkowych 3. poziomu W Corp.               |               0 | Pycha             | W Corp.                                             | Ładunek, Rozerwanie   |
|      000 | Balwierz La Manchalandu                            |               5 | Obżar.            | Krwiopijca, Trzeci krewniak, La Manchaland          | Krwawienie            |
|      000 | Wataha Heishou - Gałąź Mao                         |               5 | Lenistwo          | Wataha Heishou, Wataha Heishou - Gałąź Mao, H Corp. | Rozerwanie            |
|      000 | Poborca siłowy 3. klasy T Corp.                    |               6 | Pycha             | T Corp.                                             | Drżenie               |
|      000 | Dowódca Zespołu 3 Awangardy Udjat LCA              |               7 | Pycha             | Limbus Company, LCA                                 | Drżenie, Zatonięcie   |
|      000 | Dom Pająków: Piastun ze Środkowego Palca           |               7 | Żądza             | Palce, Wielka Siostra, Dom Pająków, Środkowy Palec  | Oparzenie, Krwawienie |
|      000 | Szef Biura Klin                                    | wydarzenie 9110 | Żądza             | Fikserzy, Biuro Klin                                | Drżenie, Oddech       |

## Profile

### 0 Grzesznik LCB — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                     |
| Sezon                     | 0                                                                     |
| HP                        | 60 (+2,07 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −4                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Lenistwo                                                              |
| Tagi                      | Limbus Company, LCB                                                   |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Dobycie ostrza

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +1 |      3 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          3 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada 2 Rozerwania

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 2 Rozerwania

*Od ulepszenia 4:* Moneta 2: [Przy Trafieniu] Nakłada 2 Rozerwania  
Moneta 3: [Trafienie Awersem] Nakłada 1 Rozerwania

#### Umiejętność 2 (×2): Cięcie od tyłu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +4 |      2 |           +3 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Pycha  | Cięcie |          5 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: Jeżeli Szybkość jest wyższa niż celu, zadaje +10% obrażeń  
Moneta 2: Jeżeli Szybkość jest wyższa niż celu, zadaje +10% obrażeń

*Od ulepszenia 2:* Moneta 1: Jeżeli Szybkość jest wyższa niż celu, zadaje +20% obrażeń  
Moneta 2: Jeżeli Szybkość jest wyższa niż celu, zadaje +20% obrażeń

#### Umiejętność 3 (×1): Przebijające pchnięcie

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          6 |        +14 |      1 |           +3 |    1 |
|          4 | Przygnębienie | Przebicie |          7 |        +14 |      1 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli HP celu wynosi 50% lub więcej, zadaje +20% obrażeń

*Od ulepszenia 4:* Jeżeli HP celu wynosi 50% lub więcej, zadaje +20% obrażeń  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 1

#### Obrona: Unik

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |
|          4 | Lenistwo | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |

#### Pasywka bojowa: Egzekutor

*od ulepszenia 1; posiadane 4× Lenistwo*

Gdy Poczytalność celu jest poniżej 0, zadaje +10% obrażeń

#### Pasywka wsparcia: Żołnierski duch

*od ulepszenia 3; posiadane 5× Lenistwo*

1 Sojusznik z najwyższym HP zadaje +30% obrażeń wrogom z Poczytalnością poniżej 0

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 0                                                                     |
| HP                        | 82 (+2,82 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Gniew                                                                 |
| Tagi                      | Syndykat, Ród Ostrza                                                  |
| Słowa kluczowe            | Oddech                                                                |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Dobycie miecza

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +6 |      1 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Zyskuje 2 Oddechu

*Od ulepszenia 2:* Moneta 1: [Trafienie Awersem] Zyskuje 4 Oddechu

*Od ulepszenia 4:* Przy [Oddech] 5 lub wyższej Moc Monet +1  
Moneta 1: [Przy Trafieniu] Zyskuje 4 Oddechu

#### Umiejętność 2 (×2): Akupunktura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          4 |         +4 |      2 |           +1 |    1 |
|          3 | Żądza  | Przebicie |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Zyskuje 1 Wzrostu Obrażeń Siecznych w następnej turze

*Od ulepszenia 2:* [Wygrane Starcie] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Trafienie Awersem] Zyskuje 2 Wzrostu Obrażeń Siecznych w następnej turze

*Od ulepszenia 4:* [Wygrane Starcie] Zwiększa własny Licznik [Oddech] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 2 Wzrostu Obrażeń Siecznych w następnej turze

#### Umiejętność 3 (×1): Nurkujący cios

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Cięcie |          6 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Gdy HP celu jest poniżej 25%, Moc Końcowa +2  
Moneta 2: [Trafienie Krytyczne] Podnosi pierwszy Próg Przełamania o 20% zadanych obrażeń

*Od ulepszenia 4:* Gdy HP celu jest poniżej 50%, Moc Końcowa +2  
Moneta 2: [Trafienie Krytyczne] Podnosi pierwszy Próg Przełamania o 20% zadanych obrażeń

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |
|          4 | Pycha   | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 4:* Przy [Oddech] 6 lub wyższej Moc Monet +3

#### Pasywka bojowa: Opanowanie

*od ulepszenia 2; rezonans 2× Pycha*

Zadaje +20% obrażeń celom z HP poniżej 25%

#### Pasywka wsparcia: Dobijanie dla pewności

*od ulepszenia 3; posiadane 4× Pycha*

1 Sojusznik z najwyższą Poczytalnością zadaje +30% obrażeń wrogom z HP poniżej 25%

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 1                                                                     |
| HP                        | 76 (+2,6 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                                 |
| Poziom obrony             | poziom +2                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 65% / 35%                                                             |
| Grzech wyróżniony         | Lenistwo                                                              |
| Tagi                      | G Corp.                                                               |
| Słowa kluczowe            | Zatonięcie                                                            |
| Data aktualizacji         | 20230227                                                              |

#### Umiejętność 1 (×3): Rozkaz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 1 Ochrony na Sojusznika z najniższą Szybkością

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 Ochrony na Sojusznika z najniższą Szybkością

*Od ulepszenia 4:* Jeżeli cel ma 5+ [Zatonięcie], Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada 2 Ochrony na Sojusznika z najniższą Szybkością

#### Umiejętność 2 (×2): Rozkaz natarcia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Uderzenie |          4 |        +10 |      1 |           −1 |    1 |
|          3 | Obżar. | Uderzenie |          5 |        +10 |      1 |           −1 |    1 |
|          4 | Obżar. | Uderzenie |          6 |        +10 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 Wzrost Obrażeń na Sojusznika z najniższą Szybkością

*Od ulepszenia 2:* [Przy Użyciu] Nakłada 1 Wzrost Mocy Ataku na Sojusznika z najniższą Szybkością  
Moneta 1: [Trafienie Awersem] Nakłada 2 Wzrost Obrażeń na Sojusznika z najniższą Szybkością

*Od ulepszenia 4:* [Przy Użyciu] Nakłada 1 Wzrost Mocy Ataku na Sojusznika z najniższą Szybkością  
Moneta 1: [Przy Trafieniu] Nakłada 2 Wzrost Obrażeń na Sojusznika z najniższą Szybkością

#### Umiejętność 3 (×1): Okrzyk bojowy

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          6 |        +16 |      1 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Mocy Ataku

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Mocy Ataku  
Moneta 1: [Trafienie Awersem] Nakłada 4 [Zatonięcie]

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |
|          4 | Lenistwo | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |

#### Pasywka bojowa: Podniesienie morale

*od ulepszenia 2; rezonans 2× Lenistwo*

W następnej turze nakłada 2 [Pośpiech] na siebie i Sojuszników przylegających do niej na panelu w tej turze

#### Pasywka wsparcia: Determinacja

*od ulepszenia 3; posiadane 4× Lenistwo*

1 Sojusznik z najwyższym HP losowo zyskuje 1 Wzrost Mocy Ataku, 1 Wzrost Mocy Obrony albo 1 Ochronę na początku fazy walki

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 0                                                                     |
| HP                        | 86 (+2,96 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 5–6 / 5–7 / 5–8 / 5–8                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×1 (Zwykła), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 60%                                                                   |
| Grzech wyróżniony         | Obżar.                                                                |
| Tagi                      | Fikserzy, Stowarzyszenie Seven                                        |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20230406                                                              |

#### Umiejętność 1 (×3): Analiza predykcyjna

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Uderzenie |          5 |         +4 |      1 |           +0 |    1 |
|          3 | Obżar. | Uderzenie |          6 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* W starciu Moc Starcia celu -1  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Paraliżu

*Od ulepszenia 2:* W starciu Moc Starcia celu -2  
Moneta 1: [Przy Trafieniu] Nakłada 1 Paraliżu w następnej turze

*Od ulepszenia 4:* W starciu Moc Starcia celu -2  
Moneta 1: [Przy Trafieniu] Nakłada 1 Paraliżu w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 1 Rozerwania

#### Umiejętność 2 (×2): Dowodzenie w terenie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Lenistwo | Cięcie |          5 |         +5 |      2 |           +0 |    1 |

*Od ulepszenia 1:* W starciu Moc Starcia celu -1  
Moneta 1: [Trafienie Awersem] Zwiększa Licznik Rozerwania o 1  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 2 Spadki Poziomu Obrony  
Moneta 2: [Trafienie Awersem] Zwiększa Licznik Rozerwania o 1  
Moneta 2: [Trafienie Awersem] Nakłada w następnej turze 2 Spadki Poziomu Obrony

*Od ulepszenia 2:* W starciu Moc Starcia celu -2  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 1  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Obrony w następnej turze  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Obrony w następnej turze

*Od ulepszenia 4:* W starciu Moc Starcia celu -2  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 1  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Obrony w następnej turze  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik Rozerwania o 2  
Moneta 2: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Obrony w następnej turze

#### Umiejętność 3 (×1): Wykorzystanie luki

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          6 |         +2 |      3 |           +0 |    1 |

*Od ulepszenia 3:* W starciu Moc Starcia celu -2  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Ataku w następnej turze  
Moneta 3: [Przy Trafieniu] Zadaje dodatkowe obrażenia Sieczne równe 15% zadanych obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada Zbadaną Słabość w następnej turze

*Od ulepszenia 4:* W starciu Moc Starcia celu -2  
Jeżeli cel ma 7+ [Rozerwanie], Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada 2 Spadek Poziomu Ataku w następnej turze  
Moneta 3: [Przy Trafieniu] Zadaje dodatkowe obrażenia Sieczne równe 15% zadanych obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada Zbadaną Słabość w następnej turze

#### Obrona: Poprowadzę

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         13 |         +4 |      1 |           +5 |    1 |
|          4 | Obżar.  | obrona: blok |         13 |         +7 |      1 |           +5 |    1 |

[Przy Użyciu] Zyskuje 1 [Pośpiech] i 1 Wzrost Mocy Obrony w następnej turze

#### Pasywka bojowa: Rozpoznanie słabości

*od ulepszenia 2; rezonans 3× Obżar.*

Przy ataku słabą lub śmiertelną dla celu stroną zadaje +10% obrażeń

#### Pasywka wsparcia: Wymiana informacji

*od ulepszenia 3; posiadane 4× Obżar.*

1 Sojusznik z najwyższą Szybkością zadaje +10% obrażeń przy ataku słabą lub śmiertelną dla celu stroną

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 2                                                                     |
| HP                        | 68 (+2,39 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −3                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Lenistwo                                                              |
| Tagi                      | Fikserzy, Biuro Trzonowiec                                            |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20231004                                                              |

#### Umiejętność 1 (×3): Zaczekaj!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          4 |         +6 |      1 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +7 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +3 Licznika Drżenia  
Moneta 1: [Trafienie Awersem] Obniża Próg Przełamania o Licznik Drżenia (maks. 10)

*Od ulepszenia 2:* Gdy Umiejętność odrzucona, Zwiększa Licznik Drżenia o 4  
[Przy Użyciu] Zwiększa własny Licznik Drżenia o 2  
Przy Liczniku Drżenia 6 lub wyższym Moc Końcowa +1  
Moneta 1: [Przy Trafieniu] Obniża Próg Przełamania o Licznik Drżenia (maks. 10)

*Od ulepszenia 4:* Gdy Umiejętność odrzucona, Zwiększa Licznik Drżenia o 4  
[Przy Użyciu] Zwiększa własny Licznik Drżenia o 2  
Przy Liczniku Drżenia 6 lub wyższym Moc Końcowa +2  
Moneta 1: [Przy Trafieniu] Obniża Próg Przełamania o Licznik Drżenia (maks. 10)

#### Umiejętność 2 (×2): Rozpłatanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          2 |         +5 |      3 |           +4 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów  
Moneta 1: [Trafienie Awersem] Nakłada 1 [Drżenie]  
Moneta 2: [Trafienie Awersem] Nakłada 1 [Drżenie]  
Moneta 3: [Przy Trafieniu] Przy Liczniku Drżenia 6 lub wyższym wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

*Od ulepszenia 2:* Jeżeli ta Umiejętność zostaje odrzucona, zyskuje 1 [Wzrost Poziomu Ataku]  
[Przy Użyciu] Odrzuca 1 Umiejętność najniższej rangi spośród wszystkich slotów Umiejętności  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 3: [Przy Trafieniu] Przy Liczniku Drżenia 6 lub wyższym wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

*Od ulepszenia 4:* Jeżeli ta Umiejętność zostaje odrzucona, zyskuje 1 [Wzrost Poziomu Ataku]  
[Przy Użyciu] Odrzuca 1 Umiejętność najniższej rangi spośród wszystkich slotów Umiejętności  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Przy Liczniku Drżenia 6 lub wyższym wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

#### Umiejętność 3 (×1): Śmiała decyzja

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Odrzuca Umiejętności ze wszystkich slotów, według malejącej rangi  
Zużywa 10 Licznika Drżenia, aby zyskać Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 4 Drżenia  
Moneta 1: [Przy Trafieniu] Jeżeli Umiejętność zużyła Licznik Drżenia, zwiększa Licznik Drżenia o 3  
Moneta 2: [Trafienie Awersem] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1  
Moneta 3: [Trafienie Awersem] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1  
Moneta 4: [Trafienie Awersem] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Odrzuca Umiejętności ze wszystkich slotów, według malejącej rangi  
Zużywa 10 Licznika Drżenia, aby zyskać Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada 4 Drżenia  
Moneta 1: [Przy Trafieniu] Jeżeli Umiejętność zużyła Licznik Drżenia, zwiększa Licznik Drżenia o 3  
Moneta 2: [Przy Trafieniu] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1  
Moneta 3: [Przy Trafieniu] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1  
Moneta 4: [Przy Trafieniu] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

#### Obrona: Lek na kaca

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +5 |      1 |           +0 |    1 |
|          4 | Lenistwo | obrona: blok |         12 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów

*Od ulepszenia 4:* [Przy Użyciu] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów

#### Pasywka bojowa: Pijackie przechwałki

*od ulepszenia 2; posiadane 5× Lenistwo*

Przy wywołaniu Wybuchu Drżenia u wroga zadaje obrażenia Lenistwa równe 30% Podniesionego Progu Przełamania (maks. 20, zaokrąglone w dół)

#### Pasywka wsparcia: Kij i marchewka

*od ulepszenia 3; posiadane 3× Lenistwo*

1 Sojusznik z najwyższym Licznikiem Drżenia zyskuje +1 Licznika Drżenia z efektów Umiejętności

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 0                                                                     |
| HP                        | 82 (+2,82 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×2 (Zabójcza), Przebicie ×0,5 (Odporna), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 50%                                                                   |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Fikserzy, Stowarzyszenie Cinq                                         |
| Słowa kluczowe            | Oddech                                                                |
| Data aktualizacji         | 20231221                                                              |

#### Umiejętność 1 (×3): Marche

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Pycha  | Przebicie |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 2 [Pośpiech] w następnej turze  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1  
Moneta 2: [Trafienie Awersem] Zwiększa własny Licznik [Oddech] o 1

*Od ulepszenia 2:* [Przy Użyciu] Zyskuje 2 [Pośpiech] w następnej turze  
[Przy Użyciu] Ten slot zyskuje 1 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje 2 [Pośpiech] w następnej turze  
[Przy Użyciu] Ten slot zyskuje 3 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]

#### Umiejętność 2 (×2): Punition

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          3 |         +5 |      2 |           −1 |    1 |
|          3 | Przygnębienie | Przebicie |          4 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Trafienie Awersem] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

*Od ulepszenia 2:* Jeżeli Szybkość jest wyższa niż celu, Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
[Przy Użyciu] Ten slot Umiejętności zyskuje 2 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spętanie]

*Od ulepszenia 4:* Jeżeli Szybkość jest wyższa niż celu, Moc Monet +2  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
[Przy Użyciu] Ten slot Umiejętności zyskuje 4 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spętanie]

#### Umiejętność 3 (×1): Balestra Fente

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          8 |        +14 |      1 |           −1 |    1 |

*Od ulepszenia 3:* Przy [Oddech] 7 lub wyższej Moc Końcowa +2  
[Wygrane Starcie] Zyskuje [Oddech] według liczby starć (maks. 10)  
Moneta 1: [Przy Trafieniu] Nakłada [Wyzwanie na Pojedynek - Outis]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Pośpiech] w następnej turze na 2 Sojuszników z najniższą Szybkością  
Moneta 1: [Trafienie Krytyczne] Zadaje +50% obrażeń przy trafieniu krytycznym

*Od ulepszenia 4:* Przy [Oddech] 7 lub wyższej Moc Końcowa +4  
[Wygrane Starcie] Zyskuje [Oddech] według liczby starć (maks. 10)  
Moneta 1: [Przy Trafieniu] Nakłada [Wyzwanie na Pojedynek - Outis]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Pośpiech] w następnej turze na 2 Sojuszników z najniższą Szybkością  
Moneta 1: [Trafienie Krytyczne] +70% obrażeń przy trafieniu krytycznym

#### Obrona: Retraite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Pycha   | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Jeżeli Szybkość jest wyższa niż agresora, Moc Monet +1  
[Udany Unik] Zyskuje 1 [Oddech] (maks. 5)

*Od ulepszenia 4:* Moc Monet rośnie z różnicą Szybkości (Moc Monet +1 za każdą 1 różnicy; maks. 3)  
[Udany Unik] Zyskuje 1 [Oddech] (maks. 10)

#### Pasywka bojowa: Zbicie

*od ulepszenia 2; posiadane 3× Pycha*

Przy skutecznym uniku zyskuje 1 [Pośpiech] w następnej turze (maks. 3 razy)

#### Pasywka bojowa: Zbicie

*od ulepszenia 4; posiadane 3× Pycha*

Przy skutecznym uniku zyskuje 1 [Pośpiech] w następnej turze i Obniża Próg Przełamania o 5 (maks. 3 razy)

#### Pasywka wsparcia: Rada mentora

*od ulepszenia 3; rezonans 3× Pycha*

Jeżeli Szybkość 1 Sojusznika z najwyższą Szybkością jest wyższa niż wszystkich wrogów, jego Moc Starcia +1

#### Pasywka wsparcia: Rada mentora

*od ulepszenia 4; rezonans 3× Pycha*

Jeżeli Szybkość 1 Sojusznika z najwyższą Szybkością jest wyższa niż wszystkich wrogów, jego Moc Starcia +1  
Jeżeli ten sojusznik jest Fikserem Stowarzyszenia Cinq, zadaje +10% obrażeń Przebijających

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

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | wydarzenie 9102                                                       |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −3                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Centrala Lobotomy Corp., Sprzęt E.G.O, L Corp.                        |
| Słowa kluczowe            | Oparzenie                                                             |
| Data aktualizacji         | 20240111                                                              |

#### Umiejętność 1 (×3): Zapłon

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Gniew  | Uderzenie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 [Czarny Płomień] w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada [Oparzenie] równy [Czarny Płomień] celu

*Od ulepszenia 2:* Moc Monet +1 za każde 3 [Oparzenie] celu (maks. 2)  
Moneta 1: [Trafienie Awersem] Nakłada 1 [Czarny Płomień] w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada [Oparzenie] równy [Czarny Płomień] celu

*Od ulepszenia 4:* Moc Monet +1 za każde 3 [Oparzenie] celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Czarny Płomień] w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada [Oparzenie] równy [Czarny Płomień] celu

#### Umiejętność 2 (×2): Detonacja zaczarowanej kuli

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Jeżeli cel ma 6+ [Oparzenie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Przy mniej niż 4 [Zaczarowana Kula] zwiększa Licznik [Zaczarowana Kula] o 1, a w następnej turze nakłada [Czarny Płomień] równy [Zaczarowana Kula]  
Moneta 2: [Trafienie Awersem] Nakłada [Oparzenie] równy [Czarny Płomień] celu

*Od ulepszenia 2:* Moc Monet +1 za każde 6 [Oparzenie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Przy mniej niż 4 [Zaczarowana Kula] zwiększa Licznik [Zaczarowana Kula] o 1, a w następnej turze nakłada [Czarny Płomień] równy [Zaczarowana Kula]  
Moneta 2: [Przy Trafieniu] Nakłada [Oparzenie] równy [Czarny Płomień] celu

*Od ulepszenia 4:* Moc Monet +1 za każde 6 [Oparzenie] celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Przy mniej niż 4 [Zaczarowana Kula] zwiększa Licznik [Zaczarowana Kula] o 1, a w następnej turze nakłada [Czarny Płomień] równy [Zaczarowana Kula]  
Moneta 2: [Przy Trafieniu] Nakłada [Oparzenie] równy [Czarny Płomień] celu

#### Umiejętność 3 (×1): Strzał zaczarowaną kulą

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |         15 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Zadaje +0.5% obrażeń za każde 1 stosu [Oparzenie] celu (maks. 15%)  
  
[Przed Atakiem] Zyskuje 1 [Zaczarowana Kula]  
- Traci Poczytalność równą (([Zaczarowana Kula] -1) x 5)  
- Waga ataku staje się równa wartości [Zaczarowana Kula]  
- Przy Poczytalności 10 lub niższej 50% szans na atak bez rozróżniania celów  
  
[Koniec Ataku] Przy 7 [Zaczarowana Kula] resetuje go do 0 (traktowane jako zużycie ostatniej Amunicji)  
Moneta 1: [Przy Trafieniu] Nakłada [Czarny Płomień] równy [Zaczarowana Kula] w następnej turze

*Od ulepszenia 4:* Zadaje +1% obrażeń za każde 1 stosu [Oparzenie] celu (maks. 30%)  
  
[Przed Atakiem] Zyskuje 1 [Zaczarowana Kula]  
- Traci Poczytalność równą (([Zaczarowana Kula] -1) x 5)  
- Waga ataku staje się równa wartości [Zaczarowana Kula]  
- Przy Poczytalności 10 lub niższej 50% szans na atak bez rozróżniania celów  
  
[Koniec Ataku] Przy 7 [Zaczarowana Kula] resetuje go do 0 (traktowane jako zużycie ostatniej Amunicji)  
Moneta 1: [Przy Trafieniu] Nakłada [Czarny Płomień] równy [Zaczarowana Kula] w następnej turze

#### Obrona: Cena kuli

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |
|          4 | Pycha   | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 1 [Zaczarowana Kula] (1 raz na turę)  
[Koniec Umiejętności] Traci Poczytalność równą [Zaczarowana Kula]

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje 1 [Zaczarowana Kula] (1 raz na turę)  
[Przy Użyciu] Zyskuje Moc Końcową równą ([Zaczarowana Kula] x2)  
[Koniec Umiejętności] Traci Poczytalność równą [Zaczarowana Kula]

#### Pasywka bojowa: Fajka strzelca

*od ulepszenia 2; posiadane 3× Pycha*

Jeżeli Poziom Obrony głównego celu ataku jest obniżony o 4 lub więcej, zyskuje ([Oparzenie] głównego celu/2) [Oddech] przed atakiem (maks. 20 na turę)

#### Pasywka bojowa: Fajka strzelca

*od ulepszenia 4; posiadane 3× Pycha*

Jeżeli Poziom Obrony głównego celu ataku jest obniżony o 4 lub więcej, zyskuje tyle [Oddech], ile wynosi [Oparzenie] głównego celu, przed atakiem (maks. 20 na turę)

#### Pasywka wsparcia: Praca na zlecenie

*od ulepszenia 3; rezonans 3× Pycha*

1 Sojusznik z najwyższą Poczytalnością zadaje +10% obrażeń Umiejętnościami E.G.O

#### Pasywka wsparcia: Praca na zlecenie

*od ulepszenia 4; rezonans 3× Pycha*

1 Sojusznik z najwyższą Poczytalnością zadaje +10% obrażeń Umiejętnościami E.G.O  
Jeżeli Umiejętność E.G.O zużywa 7+ zasobów E.G.O, zadaje dodatkowo +5% obrażeń

#### Kwestie

- **Pozyskanie Tożsamości:** Don't step into my line of fire. Unless you'd like to be made a target of the Devil's Bullet, that is.
- **Poranne powitanie:** Don't get too used to the tranquility of this morning. A stray bullet will soon shatter through the windows of a containment unit.
- **Popołudniowe powitanie:** It seems that other departments wear their cuts and bruises like medals. A most meaningless posturing. In our department... survival alone is more than enough of a recognition.
- **Wieczorne powitanie:** We must be at full alert if the light goes out. That thing... must be watching us through its sights. Even in the dark.
- **Rozmowa 1:** Had I not found my home here, perhaps I would have become a soldier of a different Wing. When all personnel began fleeing in terror, I held my firearm fast, its muzzle glowing red-hot, and sought my target in the dull gloom of the chemical smoke.
- **Rozmowa 2:** As Captain of the Training Team, I have but one advice. You must NOT place your faith in human rationality here. Not even mine.
- **Rozmowa 3:** Some of my team look up to me as a hero. Some fear me, thinking me a cold-blooded killer. Ridiculous, isn't it? All I have ever done was to follow the manager's orders to the letter.
- **Rozmowa po synchronizacji 1:** I used to hesitate about... the 'definition' of what I killed. Because if I were to define my targets in certain ways... the thought of the bullet puncturing their hearts and breaking their skulls caused my aim to waver... So I went to Ms. Hod for her counsel. There, I came to an understanding that they're all just... targets. Nothing more, nothing less.
- **Rozmowa po synchronizacji 2:** Yes, I am aware. That at the bottom of this magazine awaits a bullet with my name on it. It will strike me down with a painless precision. ... As I have done so to all that I have set my sights on.
- **Bezczynność:** One must wonder if this bullet is taxed as well. Are they an exception, as they were generated by an Abnormality? Or is the Lobotomy Corporation taxed for them regardless?
- **Synchronizacja:** I remember the day when it offered me the contract.
- **Wybór do składu:** I am always ready.
- **Wejście na etap:** Time to let the shells hit the floor.
- **Wybór w walce:** I have them in my sights. State your business, quickly.
- **Rozpoczęcie ataku:** For the perfect shot.
- **Przełamanie wroga:** Bullseye.
- **Przełamanie:** Ach...
- **Pokonanie wroga:** Worry not. There won't be any pain.
- **Własna śmierć:** ... The contract won't end here...
- **Udana próba:** Indeed. These bullets are infallible.
- **Nieudana próba:** Though you may see a missed shot, I see an inevitability. For that is the nature of the contract.
- **Zwycięstwo:** The bullets will continue to regenerate, and I will continue to pull the trigger.
- **Zwycięstwo EX CLEAR:** Should the Manager order me to fire... the bullet will penetrate the target. Wherever it is, whichever it is, or whoever it is. Even... the loved ones.
- **Porażka:** Perhaps a certain hesitation remained still in my sights.

### 000 Chief Butler Wuthering Heights — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 4                                                                     |
| HP                        | 66 (+2,28 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom −3                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Fikserzy, Wuthering Heights                                           |
| Słowa kluczowe            | Zatonięcie                                                            |
| Data aktualizacji         | 20240328                                                              |

#### Umiejętność 1 (×3): Pukanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 7+ [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

#### Umiejętność 2 (×2): Ścieranie kurzu

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Przygnębienie | Uderzenie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Wygrane Starcie] Zwiększa Licznik [Zatonięcie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 2:* [Wygrane Starcie] Zwiększa Licznik [Zatonięcie] o 2  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Zatonięcie] o 2  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

#### Umiejętność 3 (×1): Jak pani rozkaże

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* [Wygrane Starcie] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 4: [Przy Trafieniu] Nakłada 3 [Echa Rezydencji] w następnej turze  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zadaje obrażenia Przygnębienia równe połowie Mocy [Zatonięcie] celu (maks. 20)

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 7+ [Zatonięcie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Zatonięcie] o 3  
Moneta 4: [Przy Trafieniu] Nakłada 3 [Echa Rezydencji] w następnej turze  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zadaje obrażenia Przygnębienia równe Mocy [Zatonięcie] celu (maks. 30)

#### Obrona: Bezczelny głupiec…!

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          3 |        +10 |      1 |           −3 |    1 |
|          4 | Przygnębienie | obrona: unik |          4 |        +10 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Udany Unik] Nakłada 1 [Zatonięcie] (maks. 3 razy na turę)

*Od ulepszenia 4:* [Udany Unik] Nakłada 1 [Zatonięcie] (maks. 6 razy na turę)

#### Pasywka bojowa: Głos pani…!

*od ulepszenia 2; rezonans 3× Przygnębienie*

- W starciu z celami mającymi Poczytalność poniżej -25, Moc Starcia +1 i zadaje +10% obrażeń  
- Zadaje +15% obrażeń celom posiadającym [Echa Rezydencji]  
- Przy wygranej w starciu z wszystkimi monetami odzyskuje 10 Poczytalności. Jeżeli Poczytalność jest już na maksimum, zyskuje 2 [Wzrost Poziomu Ataku] w następnej turze (2 razy na turę)

#### Pasywka bojowa: Głos pani…!

*od ulepszenia 4; rezonans 3× Przygnębienie*

- W starciu z celami mającymi Poczytalność poniżej 0, Moc Starcia +1 i zadaje +20% obrażeń  
- Zadaje +30% obrażeń celom posiadającym [Echa Rezydencji]  
- Przy wygranej w starciu z wszystkimi monetami odzyskuje 10 Poczytalności. Jeżeli Poczytalność jest już na maksimum, zyskuje 3 [Wzrost Poziomu Ataku] w następnej turze (2 razy na turę)

#### Pasywka wsparcia: Szkolenie Butlerów

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 Sojusznik z najwyższą Poczytalnością zyskuje Moc Starcia +1 przy starciu z celami mającymi Poczytalność poniżej -25

#### Kwestie

- **Pozyskanie Tożsamości:** Did you make sure to clean the dirt from your boots? I implore you to not touch a single thing, even furniture, in this manor without my explicit permission.
- **Poranne powitanie:** It's time to let the manor breathe. Open the curtains. Let the rushing gale and the pale ray of sunlight breathe through the manor's lungs!
- **Popołudniowe powitanie:** Warm yourself by this hearth should you feel the chill in your bones. It is the only place in this manor where you may feel any degree of warmth.
- **Wieczorne powitanie:** The tempest howls... I shall open the windows. So that... so that the voice of my Mistress grow clearer to my ears.
- **Rozmowa 1:** Do not hesitate to ask me if you are looking for something. I know this manor like the back of my hand; I know every location of every item in this house, from furniture to the smallest utensil.
- **Rozmowa 2:** Two and a half spoons of syrup, temperature moderately yet pleasantly warm. Documents waiting for your review have been placed on the desk. ... The hunt for the frenzied wolf is nigh, and our preparation cannot be more complete.
- **Rozmowa 3:** My ancestors are all laid to rest beneath this manor. Though the end of this contract lies in an ineffably far future... I know that its terms shall one day come to be.
- **Rozmowa po synchronizacji 1:** There are times when I would feel this insatiable, hypogean thirst... But I endure, for I await the day when this suffering would be rewarded. When that single swill of the waters graces my parched throat... oh, it shall be so ecstatic...
- **Rozmowa po synchronizacji 2:** We are contracted with the earth that this manor is built upon. No wuthering tempest, no lightning, no accursed wolf shall stand in our way until the contract is fulfilled.
- **Bezczynność:** She's noticed your presence the moment you stepped foot in this manor. You cannot hide from the Mistress, no matter where you are.
- **Synchronizacja:** Ah, a gift from the Mistress of the manor. I most graciously accept her offering.
- **Wybór do składu:** Time to receive the uninvited guests.
- **Wejście na etap:** I shall return before the next luncheon.
- **Wybór w walce:** Is something not to your liking?
- **Rozpoczęcie ataku:** If anyone even dares to lay their hands on this land, on the Mistress...
- **Przełamanie wroga:** Leave now or suffer, uninvited guest.
- **Przełamanie:** Oh, I hear it. The rush of the hypogean waters... it beckons me...
- **Pokonanie wroga:** Every uninvited thing must be removed from the premises.
- **Własna śmierć:** No, I can't... not before I drink from the waters...
- **Udana próba:** I have done as you commanded.
- **Nieudana próba:** This was my fault. My deepest apologies... Mistress.
- **Zwycięstwo:** Now, let us return to Wuthering Heights. There are many tasks at hand.
- **Zwycięstwo EX CLEAR:** Ah, you have witnessed me, my Mistress. I thank for your commendations; every single uninvited guest has been dealt with.
- **Porażka:** My deepest apologies, Mistress. We were... underprepared.

### 00 Student pointylizmu Serdecznego Palca — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                    |
| Sezon                     | 0                                                                     |
| HP                        | 69 (+2,26 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                                 |
| Poziom obrony             | poziom −2                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Żądza                                                                 |
| Tagi                      | Palce, Student, Szkoła Pointylizmu, Serdeczny Palec                   |
| Słowa kluczowe            | Krwawienie                                                            |
| Data aktualizacji         | 20240516                                                              |

#### Umiejętność 1 (×3): Kropkowanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Żądza  | Przebicie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 [Krwawienie]  
Moneta 2: [Trafienie Awersem] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* Jeżeli cel ma 6+ [Krwawienie], Moc Starcia +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Krwawienie], Moc Starcia +1  
Jeżeli cel ma 10+ [Krwawienie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

#### Umiejętność 2 (×2): Krwawy obraz

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          4 |         +4 |      2 |           +0 |    1 |
|          3 | Gniew  | Przebicie |          5 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] 20% szans na 1 ponowne użycie monety. +20% szans za każdy 1 rodzaj negatywnego efektu na celu  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 2:* Jeżeli cel ma 6+ [Krwawienie], Moc Starcia +1  
Moneta 2: [Przy Trafieniu] 20% szans na 1 ponowne użycie monety. +20% szans za każdy 1 rodzaj negatywnego efektu na celu  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] o 1  
Zwiększa Licznik [Krwawienie] nakładany przy ponownym użyciu monety efektami monet o 1

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Krwawienie], Moc Starcia +2  
Moneta 2: [Przy Trafieniu] 40% szans na ponowne użycie monety. Szansa rośnie o +20% za 1 rodzaj negatywnego efektu posiadanego przez cel, w górę (maks. 2 ponowne użycia na Umiejętność)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] o 1  
Zwiększa Licznik [Krwawienie] nakładany przy ponownym użyciu monety efektami monet o 1

#### Umiejętność 3 (×1): Kontrola dzieła

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Przebicie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Zadaje +10% obrażeń za każdy rodzaj negatywnego efektu posiadanego przez cel (maks. 30%)  
[Przy Użyciu] Nakłada 1 [Pośpiech] w następnej turze na 2 Sojuszników przylegających do niej na panelu  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 stosy 1 losowego efektu spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie]. Efekt wybierany losowo.  
Moneta 2: [Koniec Ataku] Jeżeli cel zostaje Przełamany albo ginie, nakłada 1 [Wzrost Obrażeń Przebicia] w następnej turze na 1 innego Sojusznika z najwyższą Poczytalnością

*Od ulepszenia 4:* Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
Zadaje +12.5% obrażeń za każdy rodzaj negatywnego efektu posiadanego przez cel (maks. 50%)  
[Przy Użyciu] Nakłada 1 [Pośpiech] w następnej turze na 2 Sojuszników przylegających do niej na panelu  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 stosy 1 losowego efektu spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie]. Efekt wybierany losowo.  
Moneta 2: [Koniec Ataku] Jeżeli cel zostaje Przełamany albo ginie, nakłada 1 [Wzrost Obrażeń Przebicia] w następnej turze na 1 innego Sojusznika z najwyższą Poczytalnością. Jeżeli ten sojusznik należy do Pierścienia, nakłada dodatkowo 1 [Wzrost Mocy Przebicia]

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Żądza   | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 10+ [Krwawienie], Moc Monet +3

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 10+ [Krwawienie], Moc Monet +7

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 1*

Ta Tożsamość liczy się wyłącznie jako „Tożsamość nakładająca [Krwawienie]”. Jej Umiejętności, które losowo nakładają [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] i [Zatonięcie], nie są traktowane przez ten efekt jako Umiejętności nakładające poszczególne Keywords.

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 2*

Ta Tożsamość liczy się wyłącznie jako „Tożsamość nakładająca [Krwawienie]”. Jej Umiejętności, które losowo nakładają [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] i [Zatonięcie], nie są traktowane przez ten efekt jako Umiejętności nakładające poszczególne Keywords.

#### Pasywka bojowa: Mnogość kropek

*od ulepszenia 2; posiadane 4× Żądza*

Na początku walki nakłada 2 stosy 1 losowego efektu spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie] na 1 wroga z najmniejszą liczbą rodzajów negatywnych efektów  
(w walkach skupionych Party)

#### Pasywka bojowa: Krwawy pointylista

*od ulepszenia 4*

Ta Tożsamość liczy się wyłącznie jako „Tożsamość nakładająca [Krwawienie]”. Jej Umiejętności, które losowo nakładają [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] i [Zatonięcie], nie są traktowane przez ten efekt jako Umiejętności nakładające poszczególne Keywords.

#### Pasywka bojowa: Mnogość kropek

*od ulepszenia 4; posiadane 4× Żądza*

Na początku walki nakłada 2 stosy 1 losowego efektu spośród: [Oparzenie], [Krwawienie], [Drżenie], [Rozerwanie] lub [Zatonięcie] na 2 wrogów z najmniejszą liczbą rodzajów negatywnych efektów  
(w walkach skupionych Party)

#### Pasywka wsparcia: Szkic

*od ulepszenia 3; posiadane 4× Żądza*

1 Sojusznik z najniższą Poczyt. odzyskuje 4 Poczytalności przy pokonaniu wroga posiadającego [Krwawienie]  
Odzyskuje dodatkowo 1 za każdy rodzaj negatywnego efektu posiadanego przez cel. (maks. 4, uruchamia się maks. 1 raz na turę)

#### Pasywka wsparcia: Szkic

*od ulepszenia 4; posiadane 4× Żądza*

1 Sojusznik z najniższą Poczyt. odzyskuje 4 Poczytalności przy pokonaniu wroga posiadającego [Krwawienie]  
Odzyskuje dodatkowo 1 za każdy rodzaj negatywnego efektu posiadanego przez cel. (maks. 4, uruchamia się maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** You're getting an 'F', end of story. No, I don't accept appeals.
- **Poranne powitanie:** It's only morning. Keep it down.
- **Popołudniowe powitanie:** This won't do. This won't do at all. Haah... Why don't we go out for some air? I just seem to lose all momentum at this time of day.
- **Wieczorne powitanie:** None of us are going to sleep until we deal with this task, understood? I don't care if we have to work through the night—just get it done.
- **Rozmowa 1:** Now, brief me on your capabilities. 'Command' and 'consultations'...? I... okay. I see. Still, contribute as much as you are able to the production of this work. We're doing a group project—I won't accept any freeloaders.
- **Rozmowa 2:** We wear white not because we're stupid and don't know that it stains easily. We wear white because clothes stained with all kinds of color at the end of the grueling artistic process is, in of itself, a piece of art that deserves appreciation.
- **Rozmowa 3:** As a rule, one out of five participants in most group projects are unsalvageable scum who have nothing to contribute to the team effort. Going by that rule, I bet this group has at least two or three such members.
- **Rozmowa po synchronizacji 1:** There are more 'dots' to this world than the ones drawn with a brush. A hole. A wound. A gaze. Barbed wires. The possibilities are endless.
- **Rozmowa po synchronizacji 2:** You there, wait. Stand still. Hm... would you allow me to puncture three little holes in your heart? I must say, it should make for a rather fascinating— ... Why are they running? Team! Get over here and seize them, stat!
- **Bezczynność:** Are your eyes glazing over? Focus.
- **Synchronizacja:** Do you understand the allure of contours of light and shadow? The beauty born from countless collections of dots? No? Then allow me to enlighten you.
- **Wybór do składu:** If you wish to have me on your team, then the rest of the group better be up to my standards.
- **Wejście na etap:** Gather around, everyone. It's time to discuss our project.
- **Wybór w walce:** I'm still in the conceptualization phase. Be quick about it.
- **Rozpoczęcie ataku:** A sound opinion. Let's go with that.
- **Przełamanie wroga:** The rough sketch is complete. Now be quick and paint over it.
- **Przełamanie:** Agh...
- **Pokonanie wroga:** This artwork is complete. Let us critique it once we return.
- **Własna śmierć:** I should've gotten... better teammates...
- **Udana próba:** I expect that our group project will receive a commendable review. And it's all thanks to me.
- **Nieudana próba:** ... Such tribulations are but an expected part of pursuing the path of art.
- **Zwycięstwo:** I'll give this performance a 'B'. Not bad, not great.
- **Zwycięstwo EX CLEAR:** A+. What an artful battle that was.
- **Porażka:** If you consider this mess you call 'command' an art... then I have to flunk you.

### 000 Szef porządkowych 3. poziomu W Corp. — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 0                                                                     |
| HP                        | 70 (+2,32 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×2 (Zabójcza), Uderzenie ×1 (Zwykła) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | W Corp.                                                               |
| Słowa kluczowe            | Ładunek, Rozerwanie                                                   |
| Data aktualizacji         | 20240725                                                              |

#### Umiejętność 1 (×3): Fala

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +3 |      2 |           +0 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Przy 4+ Liczniku [Ładunek] Moc Starcia +1  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Ładunek]

*Od ulepszenia 2:* [Przy Użyciu] Przy 4+ Liczniku [Ładunek] Moc Bazowa +1  
[Przy Użyciu] Przy 6+ Liczniku [Ładunek] Moc Starcia +1  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Ładunek]

*Od ulepszenia 4:* [Przy Użyciu] Przy 4+ Liczniku [Ładunek] Moc Bazowa +1  
[Przy Użyciu] Moc Starcia +1 za każde 5 Licznika [Ładunek] (maks. 2)  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2

#### Umiejętność 2 (×2): Naładowany skok

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Zazdrość | Uderzenie |          5 |         +5 |      2 |           +0 |    1 |
|          4 | Zazdrość | Uderzenie |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zużywa 6 Licznika [Ładunek], aby zyskać Moc Bazowa +1  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Zyskuje +1 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]

*Od ulepszenia 2:* [Przy Użyciu] Zużywa 6 Licznika [Ładunek], aby zyskać Moc Bazowa +1  
- Jeżeli zużyto Licznik [Ładunek], nakłada ([Ładunek] + 1) [Bariera Ładunku] na siebie i 2 innych Sojuszników z najmniejszą liczbą Licznika [Ładunek] (maks. 7 [Bariera Ładunku] na sojusznika, uruchamia się maks. 1 raz na turę)  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Ładunek]  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Trafienie Awersem] Jeżeli ta Umiejętność zużyła Licznik [Ładunek] przy użyciu, nakłada 2 [Spętanie] w następnej turze

*Od ulepszenia 4:* [Przy Użyciu] Zużywa 6 Licznika [Ładunek], aby zyskać Moc Monet +1  
- Jeżeli zużyto Licznik [Ładunek], nakłada ([Ładunek] + 2) [Bariera Ładunku] na siebie i 2 innych Sojuszników z najmniejszą liczbą Licznika [Ładunek] (maks. 8 [Bariera Ładunku] na sojusznika, uruchamia się maks. 2 razy na turę)  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek]  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Przy Trafieniu] Jeżeli ta Umiejętność zużyła Licznik [Ładunek] przy użyciu, nakłada 2 [Spętanie] w następnej turze

#### Umiejętność 3 (×1): Rozdarcie wymiaru

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          4 |         +3 |      4 |           +0 |    1 |

*Od ulepszenia 3:* [Początek Walki] Nakłada [Obciążenie] równy [Ładunek] na siebie i Sojuszników posiadających [Ładunek] (najwyższy Rezonans)  
(maks. 5 Sojuszników poza tą jednostką)  
[Przy Użyciu] Przy 2+ [Ładunek] i Liczniku [Ładunek] 7-14 zużywa cały Licznik [Ładunek], aby zyskać Moc Monet +1  
[Przy Użyciu] Zużywa 15 Licznika [Ładunek], aby zyskać Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Jeżeli ta Umiejętność zużyła 15 Licznika [Ładunek] przy użyciu, nakłada 2 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o (5 - [Ładunek]) (min. 0)

*Od ulepszenia 4:* [Początek Walki] Nakłada [Obciążenie] równy [Ładunek] na siebie i Sojuszników posiadających [Ładunek] (najwyższy Rezonans)  
(maks. 5 Sojuszników poza tą jednostką)  
[Przy Użyciu] Przy 2+ [Ładunek] i Liczniku [Ładunek] 7-14 zużywa cały Licznik [Ładunek], aby zyskać Moc Monet +2  
[Przy Użyciu] Zużywa 15 Licznika [Ładunek], aby zyskać Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Jeżeli ta Umiejętność zużyła 15 Licznika [Ładunek] przy użyciu, nakłada 3 [Rozerwanie]  
Moneta 4: [Przy Trafieniu] Zwiększa własny Licznik [Ładunek] o (5 - [Ładunek]) (min. 0)

#### Obrona: Rozłożenie plazmy

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Pycha   | obrona: blok |         10 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Moc Bazowa +1 za każde 2 Licznika [Ładunek] (maks. 5)  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek] (maks. 2 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Moc Bazowa +1 za każdy 1 Licznik [Ładunek] (maks. 10)  
[Przy Użyciu] Zyskuje +2 Licznika [Ładunek] (maks. 3 razy na turę)

#### Pasywka bojowa: Przeciążenie / Rozkaz sprzątania

*od ulepszenia 2; posiadane 3× Zazdrość*

Zyskuje 1 [Ładunek] za każde łączne zużycie 10 Licznika [Ładunek] podczas walki  
Na koniec tury nakłada 1 [Wzrost Mocy Starcia] w następnej turze na ([Ładunek]) pracowników W Corp., włącznie z tą jednostką, w odwrotnej kolejności Przydziału (maks. 5 sojuszników)

#### Pasywka wsparcia: Załamanie

*od ulepszenia 3; rezonans 4× Zazdrość*

1 Sojusznik z najwyższym Licznikiem [Ładunek] na początku tury: zadaje +10% obrażeń Umiejętnościami zużywającymi 7+ Licznika [Ładunek] (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Commencing train cleanup mission. Let's bring those passengers back to their seats.
- **Poranne powitanie:** I prefer to keep an empty stomach in the morning. I can get used to the sight of our passengers, but the smell... The smell is quite difficult to acclimate to.
- **Popołudniowe powitanie:** For lunch, I usually eat the premium boxed lunch sold at each WARP train station platform. From what I hear, the boxed lunch sold at the station located in the headquarters is the best of them all. I suggest that you seek it out if you ever have the chance.
- **Wieczorne powitanie:** Don't mind me, Executive Manager. You may return to your quarters. Once again, my shift extends to the last train of the day... I mean, the first train of tomorrow. I'll be here for a while...
- **Rozmowa 1:** I suppose the ticket price cuts and economy car ticket expansion caused by certain... unfortunate events are to blame for multiplying our workload by several magnitudes.
- **Rozmowa 2:** Now observe. If the passengers have barricaded themselves inside the car, then... rip the space to tear open the door before entering. A word of warning, however: do that only after the train has come to a complete stop.
- **Rozmowa 3:** Our mission is to properly recognize and match the correct genomes, put the parts back together, and bring the passengers back to their seats. Passenger neutralization is not our primary objective; it's just a part of the process.
- **Rozmowa po synchronizacji 1:** Some Cleanup Agents believe that they are unfit for this line of work, but... a leader should know how to make use of unmotivated subordinates as well. There may come a moment in which they show their usefulness, as they usually don't hold certain unnecessary ideations.
- **Rozmowa po synchronizacji 2:** Please, don't let the sights of the train disturb you. I am quite certain that this is business as usual for most Wings. If you find it difficult to stomach the sight, then I suggest coming back later. Because you'll be seeing these chunks of meat throughout the entire cleanup process.
- **Bezczynność:** ... I can't seem to return. No matter how many trains I board day after day.
- **Synchronizacja:** The homeward journey is...! Agh... it's still tumultuous.
- **Wybór do składu:** All Cleanup personnel to positions. Your shift's about to begin.
- **Wejście na etap:** Dimensional Ripple Gauntlets charged and at the ready.
- **Wybór w walce:** Please wait until this train is cleaned up. Then I'll answer your questions.
- **Rozpoczęcie ataku:** Testing gear charges. Let's clean them up in one fell swoop.
- **Przełamanie wroga:** Passenger neutralization confirmed.
- **Przełamanie:** Hup...
- **Pokonanie wroga:** Neutralization complete. Passenger reconstruction procedure, ready to commence.
- **Własna śmierć:** So this is how I... in this wandering path with no end in sight...
- **Udana próba:** I made sure that everyone on the team read the manual to the letter. This is but an expected result.
- **Nieudana próba:** ... The manual needs an update.
- **Zwycięstwo:** Cleanup complete. Now, since we're with the passengers, pretend what you saw didn't happen. Not a word of anything you saw or heard.
- **Zwycięstwo EX CLEAR:** We wrapped that up much earlier than expected. Rest up while we wait for the next train. I'll deal with the report in the meantime.
- **Porażka:** ... Cleanup failed. Gear charge at... zero. I can't... go back...

### 000 Balwierz La Manchalandu — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 5                                                                     |
| HP                        | 73 (+2,23 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                                 |
| Poziom obrony             | poziom +0                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                       |
| Grzech wyróżniony         | Obżar.                                                                |
| Tagi                      | Krwiopijca, Trzeci krewniak, La Manchaland                            |
| Słowa kluczowe            | Krwawienie                                                            |
| Data aktualizacji         | 20241017                                                              |

#### Umiejętność 1 (×3): Szycie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 10% zadanych obrażeń HP (maks. 10)  
[Przy Użyciu] Zużywa do 40 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 8 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zwiększa Licznik [Krwawienie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 10% zadanych obrażeń HP (maks. 10)  
[Przy Użyciu] Zużywa do 40 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 8 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zwiększa Licznik [Krwawienie] o 2  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], zwiększa Licznik [Krwawienie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], zwiększa Licznik [Krwawienie] o 1

*Od ulepszenia 4:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 10% zadanych obrażeń HP (maks. 10)  
[Przy Użyciu] Zużywa do 40 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 8 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zwiększa Licznik [Krwawienie] o 2  
[Przy Użyciu] Moc Monet +1 za każde 6 [Krwawienie] celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], zwiększa Licznik [Krwawienie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], zwiększa Licznik [Krwawienie] o 1

#### Umiejętność 2 (×2): Obcięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Żądza  | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 10% zadanych obrażeń HP (maks. 20)  
[Przy Użyciu] Zużywa do 60 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 6 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zyskuje 5 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Przy 10+ stosach [Krwawe ostrza nożyc] nakłada 1 [Cel Szycia] na cel w następnej turze

*Od ulepszenia 2:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 20% zadanych obrażeń HP (maks. 20)  
[Przy Użyciu] Zużywa do 60 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 6 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zyskuje 5 [Krwawienie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Przy 10+ stosach [Krwawe ostrza nożyc] nakłada 1 [Cel Szycia] na cel w następnej turze

*Od ulepszenia 4:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 20% zadanych obrażeń HP (maks. 20)  
[Przy Użyciu] Zużywa do 60 [Krwawa uczta], zyskując 1 [Krwawe ostrza nożyc] za każde zużyte 6 [Krwawa uczta]  
- Jeżeli nie udało się zużyć [Krwawa uczta], zyskuje 5 [Krwawienie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma [Cel Szycia], nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Cel Szycia] na cel w następnej turze

#### Umiejętność 3 (×1): Uszyję ci nową suknię!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 30% zadanych obrażeń HP (maks. 20)  
[Przed Atakiem] Przy 10+ stosach [Krwawe ostrza nożyc] Waga ataku +1  
[Przy Użyciu] Jeżeli cel ma 5+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Moc Starcia +1 za każde 6 [Krwawienie] celu (maks. 2)  
[Koniec Ataku] Zużywa 15 [Krwawe ostrza nożyc] za każdy zwiększony Waga ataku  
[Koniec Ataku] Jeżeli cel ginie, zwiększa [Krwawa uczta] o 10. Odzyskuje połowę [Krwawe ostrza nożyc] zużytej przez tę Umiejętność (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Przy 10+ stosach [Krwawe ostrza nożyc] zadaje +([Krwawe ostrza nożyc] x 2)% obrażeń (maks. 38%)  
- Przy 20+ stosach [Krwawe ostrza nożyc] zadaje zamiast tego +([Krwawe ostrza nożyc] x 3)% obrażeń (maks. 90%)

*Od ulepszenia 4:* Przy trafieniu tą Umiejętnością odzyskuje HP równy 30% zadanych obrażeń HP (maks. 20)  
[Przed Atakiem] Przy 10+ stosach [Krwawe ostrza nożyc] Waga ataku +1  
- Przy 20+ stosach [Krwawe ostrza nożyc] zamiast tego Waga ataku +2  
[Przy Użyciu] Jeżeli cel ma 5+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Moc Starcia +1 za każde 6 [Krwawienie] celu (maks. 2)  
[Koniec Ataku] Zużywa 10 [Krwawe ostrza nożyc] za każdy zwiększony Waga ataku  
[Koniec Ataku] Jeżeli cel ginie, zwiększa [Krwawa uczta] o 20. Odzyskuje połowę [Krwawe ostrza nożyc] zużytej przez tę Umiejętność (1 raz na turę)  
- Jeżeli cel ma [Cel Szycia], zwiększa dodatkowo [Krwawa uczta] o 20 i zyskuje 5 [Krwawe ostrza nożyc] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Przy Trafieniu] Przy 10+ stosach [Krwawe ostrza nożyc] zadaje +([Krwawe ostrza nożyc] x 3)% obrażeń (maks. 57%)  
- Przy 20+ stosach [Krwawe ostrza nożyc] zadaje zamiast tego +([Krwawe ostrza nożyc] x 4)% obrażeń (maks. 120%)

#### Obrona: Cóż za brak manier!

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          5 |         +6 |      1 |           +0 |    1 |
|          4 | Obżar. | obrona: kontra |          7 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Przy 10+ stosach [Krwawe ostrza nożyc] Moc Bazowa +1  
[Przy Użyciu] Przy własnym [Krwawienie] 5 lub wyższym Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Przy 10+ stosach [Krwawe ostrza nożyc] Moc Bazowa +1  
- Przy 20+ stosach [Krwawe ostrza nożyc] zamiast tego Moc Bazowa +2  
[Przy Użyciu] Moc Monet +1 za każde 5 [Krwawienie] własnych (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 1*

Jeżeli ta jednostka jest na polu albo znajduje się wśród jednostek mogących wejść na pole w tym spotkaniu, od 1. tury zwiększa [Krwawa uczta] o wartość obrażeń [Krwawienie] otrzymanych łącznie przez wszystkie jednostki.  
Gdy ta jednostka wchodzi na pole, śpiąca krew przesiąkająca pole bitwy wynurza się na powierzchnię.

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 2*

Jeżeli ta jednostka jest na polu albo znajduje się wśród jednostek mogących wejść na pole w tym spotkaniu, od 1. tury zwiększa [Krwawa uczta] o wartość obrażeń [Krwawienie] otrzymanych łącznie przez wszystkie jednostki.  
Gdy ta jednostka wchodzi na pole, śpiąca krew przesiąkająca pole bitwy wynurza się na powierzchnię.

#### Pasywka bojowa: TO NIE TEN STRÓJ!!!

*od ulepszenia 2; rezonans 3× Żądza*

Przy trafieniu zadaje +1% obrażeń za każde 10 [Skonsumowana Krwawa uczta] (maks. 20%)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 4*

Jeżeli ta jednostka jest na polu albo znajduje się wśród jednostek mogących wejść na pole w tym spotkaniu, od 1. tury zwiększa [Krwawa uczta] o wartość obrażeń [Krwawienie] otrzymanych łącznie przez wszystkie jednostki.  
Gdy ta jednostka wchodzi na pole, śpiąca krew przesiąkająca pole bitwy wynurza się na powierzchnię.

#### Pasywka bojowa: TO NIE TEN STRÓJ!!!

*od ulepszenia 4; rezonans 3× Żądza*

W starciu z [Cel Szycia] Moc Starcia +1  
Przy trafieniu zadaje +1.5% obrażeń za każde 10 [Skonsumowana Krwawa uczta] (maks. 30%)  
Przy trafieniu zadaje +0.5% obrażeń za każde 1 [Krwawienie] celu (maks. 10%)

#### Pasywka wsparcia: Twarda Krew Don Quixote, forma 8 - Nożyce

*od ulepszenia 3; posiadane 5× Żądza*

1 Sojusznik z najwyższą Szybkością: przy pokonaniu wroga na koniec ataku odzyskuje 10 HP (maks. 2 razy na turę)  
1 Sojusznik z najwyższą Szybkością: przy pokonaniu wroga na koniec ataku zwiększa Licznik [Krwawienie] o 1 dodatkowo przy nakładaniu Mocy [Krwawienie] efektami Umiejętności lub monet przez następną turę (maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Welcome. I'll show you what it means to really 'dress up'... You may look forward to it.
- **Poranne powitanie:** Don't laze around just because the Parade doesn't start until nightfall. You there, your seams are tearing. Stand still and I'll fix you right up—and you're skipping breakfast today.
- **Popołudniowe powitanie:** Hemobars... I'd rather starve than chew on that piece of cardboard. Ah! Why don't you help me test the shooting range? No one's managed to best my score just yet.
- **Wieczorne powitanie:** Mm... very well. Positively dashing. Feasting my eyes on the costumes and the masks of my creation walking the night streets does wonders for alleviating my fatigue. ... Hold on, that fool's worn his outfit inside-out again...
- **Rozmowa 1:** I'm not THE Barber for nothing. Though I am but a Third Kindred, my skill with the art of cutting is second to none in our Familia... ... This is not a challenge against the Father, so I would prefer if you didn't misconstrue my claims.
- **Rozmowa 2:** I need sturdy, durable string to sew these onto the skin... hm, no. I suppose leather straps would work better for that purpose. Haah... I suppose I can't use just any leather. I'll go find it myself.
- **Rozmowa 3:** Wait... which one of you was responsible for the attraction maintenance yesterday?! You saw me hit the target, yes? Did you see it go down? No! Don't tell me you're slacking because Father isn't here to watch your every move!
- **Rozmowa po synchronizacji 1:** Snip, snip. Every thread of fabric hanging like hangnails must be snipped off. Same goes for guests who do not mesh so well with the Carnival, those lesser than even my scraps of leftover fabric.
- **Rozmowa po synchronizacji 2:** Ha! Hahahaha! The sheer audacity makes me laugh! How dare you saunter in here with clothes so unbecoming of my attraction?! I'll kill— No. Sit still, and I'll cut you up and teach you what it means to dress for the occasion!
- **Bezczynność:** This is my home. I was on my journey home, when— no. This is where my Family is. This is where my Father and Children are.
- **Synchronizacja:** How are the preparations for the Parade going? Costumes? Stage prop? Haah... you lazy bums. I will take over the final review of the preparations!
- **Wybór do składu:** You called?
- **Wejście na etap:** Carnival time.
- **Wybór w walce:** Hm? Did the strap for your mask fall off?
- **Rozpoczęcie ataku:** I'll snip off the carbage!
- **Przełamanie wroga:** Huh. Did the seams burst?
- **Przełamanie:** Tsk...
- **Pokonanie wroga:** Not even worth a patchwork. Fall apart where you stand.
- **Własna śmierć:** A-at least let me keep the mask on...! ... Then... kill me...
- **Udana próba:** Heh. I knew I'd be coming first.
- **Nieudana próba:** ... Why won't this ride start?
- **Zwycięstwo:** The Parade itself went off without a hitch... but I saw some of you wearing outfits not up to my uniform regulations. Haven't I told you that I will not tolerate anyone wearing the clothes of my own making in such slovenly manners?
- **Zwycięstwo EX CLEAR:** That was a Parade worthy of the Carnival... Heh. The Lady of the Parade wears a particularly dazzling dress... I needn't tell you whose design it is, must I?
- **Porażka:** Are! You! Seeing! This! Mess! I'm almost ashamed to return home in this state... Oh... But... to what home will I return? Is it even there, still?

### 000 Wataha Heishou - Gałąź Mao — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 5                                                                     |
| HP                        | 69 (+2,34 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom −3                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Lenistwo                                                              |
| Tagi                      | Wataha Heishou, Wataha Heishou - Gałąź Mao, H Corp.                   |
| Słowa kluczowe            | Rozerwanie                                                            |
| Data aktualizacji         | 20250320                                                              |

#### Umiejętność 1 (×3): Błyskawiczny krok

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 6+ [Rozerwanie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Przy Szybkości 12 lub wyższej ponownie używa monetę 1 raz (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość jest o 3 lub więcej wyższa niż celu, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 2: [Przy Trafieniu] Przy Szybkości 10 lub wyższej ponownie używa monetę 1 raz (1 raz na Umiejętność)

#### Umiejętność 2 (×2): Zabójcze pchnięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Obżar. | Cięcie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 6+ [Rozerwanie], Moc Monet +1  
Moneta 2: Przy 10+ Szybkości zadaje +10% obrażeń  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Atak Jednostronny] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 2: Przy 10+ Szybkości zadaje +20% obrażeń  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

*Od ulepszenia 4:* Jeżeli Szybkość jest o 3 lub więcej wyższa niż celu, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozerwanie], Moc Monet +1  
[Atak Jednostronny] Zwiększa Licznik [Rozerwanie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Pośpiech] w następnej turze (2 razy na turę)  
Moneta 2: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

#### Umiejętność 3 (×1): Rzeźnicze ostrze z wyrytą klątwą

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość jest wyższa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Jeżeli Szybkość jest o 2 lub więcej wyższa niż celu, Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Atak Jednostronny] Zwiększa Licznik [Rozerwanie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa monety ponownie (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość jest wyższa niż celu, zadaje +(różnica Szybkości x Moc [Rozerwanie] celu)% obrażeń (maks. 50%)  
Moc Monet rośnie z różnicą Szybkości (Moc Monet +1 za każde 2 różnicy; maks. 2)  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozerwanie], Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Atak Jednostronny] Zwiększa Licznik [Rozerwanie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Rozerwanie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]

#### Obrona: Częściowa mutacja Heishou

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          5 |         +7 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Przy Użyciu] Jeżeli Szybkość jest o 2 lub więcej wyższa niż celu, Moc Bazowa +1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

*Od ulepszenia 4:* [Kontra Starciowa]  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Przy Użyciu] Jeżeli Szybkość tej jednostki jest większa niż celu, zyskuje Moc Bazową zależnie od różnicy Szybkości (Moc Bazowa +1 za każde 2 różnicy Szybkości; maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozerwanie]

#### Pasywka bojowa: Mutacja Heishou [Mao]

*od ulepszenia 2; posiadane 3× Obżar.*

Jeżeli ma [Biegacz【Mao】] a cel ma [Obrzęd Śmierci 【Haste】], zadaje +5% obrażeń za każde 1 [Biegacz【Mao】] (maks. 15%)

#### Pasywka wsparcia: Zajęcze stado

*od ulepszenia 3; rezonans 3× Obżar.*

1 Sojusznik z najwyższą Szybkością: zadaje +10% obrażeń atakując cele z [Rozerwanie]  
Zyskuje 1 [Pośpiech] w następnej turze (maks. 1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** The hare has no name. I am nothing but an animal lurking in the shadows.
- **Poranne powitanie:** Without your calling, the shadow dissipates under the sun. You may focus on your business of the day, my lord.
- **Popołudniowe powitanie:** Your luncheon is prepared. Now, I retreat into the shadows to ready myself for the assault you foresaw would unfold over this meal.
- **Wieczorne powitanie:** All in position. Give us but the smallest signal, and this husk of hares shall descend and blot out the very moon—the very last light your foes shall ever see.
- **Rozmowa 1:** Impertinent as it may be, I must impart to you a word of advice. Hold us close as tools in your hands, my lord, but never close to your heart. The loyalty of beasts lurking in the umbra lies with the title, not the one who wears it.
- **Rozmowa 2:** Where a shadow falls, two shall spring from whence it fell. Were we to be captured, we will dissipate like the traceless dust; we will have never heard nor seen of you, my lord.
- **Rozmowa 3:** I have no interest in the other Heishou, for I already know all that I must know about them. You needn't inform me of which Pack you wield, or the individualities of whom you wield. Were you to regale me of them nonetheless, it shall be but the ephemeral play of shadows, to be forgotten soon since.
- **Rozmowa po synchronizacji 1:** There is no more to be done here, my lord. The other hares are scouring the building in search of more to graze on. If you have no remaining commands, I will excuse myself... but I will remain vigilant of other lurking beasts.
- **Rozmowa po synchronizacji 2:** The cover of darkness provides a great advantage to the beasts... Do you understand? Your life was forfeit the moment this hare locked its eyes upon you.
- **Bezczynność:** …
- **Synchronizacja:** Your foe has been eliminated. To where must I hop next?
- **Wybór do składu:** I accept your command.
- **Wejście na etap:** Through the dead of night.
- **Wybór w walce:** My lord, to be present here in your person is— No, my lord. Please, do speak your will.
- **Rozpoczęcie ataku:** I will cut them down.
- **Przełamanie wroga:** What a pathetic cry.
- **Przełamanie:** ... Kah.
- **Pokonanie wroga:** You're finished.
- **Własna śmierć:** I may die here... but... the Mao branch shall...
- **Udana próba:** Effortlessly handled.
- **Nieudana próba:** ... Let us find a hare better suited to handle this.
- **Zwycięstwo:** I have carried out your command. The Mao branch has suffered significant losses, yet it is not for you to worry. More of us shall appear to fill the void.
- **Zwycięstwo EX CLEAR:** They are now in the shadows. Once the Sweepers finish their night's labor, once the day breaks anew, those seeking traces of the departed shall leave empty-handed. The umbra dissipates in the sun's light.
- **Porażka:** My failure is not the failure of our Heishou Pack. I am but one of many beasts... for I am nobody, nothing at all. More will arrive in droves to erase this failure.

### 000 Poborca siłowy 3. klasy T Corp. — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 6                                                                     |
| HP                        | 73 (+2,39 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +2                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                       |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | T Corp.                                                               |
| Słowa kluczowe            | Drżenie                                                               |
| Data aktualizacji         | 20250731                                                              |

#### Umiejętność 1 (×3): Przygotowanie do poboru

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +3 |      2 |           +1 |    1 |
|          4 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje +1 Licznik [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Zyskuje +2 Licznik [Drżenie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Drżenie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje +3 Licznik [Drżenie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Drżenie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

#### Umiejętność 2 (×2): Moduł mikrownękowy T Corp.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Lenistwo | Uderzenie |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Drżenie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 3+ Licznika [Drżenie], wywołuje [Wybuch Drżenia] 1 raz. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 2:* [Przy Użyciu] Zyskuje +3 Licznik [Drżenie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Drżenie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 10+ [Drżenie], zużywa 4 [Drżenie] celu, zwiększając Licznik [Drżenie] celu i własny o 2  
Moneta 3: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy] ani [Splątanie Amplitudy], zużywa 3 Licznika [Drżenie], aby uruchomić [Konwersja Amplitudy] w [Drżenie - Łańcuch]  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 3+ Licznika [Drżenie], wywołuje [Wybuch Drżenia] 1 raz. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje +4 Licznik [Drżenie]  
[Przy Użyciu] Jeżeli cel ma 6+ [Drżenie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 10+ [Drżenie], zużywa 4 [Drżenie] celu, zwiększając Licznik [Drżenie] celu i własny o 2  
Moneta 3: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], ta moneta zadaje +60% obrażeń  
Moneta 3: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy] ani [Splątanie Amplitudy], zużywa 3 Licznika [Drżenie], aby uruchomić [Konwersja Amplitudy] w [Drżenie - Łańcuch]  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 3+ Licznika [Drżenie], wywołuje [Wybuch Drżenia] 1 raz. Zmniejsza Licznik [Drżenie] celu o 1

#### Umiejętność 3 (×1): Pełna aktywacja buławy poborczej T-3

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeżeli cel ma [Zawieszenie Czasu], zadaje +30% obrażeń  
[Przy Użyciu] Jeżeli cel ma 6+ [Drżenie], Moc Monet +1  
[Koniec Ataku] Traci [Pożyczony czas]  
[Koniec Ataku] Zyskuje [Gwałtowne Windykacje] (1 raz na spotkanie)  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Zużywa do 3 [Drżenie] celu  
- Zwiększa własny Licznik Drżenia o (zużyte [Drżenie] x 2)  
- Nakłada ([Drżenie] zużyte - 1) [Spętanie] w następnej turze  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 3+ Licznika [Drżenie], [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Początek Monety] Zużywa cały Licznik [Drżenie]  
- Moc Monet +1 za każde zużyte 5 Licznika [Drżenie] (maks. 5)  
- Zadaje +1% obrażeń za każde zużyte 1 Licznik [Drżenie] (maks. 50%)  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Pożyczony czas], wywołuje [Wybuch Drżenia]  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Pożyczony czas], nakłada 2 [Zawieszenie Czasu]

*Od ulepszenia 4:* Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], zadaje +30% obrażeń  
Jeżeli cel ma [Zawieszenie Czasu], zadaje +30% obrażeń  
[Przy Użyciu] Moc Monet +1 za każde 6 [Drżenie] celu (maks. 2)  
[Przy Użyciu] Jeżeli cel ma [Spętanie], Moc Starcia +1  
[Koniec Ataku] Traci [Pożyczony czas]  
[Koniec Ataku] Zyskuje [Gwałtowne Windykacje] (1 raz na spotkanie)  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Zużywa do 3 [Drżenie] celu  
- Zwiększa własny Licznik Drżenia o (zużyte [Drżenie] x 2)  
- Nakłada ([Drżenie] zużyte - 1) [Spętanie] w następnej turze  
Moneta 2: [Przy Trafieniu] Jeżeli cel ma 3+ Licznika [Drżenie], wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Początek Monety] Zużywa cały Licznik [Drżenie]  
- Moc Monet +1 za każde zużyte 4 Licznika [Drżenie] (maks. 5)  
- Zadaje +2% obrażeń za każde zużyte 1 Licznik [Drżenie] (maks. 100%)  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Pożyczony czas], wywołuje [Wybuch Drżenia]  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Pożyczony czas], nakłada 2 [Zawieszenie Czasu]

#### Obrona: Pożyczony czas - mikrownęka

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          2 |         +8 |      1 |           +3 |    1 |
|          4 | Lenistwo | obrona: blok |          3 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
[Początek Walki] Jeżeli nie jest w stanie [Pożyczony czas], zyskuje 4 [Pożyczony czas] na koniec tury (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Drżenie] celu i własny o 2  
[Przegrane Starcie] Zwiększa własny Licznik [Drżenie] o 4  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
[Początek Walki] Jeżeli nie jest w stanie [Pożyczony czas], zyskuje 4 [Pożyczony czas] na koniec tury (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Drżenie] celu i własny o 2  
[Przegrane Starcie] Zwiększa własny Licznik [Drżenie] o 4  
Moneta 1: [Moneta Niezniszczalna]

#### Pasywka bojowa: Złoty czas - mikrownęka

*od ulepszenia 2; posiadane 5× Lenistwo*

Na koniec tury przy HP między 10% ~ 20% natychmiast odzyskuje 80% Maks. HP i dochodzi z Przełamania (1 raz na spotkanie)  
  
Jeżeli ma [Pożyczony czas], jej Umiejętności zyskują Moc Końcowa +1

#### Pasywka wsparcia: Sprawne wykonywanie obowiązków służbowych

*od ulepszenia 3; posiadane 5× Lenistwo*

1 Sojusznik z najwyższą Szybkością zadaje +10% obrażeń atakując cel Przełamany

#### Kwestie

- **Pozyskanie Tożsamości:** You have thirty-one T Corp. central clock tower seconds to present your defense. No additional time will be allocated.
- **Poranne powitanie:** It's pointless to divide your days into mornings, days, and afternoons. My morning has to be longer than the sum of all of you significant defaulters' days anyway.
- **Popołudniowe powitanie:** Part of the reason I enjoy a three-hour-and-twenty-minute lunch is to give myself a minimum allotted socializing time in midst of this busy hustle of a life. Though, for some, it could be breakfast while it may be dinnertime for others.
- **Wieczorne powitanie:** Don't worry. I have long nights. Coming out on the wrong side of the nighttime wealth disparity in a meritocracy is a personal failure. Learn to be frugal.
- **Rozmowa 1:** Hey. Have you been keeping up with deposits into an installment savings account like I told you to? Don't waste your time on insignificant fancies like sleeping in, am I understood? There is never enough time when you need it.
- **Rozmowa 2:** Organized time trafficking efforts require a more specialized collection methodology. That is why the Violent Defaulter Collections Unit exists. Elite Collection Staff who can handily withstand and wipe the floor with whoever dares to come at us with their ill-gotten time... that's us.
- **Rozmowa 3:** This hat's a status symbol... the higher we rise in the employee Class hierarchy, the taller the hat gets, just like our statuses. Of course, therein exists a double meaning—that higher-ranking employees with proper class possess the finesse to conduct their collection efforts without losing their hats.
- **Rozmowa po synchronizacji 1:** ... Indeed. This could only mean that I do have some room for improvement. I'm far from struggling, but... to drop my hat? At least this mission'll make it worth my time.
- **Rozmowa po synchronizacji 2:** Hah, time vault? Did you really think that behind a picture frame was an inconspicuous place to hide it? I didn't even need to break out the Time-space Counter. And using such a cheap, shoddy vault for precious time...? I suppose it's that same *extraordinary* intellect that led them to break Taboos.
- **Bezczynność:** Pay no mind. I'm still working on various responsibilities even in lieu of your commentary. Hm. Tally's already at four collections.
- **Synchronizacja:** You made me drop my hat... impressive. T-3 Repossessor Model - Mace, engage max activation.
- **Wybór do składu:** Let's leave right away. We're wasting time milling around.
- **Wejście na etap:** Collection time.
- **Wybór w walce:** *It'sHardToCommunicateWhenI'mInAcceleratedTime.*
- **Rozpoczęcie ataku:** This is a warranted execution of official duties.
- **Przełamanie wroga:** Slowed to a crawl already?
- **Przełamanie:** Hnngh... The time...
- **Pokonanie wroga:** Hmmm, came to a full stop, did you? No matter. Your time debt's been collected.
- **Własna śmierć:** Impossible... But... I saved up so much time... for that day... I never got... to...
- **Udana próba:** You know how to work smart. I saved some time thanks to you.
- **Nieudana próba:** What a waste of time... If only it could be rewound.
- **Zwycięstwo:** All necessary time has been collected. Ah, I'm off to my next collection. Oh, forgot to tell you this earlier, but I'll leave the report to you. No, never mind. Here's the report. I thought the time wasted worrying about whether you'd write a good report was better used for writing the report myself.
- **Zwycięstwo EX CLEAR:** Success is all about time management; winners wisely manage their time, while losers get pushed around by time. Read it in the morning paper I picked up on the way to work. I certainly lived up to it, didn't I?
- **Porażka:** You... don't have a tomorrow... When the Class 4 Future Severance Unit arrives... they'll rip your tomorrows away...!

### 000 Dowódca Zespołu 3 Awangardy Udjat LCA — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 7                                                                     |
| HP                        | 73 (+2,85 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×0,5 (Odporna), Przebicie ×1 (Zwykła), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 50%                                                                   |
| Grzech wyróżniony         | Pycha                                                                 |
| Tagi                      | Limbus Company, LCA                                                   |
| Słowa kluczowe            | Drżenie, Zatonięcie                                                   |
| Data aktualizacji         | 20251231                                                              |

#### Umiejętność 1 (×3): Szermierka khopeshem

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Zatonięcie] i [Drżenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 3 w następnej turze  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Zatonięcie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Jeżeli ma [Oko Udżat [Awangarda]], Moc Starcia +1  
[Wygrane Starcie] Nakłada 2 [Pęknięcie Sheut]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Ochrona] w następnej turze (1 raz na turę)

#### Umiejętność 2 (×2): Cięcie mirażu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 5 w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 5 w następnej turze  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Zatonięcie] i [Drżenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 5 w następnej turze  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Zatonięcie] i [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Jeżeli ma [Oko Udżat [Awangarda]], Moc Starcia +2 i zadaje +30% obrażeń  
[Wygrane Starcie] Nakłada 2 [Pęknięcie Sheut]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Drżenie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Zyskuje 1 [Ochrona] w następnej turze (1 raz na turę)

#### Umiejętność 3 (×1): Awangarda dokończy dzieła

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          6 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 8 w następnej turze  
[Przy Użyciu] Moc Bazowa +1 za każdy [Pocisk Rozłamowy LCA], który ta Umiejętność ma zużyć  
[Koniec Ataku] Zyskuje 2 [Ochrona] w następnej turze (1 raz na turę)  
[Koniec Ataku] Przy 2 lub mniej [Pocisk Rozłamowy LCA] stosuje [Przeładowanie] (5 razy na spotkanie)  
Moneta 1: Zużywa 2 [Pocisk Rozłamowy LCA]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Błękitny Piasek] w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Osłabienie Odporności na Przygnębienie] (1 raz na turę)  
Moneta 3: Zużywa 2 [Pocisk Rozłamowy LCA]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* Jeżeli ma [Oko Udżat [Awangarda]], zadaje +50% obrażeń  
[Przy Użyciu] Zwiększa [Wartość Prowokacji] tego slotu Umiejętności o 8 w następnej turze  
[Przy Użyciu] Przy 6+ (suma [Zatonięcie] i [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Moc Bazowa +1 za każdy [Pocisk Rozłamowy LCA], który ta Umiejętność ma zużyć  
[Koniec Ataku] Zyskuje 2 [Ochrona] w następnej turze (1 raz na turę)  
[Koniec Ataku] Przy 2 lub mniej [Pocisk Rozłamowy LCA] stosuje [Przeładowanie] (5 razy na spotkanie)  
Moneta 1: Zużywa 2 [Pocisk Rozłamowy LCA]  
Moneta 1: Zadaje +(zużyte [Pocisk Rozłamowy LCA] x 30)% obrażeń  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] celu o 2  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Błękitny Piasek] w następnej turze  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Osłabienie Odporności na Przygnębienie] (1 raz na turę)  
Moneta 3: Zużywa 2 [Pocisk Rozłamowy LCA]  
Moneta 3: Zadaje +(zużyte [Pocisk Rozłamowy LCA] x 30)% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma Poczytalność, wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] o 1  
Jeżeli Poczytalność celu jest poniżej 0, nakłada 1 [Wrażliwość na Przygnębienie] (1 raz na turę)

#### Obrona: Zebranie się w sobie

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Przy trafieniu, gdy ma Tarczę, nakłada 3 [Zatonięcie] na agresora (3 razy na turę)  
[Przy Użyciu] Zyskuje Tarczę równą 5% Maks. HP za każde 1 [Ochrona] (maks. 15%, 1 raz na turę)

*Od ulepszenia 4:* Przy trafieniu, gdy ma Tarczę, nakłada 3 [Zatonięcie] na agresora (3 razy na turę)  
[Przy Użyciu] Jeżeli ma [Oko Udżat [Awangarda]], zyskuje 1 [Ochrona] (1 raz na turę)  
[Przy Użyciu] Zyskuje Tarczę równą 5% Maks. HP za każde 1 [Ochrona] (maks. 15%, 1 raz na turę)

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 1*

Na początku tury jeżeli wróg ma dowolny efekt zmieniający typ Paniki, zyskuje 1 [Oko Udżat [Awangarda]]  
  
Jeżeli ma [Oko Udżat [Awangarda]], przy trafieniu podstawową Umiejętnością ataku nakłada 1 [Pęknięcie Sheut] (maks. 15 na turę)  
  
Suma stosów [Ochrona] zyskiwanych przez podstawowe Umiejętności i efekt [Oko Udżat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 2*

Na początku tury jeżeli wróg ma dowolny efekt zmieniający typ Paniki, zyskuje 1 [Oko Udżat [Awangarda]]  
  
Jeżeli ma [Oko Udżat [Awangarda]], przy trafieniu podstawową Umiejętnością ataku nakłada 1 [Pęknięcie Sheut] (maks. 15 na turę)  
  
Suma stosów [Ochrona] zyskiwanych przez podstawowe Umiejętności i efekt [Oko Udżat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Oddział awangardy

*od ulepszenia 2; rezonans 3× Przygnębienie*

Zadaje +5% obrażeń za każde 1 [Ochrona] (maks. 15%)  
  
Na początku walki zyskuje 2 [Oko Udżat [Awangarda]]

#### Pasywka bojowa: Berło Horusa - replika

*od ulepszenia 3*

Na początku tury jeżeli wróg ma dowolny efekt zmieniający typ Paniki, zyskuje 1 [Oko Udżat [Awangarda]]  
  
Jeżeli ma [Oko Udżat [Awangarda]], przy trafieniu podstawową Umiejętnością ataku nakłada 1 [Pęknięcie Sheut] (maks. 15 na turę)  
- Jeżeli zużyto [Pocisk Rozłamowy LCA], nakłada dodatkowo po 1 [Pęknięcie Sheut] za każde zużyte [Pocisk Rozłamowy LCA]  
  
Suma stosów [Ochrona] zyskiwanych przez podstawowe Umiejętności i efekt [Oko Udżat [Awangarda]] nie może przekroczyć 5 na turę

#### Pasywka bojowa: Oddział awangardy

*od ulepszenia 3; rezonans 3× Przygnębienie*

Zadaje +5% obrażeń za każde 1 [Ochrona] (maks. 15%)  
  
Na początku walki zyskuje 2 [Oko Udżat [Awangarda]]

#### Pasywka wsparcia: Sokole oko

*od ulepszenia 3; rezonans 3× Przygnębienie*

Na początku walki nakłada 1 [Ochrona] w następnej turze na 1 Sojusznika z najniższym procentem HP

#### Kwestie

- **Pozyskanie Tożsamości:** EM interceptor... faulty. Emergency shielding alloy... faulty. Rifle pressure regulator... hah. Faulty.
- **Poranne powitanie:** I received the report first thing in the morning. The Recon team walked right into the Spiders' web and was subsequently annihilated, I hear. We must begin preparations as soon as possible. Let's think... We need to lure those clever Spiders out of their den somehow.
- **Popołudniowe powitanie:** Training complete. I've just received a report that the Chief Executive Director has sent us special gourmet meals packaged in a stasis preservation box. Those who insist on dining outside regardless, raise your hands now. ... Very well. I'll report today's tally of meal skippers as 0.
- **Wieczorne powitanie:** Feel free to remove your helmets when on standby at night, but remain fully geared and armed otherwise. You never know what kind of unscrupulous forces might try to destabilize our company during its period of expansion.
- **Rozmowa 1:** Furusiyya refers to the series of combat training manuals containing various battlefield situations that may be encountered in the City, and the appropriate countermeasures for each of them. Commit every single letter of it to your memory—both muscle and brain—and it will be of great boon to our future operations. I, your team leader, has... heh, wasted no more than 3 days memorizing every piece of information in the entire series.
- **Rozmowa 2:** I've done more than my share of commanding entire armies and reading the grand currents of war. So... I wished to move on from that. I'm more comfortable leading a small squad like this now, anyway. I won't be entitled to as much compensation, but... it also means that I'll have less to be responsible for.
- **Rozmowa 3:** Should you have need of something for a mission, don't worry about the costs; simply compile a list of items and report—ahem. No, no need to report them. Just compile a list and leave it in my office. *sigh* I can't seem to shake the lingo from back then.
- **Rozmowa po synchronizacji 1:** When members of Limbus Company encounter a problem that cannot be resolved independently, and if the nature of the "problem" is something that can be resolved through force—whether it be Sweepers, Fingers, or Taboo Hunters of Wings—we are called to *address* the issue.
- **Rozmowa po synchronizacji 2:** Udjat Office approached me with a job during my itinerant years following the Smoke War, when I was unable to find a footing for myself. I had no reason to refuse their offer, especially when it came coupled with a massive salary and... the promise of aid when I eventually embark on my homeward journey.
- **Bezczynność:** ... Looks like we're having an unusually easy day today. Maybe I can— ... Tsk, never should've said anything.
- **Synchronizacja:** Udjat Khamsa, Sitta, maneuver to our left with me. Udjat Talata, Ashara, circumnavigate the building to its back entrance. Remaining units, hold this position. Maintain pressure at will on the target.
- **Wybór do składu:** *static* This is LCA Vanguard Team, Udjat. Radio check, over.
- **Wejście na etap:** Ready for assault, over.
- **Wybór w walce:** No need. I've already spotted a gap. The Eye of Udjat... never misses faults in allied defensive positions.
- **Rozpoczęcie ataku:** Encircle the target.
- **Przełamanie wroga:** As predicted...
- **Przełamanie:** Dammit, this pattern...
- **Pokonanie wroga:** Enemy unit neutralized... Kill confirmed.
- **Własna śmierć:** This is... *sigh* Disregard. All units, continue to... engage...
- **Udana próba:** Position captured. Moving on to the next.
- **Nieudana próba:** Failed to capture position... But our objective remains the same.
- **Zwycięstwo:** The recon team suffered some losses... but the plan went off without a hitch. All clear. Commencing extraction. We'll leave the rest to the Clearance Department.
- **Zwycięstwo EX CLEAR:** Once, a terrifying officer of a Finger and a Star of the City... Now, nothing but an embarrassing has-been. ... This is LCA Vanguard Team, Udjat. Objective completed. Will retrieve the target's remains for handover to the research department.
- **Porażka:** But I checked every piece of equipment for failure... How did these—dammit! We can't handle these targets with faulty equipment! Alerting all Udjat stations! Obstacle insurmountable! Extract, extract now!

### 000 Dom Pająków: Piastun ze Środkowego Palca — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | 7                                                                     |
| HP                        | 91 (+3,24 za poziom)                                                  |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                 |
| Poziom obrony             | poziom +5                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×2 (Zabójcza), Uderzenie ×0,5 (Odporna) |
| Progi Przełamania (HP)    | 75%                                                                   |
| Grzech wyróżniony         | Żądza                                                                 |
| Tagi                      | Palce, Wielka Siostra, Dom Pająków, Środkowy Palec                    |
| Słowa kluczowe            | Oparzenie, Krwawienie                                                 |
| Data aktualizacji         | 20260528                                                              |

#### Umiejętność 1 (×3): Deptanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +2 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          4 | Żądza  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 3:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przed Użyciem] Jeżeli jej miecz jest w stanie [Lævateinn], uruchamia się jako „Wypatroszę cię jak rybę”  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], nakłada 1 [Spętanie] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przed Użyciem] Jeżeli jej miecz jest w stanie [Lævateinn], uruchamia się jako „Wypatroszę cię jak rybę”  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], moneta 2 staje się [Moneta Niezniszczalna]em  
[Przy Użyciu] Odzyskuje 5 Poczytalności  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 1: [Przy Trafieniu] Podnosi Próg Przełamania o 5  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], nakłada 1 [Spętanie] w następnej turze (1 raz na turę)

#### Umiejętność 2 (×2): Nie daj się złamać byle czemu!

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Zazdrość | Uderzenie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Spętanie] w następnej turze (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 3:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przed Użyciem] Jeżeli ma [Lævateinn], uruchamia się jako „Cios w Brzuch”  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Spętanie] w następnej turze (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], zadaje obrażenia Uderzenia równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 20%)

*Od ulepszenia 4:* Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przed Użyciem] Jeżeli ma [Lævateinn], uruchamia się jako „Cios w Brzuch”  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Zamienia monety tej Umiejętności w [Moneta Niezniszczalna]y według stosów [Środkowy - Tatuaż urazy [Wielka Siostra]], poczynając od monety 3  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Spętanie] w następnej turze (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Paraliż] w następnej turze (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], zadaje obrażenia Uderzenia równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 20%)

#### Umiejętność 3 (×1): Stempel zemsty

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Krwawienie] celu) (maks. 3)  
[Przed Użyciem] Jeżeli ma [Lævateinn], uruchamia się jako „Całkowita Zagłada”  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans) (maks. 6)  
[Przy Użyciu] Moc Końcowa +1 za każde 1 stosu [Środkowy - Tatuaż urazy [Wielka Siostra]] (maks. 3)  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Koniec Ataku] Zużywa cały [Środkowy - Uraza]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]

*Od ulepszenia 4:* Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Krwawienie] celu) (maks. 3)  
Przy 6+ Pełnych Rezonansach Zazdrości Moc Monet +1  
[Przed Użyciem] Jeżeli ma [Lævateinn], uruchamia się jako „Całkowita Zagłada”  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans) (maks. 6)  
[Przy Użyciu] Moc Końcowa +1 za każde 1 stosu [Środkowy - Tatuaż urazy [Wielka Siostra]] (maks. 3)  
[Przy Użyciu] Zamienia monety tej Umiejętności w [Moneta Niezniszczalna]y według stosów [Środkowy - Tatuaż urazy [Wielka Siostra]], poczynając od monety 3  
[Przy Użyciu] Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], przy trafieniu monetą nakłada [Oparzenie] równy bazowej wartości [Krwawienie] nakładanej przez Umiejętność  
[Koniec Ataku] Zużywa cały [Środkowy - Uraza]  
[Koniec Ataku] Jeżeli ta Umiejętność została uruchomiona jako Kontra, zyskuje 1 [Wzrost Obrażeń Uderzenia] w następnej turze (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznik [Krwawienie]

#### Umiejętność 4 (×0): Wypatroszę cię jak rybę

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      2 |           +3 |    1 |
|          4 | Zazdrość | Uderzenie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 3:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 1: [Przy Trafieniu] Podnosi Próg Przełamania o 5  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
Moneta 2: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], nakłada 1 [Spętanie] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Moc Monet +1 za każde 6 (suma [Oparzenie] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], przy trafieniu monetą nakłada 1 Mocy [Krwawienie]  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 1: [Przy Trafieniu] Podnosi Próg Przełamania o 10  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
Moneta 2: [Przy Trafieniu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], nakłada 1 [Spętanie] i 1 [Paraliż] w następnej turze (1 raz na turę)

#### Umiejętność 5 (×0): Kosa w bebechy [Lævateinn]

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          2 |         +3 |      5 |           +4 |    1 |
|          4 | Zazdrość | Uderzenie |          3 |         +3 |      5 |           +4 |    1 |

*Od ulepszenia 3:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Jeżeli cel ma 4+ (suma [Oparzenie] i [Krwawienie]), Moc Końcowa +1  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Przy Trafieniu] Nakłada 1 [Spętanie] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Jeżeli cel ma 4+ (suma [Oparzenie] i [Krwawienie]), Moc Końcowa +1  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans / 2) (maks. 3, zaokrąglone w dół)  
[Przy Użyciu] Ten slot zyskuje 5 [Wartość Prowokacji] w następnej turze  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 1  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Przy Trafieniu] Nakłada 1 [Spętanie] i 1 [Paraliż] w następnej turze (1 raz na turę)

#### Umiejętność 6 (×0): Doraźna egzekucja [Lævateinn]

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      5 |           +5 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +3 |      5 |           +5 |    1 |

*Od ulepszenia 3:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Krwawienie] celu) (maks. 3)  
Zadaje +1% obrażeń za każde 1 (suma [Oparzenie] i [Krwawienie] celu) (maks. 20%)  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans) (maks. 6)  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], Moc Monet +1  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
[Koniec Ataku] Zużywa cały [Środkowy - Uraza]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 2  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Przy Trafieniu] Zadaje obrażenia Przebijające równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)  
Moneta 5: [Przy Trafieniu] Zadaje obrażenia Uderzenia równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)

*Od ulepszenia 4:* [Lævateinn] Umiejętność wyłącznie dla tego stanu  
Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Krwawienie] celu) (maks. 3)  
Zadaje +1% obrażeń za każde 1 (suma [Oparzenie] i [Krwawienie] celu) (maks. 40%)  
[Przy Użyciu] Zwiększa Poziom Ataku tej Umiejętności o (najwyższy Rezonans) (maks. 6)  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], Moc Monet +1  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], przy trafieniu monetą nakłada 1 Mocy [Krwawienie]  
[Przed Atakiem] Zyskuje [Oparzenie] równy liczbie monet tej Umiejętności  
[Koniec Ataku] Traci 5 Poczytalności  
[Koniec Ataku] Zużywa cały [Środkowy - Uraza]  
[Koniec Ataku] Jeżeli ta Umiejętność została uruchomiona jako Kontra, zyskuje 1 [Wzrost Obrażeń Uderzenia] w następnej turze (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Oparzenie] o 2  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 3: [Przy Trafieniu] Zadaje obrażenia Sieczne równe ((suma [Oparzenie] i [Krwawienie] celu) x 2)% końcowych obrażeń tej monety (maks. 50%)  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada +2 Licznik [Krwawienie]  
Moneta 4: [Przy Trafieniu] Zadaje obrażenia Sieczne równe ((suma [Oparzenie] i [Krwawienie] celu) x 2)% końcowych obrażeń tej monety (maks. 50%)  
Moneta 5: [Moneta Niezniszczalna]  
Moneta 5: [Przy Trafieniu] Zadaje obrażenia Przebijające równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)  
Moneta 5: [Przy Trafieniu] Zadaje obrażenia Uderzenia równe (suma [Oparzenie] i [Krwawienie] celu)% końcowych obrażeń tej monety (maks. 25%)

#### Umiejętność 7 (×0): Pora rozpakować!

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 1:* Zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
[Koniec Ataku] Zdejmuje następną pieczęć z miecza  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Podnosi Próg Przełamania o 10  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Wrażliwość na Zazdrość] w następnej turze

*Od ulepszenia 3:* Zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności  
[Przy Użyciu] Jeżeli ma [Środkowy - Tatuaż urazy [Wielka Siostra]], przy trafieniu monetą zadaje obrażenia Sieczne równe 25% końcowych obrażeń każdej monety  
[Koniec Ataku] Zdejmuje następną pieczęć z miecza  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Podnosi Próg Przełamania o 10  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Nakłada 2 [Wrażliwość na Zazdrość] w następnej turze

#### Umiejętność 8 (×0): Grzeczna córcia. Nie zapomnę ci poświęcenia dla rodziny.

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |         16 |         +2 |      1 |           +4 |    2 |

[Lævateinn] Umiejętność wyłącznie dla tego stanu  
[Niestarciowy]  
[Stały Cel]  
Zewnętrzne efekty nie mogą ponownie użyć tej Umiejętności i nie uruchamia ona Umiejętności obrony  
Moc Końcowa +1 za każde 4 (suma [Oparzenie] i [Krwawienie] głównego celu) (maks. 3)  
[Przy Użyciu] Moc Końcowa +1 i zadaje +10% obrażeń za każde 1 stosu [Środkowy - Tatuaż urazy [Wielka Siostra]] (maks. 3, maks. 100%)  
[Przy Użyciu] Jeżeli wśród celów ataku jest Dom Pająków: Uczennica ze Środkowego Palca Ishmael, zadaje +100% obrażeń  
[Koniec Ataku] Zużywa cały [Środkowy - Uraza] i zyskuje 5 [Środkowy - Uraza]  
[Koniec Ataku] Jeżeli celujący sojusznik ginie, zyskuje 10 [Środkowy - Uraza]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: Jeżeli odporność Uderzenia celu jest poniżej „Normalnej” (1.0), traktuje ją jako „Normalną” (1.0)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Oparzenie] i zwiększa Licznik [Oparzenie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie] i zwiększa Licznik [Krwawienie] o 2  
Moneta 1: [Przy Trafieniu] Zadaje obrażenia Uderzenia równe 100% końcowych obrażeń tej monety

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

*Od ulepszenia 1:* [Początek Walki] Zyskuje Tarczę równą 15% brakującego HP (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Obniża Próg Przełamania o 5

*Od ulepszenia 4:* [Początek Walki] Przy sumie Pełnych Rezonansów Zazdrości 6 lub wyższej stosuje „Pieczątkę Zemsty” albo „Całkowitą Zagładę” jako Kontrę (uruchamia od lewego slotu panelu; maks. 2 razy na turę)  
[Początek Walki] Zyskuje Tarczę równą 30% brakującego HP (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Obniża Próg Przełamania o 10

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 1*

Ta Tożsamość traktowana jest jako „Tożsamość nakładająca [Oparzenie] i [Krwawienie]”  
Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], Umiejętności nakładające [Krwawienie] traktowane są przez ten efekt jako Umiejętności nakładające [Oparzenie] i [Krwawienie]

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 1*

Przy pierwszym wejściu na scenę zyskuje [Pieczętowany Miecz]  
  
Przy HP poniżej 80% na koniec Umiejętności stosuje „Pora rozpakować!” jako atak nieoparty, zamieniając [Pieczętowany Miecz] w [Zdjęta Pierwsza Pieczęć]

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 1*

Jeżeli Dom Pająków: Uczeń ze Środkowego Palca Ishmael jest na polu bitwy wraz z tą jednostką, uruchamia poniższe efekty:  
- Przy wygranej w starciu zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; jeżeli była to pierwsza użyta Umiejętność w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet)  
  
【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】  
- Przy wygranej starcia przez Ishmael zyskuje on 1 [Dostałam Pochwałę!] (1 raz na turę; jeżeli była to pierwsza Umiejętność Ishmael w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością Ishmael zyskuje 1 [Dostałam Pochwałę!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet; jeżeli Umiejętność 3 była użyta jako Kontra, zyskuje dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 1*

Jeżeli ginie na początku sceny albo podczas spotkania, Ostrze Domu Pająków Ryōshū zyskuje poniższe efekty:  
- Zyskuje 1 [Splot]  
- Otrzymuje -20% obrażeń  
- Przy trafieniu zyskuje 1 [Wzrost Poziomu Ataku] (2 razy na turę)

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 2*

Ta Tożsamość traktowana jest jako „Tożsamość nakładająca [Oparzenie] i [Krwawienie]”  
Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], Umiejętności nakładające [Krwawienie] traktowane są przez ten efekt jako Umiejętności nakładające [Oparzenie] i [Krwawienie]

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 2*

Przy pierwszym wejściu na scenę zyskuje [Pieczętowany Miecz]  
  
Przy HP poniżej 80% na koniec Umiejętności stosuje „Pora rozpakować!” jako atak nieoparty, zamieniając [Pieczętowany Miecz] w [Zdjęta Pierwsza Pieczęć]

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 2*

Jeżeli Dom Pająków: Uczeń ze Środkowego Palca Ishmael jest na polu bitwy wraz z tą jednostką, uruchamia poniższe efekty:  
- Przy wygranej w starciu zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; jeżeli była to pierwsza użyta Umiejętność w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet)  
  
【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】  
- Przy wygranej starcia przez Ishmael zyskuje on 1 [Dostałam Pochwałę!] (1 raz na turę; jeżeli była to pierwsza Umiejętność Ishmael w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością Ishmael zyskuje 1 [Dostałam Pochwałę!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet; jeżeli Umiejętność 3 była użyta jako Kontra, zyskuje dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 2*

Jeżeli ginie na początku sceny albo podczas spotkania, Ostrze Domu Pająków Ryōshū zyskuje poniższe efekty:  
- Zyskuje 1 [Splot]  
- Otrzymuje -20% obrażeń  
- Przy trafieniu zyskuje 1 [Wzrost Poziomu Ataku] (2 razy na turę)

#### Pasywka bojowa: Księga zemsty - klauzula specjalna Domu Pająków

*od ulepszenia 2; posiadane 3× Zazdrość*

Na koniec tury:  
- Nakłada [Cel Odwetu] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami sojusznikowi  
- Nakłada [Rejestr Odwetu [Dom Pająków]] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami tej jednostce  
  
Na początku walki zyskuje 1 [Środkowy - Uraza] za każde 1 Rezonansu Zazdrości (maks. 7)  
  
Podczas fazy walki, po spełnieniu poniższych warunków, zyskuje 2 [Środkowy - Uraza]  
- Gdy zostanie trafiona Umiejętnością innej jednostki (2 razy na turę)  
- Gdy Dom Pająków: Uczeń ze Środkowego Palca Ishmael zostanie trafiony Umiejętnością innej jednostki (1 raz na turę)  
  
Podczas fazy walki, po spełnieniu poniższych warunków, zyskuje 1 [Środkowy - Uraza] (ta jednostka i trafienia Domu Pająków: Uczeń ze Środkowego Palca Ishmael nie liczą się do żadnego z poniższych warunków)  
- Gdy sojusznik Środkowego zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)  
- Gdy sojusznik Domu Pająków zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)  
  
Zyskując [Środkowy - Uraza], jeżeli cel ma [Cel Odwetu], zyskuje dodatkowo 1 stos  
  
Zyskuje 1 [Środkowy - Tatuaż urazy [Wielka Siostra]] za każde zużycie 5 [Środkowy - Uraza]  
  
【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】  
Gdy Dom Pająków: Piastun ze Środkowego Palca Outis zostanie trafiona Umiejętnością innej jednostki, Ishmael zyskuje 2 [Środkowy - Uraza] (1 raz na turę)

#### Pasywka bojowa: Woń krwi i ognia

*od ulepszenia 3*

Ta Tożsamość traktowana jest jako „Tożsamość nakładająca [Oparzenie] i [Krwawienie]”  
Jeżeli jej miecz jest w stanie [Zdjęta Pierwsza Pieczęć] lub [Zdjęta Druga Pieczęć], Umiejętności nakładające [Krwawienie] traktowane są przez ten efekt jako Umiejętności nakładające [Oparzenie] i [Krwawienie]

#### Pasywka bojowa: Zapieczętowany miecz [Lævateinn]

*od ulepszenia 3*

Przy pierwszym wejściu na scenę zyskuje [Pieczętowany Miecz]  
  
Po zdjęciu każdej pieczęci z miecza zyskuje [Gorączka Zabawy] według etapu odpięczętowania  
- [Pieczętowany Miecz]: zyskuje 1 stos [Gorączka Zabawy]  
- [Zdjęta Pierwsza Pieczęć]: zyskuje 2 stosy [Gorączka Zabawy]  
- [Zdjęta Druga Pieczęć]: zyskuje 2 stosy [Gorączka Zabawy]  
  
Po spełnieniu poniższych warunków traci 1 stos [Gorączka Zabawy] (1 raz na turę)  
- Przy użyciu Umiejętności „Pieczątka Zemsty” (łącznie z uruchomieniem przez Kontrę)  
- Przy sumie Pełnych Rezonansów Zazdrości 6 lub wyższej traci 1 stos na koniec tury  
  
Przy 0 stosów [Gorączka Zabawy] stosuje „Pora rozpakować!” jako atak nieoparty na koniec Umiejętności  
- Na koniec tury, przy 0 stosów [Gorączka Zabawy], jeżeli nie użyła „Pora rozpakować!” w tej turze, stosuje tę Umiejętność na początku walki następnej tury  
- Gdy miecz ma stan [Pieczętowany Miecz], przy HP poniżej 80% stosuje tę Umiejętność niezależnie od stosów [Gorączka Zabawy]  
  
Przy HP 50% lub niższym zyskuje 3 [Zwariowana Wytrwałość] (1 raz na spotkanie)  
  
Przy pierwszym Przełamaniu w tym spotkaniu dochodzi z Przełamania na koniec tury i zyskuje 15 [Środkowy - Uraza] (z wyłączeniem wymuszonego Przełamania)  
  
Na początku tury, przy 15 [Środkowy - Uraza], zamienia jedną podstawową Umiejętność na panelu na „Pieczątkę Zemsty” albo „Całkowitą Zagładę” (3 razy na spotkanie)  
- Dotyczy wyłącznie dolnej Umiejętności lewego slotu na panelu  
- Nie uruchamia się, jeżeli w danym slocie znajduje się już któraś z tych Umiejętności

#### Pasywka bojowa: Wychowanie dzieci

*od ulepszenia 3*

Jeżeli Dom Pająków: Uczeń ze Środkowego Palca Ishmael jest na polu bitwy wraz z tą jednostką, uruchamia poniższe efekty:  
- Przy wygranej w starciu zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; jeżeli była to pierwsza użyta Umiejętność w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością zyskuje 1 [Dobrze się Przyjrzyj, Córeczko!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet)  
  
【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】  
- Przy wygranej starcia przez Ishmael zyskuje on 1 [Dostałam Pochwałę!] (1 raz na turę; jeżeli była to pierwsza Umiejętność Ishmael w tej turze, zyskuje dodatkowo 1)  
- Przy trafieniu Umiejętnością Ishmael zyskuje 1 [Dostałam Pochwałę!] (1 raz na turę; nie zyskuje przy użyciu popękanych monet; jeżeli Umiejętność 3 była użyta jako Kontra, zyskuje dodatkowo 1)

#### Pasywka bojowa: Ponowne spotkanie - Środkowy Palec

*od ulepszenia 3*

Jeżeli ginie na początku sceny albo podczas spotkania, Ostrze Domu Pająków Ryōshū zyskuje poniższe efekty:  
- Zyskuje 1 [Splot]  
- Otrzymuje -20% obrażeń  
- Przy trafieniu zyskuje 1 [Wzrost Poziomu Ataku] (2 razy na turę)

#### Pasywka bojowa: Córcia… dzięki.

*od ulepszenia 3*

W stanie [Lævateinn], gdy sojusznik z HP poniżej 20% przegrywa starcie z wrogiem, stosuje „Dobra Dziewczynka. Twoja Ofiara dla Rodziny Nie Zostanie Zapomniana.” celującego w tego wroga jako główny cel i tego sojusznika jako cel dodatkowy (1 raz na spotkanie)  
- Dom Pająków: Uczeń ze Środkowego Palca Ishmael zamiast tego traktuje warunek HP jako 30%  
  
Jeżeli ta Umiejętność pokonuje sojusznika Środkowego, zyskuje 1 [Wzrost Obrażeń Zazdrości] w następnej turze  
- Jeżeli pokonuje Dom Pająków: Uczeń ze Środkowego Palca Ishmael, zamiast tego zyskuje [Zemsta Rodziny] w następnej turze

#### Pasywka bojowa: Księga zemsty - klauzula specjalna Domu Pająków

*od ulepszenia 3; posiadane 3× Zazdrość*

Na koniec tury:  
- Nakłada [Cel Odwetu] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami sojusznikowi  
- Nakłada [Rejestr Odwetu [Dom Pająków]] na jednostkę, która zadała najwięcej obrażeń Umiejętnościami tej jednostce  
  
Na początku walki zyskuje 1 [Środkowy - Uraza] za każde 1 Rezonansu Zazdrości (maks. 7)  
  
Podczas fazy walki, po spełnieniu poniższych warunków, zyskuje 2 [Środkowy - Uraza]  
- Gdy zostanie trafiona Umiejętnością innej jednostki (2 razy na turę)  
- Gdy Dom Pająków: Uczeń ze Środkowego Palca Ishmael zostanie trafiony Umiejętnością innej jednostki (1 raz na turę)  
  
Podczas fazy walki, po spełnieniu poniższych warunków, zyskuje 1 [Środkowy - Uraza] (ta jednostka i trafienia Domu Pająków: Uczeń ze Środkowego Palca Ishmael nie liczą się do żadnego z poniższych warunków)  
- Gdy sojusznik Środkowego zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)  
- Gdy sojusznik Domu Pająków zostanie trafiony Umiejętnością innej jednostki (1 raz na turę na Tożsamość)  
  
Zyskując [Środkowy - Uraza], jeżeli cel ma [Cel Odwetu], zyskuje dodatkowo 1 stos  
  
Zyskuje 1 [Środkowy - Tatuaż urazy [Wielka Siostra]] za każde zużycie 5 [Środkowy - Uraza]  
  
【Efekt działa wyłącznie na Dom Pająków: Uczeń ze Środkowego Palca Ishmael】  
Gdy Dom Pająków: Piastun ze Środkowego Palca Outis zostanie trafiona Umiejętnością innej jednostki, Ishmael zyskuje 2 [Środkowy - Uraza] (1 raz na turę)

#### Pasywka wsparcia: Kto ruszył rodzinę?

*od ulepszenia 3; rezonans 4× Zazdrość*

Na początku walki nakłada 1 [Wzrost Obrażeń] i 1 [Ochrona] na sojuszników wyposażonych w Umiejętności Kontry (maks. 2 razy na spotkanie, z wyłączeniem Kontr możliwych w starciu)  
- Jeżeli ten sojusznik należy do Środkowego, zamiast tego nakłada 2 [Wzrost Obrażeń Zazdrości] i 2 [Ochrona]

#### Kwestie

- **Pozyskanie Tożsamości:** Kiddo, remember what Mama told you? You ever find anything you don't like, you can talk to me about it!
- **Poranne powitanie:** You free today, Princess? Wha? Watching Fixer clips...? Well, can't you tape 'em and watch 'em later? Hm... We'll be playing "Kriegsspiel" today. Can you set the board up with miniatures and maps for Mama, so we can get to it as soon as I return from executing Vengeance? Bwahahaha! That's my girl! Never says no to her Mama.
- **Popołudniowe powitanie:** Frankly, I was dreading having to bother myself with homework after so long... But working on them with my princess isn't so bad. Should be able to wrap that up in a minute.  Hm... Got the Fixer mag and comic books Kiddo asked for, and some healthy fruits for my precious buddy—that should help chase the sickies away. Heh, I can already see her bouncing with joy.
- **Wieczorne powitanie:** ... Mama's still watching. Ah, you wanna watch a live Fixer broadcast? Hm. Sure thing, as soon as Mama's done with this one, you can watch whatever you want. It only runs for an extra hour, that good with you?
- **Rozmowa 1:** Devious and craven? Guess she never once mentioned me, huh? Did you really expect the Middle to fight you one-on-one like the Cinq or something? Bwahahaha! Sucks to be you, 'cuz I'm all for these chaotic, all-out brawls!
- **Rozmowa 2:** That one's a Ferrum Scrapus minifig. The legs have their own unique design, but yes, it still counts as part of the Iron Host series. ... Kiddo. We've been over this. Ferrum Meteoris may *look* like other Iron Host figs, and sure, people lump them in all the time, but they are absolutely, categorically *not* part of the series. *sigh* Put that one on the opposite shelf.
- **Rozmowa 3:** The South? Aren't they practically choking on Vengeances too tricky to deal with? Some of them even seem weighty enough to be classified as Labors. ... That *incident* must've left that part of the family without anyone capable enough to undertake the Pilgrimage of Loyalty... Hah. A sorry state of affairs, but what can I do? Time for the Great Sister to personally step up for the family.
- **Rozmowa po synchronizacji 1:** Hmm... they have no physical evidence, nor did I make any contradictions in my testimony. And yet... they continue to suspect me? Hah. What's a couple of pointed fingers when this sword of legends... is resting all snug and sweet in my hands?
- **Rozmowa po synchronizacji 2:** A little sacrifice ain't a thing if it's for your own family. I've been standing by the family with my whole damn heart—my Brothers and Sisters, and even my little girl, shouldn't mind a bit of sacrifice when their turn comes, right? I mean... what is loyalty, if not that?
- **Bezczynność:** One, two, three... Tsk. They must be mad to send this chump change to line my pockets. Don't they know I'm still their Great Sister? Should've packed it fat with at *least* ten fresh, crisp bills.
- **Synchronizacja:** ... Good girl!
- **Wybór do składu:** Let's see... According to the Special Clause on the House of Spiders...
- **Wejście na etap:** Goes without reading—of course it's complete and total extermination!
- **Wybór w walce:** That unsettling noise... Got a bad feeling about this. Don't let your guard down.
- **Rozpoczęcie ataku:** Welcome to the kill zone!
- **Przełamanie wroga:** Alright, out of phases, or do you have more surprises up your sleeve?
- **Przełamanie:** Haha! It's been so long. I'm actually kinda winded!
- **Pokonanie wroga:** Game over!
- **Własna śmierć:** ... Won't let you... take my sword. Not ever...
- **Udana próba:** Heh. Why work with your brains when you've got the brawn?
- **Nieudana próba:** This setback ain't a big deal in the City.
- **Zwycięstwo:** This is quickly spiraling down to a lackluster endgame. I wouldn't have bothered humoring you had I known your strategem was this pathetic. Let's wrap this up. It's getting boring.
- **Zwycięstwo EX CLEAR:** Hahahaha! Having a good time, Kiddo? Mama's the best, huh?
- **Porażka:** That's one cheap shot of a gimmick! Tsk. Got my hands full right now, so I'll make a note in the Book and come back to it. Don't think you've gotten away with this.

### 000 Szef Biura Klin — Outis

| Parametr                  | Wartość bazowa                                                        |
| ------------------------- | --------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                   |
| Sezon                     | wydarzenie 9110                                                       |
| HP                        | 85 (+3,1 za poziom)                                                   |
| Szybkość (ulepszenia 1–4) | 3–7 / 3–8 / 4–8 / 4–8                                                 |
| Poziom obrony             | poziom +3                                                             |
| Odporności                | Cięcie ×1 (Zwykła), Przebicie ×0,5 (Odporna), Uderzenie ×2 (Zabójcza) |
| Progi Przełamania (HP)    | 55%                                                                   |
| Grzech wyróżniony         | Żądza                                                                 |
| Tagi                      | Fikserzy, Biuro Klin                                                  |
| Słowa kluczowe            | Drżenie, Oddech                                                       |
| Data aktualizacji         | 20261112                                                              |

#### Umiejętność 1 (×3): Błyskawiczne pchnięcia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          2 |         +2 |      3 |           +2 |    1 |
|          3 | Żądza  | Przebicie |          2 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Drżenie] o 1

*Od ulepszenia 2:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Drżenie] o 1

*Od ulepszenia 4:* [Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Przy 3 stosach [Biuro Klin] Moc Końcowa +1  
[Przy Użyciu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Drżenie] o 1

#### Umiejętność 2 (×2): Iskrząca włócznia

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Początek Walki] Nakłada 1 [Wzrost Obrażeń Przebicia] na wszystkie Tożsamości sojuszników z Biura Klin, włącznie z tą jednostką (1 raz na turę)  
[Przy Użyciu] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją  
[Przy Użyciu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie] i zwiększa Licznik [Drżenie] o 1  
Moneta 2: [Trafienie Krytyczne] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 2:* [Początek Walki] Nakłada 1 [Wzrost Obrażeń Przebicia] na wszystkie Tożsamości sojuszników z Biura Klin, włącznie z tą jednostką (1 raz na turę)  
[Przy Użyciu] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją  
[Przy Użyciu] Przy 6+ (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) Moc Monet +1  
[Przy Użyciu] Moc Końcowa +1 za każde 1 stosu [Biuro Klin] (maks. 3)  
[Przy Użyciu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie] i zwiększa Licznik [Drżenie] o 1  
Moneta 2: [Trafienie Krytyczne] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

*Od ulepszenia 4:* [Początek Walki] Nakłada 1 [Wzrost Obrażeń Przebicia] na wszystkie Tożsamości sojuszników z Biura Klin, włącznie z tą jednostką (1 raz na turę)  
[Przy Użyciu] Jeżeli pozostała Umiejętność w tym slocie to „Błyskawiczne pchnięcia”, odrzuca ją  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 1 stosu [Biuro Klin] (maks. 3)  
[Przy Użyciu] Zyskuje +3 Licznika [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 3 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie] i zwiększa Licznik [Drżenie] o 1  
Moneta 2: [Trafienie Krytyczne] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Umiejętność 3 (×1): Wbicie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |        +10 |      1 |           +4 |    1 |
|          4 | Pycha  | Przebicie |         10 |        +12 |      1 |           +4 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Przy Użyciu] Zyskuje +3 Licznika [Oddech]  
  
[Więź]: Biuro Jutrzenka Szef Gregor  
- [Przy Użyciu] Zyskuje 1 [Braterstwo Świtu] (1 raz na Umiejętność)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], ta moneta zadaje +50% obrażeń  
Moneta 1: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], wywołuje [Konwersja Amplitudy] do [Drżenie - Rozpad]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 100% końcowych obrażeń tej monety  
Moneta 1: [Więź]: Biuro Jutrzenka Szef Gregor  
- Zadaje +30% obrażeń  
- [Przy Trafieniu] Zwiększa Licznik [Drżenie] o 2

*Od ulepszenia 4:* [Przy Użyciu] Zadaje +(Moc [Drżenie] celu x Licznik [Drżenie] celu)% obrażeń (maks. 100%)  
[Przy Użyciu] Zadaje +(Moc [Oddech] własna x Licznik [Oddech])% obrażeń krytycznych (maks. 100%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 (suma Mocy [Oddech] własnej i Mocy [Drżenie] celu) (maks. 5)  
[Przy Użyciu] Przy 3 stosach [Biuro Klin] Moc Starcia +6  
[Przy Użyciu] Zyskuje 2 [Oddech]  
[Przy Użyciu] Zyskuje +3 Licznika [Oddech]  
  
[Więź]: Biuro Jutrzenka Szef Gregor  
- [Przy Użyciu] Zyskuje 1 [Braterstwo Świtu] (1 raz na Umiejętność)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: Jeżeli cel jest w stanie [Konwersja Amplitudy] lub [Splątanie Amplitudy], ta moneta zadaje +50% obrażeń  
Moneta 1: [Przy Trafieniu] Jeżeli cel nie jest w stanie [Konwersja Amplitudy], wywołuje [Konwersja Amplitudy] do [Drżenie - Rozpad]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Wrażliwość na Przebicie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 1: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 100% końcowych obrażeń tej monety  
Moneta 1: [Więź]: Biuro Jutrzenka Szef Gregor  
- Zadaje +30% obrażeń  
- [Przy Trafieniu] Zwiększa Licznik [Drżenie] o 2

#### Umiejętność 4 (×0): Szyk klina

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          5 |         +3 |      3 |           +5 |    1 |

[Niestarciowy]  
[Przy Użyciu] Przy Mocy [Oddech] 8 lub wyższej Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma Moc [Drżenie] 8 lub wyższą, Moc Końcowa +1  
[Przy Użyciu] Zyskuje +3 Licznika [Oddech]  
[Koniec Ataku]  
- Zużywa 25 własnych [Przewaga]  
- Nakłada 1 [Wzrost Mocy Przebicia] w następnej turze na sojuszników z Biura Klin poza tą jednostką  
- Zyskuje 1 [Braterstwo Świtu]  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 1: [Więź]: Biuro Klin Fikser Don Quixote  
- Zadaje +30% obrażeń  
- Przy trafieniu ostatnią monetą wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Więź]: Biuro Klin Fikser Sinclair  
- Zadaje +30% obrażeń  
- Przy trafieniu ostatnią monetą wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1

#### Umiejętność 5 (×0): …Wszystkie jednostki, gotowość do zderzenia.

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |         +4 |      3 |           +6 |    1 |

[Przy Użyciu] Moc Monet +1 za każde 8 Mocy [Oddech] (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 8 Mocy [Drżenie] celu (maks. 2)  
[Przy Użyciu]  
- Zyskuje +3 Licznika [Oddech]  
- Zyskuje Waga ataku równy liczbie działających sojuszników z Biura Klin poza tą jednostką (maks. 2)  
[Przy Użyciu] Zadaje +60% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
[Koniec Ataku]  
- Zużywa wszystkie własne [Braterstwo Świtu]  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Uruchamia [Splątanie Amplitudy] w [Drżenie - Rozpad]  
Moneta 1: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 15% końcowych obrażeń tej monety  
Moneta 1: [Więź]: Biuro Jutrzenka Fikser Faust  
- Zadaje +20% obrażeń  
- [Przy Trafieniu] Nakłada 3 [Oparzenie]  
- [Przy Trafieniu] Uruchamia [Konwersja Amplitudy] w [Drżenie - Żar]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 15% końcowych obrażeń tej monety  
Moneta 2: [Więź]: Biuro Klin Fikser Don Quixote  
- Zadaje +20% obrażeń krytycznych  
- [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Więź]: Biuro Klin Fikser Sinclair  
- Zadaje +20% obrażeń krytycznych  
- [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 15% końcowych obrażeń tej monety  
Moneta 3: [Więź]: Biuro Jutrzenka Szef Gregor  
- Zadaje +20% obrażeń  
- [Przy Trafieniu] Nakłada 2 [Oparzenie]  
- [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
- [Przy Trafieniu] Uruchamia [Oparzenie] celu. Cel traci 1 Licznika [Oparzenie]

#### Umiejętność 6 (×0): Klin nadciągający za świtem

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          8 |         +4 |      3 |           +6 |    1 |

[Przy Użyciu] Moc Monet +1 za każde 8 Mocy [Oddech] (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 8 Mocy [Drżenie] celu (maks. 2)  
[Przy Użyciu]  
- Zyskuje +3 Licznika [Oddech]  
- Zyskuje Waga ataku równy liczbie działających sojuszników z Biura Klin poza tą jednostką (maks. 2)  
[Przy Użyciu] Zadaje +60% obrażeń za każdy nadmiarowy Waga ataku ponad liczbę rzeczywistych celów (w walkach skupionych Party)  
[Wygrane Starcie] Uruchamia [Splątanie Amplitudy] w [Drżenie - Rozpad]  
[Koniec Ataku]  
- Zużywa wszystkie własne [Braterstwo Świtu]  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 20% końcowych obrażeń tej monety  
Moneta 1: [Więź]: Biuro Jutrzenka Fikser Faust  
- Zadaje +20% obrażeń  
- [Przy Trafieniu] Nakłada 3 [Oparzenie]  
- [Przy Trafieniu] Uruchamia [Konwersja Amplitudy] w [Drżenie - Żar]  
Moneta 1: [Więź]: Biuro Jutrzenka Szef Gregor  
- Zadaje +20% obrażeń  
- [Przy Trafieniu] Nakłada 2 [Oparzenie]  
- [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
- [Przy Trafieniu] Uruchamia [Oparzenie] celu. Cel traci 1 Licznika [Oparzenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 20% końcowych obrażeń tej monety  
Moneta 2: [Więź]: Biuro Klin Fikser Don Quixote  
- Zadaje +20% obrażeń krytycznych  
- [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 2: [Więź]: Biuro Klin Fikser Sinclair  
- Zadaje +20% obrażeń krytycznych  
- [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: Zadaje +100% obrażeń przy trafieniu krytycznym  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Drżenie]  
Moneta 3: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 3: [Przy Trafieniu] Zadaje obrażenia Przebijające równe 20% końcowych obrażeń tej monety

#### Obrona: Złapanie oddechu

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pycha   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Początek Walki] Zyskuje 1 [Obrona Wsparcia] (2 razy na turę)  
[Udany Unik]  
- Zyskuje 2 [Oddech] (3 razy na turę)  
- Zyskuje 2 [Pośpiech] w następnej turze (1 raz na turę)

*Od ulepszenia 4:* [Początek Walki] Zyskuje 1 [Obrona Wsparcia] (2 razy na turę)  
[Przy Użyciu] Moc Monet +1 za każde 3 Mocy [Oddech] (maks. 2)  
[Udany Unik]  
- Zyskuje 2 [Oddech] (3 razy na turę)  
- Zyskuje 2 [Pośpiech] w następnej turze (1 raz na turę)

#### Obrona: Odsuń się.

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | obrona: kontra |          5 |         +4 |      2 |           +3 |    1 |

[Kontra Starciowa]  
Umiejętność wyłącznie dla stanu [Obrona Wsparcia]  
[Przy Użyciu] Moc Starcia +1 za każde 20% brakującego HP (maks. 4)  
[Przy Użyciu]  
- Odzyskuje 5 Poczytalności ona i Sojusznik, na którym użyto [Obrona Wsparcia]  
- Zyskuje Tarczę równą 15% HP (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Drżenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]

#### Pasywka bojowa: Niezłomność

*od ulepszenia 1*

W tym spotkaniu, gdy otrzymuje obrażenia sprowadzające HP do 0, uruchamia poniższe efekty (1 raz na spotkanie)  
- Nie otrzymuje tych obrażeń, a jej HP nie może spaść poniżej 1 przez turę  
- Na koniec tury odzyskuje 50% Maks. HP  
- Otrzymuje -20% obrażeń przez resztę tego spotkania

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 1*

Na początku tury, jeżeli na polu bitwy jest 2+ Tożsamości sojuszników z Biura Klin (włącznie z tą jednostką), nakłada stosy [Biuro Klin] na wszystkie Tożsamości sojuszników z Biura Klin równy ich liczbie na polu

#### Pasywka bojowa: Niezłomność

*od ulepszenia 2*

W tym spotkaniu, gdy otrzymuje obrażenia sprowadzające HP do 0, uruchamia poniższe efekty (1 raz na spotkanie)  
- Nie otrzymuje tych obrażeń, a jej HP nie może spaść poniżej 1 przez turę  
- Na koniec tury odzyskuje 50% Maks. HP  
- Otrzymuje -20% obrażeń przez resztę tego spotkania

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 2*

Na początku tury, jeżeli na polu bitwy jest 2+ Tożsamości sojuszników z Biura Klin (włącznie z tą jednostką), nakłada stosy [Biuro Klin] na wszystkie Tożsamości sojuszników z Biura Klin równy ich liczbie na polu

#### Pasywka bojowa: Włócznictwo stylu Klina

*od ulepszenia 2; rezonans 3× Pycha*

Zwiększa Podniesienie Progu Przełamania przez [Wybuch Drżenia] wywoływane jej Umiejętnościami o +10%  
Na początku walki zyskuje 1 [Wzrost Mocy Przebicia] i 1 [Wzrost Obrażeń Przebicia]

#### Pasywka bojowa: Niezłomność

*od ulepszenia 3*

W tym spotkaniu, gdy otrzymuje obrażenia sprowadzające HP do 0, uruchamia poniższe efekty (1 raz na spotkanie)  
- Nie otrzymuje tych obrażeń, a jej HP nie może spaść poniżej 1 przez turę  
- Na koniec tury odzyskuje 50% Maks. HP  
- Otrzymuje -20% obrażeń przez resztę tego spotkania

#### Pasywka bojowa: Biuro Klin

*od ulepszenia 3*

Na początku tury, jeżeli na polu bitwy jest 2+ Tożsamości sojuszników z Biura Klin (włącznie z tą jednostką), nakłada stosy [Biuro Klin] na wszystkie Tożsamości sojuszników z Biura Klin równy ich liczbie na polu

#### Pasywka bojowa: Wsparcie Klina

*od ulepszenia 3*

Przy użyciu Umiejętności przez Sojuszników Tożsamości (włącznie z tą jednostką) zyskuje 1 [Przewaga] (1 raz na turę na Tożsamość)  
Przy wygranej starcia przez sojuszników z Biura Klin albo Biura Jutrzenka zyskuje 2 [Przewaga] (1 raz na turę na Tożsamość)  
  
Na koniec ataku, przy 25+ [Przewaga], stosuje „Szyk klina” (1 raz na turę)

#### Pasywka bojowa: Świt - Klin

*od ulepszenia 3*

Gdy sojusznik Tożsamości Biura Jutrzenka Szef Gregor używa Umiejętności „Brzask”, stosuje poniższe efekty:  
- [Więź]: Biuro Klin Szefowa Outis  
· [Przy Użyciu] Zadaje +30% obrażeń  
· [Przy Użyciu] Sojusznik Tożsamości Biura Klin Szefowa Outis zyskuje 1 [Braterstwo Świtu]  
  
Na początku tury zamienia jedną podstawową Umiejętność według stosów [Braterstwo Świtu]  
· Przy 4 [Braterstwo Świtu] zamienia tę Umiejętność w „…Wszystkie jednostki, gotowość do zderzenia.”  
· Przy 5 [Braterstwo Świtu] zamienia tę Umiejętność w „Klin w Ślad za Brzaskiem”  
(najpierw dolna Umiejętność lewego slotu na panelu. Jeżeli jednostka posiada już jedną z tych Umiejętności, nie duplikuje jej; zamiast tego zamienia ją w Umiejętność zgodną z warunkiem stosów [Braterstwo Świtu])

#### Pasywka bojowa: Włócznictwo stylu Klina

*od ulepszenia 3; rezonans 3× Pycha*

Zwiększa Podniesienie Progu Przełamania przez [Wybuch Drżenia] wywoływane jej Umiejętnościami o +10%  
Na początku walki zyskuje 1 [Wzrost Mocy Przebicia] i 1 [Wzrost Obrażeń Przebicia]

#### Pasywka wsparcia: Lanca przyspieszenia

*od ulepszenia 3; rezonans 4× Pycha*

Wszystkie Umiejętności Przebijające sojuszników zadają +5% obrażeń

#### Kwestie

- **Pozyskanie Tożsamości:** That old friend left me with quite the troublesome little fellow...
- **Poranne powitanie:** Just as he said... You certainly are masterful at making a fine cup of ssanghwa-cha. ... Now, if only you could prove useful in any other capacity.
- **Popołudniowe powitanie:** Life runs more smoothly when people lend one another a hand, does it not? It need not be some grand gesture. When you step out for lunch, bring something back for the colleague buried in work. Cooperation begins with learning to spare someone that much consideration.
- **Wieczorne powitanie:** Is it nightfall already...? Lately, I've been spending so much time clearing contracts in the gloom that the hour alone is enough to set my nerves on edge.
- **Rozmowa 1:** Don Quixote. Sinclair. If you have the time to waste gawking at that greenhorn, I'm sure you can spare some for your equipment. You know the drill—check that the power comes on, make sure nothing catches when you swing your arms... You both know by now that the smallest inattention can cost lives on the battlefield.
- **Rozmowa 2:** You want to storm the Library this instant and reclaim the books of your colleagues? I don't think so. It's a shame your judgment has yet to catch up to what promise you have in combat. Take a few deep breaths while the kids finish preparing. And remember this before we depart: as soon as I see your impatience starting to trip us up on the battlefield... you'll be the first one I stab dead.
- **Rozmowa 3:** The Associations, the Wings, the Fingers...  For all their reach, they proved to be clueless about what to make of the Distortions. Even the phenomenon's supposed connection to the Library has nothing behind it but guesswork... Hmm... The Distortion Detective—I should have questioned that suspicious individual while I had the chance.
- **Rozmowa po synchronizacji 1:** ... Don't flatter yourself—truly selfless people don't exist. Even self-sacrifice is ultimately a self-serving excuse. You seem utterly convinced that you're acting for the good of your Office... That foolish conviction will slowly eat away at your peers and lead them to damnation.
- **Rozmowa po synchronizacji 2:** That was the first time I had ever seen the Circus in person. Their lair was mysterious and terrifyingly bleak, enough to make my skin crawl. The performance that followed could have passed for a festival in hell, for lack of a better word—their movements followed no specific pattern, and every prediction fell apart. I was forced to run afresh the numbers of possible outcomes at every turn.
- **Bezczynność:** ... A welcome quiet spell, you say? Hah. A Fixer Office starved of work is nothing to be pleased about.
- **Synchronizacja:** Rather generous with your intel, aren't you? An unwise habit when facing a hunter of the City. There are no more possible scenarios left to calculate—just a swift, sure thrust to stab you through.
- **Wybór do składu:** Hey, kids. Preparations complete, I trust? Of course. Aye, 'tis all in order!
- **Wejście na etap:** We can't afford to bother with courtesy when our very lives are at risk.
- **Wybór w walce:** As discussed, we will communicate by hand signals. Keep your distance and your focus on the enemies.
- **Rozpoczęcie ataku:** Engage for collision!
- **Przełamanie wroga:** Still wet behind the ears.
- **Przełamanie:** Tsk. I used to be sharper.
- **Pokonanie wroga:** This is the price of your uncertain actions.
- **Własna śmierć:** ... Perhaps the years... have caught up with me, too...
- **Udana próba:** Stabbed right through the heart of it.
- **Nieudana próba:** Did thinking it through never occur to you?
- **Zwycięstwo:** They've slipped away already... The 8 o'clock Circus is more trouble than I accounted for. Couldn't put an end to the case, but we've sized up the job pretty well. Let's settle the outstanding business another day.
- **Zwycięstwo EX CLEAR:** It seems I haven't lost my edge after all—not one of them proved to be a proper match in the end. Heh... I may even have the better of that old friend of mine by now. Kids, wrap things up if you're done securing the books. We're heading back. You can scuffle all you like once we're back in the Office.
- **Porażka:** ... The escape apparatus worked... Hah, can't believe I've gotten this soft... Guess age finally caught up with us... my old friend... and I both.
