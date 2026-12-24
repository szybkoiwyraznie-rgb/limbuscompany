# Limbus Company — Rodion: Identity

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

> Grzesznica, po której jaskrawo widać przykre piętno urodzenia w Zaułkach.
> Lubi pieniądze, hazard i zakłady, dlatego wymaga baczniejszej uwagi Kierownika.
> Na polecenia ma zwyczaj odpowiadać nieudolnym mrugnięciem albo głupim żartem,
> dlatego czasem zalecamy okazać jej surowość przełożonego.
> Nieregularnie popada w przygnębienie; Kierownik nie może wtedy nic
> zrobić, najskuteczniej jest spokojnie przeczekać.

## Katalog Identity

| Rzadkość | Identity                                         | Sezon                                               | Grzech wyróżniony | Słowa kluczowe         |
| -------: | ------------------------------------------------ | --------------------------------------------------- | ----------------- | ---------------------- |
|        0 | Grzesznik LCB                                    | Standard                                            | Obżarstwo         | Krwawienie             |
|      000 | Wakashu Klanu Kurokumo                           | Standard                                            | Przygnębienie     | Krwawienie, Oddech     |
|       00 | Zastępca kierownika LCCB                         | Season 1: Orientation                               | Pycha             | —                      |
|       00 | Średni Młot N Corp.                              | Season 1: Orientation                               | Pycha             | Krwawienie             |
|      000 | Szef Warsztatu Różany Klucz                      | Season 2: Reminiscence                              | Pycha             | Drżenie, Ładunek       |
|       00 | Południowa Sekcja 5 Stowarzyszenia Zwei          | Standard                                            | Gniew             | Oddech                 |
|      000 | Południowa Sekcja 4 Stowarzyszenia Dieci         | Standard                                            | Gniew             | Zatonięcie             |
|      000 | Dyrektor Południowej Sekcji 4 Stowarzyszenia Liu | Standard                                            | Lenistwo          | Oparzenie              |
|       00 | Poborca 2. klasy T Corp.                         | Standard                                            | Zazdrość          | Drżenie                |
|      000 | Północna Sekcja 3 Stowarzyszenia Devyat'         | Standard                                            | Żądza             | Rozerwanie             |
|      000 | Księżniczka La Manchalandu                       | Season 5: Oblivion                                  | Pycha             | Krwawienie, Rozerwanie |
|      000 | Wataha Heishou - Gałąź Si                        | Season 6: Zàng Huā Yín                              | Pycha             | Rozerwanie, Oddech     |
|      000 | Lobotomy E.G.O:: Miecz Hartowany Łzami           | Walpurgisnacht - VI                                 | Przygnębienie     | Ładunek, Zatonięcie    |
|      000 | Zespół Reniferów 4. Stada R Corp.                | Standard                                            | Przygnębienie     | Ładunek, Zatonięcie    |
|      000 | Docent fowizmu Serdecznego Palca                 | Season 7: Kumo no ito · oti on akA [Splatanie Nici] | Obżarstwo         | Krwawienie, Zatonięcie |
|      000 | Dom Pająków: Ojciec Kciuka                       | Season 7: Kumo no ito · oti on akA                  | Lenistwo          | Oparzenie, Drżenie     |
|      000 | Haute Couture:: Pracownia przeróbek              | Season 8: Punctum                                   | Pycha             | Ładunek, Drżenie       |

## Profile

### 0 Grzesznik LCB — Rodion
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                          |
| Sezon                     | Standard                                                                   |
| HP                        | 78 (+2,69 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Rąbnięcie z góry

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          2 |         +7 |      1 |           +0 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +7 |      1 |           +0 |    1 |
|          4 | Obżarstwo | Cięcie |          4 |         +7 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2

#### Umiejętność 2 (×2): Seria cięć toporem

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +4 |      2 |           +0 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Krwawienie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 2

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu orłem] Nakłada: Krwawienie (licznik +1)

#### Umiejętność 3 (×1): Rozprawa

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          2 |         +2 |      4 |           +0 |    1 |
|          4 | Gniew  | Cięcie |          4 |         +2 |      4 |           +0 |    1 |

*Od ulepszenia 3:* Jeśli własna Poczytalność jest poniżej 0: moc umiejętności +1  
Moneta 4: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 6: obrażenia +20%

*Od ulepszenia 4:* Jeśli własna Poczytalność jest poniżej 0: moc umiejętności +1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 3: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 4: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 6: obrażenia +20%

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          7 |         +4 |      1 |           +0 |    1 |

#### Pasywka bojowa: Rozłupanie zła

*od ulepszenia 1; posiadane 5× Gniew*

Przy trafieniu atakiem 50% szans na nałożenie: Krwawienie 1

#### Pasywka wsparcia: Hazardzistka

*od ulepszenia 3; posiadane 5× Gniew*

Obrażenia monet z orłem 1 sojusznika z najwyższym aktualnym HP +20%

#### Kwestie

- **Pozyskanie Tożsamości:** Hej~ Jestem Rodia. Mam też dłuższe imię, ale brzmi tak oschle, więc mów mi po prostu Rodia~
- **Poranne powitanie:** Aaach~ Już wstałeś? Ja się jeszcze chwilkę zdrzemnę. Może ktoś mi zrobi śniadanko?
- **Popołudniowe powitanie:** Co jadłeś na obiad? Ja miałam ochotę na… mięsko, z którego aż kapie sok, ale Faust się nie zgodziła.
- **Wieczorne powitanie:** Nie możesz zasnąć? Zagramy partyjkę pokera? Jeden na jednego. Hi, hi.
- **Rozmowa 1:** Ludzie mówią, żeby trzymać się z dala od pieniędzy… Bzdura. Kto pieniądze ubóstwia, ten się stoczy, ale kto je kocha, tak jak ja, ten zawsze wygrywa.
- **Rozmowa 2:** Dante, nie sądzisz, że czasem można trochę przystopować? Każdy potrzebuje odpoczynku. …No to skocz i kup coś pysznego, co?
- **Rozmowa 3:** Najbardziej lubię… grać w karty i wgryzać się przy tym w wykwintne mięsko, aż ślinka cieknie. Wygrywam oczywiście ja, w co by się nie grało.
- **Rozmowa 4:** W moich stronach był straszny ziąb. W porównaniu z tym tu jest jak w cieplarni. Czasem aż za ciepło. A jak było u ciebie, Dante? Ach, no tak… Jak sobie przypomnisz, to koniecznie mi powiedz, dobra?
- **Rozmowa 5:** Czasem jak patrzę na ciebie, Dante, to się dziwię. Jak można tak żyć bez żadnej frajdy? Jeśli razem z głową straciłeś wszystko, co lubiłeś… to, no… trochę smutne…
- **Bezczynność:** Dante? Poszedłeś kupić coś pysznego? Liczę na ciebie, wiesz?
- **Wybór do składu:** Potrzebujesz mnie?
- **Wejście na etap:** Szybko kończymy i idziemy coś zjeść~
- **Wybór w walce:** Co? Stęskniłeś się?
- **Rozpoczęcie ataku:** Zaraz wracam~
- **Przełamanie wroga:** To wszystko?
- **Przełamanie:** Ngh…!
- **Pokonanie wroga:** Jest! Szykuj coś pysznego, Dante~
- **Śmierć sojusznika:** Ojej… Dante, masz pełne ręce roboty~
- **Udana próba:** Inni by sobie nie poradzili, co?
- **Nieudana próba:** Ech~ Przecież ostrzegałam.
- **Zwycięstwo:** Ot, drobiazg~ Ale wiesz, wolę nagrodę od pochwał… Kapujesz?
- **Zwycięstwo EX CLEAR:** Per~ fek~ cyjnie! Właściwie to nawet trochę za łatwo, nie?
- **Porażka:** Trzeba było się bardziej postarać~ To nie moja wina, jakby co.

### 000 Wakashu Klanu Kurokumo — Rodion
Standard · Syndykaty, Klan Kurokumo

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 86 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Krwawienie, Oddech                                                         |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Wyostrzone ostrze

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          4 |         +6 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Cięcie |          5 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 4

*Od ulepszenia 4:* Jeśli [Oddech] na sobie wynosi co najmniej 4: moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 4

#### Umiejętność 2 (×2): Rozpraszające cięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          5 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Cięcie |          6 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 1  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 2

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Oddech (licznik +1)  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech 3  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 3

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Oddech (licznik +2)  
Jeśli [Oddech] wynosi co najmniej 5: moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 2  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech 3  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 3

#### Umiejętność 3 (×1): Cięcie na pogodne niebo

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Cięcie |          7 |        +16 |      1 |           +2 |    1 |
|          4 | Pycha  | Cięcie |          7 |        +18 |      1 |           +2 |    1 |

*Od ulepszenia 3:* Jeśli [Krwawienie] celu wynosi co najmniej 6: szansa na trafienie krytyczne x 2  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 10

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: szansa na trafienie krytyczne x 2  
Jeśli [Oddech] wynosi co najmniej 10: obrażenia krytyczne +100%  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 10

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: kontra |          9 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Ochrona 1

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ochrona 1  
[Przy użyciu] Zyskuje: Oddech (licznik +2)

#### Obrona: Cięcie na pogodne niebo

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          2 | Pycha  | obrona: kontra |          7 |        +16 |      1 |           +2 |    1 |
|          4 | Pycha  | obrona: kontra |          7 |        +18 |      1 |           +2 |    1 |

*Od ulepszenia 2:* Jeśli [Krwawienie] celu wynosi co najmniej 6: szansa na trafienie krytyczne x 2  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 10

*Od ulepszenia 4:* Jeśli [Krwawienie] celu wynosi co najmniej 6: szansa na trafienie krytyczne x 2  
Jeśli [Oddech] wynosi co najmniej 10: obrażenia krytyczne +100%  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 10

#### Pasywka bojowa: Kokuuntō

*od ulepszenia 2; posiadane 4× Żądza*

Przy kontrze, jeśli [Oddech] na sobie wynosi co najmniej 5: używa Umiejętności 3

#### Pasywka wsparcia: Szermierka Kurokumo

*od ulepszenia 3; posiadane 5× Przygnębienie*

Obrażenia umiejętności typu Cięcie 1 sojusznika z najniższą szybkością +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Przyszłam ciąć. Ludzi, płynącą wodę, wędrujące obłoki czy czyjeś serce.
- **Poranne powitanie:** Mój dzień zaczyna się nocą~ Czyli… o tej porze mnie nie budź.
- **Popołudniowe powitanie:** Dante! Co jadłeś na obiad? Tylko spróbuj zjeść coś lepszego niż ja.
- **Wieczorne powitanie:** Zgarnęłam dziś niezłą działkę za ochronę~ Na co by to wydać? Hi, hi.
- **Rozmowa 1:** Mój miecz jest bardzo ostry. I porywczy. Czyli może się zdarzyć, że baaardzo rzadko nie usłyszy twojego rozkazu. Nie ja, tylko mój miecz. Hi, hi.
- **Rozmowa 2:** Wiesz co~ Młody ciągle mi suszy głowę. Że niby walczę zbyt okrutnie czy coś… Co ja poradzę, że mój miecz jest bardzo ostry, a przeciwnicy za miękcy. Phi, to niech się nie naprzykrza.
- **Rozmowa 3:** Uprzedzam~ jak mi się znudzi, w każdej chwili się stąd zmyję. Nawet nie myśl, żeby mnie zatrzymywać~
- **Rozmowa po synchronizacji 1:** Lubię Zaułki~ Są w sam raz brudne. Żeby moja olśniewająca szermierka mogła zabłysnąć, trzeba trochę nędzy w tle.
- **Rozmowa po synchronizacji 2:** Na świecie jest za dużo sknerów. Jak się chowa pieniądze pod kluczem, to tracą cały sens. …No to pomóżmy im ten sens odzyskać.
- **Bezczynność:** Mmm~ Kto każe mi czekać, ten słono płaci. Stać cię?
- **Synchronizacja:** Jak się coś dorzuci komuś z ulicy, nic się nie zmieni. I tak nie zamierzam tu zostać na stałe… Ale, no… przyjemnie.
- **Wybór do składu:** Czas ściągnąć należności~
- **Wejście na etap:** Dante, kogo tym razem mam pociąć?
- **Wybór w walce:** Ojej, nie lubię, jak mi się przeszkadza w pracy~
- **Rozpoczęcie ataku:** Wolę, jak jest co ciąć~
- **Przełamanie wroga:** Nie taki znowu miękki?
- **Przełamanie:** Hhh…
- **Pokonanie wroga:** Jednak miękki.
- **Śmierć sojusznika:** Ojej. Lepiej się nigdzie nie chwal, że jesteś silny~
- **Udana próba:** Przy takiej robocie jeszcze nigdy nie wpadłam!
- **Nieudana próba:** Eee~ Po ptakach, po ptakach.
- **Zwycięstwo:** Tandetna robota. Nie masz czegoś ciekawszego?
- **Zwycięstwo EX CLEAR:** No proszę, nie ma rzeczy, której bym nie przecięła.
- **Porażka:** Czasem się przegrywa~ To nie wina mojego miecza.

### 00 Zastępca kierownika LCCB — Rodion
Season 1: Orientation · Limbus Company, LCC

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 63 (+2,17 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | —                                                                          |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Okładanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +6 |      1 |           +5 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +6 |      1 |           +5 |    1 |
|          4 | Pycha  | Uderzenie |          5 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

*Od ulepszenia 4:* Jeśli następna umiejętność w panelu sterowania jest typu Uderzenie: moc monety tej umiejętności +2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

#### Umiejętność 2 (×2): Pchnięcie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          5 |         +1 |      2 |           +5 |    1 |
|          3 | Obżarstwo | Uderzenie |          6 |         +1 |      2 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 2

*Od ulepszenia 2:* Moneta 2: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 4

*Od ulepszenia 4:* Jeśli następna umiejętność w panelu sterowania jest typu Uderzenie: moc monety tej umiejętności +2  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Mocy Obrony 4

#### Umiejętność 3 (×1): Obezwładnienie

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          7 |         +2 |      2 |           +5 |    1 |

*Od ulepszenia 3:* Cel bez obrażeń od ataków w tej turze: moc monety +2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Spadek Mocy Obrony 4  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 4  
Moneta 2: [Przy trafieniu orłem] Nakłada: Paraliż 3

*Od ulepszenia 4:* Cel bez obrażeń od ataków w tej turze: moc monety +3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Spadek Mocy Obrony 4  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 4  
Moneta 2: [Przy trafieniu orłem] Nakłada: Paraliż 3

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |
|          4 | Zazdrość | obrona: blok |          8 |         +8 |      1 |           −2 |    1 |

#### Pasywka bojowa: Rozbicie obrony

*od ulepszenia 2; rezonans 3× Zazdrość*

Obrażenia zadawane wrogom, którzy w tej turze użyli umiejętności obronnej, +10%

#### Pasywka wsparcia: Breaching

*od ulepszenia 3; posiadane 5× Zazdrość*

Obrażenia zadawane przez 1 sojusznika z najwyższym aktualnym HP wrogom, którzy w tej turze użyli umiejętności obronnej, +20%

#### Kwestie

- **Pozyskanie Tożsamości:** Ach~ To ty? Ty masz mi wydawać rozkazy?
- **Poranne powitanie:** Chyba dopiero nie wstałeś? Ten zegar nie ma funkcji budzika?
- **Popołudniowe powitanie:** Idealna pogoda na trening. Będziesz tak stał? No, jak chcesz popatrzeć, to patrz.
- **Wieczorne powitanie:** Cicha noc. Księżyc ledwie świeci… W sam raz na infiltrację.
- **Rozmowa 1:** Powinieneś być wdzięczny, że przyszłam. Jestem w tym pierwsza klasa.
- **Rozmowa 2:** Tutejsza ekipa~ to zupełnie nie mój poziom. Zwłaszcza to wiecznie wrzeszczące stworzenie. Czy to nie histeria?
- **Rozmowa 3:** Nie ma co gadać. Powiedz tylko, dokąd idziemy i kogo trzeba załatwić. Resztą zajmę się sama.
- **Rozmowa po synchronizacji 1:** Też nie od początku byłam taka pewna siebie. …Musiałam, więc w którymś momencie się zmieniłam.
- **Rozmowa po synchronizacji 2:** Sekcja Obserwacji Wstępnej to, jak się zastanowić, karta do odrzucenia. Wrzucają nas tam, gdzie niebezpiecznie, bez namysłu. Dlatego tych sekcji jest aż pięć… No, płacą dobrze.
- **Bezczynność:** Widzę, że masz dużo wolnego czasu? Łazisz sobie. Zamiast tego pomóż mi z raportami.
- **Synchronizacja:** Wreszcie awans? A nagroda? Podwyżka? Przeniesienie do zespołu After? …Ani to, ani to? Eee.
- **Wybór do składu:** Ech. Wezwanie do operacji~
- **Wejście na etap:** Tak, tak. Przemieszczam się w rejon operacji~ Bez odbioru!
- **Wybór w walce:** Hm? Czegoś potrzebujesz?
- **Rozpoczęcie ataku:** Rodia, nawiązuję walkę!
- **Przełamanie wroga:** Cel chwilowo unieszkodliwiony.
- **Przełamanie:** Tsk…!
- **Pokonanie wroga:** Cel całkowicie unieszkodliwiony!
- **Śmierć sojusznika:** Eee, mamy rannego! …Albo i gorzej?
- **Udana próba:** Wiedziałam, że czerwony kabelek!
- **Nieudana próba:** Hm… To jednak trzeba było przeciąć czerwony…?
- **Zwycięstwo:** Halo, halo. Obserwacja zakończona~ Czemu to takie nudne?
- **Zwycięstwo EX CLEAR:** Cel misji w pełni osiągnięty! Wracam~ Bez odbioru!
- **Porażka:** Ech… Misja nieudana. Tsk, humor mi siadł.

### 00 Średni Młot N Corp. — Rodion
Season 1: Orientation · N Corp., Fanatyk N Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 2–7 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20230309                                                                   |

#### Umiejętność 1 (×3): Gorliwe wbijanie gwoździ

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Pycha  | Przebicie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Krwawienie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 1: [Przy trafieniu] Jeśli cel ma Gwoździe, nakłada: Gwoździe 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu] Jeśli cel ma Gwoździe, nakłada: Gwoździe 1

#### Umiejętność 2 (×2): Fanatyczne oczyszczenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          5 |         +2 |      2 |           +3 |    1 |
|          3 | Żądza  | Uderzenie |          6 |         +2 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada na następną turę: Gwoździe 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Paraliż 1

*Od ulepszenia 2:* [Po wygranym starciu] Zyskuje na następną turę: Fanatyzm 1  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Gwoździe 1  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: Paraliż 1

#### Umiejętność 3 (×1): Żelazny wyrok

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +2 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli ma Fanatyzm: obrażenia +15%  
Moneta 3: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 4: [Przy trafieniu orłem] Nakłada: Krwawienie 2

*Od ulepszenia 4:* Jeśli ma Fanatyzm: obrażenia +15%  
Obrażenia +5% za każdego żywego Fanatyka N Corp. w drużynie  
Moneta 3: [Przy trafieniu orłem] Nakłada: Krwawienie 1  
Moneta 4: [Przy trafieniu orłem] Nakłada: Krwawienie 2

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          7 |         +6 |      1 |           +3 |    1 |

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Gwoździe 1

#### Pasywka bojowa: Radość egzekucji

*od ulepszenia 2; posiadane 5× Gniew*

Gdy zginie wróg, na początku następnej tury zyskuje: Przyspieszenie 1, Wzrost Obrażeń 1. Po zabiciu wroga przez tę jednostkę zyskuje: Fanatyzm 1. (Aktywuje się 1 raz na turę)

#### Pasywka wsparcia: Wzbierająca wiara

*od ulepszenia 3; posiadane 3× Gniew*

Gdy zginie wróg, 1 sojusznik z najwyższą Poczytalnością zyskuje na następną turę: Przyspieszenie 1, Wzrost Obrażeń 1 (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Nareszcie zechciał pan mnie użyć…! Ufu, nie pożałuje pan.
- **Poranne powitanie:** Poranne kazania Dzierżącej są zawsze najwspanialsze… Posłucha pan ze mną?
- **Popołudniowe powitanie:** Smakował panu posiłek? Ja? Ja poszczę, by osiągnąć najczystszy stan.
- **Wieczorne powitanie:** Rejon do oczyszczenia na dziś to… Ach, to pan? Dziś dzień oczyszczenia, więc jestem nieco zajęta. Porozmawiamy innym razem. Ufu.
- **Rozmowa 1:** Dzierżąca… Ponieważ Dzierżąca tego pragnie…
- **Rozmowa 2:** Protezy… Nie rozumiem, po co ktoś je sobie przyczepia. A co ma zrobić ktoś, komu odcięto rękę? Pff, skoro ją odcięto, trzeba rozkoszować się bólem tej chwili. Po co martwić się tym, co potem?
- **Rozmowa 3:** Średnim Młotem zostałam niedawno. Bo byłam najpobożniejsza spośród Małych! Ufu, jestem z siebie taka dumna…
- **Rozmowa po synchronizacji 1:** Pan… Czy pan też jest heretykiem? Ten zegar… Ach, to maska? Ahaha, no wie pan… Mało brakowało. Ledwie się trochę zaprzyjaźniliśmy, a omal nie nadziałam pana na gwóźdź.
- **Rozmowa po synchronizacji 2:** Ufu, khu-hu…! Im więcej heretyków p-przebiję… tym bardziej czuję się cała…! …Ehem. Od kiedy pan tu stoi? Nie powinien był pan mnie oglądać w takim stanie.
- **Bezczynność:** …Rozdział 3, wiersz 9. Dzierżąca wezwała swe młoty… Ach, proszę nie zwracać na mnie uwagi. Studiuję doktrynę.
- **Synchronizacja:** Na pewno, na pewno! Odpłacę się za to wezwanie… Ufu!
- **Wybór do składu:** Czekałam.
- **Wejście na etap:** Heretykom… żelazny wyrok.
- **Wybór w walce:** Wzywał mnie pan?
- **Rozpoczęcie ataku:** Oczyszczenie!
- **Przełamanie wroga:** Heretyk się chwieje.
- **Przełamanie:** Żałosna słabość!
- **Pokonanie wroga:** Odpokutuj śmiercią.
- **Własna śmierć:** To… niemożliwe…
- **Udana próba:** Odpłaciłam się za zaufanie. Ufu.
- **Nieudana próba:** …Przestudiuję wszystko od początku.
- **Zwycięstwo:** Zwycięstwo wiary.
- **Zwycięstwo EX CLEAR:** Ahaha! Dz-dzięki temu wzniosę się jeszcze wyżej…!
- **Porażka:** Tej… hańby… nigdy nie zapomnę…

### 000 Szef Warsztatu Różany Klucz — Rodion
Season 2: Reminiscence · Fikserzy, Warsztat Różany Klucz

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 2: Reminiscence                                                     |
| HP                        | 73 (+2,51 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Drżenie, Ładunek                                                           |
| Data aktualizacji         | 20230601                                                                   |

#### Umiejętność 1 (×3): Odpalenie silnika

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          3 |         +3 |      2 |           +3 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 1  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +4)  
Moneta 2: [Przy trafieniu orłem] Nakłada: Drżenie (licznik +1)

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 1  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +4)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ładunek (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Nakłada: Drżenie 1  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +4)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie (licznik +1)

