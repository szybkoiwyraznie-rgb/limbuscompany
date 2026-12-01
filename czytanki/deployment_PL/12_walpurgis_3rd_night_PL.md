# Limbus Company — 3. Noc Walpurgii — deploymenty misji

Chronologicznie: każde spotkanie (etap, walka lochu, walka po wydarzeniu) — fale przeciwników, a pod nimi pełne karty (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z częściami i punktami wyboru) tylko tych jednostek, które w tej części pojawiają się po raz pierwszy; przy kolejnych spotkaniach — odsyłacz. „poz.” = poziom jednostki; „(wsparcie)” = jednostka towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData. Etapy-lochy: wszystkie walki z mapy lochu (zwykłe, trudne, z Anomaliami, bossowie) wg pięter i sektorów. Walki z Anomaliami spoza map lochów → sekcja „Spotkania z Anomalią”.

## Część: Część `wp3`

### Etap 5-55

- **Fala 1:** Wróżkowa Królowa ×1 (poz. 45); Wróżkowa Masa ×3 (poz. 45)

#### Wróżkowa Królowa

*Wystąpienia w tej części: ×2 w 2 spotkaniach (poz. 45).*

| Parametr   | Wartość               |
| ---------- | --------------------- |
| Poziom     | —                     |
| HP         | 705 (+24,3 za poziom) |
| Odporności | wszystkie ×1 (Zwykła) |

*Opis:* Główne Ciało

**Części (anatomia):**

##### Tułów

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 639 (+22,02 za poziom)                                                                                                                                                   |
| Szybkość          | 1–4                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Prawe ramię

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 115 (+3,96 za poziom)                                                                                                                                                    |
| Szybkość          | 1–4                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Lewe ramię

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 115 (+3,96 za poziom)                                                                                                                                                    |
| Szybkość          | 1–4                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Umiejętność: Rozkaz królowej

| Poz. | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | obrona: blok |         10 |        +10 |      1 |    1 |

##### Umiejętność: Trzepot Skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          3 |         +5 |      2 |    1 |

##### Umiejętność: Pożeranie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          6 |        +10 |      1 |    1 |

##### Umiejętność: Wygłodniały trzepot skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Dziki głód

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Odpoczynek

| Poz. | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: unik |          5 |        +10 |      1 |    1 |

**Pasywki:**

- **Chwilowa sytość** — na koniec tury: jeżeli sojusznik z [Przygotowane Mięso] ma 1 HP, zabija tego sojusznika; następnie wszystkie Części zyskują 5 [Wrażliwość], [Spadek Mocy Ataku] i [Spadek Mocy Obrony].
- **Dziki głód** — na początku tury: jeżeli są żyjący sojusznicy z HP 25%- lub mniej, zabija wszystkich sojuszników.
przywraca HP równe (zabici sojusznicy x 5)% Maks. HP Core.
na koniec tury: bez żyjących sojuszników, zyskuje 20 [Wzrost Mocy Ataku] w następnej turze.
- **Rozdarte ramię** — gdy Ramię zostaje zniszczone, co turę na początku tury Korpus zyskuje 5 Krwawienia.
- **Zaproszenie na posiłek** — na koniec tury: wszyscy Grzesznicy przywracają 10 Poczytalności i zyskują +1 zasobu E.G.O każdego Atrybutu

#### Wróżkowa Masa

*Wystąpienia w tej części: ×6 w 2 spotkaniach (poz. 45).*

| Parametr   | Wartość               |
| ---------- | --------------------- |
| Poziom     | —                     |
| HP         | 34 (+1,18 za poziom)  |
| Odporności | wszystkie ×1 (Zwykła) |

*Opis:* Główne Ciało

**Części (anatomia):**

##### Tułów

| Parametr          | Wartość                                                                                                                                                                           |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom            | —                                                                                                                                                                                 |
| HP                | 34 (+1,18 za poziom)                                                                                                                                                              |
| Szybkość          | 2–5                                                                                                                                                                               |
| Progi przełamania | 60%                                                                                                                                                                               |
| Odporności        | Cięcie ×1,5; Uderzenie ×0,75; Gniew ×1,2; Żądza ×1,5 (Słaba); Lenistwo ×0,75 (Odporna); Pycha ×0,75 (Odporna); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Umiejętność: Mlask, mlask

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          3 |         +1 |      2 |    1 |

##### Umiejętność: Łakomstwo

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          4 |        +10 |      1 |    1 |

##### Umiejętność: Drobny trzepot skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Cięcie |          3 |         +3 |      3 |    1 |

##### Umiejętność: Odpoczynek

| Poz. | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: unik |          5 |         +1 |      1 |    1 |

**Pasywki:**

- **Opieka** — na początku tury: przywraca HP równe 15% Maks. HP
- **Świeżość przede wszystkim** — HP nie spada poniżej 1

### Etap 5-56

- **Fala 1:** Wróżkowa Królowa (wariant 2) ×1 (poz. 45); Wróżkowa Masa (wariant 2) ×3 (poz. 45); Wróżkowa Masa (wariant 2) ×1 (poz. 45) (wsparcie)

