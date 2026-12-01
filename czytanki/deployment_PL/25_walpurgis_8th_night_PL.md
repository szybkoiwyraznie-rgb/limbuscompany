# Limbus Company — 8. Noc Walpurgii — deploymenty misji

Dla każdego etapu: fale przeciwników, a pod nimi pełne karty (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z częściami). Dane celowo powtarzają się między etapami. „poz.” = poziom jednostki w etapie; „(wsparcie)” = jednostka towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData. Etapy-lochy: wszystkie walki z mapy lochu (zwykłe, trudne, z Anomaliami, bossowie) wg pięter i sektorów. Walki z Anomaliami spoza map lochów → sekcja „Spotkania z Anomalią”.

## Część: Część `wp8`

### Etap 5-70

- **Fala 1:** BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie)

#### BongBong [Pomarańczowy]

*Wystąpienia: ×8 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 1

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×9 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 2

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×6 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 3

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BunBun [Wyciskarka Soku - Pomarańczowa]

*Wystąpienia: ×2 (poz. 60) · też jako wsparcie.*

| Parametr    | Wartość                |
| ----------- | ---------------------- |
| Poziom      | 60                     |
| HP          | 409 (+28,18 za poziom) |
| Sloty akcji | start: 2 · maks. 2     |
| Odporności  | wszystkie ×1 (Zwykła)  |

*Opis:* Próba Zmierzchu

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                                    |
| HP                | 438 (+30,2 za poziom)                                                                                                                                                                |
| Szybkość          | 1–3                                                                                                                                                                                  |
| Progi przełamania | 70% / 40% / 0%                                                                                                                                                                       |
| Odporności        | Cięcie ×0,75; Kłucie ×1,25; Obuch ×0,5; Gniew ×2 (Zabójcza); Obżar. ×0,5 (Nieskut.); Przygnębienie ×2 (Zabójcza); Pycha ×0,5 (Nieskut.); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BunBun [Wyciskarka Soku - Pomarańczowa]

##### Umiejętność: Chrupanie z Połykaniem

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +7 |      1 |    1 |

##### Umiejętność: Napełnianie Średniego Pomarańczowego Bąbla

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +4 |      2 |    1 |

##### Umiejętność: Bardziej Gęste i Więcej

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      3 |    1 |

##### Umiejętność: Pożywienie na Rozród BongBong

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      4 |    1 |

**Pasywki:**

- **Krucha Pomarańczowa Bańka** — przy otrzymaniu trafienia atakiem bez kontr, otrzymuje +100% obrażeń
podczas Starcia z **Umiejętnościami zużywającymi amunicję** Moc Starcia -3, a wszystkie monety jej Umiejętności ataku zmieniają się w zwykłe monety.
- **Wędrująca Próba** — na początku walki zyskuje 3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Wędrówka Stada" nie aktywują się, a jednostka zyskuje 3 [Przygotowanie do Wędrówki Stada] w następnej turze
- **Trwająca Próba** — gdy po wycofaniu tej jednostki upłyną 4 tury, „ta jednostka" i wszystkie „BongBongi przywołane przez tę jednostkę" wracają na pole bitwy w liczbie dostępnych slotów. Następnie zyskuje 3 [Przygotowanie do Wędrówki Stada]

jeżeli przy próbie powrotu wszystkie sloty bojowe są zajęte, wycofuje 1 losową jednostkę BongBong i wraca na pole bitwy.
- **Produkcja Żywności** — przy pokonaniu wroga przywołuje 1 BongBong
na koniec tury, przy 0 [Przygotowanie do Wędrówki Stada], przywołuje w następnej turze maksymalną liczbę BongBongów

### Etap 5-71

- **Fala 1:** BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 45); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie)

#### BongBong [Pomarańczowy]

