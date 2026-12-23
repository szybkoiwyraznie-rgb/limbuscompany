# Limbus Company — Gregor: Identity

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

> Ten Grzesznik pod względem charakteru jest łatwiejszy w obyciu od pozostałych.
> Jednak pod wpływem silnych emocji albo nagłej zmiany otoczenia część jego ciała,
> a niekiedy całe, zmienia się w tkankę owada (fragmenty pancerza, podobne do ***).
> Jeśli nie chce pan być nieuprzejmym Kierownikiem (choć oczywiście nie musi pan),
> zalecamy pilnować wyrazu twarzy, by nie okazać obrzydzenia.
> Bywa cyniczny, ale gdy pozna się sposób, można się z nim swobodnie porozumieć,
> nie sprawia więc większych trudności.

## Katalog Identity

| Rzadkość | Identity                                       | Sezon                                                      | Grzech wyróżniony | Słowa kluczowe               |
| -------: | ---------------------------------------------- | ---------------------------------------------------------- | ----------------- | ---------------------------- |
|        0 | Grzesznik LCB                                  | Standard                                                   | Przygnębienie     | Rozerwanie                   |
|       00 | Południowa Sekcja 6 Stowarzyszenia Liu         | Standard                                                   | Gniew             | Oparzenie                    |
|      000 | Zastępca kierownika pierwszej klasy G Corp.    | Season 1: Orientation                                      | Obżarstwo         | Rozerwanie                   |
|       00 | Pomoc kuchenna R.P.M.                          | Season 1: Orientation [Hell’s Chicken]                     | Żądza             | Krwawienie                   |
|       00 | Fikser Warsztatu Różany Klucz                  | Season 2: Reminiscence                                     | Obżarstwo         | Ładunek, Drżenie, Rozerwanie |
|      000 | Południowa Sekcja 4 Stowarzyszenia Zwei        | Standard                                                   | Lenistwo          | —                            |
|      000 | Zastępca kapitana Piratów Dwóch Haków          | Season 3: Bon Voyage                                       | Żądza             | Oddech, Krwawienie           |
|       00 | Wicedowódca Klanu Kurokumo                     | Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości] | Żądza             | Krwawienie                   |
|      000 | Dziedzic Rodu Edgarów                          | Season 4: Clear All Cathy                                  | Przygnębienie     | Zatonięcie                   |
|      000 | Proboszcz La Manchalandu                       | Season 5: Oblivion                                         | Przygnębienie     | Krwawienie, Rozerwanie       |
|      000 | Ocalały z Biura Ognista Pięść                  | Season 5: Oblivion                                         | Żądza             | Oparzenie                    |
|      000 | Wataha Heishou - Gałąź Si                      | Season 6: Zàng Huā Yín                                     | Pycha             | Rozerwanie, Oddech           |
|      000 | Capitano Nocnych Szydeł                        | Walpurgisnacht - VII                                       | Lenistwo          | Drżenie, Krwawienie          |
|      000 | Lobotomy E.G.O:: Lamp                          | Season 7: Kumo no ito · oti on akA                         | Przygnębienie     | Zatonięcie, Oparzenie        |
|      000 | LCE E.G.O:: AEDD                               | Season 7: Kumo no ito · oti on akA [Okresowe Badania LCB]  | Zazdrość          | Ładunek, Rozerwanie          |
|      000 | Szef Biura Jutrzenka                           | Walpurgisnacht - IX                                        | Gniew             | Oparzenie, Drżenie           |
|      000 | Haute Couture:: Le Rouge B2F Kłębowisko Kłębek | Season 8: Punctum                                          | Obżarstwo         | Krwawienie, Ładunek          |

## Profile

### 0 Grzesznik LCB — Gregor
Standard · Limbus Company, LCB

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 0                                                                          |
| Sezon                     | Standard                                                                   |
| HP                        | 72 (+2,48 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Zamach

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          2 |         +7 |      1 |           −1 |    1 |
|          3 | Przygnębienie | Cięcie |          3 |         +7 |      1 |           −1 |    1 |
|          4 | Przygnębienie | Cięcie |          4 |         +7 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 2

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 4

#### Umiejętność 2 (×2): Dźgnięcie

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          3 |        +10 |      1 |           −1 |    1 |
|          3 | Obżarstwo | Przebicie |          4 |        +10 |      1 |           −1 |    1 |
|          4 | Obżarstwo | Przebicie |          5 |        +10 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie (licznik +1)

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: Podatność na Przebicie 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)  
Moneta 1: [Przy trafieniu orłem] Nakłada: Podatność na Przebicie 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 2

#### Umiejętność 3 (×1): Siekanie

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Przebicie |          5 |         +4 |      2 |           −1 |    1 |
|          4 | Lenistwo | Przebicie |          6 |         +4 |      2 |           −1 |    1 |

Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie]: obrażenia +10%  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie]: obrażenia +10%  
Moneta 2: [Przy trafieniu orłem] Odzyskuje HP równe 30% zadanych obrażeń

#### Obrona: Garda

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          8 |         +2 |      1 |           +0 |    1 |
|          4 | Przygnębienie | obrona: blok |          8 |         +3 |      1 |           +0 |    1 |

#### Pasywka bojowa: Przymusowe przetrwanie

*od ulepszenia 1; posiadane 3× Przygnębienie*

Na początku walki odzyskuje 5 pkt HP

#### Pasywka wsparcia: Kod genowy G-0

*od ulepszenia 3; posiadane 3× Przygnębienie*

1 sojusznik z najniższym obecnym HP na początku walki odzyskuje 5 pkt HP

#### Kwestie

- **Pozyskanie Tożsamości:** Hm… Gregor jestem. No, wołaj śmiało, byle nie wtedy, jak śpię.
- **Poranne powitanie:** Całkiem niezły poranek, co?
- **Popołudniowe powitanie:** No, no, choćbyś był nie wiem jak zajęty, najpierw obiad, potem robota.
- **Wieczorne powitanie:** Ciężki dzień, co? Dobra robota.
- **Rozmowa 1:** A co nasz szef porabia na co dzień? Poczęstowałbym cię papierosem… ale chyba nic z tego.
- **Rozmowa 2:** Czego nie znoszę najbardziej? Tych z wyjątkowo długimi czułkami i czarnym pancerzykiem. Najbardziej nie cierpię tego, jak zawzięcie przeżywają: nawet jak wpadną do wody, to widać, że się unoszą i dalej żyją.
- **Rozmowa 3:** Szefie, nie masz może ściereczki do okular… nie, nieważne, głupio zapytałem. Ciesz się, że nie musisz nosić okularów.
- **Rozmowa 4:** Głupio to mówić komuś, kto stracił pamięć… ale czasem myślę, że niektóre wspomnienia można by wyciąć w całości i nie byłoby czego żałować. Rozumiesz, o co chodzi? To jak czekać na koniec wojny, który nigdy nie nadejdzie.
- **Rozmowa 5:** Odcinałem i odcinałem, a to ciągle odrastało. Ta ręka, znaczy. Albo raczej noga… Teraz to już prawie rodzina. Chcąc nie chcąc, musiałem się pogodzić, że jesteśmy na siebie skazani.
- **Bezczynność:** Hm? Szefie? Gdzieś ty już polazł?
- **Wybór do składu:** No, postaram się.
- **Wejście na etap:** Mam iść? Ja…? Ech… No, postaram się, jak mogę.
- **Wybór w walce:** Co jest, masz do mnie sprawę?
- **Rozpoczęcie ataku:** Dobra, idę!
- **Przełamanie wroga:** Ojej, weszło lepiej, niż myślałem.
- **Przełamanie:** Psiakość…
- **Pokonanie wroga:** Łatwizna.
- **Śmierć sojusznika:** No… szefie. Trzeba będzie pokręcić zegarem, co?
- **Udana próba:** Szefie! Tym razem chyba nieźle mi poszło, nie?
- **Nieudana próba:** Chyba mówiłem… Więcej się nie dało.
- **Zwycięstwo:** Uff~ Jakoś wygraliśmy. Dobra robota, szefie.
- **Zwycięstwo EX CLEAR:** Order sobie darujmy. Co innego papierosy, tych nie odmówię.
- **Porażka:** Przepraszam. Dziś jakoś nie mogłem się skupić. Bywają takie dni, nie?

### 00 Południowa Sekcja 6 Stowarzyszenia Liu — Gregor
Standard · Fikserzy, Stowarzyszenie Liu

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Standard                                                                   |
| HP                        | 63 (+2,17 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Pchnięcie w jeden punkt

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          3 |         +2 |      2 |           +5 |    1 |
|          3 | Gniew  | Uderzenie |          4 |         +2 |      2 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Oparzenie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 1

*Od ulepszenia 4:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Oparzenie 1

#### Umiejętność 2 (×2): Nawała

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          4 |         +1 |      3 |           +5 |    1 |
|          3 | Żądza  | Uderzenie |          5 |         +1 |      3 |           +5 |    1 |
|          4 | Żądza  | Uderzenie |          5 |         +2 |      3 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 3: [Przy trafieniu] Nakłada: Oparzenie 3

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu] Nakłada: Oparzenie 3  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu wynosi co najmniej 6, zyskuje na następną turę: Wzrost Mocy Ataku 1

*Od ulepszenia 4:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu] Nakłada: Oparzenie 3  
Moneta 3: [Przy trafieniu] Jeśli [Oparzenie] celu wynosi co najmniej 6, zyskuje na następną turę: Wzrost Mocy Ataku 1

#### Umiejętność 3 (×1): Doskonały cios dłonią

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lenistwo | Uderzenie |          4 |         +2 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu orłem] Nakłada: Oparzenie 1  
Moneta 4: [Przy trafieniu] Nakłada: Oparzenie 3

*Od ulepszenia 4:* Jeśli [Oparzenie] celu wynosi co najmniej 6: obrażenia +10%  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 2: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 3: [Przy trafieniu] Nakłada: Oparzenie 1  
Moneta 4: [Przy trafieniu] Nakłada: Oparzenie 3

#### Obrona: Garda

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |
|          4 | Lenistwo | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |

#### Pasywka bojowa: Zapalenie

*od ulepszenia 2; posiadane 3× Lenistwo*

Od 3. monety umiejętności przy trafieniu nakłada: Oparzenie 1

#### Pasywka wsparcia: Pędzące serce

*od ulepszenia 3; posiadane 5× Lenistwo*

1 najwolniejszy sojusznik: od 3. monety obrażenia +30%

#### Kwestie

- **Pozyskanie Tożsamości:** Szefie, lubisz fajerwerki?
- **Poranne powitanie:** Słońce dziś jasne. Ognia nie zabraknie.
- **Popołudniowe powitanie:** Myślę sobie, czemu wszyscy tak wybiegają, a tu już pora obiadu.
- **Wieczorne powitanie:** No, ja nie mogę, czemu wszyscy mają tyle roboty. Przynajmniej na papierosa powinni dać czas, nie?
- **Rozmowa 1:** Co jest? Jak się nudzisz, możesz tu chwilę ze mną pogadać o niczym.
- **Rozmowa 2:** Patrz, szefie. Jak trzeba ognia, to nie potrzebuję zapalniczki. Ostatnio Ryōshū skończył się ogień, chciałem jej przypalić, a ona się wściekła, że to nieartystyczne.
- **Rozmowa 3:** O Meursaulta pytasz? To… trochę drętwy gość, ale ludzie mówią, że we dwóch świetnie się uzupełniamy.
- **Rozmowa po synchronizacji 1:** Czy proteza nie przeszkadza? Ani trochę. Nawet nie wiesz, jak bardzo brak czucia pomaga w walce. Skoro nie zna bólu, moja ręka jest niezniszczalna. I tyle.
- **Rozmowa po synchronizacji 2:** Nie znoszę pierwszej linii. Gdyby się dało, wolałbym na luzie siedzieć z tyłu i od niechcenia ciskać ogniem.
- **Bezczynność:** Gdzie poszedłeś, szefie? To ja też w tym czasie zapalę…
- **Synchronizacja:** E tam, mówiłem, że nie trzeba. Jeszcze będę musiał się bardziej starać.
- **Wybór do składu:** No to coś popalimy.
- **Wejście na etap:** Nie wiem, czy ciało da radę… ale jak każą iść, trzeba iść.
- **Wybór w walce:** Co jest, szefie?
- **Rozpoczęcie ataku:** Jedziemy z tym.
- **Przełamanie:** Ugh!
- **Przełamanie wroga:** Pali się lepiej, niż myślałem?
- **Pokonanie wroga:** Następny.
- **Śmierć sojusznika:** Mówiłem, żeby uważać…
- **Udana próba:** Lepszy wybór, niż myślałem.
- **Nieudana próba:** Z ogniem wszystko zależy od tego, jak się z nim obchodzisz…
- **Zwycięstwo:** No… mój ostatni cios był niezły, nie?
- **Zwycięstwo EX CLEAR:** Ach, za bardzo się przyłożyłem. Teraz mogę się tym wymawiać przez tydzień.
- **Porażka:** Coś dziś nie chce zapłonąć…

### 000 Zastępca kierownika pierwszej klasy G Corp. — Gregor
Season 1: Orientation · G Corp.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 1: Orientation                                                      |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Rozerwanie                                                                 |
| Data aktualizacji         | 20230227                                                                   |

#### Umiejętność 1 (×3): Rozcięcie

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +3 |      2 |           +5 |    1 |
|          3 | Obżarstwo | Cięcie |          4 |         +3 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Obrażenia +20%  
Moneta 1: [Przy trafieniu orłem] Odzyskuje HP równe 30% zadanych obrażeń.

*Od ulepszenia 2:* [Po wygranym starciu] Obrażenia +40%  
Moneta 1: [Przy trafieniu orłem] Odzyskuje HP równe 50% zadanych obrażeń

*Od ulepszenia 4:* [Po wygranym starciu] Obrażenia +40%  
Jeśli [Rozerwanie] celu wynosi co najmniej 5: moc monety +1  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Umiejętność 2 (×2): Odcięcie kończyn

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          5 |        +10 |      1 |           +5 |    1 |
|          3 | Lenistwo | Cięcie |          6 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 5

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 5  
Moneta 1: [Przy trafieniu orłem] Odzyskuje HP równe 50% zadanych obrażeń

*Od ulepszenia 4:* Jeśli [Rozerwanie] celu wynosi co najmniej 5: obrażenia +50%  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 5  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Umiejętność 3 (×1): Wypatroszenie

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +2 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 4: [Przy trafieniu orłem] Odzyskuje HP równe 100% zadanych obrażeń

*Od ulepszenia 4:* Jeśli [Rozerwanie] celu wynosi co najmniej 5: moc monety +1  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 2: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 3: [Przy trafieniu] Jeśli cel ma efekt [Rozerwanie], dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 4: [Przy trafieniu] Odzyskuje HP równe 100% zadanych obrażeń

#### Obrona: Garda

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Obżarstwo | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |

#### Pasywka bojowa: Awaryjne racje żywnościowe

*od ulepszenia 2; posiadane 4× Obżarstwo*

Jeśli HP jest poniżej 25%, po wygranym starciu odzyskuje 5% HP

#### Pasywka wsparcia: Kod genowy G-3

*od ulepszenia 3; posiadane 4× Obżarstwo*

1 sojusznik z najniższym obecnym HP po wygranym starciu odzyskuje 5 pkt HP

#### Kwestie

- **Pozyskanie Tożsamości:** Melduję się! Gregor, skierowany do pracy w firmie. To zaszczyt uczestniczyć w operacji!
- **Poranne powitanie:** Czołem! Poranny apel bez uwag!
- **Popołudniowe powitanie:** Pora obiadu! Popołudniowe obowiązki też wykonam najlepiej, jak potrafię!
- **Wieczorne powitanie:** Na służbie bez zmian. Czołem!
- **Rozmowa 1:** Kierowniku! Wciąż się przyzwyczajam… ale wszyscy dobrze się mną opiekują, więc nie mam problemów. Pani Rodion czasem mówi, że jestem obrzydliwy… ha, ha, nic nie szkodzi.
- **Rozmowa 2:** Będę walczył bez wahania. Postanowiłem to, odkąd szczęśliwie dostałem szansę na modyfikację ciała.
- **Rozmowa 3:** Ach, ta ręka? Jestem z niej dumny. To wielkie szczęście móc rzucić się w sam środek bitwy… zamiast bezsilnie przyglądać się wojnie.
- **Rozmowa po synchronizacji 1:** Modyfikacji ciała… nie żałuję. Ale… do cywilnego życia już nigdy nie wrócę.
- **Rozmowa po synchronizacji 2:** Ostatnio… staram się w ogóle nie myśleć. Mam wrażenie, że tylko tak wytrzymam.
- **Bezczynność:** Kierowniku? Widzę, że chwilowo się pan oddalił. Pozostaję w gotowości.
- **Synchronizacja:** Czołem! Nadal będę panu służył najlepiej, jak potrafię, Kierowniku!
- **Wybór do składu:** To zaszczyt!
- **Wejście na etap:** Dam z siebie wszystko!
- **Wybór w walce:** Zastępca kierownika pierwszej klasy Gregor!
- **Rozpoczęcie ataku:** Rozkaz!
- **Przełamanie wroga:** Celne trafienie!
- **Przełamanie:** Ngh…
- **Pokonanie wroga:** Załatwiony!
- **Śmierć sojusznika:** Postaram się bardziej…
- **Udana próba:** Kierowniku! Świetna strategia!
- **Nieudana próba:** Zaufał mi pan… a zawiodłem.
- **Zwycięstwo:** To dzięki panu, Kierowniku. Dobra taktyka.
- **Zwycięstwo EX CLEAR:** Zwyciężyliśmy dzięki panu, Kierowniku.
- **Porażka:** Więc… tak wygląda wojna. Nie nadawałem się.

### 00 Pomoc kuchenna R.P.M. — Gregor
Season 1: Orientation [Hell’s Chicken] · Syndykaty, Zaułki, R.P.M.

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 1: Orientation [Hell’s Chicken]                                     |
| HP                        | 76 (+2,7 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +0                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 30%                                                                  |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20230420                                                                   |

#### Umiejętność 1 (×3): Świeżość przede wszystkim

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +2 |      2 |           +1 |    1 |
|          3 | Żądza  | Uderzenie |          4 |         +2 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 1  
Moneta 2: [Przy trafieniu orłem] Nakłada: Krwawienie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Nakłada: Paraliż 1. Jeśli cel ma efekt [Krwawienie], nakłada na następną turę: Paraliż 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 1

*Od ulepszenia 4:* Jeśli [Spętanie] celu wynosi co najmniej 4: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: Paraliż 1. Jeśli cel ma efekt [Krwawienie], nakłada na następną turę: Paraliż 1  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 1

#### Umiejętność 2 (×2): Świeży jesteś?

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          5 |         +8 |      1 |           +0 |    1 |
|          3 | Obżarstwo | Cięcie |          6 |         +8 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Licznik Krwawienia +1, nakłada na następną turę: Spętanie 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu] Licznik Krwawienia +2, nakłada na następną turę: Spętanie 2

*Od ulepszenia 4:* Jeśli szybkość jest o co najmniej 3 większa niż celu: moc monety +3  
Moneta 1: [Przy trafieniu] Licznik Krwawienia +2, nakłada na następną turę: Spętanie 2

#### Umiejętność 3 (×1): Rozbiór składnika

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          5 |         +1 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu] Nakłada: Paraliż 1  
Moneta 3: [Przy trafieniu] Nakłada: Paraliż 1  
Moneta 4: [Przy trafieniu] Odzyskuje HP proporcjonalnie do efektu [Krwawienie] celu (maks. 20%)

*Od ulepszenia 4:* Jeśli licznik Krwawienia celu wynosi co najmniej 10: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 1  
Moneta 2: [Przy trafieniu] Nakłada: Paraliż 1  
Moneta 3: [Przy trafieniu] Nakłada: Paraliż 1  
Moneta 4: [Przy trafieniu] Odzyskuje HP proporcjonalnie do efektu [Krwawienie] celu (maks. 20%)

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          8 |         +5 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: blok |          8 |         +8 |      1 |           +2 |    1 |

#### Pasywka bojowa: Zapakowane placki

*od ulepszenia 2; posiadane 4× Żądza*

Na początku walki odzyskuje 8 pkt HP

#### Pasywka wsparcia: Pomoc w kuchni

*od ulepszenia 3; posiadane 5× Żądza*

1 sojusznik z najniższym HP na początku walki odzyskuje 5 pkt HP  
Ryōshū, Szef kuchni R.P.M.: leczenie HP z pasywki Improwizacja w kuchni +5

#### Kwestie