#### Umiejętność 2 (×2): Ściskanie wibracyjne

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          5 |         +3 |      2 |           +3 |    1 |
|          3 | Przygnębienie | Przebicie |          6 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 2  
Jeśli własny licznik Ładunku wynosi co najmniej 3, przy każdym orle ponowne użycie tej monety (maks. 2 razy)  
Po 2 ponownych użyciach tej monety: po nałożeniu Drżenia wywołuje Wybuch Drżenia  
Przy Wybuchu Drżenia licznik Drżenia -1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 2  
Jeśli własny licznik Ładunku wynosi co najmniej 3, przy każdym orle ponowne użycie tej monety (maks. 2 razy)  
Przy każdym ponownym użyciu nakładane Drżenie +2  
Po 2 ponownych użyciach tej monety: po nałożeniu Drżenia wywołuje Wybuch Drżenia  
Przy Wybuchu Drżenia licznik Drżenia -1

*Od ulepszenia 4:* Jeśli Drżenie celu ma licznik co najmniej 10: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: Drżenie 2  
Jeśli własny licznik Ładunku wynosi co najmniej 3, przy każdym orle ponowne użycie tej monety (maks. 2 razy)  
Przy każdym ponownym użyciu nakładane Drżenie +2  
Po 2 ponownych użyciach tej monety: po nałożeniu Drżenia wywołuje Wybuch Drżenia  
Przy Wybuchu Drżenia licznik Drżenia -1

#### Umiejętność 3 (×1): To co, robimy skok?

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Uderzenie |          5 |         +4 |      3 |           +3 |    1 |

[Przy użyciu] Zyskuje: Ładunek (licznik +6)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +2)  
Moneta 2: [Przy trafieniu orłem] Nakłada: Drżenie 2  
Moneta 2: [Przy trafieniu] Wywołuje Wybuch Drżenia.  
Przy Wybuchu Drżenia licznik Drżenia -1  
Moneta 3: [Przy trafieniu] Wywołuje Wybuch Drżenia.  
Przy Wybuchu Drżenia licznik Drżenia -1  
Moneta 3: [Przy trafieniu] Jeśli cel jest w stanie przełamania: dodatkowe obrażenia równe 25% zadanych obrażeń

#### Obrona: Podgrzanie

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Lenistwo | obrona: blok |         10 |         +6 |      1 |           +0 |    1 |

[Na początku walki] Zyskuje: Ładunek (licznik +2)

#### Pasywka bojowa: Za szybkie wyjście z pracy~

*od ulepszenia 2; posiadane 4× Pycha*

Przy efekcie [Wybuch Drżenia] zużywa Ładunek (licznik 3): obrażenia przełamania od efektu [Wybuch Drżenia] +40%  
Po aktywacji efektu [Wybuch Drżenia] zyskuje na następną turę: Przyspieszenie 1, Wzrost Obrażeń od Uderzenia 1

#### Pasywka wsparcia: Klucz rezonansowy

*od ulepszenia 3; posiadane 4× Pycha*

Obrażenia przełamania zadawane efektem [Wybuch Drżenia] przez 1 sojusznika z najniższą szybkością +20%

#### Kwestie

- **Pozyskanie Tożsamości:** Siemka, siemka~ Szefowa Warsztatu Różany Klucz, Rodia~
- **Poranne powitanie:** Aaach… Spokojnie, bez spiny~ Zrób sobie kawki. Nie ma co się od rana przemęczać~
- **Popołudniowe powitanie:** Jesteś? Patrz no! Znowu~ wygrałam, no jakżeby inaczej~ W karty w przerwie obiadowej zarabiam więcej niż przez cały tydzień~ …Chlip, chlip.
- **Wieczorne powitanie:** Ja się już zbieram~ Co, nadgodziny? Ojej… Biedaku. Dodatek ci wypłacę!
- **Rozmowa 1:** Całą broń, której używamy, robimy sami w naszym Warsztacie~ Ej, co mu jest… Ha, ha, n-naprawiamy też sami.
- **Rozmowa 2:** Ooo~ Co jest, co jest? Przyniosłeś jakąś robotę?
- **Rozmowa 3:** Czemu nie pracuję? Ja~ po prostu jestem stworzona do terenu. Hi, hi. Reszta się dobrze spisuje, więc będzie dobrze~
- **Rozmowa po synchronizacji 1:** Co~?! Jednoręki bandyta? Ech, głuptasie. Naprawdę myślisz, że na tym się zarabia? Gra się umiejętnościami!
- **Rozmowa po synchronizacji 2:** No, no, siadaj tu… Łap myszkę! O tak. Klikasz to~ i grasz z tamtym! Ee… kareta?!
- **Bezczynność:** Hop-siup~ Może się na chwilkę położę~?
- **Synchronizacja:** Hm~? Jestem szefową, wyżej już się nie da~ Za to przynoś więcej roboty!
- **Wybór do składu:** Dobra, rozruszajmy się!
- **Wejście na etap:** Idziemy zarabiać~!
- **Wybór w walce:** Hę? Jestem zajęta, mów szybko, o co chodzi!
- **Rozpoczęcie ataku:** Jazda!
- **Przełamanie wroga:** He, he, ale go przycisnęłam!
- **Przełamanie:** Kh…
- **Pokonanie wroga:** No, jedno zlecenie z głowy!
- **Własna śmierć:** Gdybym wiedziała… to bym przedtem… porządnie zgarnęła pulę.
- **Udana próba:** Phi, to bułka z masłem!
- **Nieudana próba:** Tsk… nie było odpowiedniego narzędzia.
- **Zwycięstwo:** Super! Na chleb wystarczy~ Żeby dać ludziom wypłaty, trzeba tę kasę~ trochę~ pomnożyć~ Hi, hi.
- **Zwycięstwo EX CLEAR:** Hej, to chyba aż za duży sukces? Nie należy się jakaś premia?
- **Porażka:** Ha… To oznacza zerwanie umowy…

### 00 Południowa Sekcja 5 Stowarzyszenia Zwei — Rodion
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
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oddech                                                                     |
| Data aktualizacji         | 20230713                                                                   |

#### Umiejętność 1 (×3): Ostrożne powstrzymanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          3 |         +2 |      2 |           −2 |    1 |
|          3 | Gniew  | Uderzenie |          4 |         +2 |      2 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +2  
[Po przegranym starciu] Zyskuje: Oddech (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: Oddech (licznik +1)

#### Umiejętność 2 (×2): Skupiona obrona

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Uderzenie |          4 |         +4 |      2 |           −2 |    1 |
|          3 | Lenistwo | Uderzenie |          5 |         +4 |      2 |           −2 |    1 |
|          4 | Lenistwo | Uderzenie |          6 |         +4 |      2 |           −2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli własna Tarcza wynosi co najmniej 15, zyskuje: Oddech (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Jeśli własna Tarcza wynosi co najmniej 15, zyskuje: Oddech (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +2)

*Od ulepszenia 4:* [Przy użyciu] Jeśli własna Tarcza wynosi co najmniej 15, zyskuje: Oddech (licznik +2)  
[Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +4  
[Przy użyciu] Zyskuje: Oddech (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +2)

#### Umiejętność 3 (×1): Obezwładnienie zagrożenia

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Uderzenie |          5 |         +2 |      3 |           −2 |    1 |

*Od ulepszenia 1:* Jeśli własna Tarcza wynosi co najmniej 15: moc monety +1  
Moneta 3: [Przy trafieniu krytycznym] Nakłada na następną turę: Podatność 1

*Od ulepszenia 4:* Jeśli własna Tarcza wynosi co najmniej 15: moc monety +2  
Moneta 3: [Przy trafieniu krytycznym] Nakłada na następną turę: Podatność 1

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +5 |      1 |           +3 |    1 |
|          4 | Gniew   | obrona: blok |         15 |         +5 |      1 |           +3 |    1 |

*Od ulepszenia 4:* Moneta 1: [Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +5

#### Pasywka bojowa: Obronny oddech

*od ulepszenia 2; posiadane 3× Gniew*

Na początku walki za każdy punkt licznika Oddechu zyskuje 2 pkt Tarczy (maks. 20)

#### Pasywka wsparcia: Wyznaczona ochrona

*od ulepszenia 3; rezonans 3× Gniew*

Na początku walki 1 sojusznik z najniższym procentem HP zyskuje 1 pkt Tarczy za każdy punkt własnego licznika Oddechu tej jednostki (maks. 10)

#### Kwestie

- **Pozyskanie Tożsamości:** Mmm~ Ale pogoda. No to kogo mam chronić?
- **Poranne powitanie:** Wstawanie rano to nic łatwego… ale jak jest taka pogoda~ to człowiek budzi się jak nowo narodzony, nie?
- **Popołudniowe powitanie:** Dziś na obiad… coś prostego, pączki i kawa. Co? Już ci się przejadły? Toż to klasyka zasadzki~!
- **Wieczorne powitanie:** Ojej… Mogę już zdjąć te okulary? Takie ciemne, że nic nie widać~
- **Rozmowa 1:** Ja~ zajmuję się ochroną osób wyznaczonych. Żeby klient nie czuł się skrępowany na co dzień~ potrafię być taką naturalną tarczą.
- **Rozmowa 2:** …Hi, hi, że za bardzo rzucam się w oczy? Hu~ Bardziej martwię się o resztę.
- **Rozmowa 3:** Takie siedzenie w zasadzce… strasznie mnie nosi… Uuu. Niech się coś wydarzy~
- **Rozmowa po synchronizacji 1:** Ach~ Jesteś? Nie przywykłeś do mnie w płaszczu Stowarzyszenia? No co, takie oblicze też mam~
- **Rozmowa po synchronizacji 2:** Nie podchodź za blisko, ubrudzisz się krwią. To nie jest… zbyt ładny widok, nie?
- **Bezczynność:** Uuuch~ Uff. Zdrzemnę się chwilkę~
- **Synchronizacja:** Miło być docenioną~ Hm… ale wolałabym chyba wyższy dodatek za misje~
- **Wybór do składu:** Okulary zdjęte~
- **Wejście na etap:** Zaczynamy misję.
- **Wybór w walce:** Schowaj się za mną!
- **Rozpoczęcie ataku:** Obezwładniam!
- **Przełamanie wroga:** Uff~ Zemdlał?
- **Przełamanie:** O-o rany…
- **Pokonanie wroga:** Zagrożenie usunięte~
- **Własna śmierć:** Ach… teraz… moje wyniki…
- **Udana próba:** Hm, proste~
- **Nieudana próba:** T-to nie moja specjalność…
- **Zwycięstwo:** No~ I ta misja poszła gładko! Skoczymy po drodze na piwko?
- **Zwycięstwo EX CLEAR:** Misja idealna! Hi, hi, zapraszamy ponownie do Zwei!
- **Porażka:** Ach… teraz trzeba będzie pisać wyjaśnienia… Chlip, chlip.

### 000 Południowa Sekcja 4 Stowarzyszenia Dieci — Rodion
Standard · Fikserzy, Stowarzyszenie Dieci

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 88 (+3,1 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Zatonięcie                                                                 |
| Data aktualizacji         | 20230921                                                                   |

#### Umiejętność 1 (×3): Oświecę twą niewiedzę

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +1 |      3 |           −1 |    1 |
|          3 | Przygnębienie | Uderzenie |          3 |         +2 |      3 |           −1 |    1 |

*Od ulepszenia 1:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 3% maks. HP)  
Moneta 3: [Przy trafieniu] Obniża własny próg przełamania o 5

*Od ulepszenia 2:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 4% maks. HP)  
[Przy użyciu] Jeśli Zgłębiona Wiedza wynosi co najmniej 2: moc monety +(Zgłębiona Wiedza - 1)  
Moneta 3: [Przy trafieniu] Obniża własny próg przełamania o 8

*Od ulepszenia 4:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 5% maks. HP)  
[Przy użyciu] Jeśli Zgłębiona Wiedza wynosi co najmniej 2: moc monety +(Zgłębiona Wiedza - 1)  
Moneta 3: [Przy trafieniu] Obniża własny próg przełamania o 10

#### Umiejętność 2 (×2): Ciężar wiedzy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +2 |      4 |           +1 |    1 |
|          3 | Zazdrość | Uderzenie |          3 |         +3 |      4 |           +1 |    1 |

*Od ulepszenia 1:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 5% maks. HP).  
[Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +2  
Moneta 4: [Przy trafieniu] Nakłada: Zatonięcie 2

*Od ulepszenia 2:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 8% maks. HP).  
[Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +3  
Moneta 4: [Przy trafieniu] Nakłada: Zatonięcie 3

*Od ulepszenia 4:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 10% maks. HP).  
[Przy użyciu] Odrzuca 1 umiejętność najniższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +5  
[Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 5: siła starcia +2  
Moneta 4: [Przy trafieniu] Nakłada: Zatonięcie 5

#### Umiejętność 3 (×1): Bolesne oświecenie

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +3 |      4 |           +2 |    1 |

*Od ulepszenia 3:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 15% maks. HP).  
[Przy użyciu] Odrzuca 2 umiejętności najniższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Zatonięcie (licznik +4)  
Moneta 4: [Przy trafieniu] Nakłada: Zatonięcie (licznik +2)

*Od ulepszenia 4:* Gdy ta umiejętność zostanie odrzucona, zyskuje Tarczę równą (Zgłębiona Wiedza x 20% maks. HP).  
[Przy użyciu] Odrzuca 2 umiejętności najniższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +5  
[Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 7: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie (licznik +4)  
Moneta 4: [Przy trafieniu] Nakłada: Zatonięcie (licznik +2)

#### Obrona: Zatopienie w studiach

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Odrzuca 1 umiejętność najwyższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +2

*Od ulepszenia 4:* [Przy użyciu] Odrzuca 1 umiejętność najwyższej rangi ze wszystkich własnych slotów umiejętności  
[Przy użyciu] W następnej turze Prowokacja tego slotu +5

#### Pasywka bojowa: Światło oświecenia

*od ulepszenia 2; posiadane 3× Przygnębienie*

Zyskuje na następną turę, proporcjonalnie do obrażeń otrzymanych w tej turze: Wzrost Obrażeń od Uderzenia.  
(Obrażenia przyjęte przez Tarczę też się liczą. Maksimum przy obrażeniach równych 25% HP z początku tury. Maks. zyskiwana wartość: 5)  
Jeśli na koniec tury [Zgłębiona Wiedza] wynosi 3, usuwa 1 negatywny efekt nałożony na tę jednostkę

#### Pasywka wsparcia: Misjonarka wiedzy

*od ulepszenia 3; posiadane 5× Przygnębienie*

1 sojusznik z najwyższym maks. HP: zyskuje na następną turę, proporcjonalnie do obrażeń otrzymanych w tej turze: Wzrost Obrażeń od Uderzenia.  
(Obrażenia przyjęte przez Tarczę też się liczą. Maksimum przy obrażeniach równych 15% HP z początku tury. Maks. zyskiwana wartość: 3)

#### Kwestie

- **Pozyskanie Tożsamości:** Ciii…! Jedz. Tylko się nie zdradź. I po prostu przeżuwaj. Nie dziękuj. Hi, hi.
- **Poranne powitanie:** Uuu… Zbierać ludzi od rana na badania… Nie mogliby choć raz czy dwa odpuścić? I tak nic nie wchodzi do głowy.
- **Popołudniowe powitanie:** Chyba mogę dziś odpuścić obiad. Co mi się stało? Eee… no bo w bibliotece Stowarzyszenia… za dużo podjadałam.
- **Wieczorne powitanie:** Ty też na wieczornej nauce? Uff… Jak inni mogą tak siedzieć, jakby ich przybito do krzeseł? Zaraz, może naprawdę ich przybili?!
- **Rozmowa 1:** Dzielić się to fajna sprawa, tylko żeby nas nie przyłapała pani bibliotekarka od nadzoru… dobra? Jak znowu wpadnę, to się nie skończy na tygodniowym zakazie wstępu do biblioteki.
- **Rozmowa 2:** Jak jeść po kryjomu… Najważniejsze jest spojrzenie. Trzeba mieć oczy bardziej puste niż ktokolwiek. Jakby człowiek wpychał sobie do głowy wiedzę, aż go skurcz złapał. A tak naprawdę wpycha bułkę.
- **Rozmowa 3:** Podobno nic nie jest tak kuszące jak nowa wiedza… ale te lśniące… smakołyki… też strasznie kuszą, nie?
- **Rozmowa po synchronizacji 1:** Jak można być taką silną? Ech, nie znasz nawet tak prostego powiedzenia, to i obrywasz. Słuchaj uważnie… “Wiedza to potęga.”
- **Rozmowa po synchronizacji 2:** Nasze Stowarzyszenie dzieli się z grubsza na frakcję Klucza i frakcję Walki. A ja? Hi, hi. Nie widać na pierwszy rzut oka? Pięścią uczę ciemnotę rozumu.
- **Bezczynność:** Mniam… Słucham? Nie, pani bibliotekarko. Uczyłam się.
- **Synchronizacja:** Jak to szło… A! Wiedza jest moim kluczem… więc będę pilnie dążyć, by otworzyć drzwi.
- **Wybór do składu:** O, ja?
- **Wejście na etap:** Że niby nie ma wiedzy bez bólu czy jakoś tak…
- **Wybór w walce:** Co? Przekąska?!
- **Rozpoczęcie ataku:** Daj, że poznasz to sama.
- **Przełamanie wroga:** Bo niewiedza…
- **Przełamanie:** Och!
- **Pokonanie wroga:** Tak to właśnie jest.
- **Własna śmierć:** Trzeba było… jak mówili starsi… więcej się uczyć…
- **Udana próba:** Ach, to akurat wiedziałam!
- **Nieudana próba:** Ach… gdzie ja to czytałam?
- **Zwycięstwo:** Nie ma ciemności prócz niewiedzy. …Ach, jak to szło dalej…?!
- **Zwycięstwo EX CLEAR:** Uff, czyli jednak nauki mi nie brakowało. Nie? Super.
- **Porażka:** Za dużo tylko jadłam… I coś jestem ociężała… Chyba jednak muszę się trochę więcej pouczyć…

### 000 Dyrektor Południowej Sekcji 4 Stowarzyszenia Liu — Rodion
Standard · Fikserzy, Stowarzyszenie Liu

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 79 (+2,74 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 2–7 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20240307                                                                   |

#### Umiejętność 1 (×3): Płomienne pięści

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Pycha  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 2:* Jeśli [Oparzenie] celu wynosi co najmniej 3: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* Za każde 3 punkty efektu [Oparzenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

#### Umiejętność 2 (×2): Ognisty cios kantem dłoni - Spalanie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Gniew  | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu ma licznik co najmniej 6, nakłada na 2 wrogów bez efektu [Oparzenie] lub z najniższym licznikiem efektu [Oparzenie]: [Oparzenie] 3

*Od ulepszenia 2:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu orłem] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu ma licznik co najmniej 6, nakłada na 2 wrogów bez efektu [Oparzenie] lub z najniższym licznikiem efektu [Oparzenie]: [Oparzenie] 3

*Od ulepszenia 4:* Za każde 6 punktów efektu [Oparzenie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu orłem] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu ma licznik co najmniej 6, nakłada na 2 wrogów bez efektu [Oparzenie] lub z najniższym licznikiem efektu [Oparzenie]: [Oparzenie] 3

#### Umiejętność 3 (×1): Punktowy szturm

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          3 |         +3 |      4 |           +2 |    1 |
|          4 | Żądza  | Przebicie |          4 |         +3 |      4 |           +2 |    1 |

*Od ulepszenia 3:* Jeśli [Oparzenie] celu i licznik efektu [Oparzenie] wynoszą co najmniej 6: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Zadaje obrażenia od Gniewu równe połowie mocy efektu [Oparzenie] celu (maks. 20). [Oparzenie] celu: licznik -2

*Od ulepszenia 4:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Jeśli [Oparzenie] celu i licznik efektu [Oparzenie] wynoszą co najmniej 6: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Zadaje obrażenia od Gniewu równe mocy efektu [Oparzenie] celu (maks. 30). [Oparzenie] celu: licznik -2

#### Obrona: Kontra

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          9 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1

#### Pasywka bojowa: Gorący zapał

*od ulepszenia 2; rezonans 3× Gniew*

Obrażenia +5% za każde 6 punktów mocy efektu [Oparzenie] celu (maks. 15%)  
Jeśli na początku walki wszyscy wrogowie mają [Oparzenie] o wartości co najmniej 6, nakłada na sojuszników według kolejności w składzie, w liczbie (najwyższy pełny rezonans Gniewu): [Wzrost Obrażeń od Gniewu] 1  
- W skupionej walce liczą się części

#### Pasywka bojowa: Gorący zapał

*od ulepszenia 4; rezonans 3× Gniew*

Obrażenia +10% za każde 6 punktów mocy efektu [Oparzenie] celu (maks. 30%)  
Jeśli na początku walki wszyscy wrogowie mają [Oparzenie] o wartości co najmniej 6, nakłada na sojuszników według kolejności w składzie, w liczbie (najwyższy pełny rezonans Gniewu): [Wzrost Obrażeń od Gniewu] 1  
- W skupionej walce liczą się części  
- Jeśli cel to Fikser Stowarzyszenia Liu, nakłada: Wzrost Mocy Ataku 1

#### Pasywka wsparcia: Gorący doping

*od ulepszenia 3; posiadane 6× Gniew*

Obrażenia od Przebicia zadawane przez 1 sojusznika z najniższą Poczytalnością przy trafieniu +5% za każde 6 punktów mocy efektu [Oparzenie] celu (maks. 15%)

#### Kwestie

- **Pozyskanie Tożsamości:** No mówię, najprzyjemniej na świecie jest na zakupach~ Dobra! Co idziemy zjeść tym razem?
- **Poranne powitanie:** Jak się idzie na miasto, to trzeba wyjść z samego rana, no nie? Śpi się codziennie tyle samo, a jak wyjdziesz choć trochę później, to czujesz się stratna!
- **Popołudniowe powitanie:** Co by tu zjeść na obiad? Smażone tofu suszone? Mapo tofu? Byle było ostre i ogniste~
- **Wieczorne powitanie:** Uff~ Dzisiaj też urwanie głowy. Tyle się nachodziłam, że mało mi stopy nie zapłonęły. Haa~ Fajnie by było jutro i pojutrze też gdzieś wyskoczyć…
- **Rozmowa 1:** Co z tego, że dyrektorka? W Liu wszyscy jesteśmy ciepłą rodziną. Zjemy razem coś pysznego, to i morale rośnie, i wydajność! Super, nie?
- **Rozmowa 2:** Ej, jakie tam przepuszczanie kasy! Kto zarabia, ten musi wydawać, żeby wszystkim dobrze się żyło, no nie? Przejadanie się? T-to… trzeba jeść, póki jest okazja…
- **Rozmowa 3:** No mówię, że to dla ludzi ze Stowarzyszenia! Jak niby miałabym to wszystko zjeść sama~ Prawda, Ishmael? …Zastanów się, co powiesz~ Wtedy twoja porcja urośnie~
- **Rozmowa po synchronizacji 1:** Dobra, tego, co wygląda na szefa, biorę na siebie i z nim kończę. A wy jak zawsze~ zajmijcie się tymi, co się plączą obok!
- **Rozmowa po synchronizacji 2:** Siła, żeby pokonać wielu wrogów naraz, bierze się oczywiście z “siły ognia”. Nieważne, ilu się zwali, do ognistego dołu nie tak łatwo wejść~ ani z niego wyjść. Nie licząc ludzi z Liu, he.
- **Bezczynność:** Truskawki, zielone winogrona, mandarynki… Na co by tu się skusić~
- **Synchronizacja:** Skupienie w jednym punkcie. Nawet gołą ręką bez broni… jak dźgniesz z całą determinacją w jeden punkt, to jest prawie… jak miecz albo włócznia.
- **Wybór do składu:** Ej, chwilka~ Tylko dojem!
- **Wejście na etap:** Uff~ Już się robi gorąco.
- **Wybór w walce:** Ojej, nie parzy? Z daleka też słyszę!
- **Rozpoczęcie ataku:** Kończę jednym ciosem!
- **Przełamanie wroga:** Nie stawiaj się na darmo, tylko się poddaj. Mniej zaboli.
- **Przełamanie:** Ajć…
- **Pokonanie wroga:** Spokojnie. Już nie będzie bolało.
- **Własna śmierć:** Khe… Że to ja… skończę pod popiołem…
- **Udana próba:** Takie rzeczy~ zależą od tego, jak się skupisz!
- **Nieudana próba:** Och… Za bardzo na siłę?
- **Zwycięstwo:** Dobra, robotę skończyliśmy całkiem nieźle. Głodna jestem, zjedzmy coś po drodze!
- **Zwycięstwo EX CLEAR:** Spuścić łomot i przebić na wylot! Taka jest nasza Sekcja 4. Uff, gorąco. Może skoczymy na coś zimnego? Na przykład lody kruszone!
- **Porażka:** No… nie da się wygrywać za każdym razem. Najemy się porządnie, poćwiczymy ostro i spróbujemy jeszcze raz!

### 00 Poborca 2. klasy T Corp. — Rodion
Standard · T Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 86 (+2,96 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom −1                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Zazdrość                                                                   |
| Słowa kluczowe            | Drżenie                                                                    |
| Data aktualizacji         | 20240627                                                                   |

#### Umiejętność 1 (×3): Przygotowanie do poboru

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Zazdrość | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +1)  
Moneta 2: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
[Przy użyciu] Jeśli [Drżenie] celu wynosi co najmniej 6: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +1)  
Moneta 2: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
[Przy użyciu] Za efekt [Drżenie] celu: co 6 punktów siła starcia +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +1)  
Moneta 2: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +1)