*Wystąpienia: ×8 (poz. 45, 48, 54, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 1

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×9 (poz. 45, 48, 51, 54, 57, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 2

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×6 (poz. 45, 51, 57, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 3

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BunBun [Wyciskarka Soku - Pomarańczowa]

*Wystąpienia: ×2 (poz. 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 438 (+30,2 za poziom) |
| Sloty akcji | start: 2 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Zmierzchu

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                                             |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom            | —                                                                                                                                                                                   |
| HP                | 438 (+30,2 za poziom)                                                                                                                                                               |
| Szybkość          | 1–3                                                                                                                                                                                 |
| Progi przełamania | 70% / 40% / 0%                                                                                                                                                                      |
| Odporności        | Cięcie ×0,75; Kłucie ×1,5; Obuch ×0,5; Gniew ×2 (Zabójcza); Obżar. ×0,75 (Odporna); Przygnębienie ×2 (Zabójcza); Pycha ×0,75 (Odporna); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BunBun [Wyciskarka Soku - Pomarańczowa]

##### Umiejętność: Chrupanie z Połykaniem

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +7 |      1 |    1 |

##### Umiejętność: Napełnianie Średniego Pomarańczowego Bąbla

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +4 |      2 |    1 |

##### Umiejętność: Bardziej Gęste i Więcej

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      3 |    1 |

##### Umiejętność: Pożywienie na Rozród BongBong

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      4 |    1 |

**Pasywki:**

- **Wędrująca Próba** — na początku walki zyskuje 3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Wędrówka Stada" nie aktywują się, a jednostka zyskuje 3 [Przygotowanie do Wędrówki Stada] w następnej turze
- **Trwająca Próba** — gdy po wycofaniu tej jednostki upłyną 4 tury, „ta jednostka" i wszystkie „BongBongi przywołane przez tę jednostkę" wracają na pole bitwy w liczbie dostępnych slotów. Następnie zyskuje 3 [Przygotowanie do Wędrówki Stada]

jeżeli przy próbie powrotu wszystkie sloty bojowe są zajęte, wycofuje 1 losową jednostkę BongBong i wraca na pole bitwy.
- **Krucha Pomarańczowa Bańka** — przy otrzymaniu trafienia atakiem bez kontr, otrzymuje +100% obrażeń
podczas Starcia z **Umiejętnościami zużywającymi amunicję** Moc Starcia -3, a wszystkie monety jej Umiejętności ataku zmieniają się w zwykłe monety.
- **Produkcja Żywności** — przy pokonaniu wroga przywołuje 1 BongBong
na koniec tury, przy 0 [Przygotowanie do Wędrówki Stada], przywołuje w następnej turze maksymalną liczbę BongBongów

### Etap 5-72

- **Fala 1:** BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 45) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie)

#### BongBong [Pomarańczowy]

*Wystąpienia: ×8 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 1

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×9 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 2

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×6 (poz. 45, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,01 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 3

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,15 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BunBun [Wyciskarka Soku - Pomarańczowa]

*Wystąpienia: ×2 (poz. 60) · też jako wsparcie.*

| Parametr    | Wartość                |
| ----------- | ---------------------- |
| Poziom      | 60                     |
| HP          | 409 (+28,18 za poziom) |
| Sloty akcji | start: 2 · maks. 2     |
| Odporności  | wszystkie ×1 (Zwykła)  |

*Opis:* Próba Zmierzchu

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                                                    |
| HP                | 438 (+30,2 za poziom)                                                                                                                                                                |
| Szybkość          | 1–3                                                                                                                                                                                  |
| Progi przełamania | 70% / 40% / 0%                                                                                                                                                                       |
| Odporności        | Cięcie ×0,75; Kłucie ×1,25; Obuch ×0,5; Gniew ×2 (Zabójcza); Obżar. ×0,5 (Nieskut.); Przygnębienie ×2 (Zabójcza); Pycha ×0,5 (Nieskut.); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BunBun [Wyciskarka Soku - Pomarańczowa]

##### Umiejętność: Chrupanie z Połykaniem

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +7 |      1 |    1 |

##### Umiejętność: Napełnianie Średniego Pomarańczowego Bąbla

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +4 |      2 |    1 |

##### Umiejętność: Bardziej Gęste i Więcej

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      3 |    1 |

##### Umiejętność: Pożywienie na Rozród BongBong

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      4 |    1 |

**Pasywki:**

- **Krucha Pomarańczowa Bańka** — przy otrzymaniu trafienia atakiem bez kontr, otrzymuje +100% obrażeń
podczas Starcia z **Umiejętnościami zużywającymi amunicję** Moc Starcia -3, a wszystkie monety jej Umiejętności ataku zmieniają się w zwykłe monety.
- **Wędrująca Próba** — na początku walki zyskuje 3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Wędrówka Stada" nie aktywują się, a jednostka zyskuje 3 [Przygotowanie do Wędrówki Stada] w następnej turze
- **Trwająca Próba** — gdy po wycofaniu tej jednostki upłyną 4 tury, „ta jednostka" i wszystkie „BongBongi przywołane przez tę jednostkę" wracają na pole bitwy w liczbie dostępnych slotów. Następnie zyskuje 3 [Przygotowanie do Wędrówki Stada]

jeżeli przy próbie powrotu wszystkie sloty bojowe są zajęte, wycofuje 1 losową jednostkę BongBong i wraca na pole bitwy.
- **Produkcja Żywności** — przy pokonaniu wroga przywołuje 1 BongBong
na koniec tury, przy 0 [Przygotowanie do Wędrówki Stada], przywołuje w następnej turze maksymalną liczbę BongBongów

### Etap 5-73

- **Fala 1:** BongBong [Pomarańczowy] ×2 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 45); BongBong [Pomarańczowy] ×1 (poz. 45); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BunBun [Wyciskarka Soku - Pomarańczowa] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 48) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 51) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 54) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 57) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie); BongBong [Pomarańczowy] ×1 (poz. 60) (wsparcie)