- **Pozyskanie Tożsamości:** Masz jakieś porządne mięso…?
- **Poranne powitanie:** Rano lokal zamknięty. …To pora, kiedy zdobywamy składniki.
- **Popołudniowe powitanie:** Ryōshū jest na zapleczu. …Lepiej jej nie szukaj. Bo jeszcze ciebie posiekają zamiast mięsa.
- **Wieczorne powitanie:** …Nie kręć się o tej porze przed lokalem. …Omal cię nie wziąłem za składnik.
- **Rozmowa 1:** Ciężko znaleźć świeżych…
- **Rozmowa 2:** Nie jadłeś jeszcze naszych pasztecików…? Schodzą jak świeże bułeczki… Ha, ha.
- **Rozmowa 3:** Że niby powinienem gasić papierosa przy gotowaniu…? Przecież to najlepsza przyprawa, co ty gadasz…?
- **Rozmowa po synchronizacji 1:** Paszteciki, że palce lizać… zjadłbym. Ale bez składników od stałych dostawców to już nie ten smak…
- **Rozmowa po synchronizacji 2:** Trzeba też umieć iść na kompromis… a ona ciągle, że sztuka kulinarna to, sztuka tamto, i zawsze zwala na składniki.
- **Bezczynność:** Mmm… Ta mechaniczna ręka znowu mnie łamie… Co się stało z moją ręką? Hm? A jak myślisz, gdzie mogła się podziać taka świeża ręka?
- **Synchronizacja:** Mnie…? Ha, jednak poznajesz się na prawdziwym szefie kuchni…?
- **Wybór do składu:** Idziemy szukać nowego dostawcy?
- **Wejście na etap:** Oby było coś świeżego.
- **Wybór w walce:** Uch, ale mnie wystraszyłeś! Omal cię nie ciachnąłem.
- **Rozpoczęcie ataku:** Posiekamy!
- **Przełamanie wroga:** Tu ciach~ Tam ciach~
- **Przełamanie:** Ej…
- **Pokonanie wroga:** Uff! Rozbiór skończony~
- **Własna śmierć:** Ach… cholera…
- **Udana próba:** To ten, nie?
- **Nieudana próba:** Hm… To był nieświeży kawałek?
- **Zwycięstwo:** Całkiem niezły urobek.
- **Zwycięstwo EX CLEAR:** Uff… Przesadziłem? Kiedy ja to wszystko zaniosę…
- **Porażka:** Ugh… To pewnie było niesmaczne mięso.

### 00 Fikser Warsztatu Różany Klucz — Gregor
Season 2: Reminiscence · Fikserzy, Warsztat Różany Klucz

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 2: Reminiscence                                                     |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Ładunek, Drżenie, Rozerwanie                                               |
| Data aktualizacji         | 20230608                                                                   |