#### Umiejętność 2 (×2): Walka obezwładniająca T Corp.

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |
|          3 | Gniew  | Uderzenie |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +2)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
[Przy użyciu] Jeśli [Drżenie] celu wynosi co najmniej 6: siła starcia +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +2)

*Od ulepszenia 4:* Obrażenia +5% za każdy punkt efektu [Spętanie] celu (maks. 15%)  
[Przy użyciu] Zyskuje: [Drżenie] (licznik +2)  
[Przy użyciu] Za efekt [Drżenie] celu: co 6 punktów siła starcia +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Drżenie] (licznik +2)  
Moneta 1: [Trafienie po wygranym starciu] Zyskuje: [Drżenie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 6, nakłada na następną turę: [Spętanie] 1

#### Umiejętność 3 (×1): Wykonanie poboru

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          2 |         +3 |      4 |           +1 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Jeśli [Drżenie] celu wynosi co najmniej 8: siła starcia +1  
[Przy użyciu] Zużywa: licznik Drżenia 8, moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 4: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], nakłada: [Odroczenie Czasu] 2

*Od ulepszenia 4:* Obrażenia +5% za każdy punkt efektu [Spętanie] celu (maks. 20%)  
[Przy użyciu] Jeśli [Drżenie] celu wynosi co najmniej 8: siła starcia +2  
[Przy użyciu] Zużywa: [Drżenie] (licznik 8), moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 4: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 4: [Przy trafieniu] Jeśli przy użyciu umiejętności zużyto licznik efektu [Drżenie], nakłada na następną turę: [Spętanie] 2  
Moneta 4: [Przy trafieniu] Jeśli ma efekt [Pożyczony Czas], nakłada: [Odroczenie Czasu] 2  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Obrona: Pożyczony czas

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         12 |         +4 |      1 |           +2 |    1 |
|          4 | Lenistwo | obrona: blok |         15 |         +4 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Na początku walki] Jeśli nie ma efektu [Pożyczony Czas], na koniec tury zyskuje: [Pożyczony Czas] 3 (1 raz na turę)  
[Przy użyciu] Po przyjęciu ciosu od wroga w tej turze nakłada na cel na następną turę: [Drżenie] 2 (2 razy na turę)

*Od ulepszenia 4:* Moneta 1: [Na początku walki] Jeśli nie ma efektu [Pożyczony Czas], na koniec tury zyskuje: [Pożyczony Czas] 3 (1 raz na turę)  
[Przy użyciu] Po przyjęciu ciosu od wroga w tej turze nakłada na cel na następną turę: [Drżenie] 2 (6 razy na turę)

#### Pasywka bojowa: Złoty czas - starcie

*od ulepszenia 2; posiadane 5× Lenistwo*

Jeśli na koniec tury HP wynosi od 16% do 20%, natychmiast odzyskuje 60% całego HP. Wychodzi ze stanu przełamania (1 raz na walkę)  
  
W starciu z celem z efektem [Odroczenie Czasu] siła starcia +2  
Obrażenia otrzymywane od wrogów z efektem [Odroczenie Czasu] -10%

#### Pasywka wsparcia: Sztuka walki T Corp.

*od ulepszenia 3; rezonans 3× Lenistwo*

Siła starcia 1 sojusznika o najwyższej szybkości w starciu z wrogiem, którego [Drżenie] wynosi co najmniej 5, +1

#### Kwestie

- **Pozyskanie Tożsamości:** Haa… Że też tracę czas na mięso w takim paskudnym kolorze… Wolałabym już dorastać, w ogóle nie znając kolorów.
- **Poranne powitanie:** Kolejny taki sam dzień… Ale i tak dzień dobry. Oby był choć trochę inny niż wczoraj.
- **Popołudniowe powitanie:** Dopiero przerwa obiadowa? Ech, ależ ten czas się wlecze. Myślałam, że kiedyś będę żyć w trochę bardziej wyjątkowym czasie… Skoro wciąż jest nudno, to chyba jeszcze trochę na to poczekam.
- **Wieczorne powitanie:** W T Corp. polubiłam noc. Wiesz czemu? Hm, kiedy znika światło… ten ciemnobrązowy świat robi się nawet znośny.
- **Rozmowa 1:** Wołaj mnie najlepiej tam, gdzie są kolory, Dante. Przez szybę za mgliście, żeby dobrze widzieć… ale i tak trochę mi lepiej.
- **Rozmowa 2:** Tutaj w T Corp. też strasznie pilnują, kto wyżej, a kto niżej. Człowiek słówko powie i już, małostkowi… Ale szefowa, z którą ostatnio chodzę, jest elastyczna, więc da się wytrzymać. Obym zawsze trafiała na takich szefów.
- **Rozmowa 3:** Ja też ściągam czas, ale jeśli ktoś jest dłużnikiem z dużą zaległością, co mocno łamał przepisy, albo grubą rybą, zajmują się nim pracownicy wyższych klas, a jak złamie Tabu, to łowcy Tabu. Więc na co dzień robię kontrole osobiste… czasem jeszcze łapię niezarejestrowane wynalazki… czyli w sumie jestem od czarnej roboty.
- **Rozmowa po synchronizacji 1:** Co miesiąc T Corp. ładuje czas do służbowych zegarków poborców. Można z niego korzystać, kiedy trzeba obezwładnić dłużnika i tak dalej. Hm? No pewnie, że za mało~ Podobno wyższe klasy dostają sporo… a ja na razie muszę pracować także na własnym czasie.
- **Rozmowa po synchronizacji 2:** No, nie patrz tak na mnie. Doliczyłam ledwie jakieś trzy godzinki do podatku od czasu. Harowałam… to chyba mogę odłożyć dla siebie swoją działkę czasu? Gdybyśmy tak nie robili, nam też brakowałoby czasu.
- **Bezczynność:** Nie każ mi za długo czekać. Twój czas i mój czas mają inną wartość…
- **Synchronizacja:** Teraz opór na nic. Pożyczyłam sobie czas, więc będę szybsza od was.
- **Wybór do składu:** Ciekawe, ile czasu dziś z nich zedrę.
- **Wejście na etap:** Z tą chwilą rozpoczynam służbę.
- **Wybór w walce:** Możesz mówić szybciej? Dosłownie szkoda mi czasu.
- **Rozpoczęcie ataku:** To nie potrwa długo.
- **Przełamanie wroga:** Skoro nie masz ani środków, ani chęci, żeby zapłacić…
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** …nie zostaje nic innego, jak wytrzepać z ciebie resztę czasu.
- **Własna śmierć:** Ha, ha… Że to się tak skończy…
- **Udana próba:** Uff, jak tylko starczy czasu, to pestka.
- **Nieudana próba:** …Zabrakło czasu, nie dało się nic zrobić.
- **Zwycięstwo:** Dobra. Zeszło więcej czasu, niż myślałam, ale ktoś to musiał zrobić.
- **Zwycięstwo EX CLEAR:** Och… Nawet nie pamiętam, kiedy ostatnio miałam takie wyniki. Może teraz wreszcie ktoś mnie zauważy.
- **Porażka:** Tym razem się nie udało, ale nie przejmuj się za bardzo. Wystarczy… poświęcić czas i zacząć od nowa.

### 000 Północna Sekcja 3 Stowarzyszenia Devyat' — Rodion
Standard · Fikserzy, Stowarzyszenie Devyat'

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 81 (+2,88 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20240919                                                                   |

#### Umiejętność 1 (×3): Kufer kurierski - nóż rozpadu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie], za to trafienia nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 2:* Jeśli [Courier Trunk - Rodion] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie], za to trafienia nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
- Jeśli [Courier Trunk - Rodion] jest poniżej 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2

*Od ulepszenia 4:* Za każde 10 punktów efektu [Courier Trunk - Rodion] lub 6 punktów efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: efekty trafienia tej umiejętności nie nakładają efektu [Rozerwanie], za to trafienia nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
- Jeśli [Courier Trunk - Rodion] jest poniżej 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3

#### Umiejętność 2 (×2): Kufer kurierski - wysunięcie gadżetu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Jeśli [Courier Trunk - Rodion] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: trafienia tą umiejętnością nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Za każdą z wartości: [Courier Trunk - Rodion] 10 lub [Rozerwanie] celu 5, nakłada: [Spadek Poziomu Obrony] 1 (maks. 2, 1 raz na turę)

*Od ulepszenia 2:* Za każde 10 punktów efektu [Courier Trunk - Rodion] lub 6 punktów efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: trafienia tą umiejętnością nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
- Jeśli [Courier Trunk - Rodion] jest poniżej 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 3: [Przy trafieniu] Za każdą z wartości: [Courier Trunk - Rodion] 5 lub [Rozerwanie] celu 5, nakłada: [Spadek Poziomu Obrony] 1 (maks. 4, 1 raz na turę)

*Od ulepszenia 4:* Obrażenia +2% za każdy punkt efektu [Courier Trunk - Rodion] (maks. 40%)  
Za każde 10 punktów efektu [Courier Trunk - Rodion] lub 6 punktów efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: trafienia tą umiejętnością nie zużywają licznika efektu [Rozerwanie]  
Moneta 1: [Przy trafieniu] Zyskuje: [Courier Trunk - Rodion] 1  
- Jeśli [Courier Trunk - Rodion] jest poniżej 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 2  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
- Jeśli [Courier Trunk - Rodion] wynosi co najmniej 15, zyskuje dodatkowo: [Przyspieszenie] 1  
Moneta 3: [Przy trafieniu] Za każdą z wartości: [Courier Trunk - Rodion] 5 lub [Rozerwanie] celu 5, nakłada: [Spadek Poziomu Obrony] 1 (maks. 6, 1 raz na turę)

#### Umiejętność 3 (×1): Polu! Daj czadu!

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżarstwo | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Obrażenia +2% za każdy punkt efektu [Courier Trunk - Rodion] (maks. 40%)  
Jeśli [Courier Trunk - Rodion] wynosi co najmniej 10 lub [Rozerwanie] celu co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: efekty trafienia tej umiejętności nie nakładają licznika efektu [Rozerwanie], za to ostatnia moneta zostaje użyta ponownie  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +3) (1 raz na turę)  
Moneta 3: [Przy trafieniu] Jeśli [Courier Trunk - Rodion] wynosi co najmniej 15: obrażenia +15%  
Moneta 3: [Po ataku] Gdy cel zostaje przełamany lub ginie, zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)

*Od ulepszenia 4:* Obrażenia +4% za każdy punkt efektu [Courier Trunk - Rodion] (maks. 80%)  
Za każde 10 punktów efektu [Courier Trunk - Rodion] lub 6 punktów efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Jeśli [Rozerwanie] celu wynosi co najmniej 15 przy liczniku co najmniej 3: efekty trafienia tej umiejętności nie nakładają licznika efektu [Rozerwanie], za to ostatnia moneta zostaje użyta ponownie  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +3) (1 raz na turę)  
- Za każde 10 pkt efektu [Courier Trunk - Rodion]: [Rozerwanie] (licznik dodatkowo +1) (maks. 2)  
Moneta 3: [Przy trafieniu] Jeśli [Courier Trunk - Rodion] wynosi co najmniej 15: obrażenia +25%  
Moneta 3: [Po ataku] Po przełamaniu lub śmierci celu zyskuje na następną turę: [Przyspieszenie] 2 (1 raz na turę)

#### Obrona: Sekwencja wsparcia i kontroli kuriera

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Jeśli [Courier Trunk - Rodion] wynosi co najmniej 15, aktywuje się jako ‘To tylko… strategiczna przerwa!’ (1 raz na turę)  
[Na początku walki] Gdy ta umiejętność ma się aktywować, jednostka zyskuje Tarczę równą ([Courier Trunk - Rodion]/2)% maks. HP (maks. 15%, 1 raz na turę)  
[Przy użyciu] Zyskuje: [Courier Trunk - Rodion] 2 (1 raz na turę)  
- Jeśli [Courier Trunk - Rodion] wynosi mniej niż 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 1

*Od ulepszenia 4:* [Na początku walki] Jeśli [Courier Trunk - Rodion] wynosi co najmniej 15, aktywuje się jako ‘To tylko… strategiczna przerwa!’ (1 raz na turę)  
[Na początku walki] Gdy ta umiejętność ma się aktywować, jednostka zyskuje Tarczę równą ([Courier Trunk - Rodion])% maks. HP (maks. 25%, 1 raz na turę)  
[Przy użyciu] Zyskuje: [Courier Trunk - Rodion] 2 (1 raz na turę)  
- Jeśli [Courier Trunk - Rodion] wynosi mniej niż 15, zyskuje dodatkowo: [Courier Trunk - Rodion] 1

#### Obrona: To tylko… strategiczna przerwa!

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Gdy ta umiejętność ma się aktywować, jednostka zyskuje Tarczę równą ([Courier Trunk - Rodion]/2)% maks. HP (maks. 15%, 1 raz na turę)  
[Na koniec tury] Wywołuje: [Tryb Strategicznego Odpoczynku]

*Od ulepszenia 4:* [Na początku walki] Gdy ta umiejętność ma się aktywować, jednostka zyskuje Tarczę równą ([Courier Trunk - Rodion])% maks. HP (maks. 25%, 1 raz na turę)  
[Na koniec tury] Wywołuje: [Tryb Strategicznego Odpoczynku]

#### Pasywka bojowa: Odpuść mi raz, a dowiozę na czas, przysięgam!

*od ulepszenia 1*

\<Tylko w walkach ciągłych> Gdy po odwrocie przez ‘[Tryb Strategicznego Odpoczynku]’ jednostka wraca do walki, [Courier Trunk - Rodion] maleje o połowę (1 raz na walkę, zaokrąglenie w górę)

#### Pasywka bojowa: Odpuść mi raz, a dowiozę na czas, przysięgam!

*od ulepszenia 2*

\<Tylko w walkach ciągłych> Gdy po odwrocie przez ‘[Tryb Strategicznego Odpoczynku]’ jednostka wraca do walki, [Courier Trunk - Rodion] maleje o połowę (1 raz na walkę, zaokrąglenie w górę)

#### Pasywka bojowa: Ekspresowa dostawa

*od ulepszenia 2; posiadane 4× Obżarstwo*

Jeśli na początku tury szybkość wynosi co najmniej 6 lub jednostka ma efekt [Przyspieszenie], zyskuje Tarczę równą ([Courier Trunk - Rodion]/2)% maks. HP (maks. 15%)  
  
Przy odwrocie nakłada na następną turę na 2 sojuszników: [Wzrost Siły Starcia] 1 (najpierw na Tożsamości wchodzące z rezerwy, potem według kolejności w składzie)

#### Pasywka bojowa: Odpuść mi raz, a dowiozę na czas, przysięgam!

*od ulepszenia 4*

\<Tylko w walkach ciągłych> Gdy po odwrocie przez ‘[Tryb Strategicznego Odpoczynku]’ jednostka wraca do walki, [Courier Trunk - Rodion] maleje o połowę (1 raz na walkę, zaokrąglenie w górę)

#### Pasywka bojowa: Ekspresowa dostawa

*od ulepszenia 4; posiadane 4× Obżarstwo*

Jeśli na początku tury szybkość wynosi co najmniej 6 lub jednostka ma efekt [Przyspieszenie], zyskuje Tarczę równą ([Courier Trunk - Rodion])% maks. HP (maks. 20%)  
  
Przy odwrocie nakłada na następną turę na 2 sojuszników: [Wzrost Siły Starcia] 1 (najpierw na Tożsamości wchodzące z rezerwy, potem według kolejności w składzie)  
- Za każde 15 pkt efektu [Courier Trunk - Rodion] na sobie liczba tur działania +1 (maks. +2 tury)

#### Pasywka wsparcia: Wzorowa kurierka

*od ulepszenia 3; posiadane 6× Obżarstwo*

1 najszybszy sojusznik: siła starcia umiejętności nakładających moc lub licznik efektu [Rozerwanie] +1

#### Kwestie

