# Limbus Company — Zestaw wspólny (`enemy.json`) — jednostki bez przypisanego etapu

Chronologicznie: każde spotkanie (etap, walka lochu, walka po wydarzeniu) — fale przeciwników, a pod nimi pełne karty (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z częściami i punktami wyboru) tylko tych jednostek, które w tej części pojawiają się po raz pierwszy; przy kolejnych spotkaniach — odsyłacz. „poz.” = poziom jednostki; „(wsparcie)” = jednostka towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData. Karty podają też „Cechy” jednostki (tagi jak w grze: przynależność, frakcja, typ) oraz pod kartą Anomalii jej Dziennik obserwacji (fabularne wpisy odblokowywane po kolejnych walkach, z poszlaką). Etapy-lochy: wszystkie walki z mapy lochu (zwykłe, trudne, z Anomaliami, bossowie) wg pięter i sektorów. Walki z Anomaliami spoza map lochów → sekcja „Spotkania z Anomalią”.

## Pula: zestaw wspólny (`enemy.json`)

#### Drżący ochroniarz punktu kontrolnego K Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                                          |
| ----------------- | -------------------------------------------------------------------------------- |
| Cechy             | K Corp.                                                                          |
| Poziom            | 3                                                                                |
| HP                | 34 (+1,17 za poziom)                                                             |
| Szybkość          | 2–5                                                                              |
| Sloty akcji       | start: 1/2/2 · maks. 2                                                           |
| Progi przełamania | 40% / 20%                                                                        |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45                                   |
| Typ paniki        | Struchlenie                                                                      |
| Odporności        | Przebicie ×0,75; Uderzenie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Pacyfikacja (×3)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          5 |         +8 |      1 |    1 |

##### Umiejętność: Szturm

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          3 |         +2 |      3 |    1 |

##### Umiejętność: Aktywacja pocisków HP

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |         10 |        +10 |      1 |    1 |

##### Umiejętność: Obezwładnienie celu

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          5 |         +2 |      3 |    1 |

**Pasywki:**

- **Pociski HP** — Na początku tury odzyskuje 15 pkt HP
Przy HP poniżej 50% odzyskuje dodatkowo 15 pkt HP
- **Urządzenie grozy** — Gdy sojusznik atakuje sojusznika, zadaje 3 pkt obrażeń Poczytalności

#### Pracownik ekscyzji 3. klasy K Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                                                                                                                |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Cechy             | K Corp.                                                                                                                                                |
| Poziom            | 3                                                                                                                                                      |
| HP                | 150 (+5,17 za poziom)                                                                                                                                  |
| Szybkość          | 2–5                                                                                                                                                    |
| Sloty akcji       | start: 3/3/3 · maks. 3                                                                                                                                 |
| Progi przełamania | 40% / 20%                                                                                                                                              |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45                                                                                                         |
| Typ paniki        | Struchlenie                                                                                                                                            |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Gniew ×2 (Podatność); Lenistwo ×1,5 (Słaby punkt); Pycha ×2 (Podatność); Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wróg

##### Umiejętność: Wykryto OPZ (×3)

| Poz. | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Uderzenie |          5 |         +6 |      1 |    1 |

##### Umiejętność: Obezwładnienie

| Poz. | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Uderzenie |          4 |         +3 |      2 |    1 |

##### Umiejętność: Blokada OPZ

| Poz. | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Uderzenie |          3 |         +3 |      4 |    1 |

**Pasywki:**

- **Przeciążony pocisk HP** — Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 2.
- **Wstrzyknięcie ampułki HP** — Jeśli na początku tury brakuje HP, odzyskuje 25% maks. HP (maks. 3 razy; w stanie przełamania wychodzi z niego)

#### Podły weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 38 (+1,31 za poziom)                           |
| Szybkość          | 1–2                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 40%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamaszysty cios (×3)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          2 |         +2 |      2 |    1 |

**Pasywki:**

- **Ranne wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 1 pkt HP

#### Pyskaty weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 25 (+0,86 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Pchnięcie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          2 |         +6 |      1 |    1 |

##### Umiejętność: Szybkie dźgnięcia

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          2 |         +1 |      3 |    1 |

**Pasywki:**

- **Ranne wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 1 pkt HP