#### Umiejętność 1 (×3): Odpalenie silnika

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Ładunek (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ładunek (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 2: [Przy trafieniu] Jeśli licznik Drżenia celu wynosi co najmniej 5, nakłada: Rozerwanie 3

#### Umiejętność 2 (×2): Smarowanie łańcucha

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          3 |        +12 |      1 |           +1 |    1 |
|          3 | Zazdrość | Przebicie |          4 |        +12 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Ładunek (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Ładunek (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +2)

#### Umiejętność 3 (×1): Zmielmy ich

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          4 |         +3 |      3 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia. Przy Wybuchu Drżenia licznik Drżenia -2, a  
zużywa licznik Ładunku (maks. 4) i zwiększa licznik Rozerwania o zużytą wartość  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 1  
Moneta 2: [Przy trafieniu] Jeśli cel jest przełamany: obrażenia +10%  
Moneta 3: [Przy trafieniu] Nakłada: Rozerwanie 1  
Moneta 3: [Przy trafieniu] Jeśli cel jest przełamany: obrażenia +10%

*Od ulepszenia 4:* Jeśli Drżenie celu ma licznik co najmniej 5: moc monety +1  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia. Przy Wybuchu Drżenia licznik Drżenia -2, a  
zużywa licznik Ładunku (maks. 4) i zwiększa licznik Rozerwania o zużytą wartość  
Moneta 2: [Przy trafieniu] Nakłada: Rozerwanie 1  
Moneta 2: [Przy trafieniu] Jeśli cel jest przełamany: obrażenia +10%  
Moneta 2: [Przy trafieniu] Jeśli licznik Drżenia celu wynosi co najmniej 5, nakłada: Rozerwanie 3  
Moneta 3: [Przy trafieniu] Nakłada: Rozerwanie 1  
Moneta 3: [Przy trafieniu] Jeśli cel jest przełamany: obrażenia +10%  
Moneta 3: [Przy trafieniu] Jeśli licznik Drżenia celu wynosi co najmniej 5, nakłada: Rozerwanie 3

#### Obrona: Garda

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |          8 |         +5 |      1 |           −1 |    1 |
|          4 | Obżarstwo | obrona: blok |          8 |         +8 |      1 |           −1 |    1 |

#### Pasywka bojowa: Odpalona piła

*od ulepszenia 2; posiadane 4× Obżarstwo*

Rozerwanie nakładane na cele z efektem [Drżenie] +1

#### Pasywka wsparcia: Konserwacja piły

*od ulepszenia 3; posiadane 4× Obżarstwo*

Rozerwanie nakładane przez 1 najwolniejszego sojusznika na cele z efektem [Drżenie] +1

#### Kwestie

- **Pozyskanie Tożsamości:** No, no, mnie też miło… Nie masz przypadkiem zbędnej śrubki?
- **Poranne powitanie:** Niech no policzę~ Rano dwie roboty, po południu trzy… No, na kawkę mogę sobie pozwolić.
- **Popołudniowe powitanie:** Nie widziałeś gdzieś naszej szefowej? Przegrała zakład o placek pieprzowo-paprykowo-pietruszkowy z curry i nagle przepadła.
- **Wieczorne powitanie:** Nocny widok Gniazda zawsze robi wrażenie. Szkoda tylko, że z tych wszystkich świateł żadne nie jest moje.
- **Rozmowa 1:** Słuchaj, przez to twoje tykanie coś mnie nosi, daj chociaż spokojnie zapalić…
- **Rozmowa 2:** Byle zapłata przychodziła na czas. Jak co, to mogą być i przydatne graty na złom.
- **Rozmowa 3:** Zaraz, co jest… Hę? Ach… Spokojnie. Czasem mu odbija… Co? Czego tak daleko odskoczyłeś?
- **Rozmowa po synchronizacji 1:** No, zakładam rękę, jaka akurat potrzebna. Miałem kiedyś taką do podpalania, ale chwila nieuwagi i spaliłem sobie brodę.
- **Rozmowa po synchronizacji 2:** Ty to chyba nadajesz na tych samych falach co ja? Jak po tym zleceniu będziesz mnie jeszcze potrzebował, daj znać przez szefową.
- **Bezczynność:** Nie zostawiaj mnie samego. Ja to tak po cichu łatwo się czuję samotny.
- **Synchronizacja:** Ee, hm… Nie zamierzałem tu siedzieć na stałe… Weźmiesz za to odpowiedzialność?
- **Wybór do składu:** Nie obchodzi mnie, dokąd. Ty prowadź.
- **Wejście na etap:** A. Wymieniłem baterię w ręce czy nie?
- **Wybór w walce:** Co, trzeba coś przejrzeć?
- **Rozpoczęcie ataku:** To co, odpalamy?
- **Przełamanie wroga:** Da się zrobić.
- **Przełamanie:** Ojojoj… Lżej trochę.
- **Pokonanie wroga:** Opłaciło się wczoraj porządnie naostrzyć łańcuch.
- **Własna śmierć:** Trzeba było… wmontować w rękę… samozniszczenie…
- **Udana próba:** E, takimi drobiazgami się nie chełpię. Hm… hm, hm~
- **Nieudana próba:** Ojej, czemu ta ręka dziś taka sztywna… Khm… khm, khm…
- **Zwycięstwo:** Tyle to trzeba było zrobić.
- **Zwycięstwo EX CLEAR:** Co? Premia? Nie odmówię.
- **Porażka:** Ech, psiakość… Smar w ręce nie chciał chwycić… Trochę skrzypiała.

### 000 Południowa Sekcja 4 Stowarzyszenia Zwei — Gregor
Standard · Fikserzy, Stowarzyszenie Zwei

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Standard                                                                   |
| HP                        | 90 (+3 za poziom)                                                          |
| Szybkość (ulepszenia 1–4) | 3–7 / 4–7 / 4–8 / 4–8                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×1 (Norma), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 50%                                                                        |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | —                                                                          |
| Data aktualizacji         | 20230810                                                                   |

#### Umiejętność 1 (×3): Starcie

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +0 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +3 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 2  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Przyspieszenie 1

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 2  
[Po przegranym starciu] Zyskuje Tarczę równą (Wzrost Poziomu Obrony na sobie x 3). Zyskuje na następną turę: Wzrost Poziomu Obrony 1.  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 1

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 2  
[Po przegranym starciu] Zyskuje Tarczę równą (Wzrost Poziomu Obrony na sobie x 5). Zyskuje na następną turę: Wzrost Poziomu Obrony 2.  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Przyspieszenie 2

#### Umiejętność 2 (×2): Elastyczne obezwładnienie

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +2 |      4 |           +0 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +3 |      4 |           +0 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 2  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu orłem] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 4: Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 6: obrażenia +20%

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 3  
[Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +2  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 4: Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 6: obrażenia +30%

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Wzrost Poziomu Obrony 3  
[Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +3  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 6: siła starcia +1  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 2: [Przy trafieniu] Zyskuje na następną turę: Wzrost Poziomu Obrony 1  
Moneta 4: Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 6: obrażenia +40%

#### Umiejętność 3 (×1): Obrońca

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          5 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Nakłada na wszystkich sojuszników: Wzrost Mocy Obrony 2, Wzrost Poziomu Obrony 3.  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 6: moc monety +1  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 10: obrażenia +30%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę na wszystkich sojuszników: Wzrost Poziomu Obrony 3

*Od ulepszenia 4:* [Przy użyciu] Nakłada na wszystkich sojuszników: Wzrost Mocy Obrony 2, Wzrost Poziomu Obrony 3.  
Za każde 6 pkt Wzrostu Poziomu Obrony na sobie: moc monety +1 (maks. 3)  
Jeśli Wzrost Poziomu Obrony na sobie wynosi co najmniej 10: obrażenia +50%  
Moneta 3: [Przy trafieniu] Nakłada na następną turę na wszystkich sojuszników: Wzrost Poziomu Obrony 3

#### Obrona: Najlepsza obrona

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Lenistwo | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje Tarczę równą (Wzrost Poziomu Obrony na sobie x 2)

*Od ulepszenia 4:* [Na początku walki] Zyskuje Tarczę równą (Wzrost Poziomu Obrony na sobie x 2)  
[Przy użyciu] W następnej turze Prowokacja tego slotu umiejętności +5

#### Pasywka bojowa: Tarcza bojowa

*od ulepszenia 2; posiadane 5× Lenistwo*

Jeśli na początku walki jest celem co najmniej 2 ataków, zyskuje: Wzrost Poziomu Obrony 2.  
Jeśli na początku walki HP jest poniżej 50%, zyskuje: Wzrost Poziomu Obrony 3.

#### Pasywka wsparcia: Twoja tarcza

*od ulepszenia 3; posiadane 5× Lenistwo*

Jeśli 1 sojusznik z najwyższym maks. HP jest celem co najmniej 2 ataków, zyskuje: Wzrost Poziomu Obrony 3

#### Kwestie

- **Pozyskanie Tożsamości:** A! Ojej, kliencie… nie pożyczyłbyś na chwilę zapalniczki?
- **Poranne powitanie:** Ojej, od rana taki zabiegany… Nie wyrywaj się tak do przodu. Trzymajmy krok z ochroniarzem, co?
- **Popołudniowe powitanie:** Zjedzmy coś najpierw… kliencie? Jak cukier spadnie, ciężko się bić…
- **Wieczorne powitanie:** Nocą mało świateł, więc ostrożnie… W razie czego trzymaj się blisko mnie. Jasne?
- **Rozmowa 1:** Na odczepnego? Nie wiesz, że najlepsza ochrona to taka, której nie widać? Ktoś tak bystry…
- **Rozmowa 2:** A… rękawica? He, nie wypada przecież od początku obnosić się z bronią ostatniej szansy, nie?
- **Rozmowa 3:** Tu zapalimy i idziemy dalej. No~ wygodnie, że tym razem klient pali, nie? Jest czas na papierosa.
- **Rozmowa po synchronizacji 1:** Hm~ No, no. Chowaj się dobrze z tyłu!
- **Rozmowa po synchronizacji 2:** Jak trzeba, to się robi~ Myślisz, że trzymałbym się przy tobie, nie mając pojęcia o robocie? Byle kto by się w Sekcji 4 nie utrzymał~ Co?
- **Bezczynność:** Mhm~ Jak się tak czeka, to można sobie smacznie zapalić… A, zapalniczka mi nie działa…
- **Synchronizacja:** No~ pora się wykazać? Będę twoją tarczą!
- **Wybór do składu:** No, no. Już idę.
- **Wejście na etap:** Sss… Mówiłem, powoli~
- **Wybór w walce:** E, co się dzieje?
- **Rozpoczęcie ataku:** Za mną!
- **Przełamanie wroga:** Ojej, to już wszystko?
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Zagrożenie wyeliminowane!
- **Własna śmierć:** Ech… przepraszam… kliencie.
- **Udana próba:** I jak, podoba się?
- **Nieudana próba:** E tam… No, czasem nie wychodzi.
- **Zwycięstwo:** No, umowa wykonana. Mówiłem, że nie ma się co martwić?
- **Zwycięstwo EX CLEAR:** Najlepszą obroną jest jednak atak… Ha, słyszałeś o tarczy bojowej?
- **Porażka:** Sss… Misja nieudana… Tsk. Zapłaty nie będzie… Przyjdzie mi przy okazji rzucić palenie na siłę.

### 000 Zastępca kapitana Piratów Dwóch Haków — Gregor
Season 3: Bon Voyage · Syndykaty, Piraci Dwóch Haków

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 3: Bon Voyage                                                       |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom −3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Oddech, Krwawienie                                                         |
| Data aktualizacji         | 20231116                                                                   |

#### Umiejętność 1 (×3): Początek negocjacji

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Przebicie |          4 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Oddech 2  
Moneta 2: [Przy trafieniu orłem] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Oddech 3  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2

*Od ulepszenia 4:* [Przy użyciu] Zyskuje: Oddech 3  
Jeśli Krwawienie celu wynosi co najmniej 7: moc monety +1  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2

#### Umiejętność 2 (×2): Jednostronny interes

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Pycha  | Przebicie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: Oddech (licznik +2)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 3  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 3  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2

*Od ulepszenia 2:* [Przy użyciu] Zyskuje: Oddech (licznik +3)  
Moneta 1: [Przy trafieniu orłem] Zyskuje: Oddech 4  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 3  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: Obrażenia krytyczne +30%

*Od ulepszenia 4:* Za każde 7 pkt Krwawienia celu: moc monety +1 (maks. 2)  
[Przy użyciu] Zyskuje: Oddech (licznik +3)  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech 4  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: [Przy trafieniu] Nakłada: Krwawienie 3  
Moneta 2: [Przy trafieniu krytycznym] Nakłada: Krwawienie 2  
Moneta 2: Obrażenia krytyczne +50%

#### Umiejętność 3 (×1): Przesądzony wynik

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Przebicie |          5 |         +6 |      2 |           +5 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 3 pkt Krwawienia celu zyskuje: Oddech 1 (maks. 5)  
Jeśli Oddech na sobie wynosi co najmniej 7: moc monety +1  
Moneta 1: [Przy trafieniu krytycznym] Licznik Krwawienia +2  
Moneta 2: Zużywa: Amunicja 1  
Moneta 2: Obrażenia krytyczne +50%

*Od ulepszenia 4:* [Przy użyciu] Za każde 3 pkt Krwawienia celu zyskuje: Oddech 1 (maks. 10)  
Oddech na sobie: za każde 7 pkt moc monety +1 (maks. 3)  
Moneta 1: [Przy trafieniu krytycznym] Licznik Krwawienia +2  
Moneta 2: Zużywa: Amunicja 1  
Moneta 2: Obrażenia krytyczne +100%  
Moneta 2: [Po zabiciu wroga] Zyskuje na następną turę: Wzmocnienie Monet Dodatnich 1

#### Obrona: Chwila oddechu

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          4 |        +10 |      1 |           −3 |    1 |
|          4 | Przygnębienie | obrona: unik |          4 |        +10 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [Po udanym uniku] Zyskuje: Oddech 1 (maks. 3 na turę)

*Od ulepszenia 4:* [Po udanym uniku] Zyskuje: Oddech 1 (maks. 5 na turę)

#### Pasywka bojowa: Kule są drogie

*od ulepszenia 2; posiadane 2× Pycha*

- Po trafieniu orłem celu z efektem Krwawienie zyskuje: Nieuczciwy Zysk. (maks. 4)  
- Bez efektu [Amunicja]: zamiast tego przy trafieniu krytycznym zużywa w całości: Nieuczciwy Zysk i zadaje dodatkowe obrażenia równe (5 x zużyta wartość: Nieuczciwy Zysk)% obrażeń.

#### Pasywka bojowa: Kule są drogie

*od ulepszenia 3; posiadane 2× Pycha*

- Stale: ma 7 sztuk Amunicji  
- Po trafieniu orłem celu z efektem Krwawienie zyskuje: Nieuczciwy Zysk. (maks. 4)  
- Po trafieniu monetą zużywającą Amunicję zużywa w całości: Nieuczciwy Zysk i zadaje dodatkowe obrażenia równe (25 x zużyta wartość: Nieuczciwy Zysk)% obrażeń.  
- Bez efektu [Amunicja]: zamiast tego przy trafieniu krytycznym zużywa w całości: Nieuczciwy Zysk i zadaje dodatkowe obrażenia równe (5 x zużyta wartość: Nieuczciwy Zysk)%

#### Pasywka wsparcia: Nowa dziurka do oddychania

*od ulepszenia 3; posiadane 4× Pycha*

Gdy zabije wroga 1 sojusznik, u którego Oddech ma największą wartość, zyskuje na następną turę: Wzrost Obrażeń od Przebicia 1. (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Puuh… No, jestem Gregor, zastępca kapitana Piratów Dwóch Haków. Może dać autograf?
- **Poranne powitanie:** O~ Dzień dobry. A, pogadamy trochę później. Ej~ Melduj no który, jak tam dziś idą boczne interesy~
- **Popołudniowe powitanie:** Na statku nikt sobie spokojnie obiadków nie szykuje. Jak zgłodniejesz, to jest pora na jedzenie i tyle. Oczywiście kto bez pozwolenia grzebie w spiżarni, ląduje przywiązany do masztu.
- **Wieczorne powitanie:** Noc już, chętnie bym wyskoczył na kielicha… Ale ten Hook jak nie wracał, tak nie wraca, tsk. Nawet jakbym chciał się urwać, to nie mogę.
- **Rozmowa 1:** Na perfumach z syren kokosów nie ma. Kasa przychodzi dopiero, jak się sięga po wszystko po trochu. Informacje, tran wielorybi… ludzie!
- **Rozmowa 2:** Że wszędzie węszymy i rozrabiamy? No, piraci, to chyba normalne, nie? … My mamy też solidne plecy.
- **Rozmowa 3:** Oj, chwila, chwila. Zakładnicy? Ostre słowo~ My tylko gościmy ważnych dla naszego interesu klientów. Tyle że trochę twardą ręką.
- **Rozmowa po synchronizacji 1:** A, no tak, tak. To jest groźba. Jak teraz z nami nie pójdziesz, będziesz miał w łbie dziurę na przewiew, mówię ci. Nie, nie, kule są drogie, więc zrobię ją tym hakiem.
- **Rozmowa po synchronizacji 2:** Tylko na chwilkę do kontenera, na chwilkę~ Sss! Czego już się tak trzęsiesz? W środku i tak będziesz się trząsł z zimna, nie trać sił zawczasu~
- **Bezczynność:** Fiuu~ Jak tak sterczę na statku portowym przy jakiejś pierdółkowej robocie, to aż tęsknię za czasami, kiedy z Hookiem łupiliśmy statki na jeziorze…
- **Synchronizacja:** Chcesz wejść w spółkę? Hm~ No, czemu nie. Ty też chyba masz odpowiedni gabaryt. To co, do roboty.
- **Wybór do składu:** Potrzebny zastępca kapitana?
- **Wejście na etap:** Sam się tym zajmę.
- **Wybór w walce:** Zajęty jestem, gadaj z chłopakami.
- **Rozpoczęcie ataku:** Zrobię ci dziurę na przewiew.
- **Przełamanie wroga:** Łopocze jak podarty żagiel.
- **Przełamanie:** Co…
- **Pokonanie wroga:** Heh, nic wielkiego.
- **Własna śmierć:** Ja… nie mogę… zginąć… Środkowy… Palec…
- **Udana próba:** Hmf, otwarcie skrzyni ze skarbem byłoby trudniejsze.
- **Nieudana próba:** Ostrzegałem, że takie rzeczy mi nie wychodzą.
- **Zwycięstwo:** Udany interes. Paru weźmiemy na gości.
- **Zwycięstwo EX CLEAR:** Wszystkich wykosiłem… Mniej z tego kasy. Hm, zajrzyjmy im do portfeli?
- **Porażka:** Ha… Wszystko zapamiętałem. Twarze, imiona… Jak wkroczy Starsza Siostra, będzie po was.

### 00 Wicedowódca Klanu Kurokumo — Gregor
Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości] · Syndykaty, Klan Kurokumo

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 00                                                                         |
| Sezon                     | Season 3: Bon Voyage [Poświęcić Ciało, by Zmiażdżyć Kości]                 |
| HP                        | 76 (+2,6 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +1                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                                            |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Krwawienie                                                                 |
| Data aktualizacji         | 20240222                                                                   |

#### Umiejętność 1 (×3): Cięcie chmur

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Lenistwo | Cięcie |          5 |         +5 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Krwawienie] celu to min. 7: siła starcia +1  
[Po wygranym starciu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 3:* [Przy użyciu] Jeśli [Krwawienie] celu to min. 7: siła starcia +1  
[Po wygranym starciu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Krwawienie] celu to min. 7: siła starcia +2  
[Po wygranym starciu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)

#### Umiejętność 2 (×2): Czarna chmura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          3 |         +5 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          4 |         +5 |      2 |           +2 |    1 |
|          4 | Żądza  | Uderzenie |          5 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 10, nakłada na następną turę: Spadek Mocy Ataku 1

*Od ulepszenia 2:* Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 10, nakłada na następną turę: Spadek Mocy Ataku 1

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 7: siła starcia +2  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 7, nakłada na następną turę: Spadek Mocy Ataku 1

#### Umiejętność 3 (×1): Rozłupanie czarnej chmury

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Przygnębienie | Cięcie |          4 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 7: siła starcia +1  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 1: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 7, nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 7, nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 3: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 10, nakłada na następną turę: Osłabienie Monet Dodatnich 1

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 7: siła starcia +1  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 1: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 7, nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Nakłada: Spadek Poziomu Ataku 1  
Moneta 2: [Przy trafieniu] Jeśli [Krwawienie] celu wynosi co najmniej 7, nakłada na następną turę: Spadek Poziomu Ataku 1  
Moneta 3: [Przy trafieniu orłem] Nakłada: [Krwawienie] 3  
Moneta 3: [Przy trafieniu] Jeśli [Krwawienie] celu to min. 7, nakłada na następną turę: Osłabienie Monet Dodatnich 1

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          8 |         +5 |      1 |           +1 |    1 |
|          4 | Żądza   | obrona: blok |          8 |         +8 |      1 |           +1 |    1 |

#### Pasywka bojowa: Kokuuntō

*od ulepszenia 2; posiadane 4× Żądza*

Po wygranym starciu nakłada: [Krwawienie] 1 (3 razy na turę)

#### Pasywka wsparcia: Styl miecza Kurokumo

*od ulepszenia 3; posiadane 4× Żądza*

Gdy 1 sojusznik o najniższej szybkości trafia wroga z efektem [Krwawienie] co najmniej 10, nakłada na następną turę: Spadek Poziomu Ataku 1 (3 razy na turę)

#### Pasywka wsparcia: Styl miecza Kurokumo

*od ulepszenia 4; posiadane 4× Żądza*

Gdy 1 sojusznik o najniższej szybkości trafia wroga z efektem [Krwawienie] co najmniej 7, nakłada na następną turę: Spadek Poziomu Ataku 1 (3 razy na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Ech, to jest. Pyszne~ Jeszcze jedną flaszeczkę… Hy, hy.
- **Poranne powitanie:** Kac z rana? Nie ma czegoś takiego~ Jak się pije cały dzień, to człowiek ciągle buja w obłokach, nie? Co?
- **Popołudniowe powitanie:** Dziś masz wolne, nie~? Ty też walnij sobie kielicha za dnia! No, chodź tu, siadaj. Hej! Pałeczki i kieliszek dla kolegi!
- **Wieczorne powitanie:** Mhm~ W nocy robi się tu gwarno. O! Na zewnątrz wszystko gra, co? No? To chodź tu, siadaj~ Dawno nie piłeś gorzały ode mnie, nie?
- **Rozmowa 1:** W Syndykacie żyje się prosto~ Robisz dobrze, co ci każą, siekasz, kogo trzeba! I tak masz potem młodszych braci pod sobą~ Tak to idzie!
- **Rozmowa 2:** Aa… Ci, no, jak im tam, Rój Ostrza czy Ród Oszczepa? Dziś w nocy na nich idziemy? Uff… To już ten dzień?
- **Rozmowa 3:** Ej! Strzemienny, strzemienny! Takie coś to się pije, puszczając kolejkę w koło, i idzie w bój z prawdziwą przyjaźnią! Czemu jesteś taki sztywny~ Co?
- **Rozmowa po synchronizacji 1:** No. Czyli to te przybłędy z S Corp. Chłopcy gotowi? Wbijemy im porządnie do łbów, czyj to teren. Naprzód!
- **Rozmowa po synchronizacji 2:** Dalej nie wytrzeźwiałeś? Nie mówiłem, że jak pijemy, to pijemy, a jak robota, to robota? Ha… Nie będę się rozwodził. Zrób za dwóch, to ci daruję. Jazda!
- **Bezczynność:** Mhm~ Ojej, już mi schodzi. Eee, to ja zaczynam pierwszy, co?
- **Synchronizacja:** Uff… Łeb mam jaśniejszy niż kiedykolwiek. I fajka smakuje jak nigdy. Do rozróby… forma idealna.
- **Wybór do składu:** Hę? Teraz mamy iść?
- **Wejście na etap:** Khm, ha! No, klin zaliczony!
- **Wybór w walce:** Mówiłem, żeby nie gadać do mnie w walce! …Co jest?
- **Rozpoczęcie ataku:** Jednym cięciem!
- **Przełamanie wroga:** Czego się tak chwiejesz?
- **Przełamanie:** Agh…
- **Pokonanie wroga:** No ja nie mogę, nudy.
- **Własna śmierć:** Że też… akurat… o niedopitej gorzale… myślę…
- **Udana próba:** O! Udało się! Nie ma nagrody?
- **Nieudana próba:** Ech, ręce mi się trzęsą… Wybacz~
- **Zwycięstwo:** No, jakoś tam twarz uratowaliśmy… Ej, wy. Tylko na tyle was stać?
- **Zwycięstwo EX CLEAR:** Hm~ No, bardzo zadowalające! Dobra, dziś popijawa firmowa! Przyniosę kartę dowódcy, co? Nikt się nie wymiguje!
- **Porażka:** …Nasz oddział. Dziś nikt nie je. Wszyscy do biura i czekać. Dziś wyduszę z was krew do ostatniej kropli…!

### 000 Dziedzic Rodu Edgarów — Gregor
Season 4: Clear All Cathy · Ród Edgarów

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 4: Clear All Cathy                                                  |
| HP                        | 66 (+2,28 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                                      |
| Poziom obrony             | poziom −4                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Zatonięcie                                                                 |
| Data aktualizacji         | 20240404                                                                   |

#### Umiejętność 1 (×3): Sabre Slash

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Cięcie |          4 |         +6 |      1 |           +5 |    1 |
|          3 | Zazdrość | Cięcie |          5 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 3

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +2  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 3

*Od ulepszenia 4:* [Przy użyciu] Moc monety +1 za każde 3 punkty efektu [Zatonięcie] celu (maks. 2)  
[Przy użyciu] Siła starcia +1 za każde 3 licznika efektu [Zatonięcie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 3

#### Umiejętność 2 (×2): Remise

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          4 |         +5 |      2 |           +5 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +6 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 5, zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 2:* [Przy użyciu] Siła starcia +1 za każde 3 licznika efektu [Zatonięcie] celu (maks. 2)  
[Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 5, zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 4:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Siła starcia +1 za każde 3 licznika efektu [Zatonięcie] celu (maks. 2)  
[Po wygranym starciu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Jeśli [Zatonięcie] celu wynosi co najmniej 5, zyskuje na następną turę: [Przyspieszenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

#### Umiejętność 3 (×1): Łowy na koszmary

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Siła starcia +1 za każde 3 licznika efektu [Zatonięcie] celu (maks. 2)  
[Po ataku] Jeśli cel jest w stanie przełamania, nakłada: [Zatonięcie] (licznik +3)  
[Po ataku] Jeśli cel zginął, nakłada na 1 losowego wroga: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 4: [Przy trafieniu] Wchłania [Zatonięcie] celu (wartość 10) i zyskuje na następną turę: [Wzmocnienie Monet Dodatnich] 1, [Wzrost Obrażeń] 1. 50% szans, że powyższy efekt zadziała bez wchłaniania efektu [Zatonięcie]

*Od ulepszenia 4:* [Przy użyciu] Siła starcia +1 za każde 3 licznika efektu [Zatonięcie] celu (maks. 3)  
[Po ataku] Jeśli cel jest w stanie przełamania, nakłada: [Zatonięcie] (licznik +3)  
[Po ataku] Jeśli cel zginął, nakłada na 2 losowych wrogów: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 4: [Przy trafieniu] Wchłania [Zatonięcie] celu (wartość 10) i zyskuje na następną turę: [Wzmocnienie Monet Dodatnich] 1, [Wzrost Obrażeń] 3. 50% szans, że powyższy efekt zadziała bez wchłaniania efektu [Zatonięcie]

#### Obrona: Też chcesz płakać?

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: unik |          3 |        +10 |      1 |           −4 |    1 |
|          4 | Przygnębienie | obrona: unik |          4 |        +10 |      1 |           −4 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Zatonięcie] celu wynosi co najmniej 5: moc monety +1

*Od ulepszenia 4:* [Przy użyciu] Moc monety +1 za każde 3 punkty efektu [Zatonięcie] celu (maks. 3)

#### Pasywka bojowa: Niekończące się koszmary

*od ulepszenia 2; rezonans 3× Przygnębienie*

- Na początku walki za każde 5 pkt różnicy Poczytalności względem początku poprzedniej tury zyskuje: [Wzrost Obrażeń] 1, [Podatność] 1 (maks. 3)  
- Obrażenia +1% za każdy punkt mocy efektu [Zatonięcie] celu (maks. 20%)

#### Pasywka bojowa: Niekończące się koszmary

*od ulepszenia 4; rezonans 3× Przygnębienie*

- Na początku walki za każde 5 pkt różnicy Poczytalności względem początku poprzedniej tury zyskuje: [Wzrost Obrażeń] 1, [Podatność] 1 (maks. 5)  
- Obrażenia +2% za każdy punkt mocy efektu [Zatonięcie] celu (maks. 40%)

#### Pasywka wsparcia: Udręka

*od ulepszenia 3; posiadane 3× Przygnębienie*

Na początku walki 1 sojusznik z najniższą Poczytalnością traci 7 pkt Poczytalności i zyskuje: [Wzrost Obrażeń od Przygnębienia] 1

#### Pasywka wsparcia: Udręka

*od ulepszenia 4; posiadane 3× Przygnębienie*

Na początku walki 1 sojusznik z najniższą Poczytalnością traci 5 pkt Poczytalności i zyskuje: [Wzrost Obrażeń od Przygnębienia] 1

#### Kwestie

- **Pozyskanie Tożsamości:** Ty też przyszedłeś go złapać? Czy może tylko… popatrzeć na ten upadek?
- **Poranne powitanie:** Mógłbyś zamknąć okno? Urodziłem się z takim zdrowiem, że jeden podmuch zimnego wiatru i całą noc wykasłuję płuca.
- **Popołudniowe powitanie:** Nie licz tu na słońce. Chmury się nie rozejdą. Tak samo jak nigdy nie nadejdzie dzień, w którym zagości tu pokój.
- **Wieczorne powitanie:** Ledwie zasnę, budzi mnie szum burzy. Kto wie, może to łomoczą koszmary, które zapomniałem.
- **Rozmowa 1:** Ach, to ty. Czasem odwiedzają mnie niemili goście. Zawarłem chwilowy pakt z kimś, komu na razie muszę powierzyć plecy, choć w każdej chwili możemy znów nawzajem się dźgnąć.
- **Rozmowa 2:** Nie wierzę w te bajki, że im ostrzejszy miecz, tym jaśniejszy umysł. Mój miecz, słono opłacony, jest ostrzejszy niż cokolwiek. A jednak… co noc budzę się i muszę bez końca się zastanawiać, czy to wszystko nie było tylko koszmarem.
- **Rozmowa 3:** Widziałeś kiedyś tamtą rezydencję? Tę, której jedynymi gośćmi zostały burza i pioruny. Daje tylko rozpacz, a jednak, jak na ironię, to właśnie dzięki temu wciąż się trzymam.
- **Rozmowa po synchronizacji 1:** Czasem, gdy widzę bezimienny nagrobek, serce wali mi tak, jakby miało pęknąć. Jeśli domyślasz się dlaczego, powiesz mi?
- **Rozmowa po synchronizacji 2:** Zostawił mi jedną rękę, jakby na pokaz. Wypuścił mnie celowo. Powiedział, że chce dokończyć zabawę w berka, której nie skończyliśmy w dzieciństwie. Wkrótce się okaże, kto kogo złapie.
- **Bezczynność:** Nic nie szkodzi. Przywykłem, że się o mnie zapomina.
- **Synchronizacja:** Tak, pora naostrzyć ostrze.
- **Wybór do składu:** Znalazłeś zwierzynę?
- **Wejście na etap:** Czas żałoby.
- **Wybór w walce:** Chcesz mi coś powiedzieć?
- **Rozpoczęcie ataku:** Ofiaruję ci moje ostrze.
- **Przełamanie wroga:** Chyba nie oczekujesz, że w tej walce będzie choć trochę honoru.
- **Przełamanie:** Nie… Gdybym padł już tutaj, jakże by się ze mnie naśmiewał.
- **Pokonanie wroga:** To dopiero jedno pchnięcie…
- **Własna śmierć:** Czyżby… mgła wreszcie się rozwiała i zobaczę tę osobę, za którą tęskniłem tylko we śnie…
- **Udana próba:** W porównaniu z tym, co dotąd ciąłem… to było łatwe.
- **Nieudana próba:** Nie zdążyłem tego zauważyć.
- **Zwycięstwo:** Do ostatniego pojedynku jeszcze daleko. Nie czas wznosić toasty.
- **Zwycięstwo EX CLEAR:** Oby to ostrze w końcu utkwiło i w jego czarnym sercu.
- **Porażka:** Widać to jeszcze nie był ten czas.

### 000 Proboszcz La Manchalandu — Gregor
Season 5: Oblivion · Krwiopijcy, Trzeci krewniacy, La Manchaland

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion                                                         |
| HP                        | 108 (+3,41 za poziom)                                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×2 (Podatność), Uderzenie ×0,5 (Wytrzymałość) |
| Progi Przełamania (HP)    | 80%                                                                        |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Krwawienie, Rozerwanie                                                     |
| Data aktualizacji         | 20241031                                                                   |

#### Umiejętność 1 (×3): Poświęcenie dla rodziny

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Uderzenie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Obżarstwo | Uderzenie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
- Jeśli własne HP wynosi 50% lub więcej, dodatkowo zyskuje: [Krwawienie] 15  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 1

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Jeśli [Krwawienie] celu to min. 6: moc monety +1  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
- Jeśli własne HP wynosi 50% lub więcej, dodatkowo zyskuje: [Krwawienie] 15  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Moc monety +1 co 6 pkt efektu [Krwawienie] celu (maks. 2)  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
- Jeśli własne HP wynosi 50% lub więcej, dodatkowo zyskuje: [Krwawienie] 15  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 3

#### Umiejętność 2 (×2): Dusząca wina

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Uderzenie |          4 |         +5 |      2 |           +1 |    1 |
|          3 | Pycha  | Uderzenie |          4 |         +6 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
[Przy użyciu] Jeśli [Zużyte Serce] na sobie wynosi co najmniej 5, zużywa: [Krwawa Uczta] (maks. 60); za każde 6 punktów zużytego efektu [Krwawa Uczta] zyskuje: [Ręka Zbroczona Krwią] 1  
- Jeśli [Zużyte Serce] wynosi mniej niż 5, zyskuje: [Krwawienie] 10 i [Ręka Zbroczona Krwią] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 1

*Od ulepszenia 2:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Jeśli [Krwawienie] celu to min. 6: moc monety +1  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
[Przy użyciu] Jeśli [Zużyte Serce] na sobie to min. 5, zużywa: [Krwawa Uczta] (maks. 60); za każde 6 punktów zużytego efektu [Krwawa Uczta] zyskuje: [Ręka Zbroczona Krwią] 1  
- Jeśli [Zużyte Serce] wynosi mniej niż 5, zyskuje: [Krwawienie] 10 i [Ręka Zbroczona Krwią] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 2

*Od ulepszenia 4:* [Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +3  
[Przy użyciu] Moc monety +1 co 6 pkt efektu [Krwawienie] celu (maks. 2)  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
[Przy użyciu] Jeśli [Zużyte Serce] na sobie to min. 5, zużywa: [Krwawa Uczta] (maks. 60); co 6 punktów zużytego efektu [Krwawa Uczta] zyskuje: [Ręka Zbroczona Krwią] 1  
- Jeśli [Zużyte Serce] wynosi mniej niż 5, zyskuje: [Krwawienie] 10 i [Ręka Zbroczona Krwią] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 3

#### Umiejętność 3 (×1): Niezmywalny grzech

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Uderzenie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Przy trafieniu tą umiejętnością odzyskuje HP równe 50% zadanych obrażeń HP (maks. 100 na umiejętność)  
[Przy użyciu] Obrażenia +1% za każdy 1% utraconego HP (maks. 60%)  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zużywa: [Ręka Zbroczona Krwią] w ilości powyżej 10 i zyskuje poniższe efekty  
- Odzyskuje HP równe (zużyta wartość x 3)  
- Jeśli zużyta wartość wynosi co najmniej 10: moc monety +1  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
[Po ataku] Odzyskuje HP równe 10% maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* Przy trafieniu tą umiejętnością odzyskuje HP równe 50% zadanych obrażeń HP (maks. 100 na umiejętność)  
[Przy użyciu] Obrażenia za każdy 1% utraconego HP +1,5% (maks. 90%)  
[Przy użyciu] Jeśli [Krwawienie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zużywa: [Ręka Zbroczona Krwią] w ilości powyżej 10 i zyskuje poniższe efekty  
- Odzyskuje HP równe (zużyta wartość x 3)  
- Jeśli zużyta wartość wynosi co najmniej 10: moc monety +1  
- Jeśli zużyta wartość wynosi 20: ponowne użycie ostatniej monety tej umiejętności  
[Przy użyciu] Zyskuje: [Krwawienie] 10  
[Po ataku] Odzyskuje HP równe 10% maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje: [Ręka Zbroczona Krwią] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2

#### Obrona: Wyblakła cierpliwość

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje: [Zużyte Serce] 3 (1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Jeśli obecne HP to min. 40% maks. HP, zyskuje: [Krwawienie] 5 i wywołuje efekt [Krwawienie] na sobie maks. 3 razy (1 raz na turę. Licznik efektu [Krwawienie] maleje o liczbę wywołań)  
[Na początku walki] Jeśli obecne HP wynosi mniej niż 40% maks. HP, zużywa: [Krwawa Uczta] (maks. 20) i odzyskuje HP równe zużytej wartości efektu [Krwawa Uczta] (1 raz na turę)  
[Na początku walki] Zyskuje: [Zużyte Serce] 3 (1 raz na turę)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 1*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 2*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Samoniszczące oddanie

*od ulepszenia 2; posiadane 5× Żądza*

Na koniec tury sojusznik z najniższą Poczytalnością odzyskuje (10 - wartość efektu [Zużyte Serce] na sobie)/2 pkt Poczytalności (z wyjątkiem siebie oraz sojuszników w Panice lub Korozji E.G.O. Z zaokrągleniem w dół)  
W tej walce po otrzymaniu obrażeń, które sprowadziłyby HP do 0, nie przyjmuje ich, a HP utrzymuje się na 1 do końca tej tury. (1 raz na walkę)

#### Pasywka bojowa: Krwawa uczta

*od ulepszenia 4*

Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [Krwawa Uczta] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Krwawienie].  
Gdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.

#### Pasywka bojowa: Samoniszczące oddanie

*od ulepszenia 4; posiadane 5× Żądza*

Na koniec tury sojusznik z najniższą Poczytalnością odzyskuje (10 - wartość efektu [Zużyte Serce] na sobie) pkt Poczytalności (z wyjątkiem siebie oraz sojuszników w Panice lub Korozji E.G.O)  
W tej walce po otrzymaniu obrażeń, które sprowadziłyby HP do 0, nie przyjmuje ich, a HP utrzymuje się na 1 do końca tej tury. (1 raz na walkę)

#### Pasywka wsparcia: Twarda Krew Don Quixote, forma 6 - Bicz

*od ulepszenia 3; rezonans 3× Żądza*

Gdy sojusznik z najniższym odsetkiem HP trafia atakiem, odzyskuje 3 pkt HP (3 razy na turę)

#### Pasywka wsparcia: Twarda Krew Don Quixote, forma 6 - Bicz

*od ulepszenia 4; rezonans 3× Żądza*

Gdy sojusznik z najniższym odsetkiem HP trafia atakiem, odzyskuje 3 pkt HP (3 razy na turę)  
- Jeśli trafiony cel ma efekt [Krwawienie], dodatkowo odzyskuje 3 pkt HP

#### Kwestie

- **Pozyskanie Tożsamości:** Nawet jeśli wybaczę im w jego zastępstwie… Ojciec mnie nie rozgrzeszy.
- **Poranne powitanie:** Zaraz otwarcie La Manchalandu. Ilu członków Rodziny przyjdzie dziś do mnie… Ile razy powtórzę, że wszystko będzie dobrze?
- **Popołudniowe powitanie:** Był czas, kiedy ani przez chwilę nie wątpiłem, że batoniki z krwi to wielka rzecz. Ile była warta ta wiara, przypominam sobie za każdym razem, kiedy żuję tę grudę ziemi.
- **Wieczorne powitanie:** Widziałeś ręce braci, którzy do mnie przychodzą? Wszyscy co do jednego nie mają paznokci. Bez końca drapią i rozkopują ziemię… A ja zawsze mam dla nich te same słowa. Po prostu… żyjcie. Trzeba wytrwać.
- **Rozmowa 1:** Nasz jedyny posiłek to krew, którą dają nam ludzie. Ach, jakże jest słodka. A szczęście Rodziny na zawsze pogrzebane pod tą ziemią…
- **Rozmowa 2:** Rozmawiając z ludźmi w atrakcji, coś zrozumiałem. Rodzina, odchodząc od zmysłów z pragnienia, bez końca pyta tylko o to, czym je przetrwać… a troski ludzi są naprawdę… bardzo różne.
- **Rozmowa 3:** To też trzeba znieść… Sam wymierzam sobie karę. Tę, której nie może mi wymierzyć Ojciec, bo wyruszył na przygodę.
- **Rozmowa po synchronizacji 1:** Wiem, że żaden sposób, żeby wytrzymać albo zapomnieć o pragnieniu, nic nie daje. Próbowałem wszystkich. Ale… co mogę im powiedzieć, jeśli nie te wyświechtane słowa? Jeśli znasz jakiś sposób… błagam, ja też…! Ja też chcę wiedzieć.
- **Rozmowa po synchronizacji 2:** Chcę się napić krwi… Nie. Nie myśl o tym. Ach, gdzie teraz jest Ojciec? Czy w końcu znalazł ten relikt, który wkłada się na głowę?
- **Bezczynność:** Myślałeś dziś o krwi? Myślałem. A wczoraj? Jak było wczoraj? Wciąż myślisz o krwi? Oczywiście. To jesteś pewien, że jutro też będziesz? Nie, nie wolno. Ale czy my, Krwiopijcy, w ogóle potrafimy nie myśleć?
- **Synchronizacja:** Choćbym zakrył hańbę maską… pragnienie, które noszę w sobie, wciąż mnie dręczy.
- **Wybór do składu:** Jeśli taka twoja wola.
- **Wejście na etap:** Oby i dziś udało mi się nie postradać zmysłów.
- **Wybór w walce:** Rozmowa później… Teraz… nie mam na to czasu.
- **Rozpoczęcie ataku:** Ty też jesteś grzesznikiem?
- **Przełamanie wroga:** I to wybaczę…
- **Przełamanie:** Ból, który trzeba znieść…
- **Pokonanie wroga:** …Śpij na wieki.
- **Własna śmierć:** Ha. Nareszcie… od głodu…
- **Udana próba:** Jeśli coś ci ciąży… to następnym… razem też przyjdź.
- **Nieudana próba:** Daj mi… chwilę. W głowie znów mam tylko krew…
- **Zwycięstwo:** To tylko chwilowe pragnienie. Nie wolno, upojony zwycięstwem, gasić go krwią. Absolutnie nie wolno.
- **Zwycięstwo EX CLEAR:** Krew… tyle krwi się przelewa… Łyk, nie, choćby kroplę, daj mi! Nawet jeśli Ojciec mi nie wybaczy!!
- **Porażka:** Nie dość, że sprzeciwiłem się woli Ojca, to jeszcze łaknąłem krwi… Ta żałosna porażka to zasłużona kara.

### 000 Ocalały z Biura Ognista Pięść — Gregor
Season 5: Oblivion · Fikserzy, Biuro Ognista Pięść

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 5: Oblivion                                                         |
| HP                        | 82 (+2,95 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×2 (Podatność), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 70% / 0%                                                                   |
| Grzech wyróżniony         | Żądza                                                                      |
| Słowa kluczowe            | Oparzenie                                                                  |
| Data aktualizacji         | 20250306                                                                   |

#### Umiejętność 1 (×3): Strumień ognia

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Uderzenie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Żądza  | Uderzenie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 15, by nałożyć: [Oparzenie] (licznik +1)

*Od ulepszenia 2:* Jeśli [Oparzenie] celu wynosi co najmniej 3: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 15, by nałożyć: [Oparzenie] (licznik +1)

*Od ulepszenia 4:* Moc monety +1 za każde 3 punkty Oparzenia celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 15, by nałożyć: [Oparzenie] (licznik +2)

#### Umiejętność 2 (×2): Spalę każdą kroplę twojej plugawej krwi

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Uderzenie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Gniew  | Uderzenie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Jeśli [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Jeśli ma efekt [Przegrzane Paliwo]: przy zużyciu efektu [Paliwo z 12. Dzielnicy] obrażenia tej monety +10%  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] 1 na 2 wrogów z najniższą mocą efektu [Oparzenie]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] (licznik +1) na 1 wroga z najniższym licznikiem efektu [Oparzenie]

*Od ulepszenia 2:* Jeśli [Oparzenie] celu to min. 6: moc monety +1  
Przy zużyciu efektu [Paliwo z 12. Dzielnicy] obrażenia tej monety +10%  
- Jeśli ma efekt [Przegrzane Paliwo], zamiast tego obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] 1 na 2 wrogów z najniższą mocą efektu [Oparzenie]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] (licznik +1) na 2 wrogów z najniższym licznikiem efektu [Oparzenie]

*Od ulepszenia 4:* Moc monety +1 co 6 punktów efektu [Oparzenie] celu (maks. 2)  
Przy zużyciu efektu [Paliwo z 12. Dzielnicy] obrażenia tej monety +15%  
- Jeśli ma efekt [Przegrzane Paliwo], zamiast tego obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] 2 na 2 wrogów z najniższą mocą efektu [Oparzenie]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zużywa: [Paliwo z 12. Dzielnicy] 10, by nałożyć: [Oparzenie] (licznik +1) na 2 wrogów z najniższym licznikiem efektu [Oparzenie]

#### Umiejętność 3 (×1): Ognista Pięść

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Uderzenie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Uderzenie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Jeśli [Oparzenie] celu ma licznik co najmniej 3: moc monety +1  
[Przy użyciu] Moc bazowa +1 za każde 6 punktów efektu [Oparzenie] celu (maks. 2)  
[Przy użyciu] Zużywa: [Paliwo z 12. Dzielnicy] (maks. 25); obrażenia +1% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 25%)  
- Jeśli ma efekt [Przegrzane Paliwo]: obrażenia +3% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 75%)  
[Po ataku] Jeśli cel zginął lub ta umiejętność zużyła efekt [Paliwo z 12. Dzielnicy], zyskuje na następną turę: [Wzrost Obrażeń od Uderzenia] 1  
Moneta 1: [Przy trafieniu] Jeśli zużyto efekt [Paliwo z 12. Dzielnicy], nakłada: [Oparzenie] 1, [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli zużyto efekt [Paliwo z 12. Dzielnicy], nakłada: [Oparzenie] 1, [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Obrażenia +1% za każdy punkt efektu [Paliwo z 12. Dzielnicy] zużytego przez tę umiejętność (maks. 25%)  
- Jeśli ma efekt [Przegrzane Paliwo]: obrażenia +3% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 75%)

*Od ulepszenia 4:* Moc monety +1 za każde 3 licznika efektu [Oparzenie] celu (maks. 2)  
[Przy użyciu] Moc bazowa +1 co 6 pkt efektu [Oparzenie] celu (maks. 3)  
[Przy użyciu] Zużywa: [Paliwo z 12. Dzielnicy] (maks. 25); obrażenia +2% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 50%)  
- Jeśli ma efekt [Przegrzane Paliwo]: obrażenia +4% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 100%)  
[Po ataku] Jeśli cel zginął lub ta umiejętność zużyła efekt [Paliwo z 12. Dzielnicy], zyskuje na następną turę: [Wzrost Obrażeń od Uderzenia] 2  
Moneta 1: [Przy trafieniu] Jeśli zużyto efekt [Paliwo z 12. Dzielnicy], nakłada: [Oparzenie] 2, [Oparzenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Jeśli zużyto efekt [Paliwo z 12. Dzielnicy], nakłada: [Oparzenie] 2, [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Obrażenia +2% za każdy pkt efektu [Paliwo z 12. Dzielnicy] zużytego przez tę umiejętność (maks. 50%)  
- Jeśli ma efekt [Przegrzane Paliwo]: obrażenia +4% za każdy punkt zużytego efektu [Paliwo z 12. Dzielnicy] (maks. 100%)

#### Obrona: Muszę iść dalej, za siostrę

| Ulepszenie | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | obrona: kontra |          9 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Paliwo z 12. Dzielnicy] 100  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Paliwo z 12. Dzielnicy] 100  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1

#### Pasywka bojowa: Specjalne paliwo warsztatowe z Dystryktu 12

*od ulepszenia 1*

Na start ma: [Paliwo z 12. Dzielnicy] 100  
- Gdy wartość przekracza 50, zamienia się w: [Paliwo z 12. Dzielnicy]  
- Gdy wartość wynosi 50 lub mniej, [Paliwo z 12. Dzielnicy] zamienia się w: [Przegrzane Paliwo]

#### Pasywka bojowa: Specjalne paliwo warsztatowe z Dystryktu 12

*od ulepszenia 2*

Na start ma: [Paliwo z 12. Dzielnicy] 100  
- Gdy wartość przekracza 50, zamienia się w: [Paliwo z 12. Dzielnicy]  
- Gdy wartość wynosi 50 lub mniej, [Paliwo z 12. Dzielnicy] zamienia się w: [Przegrzane Paliwo]

#### Pasywka bojowa: Tylko ja przeżyłem…

*od ulepszenia 2; rezonans 3× Gniew*

Obrażenia +0,2% za każdy punkt efektów [Paliwo z 12. Dzielnicy], [Przegrzane Paliwo] zużytych w tej walce (maks. 40%)  
- Jeśli główny cel to \<Krwiopijca> lub \<Bukłak Krwi> albo suma efektu [Oparzenie] i licznika efektu [Oparzenie] celu wynosi co najmniej 30, zamiast tego obrażenia +0,3% (maks. 60%)  
  
Jeśli [Paliwo z 12. Dzielnicy], [Przegrzane Paliwo] wynosi co najmniej 1, to po przełamaniu lub zabiciu wroga z efektem [Oparzenie]: u 2 losowych wrogów bez efektu [Oparzenie] lub z najniższym licznikiem efektu [Oparzenie]: [Oparzenie] (licznik +2) (1 raz na turę)  
- W skupionej walce nakłada na części

#### Pasywka wsparcia: Oby to były stroje naszego biura…

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 najszybsza Tożsamość trafia atakiem: za każde 6 punktów efektu [Oparzenie] celu obrażenia od Gniewu +5% (maks. 20%)

#### Kwestie

- **Pozyskanie Tożsamości:** To… strój naszego Biura Ognista Pięść.
- **Poranne powitanie:** Choć słońce wzeszło, tu nic się nie zmienia. Zgniłe powietrze, wilgotne ściany, ciasny pokój, do którego nie wpada ani jeden promyk… Że w takiej suterenie też były czasy, kiedy żywiliśmy jakąś tam nadzieję… teraz wydaje się to żartem.
- **Popołudniowe powitanie:** A, lepiej wyjść trochę wcześniej. Ta odprawa, na której gadają bzdury w P Corp., zaczyna się w południe. Znam już ją na pamięć, aż mi uszami wychodzi… ale i tak staram się słuchać. Informacje, które zostawili zmarli, się przydają. Czy przy łapaniu Krwiopijców. Czy kiedy trzeba uciec żywym.
- **Wieczorne powitanie:** Kiedy to przeklęte wesołe miasteczko się otwiera i słychać muzykę… przez chwilę widzę ukochanych ludzi w znajomych strojach. Wiem, że to wszystko przywidzenie, a i tak szukam w nim pociechy… Pora chyba z tym skończyć.
- **Rozmowa 1:** Nie zamierzam zostać Łowcą Krwiopijców. Nie nienawidzę tych potworów, Krwiopijców, tak jak oni. Chcę po prostu… jako ocalały z Biura Ognista Pięść spalić La Manchaland.
- **Rozmowa 2:** Z jakiego Warsztatu ta ręka? Ha. To był chyba warsztat w Zaułkach, otwarty niecały miesiąc wcześniej. Właściciel był nowy i chyba bez znajomości, bo nikt tam nie zaglądał… ale talent miał. No, dzięki temu dało się kupić coś porządnego za grosze.
- **Rozmowa 3:** Pada… Jak sobie przypomnę, szefowa tak nie cierpiała deszczu. Mówiła, że ogień się nie chce palić i człowiek cały przemaka… Wtedy było mi wszystko jedno, ale teraz ja też nie lubię deszczu. Bo jak pada, wesołe miasteczko się nie otwiera.
- **Rozmowa po synchronizacji 1:** Nie zamierzam się wykazywać byle jakimi zasługami, żeby z premii jakoś wiązać koniec z końcem. Zmarli by mi tego nie wybaczyli. Ja… będę palić do końca. To odrażające wesołe miasteczko, stroje, w które ubrali szefową, wszystko.
- **Rozmowa po synchronizacji 2:** No, i o to chodzi. Zamiast trząść się jak człowiek ze strachu przed wodą, rzucać się jak zwierzę na widok krwi, której tak łaknęliście, a która zagotowała się w ogniu i przywarła… To bardziej w stylu Krwiopijcy, nie?
- **Bezczynność:** …Masz papierosa? Bo mi… został już tylko ogień.
- **Synchronizacja:** Nawet w tym zimnym Mieście… przynajmniej zemsta powinna być gorąca, nie?
- **Wybór do składu:** Paliwa przygotowałem w bród.
- **Wejście na etap:** …Słychać muzykę na wejście.
- **Wybór w walce:** Dokończymy rozmowę… po zamknięciu.
- **Rozpoczęcie ataku:** Zobaczymy, ile wytrzymasz.
- **Przełamanie wroga:** Ostatnich słów chyba nie masz?
- **Przełamanie:** Uff… W porządku. Ranę przypaliłem.
- **Pokonanie wroga:** …Wszystko spłonęło?
- **Własna śmierć:** Ech… Chyba trochę za wcześnie… żeby się z nimi spotkać…
- **Udana próba:** Żeby jakoś przeżyć, robiłem już prawie wszystko.
- **Nieudana próba:** …Następnym razem pójdzie lepiej.
- **Zwycięstwo:** I tym razem utknąłem tutaj… Następnym razem i tę przeklętą paradę, która czeka dalej… zamienię w morze ognia.
- **Zwycięstwo EX CLEAR:** Widzisz, szefowo… Co mówiłem? Mówiłem, że wrócę i wszystko spalę.
- **Porażka:** …Następnym razem spalę więcej. Nie zostawię wam ani kropli krwi do picia, nic.

### 000 Wataha Heishou - Gałąź Si — Gregor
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

#### Umiejętność 1 (×3): Wężowy kieł

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu to min. 10: moc monety +1  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu krytycznym] Jeśli ma efekt [Wężowe Ramię], nakłada: [Rozerwanie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Co 10 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Przy użyciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu krytycznym] Jeśli ma efekt [Wężowe Ramię], nakłada: [Rozerwanie] (licznik +1)

#### Umiejętność 2 (×2): Cięcie spoza pola widzenia

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Obżarstwo | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu to min. 10: moc monety +1  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +1)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Jeśli [Oddech] to min. 30, zużywa: [Oddech] 10, by ponownie użyć monety (maks. 1 raz)  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

*Od ulepszenia 4:* [Przy użyciu] Co 10 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 2)  
[Po wygranym starciu] Nakłada: [Rozerwanie] (licznik +2)  
[Po wygranym starciu] Zyskuje: [Oddech] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Jeśli [Oddech] to min. 30, zużywa: [Oddech] 10, by ponownie użyć monety (maks. 1 raz)  
Moneta 3: [Przy trafieniu] Nakłada: [Wyrok [Jad]]  
Moneta 3: [Przy trafieniu krytycznym] Zyskuje: [Wężowe Ramię] 1

#### Umiejętność 3 (×1): Przebijające ramię wężowych nożyc [絶巳捥徹]

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Przebicie |          8 |        +12 |      1 |           +4 |    1 |
|          4 | Zazdrość | Przebicie |          8 |        +14 |      1 |           +4 |    1 |

*Od ulepszenia 3:* [Przy użyciu] Za każde 8 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 4)  
- Jeśli ma efekt [Wężowe Ramię], zamiast tego za każde 5 pkt tej sumy mocy efektów [Oddech] i [Rozerwanie]: moc monety +1 (maks. 6)  
[Przy użyciu] Zyskuje: [Wężowe Ramię] 3  
[Po wygranym starciu] Jeśli [Rozerwanie] celu wynosi co najmniej 5, zyskuje: [Oddech] 5  
Moneta 1: Obrażenia +5% za każdy punkt sumy (moc efektu [Rozerwanie] celu + moc efektu [Oddech] na sobie) (maks. 150%)  
Moneta 1: Jeśli ma efekt [Wężowe Ramię]: obrażenia krytyczne +75%  
Moneta 1: [Przy trafieniu] Zużywa: [Wyrok [Jad]] 2  
Moneta 1: [Przy trafieniu krytycznym] Zużywa: [Wyrok [Jad]] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

*Od ulepszenia 4:* [Przy użyciu] Za każde 8 pkt sumy mocy efektu [Oddech] na sobie i efektu [Rozerwanie] celu: moc monety +1 (maks. 4)  
- Jeśli ma efekt [Wężowe Ramię], zamiast tego za każde 5 pkt tej sumy mocy efektów [Oddech] i [Rozerwanie]: moc monety +1 (maks. 6)  
[Przy użyciu] Zyskuje: [Wężowe Ramię] 3  
[Po wygranym starciu] Jeśli [Rozerwanie] celu wynosi co najmniej 5, zyskuje: [Oddech] 5  
Moneta 1: Obrażenia za każdy punkt sumy (moc efektu [Rozerwanie] celu + moc efektu [Oddech] na sobie) +10% (maks. 200%)  
Moneta 1: Jeśli ma efekt [Wężowe Ramię]: obrażenia krytyczne +100%  
Moneta 1: [Przy trafieniu] Zużywa: [Wyrok [Jad]] 2  
Moneta 1: [Przy trafieniu krytycznym] Zużywa: [Wyrok [Jad]] 3  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Wyrok [Jad]]

#### Obrona: Kopnięcie z obrotu [反蹴]

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |          2 |         +8 |      1 |           +0 |    1 |
|          4 | Obżarstwo | obrona: blok |          3 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje na następną turę: [Wężowe Ramię] 3  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje na następną turę: [Wężowe Ramię] 3  
[Przy użyciu] Jeśli [Oddech] na sobie to min. 10: moc monety +1  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Mutacja Heishou [Si]

*od ulepszenia 2; posiadane 5× Obżarstwo*

Jeśli cel ma efekt [Wyrok [Jad]]: obrażenia +5% za każdy punkt efektu [Wężowe Ramię] na sobie (maks. 15%)  
Gdy po zużyciu efektu [Wyrok [Jad]] przez tę jednostkę jego wartość spada do 0, zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 1 (maks. 2)

#### Pasywka wsparcia: Jak wąż: giętki, rozciągliwy i nieprzewidywalny

*od ulepszenia 3; posiadane 4× Obżarstwo*

Po śmierci tej jednostki w walce nakłada co turę na początku walki: [Oddech] 2 na 1 Tożsamość o najwcześniejszej pozycji w składzie spośród później wchodzących z rezerwy

#### Kwestie

- **Pozyskanie Tożsamości:** No, to jest jeszcze ludzka ręka. A ja myślałem, że po tym zabiegu obie ręce zmienią mi się w węże.
- **Poranne powitanie:** Jak ktoś cię używa całą noc, to rano powinien dać odpocząć. A ten nowy pan ciągle woła i z rana. No, dopiero co podpisał kontrakt, to może nie wiedzieć~ Później będzie tak oszczędzał, że przegapi, kiedy trzeba użyć.
- **Popołudniowe powitanie:** Na początku myślałem, że to ze stresu po rzuceniu fajek zostały ze mnie skóra i kości, a to chudzielstwo to działanie pigułki Si. Trzeba przywyknąć~ Wygląda paskudnie, ale na zadaniach takie cienkie ciało się przydaje.
- **Wieczorne powitanie:** O tej porze w Daguanyuan robi się naprawdę cicho. W takim wygodnym, pięknym domu… nie mogą spokojnie spać, tylko wstrzymują oddech. Heishou Heishou, ale bycie panem też chyba nie jest takie fajne.
- **Rozmowa 1:** No… każda Gałąź Heishou robi co innego, więc wężom lepiej być giętkimi. I w myśleniu, i w działaniu. My musimy załatwiać sprawy po cichu, a jak będziemy się zachowywać jak te bojowe koguty, co rzucają się w ogień i wodę, to nic z tego nie wyjdzie.
- **Rozmowa 2:** Ręka, która się tak wydłuża… dla przeciwnika to pewnie spory kłopot. Trudno ocenić odległość, a do tego w ogóle nie wiadomo, kiedy i z której strony spadnie cios.
- **Rozmowa 3:** Heishou stoją krok z boku krzywd i długów wdzięczności Hongyuan. Dzięki temu nic nas nie krępuje przy zadaniach. Urazę żywi się do kogoś bliskiego. Chować urazę do obcego narzędzia, które na chwilę wyskoczy i zniknie, to chyba dziwne, co?
- **Rozmowa po synchronizacji 1:** Służyłem już wszystkim rodom w Hongyuan, jakie są. I wytępionym Kongom, i Shi, kiedy pełzali po dnie, i potężnym Jia. Jak o tym pomyśleć, to długo już żyję. Chyba pora umierać, a ja tylko zrzucam skórę i znów wracam żywy…
- **Rozmowa po synchronizacji 2:** Długo przetrwałem… ale niewiele to znaczy. Życie robi się coraz bardziej obojętne: umrzesz, to umrzesz. Przeżyjesz, to przeżyjesz. A jak już nie zostanie nawet uczucie do zeszlifowania… wtedy stoisz na progu śmierci. Nic innego.
- **Bezczynność:** …Pan już zdążył wydać rozkaz? O rany… to nie czas się gapić w sufit. Chodźmy szybko.
- **Synchronizacja:** Nie ma co strzelać oczami. Już się zwinąłem do skoku, jak niby uciekniesz?
- **Wybór do składu:** Słyszycie, jak gdzieś pełznie wąż?
- **Wejście na etap:** Ta trasa… jest niezła, żeby się zakraść, owszem.
- **Wybór w walce:** Mówiłem, żeby nie podchodzić do zwiniętego węża.
- **Rozpoczęcie ataku:** No, zastanów się dobrze, z której strony.
- **Przełamanie wroga:** Tego się chyba nie spodziewałeś?
- **Przełamanie:** Hp…
- **Pokonanie wroga:** Czyste ukąszenie.
- **Własna śmierć:** Uff… jednak ten dzień nadszedł.
- **Udana próba:** Mówiłem, że to nic trudnego, panie.
- **Nieudana próba:** Smoczy łeb, wężowy ogon.
- **Zwycięstwo:** Paru się wymknęło… ale skoro trafił ich jad Wyroku, długo nie pożyją. Pan powinien być zadowolony, wracajmy.
- **Zwycięstwo EX CLEAR:** No to… niedługo rozstanę się z tym panem. Widać do samego końca wyciska ze mnie, co się da, więc żalu nie będzie.
- **Porażka:** Przez jakiś czas trzeba będzie pełzać z opuszczoną głową. Zawaliłem nie takie znowu trudne zadanie, to chyba długo z tym panem nie pobędę, co?

### 000 Capitano Nocnych Szydeł — Gregor
Walpurgisnacht - VII · Syndykaty, Nocne szydło

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - VII                                                       |
| HP                        | 69 (+2,39 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–4 / 2–5 / 3–6 / 3–6                                                      |
| Poziom obrony             | poziom −2                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                                            |
| Grzech wyróżniony         | Lenistwo                                                                   |
| Słowa kluczowe            | Drżenie, Krwawienie                                                        |
| Data aktualizacji         | 20251106                                                                   |

#### Umiejętność 1 (×3): Cios w szczelinę

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Przebicie |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Lenistwo | Przebicie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma efektów [Krwawienie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1

*Od ulepszenia 4:* [Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
[Przy użyciu] Moc monety +1 co 6 punktów sumy efektów [Krwawienie] i [Drżenie] celu (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1

#### Umiejętność 2 (×2): Stiletto Doppio

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Żądza  | Przebicie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Po wygranym starciu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli suma efektów [Krwawienie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Po wygranym starciu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1  
Moneta 3: [Przy trafieniu] Jeśli HP wroga (Korpusu) wynosi 20% lub mniej, używa ‘Mercé’

*Od ulepszenia 4:* [Przy użyciu] Moc monety +1 co 6 punktów sumy efektów [Krwawienie] i [Drżenie] celu (maks. 2)  
[Po wygranym starciu] Nakłada: [Drżenie] 1. Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rana] 1  
Moneta 3: [Przy trafieniu] Jeśli HP wroga (Korpusu) wynosi 20% lub mniej lub cel ma efekt [Śmiertelna Rana], używa ‘Mercé’

#### Umiejętność 3 (×1): Execution

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Pycha  | Przebicie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* [Przed użyciem] Jeśli cel ma efekt [Głęboka Rana], aktywuje się zamiast tego jako ‘Nocne szydło’ (1 raz na turę)  
[Przy użyciu] Jeśli suma efektów [Krwawienie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
[Po wygranym starciu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Rana] 1  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Krwotok])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli cel jest w stanie przełamania, HP wroga (Korpusu) wynosi 20% lub mniej lub cel ma efekt [Śmiertelna Rana], używa ‘Mercé’

*Od ulepszenia 4:* [Przed użyciem] Jeśli cel ma efekt [Głęboka Rana], aktywuje się zamiast tego jako ‘Nocne szydło’ (1 raz na turę)  
[Przy użyciu] Moc monety +1 co 6 punktów sumy efektów [Krwawienie] i [Drżenie] celu (maks. 2)  
[Po wygranym starciu] Nakłada: [Drżenie] 2. Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3, [Drżenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Rana] 1  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Krwotok])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli cel jest w stanie przełamania, HP wroga (Korpusu) wynosi 20% lub mniej lub cel ma efekt [Śmiertelna Rana], używa ‘Mercé’

#### Umiejętność 4 (×0): Mercé

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          2 | Lenistwo | Przebicie |          3 |         +6 |      1 |           +2 |    1 |
|          4 | Lenistwo | Przebicie |          4 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 2:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych i nie pozwala zdobywać zasobów E.G.O  
Za każde 20% HP utraconego przez wroga (Korpus): moc monety +1 (maks. 2)  
Jeśli HP wroga (Korpusu) wynosi 20% lub mniej: obrażenia +80%  
Moneta 1: [Przy trafieniu] Nakłada: [Rana] 1

*Od ulepszenia 4:* [Wyklucza starcie]  
Ta umiejętność nie aktywuje umiejętności obronnych i nie pozwala zdobywać zasobów E.G.O  
Co 20% HP utraconego przez wroga (Korpus): moc monety +1 (maks. 4)  
Obrażenia rosną o odsetek HP utraconego przez wroga (Korpus)  
- Jeśli HP wroga (Korpusu) wynosi 20% lub mniej, zamiast tego obrażenia +120%  
[Przy użyciu] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rana] 1

#### Umiejętność 5 (×0): Nocne szydło

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Pycha  | Przebicie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Obrażenia +10% za każdy punkt sumy efektu [Przyspieszenie] na sobie i efektu [Spętanie] celu (maks. 40%)  
Jeśli HP wroga (Korpusu) wynosi 20% lub mniej: obrażenia +50%  
[Przy użyciu] Moc monety +1 za każde 4 punkty sumy efektów [Krwawienie] i [Drżenie] celu (maks. 2)  
[Po wygranym starciu] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 4, [Drżenie] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Krwotok])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli cel ma efekt [Spętanie], wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] W następnej turze efekt [Głęboka Rana] celu zmienia się w: [Śmiertelna Rana]