- **Pozyskanie Tożsamości:** Uff… Odpoczęliśmy, ile trzeba, to co, ruszamy? Wszyscy, opatulcie się porządnie~
- **Poranne powitanie:** Brr, w tych stronach jest za zimno, nawet jak słońce wzejdzie… Czasem myślę, czy nie umrę na biwaku. No, jakby temperatura spadła tak, że naprawdę miałabym umrzeć, torba sama włączy grzanie, ale…
- **Popołudniowe powitanie:** No, doszliśmy do punktu kontrolnego 17… Uch~ Dzisiaj obiad jemy tutaj. Nie macie dość opychania się batonami w marszu? Polu, otwieraj torbę.
- **Wieczorne powitanie:** Jak słońce zajdzie, trzeba szybko szykować się do spania. I trochę ubić grunt… Ostatnio też czasu na dostawę było tyle co nic, więc szliśmy do nocy i o mało nie zginęłam, jak wpadłam w szczelinę lodowcową, serio!
- **Rozmowa 1:** Nie robię tego, bo dostarczanie przesyłek mnie bawi. No, na początku było w tym trochę romantyki i w ogóle… Ach, ale oglądanie zmieniających się po drodze krajobrazów dalej mnie cieszy.
- **Rozmowa 2:** Do tej torby wszystko się zmieści~ No, jest jakiś limit, ale… i tak super, że torba nie zmienia wagi, choćby się nie wiem jak ciężkie rzeczy włożyło! *[Uwaga. Przechowywanie przedmiotów innych niż dopuszczone przesyłki-]* Ej ej~ Polu, ciii?
- **Rozmowa 3:** Ach… ta torba? Nikt nie dostaje nowej do użytku osobistego. Hmm~ Ciekawe, którą z kolei osobę ma za sobą… Odzyskuje się torbę po kimś, kto zginął w trasie, i używa się jej, i znowu… tak to działa. Ha, ha.
- **Rozmowa po synchronizacji 1:** Dobra~ Przy takim tempie szybko się z tym uporamy i ruszymy dalej. Wy też się nie guzdrajcie! I żeby mi potem nikt nie marudził, że obcięli stawkę za dostawę~
- **Rozmowa po synchronizacji 2:** Ała, ciężkie… Podobno ci z południa noszą coś w rodzaju walizek, a my czemu taszczymy takie ciężary, to nie wiem… Przy każdym zamachu mam wrażenie, że wyskoczy mi bark.
- **Bezczynność:** Uff… Chyba schowałam gdzieś tu suszone mięso… *[Wykryto odblokowanie poza współrzędnymi dostawy]* Ojej, gdzie był przycisk kasowania zapisu?! *[Brak uprawnień]*
- **Synchronizacja:** Delivery Carrier, aktywacja na poziomie 1… Dobra, kończymy, zanim dojdzie do 3!
- **Wybór do składu 1:** Jest robota… Polu, idziemy? *[Dźwięk uruchamiania]*
- **Wybór do składu 2:** Ta Południca jest wprawdzie nudna, ale chyba sumienna~
- **Wejście na etap:** Spóźnimy się, biegiem!
- **Wybór w walce:** Pogadamy później. Jak się przeciąga dostawę, robi się niebezpiecznie.
- **Rozpoczęcie ataku:** Nie zastawiaj drogi!
- **Przełamanie wroga:** Nie przeciągaj…
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Zejdź mi z drogi!
- **Własna śmierć 1:** Ach… czyli i po mnie… zostanie tylko torba…
- **Własna śmierć 2:** N-nie! Zaraz się stąd ruszę, więc *[Aktywacja torby]*
- **Udana próba:** No, już? Nie ma czasu, a ty mi każesz robić takie rzeczy…
- **Nieudana próba:** Ach… nie jestem w tym dobra, a tylko czas się marnuje…
- **Zwycięstwo:** Zeszło więcej czasu, niż myślałam… No, lepsze to niż dać się zjeść torbie kurierskiej. Dobra, od razu biegniemy!
- **Zwycięstwo EX CLEAR:** Mmm~ Luzik. Może nawet zjemy tu coś przed wyjściem? Wszyscy, wyciągać prowiant!
- **Porażka:** …Szybko, trzeba szybko walczyć jeszcze raz. Bo tak naprawdę… możemy… nie zdążyć z dostawą… A wtedy…

### 000 Księżniczka La Manchalandu — Rodion
Season 5: Oblivion · Krwiopijcy, Drudzy krewniacy, La Manchaland

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion                                                         |
| HP                        | 79 (+2,73 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Krwawienie, Rozerwanie                                                     |
| Data aktualizacji         | 20241114                                                                   |

#### Umiejętność 1 (×3): Odejdźcie…

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Pycha  | Przebicie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Na początku walki] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [Krwawa Uczta] (maks. 20); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Kwitnący Cierń] 1  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 2:* [Na początku walki] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [Krwawa Uczta] (maks. 20); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Kwitnący Cierń] 1  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* [Na początku walki] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [Krwawa Uczta] (maks. 20); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Kwitnący Cierń] 1  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: moc monety +1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

#### Umiejętność 2 (×2): Zetrzyj się w pył i rozprosz

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zazdrość | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Na początku walki] Na sobie i 1 sojuszniku z najniższym maks. HP: nakłada: [Wzrost Mocy Ataku] 1; zużywa: [Krwawa Uczta] (maks. 30); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Wzrost Mocy Ataku] 1, [Kwitnący Cierń] 2  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 2:* [Na początku walki] Na sobie i 1 sojuszniku z najniższym maks. HP: nakłada: [Wzrost Mocy Ataku] 1; zużywa: [Krwawa Uczta] (maks. 30); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Wzrost Mocy Ataku] 1, [Kwitnący Cierń] 2  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* [Na początku walki] Na sobie i 1 sojuszniku z najniższym maks. HP: nakłada: [Wzrost Mocy Ataku] 1; zużywa: [Krwawa Uczta] (maks. 30); za każde 10 pkt efektu [Krwawa Uczta] nakłada: [Kwitnący Cierń] 1 (maks. 2 razy na turę)  
- Pierwszeństwo mają sojusznicy \<Krwiopijcy>  
- Jeśli wybrany sojusznik to \<Krwiopijca>, nakłada dodatkowo: [Wzrost Mocy Ataku] 1, [Kwitnący Cierń] 2  
- Jeśli nie uda się zużyć efektu [Krwawa Uczta], zyskuje: [Krwawienie] 5  
[Przy użyciu] Za każde 6 pkt efektu [Krwawienie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

#### Umiejętność 3 (×1): Festyn się skończy

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Żądza  | Przebicie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Przed użyciem] Jeśli [Kwitnący Cierń] na sobie wynosi co najmniej 25, aktywuje się jako ‘Sekretna technika Twardej Krwi Don Quixote - Finał’  
[Przy użyciu] Nakłada na tę i następną turę na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Festynowy Żar] 3 + (1 za każde 50 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie) (maks. 10)  
[Przy użyciu] Nakłada na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Kwitnący Cierń] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

*Od ulepszenia 4:* [Przed użyciem] Jeśli [Kwitnący Cierń] na sobie wynosi co najmniej 25, aktywuje się jako ‘Sekretna technika Twardej Krwi Don Quixote - Finał’  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Nakłada na tę i następną turę na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Festynowy Żar] 3 + (1 za każde 50 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie) (maks. 10)  
[Przy użyciu] Nakłada na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Kwitnący Cierń] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1

#### Umiejętność 4 (×0): Sekretna technika Twardej Krwi Don Quixote - Finał

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          3 |         +5 |      3 |           +5 |    3 |
|          4 | Żądza  | Przebicie |          4 |         +5 |      3 |           +5 |    3 |

*Od ulepszenia 1:* [Przy użyciu] Nakłada na tę i następną turę na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Festynowy Żar] 5 + (1 za każde 50 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie) (maks. 10)  
[Przy użyciu] Nakłada na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Kwitnący Cierń] 5  
Za każde 5 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie: obrażenia +1% (maks. 50%)  
[Po ataku] Zużywa cały efekt: [Kwitnący Cierń]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Nakłada na tę i następną turę na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Festynowy Żar] 5 + (1 za każde 50 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie) (maks. 10)  
[Przy użyciu] Nakłada na siebie i sojuszników (tylu, ile wynosi najwyższy rezonans): [Kwitnący Cierń] 5  
Za każde 5 pkt efektu [Łącznie Zużyta Krwawa Uczta] na sobie: obrażenia +1% (maks. 50%)  
[Po ataku] Zużywa cały efekt: [Kwitnący Cierń]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2

#### Obrona: Twarda Krew Don Quixote, forma 15 - Parasolka

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] 2 sojuszników (poza sobą) z najwyższą wartością (moc efektu [Krwawienie] x licznik efektu [Krwawienie]): [Krwawienie] (licznik -3), a [Krwawa Uczta] rośnie o (moc efektu [Krwawienie] przed zmniejszeniem x odjęty licznik efektu [Krwawienie])  
 - Gdy licznik efektu [Krwawienie] spadnie w ten sposób do 0, [Krwawienie] znika  
[Po wygranym starciu] Zyskuje: [Kwitnący Cierń] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Przy użyciu] 2 sojuszników (poza sobą) z najwyższą wartością (moc efektu [Krwawienie] x licznik efektu [Krwawienie]): [Krwawienie] (licznik -3), a [Krwawa Uczta] rośnie o (moc efektu [Krwawienie] przed zmniejszeniem x odjęty licznik efektu [Krwawienie])  
 - Gdy licznik efektu [Krwawienie] spadnie w ten sposób do 0, [Krwawienie] znika  
 - Jeśli sojusznik to \<Krwiopijca>: [Krwawienie] (licznik dodatkowo -2)  
[Po wygranym starciu] Zyskuje: [Kwitnący Cierń] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 1*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 2*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Cierń Twardej Krwi

*od ulepszenia 2; posiadane 3× Żądza, posiadane 2× Zazdrość*

Za każdym razem, gdy sojusznik (poza sobą) otrzymuje obrażenia od efektu [Krwawienie] lub zużywa [Krwawa Uczta], jednostka zyskuje: [Kwitnący Cierń] 1 (maks. 3 razy na turę)  
Odzyskuje HP równe 20% obrażeń zadanych umiejętnościami podstawowymi (maks. 10 na umiejętność)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 4*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Cierń Twardej Krwi

*od ulepszenia 4; posiadane 3× Żądza, posiadane 2× Zazdrość*

Za każdym razem, gdy sojusznik (poza sobą) otrzymuje obrażenia od efektu [Krwawienie] lub zużywa [Krwawa Uczta], jednostka zyskuje: [Kwitnący Cierń] 1 (maks. 5 razy na turę)  
Odzyskuje HP równe 20% obrażeń zadanych umiejętnościami podstawowymi (maks. 10 na umiejętność)  
- Przy pełnym HP nadmiar leczenia odzyskuje 1 sojusznik z najniższym procentem HP

#### Pasywka wsparcia: “Rozkwitnij krwią…”

*od ulepszenia 3; posiadane 3× Żądza, posiadane 3× Zazdrość*

Na koniec tury moc efektu [Krwawienie] u 1 sojusznika z najwyższą mocą efektu [Krwawienie] maleje (maks. o 6); nakłada: [Kwitnący Cierń] w liczbie (utracona moc Krwawienia / 2) (z zaokrągleniem w dół)

#### Kwestie

- **Pozyskanie Tożsamości:** Witamy na Karnawale La Manchalandu. …Czy zechcesz dołączyć do niekończącej się parady?
- **Poranne powitanie:** Hm… Przychodzić tak wcześnie to nieelegancko. Słońce szkodzi cerze. Wiesz przecież. …O tym planie porozmawiamy trochę później. Myśleć o Ojcu od samego rana to ponad moje siły.
- **Popołudniowe powitanie:** No tak. Pora szykować się do parady. …Nie, ja nie jem. Jeśli od południa będę skubać batoniki z krwi… nie, sama myśl, że mamy się nimi utrzymywać przy życiu… już tego nie zniosę.
- **Wieczorne powitanie:** Stać w najjaśniejszym miejscu w żarze tej nocy… to rzecz oczywista, a zarazem pusta. Tak naprawdę ja też jestem tylko uwięziona w szeregu. …Ale kiedy już popełnię ten wielki grzech, i ten niekończący się krąg się skończy.
- **Rozmowa 1:** …Ach, przepraszam. To tak oczywiste, że nigdy się nad tym nie zastanawiałam. Wyobrazić sobie paradę beze mnie… …Gdyby tylko Ojciec wrócił cały i zdrowy z tym hełmem, może wtedy by się to skończyło.
- **Rozmowa 2:** Zanim zostałam Krwiopijcą… cóż, nie bardzo pamiętam. …Może trochę się ucieszyłam, że ta uroda będzie moja na wieczność. Wtedy pewnie nie wiedziałam, że słowo “wieczność” może smakować nie tylko słodko.
- **Rozmowa 3:** Boję się… najbardziej boję się tego, że nie zapanuję nad żądzą krwi i stoczę się w obrzydliwość. Zgadzam się, że bez batoników z krwi nie wykarmimy wszystkich krewniaków, ale gdyby Ojciec od początku… haa, zostawmy ten temat.
- **Rozmowa po synchronizacji 1:** Spójrz na ten krwawy deszcz, czyż nie jest piękny? Ani wirujące konfetti, ani fajerwerki haftujące nocne niebo nie zachwycą tak jak on. …Zasmuciliśmy Ojca, ale w końcu dzięki temu wszyscy jesteśmy szczęśliwi. Prawda?
- **Rozmowa po synchronizacji 2:** Proboszcz mówi, że cierpliwe znoszenie bólu to cnota… ale moja cnota to piękno. I chcę, żeby moi krewniacy… i ich dzieci też zawsze byli piękni. Dlatego… mam zamiar z tym skończyć.
- **Bezczynność:** Trwający wiecznie…♬ karnawał błogosławieństwa…♬
- **Synchronizacja:** Dzisiejsza parada będzie trochę inna… bo zaczyna się prawdziwy Karnawał.
- **Wybór do składu:** …Niech będzie.
- **Wejście na etap:** Pora zakosztować krwi.
- **Wybór w walce:** W trakcie parady lepiej mnie nie zagadywać, prawda?
- **Rozpoczęcie ataku:** Z godnością.
- **Przełamanie wroga:** …Obrzydliwe.
- **Przełamanie:** Ach… ha, ha.
- **Pokonanie wroga:** Śliczna ta twoja krwawa fontanna.
- **Własna śmierć:** Czy to… wreszcie koniec…
- **Udana próba:** Takie rzeczy zlecaj Balwierzowi albo Proboszczowi.
- **Nieudana próba:** …Chwileczkę. Spróbuję jeszcze raz.
- **Zwycięstwo:** Kolejny dzień za nami. Jutro… będzie tak samo. Bez wzlotów i upadków, tylko niekończące się krążenie w kółko… dzień za dniem.
- **Zwycięstwo EX CLEAR:** Krwawa fontanna wystrzeliła wyżej niż fajerwerki. Ach, nie. Nie wolno się tak głośno śmiać. Nie stracić urody i… godności Drugiej krewniaczki.
- **Porażka:** …Może to i dobrze. Czasem chciałam, żeby ktoś wreszcie zakończył paradę. Odpocznę… chwilę.

### 000 Wataha Heishou - Gałąź Si — Rodion
Season 6: Zàng Huā Yín · Heishou, Wataha Heishou - Gałąź Si, H Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 6: Zàng Huā Yín                                                     |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Rozerwanie, Oddech                                                         |
| Data aktualizacji         | 20250515                                                                   |

#### Umiejętność 1 (×3): Wężowy błysk

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Zazdrość | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu wynosi co najmniej 10: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu krytycznym] Jeśli jednostka ma efekt [Wężowe Ramię], nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* [Przy użyciu] Za każde 10 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu krytycznym] Jeśli jednostka ma efekt [Wężowe Ramię], nakłada: [Rozerwanie] 2

#### Umiejętność 2 (×2): Wężowy kieł

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Obżarstwo | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu wynosi co najmniej 10: moc monety +1  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Jeśli [Oddech] wynosi co najmniej 30, zużywa: [Oddech] 10, by ponownie użyć monety (maks. 1 raz)  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

*Od ulepszenia 4:* [Przy użyciu] Za każde 10 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Jeśli [Oddech] wynosi co najmniej 30, zużywa: [Oddech] 10, by ponownie użyć monety (maks. 1 raz)  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]  
Moneta 3: [Przy trafieniu krytycznym] Zyskuje: [Wężowe Ramię] 1

#### Umiejętność 3 (×1): Śmiertelna nawała węża

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          4 |         +4 |      3 |           +5 |    3 |
|          4 | Przygnębienie | Przebicie |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
[Przy użyciu] Jeśli suma mocy efektu [Oddech] na sobie i efektu [Rozerwanie] głównego celu wynosi co najmniej 10: moc monety +1  
[Przy użyciu] Siła starcia rośnie o wartość efektu [Wężowe Ramię] na sobie  
[Przy użyciu] Zyskuje: [Wężowe Ramię] 3  
[Po wygranym starciu] Nakłada na wszystkie cele: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu krytycznym] [Wyrok [Jad]] celu: -1  
Moneta 3: [Przy trafieniu krytycznym] Ponowne użycie tej monety: 1 raz (2 razy na umiejętność)

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
[Przy użyciu] Za każde 10 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] głównego celu: moc monety +1 (maks. 2)  
[Przy użyciu] Siła starcia rośnie o wartość efektu [Wężowe Ramię] na sobie  
[Przy użyciu] Zyskuje: [Wężowe Ramię] 3  
[Po wygranym starciu] Nakłada na wszystkie cele: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Oddech] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu krytycznym] [Wyrok [Jad]] celu: -1  
Moneta 3: [Przy trafieniu krytycznym] Ponowne użycie tej monety: 1 raz (2 razy na umiejętność)

#### Obrona: Kopnięcie z obrotu

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |          2 |         +8 |      1 |           +0 |    1 |
|          4 | Obżarstwo | obrona: blok |          3 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje na następną turę: [Wężowe Ramię] 3  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje na następną turę: [Wężowe Ramię] 3  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 10: moc monety +1  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Mutacja Heishou [Si]

*od ulepszenia 2; posiadane 5× Obżarstwo*

Jeśli jednostka ma efekt [Wężowe Ramię], zadawane obrażenia +5%  
Jeśli cel ma efekt [Wyrok [Jad]], zadawane obrażenia +5%

#### Pasywka wsparcia: Jad we krwi

*od ulepszenia 3; posiadane 4× Obżarstwo*

Gdy 1 najszybszy sojusznik zada wrogowi obrażenia od efektu [Rozerwanie], nakłada na następną turę: [Spadek Poziomu Ataku] 1, [Spadek Poziomu Obrony] 1 (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Zrobiłam każde zadanie… byłam wierna do końca… więc czemu… nie ja?
- **Poranne powitanie:** Już jasno, trzeba iść z meldunkiem do pana. Hi, hi, znowu mnie pewnie obsypie pochwałami, co?
- **Popołudniowe powitanie:** Odkąd łyknęłam pigułkę Si, wszystko smakuje jak woda… Ale jedzenie, które fajnie chrupie, chyba dalej mnie cieszy.
- **Wieczorne powitanie:** Ja tam lubię noc. Zadań jest od groma, a jak jeszcze przypadkiem odeprzesz napaść wroga… nie ma lepszej okazji, żeby wpaść w oko komuś wysoko postawionemu~
- **Rozmowa 1:** Wiesz co? Jak komuś zostało dużo praw własności do Heishou i się z nich zrzeknie albo zapłaci równowartość… może uwolnić z Heishou jednego członka. Wyrwać go z tej czarnej bestii bez twarzy…
- **Rozmowa 2:** Heishou są wierni panu, nie człowiekowi. Słyszałam to do znudzenia. Tylko że… żeby zrzucić skórę i bardziej zabłysnąć… trzeba być wiernym człowiekowi. Tylko wtedy ktoś mnie zauważy i wyciągnie.
- **Rozmowa 3:** Obrzydliwe i szkaradne, co? Z czasem zmieni się jeszcze bardziej. Pomału stanę się jak inne węże, jak inni Heishou, nieczuła na wszystko.
- **Rozmowa po synchronizacji 1:** N-nic mi nie jest. Przemyślałam to w nocy i lepiej zostać w Heishou. Jak cię wybiorą i odejdziesz, to i tak wplączesz się w jakieś intrygi i umrzesz młodo, mówię ci. Zresztą tamten pan był do niczego. Szkoda mnie było… dla niego.
- **Rozmowa po synchronizacji 2:** Kandydaci na głowę rodu chyba myślą, że są najnieszczęśliwsi. Urodzili się w wielkich domach, chodzą w jedwabiach, jedzą do syta, co chcą, i co w tym takiego nieszczęśliwego? To, że codziennie ktoś czyha na twoje życie, ludzie z Zaułków w łachmanach i z pustym brzuchem mają tak samo.
- **Bezczynność:** To osiemdziesiąte… Jeszcze trochę i koniec z życiem bestii.
- **Synchronizacja:** Widziałeś? Pewnie nie… Wygięty wąż jest szybszy niż dźwięk.
- **Wybór do składu:** Czekaj! Na to zadanie pójdę ja. Może być?
- **Wejście na etap:** Do takich zadań z wszystkich węży najlepsza jestem ja~
- **Wybór w walce:** Wołałeś, panie? Jak czegoś trzeba, mów śmiało.
- **Rozpoczęcie ataku:** Capnijmy go za gardło.
- **Przełamanie wroga:** Ojej, zaskoczony?
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Same dziury w obronie.
- **Własna śmierć:** Ja… po co… przez cały czas… mojemu panu…
- **Udana próba:** Widziałeś? Takie rzeczy wychodzą mi lepiej niż innym wężom.
- **Nieudana próba:** To… drobna pomyłka. Następnym razem na pewno się uda.
- **Zwycięstwo:** Świetnie. To już ponad dziewięćdziesiąt udanych zadań. Spełniłam też wszystkie dodatkowe prośby… Może teraz pan uzna mnie za ważną zaufaną?
- **Zwycięstwo EX CLEAR:** Nie zapomniałeś chyba, co mi ostatnio obiecałeś, panie? No wiesz~ że jak wykonam sto zadań… Panie? Chyba nie zużyłeś już wszystkich praw własności…? To niemożliwe… Nie tak się umawialiśmy!
- **Porażka:** …Ten pan też jest do niczego. No tak. Od początku nie zapowiadał się najlepiej. Wystarczy się podlizać następnemu. A wtedy kiedyś…

### 000 Lobotomy E.G.O:: Miecz Hartowany Łzami — Rodion
Walpurgisnacht - VI · Centrala Lobotomy, Ekwipunek E.G.O, L Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - VI                                                        |
| HP                        | 90 (+3,14 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Ładunek, Zatonięcie                                                        |
| Data aktualizacji         | 20250717                                                                   |

#### Umiejętność 1 (×3): Azyl rycerza

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          3 |         +4 |      2 |           +1 |    1 |
|          3 | Przygnębienie | Przebicie |          4 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2

*Od ulepszenia 2:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Jeśli [Strzegący Miecz] wynosi co najmniej 3: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2  
- Za każde 2 pkt efektu [Strzegący Miecz]: [Głębokie Łzy] dodatkowo 1 (maks. 2)

#### Umiejętność 2 (×2): Mocą sprawiedliwości

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zazdrość | Przebicie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +15%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3

*Od ulepszenia 2:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +15%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3  
- Za każde 2 pkt efektu [Strzegący Miecz]: [Głębokie Łzy] dodatkowo 1 (maks. 2)

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Za każde 2 pkt efektu [Strzegący Miecz]: siła starcia +1 (maks. 2)  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +15%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3  
- Zyskuje dodatkowo: [Głębokie Łzy] w ilości wartości efektu [Strzegący Miecz] (maks. 5)

#### Umiejętność 3 (×1): Arcana Pierce

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          4 |         +4 |      3 |           +3 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Za każde 2 pkt efektu [Strzegący Miecz]: siła starcia +1 (maks. 2)  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 10, zużywa: [Głębokie Łzy] (maks. 20)  
- Obrażenia rosną o (zużyta wartość x 1,5)%  
[Po ataku] Jeśli cel ginie, zyskuje: [Głębokie Łzy] w ilości połowy wartości efektu [Głębokie Łzy] zużytego tą umiejętnością  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] w ilości wartości efektu [Strzegący Miecz] (maks. 3)

*Od ulepszenia 4:* Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
Za każde 1 pkt efektu [Strzegący Miecz]: siła starcia +1 (maks. 5)  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 10, zużywa: [Głębokie Łzy] (maks. 20)  
- Obrażenia rosną o (zużyta wartość x 1,5)%  
- Za każde 5 zużytych pkt moc bazowa +1  
[Po ataku] Jeśli cel ginie, zyskuje: [Głębokie Łzy] w ilości połowy wartości efektu [Głębokie Łzy] zużytego tą umiejętnością  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 3: Jeśli efekt [Hartowanie Łzami] jest obecny lub zużyty przy tej monecie: obrażenia +20%  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] w ilości wartości efektu [Strzegący Miecz] (maks. 5)