#### BongBong [Pomarańczowy]

*Wystąpienia: ×8 (poz. 45, 48, 54, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 1

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×9 (poz. 45, 48, 51, 54, 57, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 2

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BongBong [Pomarańczowy]

*Wystąpienia: ×6 (poz. 45, 51, 57, 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 42 (+1,43 za poziom)  |
| Sloty akcji | start: 1 · maks. 1    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Świtu - Przygotowanie Roju do Ruchu 3

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Poziom            | —                                                                                                                                                            |
| HP                | 42 (+1,86 za poziom)                                                                                                                                         |
| Szybkość          | 2–4                                                                                                                                                          |
| Progi przełamania | 60% / 20%                                                                                                                                                    |
| Odporności        | Kłucie ×1,5; Obuch ×0,75; Gniew ×2 (Zabójcza); Żądza ×1,2; Obżar. ×0,8; Przygnębienie ×2 (Zabójcza); Pycha ×0,8; Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BongBong [Pomarańczowy]

##### Umiejętność: Natarcie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +6 |      1 |    1 |

##### Umiejętność: Gryzące Pożeranie (×2)

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +4 |      2 |    1 |

##### Umiejętność: Uzupełnienie Pomarańczowych Bąbli

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          4 |         +3 |      3 |    1 |

##### Umiejętność: Nutka Bąbelkowego Smaku

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          5 |         +3 |      3 |    1 |

**Pasywki:**

- **Wędrująca Próba** — przy pojawieniu się zyskuje 1~3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się
- **Skrojone pod Podniebienie** — przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Spętanie] w następnej turze (1 raz na Umiejętność)
- **Sekret Smaku** — nakłada 1 [Pomarańczowy BongBong] na cel, który pokonał tę jednostkę

#### BunBun [Wyciskarka Soku - Pomarańczowa]

*Wystąpienia: ×2 (poz. 60) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | 60                    |
| HP          | 438 (+30,2 za poziom) |
| Sloty akcji | start: 2 · maks. 2    |
| Odporności  | wszystkie ×1 (Zwykła) |

*Opis:* Próba Zmierzchu

**Części (anatomia):**

##### Korpus

| Parametr          | Wartość                                                                                                                                                                             |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom            | —                                                                                                                                                                                   |
| HP                | 438 (+30,2 za poziom)                                                                                                                                                               |
| Szybkość          | 1–3                                                                                                                                                                                 |
| Progi przełamania | 70% / 40% / 0%                                                                                                                                                                      |
| Odporności        | Cięcie ×0,75; Kłucie ×1,5; Obuch ×0,5; Gniew ×2 (Zabójcza); Obżar. ×0,75 (Odporna); Przygnębienie ×2 (Zabójcza); Pycha ×0,75 (Odporna); Szaleń. ×2 (Zabójcza); Trwoga ×2 (Zabójcza) |

*Opis:* Korpus BunBun [Wyciskarka Soku - Pomarańczowa]

##### Umiejętność: Chrupanie z Połykaniem

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +7 |      1 |    1 |

##### Umiejętność: Napełnianie Średniego Pomarańczowego Bąbla

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +4 |      2 |    1 |

##### Umiejętność: Bardziej Gęste i Więcej

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      3 |    1 |

##### Umiejętność: Pożywienie na Rozród BongBong

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Żądza  | Kłucie |          7 |         +3 |      4 |    1 |

**Pasywki:**

- **Wędrująca Próba** — na początku walki zyskuje 3 [Przygotowanie do Wędrówki Stada]
na początku tury, przy 0 [Przygotowanie do Wędrówki Stada], używa Umiejętności „Wędrówka Stada"
(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)

jeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Wędrówka Stada" nie aktywują się, a jednostka zyskuje 3 [Przygotowanie do Wędrówki Stada] w następnej turze
- **Trwająca Próba** — gdy po wycofaniu tej jednostki upłyną 4 tury, „ta jednostka" i wszystkie „BongBongi przywołane przez tę jednostkę" wracają na pole bitwy w liczbie dostępnych slotów. Następnie zyskuje 3 [Przygotowanie do Wędrówki Stada]

jeżeli przy próbie powrotu wszystkie sloty bojowe są zajęte, wycofuje 1 losową jednostkę BongBong i wraca na pole bitwy.
- **Krucha Pomarańczowa Bańka** — przy otrzymaniu trafienia atakiem bez kontr, otrzymuje +100% obrażeń
podczas Starcia z **Umiejętnościami zużywającymi amunicję** Moc Starcia -3, a wszystkie monety jej Umiejętności ataku zmieniają się w zwykłe monety.
- **Produkcja Żywności** — przy pokonaniu wroga przywołuje 1 BongBong
na koniec tury, przy 0 [Przygotowanie do Wędrówki Stada], przywołuje w następnej turze maksymalną liczbę BongBongów
