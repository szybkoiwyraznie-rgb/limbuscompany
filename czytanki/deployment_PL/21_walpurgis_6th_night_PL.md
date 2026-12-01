# Limbus Company — 6. Noc Walpurgii — deploymenty misji

Dla każdego etapu: fale przeciwników, a pod nimi pełne karty (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z częściami). Dane celowo powtarzają się między etapami. „poz.” = poziom jednostki w etapie; „(wsparcie)” = jednostka towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData. Etapy-lochy: wszystkie walki z mapy lochu (zwykłe, trudne, z Anomaliami, bossowie) wg pięter i sektorów. Walki z Anomaliami spoza map lochów → sekcja „Spotkania z Anomalią”.

## Część: Część `wp6`

### Etap 5-66

- **Fala 1:** Rycerz Rozpaczy ×1 (poz. 55); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie)

#### Rycerz Rozpaczy

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 3 · maks. 4    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                     |
| ----------------- | ------------------------------------------- |
| Poziom            | —                                           |
| HP                | 783 (+27 za poziom)                         |
| Szybkość          | 2–4                                         |
| Progi przełamania | 90% / 10%                                   |
| Odporności        | Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Rycerza Rozpaczy

##### Umiejętność: Kaskada Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Ostre Łzy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      3 |    1 |

##### Umiejętność: Płynące Łzy Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      5 |    1 |

##### Umiejętność: Dzielony Smutek, Stępiały

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +11 |      1 |    1 |

##### Umiejętność: Gwałtowna Kaskada Pustej Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arkan: Łza i Przebicie

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **Rycerz Rozpaczy** — otrzymuje -50% obrażeń z [Podpalenie], [Krwawienie], [Wstrząs], [Rozdarcie] i [Zatonięcie] (zaokrąglone w dół)
jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu (nie zużywa też Licznika)
- **Rzeka Bezsilnych Łez** — na początku tury, jeżeli żaden z mieczy na polu nie ma [Bezsilne Łzy], nakłada [Bezsilne Łzy] na 1 losowy miecz (1 raz na turę; nie aktywuje się, jeżeli jakiś miecz ma [Bezsilne Łzy])
- **Dzielony Smutek** — przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Ochrona] i 500 Tarczy
w następnej turze przyzywa Miecz Zapomnianego Rycerza
- **Wysłużony Rycerz** — za każdym razem, gdy miecz wbije się w tę jednostkę, zyskuje 1 [Pokruszona Duma], a zyskiwane co turę [Ochrona] maleje o 3, a zyskiwane co turę HP Tarczy maleje o 100
przy 3 [Pokruszona Duma] jednostka przestaje zyskiwać [Ochrona] i Tarczę co turę, a zamiast tego zostaje Przełamana w następnej turze i zyskuje [Zwietczały Rycerz]
- **Pusta Duma** — na koniec tury po pierwszym Przełamaniu, jeżeli jakiś Grzesznik ma 5+ [Zimne, Czarne Łzy], używa w następnej turze Umiejętności obszarowej
na koniec tury po pierwszym Przełamaniu, jeżeli wszyscy Grzesznicy mają [Zimne, Czarne Łzy], zyskuje w następnej turze [Błogosławieństwo Rozpaczy]
- **Ostatnia Sprawiedliwość** — gdy ta jednostka zostanie trafiona ARCANA SLAVE mając [Zwietczały Rycerz]: nie traci HP poniżej 5%, a na koniec tury unicestwia się

#### Miecz Zapomnianego Rycerza