#### Ostry weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 30 (+1,03 za poziom)                           |
| Szybkość          | 2–6                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 50%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamach (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          3 |         +2 |      2 |    1 |

##### Umiejętność: Rozpłatanie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          3 |         +8 |      1 |    1 |

**Pasywki:**

- **Ranne wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 1 pkt HP

#### Zahartowany weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 40 (+1,38 za poziom)                           |
| Szybkość          | 1–2                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 40%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamaszysty cios (×3)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          2 |         +3 |      2 |    1 |

##### Umiejętność: Obrona

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          5 |         +2 |      1 |    1 |

**Pasywki:**

- **Wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 2 pkt HP

#### Posępny weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 27 (+0,93 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Pchnięcie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          2 |         +7 |      1 |    1 |

##### Umiejętność: Szybkie dźgnięcia

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          2 |         +2 |      3 |    1 |

**Pasywki:**

- **Wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 2 pkt HP

#### Zgorzkniały weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 32 (+1,1 za poziom)                            |
| Szybkość          | 2–6                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 50%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamach (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          3 |         +2 |      2 |    1 |

##### Umiejętność: Rozpłatanie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          3 |         +9 |      1 |    1 |

**Pasywki:**

- **Wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 2 pkt HP

#### Wspominany zbłąkany weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | G Corp.                                        |
| Poziom            | 1                                              |
| HP                | 50 (+1,72 za poziom)                           |
| Szybkość          | 1–2                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 40%                                            |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamaszysty cios (×3)

| Poz. | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Cięcie |          2 |         +4 |      2 |    1 |

##### Umiejętność: Seria bloków

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          5 |         +3 |      1 |    1 |

**Pasywki:**

- **Skorodowane wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 4 pkt HP

#### Wspominany zrozpaczony weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | G Corp.                                        |
| Poziom            | 5                                              |
| HP                | 33 (+1,14 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60%                                            |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Pchnięcie (×3)

| Poz. | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Przebicie |          2 |         +9 |      1 |    1 |

##### Umiejętność: Szybkie dźgnięcia

| Poz. | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Przebicie |          2 |         +1 |      4 |    1 |

**Pasywki:**

- **Skorodowane wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 4 pkt HP

#### Wspominany skorodowany weteran

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | G Corp.                                        |
| Poziom            | 1                                              |
| HP                | 40 (+1,38 za poziom)                           |
| Szybkość          | 2–6                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 50%                                            |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zamach (×2)

| Poz. | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Cięcie |          3 |         +3 |      2 |    1 |

##### Umiejętność: Rozpłatanie

| Poz. | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | --------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Obżarstwo | Cięcie |          3 |        +10 |      1 |    1 |

**Pasywki:**

- **Skorodowane wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 4 pkt HP

#### Dyrektor z dawnego G Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 68 (+2,34 za poziom)                           |
| Szybkość          | 4–6                                            |
| Sloty akcji       | start: 1/2/2 · maks. 3                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrogi boss

##### Umiejętność: Zawodzenie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          3 |         +1 |      2 |    1 |

##### Umiejętność: Rozkaz obrony

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          3 |         +6 |      1 |    1 |

##### Umiejętność: Rozkaz natarcia

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          4 |         +8 |      1 |    1 |

##### Umiejętność: Twardość (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          6 |         +2 |      1 |    1 |

**Pasywki:**

- **Wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 2 pkt HP

#### Wspominany gnijący dyrektor z dawnego G Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | G Corp.                                        |
| Poziom            | 1                                              |
| HP                | 84 (+2,9 za poziom)                            |
| Szybkość          | 4–6                                            |
| Sloty akcji       | start: 1/2/2 · maks. 3                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Cięcie ×2; Przebicie ×0,75; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrogi boss

##### Umiejętność: Zawodzenie (×3)

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          3 |         +1 |      2 |    1 |

##### Umiejętność: Rozkaz natarcia (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          2 |         +8 |      1 |    1 |

##### Umiejętność: Fala mentalna

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          4 |        +10 |      1 |    2 |

##### Umiejętność: Rozkaz obrony

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          3 |         +6 |      1 |    1 |

##### Umiejętność: Twardość (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          6 |         +3 |      1 |    1 |

**Pasywki:**

- **Skorodowane wzmocnione ciało** — Przy HP poniżej 50% na początku tury odzyskuje 4 pkt HP

#### Wyprężony ochroniarz kasyna

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 47 (+1,62 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Wykryto intruza! (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +3 |      2 |    1 |

##### Umiejętność: Ani drgnij! (×2)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          3 |         +7 |      1 |    1 |

##### Umiejętność: Zaboli!

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          2 |         +2 |      3 |    1 |

#### Pewny siebie ochroniarz kasyna

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 47 (+1,62 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Wykryto intruza! (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +3 |      2 |    1 |

##### Umiejętność: Stój, gdzie stoisz! (×2)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          3 |         +2 |      2 |    1 |

##### Umiejętność: Zaboli!

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          2 |         +2 |      3 |    1 |

#### Opanowany ochroniarz kasyna

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 47 (+1,62 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Wykryto intruza! (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +3 |      2 |    1 |

##### Umiejętność: Zaboli! (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          2 |         +2 |      3 |    1 |

#### Wesoły mariachi

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Syndykaty, Zaułki, Los Mariachis               |
| Poziom            | 5                                              |
| HP                | 47 (+1,62 za poziom)                           |
| Szybkość          | 2–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 70% / 40%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zatańczmy~ (×2)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Przebicie |          2 |         +1 |      3 |    1 |

##### Umiejętność: Taniec pokoju (×2)

| Poz. | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Zazdrość | Cięcie |          3 |         +2 |      2 |    1 |

##### Umiejętność: ¡Olé! (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: unik |          2 |         +6 |      1 |    1 |

##### Umiejętność: Pojedynek taneczny

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          2 |         +2 |      3 |    1 |

#### Żwawy mariachi

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Syndykaty, Zaułki, Los Mariachis               |
| Poziom            | 5                                              |
| HP                | 47 (+1,62 za poziom)                           |
| Szybkość          | 2–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 70% / 40%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zatańczmy~ (×2)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Przebicie |          2 |         +1 |      3 |    1 |

##### Umiejętność: Taniec namiętności (×2)

| Poz. | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Zazdrość | Cięcie |          3 |         +2 |      2 |    1 |

##### Umiejętność: Pojedynek taneczny (×2)

| Poz. | Grzech        | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Cięcie |          2 |         +2 |      3 |    1 |

##### Umiejętność: Wesołe dźgnięcia

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Przebicie |          2 |         +1 |      4 |    1 |

#### Groźny członek Tieqiu

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Syndykaty, Zaułki, Ekipa Tieqiu                |
| Poziom            | 1                                              |
| HP                | 55 (+1,9 za poziom)                            |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Krwawe powitanie (×2)

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Przebicie |          9 |         −4 |      1 |    1 |

##### Umiejętność: Rozedrę cię, ino patrz (×3)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          2 |         +3 |      2 |    1 |

##### Umiejętność: Czego się gapisz, ha? (×2)

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      1 |    1 |

##### Umiejętność: Ej!

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |         13 |        −10 |      1 |    1 |

#### Rozgrzewający się członek Tieqiu

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Syndykaty, Zaułki, Ekipa Tieqiu                |
| Poziom            | 5                                              |
| HP                | 55 (+1,9 za poziom)                            |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Grad wyzwisk (×2)

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Przebicie |          5 |         −1 |      2 |    1 |

##### Umiejętność: Łeb ci rozwalę, ino patrz (×3)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Cięcie |          3 |         +7 |      1 |    1 |

##### Umiejętność: Czego się gapisz, ha? (×2)

| Poz. | Grzech        | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | obrona: kontra |          4 |         +4 |      1 |    1 |

##### Umiejętność: Ej!

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |         13 |        −10 |      1 |    1 |

#### Szef ochrony kasyna

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 78 (+2,69 za poziom)                           |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Namierzono intruza (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +1 |      3 |    1 |

##### Umiejętność: Nie ma mowy (×2)

| Poz. | Grzech   | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | obrona: kontra |          3 |         +7 |      1 |    1 |

##### Umiejętność: Ostrożne powstrzymanie

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          3 |         +4 |      2 |    1 |

##### Umiejętność: Bezwzględne obezwładnienie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          3 |         +2 |      3 |    1 |

#### Aida

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Syndykaty, Zaułki, Los Mariachis               |
| Poziom            | 1                                              |
| HP                | 184 (+6,35 za poziom)                          |
| Szybkość          | 3–6                                            |
| Sloty akcji       | start: 1/2/3 · maks. 5                         |
| Progi przełamania | 70% / 40%                                      |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×2; Uderzenie ×0,75    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrogi boss

##### Umiejętność: Porywający taniec namiętności (×2)

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Lenistwo | Uderzenie |          2 |         +1 |      4 |    1 |

##### Umiejętność: Tylko na tyle cię stać? (×2)

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          4 |         +8 |      1 |    1 |

##### Umiejętność: ¡Excelente! (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: unik |          2 |         +8 |      1 |    1 |

##### Umiejętność: Ostro!

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Zazdrość | Uderzenie |          3 |         +3 |      2 |    1 |

##### Umiejętność: Zwinnie~

| Poz. | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | -------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Zazdrość | Uderzenie |          4 |         +2 |      2 |    1 |

##### Umiejętność: Pañata Party~!

| Poz. | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------------- | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Przygnębienie | Uderzenie |          3 |         +2 |      4 |    1 |

**Pasywki:**

- **Czas na imprezę** — Co turę wszyscy sojusznicy (z sobą) odzyskują 10 pkt Poczytalności
Przy Poczytalności 20+ na początku tury zyskuje Wzrost Mocy Ataku i Wzrost Mocy Obrony 1
- **Koniec imprezy** — Po śmierci tej postaci Poczytalność wszystkich sojuszników -45

#### Usłużny Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 44 (+1,52 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Wbicie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          2 |         +3 |      3 |    1 |

##### Umiejętność: Przybijanie gwoździem (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          4 |         +3 |      2 |    1 |

##### Umiejętność: Sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          8 |         −3 |      2 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.

#### Posłuszny Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 44 (+1,52 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Stukanie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          4 |         +2 |      2 |    1 |

##### Umiejętność: Młotkowanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          4 |         +8 |      1 |    1 |

##### Umiejętność: Sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          8 |         −3 |      2 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.

#### Oddany Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 44 (+1,52 za poziom)                           |
| Szybkość          | 3–5                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Przytłoczenie                                  |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Przybijanie gwoździem (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          4 |         +3 |      2 |    1 |

##### Umiejętność: Młotkowanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          4 |         +8 |      1 |    1 |

##### Umiejętność: Sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          8 |         −3 |      2 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.

#### Inkwizytor-oprawca N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 53 (+1,83 za poziom)                           |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. —                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Brutalne przybijanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +3 |      3 |    1 |

##### Umiejętność: Jak śmiesz! (×2)

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | obrona: kontra |          3 |         +8 |      1 |    1 |

##### Umiejętność: Napastliwe kazanie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          4 |         +3 |      2 |    1 |

##### Umiejętność: Brutalny sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          6 |         −1 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Inkwizytor N Corp. biegły w przesłuchaniach

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 53 (+1,83 za poziom)                           |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Zawzięte młotkowanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +5 |      2 |    1 |

##### Umiejętność: Jak śmiesz! (×2)

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | obrona: kontra |          3 |         +8 |      1 |    1 |

##### Umiejętność: Przytłaczające kazanie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          5 |         +9 |      1 |    1 |

##### Umiejętność: Brutalny sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          6 |         −1 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Inkwizytor-sadysta N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 53 (+1,83 za poziom)                           |
| Szybkość          | 1–4                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Brutalne przybijanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +3 |      3 |    1 |

##### Umiejętność: Zawzięte młotkowanie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +5 |      2 |    1 |

##### Umiejętność: Przytłaczające kazanie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          5 |         +9 |      1 |    1 |

##### Umiejętność: Brutalny sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          6 |         −1 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Opętany obsesją Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 77 (+2,66 za poziom)                           |
| Szybkość          | 2–3                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Przebijający gwóźdź (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +8 |      1 |    1 |

##### Umiejętność: Twarda wiara (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          6 |         +4 |      1 |    1 |

##### Umiejętność: Zbiórka

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Ciężki sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          7 |         −2 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Rozradowany Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 6                                              |
| HP                | 77 (+2,66 za poziom)                           |
| Szybkość          | 2–3                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Młot władzy (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Twarda wiara (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |          6 |         +4 |      1 |    1 |

##### Umiejętność: Jedność

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Uderzenie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Ciężki sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          7 |         −2 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Nieustraszony Inkwizytor N Corp.

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 77 (+2,66 za poziom)                           |
| Szybkość          | 2–3                                            |
| Sloty akcji       | start: 1/2/2 · maks. 2                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -25 · Panika przy SP -45 |
| Typ paniki        | Struchlenie                                    |
| Odporności        | Cięcie ×0,75; Przebicie ×0,75; Uderzenie ×2    |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Na początku tury zyskuje: Spadek Mocy Ataku 4

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Przebijający gwóźdź (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +8 |      1 |    1 |

##### Umiejętność: Młot władzy (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Zbiórka

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Ciężki sąd nad herezją

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          7 |         −2 |      3 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.

#### Guido Wytrwały

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | N Corp., Fanatyk N Corp.                       |
| Poziom            | 1                                              |
| HP                | 193 (+6,66 za poziom)                          |
| Szybkość          | 2–5                                            |
| Sloty akcji       | start: 2/3/3 · maks. 5                         |
| Progi przełamania | 60% / 30%                                      |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45 |
| Typ paniki        | Rozżalenie                                     |
| Odporności        | Przebicie ×0,5; Uderzenie ×2                   |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Wzrost Obrażeń 1, Podatność 2
**Efekt Paniki:** Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 5

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Wbicie kołka (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          5 |         +1 |      3 |    1 |

##### Umiejętność: Wbicie (×2)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          4 |         +5 |      2 |    1 |

##### Umiejętność: Niezłomna wiara (×2)

| Poz. | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------- | ------------ | ---------: | ---------: | -----: | ---: |
|    1 | Neutral | obrona: blok |         12 |         +4 |      1 |    1 |

##### Umiejętność: Głupota…!

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | obrona: kontra |          8 |         −4 |      1 |    1 |

##### Umiejętność: Młoty moje…!

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Wypełnijcie wielkie dzieło…!

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Przebicie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Zostańcie… obmyci z grzechu!

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Uderzenie |          5 |         +5 |      2 |    1 |

##### Umiejętność: Zagłada heretyków

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Gniew  | Przebicie |         11 |         −4 |      2 |    1 |

**Pasywki:**

- **Szlachetna to ofiara** — Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
- **Radość egzekucji** — Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.
- **Młot Dzierżącego** — Póki żyje, sojusznicy na początku tury odzyskują 10 pkt Poczytalności
Po jej śmierci Poczytalność sojuszników -45
- **Będziesz kuć** — Gdy ma Fanatyzm: obrażenia +50%
- **Zawziętość** — Gdy HP spadnie poniżej 50%, na początku następnej tury usuwa z siebie negatywne efekty i co turę zyskuje: Fanatyzm 4, Wzrost Mocy Ataku 1, Wzrost Mocy Obrony 1.

#### Wygłodniały zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 80 (+0,19 za poziom)                           |
| Szybkość          | 1–3                                            |
| Progi przełamania | 25%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -20 |
| Typ paniki        | Ucieczka                                       |
| Odporności        | Cięcie ×2                                      |

**Efekt Niskiego Morale:** Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Słaby cios

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          2 |         +1 |      2 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 65 (+0,19 za poziom)                           |
| Szybkość          | 1–3                                            |
| Progi przełamania | 20%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -20 |
| Typ paniki        | Ucieczka                                       |
| Odporności        | Cięcie ×2                                      |

**Efekt Niskiego Morale:** Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          2 |         +1 |      2 |    1 |

#### Bystry zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 70 (+0,19 za poziom)                           |
| Szybkość          | 1–3                                            |
| Progi przełamania | 15%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -20 |
| Typ paniki        | Ucieczka                                       |
| Odporności        | Cięcie ×2                                      |

**Efekt Niskiego Morale:** Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Niezgrabne dźgnięcie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +1 |      1 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 66 (+0,19 za poziom)                           |
| Szybkość          | 1–3                                            |
| Progi przełamania | 10%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -20 |
| Typ paniki        | Ucieczka                                       |
| Odporności        | Cięcie ×2                                      |

**Efekt Niskiego Morale:** Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          2 |         −1 |      1 |    1 |

#### Bystry zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                        |
| ----------------- | ---------------------------------------------- |
| Cechy             | Zaułki                                         |
| Poziom            | 1                                              |
| HP                | 68 (+0,19 za poziom)                           |
| Szybkość          | 1–3                                            |
| Progi przełamania | 20%                                            |
| Poczytalność      | Niskie Morale przy SP -15 · Panika przy SP -20 |
| Typ paniki        | Ucieczka                                       |
| Odporności        | Cięcie ×2                                      |

**Efekt Niskiego Morale:** Nie działa. Po przyjęciu ciosu ginie po zakończeniu tej umiejętności

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Niezgrabne dźgnięcie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +1 |      1 |    1 |

#### Wygłodniały zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 39 (+0,19 za poziom)                                         |
| Szybkość          | 1–5                                                          |
| Progi przełamania | 50% / 30%                                                    |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -30               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Słaby cios

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          5 |         −3 |      1 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 33 (+0,19 za poziom)                                         |
| Szybkość          | 1–5                                                          |
| Progi przełamania | 40% / 25%                                                    |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -30               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          2 |         +1 |      2 |    1 |

#### Bystry zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 39 (+0,19 za poziom)                                         |
| Szybkość          | 1–5                                                          |
| Progi przełamania | 45% / 20%                                                    |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -30               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Niezgrabne dźgnięcie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          5 |         −2 |      1 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 39 (+0,19 za poziom)                                         |
| Szybkość          | 1–5                                                          |
| Progi przełamania | 50% / 30%                                                    |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -30               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          3 |         +1 |      1 |    1 |

#### Bystry zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 33 (+0,19 za poziom)                                         |
| Szybkość          | 1–5                                                          |
| Progi przełamania | 40% / 20%                                                    |
| Poczytalność      | Niskie Morale przy SP -20 · Panika przy SP -30               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Niezgrabne dźgnięcie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          4 |         +1 |      1 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 59 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 60% / 40%                                                    |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          3 |         −2 |      1 |    1 |

#### Wygłodniały zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 59 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 60% / 40%                                                    |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Słaby cios

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          3 |         +1 |      2 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 59 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 60% / 40%                                                    |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          2 |         +3 |      1 |    1 |

#### Wygłodniały zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 63 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 60% / 40%                                                    |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Słaby cios

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          3 |         +1 |      2 |    1 |

#### Herszt zbirów

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 79 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 80% / 60% / 40%                                              |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Okładanie (×3)

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          3 |         +1 |      2 |    1 |

##### Umiejętność: Ciężkie uderzenie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          5 |         +2 |      1 |    1 |

#### Zbir-rachmistrz

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 49 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 80% / 60% / 40%                                              |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Nieporadne cięcie

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Cięcie |          5 |         +1 |      2 |    1 |

#### Wygłodniały zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 43 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 80% / 60% / 40%                                              |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Słaby cios

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Uderzenie |          3 |         +1 |      2 |    1 |

#### Bystry zbir

*Wystąpienia: ×0 (poz. —).*

| Parametr          | Wartość                                                      |
| ----------------- | ------------------------------------------------------------ |
| Cechy             | Zaułki                                                       |
| Poziom            | 1                                                            |
| HP                | 49 (+0,19 za poziom)                                         |
| Szybkość          | 1–3                                                          |
| Progi przełamania | 80% / 60% / 40%                                              |
| Poczytalność      | Niskie Morale przy SP -30 · Panika przy SP -45               |
| Typ paniki        | Przytłoczenie                                                |
| Odporności        | Cięcie ×2; Szaleństwo ×2 (Podatność); Rozpacz ×2 (Podatność) |

**Efekt Niskiego Morale:** Na początku tury zyskuje: Spadek Mocy Ataku 2
**Efekt Paniki:** Nie działa przez 1 turę

*Opis:* Wrodzy szeregowcy

##### Umiejętność: Niezgrabne dźgnięcie

| Poz. | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | --------- | ---------: | ---------: | -----: | ---: |
|    1 | Pycha  | Przebicie |          3 |         +1 |      2 |    1 |