*Od ulepszenia 4:* Obrażenia +15% za każdy punkt sumy efektu [Przyspieszenie] na sobie i efektu [Spętanie] celu (maks. 60%)  
Jeśli cel ma Tarczę: obrażenia +30% (w skupionej walce liczy się Korpus lub część)  
Obrażenia rosną o odsetek HP utraconego przez wroga (Korpus)  
- Jeśli HP wroga (Korpusu) wynosi 20% lub mniej, zamiast tego obrażenia +100%  
[Przy użyciu] Nakłada: [Spadek Poziomu Obrony] 5  
[Przy użyciu] Moc monety +1 co 4 punkty sumy efektów [Krwawienie] i [Drżenie] celu (maks. 3)  
[Po wygranym starciu] Nakłada: [Drżenie] 4. Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 4, [Krwawienie] (licznik +1)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] 4, [Drżenie] (licznik +2)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Krwotok])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli cel ma efekt [Spętanie], wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] W następnej turze efekt [Głęboka Rana] celu zmienia się w: [Śmiertelna Rana]

#### Obrona: W potrzasku

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |        +10 |      1 |           +0 |    1 |
|          4 | Żądza   | obrona: blok |          3 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
[Przy użyciu] Jeśli suma efektów [Krwawienie] i [Drżenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] W tej turze limit użyć ‘Mercé’ z efektu ‘Czyściciel Famiglie’ rośnie do 2 na turę  
[Na początku walki] Zyskuje na następną turę: [Przyspieszenie] 1 (1 raz na turę)  
[Przy użyciu] Moc monety +1 za każde 6 punktów sumy efektów [Krwawienie] i [Drżenie] celu (maks. 2)  
[Po wygranym starciu] Nakłada: [Drżenie] 2  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Bezbolesna litość