*Wystąpienia: ×3 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 42 (+1,45 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                              |
| HP         | 42 (+1,45 za poziom)                                                                                                                                           |
| Szybkość   | 1–3                                                                                                                                                            |
| Odporności | Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          3 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

### Etap 5-67

- **Fala 1:** Rycerz Rozpaczy ×1 (poz. 55); Miecz Łamiący Serce ×1 (poz. 55) (wsparcie); Miecz Rozdzierający Serce ×1 (poz. 55) (wsparcie); Miecz Przeszywający Serce ×1 (poz. 55) (wsparcie)

#### Rycerz Rozpaczy

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 4 · maks. 4    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                     |
| ----------------- | ------------------------------------------- |
| Poziom            | —                                           |
| HP                | 783 (+27 za poziom)                         |
| Szybkość          | 2–4                                         |
| Progi przełamania | 90% / 10%                                   |
| Odporności        | Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Rycerza Rozpaczy

##### Umiejętność: Kaskada Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Ostre Łzy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      3 |    1 |

##### Umiejętność: Płynące Łzy Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      5 |    1 |

##### Umiejętność: Dzielony Smutek, Stępiały

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +11 |      1 |    1 |

##### Umiejętność: Gwałtowna Kaskada Pustej Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arkan: Łza i Przebicie

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **Rycerz Rozpaczy** — otrzymuje -50% obrażeń z [Podpalenie], [Krwawienie], [Wstrząs], [Rozdarcie] i [Zatonięcie] (zaokrąglone w dół)
jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu (nie zużywa też Licznika)
- **Rzeka Bezsilnych Łez** — na początku tury, jeżeli żaden z mieczy na polu nie ma [Bezsilne Łzy], nakłada [Bezsilne Łzy] na 1 losowy miecz (1 raz na turę; nie aktywuje się, jeżeli jakiś miecz ma [Bezsilne Łzy])
- **Dzielony Smutek** — przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Ochrona] i 500 Tarczy
w następnej turze przyzywa Miecz Łamiący Serce, Miecz Rozdzierający Serce i Miecz Przeszywający Serce
- **Wysłużony Rycerz** — za każdym razem, gdy miecz wbije się w tę jednostkę, zyskuje 1 [Pokruszona Duma], a zyskiwane co turę [Ochrona] maleje o 3, a zyskiwane co turę HP Tarczy maleje o 100
przy 3 [Pokruszona Duma] jednostka przestaje zyskiwać [Ochrona] i Tarczę co turę, a zamiast tego zostaje Przełamana w następnej turze i zyskuje [Zwietczały Rycerz]
- **Pusta Duma** — na koniec tury po pierwszym Przełamaniu, jeżeli jakiś Grzesznik ma 5+ [Zimne, Czarne Łzy], używa w następnej turze Umiejętności obszarowej
na koniec tury po pierwszym Przełamaniu, jeżeli wszyscy Grzesznicy mają [Zimne, Czarne Łzy], zyskuje w następnej turze [Błogosławieństwo Rozpaczy]
- **Ostatnia Sprawiedliwość** — gdy ta jednostka zostanie trafiona ARCANA SLAVE mając [Zwietczały Rycerz] i mniej niż 600 HP: nie traci HP poniżej 5%, a na koniec tury unicestwia się

#### Miecz Łamiący Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×0,1; Kłucie ×0,1; Obuch ×2; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

#### Miecz Rozdzierający Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×2; Kłucie ×0,1; Obuch ×0,1; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

#### Miecz Przeszywający Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×0,1; Kłucie ×2; Obuch ×0,1; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

### Etap 5-68

- **Fala 1:** Rycerz Rozpaczy ×1 (poz. 55); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie); Miecz Zapomnianego Rycerza ×1 (poz. 55) (wsparcie)

#### Rycerz Rozpaczy

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 3 · maks. 4    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                     |
| ----------------- | ------------------------------------------- |
| Poziom            | —                                           |
| HP                | 783 (+27 za poziom)                         |
| Szybkość          | 2–4                                         |
| Progi przełamania | 90% / 10%                                   |
| Odporności        | Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Rycerza Rozpaczy

##### Umiejętność: Kaskada Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Ostre Łzy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      3 |    1 |

##### Umiejętność: Płynące Łzy Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      5 |    1 |

##### Umiejętność: Dzielony Smutek, Stępiały

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +11 |      1 |    1 |

##### Umiejętność: Gwałtowna Kaskada Pustej Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arkan: Łza i Przebicie

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **Rycerz Rozpaczy** — otrzymuje -50% obrażeń z [Podpalenie], [Krwawienie], [Wstrząs], [Rozdarcie] i [Zatonięcie] (zaokrąglone w dół)
jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu (nie zużywa też Licznika)
- **Rzeka Bezsilnych Łez** — na początku tury, jeżeli żaden z mieczy na polu nie ma [Bezsilne Łzy], nakłada [Bezsilne Łzy] na 1 losowy miecz (1 raz na turę; nie aktywuje się, jeżeli jakiś miecz ma [Bezsilne Łzy])
- **Dzielony Smutek** — przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Ochrona] i 500 Tarczy
w następnej turze przyzywa Miecz Zapomnianego Rycerza
- **Wysłużony Rycerz** — za każdym razem, gdy miecz wbije się w tę jednostkę, zyskuje 1 [Pokruszona Duma], a zyskiwane co turę [Ochrona] maleje o 3, a zyskiwane co turę HP Tarczy maleje o 100
przy 3 [Pokruszona Duma] jednostka przestaje zyskiwać [Ochrona] i Tarczę co turę, a zamiast tego zostaje Przełamana w następnej turze i zyskuje [Zwietczały Rycerz]
- **Pusta Duma** — na koniec tury po pierwszym Przełamaniu, jeżeli jakiś Grzesznik ma 5+ [Zimne, Czarne Łzy], używa w następnej turze Umiejętności obszarowej
na koniec tury po pierwszym Przełamaniu, jeżeli wszyscy Grzesznicy mają [Zimne, Czarne Łzy], zyskuje w następnej turze [Błogosławieństwo Rozpaczy]
- **Ostatnia Sprawiedliwość** — gdy ta jednostka zostanie trafiona ARCANA SLAVE mając [Zwietczały Rycerz]: nie traci HP poniżej 5%, a na koniec tury unicestwia się

#### Miecz Zapomnianego Rycerza