#### Wróżkowa Królowa (wariant 2)

*Wystąpienia w tej części: ×1 w 1 spotkaniu (poz. 45).*

| Parametr   | Wartość               |
| ---------- | --------------------- |
| Poziom     | —                     |
| HP         | 705 (+24,3 za poziom) |
| Odporności | wszystkie ×1 (Zwykła) |

*Opis:* Główne Ciało

**Części (anatomia):**

##### Tułów

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 639 (+22,02 za poziom)                                                                                                                                                   |
| Szybkość          | 5–7                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Prawe ramię

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 115 (+3,96 za poziom)                                                                                                                                                    |
| Szybkość          | 5–8                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Lewe ramię

| Parametr          | Wartość                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                        |
| HP                | 115 (+3,96 za poziom)                                                                                                                                                    |
| Szybkość          | 5–9                                                                                                                                                                      |
| Progi przełamania | 50%                                                                                                                                                                      |
| Odporności        | Cięcie ×1,2; Uderzenie ×0,5; Gniew ×1,5 (Słaba); Żądza ×1,2; Lenistwo ×0,5 (Nieskut.); Pycha ×0,75 (Odporna); Zazdrość ×1,2; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Umiejętność: Rozkaz królowej

| Poz. | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | obrona: blok |         10 |        +10 |      1 |    1 |

##### Umiejętność: Trzepot Skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          3 |         +5 |      2 |    1 |

##### Umiejętność: Pożeranie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          6 |        +10 |      1 |    1 |

##### Umiejętność: Wygłodniały trzepot skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Dziki głód

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Odpoczynek

| Poz. | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: unik |          5 |        +10 |      1 |    1 |

##### Umiejętność: Pora zapłacić za opiekę

| Poz. | Grzech   | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | obrona: blok |          5 |         +5 |      1 |    1 |

**Pasywki:**

- **Rozdarte ramię** — gdy Ramię zostaje zniszczone, co turę na początku tury Korpus zyskuje 5 Krwawienia.
- **Pusty brzuch** — na koniec tury: jeżeli sojusznik z [Przygotowane Mięso] jest Przełamany, zabija tego sojusznika.
- **Nienasycony głód** — po zabiciu sojusznika przywraca 20 HP Core, a w następnej turze zyskuje 1 [Wrażliwość].
- **Głód** — na koniec tury: jeżeli jednostka nie zdołała zabić sojusznika z Prepared Meat, zyskuje 1 [Głód]. przy 75%- HP, zyskuje 2. przy 50%- HP, zyskuje 3.
na początku tury: jeżeli jednostka zabiła sojusznika z Prepared Meat, traci 1 [Głód].
- **Chwilowa sytość** — na koniec tury: przy 0 [Głód], zyskuje (liczba sojuszników zabitych w tej turze x 3) [Spadek Poziomu Ataku] i [Spadek Poziomu Obrony].
- **Dziki głód** — na koniec tury: przy 4 [Głód], zmienia wzór na silniejszy.
- **Zaproszenie na posiłek** — na koniec tury: wszyscy Grzesznicy przywracają 10 Poczytalności i zyskują +1 zasobu E.G.O każdego Atrybutu

#### Wróżkowa Masa (wariant 2)

*Wystąpienia w tej części: ×4 w 1 spotkaniu (poz. 45) · też jako wsparcie.*

| Parametr   | Wartość               |
| ---------- | --------------------- |
| Poziom     | —                     |
| HP         | 57 (+1,97 za poziom)  |
| Odporności | wszystkie ×1 (Zwykła) |

*Opis:* Główne Ciało

**Części (anatomia):**

##### Tułów

| Parametr          | Wartość                                                                                                                                                                           |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom            | —                                                                                                                                                                                 |
| HP                | 57 (+1,97 za poziom)                                                                                                                                                              |
| Szybkość          | 2–5                                                                                                                                                                               |
| Progi przełamania | 60%                                                                                                                                                                               |
| Odporności        | Cięcie ×1,5; Uderzenie ×0,75; Gniew ×1,2; Żądza ×1,5 (Słaba); Lenistwo ×0,75 (Odporna); Pycha ×0,75 (Odporna); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część

##### Umiejętność: Mlask, mlask

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          3 |         +1 |      2 |    1 |

##### Umiejętność: Łakomstwo

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżar. | Cięcie |          4 |        +10 |      1 |    1 |

##### Umiejętność: Drobny trzepot skrzydeł

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Cięcie |          3 |         +3 |      3 |    1 |

##### Umiejętność: Odpoczynek

| Poz. | Grzech        | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: unik |          5 |         +1 |      1 |    1 |

**Pasywki:**

- **Opieka** — na początku tury: przywraca HP równe 15% Maks. HP

### Etap 5-57

- **Fala 1:** Wróżkowa Królowa ×1 (poz. 45); Wróżkowa Masa ×3 (poz. 45)

*Opis przy wcześniejszym spotkaniu: Wróżkowa Królowa, Wróżkowa Masa.*