*od ulepszenia 2*

‘Mercé’ Gregora, Capitano Nocnych Szydeł, można użyć maks. 2 razy na turę, nie licząc ponownych użyć przez efekty zewnętrzne

#### Pasywka bojowa: Czyściciel Famiglie

*od ulepszenia 2; posiadane 2× Lenistwo, posiadane 2× Żądza*

Gdy zabija wroga lub niszczy część, zyskuje na następną turę: [Wzrost Mocy Przebicia] 1 (1 raz na turę)  
  
Przy użyciu podstawowej umiejętności ataku, jeśli cel jest wolniejszy od tej jednostki, nakłada na cel: [Spadek Mocy Obrony] 1 za każde 2 pkt różnicy szybkości (maks. 1 na turę)  
  
Gdy sojusznik kończy podstawową umiejętność ataku przeciw wrogowi, a HP wroga (Korpusu) wynosi 20% lub mniej, używa na nim ‘Mercé’ (1 raz na turę)

#### Pasywka bojowa: Bezbolesna litość

*od ulepszenia 4*

‘Mercé’ Gregora, Capitano Nocnych Szydeł, można użyć maks. 2 razy na turę, nie licząc ponownych użyć przez efekty zewnętrzne

#### Pasywka bojowa: Czyściciel Famiglie

*od ulepszenia 4; posiadane 2× Lenistwo, posiadane 2× Żądza*

Gdy zabija wroga lub niszczy część, zyskuje na następną turę: [Wzrost Mocy Przebicia] 2 (1 raz na turę)  
  
Przy użyciu podstawowej umiejętności ataku, jeśli cel jest wolniejszy od tej jednostki, nakłada na cel: [Spadek Mocy Obrony] 1 za każde 2 pkt różnicy szybkości (maks. 2 na turę)  
  
Gdy sojusznik kończy podstawową umiejętność ataku przeciw wrogowi, a HP wroga (Korpusu) wynosi 20% lub mniej, używa na nim ‘Mercé’ (1 raz na turę)  
- Jeśli po ataku przeżył 1 wróg, aktywuje się także, gdy cel jest w stanie przełamania

#### Pasywka wsparcia: Celowanie w szczelinę

*od ulepszenia 3; rezonans 3× Lenistwo*

Gdy 1 najszybszy sojusznik używa podstawowej umiejętności ataku, a główny cel jest od niego wolniejszy, nakłada na cel: [Spadek Mocy Obrony] 1 za każde 3 pkt różnicy szybkości (maks. 2 na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Kiedy przestanie padać, trzeba będzie na zawsze opuścić ten zaułek. Fuu… bo ja jeszcze chcę żyć.
- **Poranne powitanie:** …Dawno już czystka nie trwała, aż się niebo rozjaśni. Przed Splataniem Palców pewnie przybyło idiotów, którzy nie umieją trzymać języka za zębami.
- **Popołudniowe powitanie:** …Dobrze, dzięki. Przysięgam… milczeć o tym aż do śmierci. Czystka, powiadasz. Dobrze, że znajomości z pierwszej linii… do czegoś się przydały. Skoro wiemy zawczasu… kilku z tych, którzy uciekną, przeżyje.
- **Wieczorne powitanie:** My, którzy zajmowaliśmy się nocnymi czystkami, sami staliśmy się ich celem… Noc już głęboka, czas użyć Zaproszenia. Skoro wszędzie tylko ciemność… lepiej obrać za przewodnika choćby Gwiazdę Miasta.
- **Rozmowa 1:** Nie powiem, żeby to było nieprzewidziane. Szef… może przez młody wiek, nie umiał przemilczeć niesprawiedliwości ani powstrzymać ciekawości. Może dlatego nie czuję złości. Tylko to, że cała wpadka polegała na… jednym głupim pytaniu o zamysły Ojca Chrzestnego… fuu… jak o tym myślę, ręce opadają.
- **Rozmowa 2:** Opieranie się na jednej nodze, gadanie przy jedzeniu, wzdychanie, przerywanie. Ile razy mówiłem, żeby tego nie robili… a zawsze było kilku, co twierdzili, że to nawyk, i nie umieli się oduczyć. A pod Kciukiem nie ma groźniejszego dla samego siebie nawyku niż taka lekkomyślna, niefrasobliwa postawa.
- **Rozmowa 3:** Jeden z czyścicieli Południa. To byłoby najwyższe miejsce, na jakie Nocne Szydła mogły się wspiąć. Nasza organizacja nie wywodzi się z żadnej szanowanej Famiglii ani nie należała do wpływowego stronnictwa. …Pusto mi w środku. Harowaliśmy jak psy, żeby uszczknąć kawałek Zaułków L Corp., i tylko tyle z tego wyszło.
- **Rozmowa po synchronizacji 1:** Jak już trafisz na listę czystek Kciuka… to zamiast umierać w męczarniach, lepiej poszukaj Nocnych Szydeł. My przynajmniej… litościwie celujemy w czuły punkt i kończymy za jednym razem. Ile jest w Mieście lepszych śmierci od takiej?
- **Rozmowa po synchronizacji 2:** Żółtodzioby, które zdobędą w Warsztacie porządny materiał… w walce zawsze muszą raz przyjąć cios, zamiast go uniknąć. Nie cenią życia. Jeśli to nie jest naprawdę wysokiej klasy towar, to czy ze stali, czy z tkaniny z Warsztatu… ubranie zawsze ma szwy.
- **Bezczynność:** Fuu… ta cisza… niezła. Kto zatyka uszy, zasłania oczy i trzyma język za zębami, tego czeka sto lat spokoju.
- **Synchronizacja:** Wskaziciel, W Corp., Stowarzyszenie Shi… Tak jak mówili, używają przeróżnych technik. Ale… każdy przeciwnik ma lukę, przez którą da się go przebić. Może… widać choć cień nadziei, że przeżyjemy.
- **Wybór do składu:** Byle tylko wrócić żywym… zrobię wszystko.
- **Wejście na etap:** Pozostaje szarpać się… do samego końca.
- **Wybór w walce:** Lepiej skup się na walce. Chyba że chcesz zdechnąć jak pies.
- **Rozpoczęcie ataku:** Załatwmy to szybko.
- **Przełamanie wroga:** To tutaj masz słaby punkt?
- **Przełamanie:** Ugh…
- **Pokonanie wroga:** Same luki.
- **Własna śmierć:** Ucieczka… nie zmieniła jednak losu…
- **Udana próba:** Coś jeszcze? Jak tak, to załatwmy to szybko.
- **Nieudana próba:** …Gdyby wysiłek wszystko rozwiązywał, byłoby pięknie.
- **Zwycięstwo:** Ilu nas zostało? Dacie radę iść? …Po powrocie najpierw trzeba zebrać ludzi od nowa. Jak przyjdziemy do Kciuka w takiej garstce… Ojciec Chrzestny może uznać nas za bezużytecznych.
- **Zwycięstwo EX CLEAR:** Pospieszmy się. Jak się spóźnimy z porządkami, całe to przeżycie pójdzie na marne. Księga Wskaziciela… niezła robota. Dzięki temu unikniemy czystki.
- **Porażka:** Do Biblioteki czy przez Zaułki… niepotrzebnie się głowiłem… Fuu… choćbym uciekał przed czystką Kciuka… przed wyznaczoną śmiercią… uciec się nie dało.

### 000 Lobotomy E.G.O:: Lamp — Gregor
Season 7: Kumo no ito · oti on akA · Ekwipunek E.G.O, Limbus Company, LCE

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA                                         |
| HP                        | 86 (+3,14 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 1–6 / 1–5 / 1–4 / 1–4                                                      |
| Poziom obrony             | poziom +5                                                                  |
| Odporności                | Cięcie ×1 (Norma), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 40%                                                                        |
| Grzech wyróżniony         | Przygnębienie                                                              |
| Słowa kluczowe            | Zatonięcie, Oparzenie                                                      |
| Data aktualizacji         | 20260205                                                                   |

#### Umiejętność 1 (×3): Intensywne spojrzenie: zero dystansu

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Przebicie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Gniew  | Przebicie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Zyskuje na następną turę: [Spętanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 2:* Po spełnieniu choć jednego z warunków: moc monety +1  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
[Przy użyciu] Zyskuje na następną turę: [Spętanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2

*Od ulepszenia 4:* Po spełnieniu choć jednego z warunków: moc monety +1  
- Cel jest szybszy od tej jednostki o co najmniej 3  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
[Przy użyciu] Jeśli suma efektów [Zatonięcie] i [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zyskuje na następną turę: [Spętanie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3

#### Umiejętność 2 (×2): Niewidzialnym zniszczyć widzialne

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Przebicie |          2 |         +3 |      4 |           +2 |    1 |
|          3 | Przygnębienie | Przebicie |          3 |         +3 |      4 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +1)  
Moneta 1: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2

*Od ulepszenia 2:* Po spełnieniu choć jednego z warunków: siła starcia +2  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 1: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 2: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 4:* Po spełnieniu choć jednego z warunków: siła starcia +2  
- Cel jest szybszy od tej jednostki o co najmniej 3  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
[Przy użyciu] Jeśli suma efektów [Zatonięcie] i [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 1: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 2: [Przy trafieniu] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 4: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)

#### Umiejętność 3 (×1): Zbawienie dla oczarowanych lampą

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Przebicie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Pycha  | Przebicie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* Po spełnieniu choć jednego z warunków: moc monety +1, obrażenia +20%  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
[Przy użyciu] Jeśli cel ma efekt [Oczarowanie], wszystkie monety tej umiejętności zmieniają się w: [Niezniszczalna Moneta], a siła starcia +3  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: Jeśli HP celu (Korpus) wynosi 25% lub mniej albo cel ma efekt [Oczarowanie]: obrażenia +60%  
Moneta 3: [Przy trafieniu] Jeśli cel ma efekt [Oczarowanie]: obrażenia od Przygnębienia równe 60% końcowych obrażeń tej monety

*Od ulepszenia 4:* Po spełnieniu choć jednego z warunków: moc monety +1, obrażenia +40%  
- Cel jest szybszy od tej jednostki o co najmniej 3  
- Własna szybkość wynosi 1 lub mniej  
- Cel ma efekt [Oczarowanie]  
[Przy użyciu] Jeśli suma efektów [Zatonięcie] i [Oparzenie] celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Jeśli cel ma efekt [Oczarowanie], wszystkie monety tej umiejętności zmieniają się w: [Niezniszczalna Moneta], a siła starcia +3  
[Po ataku] Jeśli cel zginął lub [Oczarowanie] celu wynosi 3, zyskuje na następną turę: [Wzmocnienie Monet Dodatnich] 1 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 3  
Moneta 3: Jeśli HP celu (Korpus) wynosi 25% lub mniej albo cel ma efekt [Oczarowanie]: obrażenia +60%  
Moneta 3: [Przy trafieniu] Jeśli cel ma efekt [Oczarowanie]: obrażenia od Przygnębienia równe 80% końcowych obrażeń tej monety

#### Obrona: Knot z palonych piór

| Ulepszenie | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral       | obrona: blok |          3 |         +9 |      1 |           +5 |    1 |
|          4 | Przygnębienie | obrona: blok |          3 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje: [Lampa], aż będzie 8, i otrzymuje obrażenia HP równe 1% maks. HP za każdy zyskany punkt (ten efekt nie obniża HP poniżej 1)  
[Na koniec tury] Nakłada na następną turę: [Przyspieszenie] 1 na najwolniejszych sojuszników poza sobą (liczba: [Spętanie] na sobie / 3) (1 raz na turę, z zaokrągleniem w dół)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Na początku walki] Zyskuje: [Lampa], aż będzie 8, i otrzymuje obrażenia HP równe 1% maks. HP za każdy zyskany punkt (ten efekt nie obniża HP poniżej 1)  
[Na koniec tury] Nakłada na następną turę: [Przyspieszenie] 1 na najwolniejszych sojuszników poza sobą (liczba: [Spętanie] na sobie / 2) (1 raz na turę, z zaokrągleniem w dół)  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Lamp oczarowania

*od ulepszenia 1*

Na początku tury zyskuje: [Lampa] 1  
  
Minimalna i maksymalna szybkość nie zmieniają się pod wpływem efektów zewnętrznych  
  
Przy wyznaczaniu umiejętności może niezależnie od szybkości przekierować na siebie atak wroga (tylko w skupionej walce)  
  
Zamiast zyskać efekt [Przyspieszenie] zyskuje: [Wzrost Siły Starcia] 1 (1 raz na turę)  
- Potem w tej turze nie może zyskać efektu [Przyspieszenie]

#### Pasywka bojowa: Instrukcja biegłości w sprzęcie E.G.O

*od ulepszenia 1*

Na początku tury za każdego sojusznika noszącego sprzęt E.G.O zyskuje: [Wzrost Poziomu Obrony] 1 (maks. 3)  
  
Gdy zginie sojusznik, zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 2 (1 raz na turę)

#### Pasywka bojowa: Lamp oczarowania

*od ulepszenia 2*

Na początku tury zyskuje: [Lampa] 1  
  
Minimalna i maksymalna szybkość nie zmieniają się pod wpływem efektów zewnętrznych  
  
Przy wyznaczaniu umiejętności może niezależnie od szybkości przekierować na siebie atak wroga (tylko w skupionej walce)  
  
Zamiast zyskać efekt [Przyspieszenie] zyskuje: [Wzrost Siły Starcia] 1 (1 raz na turę)  
- Potem w tej turze nie może zyskać efektu [Przyspieszenie]

#### Pasywka bojowa: Instrukcja biegłości w sprzęcie E.G.O

*od ulepszenia 2*

Na początku tury za każdego sojusznika noszącego sprzęt E.G.O zyskuje: [Wzrost Poziomu Obrony] 1 (maks. 3)  
  
Gdy zginie sojusznik, zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 2 (1 raz na turę)

#### Pasywka bojowa: Oczy jasne jak lampy

*od ulepszenia 2; rezonans 2× Przygnębienie*

Na początku walki zyskuje: [Lampa] 1  
  
Jeśli na początku walki któryś wróg ma efekt [Oczarowanie], odzyskuje 3 pkt Poczytalności  
  
Na koniec tury nakłada na następną turę: [Strażnicy Lasu] na sojusznika o najwcześniejszej pozycji w składzie, który nie spełnia poniższych warunków  
- Ta jednostka  
- Sojusznik mający efekt [Strażnicy Lasu]  
- Sojusznik niezdolny odzyskać Poczytalności (Panika, Korozja itp.)

#### Pasywka bojowa: Lamp oczarowania

*od ulepszenia 4*

Na początku tury zyskuje: [Lampa] 1  
  
Minimalna i maksymalna szybkość nie zmieniają się pod wpływem efektów zewnętrznych  
  
Przy wyznaczaniu umiejętności może niezależnie od szybkości przekierować na siebie atak wroga (tylko w skupionej walce)  
  
Zamiast zyskać efekt [Przyspieszenie] zyskuje: [Wzrost Siły Starcia] 1 (1 raz na turę)  
- Potem w tej turze nie może zyskać efektu [Przyspieszenie]

#### Pasywka bojowa: Instrukcja biegłości w sprzęcie E.G.O

*od ulepszenia 4*

Na początku tury za każdego sojusznika noszącego sprzęt E.G.O zyskuje: [Wzrost Poziomu Obrony] 1 (maks. 3)  
  
Gdy zginie sojusznik, zyskuje na następną turę: [Wzrost Obrażeń od Przebicia] 2 (1 raz na turę)

#### Pasywka bojowa: Oczy jasne jak lampy

*od ulepszenia 4; rezonans 2× Przygnębienie*

Na początku walki co 2 rezonansu Przygnębienia zyskuje: [Lampa] 1 (maks. 3)  
  
Jeśli na początku walki któryś wróg ma efekt [Oczarowanie], odzyskuje 5 pkt Poczytalności  
  
Na koniec tury nakłada na następną turę: [Strażnicy Lasu] na sojusznika o najwcześniejszej pozycji w składzie, który nie spełnia poniższych warunków  
- Ta jednostka  
- Sojusznik mający efekt [Strażnicy Lasu]  
- Sojusznik niezdolny odzyskać Poczytalności (Panika, Korozja itp.)

#### Pasywka wsparcia: Czy zostały jeszcze życia do ocalenia?

*od ulepszenia 3; rezonans 3× Gniew*

Na koniec tury sojusznik o najwcześniejszej pozycji w składzie spośród tych z negatywnym efektem zyskuje poniższe efekty  
- W następnej turze skrajnie lewy slot zyskuje: [Prowokacja] 4  
- W następnej turze zyskuje: [Wzrost Obrażeń od Uderzenia] 1

#### Kwestie

- **Pozyskanie Tożsamości:** Wbrew powszechnemu przekonaniu ‘następny raz’ zwykle nie nadchodzi. Dlatego tym razem zamierzam coś zrobić. Spóźniony żal zostawia po sobie tylko paskudne uczucie.
- **Poranne powitanie:** Poranny obchód laboratorium biorę na siebie. Muszę osobiście sprawdzić, czy wszyscy intruzi na pewno się wynieśli i czy któryś gdzieś się nie ukrywa.
- **Popołudniowe powitanie:** Ile razy mam powtarzać, że nadmiar węglowodanów wywołuje senność poposiłkową? Dla mojego zespołu wystarczą trzy kawy na tamto biurko… …Ha. Nie, nieważne. Sami sobie weźmiemy, więc proszę puścić to mimo uszu.
- **Wieczorne powitanie:** No tak, zamiast planu operacji odrzucili wypowiedzenie. Jak na to, że kazali mi czekać do wieczora, nic szczególnego. Ani trochę nie odbiega od przewidywań.
- **Rozmowa 1:** Instalacje odbudowano, ale badań nie da się od razu wznowić. Stabilizacja potrwa, a wolne etaty trzeba obsadzić na nowo. …Po tej operacji zaprojektuję obiekt od nowa. …Pajęczyna, tak. Czego się człowiek nauczył, to trzeba wykorzystać.
- **Rozmowa 2:** Od wczoraj, zdaje się, w innym dziale krąży kapitalna plotka, że jestem pracownikiem wysokiej rangi, który uciekł z siedziby głównej. Abstrahując od tego, że nie umiem wyjaśnić, skąd mam ten sprzęt z siedziby głównej, czy ktoś naprawdę uważa, że to ma sens? Fuu… Niech im ktoś powie, żeby darowali sobie te bezproduktywne bzdury.
- **Rozmowa 3:** Przez całe życie oddawałem się badaniom i to prawda, że jestem dumny z ich wyników… ale ręczę, że nigdy nie uważałem ich za olśniewające. …Może dlatego jestem ciekaw, czym jest ta olśniewająca duma, która podobno przylgnęła do tego sprzętu E.G.O.
- **Rozmowa po synchronizacji 1:** Myślicie, że nie wiem, że góra kombinuje coś podejrzanego? Po prostu… gadanie o tym niczego nie zmieni, więc trzymam gębę na kłódkę. Ale nie zapominajcie. Ktoś obserwuje każdy wasz podejrzany ruch.
- **Rozmowa po synchronizacji 2:** Wiem. Wiem, że jeśli zabiję tak zwanego Ojca Serdecznego Palca, nic się nie zmieni. Więc to pewnie tylko samozadowolenie. A jeśli nie, to zwyczajnie… paskudna ucieczka, w której zasłaniam się zmarłymi, żeby ulżyć własnemu sumieniu.
- **Bezczynność:** Żeby nie dać się omamić słowom Anomalii, najlepiej wypowiadać myśli na głos, o tak. W przeciwieństwie do myśli, obce słowa powiedziane na głos niosą ze sobą déjà vu.
- **Synchronizacja:** Widzę wszystko wyraźnie, nawet w oddali. Także to, czego dotąd nie mogłem dostrzec, i to, czego nie widziałem przez ciemność. …Na tym zakończmy test. Wygląda na to, że mam dość predyspozycji, by używać jednocześnie tego E.G.O i E.G.O Gift.
- **Wybór do składu:** Zaraz zaczyna się operacja. Więc wszyscy… nie znikajcie mi z oczu.
- **Wejście na etap:** To ty… jesteś potworem z tego lasu.
- **Wybór w walce:** Niestety wszyscy w moim lesie już nie żyją. Mogę tylko zabić potwora.
- **Rozpoczęcie ataku:** Wzmocnienie dostrojenia E.G.O…
- **Przełamanie wroga:** Nie ruszaj się.
- **Przełamanie:** Niedobrze…
- **Pokonanie wroga:** Zaraz cię uratuję.
- **Własna śmierć:** Więc to… koniec…
- **Udana próba:** …Jeśli to podniesie szanse powodzenia operacji, czemu nie.
- **Nieudana próba:** Pocieszanie zbędne. Dla badacza taka porażka to tylko żart.
- **Zwycięstwo:** Wiesz, co jest dla mnie teraz najżałośniejsze? Że w raporcie, który napiszę po powrocie do firmy, będę musiał własną ręką wpisać słowa ‘misja zakończona sukcesem’. Fuu… Przybyło nazwisk do wykreślenia. Plan badań chyba po prostu wyrzucę.
- **Zwycięstwo EX CLEAR:** Że nie wszystko jest takie, jakim się wydaje, albo że najważniejsze jest niewidoczne dla oczu. Nie, nie chodziło mi o taki morał. Chciałem ci po prostu przyłożyć własnym ciosem, którego nikt nie zobaczy.
- **Porażka:** Ha… rozumiem. W tym lesie nie było… żadnego potwora…

### 000 LCE E.G.O:: AEDD — Gregor
Season 7: Kumo no ito · oti on akA [Okresowe Badania LCB] · Ekwipunek E.G.O, Limbus Company, LCE

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 7: Kumo no ito · oti on akA [Okresowe Badania LCB]                  |
| HP                        | 86 (+3,14 za poziom)                                                       |
| Szybkość (ulepszenia 1–4) | 4–6 / 5–6 / 5–7 / 5–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 60% / 30%                                                                  |
| Grzech wyróżniony         | Zazdrość                                                                   |
| Słowa kluczowe            | Ładunek, Rozerwanie                                                        |
| Data aktualizacji         | 20260319                                                                   |

#### Umiejętność 1 (×3): Uwolnienie prądu

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Obżarstwo | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ładunek] na sobie wynosi co najmniej 3: moc monety +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Ładunek] na sobie to min. 3: moc monety +1  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 5: siła starcia +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

*Od ulepszenia 4:* [Przy użyciu] Obrażenia +6% za każdy pkt efektu [Ładunek] na sobie (maks. 30%)  
[Przy użyciu] Jeśli [Ładunek] na sobie to min. 3/5: moc monety +1/+2  
[Przy użyciu] Co 5 licznika efektu [Ładunek] na sobie: siła starcia +1 (maks. 2)  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik poniżej 10: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 1  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 1

#### Umiejętność 2 (×2): Odwrócenie prądu stałego

| Ulepszenie | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Przygnębienie | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ładunek] na sobie to min. 3: moc monety +1  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 5), by zyskać moc bazową +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +[Ładunek], maks. 3)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 1