*Wystąpienia: ×3 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 42 (+1,45 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                              |
| HP         | 42 (+1,45 za poziom)                                                                                                                                           |
| Szybkość   | 1–3                                                                                                                                                            |
| Odporności | Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          3 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

### Etap 5-69

- **Fala 1:** Rycerz Rozpaczy ×1 (poz. 55); Miecz Łamiący Serce ×1 (poz. 55) (wsparcie); Miecz Rozdzierający Serce ×1 (poz. 55) (wsparcie); Miecz Przeszywający Serce ×1 (poz. 55) (wsparcie)

#### Rycerz Rozpaczy

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 4 · maks. 4    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                     |
| ----------------- | ------------------------------------------- |
| Poziom            | —                                           |
| HP                | 783 (+27 za poziom)                         |
| Szybkość          | 2–4                                         |
| Progi przełamania | 90% / 10%                                   |
| Odporności        | Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Rycerza Rozpaczy

##### Umiejętność: Kaskada Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Ostre Łzy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      3 |    1 |

##### Umiejętność: Płynące Łzy Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +3 |      5 |    1 |

##### Umiejętność: Dzielony Smutek, Stępiały

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +11 |      1 |    1 |

##### Umiejętność: Gwałtowna Kaskada Pustej Rozpaczy

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arkan: Łza i Przebicie

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **Rycerz Rozpaczy** — otrzymuje -50% obrażeń z [Podpalenie], [Krwawienie], [Wstrząs], [Rozdarcie] i [Zatonięcie] (zaokrąglone w dół)
jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu (nie zużywa też Licznika)
- **Rzeka Bezsilnych Łez** — na początku tury, jeżeli żaden z mieczy na polu nie ma [Bezsilne Łzy], nakłada [Bezsilne Łzy] na 1 losowy miecz (1 raz na turę; nie aktywuje się, jeżeli jakiś miecz ma [Bezsilne Łzy])
- **Dzielony Smutek** — przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Ochrona] i 500 Tarczy
w następnej turze przyzywa Miecz Łamiący Serce, Miecz Rozdzierający Serce i Miecz Przeszywający Serce
- **Wysłużony Rycerz** — za każdym razem, gdy miecz wbije się w tę jednostkę, zyskuje 1 [Pokruszona Duma], a zyskiwane co turę [Ochrona] maleje o 3, a zyskiwane co turę HP Tarczy maleje o 100
przy 3 [Pokruszona Duma] jednostka przestaje zyskiwać [Ochrona] i Tarczę co turę, a zamiast tego zostaje Przełamana w następnej turze i zyskuje [Zwietczały Rycerz]
- **Pusta Duma** — na koniec tury po pierwszym Przełamaniu, jeżeli jakiś Grzesznik ma 5+ [Zimne, Czarne Łzy], używa w następnej turze Umiejętności obszarowej
na koniec tury po pierwszym Przełamaniu, jeżeli wszyscy Grzesznicy mają [Zimne, Czarne Łzy], zyskuje w następnej turze [Błogosławieństwo Rozpaczy]
- **Ostatnia Sprawiedliwość** — gdy ta jednostka zostanie trafiona ARCANA SLAVE mając [Zwietczały Rycerz] i mniej niż 600 HP: nie traci HP poniżej 5%, a na koniec tury unicestwia się

#### Miecz Łamiący Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×0,1; Kłucie ×0,1; Obuch ×2; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Obuch |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

#### Miecz Rozdzierający Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×2; Kłucie ×0,1; Obuch ×0,1; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum

#### Miecz Przeszywający Serce

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Wróg zwykły

**Części (anatomia):**

##### Korpus

| Parametr   | Wartość                                                                                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                                                  |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                                               |
| Szybkość   | 1–3                                                                                                                                                                                                |
| Odporności | Cięcie ×0,1; Kłucie ×2; Obuch ×0,1; Gniew ×0,8; Żądza ×0,8; Lenistwo ×0,8; Obżar. ×0,8; Przygnębienie ×1,1; Pycha ×1,5 (Słaba); Zazdrość ×1,5 (Słaba); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Część Miecza Rycerza Rozpaczy

##### Umiejętność: Wyblakła Wiara

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Zwietrzała Duma

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Nieskończona Rozpacz

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |         +5 |      2 |    1 |

##### Umiejętność: Miecz Hartowany Łzami

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          5 |        +10 |      1 |    1 |

##### Umiejętność: Klinga Przesiąknięta Żałobą

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Kłucie |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Miecz Przebijający Rozpacz** — jeżeli miecz z [Bezsilne Łzy] osiągnie 0 HP, wbija się w Rycerza Rozpaczy, po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz
- **Miecz Zapomnianego Rycerza** — jeżeli trafi zniszczonym [Moneta Niezniszczalna], nie aktywuje efektu [Zatonięcie] celu
- **Ostrze Wskazuje Wszystkich, Których Nie Zdołano Ochronić** — jeżeli jest wróg z [Inkantacja - Arcana Slave], priorytet: ta jednostka
- **Wytchnienie** — HP tej jednostki nie spada poniżej 1, gdy nie ma [Bezsilne Łzy]
na koniec tury, jeżeli HP tej jednostki spadnie do 1, gdy nie ma [Bezsilne Łzy], przywraca HP do maksimum