#### Umiejętność 4 (×0): Wyblakła wiara

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          8 |         −4 |      2 |           +3 |    1 |
|          3 | Przygnębienie | Przebicie |         10 |         −4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2

*Od ulepszenia 2:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2

*Od ulepszenia 4:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Traci 7 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 2  
- Za każde 2 pkt efektu [Przeszywający Miecz] posiadane na początku walki: [Głębokie Łzy] dodatkowo 1 (maks. 2)

#### Umiejętność 5 (×0): Mieczem hartowanym łzami

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |         12 |         −4 |      3 |           +4 |    1 |
|          3 | Zazdrość | Przebicie |         16 |         −4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Traci 10 pkt Poczytalności  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +20%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3

*Od ulepszenia 2:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Traci 10 pkt Poczytalności  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +20%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3  
- Za każde 2 pkt efektu [Przeszywający Miecz] posiadane na początku walki: [Głębokie Łzy] dodatkowo 1 (maks. 2)

*Od ulepszenia 4:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 3)  
[Przy użyciu] Traci 10 pkt Poczytalności  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 15, zużywa: [Głębokie Łzy] 5, by zyskać obrażenia +20%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2, [Zatonięcie] (licznik +2)  
Moneta 3: [Przy trafieniu] Zyskuje: [Głębokie Łzy] 3  
- Zyskuje dodatkowo: [Głębokie Łzy] w ilości wartości efektu [Przeszywający Miecz] posiadanego na początku walki (maks. 5)

#### Umiejętność 6 (×0): Arcana: Tear and Pierce

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |         18 |         −6 |      3 |           +5 |    1 |
|          4 | Pycha  | Przebicie |         20 |         −5 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Traci 15 pkt Poczytalności  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 10, zużywa: [Głębokie Łzy] (maks. 20)  
- Obrażenia rosną o (zużyta wartość x 3)%  
[Po ataku] Jeśli cel ginie, zyskuje: [Głębokie Łzy] w ilości połowy wartości efektu [Głębokie Łzy] zużytego tą umiejętnością  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 3 (1 raz na umiejętność)  
Moneta 3: [Przy trafieniu] Jeśli przy tej monecie zużyto efekt [Hartowanie Łzami]: ponowne użycie monety 1 raz (1 raz na turę)

*Od ulepszenia 4:* Za każde 3 pkt efektu [Zatonięcie] celu: moc końcowa +1 (maks. 4)  
[Przy użyciu] Traci 15 pkt Poczytalności  
[Przy użyciu] Jeśli [Głębokie Łzy] wynosi co najmniej 10, zużywa: [Głębokie Łzy] (maks. 20)  
- Obrażenia rosną o (zużyta wartość x 3)%  
- Za każde 5 zużytych pkt moc bazowa +1  
[Po ataku] Jeśli cel ginie, zyskuje: [Głębokie Łzy] w ilości połowy wartości efektu [Głębokie Łzy] zużytego tą umiejętnością  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +4)  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 5 (1 raz na umiejętność)  
Moneta 3: [Przy trafieniu] Jeśli przy tej monecie zużyto efekt [Hartowanie Łzami]: ponowne użycie monety 1 raz (1 raz na turę)

#### Obrona: Wiara rycerza

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: blok |          3 |         +7 |      1 |           +1 |    1 |
|          4 | Przygnębienie | obrona: blok |          3 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje Tarczę równą (Poczytalność / 5)% maks. HP (1 raz na turę)  
[Przy użyciu] Zyskuje: [Głębokie Łzy] 3 (2 razy na turę)  
[Na koniec tury] Jeśli [Hartowanie Łzami] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [Hartowanie Łzami] 1 (1 raz na turę)  
- Jeśli efekt [Hartowanie Łzami] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] Za każde 2 pkt efektu [Strzegący Miecz]: moc monety +1 (maks. 2)  
[Na początku walki] Zyskuje Tarczę równą (Poczytalność / 3)% maks. HP (1 raz na turę)  
[Przy użyciu] Zyskuje: [Głębokie Łzy] 5 (2 razy na turę)  
[Na koniec tury] Jeśli [Hartowanie Łzami] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [Hartowanie Łzami] 1 (1 raz na turę)  
- Jeśli efekt [Hartowanie Łzami] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]

#### Obrona: Wytarta Duma

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |         10 |         −4 |      2 |           +2 |    1 |
|          4 | Przygnębienie | obrona: kontra |         12 |         −4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] Zyskuje: [Głębokie Łzy] 3 (2 razy na turę)  
[Na koniec tury] Jeśli [Hartowanie Łzami] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [Hartowanie Łzami] 1 (1 raz na turę)  
- Jeśli efekt [Hartowanie Łzami] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Za każde 2 pkt efektu [Przeszywający Miecz]: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Głębokie Łzy] 5 (2 razy na turę)  
[Na koniec tury] Jeśli [Hartowanie Łzami] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [Hartowanie Łzami] 1 (1 raz na turę)  
- Jeśli efekt [Hartowanie Łzami] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

#### Pasywka bojowa: Miecz Hartowany Łzami - !UWAGA: PRZEKROCZONO PRÓG SYNCHRONIZACJI E.G.O!

*od ulepszenia 1*

Jeśli na początku tury Poczytalność wynosi co najmniej 0, zyskuje: [Błogosławieństwo]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami dodatnimi  
  
Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje: [Rozpacz]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami ujemnymi  
  
Zamiast licznika efektu [Ładunek] zyskuje: [Głębokie Łzy]  
- Moc efektu [Ładunek] nie wpływa na efekt [Głębokie Łzy]

#### Pasywka bojowa: Szepty zdradzonego rycerza

*od ulepszenia 1*

Następujące efekty nie obniżają Poczytalności poniżej -40  
- Spadek Poczytalności od własnych umiejętności podstawowych  
- Spadek Poczytalności od pasywek wsparcia sojuszników  
- Spadek Poczytalności od efektu [Hartowanie Łzami]  
- Spadek Poczytalności od własnych warunków po śmierci sojusznika  
  
Gdy w tej walce obrażenia obniżyłyby Poczytalność do -45, w tej turze pozostaje ona na -44 (1 raz na walkę)  
(※ Dotyczy tylko obrażeń Poczytalności; nie działa, gdy Poczytalność się zmienia lub jest zużywana, np. przy umiejętności E.G.O)

#### Pasywka bojowa: Rozbić, rozedrzeć, przebić

*od ulepszenia 1*

Jeśli jednostka ma efekt [Przeszywający Miecz], przed trafieniem wroga podstawową umiejętnością ataku zużywa: [Przeszywający Miecz] 1 i nakłada: [Zatonięcie] 1  
- Jeśli przed trafieniem ostatnią monetą ostatniej w tej turze podstawowej umiejętności ataku zostało co najmniej 2 pkt efektu [Przeszywający Miecz], zużywa wszystkie i nakłada: [Zatonięcie] w tej ilości  
  
Jeśli jednostka ma 3 pkt efektu [Hartowanie Łzami], przed trafieniem wroga ostatnią monetą podstawowej umiejętności ataku zużywa cały efekt [Hartowanie Łzami], nakłada: [Zatonięcie] 3 i [Zatonięcie] (licznik +3), a obrażenia tej monety +50%  
- Jeśli ten efekt zadziała i na koniec tury Poczytalność jest poniżej 0, wraca do 0 (Panika lub Korozja E.G.O ustępuje). Potem odzyskuje 30 pkt Poczytalności

#### Pasywka bojowa: Miecz Hartowany Łzami - !UWAGA: PRZEKROCZONO PRÓG SYNCHRONIZACJI E.G.O!

*od ulepszenia 2*

Jeśli na początku tury Poczytalność wynosi co najmniej 0, zyskuje: [Błogosławieństwo]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami dodatnimi  
  
Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje: [Rozpacz]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami ujemnymi  
  
Zamiast licznika efektu [Ładunek] zyskuje: [Głębokie Łzy]  
- Moc efektu [Ładunek] nie wpływa na efekt [Głębokie Łzy]

#### Pasywka bojowa: Szepty zdradzonego rycerza

*od ulepszenia 2*

Następujące efekty nie obniżają Poczytalności poniżej -40  
- Spadek Poczytalności od własnych umiejętności podstawowych  
- Spadek Poczytalności od pasywek wsparcia sojuszników  
- Spadek Poczytalności od efektu [Hartowanie Łzami]  
- Spadek Poczytalności od własnych warunków po śmierci sojusznika  
  
Gdy w tej walce obrażenia obniżyłyby Poczytalność do -45, w tej turze pozostaje ona na -44 (1 raz na walkę)  
(※ Dotyczy tylko obrażeń Poczytalności; nie działa, gdy Poczytalność się zmienia lub jest zużywana, np. przy umiejętności E.G.O)

#### Pasywka bojowa: Rozbić, rozedrzeć, przebić

*od ulepszenia 2*

Jeśli jednostka ma efekt [Przeszywający Miecz], przed trafieniem wroga podstawową umiejętnością ataku zużywa: [Przeszywający Miecz] 1 i nakłada: [Zatonięcie] 1  
- Jeśli przed trafieniem ostatnią monetą ostatniej w tej turze podstawowej umiejętności ataku zostało co najmniej 2 pkt efektu [Przeszywający Miecz], zużywa wszystkie i nakłada: [Zatonięcie] w tej ilości  
  
Jeśli jednostka ma 3 pkt efektu [Hartowanie Łzami], przed trafieniem wroga ostatnią monetą podstawowej umiejętności ataku zużywa cały efekt [Hartowanie Łzami], nakłada: [Zatonięcie] 3 i [Zatonięcie] (licznik +3), a obrażenia tej monety +50%  
- Jeśli ten efekt zadziała i na koniec tury Poczytalność jest poniżej 0, wraca do 0 (Panika lub Korozja E.G.O ustępuje). Potem odzyskuje 30 pkt Poczytalności

#### Pasywka bojowa: Magiczna dziewczyna sprawiedliwości / Rycerz Rozpaczy

*od ulepszenia 2; posiadane 3× Przygnębienie, posiadane 3× Pycha*

Gdy działa efekt [Błogosławieństwo]:  
- Obrażenia HP otrzymywane od ataków -(Poczytalność / 2)% (maks. 20%)  
  
Gdy działa efekt [Rozpacz]:  
- Obrażenia zadawane podstawowymi umiejętnościami +(-Poczytalność / 2)% (maks. 20%)

#### Pasywka bojowa: Miecz Hartowany Łzami - !UWAGA: PRZEKROCZONO PRÓG SYNCHRONIZACJI E.G.O!

*od ulepszenia 4*

Jeśli na początku tury Poczytalność wynosi co najmniej 0, zyskuje: [Błogosławieństwo]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami dodatnimi  
  
Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje: [Rozpacz]  
- Używane umiejętności podstawowe działają jak umiejętności z monetami ujemnymi  
  
Zamiast licznika efektu [Ładunek] zyskuje: [Głębokie Łzy]  
- Moc efektu [Ładunek] nie wpływa na efekt [Głębokie Łzy]

#### Pasywka bojowa: Szepty zdradzonego rycerza

*od ulepszenia 4*

Następujące efekty nie obniżają Poczytalności poniżej -40  
- Spadek Poczytalności od własnych umiejętności podstawowych  
- Spadek Poczytalności od pasywek wsparcia sojuszników  
- Spadek Poczytalności od efektu [Hartowanie Łzami]  
- Spadek Poczytalności od własnych warunków po śmierci sojusznika  
  
Gdy w tej walce obrażenia obniżyłyby Poczytalność do -45, w tej turze pozostaje ona na -44 (1 raz na walkę)  
(※ Dotyczy tylko obrażeń Poczytalności; nie działa, gdy Poczytalność się zmienia lub jest zużywana, np. przy umiejętności E.G.O)

#### Pasywka bojowa: Rozbić, rozedrzeć, przebić

*od ulepszenia 4*

Jeśli jednostka ma efekt [Przeszywający Miecz], przed trafieniem wroga podstawową umiejętnością ataku zużywa: [Przeszywający Miecz] 1 i nakłada: [Zatonięcie] 1  
- Jeśli przed trafieniem ostatnią monetą ostatniej w tej turze podstawowej umiejętności ataku zostało co najmniej 2 pkt efektu [Przeszywający Miecz], zużywa wszystkie i nakłada: [Zatonięcie] w tej ilości  
  
Jeśli jednostka ma 3 pkt efektu [Hartowanie Łzami], przed trafieniem wroga ostatnią monetą podstawowej umiejętności ataku zużywa cały efekt [Hartowanie Łzami], nakłada: [Zatonięcie] 3 i [Zatonięcie] (licznik +3), a obrażenia tej monety +50%  
- Jeśli ten efekt zadziała i na koniec tury Poczytalność jest poniżej 0, wraca do 0 (Panika lub Korozja E.G.O ustępuje). Potem odzyskuje 30 pkt Poczytalności

#### Pasywka bojowa: Magiczna dziewczyna sprawiedliwości / Rycerz Rozpaczy

*od ulepszenia 4; posiadane 3× Przygnębienie, posiadane 3× Pycha*

Gdy działa efekt [Błogosławieństwo]:  
- Obrażenia HP otrzymywane od ataków -(Poczytalność / 2)% (maks. 20%)  
- Jeśli na początku walki [Strzegący Miecz] wynosi co najmniej 3, zyskuje: [Ochrona] 1  
- Jeśli na początku walki [Strzegący Miecz] wynosi 5, zamiast tego zyskuje: [Ochrona] 2, [Wzrost Siły Starcia] 1  
  
Gdy działa efekt [Rozpacz]:  
- Obrażenia zadawane podstawowymi umiejętnościami +(-Poczytalność / 2)% (maks. 20%)  
- Jeśli na początku walki [Przeszywający Miecz] wynosi co najmniej 3, zyskuje: [Wzrost Obrażeń] 1  
- Jeśli na początku walki [Przeszywający Miecz] wynosi 5, zamiast tego zyskuje: [Wzrost Obrażeń] 2, [Wzrost Mocy] 1

#### Pasywka wsparcia: Dla wszystkich, którzy rozpaczają…

*od ulepszenia 3; posiadane 5× Przygnębienie*

Na początku walki działa na sojusznika o najwcześniejszej pozycji w składzie  
  
Przy Poczytalności -15 lub niższej: moc końcowa umiejętności z monetami ujemnymi +1

#### Pasywka wsparcia: Dla wszystkich, którzy rozpaczają…

*od ulepszenia 4; posiadane 5× Przygnębienie*

Na początku walki działa na sojusznika o najwcześniejszej pozycji w składzie  
  
Przy Poczytalności -15 lub niższej: moc końcowa umiejętności z monetami ujemnymi +1  
Przy Poczytalności -30 lub niższej: zamiast tego moc końcowa umiejętności z monetami ujemnymi +1, obrażenia +15%

#### Kwestie

- **Pozyskanie Tożsamości:** Została mi tylko nędzna duma, że to ja pierwsza się tobą opiekowałam… a i tak wybierasz… tamtego?
- **Poranne powitanie:** Ach… to już ta pora? Przepraszam, znowu wkuwałam, jak się opiekować Anomaliami klasy WAW, i nawet nie zauważyłam, że minęła noc. …Zaraz cię zmienię.
- **Popołudniowe powitanie:** W Zespole Socjalnym każdy je, kiedy chce. Nie musicie mi się meldować, idźcie spokojnie na obiad. Mnie… wystarczy jakaś kanapka. Za dużo myślę, nie mam apetytu.
- **Wieczorne powitanie:** Wyglądam ostatnio na przygnębioną? Nie. To pewnie dlatego, że na chwilę przesiąkłam tym sprzętem E.G.O… Albo po prostu noc mnie rozkleja. No… pewnie tak.
- **Rozmowa 1:** Opieka nad O-01-73? Hm… Zajmuje się nią ktoś inny z zespołu. On pewnie wie więcej, nie? Ja… ostatnio w ogóle się tą Anomalią nie zajmowałam.
- **Rozmowa 2:** Wiesz, ci rycerze. To chyba strasznie smutny fach. Przestrzegać Bożych praw, być mężnym, a przy tym strzec sprawiedliwości… Aż tu nagle przychodzi taka myśl. A jeśli wszystko, co robiłam, tak naprawdę niczego porządnie nie obroniło? To po co ja w ogóle… jestem na tym świecie?
- **Rozmowa 3:** Czasem tak sobie myślę. Że dostałam ten sprzęt E.G.O nie dlatego, że ktoś docenił moje umiejętności… tylko po prostu dlatego, że długo tu przeżyłam. Analiza stanu emocjonalnego zgodnie z metodą opieki, procedura stosowania teorii poznawczej, wszystko odhaczone. A i tak mnie nie wybrała, więc…
- **Rozmowa po synchronizacji 1:** No tak… w końcu ten dzieciak zginął. To pewnie nie twoja wina. Ale ty i tak tulisz całą rozpacz świata i tak wyjesz. …To ja się tobą najpierw opiekowałam, więc teraz to ja muszę to załatwić. Chodź… wracamy, O-01-73.
- **Rozmowa po synchronizacji 2:** Miecze, które wykułaś ze swoich łez, te dziesiątki ostrzy… ranią wszystkich pracowników. Naprawdę… byle nie ten dzieciak, którego wybrałaś, a reszta może zginąć? To ma być… rycerz? Przecież mówiłaś, że rycerz nie płacze.
- **Bezczynność:** …Hę? A, nie, nic. Czasem tak mam. Niby nic, a chandra…
- **Synchronizacja:** Stawię ci czoła. Łzami i gwiazdozbiorami, które z ciebie wydobyliśmy. Wszystko jedno, czy mnie wybrałaś, czy nie. Muszę wykonać polecenie Kierownika.
- **Wybór do składu:** Potrzebna pomoc Zespołu Socjalnego?
- **Wejście na etap:** Korozja E.G.O… w normie. …Chyba.
- **Wybór w walce:** Hm… pogadamy później? Teraz mam trochę kiepski nastrój.
- **Rozpoczęcie ataku:** Ostro… i celnie.
- **Przełamanie wroga:** …Ciebie też ktoś pewnie kiedyś kochał.
- **Przełamanie:** Przysięgałam chronić, a…
- **Pokonanie wroga:** …Ja też mam wiele do obrony.
- **Własna śmierć:** Nie… budź mnie… Chcę tak… zasnąć.
- **Udana próba:** No, widzisz? Jak mi zaufasz… nie zawiodę.
- **Nieudana próba:** Ach… trzeba było w ogóle nie próbować. Znowu tak…
- **Zwycięstwo:** No i dobrze. Posprzątajmy tu i chodźmy wesprzeć inny korytarz. Raport z tłumienia… zostawiam wam. Ja chcę trochę odpocząć. Ha, ha.
- **Zwycięstwo EX CLEAR:** …Chyba też jestem dużo lepsza niż kiedyś. A skoro o tym mowa… tamtej Anomalii nie został już nikt, komu dała błogosławieństwo, prawda? …Może znowu dadzą mi się nią opiekować?
- **Porażka:** Niczego nie umiem zrobić porządnie… w końcu niczego nie obronię. Lepiej już, lepiej… mnie zlikwidujcie… żebym nigdy więcej nie chwyciła miecza.