*Od ulepszenia 2:* [Przy użyciu] Jeśli [Ładunek] na sobie to min. 3: moc monety +1  
- Jeśli [Ładunek] to min. 3, ostatnia moneta zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 5), by zyskać moc bazową +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek]+1), maks. 4)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2

*Od ulepszenia 4:* [Przy użyciu] Obrażenia +3% za każdy pkt efektu [Ładunek] na sobie (maks. 15%)  
[Przy użyciu] Jeśli [Ładunek] na sobie to min. 3/5: moc monety +1/+2  
- Jeśli [Ładunek] to min. 3, ostatnia moneta zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 5), by zyskać moc bazową +1  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +([Ładunek]+2), maks. 5)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2  
- Jeśli [Ładunek] to min. 3, zamiast tego nakłada: [Fotoelektryczność] 3

#### Umiejętność 3 (×1): Rozładowanie prądu wysokiego napięcia

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          4 |         +4 |      3 |           +3 |    1 |
|          4 | Zazdrość | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Na początku walki] Zyskuje: [Pancerz Wysokiego Napięcia] o wartości równej [Ładunek] (maks. 3, 1 raz na turę)  
[Przed użyciem] Jeśli [Ładunek] na sobie to min. 3, aktywuje się jako ‘Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia’ (1 raz na turę)  
[Przy użyciu] Jeśli [Ładunek] na sobie to min. 3: moc monety +1  
- Jeśli [Ładunek] to min. 3, ostatnia moneta zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 10), by zyskać moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 2, [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2  
- Jeśli [Ładunek] wynosi co najmniej 3, zamiast tego nakłada: [Fotoelektryczność] 3  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Żądło Ładunku] o wartości [Ładunek] na sobie (maks. 3)  
- Jeśli [Ładunek] wynosi co najmniej 5, zamiast tego nakłada na tę i następną turę: [Żądło Ładunku] 3 (1 raz na turę)

*Od ulepszenia 4:* [Na początku walki] Zyskuje: [Pancerz Wysokiego Napięcia] o wartości równej [Ładunek] (maks. 5, 1 raz na turę)  
[Przed użyciem] Jeśli [Ładunek] na sobie to min. 3, aktywuje się jako ‘Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia’ (1 raz na turę)  
[Przy użyciu] Jeśli [Ładunek] na sobie to min. 3/5: moc monety +1/+2  
- Jeśli [Ładunek] to min. 3, ostatnia moneta zmienia się w: [Niezniszczalna Moneta]  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 10), by zyskać moc monety +2  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1)  
Moneta 2: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Rozerwanie] 3, [Rozerwanie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 2  
- Jeśli [Ładunek] to min. 3, zamiast tego nakłada: [Fotoelektryczność] 3  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Żądło Ładunku] o wartości [Ładunek] na sobie (maks. 5)  
- Jeśli [Ładunek] to min. 5, zamiast tego nakłada na tę i następną turę: [Żądło Ładunku] 5 (1 raz na turę)

#### Umiejętność 4 (×0): Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zazdrość | Cięcie |          4 |         +5 |      3 |           +4 |    3 |
|          4 | Zazdrość | Cięcie |          5 |         +5 |      3 |           +4 |    3 |

*Od ulepszenia 3:* [Przy użyciu] Jeśli [Ładunek] na sobie ma licznik co najmniej 10, zużywa: [Ładunek] (licznik 10), by zyskać moc bazową +1, moc monety +2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 3  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Żądło Ładunku] o wartości [Ładunek] na sobie (maks. 3)  
- Jeśli [Ładunek] wynosi co najmniej 5, zamiast tego nakłada na tę i następną turę: [Żądło Ładunku] 3 (1 raz na turę)

*Od ulepszenia 4:* Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +50% (w skupionej walce liczone wg części)  
[Przy użyciu] Jeśli [Ładunek] na sobie to min. 5: moc monety +1  
[Przy użyciu] Jeśli [Ładunek] na sobie ma licznik min. 10, zużywa: [Ładunek] (licznik 10), by zyskać moc bazową +1, moc monety +2  
- Jeśli zostaje licznik efektu [Ładunek], zużywa: [Ładunek] (licznik maks. 10) i obrażenia +(licznik efektu [Ładunek] dodatkowo zużyty w ten sposób x 1,5)% (maks. 15%)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +2)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Fotoelektryczność] 3  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Żądło Ładunku] o wartości [Ładunek] na sobie (maks. 5)  
- Jeśli [Ładunek] to min. 5, zamiast tego nakłada na tę i następną turę: [Żądło Ładunku] 5 (1 raz na turę)

#### Obrona: Możliwości obronne tego sprzętu E.G.O są wyjątkowo dobre

| Ulepszenie | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral  | obrona: blok |          5 |         +8 |      1 |           +2 |    1 |
|          4 | Zazdrość | obrona: blok |          5 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje: [Pancerz Wysokiego Napięcia] 1 (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2) (2 razy na turę)  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +5

*Od ulepszenia 4:* [Na początku walki] Zyskuje: [Pancerz Wysokiego Napięcia] 2 (1 raz na turę)  
[Przy użyciu] Moc monety rośnie o wartość efektu [Ładunek] na sobie (maks. 5)  
[Przy użyciu] Zyskuje: [Ładunek] (licznik +2) (2 razy na turę)  
[Przy użyciu] W następnej turze [Prowokacja] tego slotu umiejętności +5

#### Pasywka bojowa: Niezłomna żywotność

*od ulepszenia 1*

Za każde 10 licznika efektu [Ładunek] zużytego łącznie w walce zyskuje: [Ładunek] 1  
Zyskiwany efekt [Pole Siłowe Ładunku] zmienia się w: [Pancerz Wysokiego Napięcia]  
  
Jeśli [Ładunek] na sobie wynosi co najmniej 3: minimalna i maksymalna szybkość +1  
  
Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0,  
zyskuje: [Samoładowanie] (wartość: 5 + [Ładunek] na sobie x3; maks. 20, 1 raz na walkę)

#### Pasywka bojowa: Wsparcie wyładowaniem przemiennym

*od ulepszenia 1*

Jeśli na początku tury co najmniej trzech sojuszników (wliczając tę jednostkę) nosi sprzęt E.G.O,  
ta jednostka i wszyscy ci sojusznicy zyskują: [Wzrost Poziomu Ataku] 1  
  
Gdy pasywka AEDD, E.G.O Gregora, zużywa licznik efektu [Ładunek], a licznik efektu [Ładunek] na sobie wynosi 12 lub mniej: zamiast zużyć 2 licznika efektu [Ładunek] przy trafieniu orłem, aktywuje efekt kosztem 4 pkt Tarczy lub HP  
- Działa tylko przy HP co najmniej 25%

#### Pasywka bojowa: Niezłomna żywotność

*od ulepszenia 2*

Za każde 10 licznika efektu [Ładunek] zużytego łącznie w walce zyskuje: [Ładunek] 1  
Zyskiwany efekt [Pole Siłowe Ładunku] zmienia się w: [Pancerz Wysokiego Napięcia]  
  
Jeśli [Ładunek] na sobie wynosi co najmniej 3: minimalna i maksymalna szybkość +1  
  
Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0,  
zyskuje: [Samoładowanie] (wartość: 5 + [Ładunek] na sobie x3; maks. 20, 1 raz na walkę)

#### Pasywka bojowa: Wsparcie wyładowaniem przemiennym

*od ulepszenia 2*

Jeśli na początku tury co najmniej trzech sojuszników (wliczając tę jednostkę) nosi sprzęt E.G.O,  
ta jednostka i wszyscy ci sojusznicy zyskują: [Wzrost Poziomu Ataku] 1  
  
Gdy pasywka AEDD, E.G.O Gregora, zużywa licznik efektu [Ładunek], a licznik efektu [Ładunek] na sobie wynosi 12 lub mniej: zamiast zużyć 2 licznika efektu [Ładunek] przy trafieniu orłem, aktywuje efekt kosztem 4 pkt Tarczy lub HP  
- Działa tylko przy HP co najmniej 25%

#### Pasywka bojowa: Prowadź. Zapewnię wsparcie.

*od ulepszenia 2; posiadane 2× Przygnębienie, posiadane 2× Zazdrość*

Na początku walki: [Ładunek] (licznik +5) (1 raz na walkę)  
  
Jeśli na koniec walki licznik efektu [Ładunek] na sobie przekracza 12,  
zużywa nadwyżkę licznika efektu [Ładunek] (maks. 8), a u 1 sojusznika licznik efektu [Ładunek] rośnie o połowę zużytej w ten sposób wartości (licznik efektu [Ładunek] sojusznika rośnie co najmniej o 1, z zaokrągleniem w dół)  
- Pierwszeństwo mają sojusznicy z niskim licznikiem efektu [Ładunek] spośród wcześniejszych w składzie  
- Efekt jest nieaktywny, jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie lub [Ładunek] na sobie wynosi co najmniej 3  
  
Przy rezonansie Przygnębienia lub Zazdrości 3 lub wyższym  
w następnej turze u sojuszników o wcześniejszej pozycji w składzie: [Ładunek] (licznik +2)  
- Działa w kolejności składu na tylu sojuszników: wyższy z rezonansów Przygnębienia i Zazdrości - 2 (maks. 3)  
- Jeśli [Ładunek] na sobie wynosi co najmniej 3, zamiast tego u sojuszników: [Ładunek] (licznik +4)  
- Jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie, zamiast tego na sobie: [Ładunek] (licznik +4)

#### Pasywka bojowa: Niezłomna żywotność

*od ulepszenia 4*

Za każde 10 licznika efektu [Ładunek] zużytego łącznie w walce zyskuje: [Ładunek] 1  
Zyskiwany efekt [Pole Siłowe Ładunku] zmienia się w: [Pancerz Wysokiego Napięcia]  
  
Jeśli [Ładunek] na sobie wynosi co najmniej 3: minimalna i maksymalna szybkość +1  
  
Po otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0,  
zyskuje: [Samoładowanie] (wartość: 5 + [Ładunek] na sobie x3; maks. 20, 1 raz na walkę)

#### Pasywka bojowa: Wsparcie wyładowaniem przemiennym

*od ulepszenia 4*

Jeśli na początku tury co najmniej trzech sojuszników (wliczając tę jednostkę) nosi sprzęt E.G.O,  
ta jednostka i wszyscy ci sojusznicy zyskują: [Wzrost Poziomu Ataku] 1  
  
Gdy pasywka AEDD, E.G.O Gregora, zużywa licznik efektu [Ładunek], a licznik efektu [Ładunek] na sobie wynosi 12 lub mniej: zamiast zużyć 2 licznika efektu [Ładunek] przy trafieniu orłem, aktywuje efekt kosztem 4 pkt Tarczy lub HP  
- Działa tylko przy HP co najmniej 25%

#### Pasywka bojowa: Prowadź. Zapewnię wsparcie.

*od ulepszenia 4; posiadane 2× Przygnębienie, posiadane 2× Zazdrość*

Na początku walki: [Ładunek] (licznik +10) (1 raz na walkę)  
  
Jeśli na koniec walki licznik efektu [Ładunek] na sobie przekracza 12,  
zużywa nadwyżkę licznika efektu [Ładunek] (maks. 8), a u 1 sojusznika licznik efektu [Ładunek] rośnie o połowę zużytej w ten sposób wartości (z zaokrągleniem w górę)  
- Pierwszeństwo mają sojusznicy z niskim licznikiem efektu [Ładunek] spośród wcześniejszych w składzie  
- Efekt jest nieaktywny, jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie lub [Ładunek] na sobie wynosi co najmniej 3  
  
Przy rezonansie Przygnębienia lub Zazdrości 2 lub wyższym  
w następnej turze u sojuszników o wcześniejszej pozycji w składzie: [Ładunek] (licznik +2)  
- Działa w kolejności składu na tylu sojuszników: wyższy z rezonansów Przygnębienia i Zazdrości - 1 (maks. 3)  
- Jeśli [Ładunek] na sobie wynosi co najmniej 3, zamiast tego u sojuszników: [Ładunek] (licznik +4)  
- Jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie, zamiast tego na sobie: [Ładunek] (licznik +4)

#### Pasywka wsparcia: Defibrylacja

*od ulepszenia 3; rezonans 4× Zazdrość*

Na koniec tury 2 sojuszników o najwcześniejszej pozycji w składzie odzyskuje HP równe sumie licznika efektu [Ładunek] i specjalnego Ładunku zużytych w tej turze przez ich własne umiejętności ataku (maks. 10)

#### Pasywka wsparcia: Defibrylacja

*od ulepszenia 4; rezonans 4× Zazdrość*

Na koniec tury 3 sojuszników o najwcześniejszej pozycji w składzie odzyskuje HP równe sumie licznika efektu [Ładunek] i specjalnego Ładunku zużytych w tej turze przez ich własne umiejętności ataku (maks. 10)

#### Kwestie