### 000 Zespół Reniferów 4. Stada R Corp. — Rodion
Standard · R Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 86 (+2,4 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 35%                                                                  |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Ładunek, Zatonięcie                                                        |
| Data aktualizacji         | 20251218                                                                   |

#### Umiejętność 1 (×3): Energetyczny cios - ‘To za to, że kazaliście nam pracować w święta!’

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Przygnębienie | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1

*Od ulepszenia 2:* Jeśli licznik efektu [Ładunek] wynosi co najmniej 5: moc monety +1  
[Po przegranym starciu] Zyskuje: [Zatonięcie] 4, [Ładunek] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 4:* Za każdy punkt efektu [Ładunek]: obrażenia +12,5% (maks. 50%)  
Jeśli [Ładunek] wynosi co najmniej 2: moc monety +1  
Jeśli licznik efektu [Ładunek] wynosi co najmniej 5: moc monety +1  
[Po przegranym starciu] Zyskuje: [Zatonięcie] 4, [Ładunek] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)

#### Umiejętność 2 (×2): Skupienie - ‘Wybuchnij świątecznymi kolorami!’

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +4 |      2 |           +2 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1, [Zatonięcie] (licznik +1)

*Od ulepszenia 2:* Za każde 5 pkt licznika efektu [Ładunek]: moc monety +1 (maks. 2)  
[Po przegranym starciu] Zyskuje: [Zatonięcie] 5, [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2, [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +3)  
Moneta 2: [Przy trafieniu] Jeśli licznik efektu [Ładunek] jest mniejszy niż 8, zyskuje: [Zatonięcie] 5 i [Ładunek] (licznik +4) (1 raz na turę)

*Od ulepszenia 4:* Za każdy punkt efektu [Ładunek]: obrażenia +15% (maks. 60%)  
Za każde 5 pkt licznika efektu [Ładunek]: moc monety +1 (maks. 2)  
[Po przegranym starciu] Zyskuje: [Zatonięcie] 5, [Ładunek] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2, [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +6)  
Moneta 2: [Przy trafieniu] Jeśli licznik efektu [Ładunek] jest mniejszy niż 8, zyskuje: [Zatonięcie] 5 i [Ładunek] (licznik +4) (1 raz na turę)  
Moneta 2: [Przy trafieniu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 8, zużywa 4 pkt i nakłada na następną turę: [Podatność na Uderzenie] 1 (1 raz na turę)

#### Umiejętność 3 (×1): Bicz umysłu - ‘Ahaha… Patrzcie, wszyscy jesteśmy świątecznymi fajerwerkami!’

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          3 |         +2 |      4 |           +3 |    1 |
|          4 | Gniew  | Uderzenie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Za każdy punkt efektu [Ładunek]: obrażenia +5% (maks. 20%)  
[Przy użyciu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 5, ale mniej niż 10:  
- Zyskuje: [Zatonięcie] 5, [Ładunek] (licznik +5)  
- Ta umiejętność zyskuje: [Na oślep], [Rozproszony Ostrzał]; waga ataku +1  
- [Przed użyciem] Jeśli [Ładunek] wynosi co najmniej 3, efekt [Na oślep] nie działa  
[Przy użyciu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 10, zużywa cały licznik efektu [Ładunek],  
- moc monety +1  
- za każdy punkt zużytego licznika efektu [Ładunek] powyżej 10 obrażenia +6% (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 4: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 4: [Przy trafieniu] Zadaje obrażenia przełamania równe 5% zadanych obrażeń

*Od ulepszenia 4:* Za każdy punkt efektu [Ładunek]: obrażenia +10% (maks. 40%)  
[Przy użyciu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 5, ale mniej niż 10:  
- Zyskuje: [Zatonięcie] 5, [Ładunek] (licznik +5)  
- Ta umiejętność zyskuje: [Na oślep], [Rozproszony Ostrzał]; waga ataku +1  
- [Przed użyciem] Jeśli [Ładunek] wynosi co najmniej 3, efekt [Na oślep] nie działa  
[Przy użyciu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 10, zużywa cały licznik efektu [Ładunek],  
- moc monety +2  
- za każdy punkt zużytego licznika efektu [Ładunek] powyżej 10 obrażenia +12% (maks. 60%)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 1: - Jeśli [Ładunek] wynosi co najmniej 3, zamiast tego zadaje obrażenia przełamania równe 20% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Zadaje obrażenia przełamania równe 10% zadanych obrażeń  
Moneta 4: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 4: [Przy trafieniu] Zadaje obrażenia przełamania równe 5% zadanych obrażeń

#### Obrona: Kondensacja energii - ‘Haha! Wszyscy błyszczą i lśnią!’

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          8 |         +5 |      1 |           +2 |    1 |
|          4 | Zazdrość | obrona: blok |         10 |         +5 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Ładunek] (licznik +3) (1 raz na turę)

*Od ulepszenia 4:* [Przy użyciu] Jeśli licznik efektu [Ładunek] wynosi co najmniej 5: moc bazowa +2  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +3) (2 razy na turę)

#### Pasywka bojowa: Świątecznie przystrojone poroże

*od ulepszenia 2; posiadane 2× Przygnębienie, posiadane 2× Zazdrość*

Za każde łącznie 10 pkt licznika efektu [Ładunek] zużytych w walce zyskuje: [Ładunek] 1  
  
Przy użyciu podstawowej umiejętności ataku nakładającej moc Zatonięcia: jeśli główny cel nie ma efektu [Zatonięcie], zyskuje: [Zatonięcie] 5, a nakładana tą umiejętnością moc efektu [Zatonięcie] się podwaja (1 raz na turę; w skupionej walce liczy się część)

#### Pasywka bojowa: Świątecznie przystrojone poroże

*od ulepszenia 4; posiadane 2× Przygnębienie, posiadane 2× Zazdrość*

Za każde łącznie 10 pkt licznika efektu [Ładunek] zużytych w walce zyskuje: [Ładunek] 1  
  
Przy użyciu podstawowej umiejętności ataku nakładającej moc Zatonięcia: jeśli główny cel nie ma efektu [Zatonięcie], zyskuje: [Zatonięcie] 5, a nakładana tą umiejętnością moc efektu [Zatonięcie] się podwaja (1 raz na turę; w skupionej walce liczy się część)  
  
Przy HP poniżej 35%: moc końcowa podstawowych umiejętności ataku +1

#### Pasywka wsparcia: Kolęda konających towarzyszy

*od ulepszenia 3; posiadane 4× Przygnębienie*

1 sojusznik z najniższą Poczytalnością: obrażenia umiejętności, które zużywają efekt [Ładunek] lub specjalny Ładunek i nakładają efekt [Zatonięcie] na wrogów, +10% (bez umiejętności E.G.O)

#### Kwestie

- **Pozyskanie Tożsamości:** Chwi… lę poczekaj. Jeszcze tylko to zawieszę…! Fuu, gotowe. Patrz~ Ładne? …Hę?! Mamy teraz wyruszać?
- **Poranne powitanie:** W taki dzień trzeba wstać wcześnie~ Właściwie mieliśmy wszystko przystroić wczoraj wieczorem przed snem, ale przez wyjazdy i ćwiczenia nie było czasu, nie? No, Isiu, ty przyczep lampki od tamtej strony~
- **Popołudniowe powitanie:** Na obiad upieczemy ogromniastego indyka~ Fuu… to ulepszona rasa z K Corp., absolutny luksus, strasznie drogi~ Całe szczęście, że to nie ja przegrałam w kamień, papier, nożyce, hi, hi.
- **Wieczorne powitanie:** Ach… znowu to samo… Indyk w piekarniku całkiem wystygnie… a ozdoby trzeba będzie pozrywać i wyrzucić…
- **Rozmowa 1:** Dzisiaj otwieramy wino, więc nie wolno brać tabletek od bólu głowy, nawet jak poroże boli, jasne? Zresztą~ kieliszek dobrego trunku działa lepiej niż takie pigułki, zaufaj mi. Dobra?
- **Rozmowa 2:** Przez to, że ciągle łazimy z kwaśnymi minami, inne zespoły nie chcą z nami pracować~ Może przy tej okazji pogadamy ze wszystkimi Stadami, zjemy coś razem i…! …To nie przez miny… tylko boją się, że oberwą laserem z poroża…?
- **Rozmowa 3:** Hmm, fajnie by było, gdyby pozwolili zdjąć ten mundur bojowy… W takich sprawach ta firma jest strasznie sztywna. No… ale pomarańczowy i czerwona peleryna chyba nawet do siebie pasują~
- **Rozmowa po synchronizacji 1:** Ha~ Co. Za. Bajzel~ …Jestem wściekła, a ta żarówka czemu od dłuższego czasu mruga?! Iii, iii! Jak to się poplątało, że nie chce zejść?! Ha… dobra, wymarsz, wymarsz!
- **Rozmowa po synchronizacji 2:** Ha, ha, ha. I dobrze, nie? Wystarczy oblać się krwią i już człowiek cały czerwony, kostium niepotrzebny. Patrząc na to, co mi wisi na głowie, choinka też niepotrzebna. Patrz~ Hełm też świeci na czerwono! Normalnie świąteczny renifer. Ha, ha, ha…
- **Bezczynność:** Lepiej nie płacz~ lepiej nie płacz~ Haa…
- **Synchronizacja:** …No. Wesołych, Świąt. Niech wam, co wyszliście do roboty w tę błogosławioną noc, i nam… dostanie się choć trochę błogosławieństwa.
- **Wybór do składu:** Ha… skupienie skondensowanej fali elektrycznej, ładunek gotowy. Uuugh.
- **Wejście na etap:** Indyk… całkiem wystygnie.
- **Wybór w walce:** …Ha, ha. Patrz. I oni, i my, wszyscy tak ładnie mrugamy?
- **Rozpoczęcie ataku:** Czemu akurat dziś… tylko Zespół Reniferów 4. Stada… i to akurat nasza kwatera idzie na tę akcję…?
- **Przełamanie wroga:** Ha, przysmażę cię na kolorowo, w barwach świątecznych ozdób.
- **Przełamanie:** Ugh, uuugh…
- **Pokonanie wroga:** Gdybyśmy byli grzecznymi dziećmi… kh, darowałabym ci. Nie?
- **Własna śmierć:** Naprawdę… najgorzej… Jak tak zginę… to będę zwykłą choinką.
- **Udana próba:** Dobra odpowiedź! Masz, jeszcze prezent!
- **Nieudana próba:** Pudło! …Ech. Dzisiaj to ja też jestem jedno wielkie pudło.
- **Zwycięstwo:** 3… 2… 1… Koniec tegorocznych Świąt… Akcja udana… z naszego zespołu przeżyły dwie osoby…
- **Zwycięstwo EX CLEAR:** Oo…? Skończyło się szybciej, niż myślałam? W-wy jeszcze nie jesteście zmęczeni, nie? Jak szybko wrócimy, to podgrzejemy, co trochę wystygło…! W-wracajmy szybko! Do końca Świąt zostały jeszcze trzy godziny!
- **Porażka:** Kh… ugh… poroże… głowa tak strasznie boli… nikt nie został… cisza… wszyscy nie żyją… chyba nie… nawet nasi z zespołu… to ja… to zrobiłam…? U, uuu…! Aaaaaaa!!!

### 000 Docent fowizmu Serdecznego Palca — Rodion
Season 7: Kumo no ito · oti on akA [Splatanie Nici] · Palce, Docent, Serdeczny Palec, Fowizm

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA [Splatanie Nici]                        |
| HP                        | 71 (+2,6 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie, Zatonięcie                                                     |
| Data aktualizacji         | 20260416                                                                   |

#### Umiejętność 1 (×3): Gwałtowne zamalowanie

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Uderzenie |          5 |         +6 |      1 |           +2 |    1 |
|          3 | Przygnębienie | Uderzenie |          6 |         +6 |      1 |           +2 |    1 |
|          4 | Przygnębienie | Uderzenie |          6 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1

*Od ulepszenia 2:* Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1

*Od ulepszenia 4:* Za każdy negatywny efekt celu: obrażenia +5% (maks. 15%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: siła starcia +1, moc końcowa +1 (maks. 2)  
Moneta 1: Jeśli cel ma co najmniej 4 negatywne efekty: ponowne użycie tej monety (maks. 1 raz)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1

#### Umiejętność 2 (×2): Wyraz barw podstawowych

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Uderzenie |          4 |         +4 |      2 |           +3 |    1 |
|          3 | Zazdrość | Uderzenie |          4 |         +5 |      2 |           +3 |    1 |
|          4 | Zazdrość | Uderzenie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 2  
Moneta 2: [Przy trafieniu] Jeśli cel ma co najmniej 6 negatywnych efektów, nakłada: [Touche Hardie] 1

*Od ulepszenia 2:* Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 3  
Moneta 2: [Przy trafieniu] Jeśli cel ma co najmniej 6 negatywnych efektów, nakłada: [Touche Hardie] 1

*Od ulepszenia 4:* Za każdy negatywny efekt celu: obrażenia +20% (maks. 60%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
Jeśli cel ma co najmniej 2 rodzaje Rozdartej Barwy: obrażenia +20%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] Za każde 2 negatywne efekty celu: moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 3  
Moneta 2: [Przy trafieniu] Jeśli cel ma co najmniej 5 negatywnych efektów, nakłada: [Touche Hardie] 1

#### Umiejętność 3 (×1): Fowizm - Brutalne rozwinięcie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Żądza  | Uderzenie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przed użyciem] Jeśli cel ma co najmniej 6 negatywnych efektów,  
aktywuje się jako ‘Wyrwij spod skóry pulsującą czerwień’ (1 raz na turę)  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 3  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 4: [Przy trafieniu] Nakłada: [Touche Hardie] 1

*Od ulepszenia 4:* Za każdy negatywny efekt celu: obrażenia +20% (maks. 60%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przed użyciem] Jeśli cel ma co najmniej 6 negatywnych efektów,  
aktywuje się jako ‘Wyrwij spod skóry pulsującą czerwień’ (1 raz na turę)  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc monety +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 3  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 4: [Przy trafieniu] Jeśli cel ma co najmniej 5 negatywnych efektów, nakłada na następną turę: [Touche Hardie] 1  
Moneta 4: [Przy trafieniu] Nakłada: [Touche Hardie] 1

#### Umiejętność 4 (×0): Wyrwij spod skóry pulsującą czerwień

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          4 |         +3 |      4 |           +4 |    3 |
|          4 | Żądza  | Uderzenie |          5 |         +3 |      4 |           +4 |    3 |

*Od ulepszenia 3:* [Rozproszony Ostrzał]  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +40%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] głównego celu: moc monety +1 (maks. 2)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 4  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: This Coin attacks all targets of the attack  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 4: [Przy trafieniu] Nakłada: [Touche Hardie] 2

*Od ulepszenia 4:* [Rozproszony Ostrzał]  
Za każdy negatywny efekt celu: obrażenia +15% (maks. 90%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +40%  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] głównego celu: moc monety +1 (maks. 2)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 4  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: This Coin attacks all targets of the attack  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 4: [Przy trafieniu] Nakłada: [Touche Hardie] 2

#### Obrona: Obróbka tworzywa

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          3 | Żądza  | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 1

*Od ulepszenia 3:* [Kontra podejmująca starcie]  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +20%  
[Przed użyciem] Jeśli jednostka nie ma efektu [Réflexion], a cel ma co najmniej 3 negatywne efekty, aktywuje się jako ‘Krytyka’  
[Przy użyciu] Za każde 4 pkt sumy efektów [Krwawienie] i [Zatonięcie] celu: moc końcowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Rouge]] 1  
Moneta 1: - Jeśli cel nie ma tego efektu, nakłada dodatkowo 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozdarta Barwa [Bleu]] 1  
Moneta 2: - Jeśli cel nie ma tego efektu, nakłada dodatkowo 1

#### Obrona: Krytyka

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: kontra |          5 |         +4 |      1 |           +3 |    1 |

*Od ulepszenia 3:* [Kontra podejmująca starcie]  
Za każdy negatywny efekt celu: obrażenia +8% (maks. 40%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +30%  
[Przy użyciu] Jeśli cel ma efekt [Palette Vibrante], zyskuje: [Wzrost Siły Starcia] 2  
[Przy użyciu] Jeśli suma efektów [Krwawienie] i [Zatonięcie] celu wynosi co najmniej 4: moc końcowa +3  
[Na koniec umiejętności] Zyskuje: [Réflexion] 2  
Moneta 1: Za każde 3 negatywne efekty celu: ponowne użycie tej monety 1 raz (maks. 2 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1 (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1 (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada losowo 1 z efektów: [Rozdarta Barwa [Rouge]] lub [Rozdarta Barwa [Bleu]]  
Moneta 1: [Przy trafieniu] Jeśli to 3. moneta w użyciu, nakłada: [Touche Hardie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
Za każdy negatywny efekt celu: obrażenia +10% (maks. 40%)  
Jeśli cel ma efekt [Palette Vibrante]: obrażenia +30%  
[Przy użyciu] Jeśli cel ma efekt [Palette Vibrante], zyskuje: [Wzrost Siły Starcia] 2  
[Przy użyciu] Jeśli suma efektów [Krwawienie] i [Zatonięcie] celu wynosi co najmniej 4: moc końcowa +3  
[Przy użyciu] Za każde 2 negatywne efekty celu: siła starcia +2 (maks. 6)  
[Na koniec umiejętności] Zyskuje: [Réflexion] 2  
Moneta 1: Za każde 3 negatywne efekty celu: ponowne użycie tej monety 1 raz (maks. 2 razy)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1 (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1 (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada losowo 1 z efektów: [Rozdarta Barwa [Rouge]] lub [Rozdarta Barwa [Bleu]]  
Moneta 1: [Przy trafieniu] Jeśli to 3. moneta w użyciu, nakłada: [Touche Hardie] 1

#### Pasywka bojowa: Opieka mentorska

*od ulepszenia 1*

Na początku tury zyskuje: [L'Hommage] w liczbie równej liczbie Tożsamości Studentów na polu walki (1 raz na walkę)  
  
Na początku tury nakłada na 2 losowe Tożsamości Studentów Serdecznego Palca losowo efekty [Wzrost Poziomu Ataku] lub [Wzrost Poziomu Obrony], tyle razy, ile Tożsamości Studentów jest na polu walki (1 raz na walkę, maks. 2; najpierw Studenci fowizmu)

#### Pasywka bojowa: Fowizm - Dzikie barwy

*od ulepszenia 1*

Na koniec walki nakłada na następną turę na wrogów z efektami: [Rozdarta Barwa [Rouge]], [Rozdarta Barwa [Bleu]], [Touche Hardie] (wszystkimi naraz): [Palette Vibrante] 1  
- Jeśli [Rozdarta Barwa [Rouge]] i [Rozdarta Barwa [Bleu]] celu wynoszą po 3/6/9 lub więcej, zamiast tego nakłada: [Palette Vibrante] 2/3/4 (liczy się mniejsza wartość)  
  
Po spełnieniu jednego z warunków na koniec tury zyskuje: [Fowizm - Masque De Loup] 1  
- Po 3. nałożeniu efektu [Palette Vibrante] (liczone raz na turę)  
- Po zakończeniu umiejętności ‘Krytyka’ po raz 2.  
- Po zakończeniu umiejętności ‘Wyrwij spod skóry pulsującą czerwień’

#### Pasywka bojowa: Opieka mentorska

*od ulepszenia 2*

Na początku tury zyskuje: [L'Hommage] w liczbie równej liczbie Tożsamości Studentów na polu walki (1 raz na walkę)  
  
Na początku tury nakłada na 2 losowe Tożsamości Studentów Serdecznego Palca losowo efekty [Wzrost Poziomu Ataku] lub [Wzrost Poziomu Obrony], tyle razy, ile Tożsamości Studentów jest na polu walki (1 raz na walkę, maks. 2; najpierw Studenci fowizmu)

#### Pasywka bojowa: Fowizm - Dzikie barwy

*od ulepszenia 2*

Na koniec walki nakłada na następną turę na wrogów z efektami: [Rozdarta Barwa [Rouge]], [Rozdarta Barwa [Bleu]], [Touche Hardie] (wszystkimi naraz): [Palette Vibrante] 1  
- Jeśli [Rozdarta Barwa [Rouge]] i [Rozdarta Barwa [Bleu]] celu wynoszą po 3/6/9 lub więcej, zamiast tego nakłada: [Palette Vibrante] 2/3/4 (liczy się mniejsza wartość)  
  
Po spełnieniu jednego z warunków na koniec tury zyskuje: [Fowizm - Masque De Loup] 1  
- Po 3. nałożeniu efektu [Palette Vibrante] (liczone raz na turę)  
- Po zakończeniu umiejętności ‘Krytyka’ po raz 2.  
- Po zakończeniu umiejętności ‘Wyrwij spod skóry pulsującą czerwień’

#### Pasywka bojowa: Tu trzeba trochę ostrzej…!

*od ulepszenia 2; rezonans 2× Żądza*

Nakładane: [Rozdarta Barwa [Rouge]], [Rozdarta Barwa [Bleu]], [Touche Hardie] +1

#### Pasywka wsparcia: Powoli, żeby nie pękło…

*od ulepszenia 3; rezonans 3× Żądza*

Na Tożsamość o najwcześniejszej pozycji w składzie działa:  
- Przy nieparzystym rezonansie Żądzy nakładana moc efektu [Krwawienie] +1  
- Przy parzystym rezonansie Żądzy nakładana moc efektu [Zatonięcie] +1  
- Jeśli ta Tożsamość należy do Serdecznego Palca, na początku walki zyskuje: [Wzrost Poziomu Ataku] 1 lub [Wzrost Poziomu Obrony] 1

#### Kwestie

- **Pozyskanie Tożsamości:** A kto mówił, że to toporne i barbarzyńskie? To czemu nie możecie oderwać oczu? Jakbyście się zakochali.
- **Poranne powitanie:** Uuu~ Czytanie książek od rana dalej mi nie służy~ Ale co zrobić. Dzieciaki, które teraz przychodzą do Serdecznego Palca robić sztukę, są trochę straszne, wiesz? Jak się nie będziesz uczyć i będziesz się lenić, Studenci zjedzą cię w mig.
- **Popołudniowe powitanie:** Został jeszcze ten rogobyk, od którego oddzieliliśmy na materiał tylko rogi i kopyta? To przyniesiesz mi parę języków z tego, co zostało? Niedawno, jak byłam w galerii w Dystrykcie 23, usłyszałam plotkę, że kanapka z języka rogobyka to prawdziwy przysmak. To chcę taką zrobić.
- **Wieczorne powitanie:** Słyszałeś kiedyś wycie wilka w środku nocy? To drżenie jak mgła, ciężko ścielące się przy ziemi, a jednocześnie szarpiące każdy nerw. Hi, hi. Jak tylko je usłyszałam, od razu wiedziałam, jaka bestia będzie najlepsza do obrabiania i zamalowywania.
- **Rozmowa 1:** Tadam! I jak? Tytuł dzieła: ‘Martwe Jezioro’. Moja duma: zszyłam skóry różnych wielorybów, które żyją w Wielkim Jeziorze, i zrobiłam z nich fakturę Wielkiego Jeziora! Hi, hi. Wyszło tak dobrze, że może trafi na aukcję VIP? A może nawet wystawią je na biennale…
- **Rozmowa 2:** Od kiedy pierwszy raz zobaczyłam tego strasznego niedźwiedzia, musiałam mieć to ramię. Sprężyste włókna mięśni, sztywna sierść i jeszcze niełamliwe pazury! Pomyślałam, że jak zszyję je z trochę innym stworzeniem, wyjdzie z tego odważne dzieło. Wynik był oczywiście…? Jackpot.
- **Rozmowa 3:** Szkoda… Jak to oddasz, dostaniesz ode mnie najwyżej D+. Na tyle mocno i drapieżnie, żeby jednym spojrzeniem przykuć wzrok. A jak się nie da, to chociaż złapać widza za kark i zapaść mu w pamięć: na tym polega sztuka fowizmu, nie? Jak chcesz robić taką połowiczną sztukę, to szybko poszukaj sobie innego nurtu.
- **Rozmowa po synchronizacji 1:** Nie potrzebuję fałszywych widzów, którzy nie wytrzymują widoku dzieła i płuczą sobie mózg. Skoro już zobaczyliście, wrażenie powinno zostać na całe życie jak blizna… Mocne wrażenie to przecież jedyny dziki dotyk, na jaki stać zwykłych ludzi jak wy, nie?
- **Rozmowa po synchronizacji 2:** Był czas, kiedy w ogóle mnie nie interesowało, bo nie wierzyłam, że na sztuce, czy czymś takim, da się zarobić. Ale… przypadkiem poczułam, wiesz? Wśród tego duszącego, gęstego zwierzęcego odoru… zapach pieniędzy.
- **Bezczynność:** Co jest? To ty się tam gapiłeś? A ja myślałam, że to te niebieskie hełmy, co ostatnio ciągle szwendają się po Korytarzu, wlazły bez zaproszenia~
- **Synchronizacja:** Słyszysz to? Ta zażarta melodia zazębiających się kości różnych stworzeń… Pociągnęłam tylko za parę ścięgien, a wszystko układa się strukturalnie bez jednego wypaczenia, raz-dwa… Chwila. Uciekacie, nawet nie udając, że słuchacie objaśnienia? Jak nie chcecie słuchać… to nie mam wyjścia, wydrapię wam niezapomniane wrażenie nawet na ciele.
- **Wybór do składu:** Moje dzieło. Znowu chciałeś je zobaczyć?
- **Wejście na etap:** Jak rozedrę to mięso, będzie jeszcze czerwieniej.
- **Wybór w walce:** Od patrzenia się zetrze~?
- **Rozpoczęcie ataku:** Barwami, jakich nigdzie nie zobaczysz.
- **Przełamanie wroga:** Co? Trochę cię podrapało?
- **Przełamanie:** Ten materiał jest drapieżniejszy, niż wygląda?
- **Pokonanie wroga:** Adieu.
- **Własna śmierć:** Ha. Nie zamierzałam jeszcze… doliczać do dzieł premii pośmiertnej…
- **Udana próba:** Hi, hi. Widziałeś? Wystarczy odrobina mojego dotyku i od razu wygląda zupełnie inaczej~
- **Nieudana próba:** Tu trochę bardziej drapieżnie… Fuj! Pękło!
- **Zwycięstwo:** Co jest, co jest? Naznosiliście więcej, niż myślałam? Ta technika… chyba się przyda, to ją wezmę, a to… jako broń ujdzie, to może na razie zabiorę? Hi, hi, to wystarczy. Resztę przeciętniaków wyrzućcie jakoś i wracamy.
- **Zwycięstwo EX CLEAR:** …Ta ostra, toporna trajektoria, te blizny wykrojone byle jak, jak wyrwane nici. Czyżby Domowi Pająków się udało? Chwila! To nie czas na to… Trzeba wrócić i powiedzieć pani Maestro. Że gdzieś w tym Korytarzu… jest arcydzieło, którego pożądają wszystkie Palce.
- **Porażka:** Merde! Niemożliwe! Nawet jak na korporystów, w galerii Maestra wystawiać takie masówki… Trochę szkoda wracać z pustymi rękami… Ach…! Może poszukam chociaż przydatnych narzędzi? Takie, do których da się dorobić historię, wezmę, nawet jak są trochę zwyczajne.

### 000 Dom Pająków: Ojciec Kciuka — Rodion
Season 7: Kumo no ito · oti on akA · Underboss, Palce, Wojna Dymna, Bohater wojenny, Kciuk, Dom Pająków, Siedem Wielkich Rodzin

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 66 (+3,03 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 4–5 / 4–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60%                                                                        |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Oparzenie, Drżenie                                                         |
| Data aktualizacji         | 20260625                                                                   |

#### Umiejętność 1 (×3): Colpi di Taglio

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

#### Umiejętność 2 (×2): Z przyjemnością przestrzelę cię na wylot

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Jeśli na początku tury jednostka nie ma efektu [Nabój Przyspieszający], zmienia się w ‘Sezionatura di Cervo’  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: Zużywa: [Nabój Przyspieszający] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: Zużywa: [Nabój Przyspieszający] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1, [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* Jeśli na początku tury jednostka nie ma efektu [Nabój Przyspieszający], zmienia się w ‘Sezionatura di Cervo’  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: Zużywa: [Nabój Przyspieszający] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: Zużywa: [Nabój Przyspieszający] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1, [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Jeśli na początku tury jednostka nie ma efektu [Nabój Przyspieszający], zmienia się w ‘Sezionatura di Cervo’  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: Zużywa: [Nabój Przyspieszający] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: Zużywa: [Nabój Przyspieszający] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1, [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 3 (×1): Sezionatura di Elefante

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Przed atakiem] [Oko Przewidywania] na sobie maleje o maks. 10 (1 raz na turę)  
Moneta 1: Zużywa: [Nabój Przyspieszający] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: Zużywa: [Nabój Przyspieszający] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: Zużywa: [Nabój Przyspieszający] 1  
Moneta 3: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Przed atakiem] [Oko Przewidywania] na sobie maleje o maks. 10 (1 raz na turę)  
Moneta 1: Zużywa: [Nabój Przyspieszający] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: Zużywa: [Nabój Przyspieszający] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: Zużywa: [Nabój Przyspieszający] 1  
Moneta 3: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
- Aktywuje efekt dodatkowo tyle razy, ile [Nabój Przyspieszający] zużywa ta umiejętność (maks. 2 razy)

#### Umiejętność 4 (×0): Sezionatura di Coniglio

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia  
[Przy użyciu] Jeśli [Oddech] na sobie wynosi co najmniej 6: moc końcowa +1  
[Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc bazowa +1 (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 5 (×0): Sezionatura di Cervo

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli ma efekt [Przegrzane Oko Przewidywania], wszystkie monety zmieniają się w: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Oddech] (licznik +4)  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Przy użyciu] Jeśli ma efekt [Przegrzane Oko Przewidywania]: moc końcowa +2, wszystkie monety zmieniają się w: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Oddech] (licznik +4)  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Przy użyciu] Jeśli ma efekt [Przegrzane Oko Przewidywania]: moc końcowa +2, wszystkie monety zmieniają się w: [Niezniszczalna Moneta]  
[Przy użyciu] Zyskuje: [Oddech] (licznik +4)  
[Przy użyciu] Za każde 6 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc monety +1 (maks. 2)  
[Po wygranym starciu] [Oko Przewidywania] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)  
Moneta 1: [Przy trafieniu] Zyskuje: [Oddech] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2, [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli [Drżenie] celu wynosi co najmniej 10, wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 6 (×0): Usunięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          5 |         +3 |      5 |           +5 |    1 |

*Od ulepszenia 1:* Jeśli obecne HP celu wynosi 50% lub mniej: obrażenia +50%  
Przy ataku na cel z efektem [Cel Polowania]: moc monety +1  
[Przy użyciu] Jeśli [Nabój Przyspieszający] na sobie wynosi co najmniej 1: moc monety +1  
[Po zabiciu wroga] Po zabiciu celu z efektem [Cel Polowania] dodaje 1 umiejętność ‘Usunięcie’ do listy umiejętności na następną turę  
(umiejętność ‘Usunięcie’ dodana w ten sposób nie wywołuje tego efektu)  
[Po zabiciu wroga] [Przeładowanie] (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: Zużywa: [Nabój Przyspieszający] (maks. 5)  
Moneta 5: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
- Aktywuje efekt dodatkowo tyle razy, ile [Nabój Przyspieszający] zużyto (maks. 2 razy)

*Od ulepszenia 4:* Jeśli obecne HP celu wynosi 50% lub mniej: obrażenia +50%  
Przy ataku na cel z efektem [Cel Polowania]: moc monety +1  
[Przy użyciu] Jeśli [Nabój Przyspieszający] na sobie wynosi co najmniej 1: moc monety +1  
[Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 5)  
[Po zabiciu wroga] Po zabiciu celu z efektem [Cel Polowania] dodaje 1 umiejętność ‘Usunięcie’ do listy umiejętności na następną turę  
(umiejętność ‘Usunięcie’ dodana w ten sposób nie wywołuje tego efektu)  
[Po zabiciu wroga] [Przeładowanie] (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 5: [Niezniszczalna Moneta]  
Moneta 5: Zużywa: [Nabój Przyspieszający] (maks. 5)  
Za każdy punkt efektu [Nabój Przyspieszający], który zużyje efekt tej monety: obrażenia +10% (maks. 50%)  
Moneta 5: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
- Aktywuje efekt dodatkowo tyle razy, ile [Nabój Przyspieszający] zużyto (maks. 3 razy)

#### Obrona: Spierdalaj!

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | obrona: kontra |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Przy użyciu] [Oko Przewidywania] na sobie -3  
[Na koniec tury] Jeśli [Nabój Przyspieszający] na sobie wynosi mniej niż 5, ładuje: [Nabój Przyspieszający], aż będzie 5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Przy użyciu] Za każde 4 pkt sumy efektów [Oparzenie] i [Drżenie] celu: moc końcowa +1 (maks. 2)  
[Przy użyciu] [Oko Przewidywania] na sobie -4  
[Na koniec tury] Jeśli [Nabój Przyspieszający] na sobie wynosi mniej niż 5, ładuje: [Nabój Przyspieszający], aż będzie 5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

#### Obrona: Przewidywanie

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          3 |         +7 |      1 |           +2 |    1 |
|          4 | Przygnębienie | obrona: unik |          3 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Po udanym uniku przed wszystkimi monetami umiejętności atakuje napastnika jednostronnie: ‘Sezionatura di Coniglio’ (1 raz na turę)  
Za każde 2 pkt wartości efektu [Oko Przewidywania] na sobie: moc monety +1 (maks. 4)  
Za każde 2 pkt wartości efektu [Oko Przewidywania] powyżej 10: moc bazowa +1 (maks. 4)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3) (1 raz na turę)  
[Po udanym uniku] Zyskuje: [Oddech] 2 (2 razy na turę)  
[Na koniec umiejętności] [Oko Przewidywania] na sobie -2

*Od ulepszenia 4:* Po udanym uniku przed wszystkimi monetami umiejętności atakuje napastnika jednostronnie: ‘Sezionatura di Coniglio’ (1 raz na turę)  
Za każde 2 pkt wartości efektu [Oko Przewidywania] na sobie: moc monety +1 (maks. 4)  
Za każde 2 pkt wartości efektu [Oko Przewidywania] powyżej 10: moc bazowa +1 (maks. 4)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +3) (1 raz na turę)  
[Po udanym uniku] Zyskuje: [Oddech] 2 (2 razy na turę)  
[Po udanym uniku] Odzyskuje 3 pkt Poczytalności (2 razy na turę)  
[Na koniec umiejętności] [Oko Przewidywania] na sobie -2

#### Pasywka bojowa: Oko Przewidywania

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie zyskuje: [Oko Przewidywania] 30  
Gdy wartość efektu [Oko Przewidywania] na sobie spadnie do 0, [Oko Przewidywania] zmienia się w efekt: [Przegrzane Oko Przewidywania]  
  
Gdy ma efekt [Oko Przewidywania], działają poniższe efekty  
- Przy każdym starciu zyskuje: [Przyspieszająca Przyszłość] 1 (5 razy na umiejętność)  
- Po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] albo po przegranym starciu z umiejętnością ataku aktywuje się umiejętność ‘Przewidywanie’ (1 raz na turę)  
  
Wartość efektu [Oko Przewidywania] maleje w poniższych przypadkach  
- Przy każdym starciu [Oko Przewidywania] -1  
- Gdy po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -3  
- Gdy po przegranym starciu pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -5  
  
Jeśli w walce [Oko Przewidywania] na sobie spadnie do 0, jednostka wpadnie w stan przełamania lub zginie Heathcliff (Uczeń Kciuka z Domu Pająków), zyskuje w następnej turze: [Shin - Hańba]  
(jeśli przy wejściu z rezerwy Heathcliff (Uczeń Kciuka z Domu Pająków) już nie żyje, na początku tury zyskuje: [Shin - Hańba])  
  
Na koniec tury, jeśli to pierwsze przełamanie w tej walce, wychodzi z przełamania (nie dotyczy wymuszonego przełamania)

#### Pasywka bojowa: Hańba Rodu Bognatelli

*od ulepszenia 1*

Za każdy punkt zużytego efektu [Nabój Przyspieszający] zyskuje: [Oddech] 2, [Oddech] (licznik +2)  
Przy rzucie monetą zużywającą [Nabój Przyspieszający] atak nie zostaje anulowany nawet bez efektu [Nabój Przyspieszający]  
  
Ta Tożsamość liczy się tylko jako nakładająca: [Oparzenie], [Drżenie]  
  
Jeśli na początku tury w slotach jest umiejętność ‘Usunięcie’, nakłada: [Cel Polowania] na wroga zaatakowanego jako ostatni w poprzedniej turze (w skupionej walce liczy się część)  
- Jeśli nie ma takiego celu, nakłada: [Cel Polowania] na wroga z najniższym HP

#### Pasywka bojowa: Ponowne spotkanie - Kciuk

*od ulepszenia 1*

Jeśli na początku etapu jednostka nie żyje lub gdy ginie w walce, Tożsamość Ryōshū (Ostrze Domu Pająków) zyskuje poniższe efekty  
- Zyskuje: [Splątanie] 1  
- Moc monety umiejętności obronnych +1, obrażenia podstawowych umiejętności ataku zadawane celom z Tarczą +10%

#### Pasywka bojowa: Oko Przewidywania

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie zyskuje: [Oko Przewidywania] 30  
Gdy wartość efektu [Oko Przewidywania] na sobie spadnie do 0, [Oko Przewidywania] zmienia się w efekt: [Przegrzane Oko Przewidywania]  
  
Gdy ma efekt [Oko Przewidywania], działają poniższe efekty  
- Przy każdym starciu zyskuje: [Przyspieszająca Przyszłość] 1 (5 razy na umiejętność)  
- Po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] albo po przegranym starciu z umiejętnością ataku aktywuje się umiejętność ‘Przewidywanie’ (1 raz na turę)  
  
Wartość efektu [Oko Przewidywania] maleje w poniższych przypadkach  
- Przy każdym starciu [Oko Przewidywania] -1  
- Gdy po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -3  
- Gdy po przegranym starciu pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -5  
  
Jeśli w walce [Oko Przewidywania] na sobie spadnie do 0, jednostka wpadnie w stan przełamania lub zginie Heathcliff (Uczeń Kciuka z Domu Pająków), zyskuje w następnej turze: [Shin - Hańba]  
(jeśli przy wejściu z rezerwy Heathcliff (Uczeń Kciuka z Domu Pająków) już nie żyje, na początku tury zyskuje: [Shin - Hańba])  
  
Na koniec tury, jeśli to pierwsze przełamanie w tej walce, wychodzi z przełamania (nie dotyczy wymuszonego przełamania)

#### Pasywka bojowa: Hańba Rodu Bognatelli

*od ulepszenia 2*

Za każdy punkt zużytego efektu [Nabój Przyspieszający] zyskuje: [Oddech] 2, [Oddech] (licznik +2)  
Przy rzucie monetą zużywającą [Nabój Przyspieszający] atak nie zostaje anulowany nawet bez efektu [Nabój Przyspieszający]  
  
Ta Tożsamość liczy się tylko jako nakładająca: [Oparzenie], [Drżenie]  
  
Jeśli na początku tury w slotach jest umiejętność ‘Usunięcie’, nakłada: [Cel Polowania] na wroga zaatakowanego jako ostatni w poprzedniej turze (w skupionej walce liczy się część)  
- Jeśli nie ma takiego celu, nakłada: [Cel Polowania] na wroga z najniższym HP

#### Pasywka bojowa: Ponowne spotkanie - Kciuk

*od ulepszenia 2*

Jeśli na początku etapu jednostka nie żyje lub gdy ginie w walce, Tożsamość Ryōshū (Ostrze Domu Pająków) zyskuje poniższe efekty  
- Zyskuje: [Splątanie] 1  
- Moc monety umiejętności obronnych +1, obrażenia podstawowych umiejętności ataku zadawane celom z Tarczą +10%

#### Pasywka bojowa: La Spada di Palermo

*od ulepszenia 2; posiadane 3× Gniew, posiadane 2× Lenistwo*

Jeśli ma co najmniej 1 punkt efektu [Nabój Przyspieszający]: moc monety Umiejętności 3 +1, obrażenia +25%  
  
Za każde 2 pkt efektu [Oparzenie] głównego celu: obrażenia podstawowych umiejętności +1% (maks. 15%)  
- Jeśli główny cel ma Tarczę, zamiast tego obrażenia podstawowych umiejętności +3% (maks. 45%)

#### Pasywka bojowa: Oko Przewidywania

*od ulepszenia 3*

Przy pierwszym pojawieniu się na etapie zyskuje: [Oko Przewidywania] 30  
Gdy wartość efektu [Oko Przewidywania] na sobie spadnie do 0, [Oko Przewidywania] zmienia się w efekt: [Przegrzane Oko Przewidywania]  
  
Gdy ma efekt [Oko Przewidywania], działają poniższe efekty  
- Przy każdym starciu zyskuje: [Przyspieszająca Przyszłość] 1 (5 razy na umiejętność)  
- Po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] albo po przegranym starciu z umiejętnością ataku aktywuje się umiejętność ‘Przewidywanie’ (1 raz na turę)  
  
Wartość efektu [Oko Przewidywania] maleje w poniższych przypadkach  
- Przy każdym starciu [Oko Przewidywania] -1  
- Gdy po przyjęciu ataku jednostronnego lub ataku typu [Niezniszczalna Moneta] pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -3  
- Gdy po przegranym starciu pasywka aktywuje ‘Przewidywanie’, [Oko Przewidywania] -5  
  
Na koniec tury, w której [Oko Przewidywania] na sobie zmienił się w efekt [Przegrzane Oko Przewidywania], działają poniższe efekty  
- [Przeładowanie] (1 raz na walkę)  
- Jeśli na początku następnej tury w slotach nie ma ‘Usunięcia’, 1 podstawowa umiejętność zmienia się w ‘Usunięcie’ (najpierw górna umiejętność w skrajnym lewym slocie)  
  
Jeśli w walce [Oko Przewidywania] na sobie spadnie do 0, jednostka wpadnie w stan przełamania lub zginie Heathcliff (Uczeń Kciuka z Domu Pająków), zyskuje w następnej turze: [Shin - Hańba]  
(jeśli przy wejściu z rezerwy Heathcliff (Uczeń Kciuka z Domu Pająków) już nie żyje, na początku tury zyskuje: [Shin - Hańba])  
  
Na koniec tury, jeśli to pierwsze przełamanie w tej walce, wychodzi z przełamania (nie dotyczy wymuszonego przełamania)

#### Pasywka bojowa: Hańba Rodu Bognatelli

*od ulepszenia 3*

Za każdy punkt zużytego efektu [Nabój Przyspieszający] zyskuje: [Oddech] 2, [Oddech] (licznik +2)  
Przy rzucie monetą zużywającą [Nabój Przyspieszający] atak nie zostaje anulowany nawet bez efektu [Nabój Przyspieszający]  
  
Ta Tożsamość liczy się tylko jako nakładająca: [Oparzenie], [Drżenie]  
  
Jeśli na początku tury w slotach jest umiejętność ‘Usunięcie’, nakłada: [Cel Polowania] na wroga zaatakowanego jako ostatni w poprzedniej turze (w skupionej walce liczy się część)  
- Jeśli nie ma takiego celu, nakłada: [Cel Polowania] na wroga z najniższym HP

#### Pasywka bojowa: Ponowne spotkanie - Kciuk

*od ulepszenia 3*

Jeśli na początku etapu jednostka nie żyje lub gdy ginie w walce, Tożsamość Ryōshū (Ostrze Domu Pająków) zyskuje poniższe efekty  
- Zyskuje: [Splątanie] 1  
- Moc monety umiejętności obronnych +1, obrażenia podstawowych umiejętności ataku zadawane celom z Tarczą +10%

#### Pasywka bojowa: La Spada di Palermo

*od ulepszenia 3; posiadane 3× Gniew, posiadane 2× Lenistwo*

Jeśli ma co najmniej 1 punkt efektu [Nabój Przyspieszający]: moc monety Umiejętności 3 +1, obrażenia +25%  
  
Za każde 2 pkt efektu [Oparzenie] głównego celu: obrażenia podstawowych umiejętności +1% (maks. 15%)  
- Jeśli główny cel ma Tarczę, zamiast tego obrażenia podstawowych umiejętności +3% (maks. 45%)

#### Pasywka wsparcia: Słabeusze, gówno warci

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 sojusznik z najwyższą szybkością wywoła [Wybuch Drżenia] u wroga, w następnej turze zyskuje 2 Wzrostu Poziomu Ataku (1 raz na turę)  
- Jeśli należy do Kciuka, dodatkowo zyskuje: [Przyspieszenie] 1 (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** …Ja już się naczekałam, ile trzeba. Już myślałam, że wreszcie wyrwę się z tego pieskiego zimna… a tu przez jednego bachora Los zrobiła się pustym świstkiem? Ha… ha-ha… Pieprzenie też musi mieć jakieś granice.
- **Poranne powitanie:** Ugh… Moja głowa. Wypiłam parę butelek wódki i niedobrze mi jak cholera. Khm. Khm. Ej, Heathcliff! Przynieś coś do picia na kaca!
- **Popołudniowe powitanie:** Heathcliff! Ćwiczenie, które ci kazałam… Co jest. Dobrze ci idzie? No~ I dalej tak, nie myśl o głupotach, tylko rób, jak cię uczyłam. Skoczę na chwilę do centrali, więc do mojego powrotu masz wysprzątać stół do czysta. Jedzenie załatw sobie sam.
- **Wieczorne powitanie:** …Co jest. Już wszystko wypite? Fuu… Heathcliff, z półki przynieś inną… Co jest, gdzie ta gnida polazła? Heathcliff!!! Wołała mnie pani, mistrzyni? Szlag, no a kto, duch cię wołał? Przepraszam. Tsk, rozleniwiłeś się… Następnym razem masz przylatywać migiem. Zrozumiano? Tak.
- **Rozmowa 1:** Szlag… Ile czasu wpakowałam w Los, a teraz mam od początku uczyć tego bachora? To ma sens? Fuu… Od tej gnidy Consigliere z centrali nie było żadnej wiadomości. A skoro nawet ten pomyleniec Yi Sang mówi, że jest dobrze… tsk, chyba trzeba spróbować ją uczyć.
- **Rozmowa 2:** Przecież odcięła coś, kiedy uciekała. Choćby dlatego, że szkoda jej tej straty, Yoshihide nie porzuci Miecza Gwiazdy Rzezi Niebios… tego Reliktu. …Tsk. Ale lepiej, żeby był chociaż jeden Podręcznik. Może nauczyła się jakiejś niesłychanej szermierki albo postawę ma do niczego.
- **Rozmowa 3:** Jak to się skończy, wyduszę wszystko od tej gnidy Consigliere z centrali. Musi się w końcu opłacić, że harowałam jak głupia. Odzyskam stopień, wyciągnę trochę kasy i naprawię na wpół okaleczone ciało Losu… a Podręcznik z takimi umiejętnościami to chyba i stołek Capo… Ha. Nieźle.
- **Rozmowa po synchronizacji 1:** Yoshihide, wystarczy, że ty zostaniesz ukończona, a dostanę zadośćuczynienie! Za mój stopień, który zleciał na samo dno, za moje lata, które zgniły w rynsztoku! Za mój Los, co ledwo zipie w takim stanie! Za wszystko! Absolutnie wszystko! Dostanę zadośćuczynienie!
- **Rozmowa po synchronizacji 2:** Pokonałaś paru innych Ojców i chyba ci się w głowie przewróciło… Ale ja jestem inna. Nie taka jak te wysłużone gnidy. Ha, ha-ha! Jestem Rodion. Rodion, wojenna bohaterka rodu Bognatellich! Ja, która ścięłam łeb nawet Władcy Much, miałabym nie dać rady utrąbić łba takiemu bachorowi jak ty?
- **Bezczynność:** …Tsk. Nie ma nikogo, kogo mogłabym zawołać na kielicha… Słabeusze. Wszyscy pozdychali przez te robaki…
- **Synchronizacja:** Ha-ha… Wiesz w ogóle, co zapomniałaś… co poświęciłaś, żeby tu przyjść? Od dnia, kiedy pierwszy raz chwyciła miecz, aż do dnia, kiedy przyprowadziła cię tutaj… Ja, ja tak ją pielęgnowałam i szlifowałam jak oczko w głowie… Ty niewdzięczna gnido…!
- **Wybór do składu:** Kurde. Za kogo wy mnie macie. Ej. Dawać. Tu by nawet Barwnego Fiksera było mało, a lezie jakaś hołota…
- **Wejście na etap:** Otwórz szeroko oczy i dobrze patrz.
- **Wybór w walce:** Zawadzasz, z drogi. Tsk. Dlatego ci, co nie przeżyli wojny…
- **Rozpoczęcie ataku:** Jak jesteś taki pewny, to odbij to.
- **Przełamanie wroga:** Jeszcze trochę i zdechniesz, wiesz?
- **Przełamanie:** Ty cholerny…
- **Pokonanie wroga:** Ha! Następny.
- **Własna śmierć:** …Ja, ja przegrałam…? Co to… za psie…
- **Udana próba:** Ha. Nie dałeś rady czegoś takiego i przyszedłeś prosić? Następnym razem takie rzeczy zlecaj Podręcznikowi.
- **Nieudana próba:** Nie wiem… szlag, mam się jeszcze na tym znać?
- **Zwycięstwo:** …To ma być miecz, którego chciały Palce? Żeby zrobić taki śmietnik, harowaliśmy na sucho przez cały ten czas… ha, nawet nie śmieszne. Heathcliff. Nie wygłupiaj się, wstawaj. Dam znać do centrali, a ty sprawdź, kto zdechł.
- **Zwycięstwo EX CLEAR:** …Co? Zdziwiony? Przecież mówiłam. Nie przegrałam ani w Duelu, ani w walce jeden na jeden.
- **Porażka:** Ty… ty…! Heathcliff, ty… jak śmiesz mnie… Khhh…

### 000 Haute Couture:: Pracownia przeróbek — Rodion
Season 8: Punctum · Sisyphe

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 8: Punctum                                                          |
| HP                        | 72 (+3,03 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 4–6 / 4–7 / 4–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Pycha                                                                      |
| Słowa kluczowe            | Ładunek, Drżenie                                                           |
| Data aktualizacji         | 20260924                                                                   |

#### Umiejętność 1 (×3): Retouche

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          5 |         +5 |      1 |           −2 |    1 |
|          3 | Pycha  | Cięcie |          5 |         +6 |      1 |           −2 |    1 |
|          4 | Pycha  | Cięcie |          6 |         +6 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Wyklucza starcie]  
[Nie można zmienić celu]  
[Biegunowość]  
  
[Po ataku] Jeśli cel to sojusznik, nakłada: [Ładunek] (licznik +3), [Wzrost Poziomu Ataku] 1  
[Po ataku] Jeśli cel to sojusznik, działają poniższe efekty (1 raz na turę)  
- Nakłada Tarczę równą 5% maks. HP tej jednostki (min. 1)  
- Nakłada: [Dwie Połówki Nożyc] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Wzrost Mocy Ataku] 1

*Od ulepszenia 2:* [Wyklucza starcie]  
[Nie można zmienić celu]  
[Biegunowość]  
  
[Po ataku] Jeśli cel to sojusznik, nakłada: [Ładunek] (licznik +4), [Wzrost Poziomu Ataku] 1  
[Po ataku] Jeśli cel to sojusznik, działają poniższe efekty (1 raz na turę)  
- Nakłada Tarczę równą 5% maks. HP tej jednostki (min. 1)  
- Nakłada: [Dwie Połówki Nożyc] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Wzrost Mocy Ataku] 1

*Od ulepszenia 4:* [Wyklucza starcie]  
[Nie można zmienić celu]  
[Biegunowość]  
  
[Po ataku] Jeśli cel to sojusznik, nakłada: [Ładunek] (licznik +4), [Wzrost Poziomu Ataku] 1  
[Po ataku] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)  
- Nakłada Tarczę równą 10% maks. HP tej jednostki (min. 1)  
- Nakłada: [Dwie Połówki Nożyc] 1  
- Jeśli cel to [Tożsamość Ładunku], nakłada: [Wzrost Mocy Ataku] 2

#### Umiejętność 2 (×2): Przypiąć i skroić według wykroju

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Na początku walki] Nakłada na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku): [Wzrost Poziomu Ataku] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)  
- Jeśli to [Tożsamość Ładunku], nakłada dodatkowo: [Wzrost Poziomu Ataku] 1 i Tarczę równą 5% maks. HP tej jednostki  
  
[Przy użyciu] Jeśli moc efektu [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zużywa: [Bezwład Dryfu] (licznik 5), by moc końcowa +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Bezwład Dryfu] (licznik +6)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 2:* [Na początku walki] Nakłada na siebie i na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku): [Wzrost Poziomu Ataku] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)  
- Jeśli to [Tożsamość Ładunku], nakłada dodatkowo: [Wzrost Poziomu Ataku] 1 i Tarczę równą 5% maks. HP tej jednostki  
  
[Przy użyciu] Jeśli moc efektu [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zużywa: [Bezwład Dryfu] (licznik 5), by moc końcowa +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Bezwład Dryfu] (licznik +6)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* [Na początku walki] Nakłada na siebie, 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) i 1 sojusznika z najniższym odsetkiem HP: [Wzrost Poziomu Ataku] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)  
- Jeśli to [Tożsamość Ładunku], nakłada dodatkowo: [Wzrost Poziomu Ataku] 1 i Tarczę równą 5% maks. HP tej jednostki  
  
[Przy użyciu] Za każde 6 pkt mocy efektu [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Zużywa: [Bezwład Dryfu] (licznik 5), by moc końcowa +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Bezwład Dryfu] (licznik +6)  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Nakłada: [Osłabienie Odporności na Lenistwo] 1 (1 raz na turę)

#### Umiejętność 3 (×1): Coupez dans le Biais

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Cięcie |          4 |         +4 |      3 |           +3 |    1 |
|          4 | Lenistwo | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Za każdy punkt efektu [Nożyce do Kwiatów] na sobie: obrażenia +15% (maks. 30%)  
  
[Na początku walki] Nakłada na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) i 1 sojusznika z najniższym odsetkiem HP: [Dwie Połówki Nożyc] 1 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)  
  