- **Pozyskanie Tożsamości:** No dobrze, na początek powiedzmy, że witam w zespole badawczym. Bierz ten kubek. Przegrałem dzisiejszy zakład, więc stawiam wszystkim kawę.
- **Poranne powitanie:** Ach… obchód kontrolny instytutu? Przykro mi, ale zrobię go po południu, więc rano zajmij się tym, proszę. Jeśli teraz też odpuszczę sen… chyba mogę umrzeć.
- **Popołudniowe powitanie:** Rozumiesz? Teraz jest najlepszy moment, żeby kupić sobie kawę. Pora, kiedy po dawce węglowodanów szybko robi się sennie. Inne dobre momenty… za godzinę, za dwie i pół godziny, za cztery, za sześć i za sześć i pół.
- **Wieczorne powitanie:** Jednak jeszcze nie wyszedłeś. Z powrotem do domu chyba nici, więc może podejdziesz na chwilę? Żadna to rekompensata, ale pokażę ci coś ciekawego. Podobno ma do nas przyjść inny dział na badania okresowe…
- **Rozmowa 1:** Przewodzenie innym to męka… Rozumiem, że trzeba pracować z ludźmi, z którymi trudno się zgrać, ale być wypchniętym przed wszystkich, kiedy się tego nie chce… to nieprzyjemne.
- **Rozmowa 2:** Możliwości to okrutne słowo. Sprawiają, że w głowie wciąż chodzi za człowiekiem nadzieja na dobry wynik. Jak klątwa albo upiór… Ale cóż. Wiara, że istnieje magia czy duchy, jest jednak ciekawsza. Nie sądzisz?
- **Rozmowa 3:** Chwileczkę, ten raport to ty przygotowałeś? Albo jestem zmęczony i źle widzę, albo liczby są wpisane bez sensu… A projekt eksperymentu nie ma w sobie logiki. …No. Cóż, starałeś się. Idź odpocznij. Takich rzeczy nie rozwiązuje się długim czuwaniem. To praca, która wymaga trochę więcej intelektu.
- **Rozmowa po synchronizacji 1:** Ucieczki Peccatula to nie pierwszyzna, ale… fuu, kiedy pada izolatka typu 3, robi się ciężko… Yi Sang, Faust. Przejmijcie na chwilę walkę. Koniecznie muszę zebrać dane o obrażeniach z walki z wieloma przeciwnikami przy użyciu E.G.O w takich warunkach.
- **Rozmowa po synchronizacji 2:** …Toczący się kamyk aż tak urósł? Kres odpadów, które nie zdołały stać się nawet Zniekształceniem. Najwyraźniej możliwości potoczyły się w złą stronę. A potem siłą bezwładności toczyły się dalej w tym kierunku… fuu.
- **Bezczynność:** Śniło mi się coś? Haa… Wciąż… pamiętam, tak.
- **Synchronizacja:** Uruchamiam analizator struktury… Hm. Działa. Zapamiętajcie dobrze tę strukturę. Jeśli w ruletce Monolithu trafię pusty los… mogę się w coś takiego zmienić. Zaznaczcie sobie słabe punkty i załatwcie mnie za jednym zamachem. Jasne?
- **Wybór do składu:** Kiepsko, że badacza ciągle zmusza się do używania siły.
- **Wejście na etap:** Skoro nie ma nikogo lepszego… sam muszę się tym zająć.
- **Wybór w walce:** Trwa eksperyment, więc pilnuj kontroli zmiennych.
- **Rozpoczęcie ataku:** No, sprawdźmy.
- **Przełamanie wroga:** Wysiłek godny pochwały, ale…
- **Przełamanie:** Kh… ha.
- **Pokonanie wroga:** …Przeciętniak.
- **Własna śmierć:** Cóż… widać ja też nie byłem aż tak wybitny…
- **Udana próba:** Wynik pracy: Dobry. Hm, zgodnie z przewidywaniem rośnie szybkość reakcji.
- **Nieudana próba:** Wynik pracy: Zły. Cóż, to też dobrze. Wzrosła produkcja.
- **Zwycięstwo:** W wynikach eksperymentu chyba trochę szumu. Nic nie szkodzi. Porażki przeciętnych to rzecz naturalna, a wytrwała praca mimo porażek to wzór idealnego badacza. Uważam, że to imponujące. Sam nigdy tego nie robiłem.
- **Zwycięstwo EX CLEAR:** Hm… dobrze. Ten raport od razu przekażę wyżej. Liczby są dobre. Ach. Ty, odpocząłeś już? To zajmij się tym raportem, proszę. To też weź. Twój raport z eksperymentu. Trochę go poprawiłem. Powtórz eksperyment. Hm…? Pomogłem, bo jestem lepszy, i tyle. Po co dziękować?
- **Porażka:** Gniew to tylko szpetne uczucie, ale… takie powtarzanie przeszłości wywołuje wzburzenie emocji… fuu…

### 000 Szef Biura Jutrzenka — Gregor
Walpurgisnacht - IX · Fikserzy, Biuro Jutrzenka

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Walpurgisnacht - IX                                                        |
| HP                        | 85 (+3,1 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 4–5 / 4–6 / 4–6                                                      |
| Poziom obrony             | poziom +4                                                                  |
| Odporności                | Cięcie ×0,5 (Wytrzymałość), Przebicie ×1 (Norma), Uderzenie ×2 (Podatność) |
| Progi Przełamania (HP)    | 55%                                                                        |
| Grzech wyróżniony         | Gniew                                                                      |
| Słowa kluczowe            | Oparzenie, Drżenie                                                         |
| Data aktualizacji         | 20260709                                                                   |

#### Umiejętność 1 (×3): Błysk świtu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 30: dodatkowa moneta 2 jako [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 2:* [Przy użyciu] Moc końcowa +1 za każde 4 pkt sumy [Oparzenie] i [Drżenie] celu (maks. 3)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 30: dodatkowa moneta 2 jako [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

*Od ulepszenia 4:* [Przy użyciu] Moc końcowa +1 za każde 4 pkt sumy [Oparzenie] i [Drżenie] celu (maks. 3)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20: dodatkowa moneta 2 jako [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1

#### Umiejętność 2 (×2): Ostrze barwy zachodu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20: dodatkowa moneta 3 jako [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 2:* [Przy użyciu] Moc końcowa +1 za każde 4 pkt sumy [Oparzenie] i [Drżenie] celu (maks. 4)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20: dodatkowa moneta 3 jako [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

*Od ulepszenia 4:* [Przy użyciu] Moc końcowa +1 za każde 4 punkty sumy efektów [Oparzenie] i [Drżenie] celu (maks. 4)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20, działają poniższe efekty  
- Umiejętność zyskuje 1 dodatkową monetę 3 jako [Niezniszczalna Moneta]  
- Przy trafieniu dodaną monetą wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +1)

#### Umiejętność 3 (×1): Ostrze rozcinające świt

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* [Na początku walki] Nakłada na 2 losowych innych sojuszników: [Ochrona] 2  
(najpierw na sojuszników bez efektu [Ochrona], a wśród nich na sojuszników z Biura Jutrzenka; 1 raz na turę)  
[Przed użyciem] Jeśli [Ogień Jutrzenki] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20, działają poniższe efekty  
- Moc końcowa +1  
- Wszystkie monety tej umiejętności to teraz [Niezniszczalna Moneta]  
[Po ataku] Nakłada na wszystkich sojuszników na następną turę: [Witanie Brzasku] 1  
- Jeśli [Ogień Jutrzenki] wynosi co najmniej 20, nakłada dodatkowo: [Witanie Brzasku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

*Od ulepszenia 4:* Obrażenia +(suma mocy efektu [Oparzenie] na sobie i u celu)% (maks. 30%)  
[Na początku walki] Nakłada na 2 losowych innych sojuszników: [Ochrona] 2  
(najpierw na sojuszników bez efektu [Ochrona], a wśród nich na sojuszników z Biura Jutrzenka; 1 raz na turę)  
[Przed użyciem] Jeśli [Ogień Jutrzenki] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)  
[Przy użyciu] Moc monety +1 za każde 6 punktów sumy efektów [Oparzenie] i [Drżenie] celu (maks. 2)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20, działają poniższe efekty  
- Moc końcowa +1  
- Wszystkie monety tej umiejętności to teraz [Niezniszczalna Moneta]  
- Przy trafieniu ostatnią monetą wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1  
[Po ataku] Nakłada na wszystkich sojuszników na następną turę: [Witanie Brzasku] 1  
- Jeśli [Ogień Jutrzenki] wynosi co najmniej 20, nakłada dodatkowo: [Witanie Brzasku] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1

#### Umiejętność 4 (×0): Brzask

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          5 |         +3 |      4 |           +4 |    3 |

*Od ulepszenia 3:* Obrażenia +50% za każdy brakujący cel względem wagi ataku tej umiejętności (w skupionej walce liczą się części)  
[Przy użyciu] Nakłada na 2 losowych innych sojuszników na następną turę: [Ochrona] 2  
(najpierw na sojuszników bez efektu [Ochrona], a wśród nich na sojuszników z Biura Jutrzenka; 1 raz na turę)  
[Przy użyciu] Jeśli moc efektu [Oparzenie] na sobie wynosi co najmniej 15: moc monety +1  
[Po ataku] Działają poniższe efekty  
- Nakłada na wszystkich sojuszników na następną turę: [Witanie Brzasku] 3  
- Zużywa do 15 mocy efektu [Oparzenie] na sobie, by odzyskać HP równe (15 + zużyta moc efektu [Oparzenie])% maks. HP  
- Zużywa w całości: [Ogień Jutrzenki]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 3  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Wywołuje efekt [Oparzenie] celu. [Oparzenie] celu: licznik -1

*Od ulepszenia 4:* Obrażenia +75% za każdy brakujący cel względem wagi ataku tej umiejętności (w skupionej walce: części)  
[Przy użyciu] Nakłada na 2 losowych innych sojuszników na następną turę: [Ochrona] 2  
(najpierw na sojuszników bez efektu [Ochrona], wśród nich na tych z Biura Jutrzenka; 1 raz na turę)  
[Przy użyciu] Jeśli moc efektu [Oparzenie] na sobie wynosi co najmniej 15: moc monety +1  
[Przy użyciu] Moc monety +1 za każde 6 pkt sumy [Oparzenie] i [Drżenie] głównego celu (maks. 2)  
[Po ataku] Działają poniższe efekty  
- Nakłada na wszystkich sojuszników na następną turę: [Witanie Brzasku] 3  
- Zużywa do 15 mocy [Oparzenie] na sobie, by odzyskać HP równe (15 + zużyta moc [Oparzenie])% maks. HP  
- Zużywa w całości: [Ogień Jutrzenki]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 5  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Żar])  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Wywołuje efekt [Oparzenie] celu. [Oparzenie] celu: licznik -1

#### Umiejętność 5 (×0): 1121607

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | obrona: kontra |          5 |         +3 |      4 |           +4 |    3 |

#### Obrona: Obrońca

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ogień Jutrzenki] 5 (1 raz na turę)  
[Po wygranym starciu] [Oparzenie] na sobie: licznik -2 (1 raz na turę)  
[Na koniec umiejętności] [Oparzenie] na sobie: moc -5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 3:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przed użyciem] Jeśli [Ogień Jutrzenki] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ogień Jutrzenki] 5 (1 raz na turę)  
[Po wygranym starciu] [Oparzenie] na sobie: licznik -2 (1 raz na turę)  
[Na koniec umiejętności] [Oparzenie] na sobie: moc -5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
[Na początku walki] Zyskuje: [Osłanianie] 1 (1 raz na turę)  
[Przed użyciem] Jeśli [Ogień Jutrzenki] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ogień Jutrzenki] 5 (1 raz na turę)  
[Przy użyciu] Moc końcowa +1 za każde 4 punkty sumy efektów [Oparzenie] i [Drżenie] celu (maks. 2)  
[Po wygranym starciu] [Oparzenie] na sobie: licznik -2 (1 raz na turę)  
[Na koniec umiejętności] [Oparzenie] na sobie: moc -5 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +1)

#### Obrona: Drżenie powietrza

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Osłanianie]  
[Przy użyciu] Zyskuje: [Ogień Jutrzenki] 5 (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ochrona] 2 (1 raz na turę)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

*Od ulepszenia 4:* [Kontra podejmująca starcie]  
Umiejętność tylko dla efektu [Osłanianie]  
[Przy użyciu] Zyskuje: [Ogień Jutrzenki] 5 (1 raz na turę)  
[Przy użyciu] Zyskuje: [Ochrona] 2 (1 raz na turę)  
[Przy użyciu] Moc monety +1 za każde 6 punktów sumy efektów [Oparzenie] i [Drżenie] celu (maks. 2)  
[Przy użyciu] Jeśli [Ogień Jutrzenki] wynosi co najmniej 20 lub w tej turze padła umiejętność ‘Brzask’, wszystkie monety tej umiejętności to teraz [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 1

#### Pasywka bojowa: Fikser o brzasku

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie zyskuje: [Ogień Jutrzenki] 0  
  
Obrażenia od efektu [Oparzenie] nie powodują przełamania ani nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Jeśli HP wynosi poniżej 50%, efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Biuro Jutrzenka

*od ulepszenia 1*

Przy pierwszym pojawieniu się na etapie, jeśli na polu walki są co najmniej 2 Tożsamości Biura Jutrzenka (wliczając tę), nakłada na wszystkie Tożsamości Biura Jutrzenka: [Biuro Jutrzenka] w liczbie równej ich liczbie  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Od Brzasku po Zachód]  
- Jeśli Gregor, szef Biura Jutrzenka, nie żyje, na początku tury [Od Brzasku po Zachód] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Płonący Zachód]  
- Jeśli na początku tury HP Sinclaira, Fiksera Biura Jutrzenka, wynosi poniżej 50%, nakłada: [Mechanizm Ucieczki] (1 raz na walkę)

#### Pasywka bojowa: Fikser o brzasku

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie zyskuje: [Ogień Jutrzenki] 0  
  
Obrażenia od efektu [Oparzenie] nie powodują przełamania ani nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Jeśli HP wynosi poniżej 50%, efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Biuro Jutrzenka

*od ulepszenia 2*

Przy pierwszym pojawieniu się na etapie, jeśli na polu walki są co najmniej 2 Tożsamości Biura Jutrzenka (wliczając tę), nakłada na wszystkie Tożsamości Biura Jutrzenka: [Biuro Jutrzenka] w liczbie równej ich liczbie  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Od Brzasku po Zachód]  
- Jeśli Gregor, szef Biura Jutrzenka, nie żyje, na początku tury [Od Brzasku po Zachód] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Płonący Zachód]  
- Jeśli na początku tury HP Sinclaira, Fiksera Biura Jutrzenka, wynosi poniżej 50%, nakłada: [Mechanizm Ucieczki] (1 raz na walkę)

#### Pasywka bojowa: Morgenfeuer [Warsztat Stigma]

*od ulepszenia 2; posiadane 2× Gniew, posiadane 2× Lenistwo*

Gdy inna Tożsamość Biura Jutrzenka spełni poniższy warunek, Gregor, szef Biura Jutrzenka, używa umiejętności ‘Błysk świtu’ na wrogim celu (1 raz na turę na Tożsamość)  
- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa jej na ten cel  
(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)  
- Po ataku umiejętnością ‘Wyrzut’, ‘Wyrzut - samo południe’ lub ‘Rozczłonkowanie w samo południe’ Faust, Fikserki Biura Jutrzenka, albo ‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka, używa jej na trafionego wroga (najpierw przełamane cele)  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, trafienie dodaną monetą umiejętności podstawowej Gregora, szefa Biura Jutrzenka, zadaje dodatkowe obrażenia typu Gniew równe mocy efektu [Oparzenie] celu (maks. 10, maks. 20 na turę)  
- Liczy się to jako wywołanie efektu [Oparzenie]

#### Pasywka bojowa: Fikser o brzasku

*od ulepszenia 3*

Przy pierwszym pojawieniu się na etapie zyskuje: [Ogień Jutrzenki] 0  
  
Obrażenia od efektu [Oparzenie] nie powodują przełamania ani nie obniżają HP poniżej 1  
Obrażenia otrzymywane od efektu [Oparzenie] -50% (z zaokrągleniem w dół)  
- Jeśli HP wynosi poniżej 50%, efekt się wzmacnia: obrażenia otrzymywane od efektu [Oparzenie] -75% (z zaokrągleniem w dół)

#### Pasywka bojowa: Biuro Jutrzenka

*od ulepszenia 3*

Przy pierwszym pojawieniu się na etapie, jeśli na polu walki są co najmniej 2 Tożsamości Biura Jutrzenka (wliczając tę), nakłada na wszystkie Tożsamości Biura Jutrzenka: [Biuro Jutrzenka] w liczbie równej ich liczbie  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, działa, co następuje  
- Sinclair, Fikser Biura Jutrzenka, zyskuje: [Od Brzasku po Zachód]  
- Jeśli Gregor, szef Biura Jutrzenka, nie żyje, na początku tury [Od Brzasku po Zachód] u Sinclaira, Fiksera Biura Jutrzenka, przechodzi w nowy efekt: [Płonący Zachód]  
- Jeśli na początku tury HP Sinclaira, Fiksera Biura Jutrzenka, wynosi poniżej 50%, nakłada: [Mechanizm Ucieczki] (1 raz na walkę)

#### Pasywka bojowa: Morgenfeuer [Warsztat Stigma]

*od ulepszenia 3; posiadane 2× Gniew, posiadane 2× Lenistwo*

Mając efekt [Witanie Brzasku], przy trafieniu podstawową umiejętnością ataku zyskuje: [Ogień Jutrzenki] 2  
  
Gdy inna Tożsamość Biura Jutrzenka spełni poniższy warunek, Gregor, szef Biura Jutrzenka, używa umiejętności ‘Błysk świtu’ na wrogim celu (1 raz na turę na Tożsamość)  
- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa jej na ten cel  
(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)  
- Po ataku umiejętnością ‘Wyrzut’, ‘Wyrzut - samo południe’ lub ‘Rozczłonkowanie w samo południe’ Faust, Fikserki Biura Jutrzenka, albo ‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka, używa jej na trafionego wroga (najpierw przełamane cele)  
  
Jeśli Sinclair, Fikser Biura Jutrzenka, jest na polu walki, trafienie dodaną monetą umiejętności podstawowej Gregora, szefa Biura Jutrzenka, zadaje dodatkowe obrażenia typu Gniew równe mocy efektu [Oparzenie] celu (maks. 10, maks. 20 na turę)  
- Liczy się to jako wywołanie efektu [Oparzenie]

#### Pasywka wsparcia: Proteza Warsztatu Stigma

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 sojusznik o najwyższym aktualnym HP trafia atakiem wroga z efektem [Oparzenie], nakłada: [Drżenie] 2 (1 raz na turę)  
- Jeśli [Oparzenie] celu wynosi co najmniej 10, przy trafieniu ostatnią monetą wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1 (1 raz na turę)

#### Kwestie

- **Pozyskanie Tożsamości:** Och… ziołowa herbata? Dziś ma wyjątkowo mocny smak i aromat, to lubię. I żółtko znowu ładnie pływa na samym środku, co?
- **Poranne powitanie:** Sinclair, chłopcze, od rana się napracujesz. Wczoraj zlecenie skończyło się późno, mówiłem, że możecie przyjść później. O, panno Faust. Zlecenie Tysiąc Igieł… dobrze poszło?
- **Popołudniowe powitanie:** Idźcie zjeść na mieście. Ja coś przekąszę w biurze. No. Muszę się zastanowić, co z następnym zleceniem. Wiecie, prawda? Ostatnio dużo się o nim mówi. O tym zaproszeniu.
- **Wieczorne powitanie:** Ojej… Już nawet długo usiedzieć na krześle to dla mnie męka. Na starość, jak popracuję do wieczora, to krzyż mi pęka. Panno Faust, ty też nie przesadzaj i wracaj do domu. Pochodzenie tego rezonatora sam sprawdzę. Nie musi się pan o mnie martwić, Gregor. Nie… po prostu jak nie wyjdziesz, to nie zamknę biura…
- **Rozmowa 1:** Hm? Ten nekrolog? Ach, nie przejmuj się. Ten typ zawsze działał mi na nerwy. Marny był z niego kolega… Zawsze myślał tak płytko.
- **Rozmowa 2:** Za moich czasów… o takim aromacie ziołowej herbaty można było tylko pomarzyć. Zamiast unoszącej się pary był tylko gryzący dym, a ludźmi pachniało, ale wyłącznie w złym sensie.
- **Rozmowa 3:** Nie gońcie za bardzo za samą sławą i awansem, dzieciaki. Nie umiem tego dobrze wytłumaczyć… ale kiedy pomyślę o tym, czego mam coraz więcej, nagle robi mi się niedobrze. Pewnie choć ja nie pamiętam… to ciało przypomina sobie z doświadczenia. Że to wszystko nie było niczym dobrym.
- **Rozmowa po synchronizacji 1:** Policz życia, które odebrałeś… I zadaj sobie pytanie. Czy twoje życie naprawdę jest warte więcej niż one wszystkie razem?
- **Rozmowa po synchronizacji 2:** Ile lat człowiek nazbierał… tyle doświadczeń wyryło mu się na całym ciele. Przecież się mówi, nie? Że w Mieście silny jest ten, kto przeżył.
- **Bezczynność:** Uff… No, to już naprawdę klasa Barwnego Fiksera…
- **Synchronizacja:** …Uff. No i co, myślałeś, że nałykawszy się tyle śmierci, spokojnie to sobie zakończysz? Tym razem lepiej się przygotuj. Żółtodziobie.
- **Wybór do składu:** Wszyscy gotowi?
- **Wejście na etap:** No to wchodzimy.
- **Wybór w walce:** Zamiast przejmować się mną, lepiej pomyśl o sobie. Bo przegapisz to, co najważniejsze.
- **Rozpoczęcie ataku:** Jak światło brzasku.
- **Przełamanie wroga:** Bardzo się zmęczyłeś, co?
- **Przełamanie:** Takie coś… trzeba przetrzymać siłą ducha.
- **Pokonanie wroga:** Co za cherlaki.
- **Własna śmierć:** Nie trzeba… dzielić losu… ze wszystkimi.
- **Udana próba:** Ha, młody człowiek, a nawet tego nie umie.
- **Nieudana próba:** Hmm… Czemu te dzisiejsze rzeczy są takie skomplikowane?
- **Zwycięstwo:** Wyrazy szacunku dla waszej odwagi. Po kilku starciach ostrzy powinniście byli zrozumieć… a mimo to nie cofnęliście się do końca. Dzięki wam moi też dostali nauczkę razem z ranami.
- **Zwycięstwo EX CLEAR:** Coś dziś byli nie w formie…? Gdybym wiedział, że to takie zlecenie, nie musiałbym się nawet zastanawiać. Poszukać też ksiąg innych? Tak, tak. Przy okazji zgarnijmy dodatkowy zarobek. Ach, tę od Zwei koniecznie weź. Sporo za nią dostaniemy.
- **Porażka:** Myślałem… że kiedyś do tego końca dotrę. Nie żal mi tego, co zostało z życia. Martwi mnie tylko… przyszłość tego młodzika…

### 000 Haute Couture:: Le Rouge B2F Kłębowisko Kłębek — Gregor
Season 8: Punctum · Le Rouge, Sisyphe

| Parametr                  | Wartość bazowa                                                             |
| ------------------------- | -------------------------------------------------------------------------- |
| Rzadkość                  | 000                                                                        |
| Sezon                     | Season 8: Punctum                                                          |
| HP                        | 80 (+3,2 za poziom)                                                        |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                                      |
| Poziom obrony             | poziom +3                                                                  |
| Odporności                | Cięcie ×2 (Podatność), Przebicie ×0,5 (Wytrzymałość), Uderzenie ×1 (Norma) |
| Progi Przełamania (HP)    | 50% / 30%                                                                  |
| Grzech wyróżniony         | Obżarstwo                                                                  |
| Słowa kluczowe            | Krwawienie, Ładunek                                                        |
| Data aktualizacji         | 20261126                                                                   |

#### Umiejętność 1 (×3): Pulsująca Nicią

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Przebicie |          2 |         +2 |      3 |           +3 |    1 |
|          3 | Obżarstwo | Przebicie |          2 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Na początku walki] Odzyskuje HP Sojusznik posiadający [Połączona Nić] równy 10% Maks. HP tego sojusznika (1 raz na turę)  
[Przy użyciu] Przy mniej niż 5 Licznika [Pulsowanie] zużywa (2 x (5 - obecne Liczniki [Pulsowanie]))% Maks. HP, aby zwiększyć Licznik [Pulsowanie] do 5  
Moneta 1: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 2: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 3: [Przy trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 2:* [Na początku walki] Odzyskuje HP Sojusznik posiadający [Połączona Nić] równy 10% Maks. HP tego sojusznika (1 raz na turę)  
[Przy użyciu] Przy mniej niż 5 Licznika [Pulsowanie] zużywa (2 x (5 - obecne Liczniki [Pulsowanie]))% Maks. HP, aby zwiększyć Licznik [Pulsowanie] do 5  
[Przy użyciu] Jeżeli cel ma 6+ Mocy [Krwawienie], Moc Monet +1  
Moneta 1: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 2: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 3: [Przy trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 4:* [Na początku walki] Odzyskuje HP Sojusznik posiadający [Połączona Nić] równy 10% Maks. HP tego sojusznika (1 raz na turę)  
[Przy użyciu] Przy mniej niż 5 Licznika [Pulsowanie] zużywa (2 x (5 - obecne Liczniki [Pulsowanie]))% Maks. HP, aby zwiększyć Licznik [Pulsowanie] do 5  
[Przy użyciu] Moc Końcowa +1 za każde 2 Mocy [Pulsowanie] (maks. 2)  
[Przy użyciu] Jeżeli cel ma 6+ Mocy [Krwawienie], Moc Monet +1  
Moneta 1: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 2: [Przy trafieniu] Zwiększa własny Licznik [Pulsowanie] o 2  
Moneta 3: [Przy trafieniu] Nakłada 3 [Krwawienie]

#### Umiejętność 2 (×2): Tęsknotę i Pożądanie w Jedną Nić

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Przebicie |          4 |         +5 |      2 |           +4 |    1 |
|          3 | Żądza  | Przebicie |          4 |         +6 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Na początku walki] Zwiększa Licznik [Ładunek] Sojuszników posiadających [Połączona Nić] o 4 (1 raz na turę)  
[Na początku walki] Nakłada 1 [Wzrost Poziomu Ataku] na wszystkie sojuszników Le Rouge albo Tożsamości sojuszników wyposażone w Umiejętności Żądzy (włącznie z tą jednostką; 1 raz na turę)  
  
[Przy użyciu] Zużywa 4 Licznika [Pulsowanie], aby zyskać Moc Końcowa +1  
Moneta 1: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 1: [Przy trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 2: [Przy trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 2:* [Na początku walki] Zwiększa Licznik [Ładunek] Sojuszników posiadających [Połączona Nić] o 4 (1 raz na turę)  
[Na początku walki] Nakłada 1 [Wzrost Poziomu Ataku] na wszystkie sojuszników Le Rouge albo Tożsamości sojuszników wyposażone w Umiejętności Żądzy (włącznie z tą jednostką; 1 raz na turę)  
  
[Przy użyciu] Moc Monet +1 za każde 6 Mocy [Krwawienie] celu (maks. 2)  
[Przy użyciu] Zużywa 4 Licznika [Pulsowanie], aby zyskać Moc Końcowa +1  
Moneta 1: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 1: [Przy trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 2: [Przy trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 4:* [Na początku walki] Zwiększa Licznik [Ładunek] Sojuszników posiadających [Połączona Nić] o 4 (1 raz na turę)  
[Na początku walki] Nakłada 1 [Wzrost Poziomu Ataku] na wszystkie sojuszników Le Rouge albo Tożsamości sojuszników wyposażone w Umiejętności Żądzy (włącznie z tą jednostką; 1 raz na turę)  
  
[Przy użyciu] Moc Końcowa +1 za każde 2 Mocy [Pulsowanie] (maks. 2)  
[Przy użyciu] Moc Monet +1 za każde 6 Mocy [Krwawienie] celu (maks. 2)  
[Przy użyciu] Zużywa 4 Licznika [Pulsowanie], aby zyskać Moc Końcowa +1  
Moneta 1: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 1: [Przy trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy trafieniu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 2: [Przy trafieniu] Nakłada 3 [Krwawienie]

#### Umiejętność 3 (×1): Olśniewająco Splątana Nić

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Przebicie |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Żądza  | Przebicie |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Na początku walki] Nakłada 2 [Wzrost Poziomu Ataku] na siebie i sojusznika posiadającego [Połączona Nić]  
[Na początku walki] Nakłada 2 [Wzrost Mocy Ataku] i 3 [Zaszyty] na sojusznika posiadającego [Połączona Nić] (2 razy na turę)  
- Jeżeli ten sojusznik należy do Le Rouge, nakłada dodatkowo 2 [Wzrost Obrażeń]  
  
[Przy użyciu] Przy 2+ Mocy [Pulsowanie] Moc Końcowa +1  
[Przy użyciu] Jeżeli cel ma 6+ Mocy [Krwawienie], Moc Monet +1  
[Przy użyciu] Zadaje +30% obrażeń za każde 1 stosu [Czerwony Węzeł]  
  
[Po ataku] Zużywa do 15 Licznika [Pulsowanie], nakładając tyle Licznika [Ładunek] na sojusznika posiadającego [Połączona Nić]  
- Jeżeli ten efekt przekroczył maksymalny limit Licznika [Ładunek] celu, odzyskuje on HP równy (nadwyżka)% Maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje +8 Licznika [Pulsowanie]  
Moneta 2: [Przy trafieniu] Nakłada 1 [Spadek Poziomu Obrony]  
Moneta 3: [Przy trafieniu] Nakłada 3 [Krwawienie]

*Od ulepszenia 4:* [Na początku walki] Nakłada 2 [Wzrost Poziomu Ataku] na siebie i sojusznika posiadającego [Połączona Nić]  
[Na początku walki] Nakłada 2 [Wzrost Mocy Ataku] i 3 [Zaszyty] na sojusznika posiadającego [Połączona Nić] (2 razy na turę)  
- Jeżeli ten sojusznik należy do Le Rouge, nakłada dodatkowo 2 [Wzrost Obrażeń]  
  
[Przy użyciu] Moc Końcowa +1 za każde 2 Mocy [Pulsowanie] (maks. 3)  
[Przy użyciu] Moc Monet +1 za każde 6 Mocy [Krwawienie] celu (maks. 2)  
[Przy użyciu] Zadaje +30% obrażeń za każde 1 stosu [Czerwony Węzeł]  
  
[Po ataku] Zużywa do 15 Licznika [Pulsowanie], nakładając tyle Licznika [Ładunek] na sojusznika posiadającego [Połączona Nić]  
- Jeżeli ten efekt przekroczył maksymalny limit Licznika [Ładunek] celu, odzyskuje on HP równy (nadwyżka)% Maks. HP  
Moneta 1: [Przy trafieniu] Zyskuje +8 Licznika [Pulsowanie]  
Moneta 2: [Przy trafieniu] Nakłada 1 [Spadek Poziomu Obrony]  
Moneta 3: [Przy trafieniu] Nakłada 3 [Krwawienie]

#### Umiejętność 4 (×0): Wiązanie Luźnych Końców

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Przebicie |          4 |         +4 |      1 |           +0 |    1 |

[Na oślep]  
[Wyklucza starcie]  
Ta Umiejętność ma poniższe właściwości  
- Nie uruchamia Umiejętności obrony  
- Zewnętrzne efekty nie mogą ponownie jej użyć  
- Jej atak nie trafia  
  
[Przed użyciem] Jeżeli celem jest sojusznik, zmienia rodzaj własnej Nići  
- [Czerwona Nić Pożądania] -> [Złota Nić Tęsknoty]  
- [Złota Nić Tęsknoty] -> [Błękitna Nić Ukojenia]  
- [Błękitna Nić Ukojenia] -> [Czerwona Nić Pożądania]  
  
[Przy użyciu] Jeżeli nie ma Nići, zyskuje [Czerwona Nić Pożądania]  
  
[Po ataku] Jeżeli celem jest sojusznik, nakłada na niego [Połączona Nić] i uruchamia poniższe efekty według posiadanej Nići  
- [Czerwona Nić Pożądania]: Zwiększa Licznik [Ładunek] celu o 6  
- [Złota Nić Tęsknoty]: Nakłada 1 [Wzrost Mocy Ataku] i 1 [Wzrost Obrażeń] na cel  
- [Błękitna Nić Ukojenia]: Odzyskuje 15% Maks. HP ona i cel

#### Umiejętność 5 (×0): Wyciągnięcie Nići

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Przebicie |          6 |         +2 |      2 |           +3 |    3 |

[Wyklucza starcie]  
  
Przy trafieniu tą Umiejętnością odzyskuje 8% Maks. HP (1 raz na monetę)  
  
[Przy użyciu] Zyskuje +3 Licznika [Pulsowanie]  
Moneta 1: [Przy trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy trafieniu] Zużywa 5 Licznika [Pulsowanie], aby ponownie użyć tę monetę (1 raz na Umiejętność)

#### Obrona: Tam, gdzie Nić Splata Się

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          3 |        +10 |      1 |           +3 |    1 |
|          4 | Żądza   | obrona: blok |          3 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Garda Podejmująca Starcie]  
[Biegunowość]  
Jeżeli celuje w sojusznika, ta Umiejętność staje się [Wyklucza starcie]  
  
[Na początku walki] Zyskuje 2 [Zaszyty] (1 raz na turę)  
[Na początku walki] Zyskuje +4 Licznika [Pulsowanie] (2 razy na turę)  
[Na początku walki] Jeżeli celuje w sojusznika, stosuje Umiejętność „Wiązanie Luźnych Końców” na wskazanym sojuszniku (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

*Od ulepszenia 4:* [Garda Podejmująca Starcie]  
[Biegunowość]  
Jeżeli celuje w sojusznika, ta Umiejętność staje się [Wyklucza starcie]  
  
[Na początku walki] Zyskuje 2 [Zaszyty] (1 raz na turę)  
[Na początku walki] Nakłada +2 Licznika [Ładunek] na wszystkich sojuszników wyposażonych w Umiejętności Żądzy (włącznie z tą jednostką; 1 raz na turę)  
[Na początku walki] Zyskuje +4 Licznika [Pulsowanie] (2 razy na turę)  
[Na początku walki] Jeżeli celuje w sojusznika, stosuje Umiejętność „Wiązanie Luźnych Końców” na wskazanym sojuszniku (1 raz na turę)  
Moneta 1: [Niezniszczalna Moneta]

#### Pasywka bojowa: Nowy Głos... Nowy, *Szkarłatny* Głos

*od ulepszenia 1*

Zyskuje 1 Mocy [Pulsowanie] za każde łączne zużycie 10 Licznika [Pulsowanie] podczas walki  
  
Jeżeli Haute Couture::Szkarłatny Bóg Le Rouge Sinclair jest na polu bitwy, nakłada 1 [Złoty Całun]  
  
Na początku tury, przy maksymalnej wartości [Czerwony Węzeł], sojusznik Tożsamości Haute Couture::Szkarłatny Bóg Le Rouge Sinclair zyskuje poniższe efekty podczas stanu [Szlachetna Godność] (1 raz na spotkanie)  
  
- Zyskuje 1 [Szkarłatna Kołyska]  
- Maksymalny limit Licznika [Pulsowanie] +5  
- Zyskuje +5 Licznika [Pulsowanie] przed użyciem Umiejętności „La Voracité” i „La Castration”

#### Pasywka bojowa: Kłębek Splątany w Węzeł

*od ulepszenia 1*

Efekty zużywające HP z jej podstawowych Umiejętności nie Przełamują jej ani nie obniżają HP poniżej 1 (przy 1 HP efekty podstawowych Umiejętności zużywające HP uruchamiają się bez zużycia)  
  
Na koniec ataku Umiejętnością Żądzy użytej na wrogu przez sojusznika posiadającego [Połączona Nić] stosuje Umiejętność „Wyciągnięcie Nići” na głównym celu tego ataku (1 raz na turę)  
- Jeżeli główny cel już zginął, stosuje „Wyciągnięcie Nići” na losowym wrogu  
- Stosując „Wyciągnięcie Nići” tym efektem zyskuje 1 [Czerwony Węzeł]

#### Pasywka bojowa: Nowy Głos... Nowy, *Szkarłatny* Głos

*od ulepszenia 2*

Zyskuje 1 Mocy [Pulsowanie] za każde łączne zużycie 10 Licznika [Pulsowanie] podczas walki  
  
Jeżeli Haute Couture::Szkarłatny Bóg Le Rouge Sinclair jest na polu bitwy, nakłada 1 [Złoty Całun]  
  
Na początku tury, przy maksymalnej wartości [Czerwony Węzeł], sojusznik Tożsamości Haute Couture::Szkarłatny Bóg Le Rouge Sinclair zyskuje poniższe efekty podczas stanu [Szlachetna Godność] (1 raz na spotkanie)  
  
- Zyskuje 1 [Szkarłatna Kołyska]  
- Maksymalny limit Licznika [Pulsowanie] +5  
- Zyskuje +5 Licznika [Pulsowanie] przed użyciem Umiejętności „La Voracité” i „La Castration”

#### Pasywka bojowa: Kłębek Splątany w Węzeł

*od ulepszenia 2*

Efekty zużywające HP z jej podstawowych Umiejętności nie Przełamują jej ani nie obniżają HP poniżej 1 (przy 1 HP efekty podstawowych Umiejętności zużywające HP uruchamiają się bez zużycia)  
  
Na koniec ataku Umiejętnością Żądzy użytej na wrogu przez sojusznika posiadającego [Połączona Nić] stosuje Umiejętność „Wyciągnięcie Nići” na głównym celu tego ataku (1 raz na turę)  
- Jeżeli główny cel już zginął, stosuje „Wyciągnięcie Nići” na losowym wrogu  
- Stosując „Wyciągnięcie Nići” tym efektem zyskuje 1 [Czerwony Węzeł]

#### Pasywka bojowa: Dobrze, zatem kręcę kołowrotkiem.

*od ulepszenia 2; rezonans 3× Żądza*

Na początku walki zyskuje 1 [Zaszyty]  
Na początku walki zwiększa Licznik [Pulsowanie] o Rezonans Żądzy (maks. 7)

#### Pasywka wsparcia: Łatanie

*od ulepszenia 3; rezonans 4× Żądza*

Na początku walki nakłada 1 [Zaszyty] na 1 Sojusznika z najniższym procentem HP

#### Kwestie

- **Pozyskanie Tożsamości:** Here for some thread? All right, then tell me what you're here for—let's see what color your desires and longings have. If it's a shade I can admire, well... I might just let you have some.
- **Poranne powitanie:** The season's barely begun, and you're already making the most of it. With that much want to draw on, I'd say we can look forward to spinning some fine thread. So, come on... let me hear it, won't you? Lucky for you, I've got all the time in the world to listen.
- **Popołudniowe powitanie:** Think I'll take a little weight off the wheel... *groan* With the Voice of Fate gone quiet, no sense wearing myself down, spinning without a break... Ah, join me for a bite? This new Voice—the *Crimson* Voice—has deigned to speak to us. And He says when the urge to consume comes calling, we're to let it have its way.
- **Wieczorne powitanie:** Waiting 'til the last minute, aren't you? Coming to me for thread now, when the next season's about to roll in... *puff* ... Oh, I see. So this yearning of yours isn't some passing whim that just frays away with the change of the season—sure, I like that. All right, suppose I'll get wheeling then, huh?
- **Rozmowa 1:** Hmm... A radiant color, still steeped in sunlight. Back in the day, I'd have had a hard time letting thread like that go... But you know, things change. Nowadays, I find myself looking past the thread's beauty, instead admiring the hides I'll sew with it.
- **Rozmowa 2:** ... Let's say you'll just be spinning your wheels if there's no dye to work with. Best you stop by the Dyehouse for a bit. You'll have to take a number and get in the queue for the popular stuff... Ah, though you could get through a fair bit quicker if you don't rub that fella in the Dyehouse the wrong way... *Could*. Hah, and if you're a smoker, make sure to let the cigarette wait its turn outside.
- **Rozmowa 3:** I've got... well, *this* for an arm, you see. Hard to do anything that needs a delicate touch when one side of you's built like this. But... see this? Attach a doodad here, another thingamajig there—and as far as useful goes... *puff* it can pull its weight, I suppose. Look, I can run the needle through this part and thread it with the other... And there you go. Usually takes at least three people to pull that off.
- **Rozmowa po synchronizacji 1:** Get a good grip on that cocoon, wring it dry... and all kinds of desire will ooze and spill from it. Liquid desires that will draw out into a single fine thread... Twist it once, give it another turn... *puff* Hard not to reach for it when it's just there for the taking. Say, why don't we settle on a little deal? I take half for myself, and you buy the half that's left. Come on, it's a fair enough arrangement, isn't it? You get to leave with the thread you want instead of joining my spools yourself.
- **Rozmowa po synchronizacji 2:** All that time at the wheel, and every last thread went to patch and cover someone else's back—because that was what the Voice of Fate wanted. *puff* And I'm following wherever the Voice leads, same as ever. This time, the Crimson Voice says that the thread I spin's gonna warm my own back, and I live to obey His instructions. Oh, but that shouldn't mean I'm... feathering my own nest.
- **Bezczynność:** ... Getting bored? Why don't you light one up, then? My Skein Nest here's a smoking area.
- **Synchronizacja:** Right, our wants have crossed threads, eh? And there's only one way... to align them. One desire must be swallowed to make room for the other.
- **Wybór do składu:** So, got some thread you want spun?
- **Wejście na etap:** I like to work without hindrance. Guess I'll have to get rid of these myself.
- **Wybór w walce:** Hmm... Did you bring the dye you need?
- **Rozpoczęcie ataku:** Bygone things of eld. That's all they are.
- **Przełamanie wroga:** That's just the way it goes.
- **Przełamanie:** The thread's all tangled up...!
- **Pokonanie wroga:** My yearning was simply more honest than yours. No dressing it up.
- **Własna śmierć:** Couldn't find... a spool for it...
- **Udana próba:** Well, I had nice material to spin from.
- **Nieudana próba:** Thread spun under hindrance—that's what this is. You can't expect any beautiful colors.
- **Zwycięstwo:** With this... every last strand's been drawn. A bit less radiant after that business with those things of eld, but give it some decent hide to hold it together, and it'll serve nicely enough. *puff* What was that? Well, can't argue with that. These days, fine thread's no longer the be-all end-all like it used to be for me.
- **Zwycięstwo EX CLEAR:** Now that's... almost making me covet it in earnest. Spun clear as a gemstone, a vivid crimson with a shine to match. *puff* Have you got a spool for it? No? Th-that's, uh... fine. Make it into a nice and round tangle of yarn. Round, all right? That's the most stable shape.
- **Porażka:** No need to... make a big deal out of it. I suppose my yearning just didn't measure up. When one desire's greater, the other gets swallowed to make room. It's always been— ... Has it? My yearning... wasn't strong enough? Hundreds, *thousands* of seasons, each one layered into the next... and it still wasn't enough?!