[Przy użyciu] Jeśli moc efektu [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Za każde 3 pkt mocy efektu [Bezwład Dryfu] na sobie: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zużywa: [Bezwład Dryfu] (licznik 5), by moc końcowa +2  
  
[Po ataku] Zyskuje: [Bezwład Dryfu] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Znak Kroju] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Znak Kroju] 1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli licznik efektu [Bezwład Dryfu] na sobie wynosi co najmniej 5, zużywa 5, by wywołać: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Za każdy punkt efektu [Nożyce do Kwiatów] na sobie: obrażenia +30% (maks. 60%)  
  
[Na początku walki] Nakłada na siebie, 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) i 1 sojusznika z najniższym odsetkiem HP: [Dwie Połówki Nożyc] 1 oraz Tarczę równą 10% maks. HP tej jednostki (min. 1; 1 raz na turę)  
  
[Przy użyciu] Za każde 6 pkt mocy efektu [Drżenie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Za każde 3 pkt mocy efektu [Bezwład Dryfu] na sobie: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zużywa: [Bezwład Dryfu] (licznik 5), by moc końcowa +2  
  
[Po ataku] Zyskuje: [Bezwład Dryfu] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Znak Kroju] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Znak Kroju] 1  
Moneta 3: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 3: [Przy trafieniu] Jeśli licznik efektu [Bezwład Dryfu] na sobie wynosi co najmniej 5, zużywa 5, by wywołać: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 4 (×0): Kopiowanie wykroju

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          6 |         +3 |      1 |           +1 |    1 |

[Wyklucza starcie]  
[Przy użyciu] Zyskuje: [Bezwład Dryfu] (licznik +3)  
Moneta 1: [Przy trafieniu] Przy mocy efektu [Bezwład Dryfu] min. 3: ponowne użycie monety (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Znak Kroju] 1

#### Umiejętność 5 (×0): Wycięcie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          7 |         +4 |      2 |           +3 |    1 |

[Wyklucza starcie]  
[Przy użyciu] Za każde 3 pkt mocy efektu [Bezwład Dryfu] na sobie: moc końcowa +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Bezwład Dryfu] (licznik +5)  
  
[Po ataku] Zużywa: [Znak Kroju] 2 (na celu)  
[Po ataku] Zyskuje: [Nożyce do Kwiatów] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 2: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Obrona: Trimming

| Ulepszenie | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | obrona: kontra |          7 |         +4 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Bezwład Dryfu] (licznik +5) (2 razy na turę)  
[Na początku walki] Nakłada na siebie i 2 innych sojuszników z najniższym odsetkiem HP Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Bezwład Dryfu] (licznik +5) (2 razy na turę)  
[Na początku walki] Nakłada na siebie i 2 innych sojuszników z najniższym odsetkiem HP Tarczę równą 10% maks. HP tej jednostki (min. 1; 1 raz na turę)  
  
[Przy użyciu] Za każde 5 pkt licznika efektu [Bezwład Dryfu] na sobie: siła starcia +1 (maks. 4)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2

#### Pasywka bojowa: Bezwład Dryfu

*od ulepszenia 1*

Za każde łącznie 10 pkt licznika efektu [Bezwład Dryfu] zużyte w walce zyskuje: [Bezwład Dryfu] (moc +1)  
  
Po ataku innego sojusznika z efektem [Dwie Połówki Nożyc] aktywuje na jego celu ‘Kopiowanie wykroju’ (1 raz na turę)  
- [Przed użyciem] Jeśli [Znak Kroju] tego celu wynosi co najmniej 2, zamiast tego aktywuje ‘Wycięcie’ (1 raz na turę)

#### Pasywka bojowa: Bezwład Dryfu

*od ulepszenia 2*

Za każde łącznie 10 pkt licznika efektu [Bezwład Dryfu] zużyte w walce zyskuje: [Bezwład Dryfu] (moc +1)  
  
Po ataku innego sojusznika z efektem [Dwie Połówki Nożyc] aktywuje na jego celu ‘Kopiowanie wykroju’ (1 raz na turę)  
- [Przed użyciem] Jeśli [Znak Kroju] tego celu wynosi co najmniej 2, zamiast tego aktywuje ‘Wycięcie’ (1 raz na turę)

#### Pasywka bojowa: W pracowni krawieckiej szczękają kwietne nożyce

*od ulepszenia 2; posiadane 2× Lenistwo, posiadane 1× Zazdrość*

Koniec tury: na następną turę Tarcza równa licznikowi efektu [Bezwład Dryfu]  
Przy mocy efektu [Bezwład Dryfu] min. 2/3/5: moc końcowa umiejętności podstawowych +1/+2/+3

#### Pasywka wsparcia: Dziękczynne ciachnięcie

*od ulepszenia 3; posiadane 4× Lenistwo*

1 sojusznik z najwyższą szybkością: obrażenia podstawowych umiejętności typu Cięcie +10%

#### Kwestie

- **Pozyskanie Tożsamości:** Szew na ramieniu trochę opadł, a rękaw jest za krótki o dobrą piędź. Nitkę, co sterczy z kołnierza, lepiej obciąć, będzie schludniej. Hm, hm, sporo przy tobie roboty, kliencie. Od czego mam zacząć?
- **Poranne powitanie:** Skoro światło dociera już do głównego wejścia, Two-piece pewnie poszli gdzie indziej. A to znaczy… że klienci Le Noir, którzy czekali w nieskończoność, zaraz się tu zlecą na wyścigi. …Obcych raczej nie powitają z radością. Jeśli kupiłeś, co trzeba, lepiej już stąd idź.
- **Popołudniowe powitanie:** O tej porze promienie słońca, które leją się na głowę, są wyjątkowo miłe. Spływają tak ciepło, że aż nie da się otworzyć oczu… Czasem mam wrażenie, że zapomnę o klientach i po prostu przysnę.
- **Wieczorne powitanie:** Zapisy na ten sezon są już zamknięte. Mogę coś lekko podszyć albo zacerować… ale jeśli chcesz materiału najwyższej jakości, musisz uzbroić się w cierpliwość. Zostały mi tu już tylko marne nici… a z nich nie zrobię skromnego i wytwornego materiału.
- **Rozmowa 1:** To nie jest sklep z efektownymi ubraniami jak inne. Tu nie wiesza się gotowych rzeczy, żeby się nimi chwalić. Za to sprzedaję materiały, które w ciszy cerowałam. Może mocne płótno tkane z grubej nici? A jeśli nie przypadnie ci do gustu, mam też cienką, lekką tkaninę w kratę.
- **Rozmowa 2:** Rzeczy splątane tak, że nic już się z nimi nie zrobi, i rzeczy tak grube, że ostrze nie znajdzie szczeliny. W domu towarowym wciąż jest tyle nieobrobionych nitek. Kiedy któraś wpadnie mi w oko, aż mnie świerzbi, żeby ją obciąć. Cokolwiek… to by było.
- **Rozmowa 3:** Ostatnio chyba przybywa tych, którzy z czcią wpatrują się w światło sączące się ze Złotej Żywicy. Surowy Głos Le Noir im nie wystarczał…? Zresztą, kiedy człowiek drży z zimna, nie ma nic cieplejszego i milszego od promieni słońca.
- **Rozmowa po synchronizacji 1:** Słyszałam pogłoski o tych czerwonych. Hm, hm. Przeszyli sobie wnętrze czerwoną nicią, więc i zamiary mają widoczne jak na dłoni.  Pewnie niedługo zechcą mnie odciąć. Bo marzy im się moja Złota Tkanina i boją się wszystkich ubrań, które jeszcze uszyję.
- **Rozmowa po synchronizacji 2:** Każde ubranie w domu towarowym potrzebuje nici. I to, którego wszyscy pożądają, i to, którym się brzydzą, zaczyna się od jednej nitki. Kiedy nić jest gotowa, resztą zajmą się moje nożyce i gwóźdź.
- **Bezczynność:** …No, gotowe. Obrzuciłam brzegi, więc długo nie będą się strzępić.
- **Synchronizacja:** Uszyję wszystko. To, co podarte, to, co spalone, to, co się jeszcze nie narodziło, i nawet to, co zaraz zaśnie.
- **Wybór do składu:** Masz oczy pełne pragnienia, żeby coś przeciąć. Powiesz mi, co to takiego?
- **Wejście na etap:** Gotowi na odcięcie?
- **Wybór w walce:** …Jaką łatkę na to nałożyć, żeby dobrze się zszywało.
- **Rozpoczęcie ataku:** Z nici na igłę.
- **Przełamanie wroga:** Wzdłuż włókna…
- **Przełamanie:** …Życie zawieszone na jednej nitce.
- **Pokonanie wroga:** …I wykończyć szew.
- **Własna śmierć:** Więc wszystko się zrywa… wszystkie te nici…
- **Udana próba:** Mówiłam? Tkaniny, które poskładałam, nie strzępią się byle jak.
- **Nieudana próba:** Chyba to ubranie nie było na ciebie. Trzeba będzie trochę poprawić.
- **Zwycięstwo:** Ucichło grzecznie. Widać byłeś gotów na odcięcie, co? To, co z ciebie zostało… hm. Dobrze, zszyję to porządnie. Ludziom z Le Noir się spodoba.
- **Zwycięstwo EX CLEAR:** Materiał zgrabnie skrojony, nić nawleczona… teraz tylko przeszyć, obrzucić i wykończyć krytym ściegiem. Jeśli znów będzie coś do cerowania, przyjdź do mnie. Tylko… następnym razem przynieś więcej gałek ocznych, wiesz?
- **Porażka:** …Zręczne ręce. Skoro mnie odcięliście, Le Noir już nigdy nie dostanie do rąk materiału mojej roboty. Ale wy, z tym gwałtownym pulsem w oczach… dobrze wykorzystacie to, co po mnie zostanie.
