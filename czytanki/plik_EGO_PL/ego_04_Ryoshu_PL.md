# Limbus Company — Ryōshū: E.G.O

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez bonusów Klas Mirroringu).
- **Przebudzenie** = zwykłe użycie karty E.G.O, **Erozja** = forma po przekroczeniu progu SP (jeżeli karta ją ma).
- **Przeciążenie E.G.O** (Przeciążenie Stabilne/Niestabilne) nie ma własnych statystyk: gra uruchamia wtedy umiejętność Erozji za 1,5× zasobów — liczby bierz z sekcji **Erozja**.
- **Wariant inscenizacyjny** = wersja umiejętności z kart wyłącznie do scen („… 연출 전용 EGO 장비”, tabela `Egos-a1c9p3`), **Wymiana umiejętności** = druga umiejętność bojowa karty, którą gra podmienia za Przebudzenie (pole `additionalList` w danych).
- **Ulepszenie** = Uptie E.G.O (1/3/4); tabela pokazuje tylko wiersze, w których coś się zmienia.
- **Wiersz pod tytułem** = typ karty (klasa zagrożenia E.G.O: `ZAYIN`, `TETH`, `HE`, `WAW`, `ALEPH`, zapis grą), jej tag — źródło (nazwa anomalii z `abName`; karty podstawowe bez tagu) i przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N`.
- **Kwestie bojowe** pod nazwą karty = linie E.G.O tej karty z tabel `EGOVoiceDig`, wypowiadane przez Grzesznika w walce: **Aktywacja** przy zwykłym użyciu, **Erozja** po przekroczeniu progu SP, **Wyzwolenie** na wyższych Uptie, **E.G.O w szale** przy Przeciążeniu Niestabilnym. Karta bez linii nie ma tego bloku.
- **Odporności/progi** karty nie są tu pokazywane — karta E.G.O dzieli statystyki z Identity.
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Katalog E.G.O

| Karta                      | Podtytuł                     |
| -------------------------- | ---------------------------- |
| Wszechświat w Płomieniach  | Podstawowe E.G.O Ryōshū      |
| Płomień Czwartej Zapałki   | Wyłączny Sprzęt E.G.O Ryōshū |
| Czerwone Oczy              | Wyłączny Sprzęt E.G.O Ryōshū |
| Czerwone Oczy (Otwarte)    | Wyłączny Sprzęt E.G.O Ryōshū |
| Soda                       | Wyłączny Sprzęt E.G.O Ryōshū |
| Ślepa Obsesja              | Wyłączny Sprzęt E.G.O Ryōshū |
| Pogarda, Bojaźń            | Wyłączny Sprzęt E.G.O Ryōshū |
| Ból w Piersi               | Wyłączny Sprzęt E.G.O Ryōshū |
| Wielki Trzytysięczny Świat | Wyłączny Sprzęt E.G.O Ryōshū |

## Karty

### Wszechświat w Płomieniach
ZAYIN · Standard

*Podstawowe E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** S.W.D.A. (Spalić wszystko - dla artyzmu.)
- **Aktywacja E.G.O:** S.W.D.A. (Spalić wszystko - dla Arai.)

#### Przebudzenie: Wszechświat w Płomieniach

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         14 |         +6 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         18 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] nakłada 4 Oparzenia

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 6 Oparzenia  
Moneta 1: [Trafienie Awersem] nakłada 1 [Wrażliwość] następnej tury

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Wrażliwości  
Moneta 1: [Trafienie Awersem] nakłada 1 [Wrażliwość] następnej tury

#### Pasywka: Sztuka

zadaje i otrzymuje +5% obrażeń za każdego wroga pokonanego przez tę jednostkę w poprzedniej turze

### Płomień Czwartej Zapałki
HE · Spalona Dziewczynka · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** I ten ogień to artystyczna ekstaza.
- **Erozja E.G.O:** Tym, co spala wszystko, jest…

#### Przebudzenie: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         16 |        +16 |      1 |           +3 |    1 |
|          3 | Gniew  | Slash |         21 |        +16 |      1 |           +3 |    1 |
|          4 | Gniew  | Slash |         21 |        +16 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Moc Umiejętności +2 przeciwko jednostkom posiadającym [Oparzenie]  
[Przy Zabiciu] następnej tury zyskuje 1 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* Moc Umiejętności +2 przeciwko jednostkom posiadającym [Oparzenie]  
[Przy Zabiciu] następnej tury zyskuje 2 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 4:* Moc Umiejętności +2 przeciwko jednostkom posiadającym [Oparzenie]  
zadaje +5% obrażeń za każdą 1 Siłę [Oparzenie] celu (maks. 100%)  
[Przy Zabiciu] następnej tury zyskuje +2 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 5:* Moc Umiejętności +2 przeciwko jednostkom posiadającym [Oparzenie]  
[Przed Atakiem] zadaje +5% obrażeń za każdą 1 sumy [Oparzenie] wszystkich celów ataku (maks. 100%)  
[Przy Zabiciu] następnej tury zyskuje 2 [Wzrost Mocy Ataku]  
Moneta 1: [Przy Trafieniu] zadaje ((Siła [Oparzenie] celu x 2)% końcowych obrażeń tej Monety) obrażeń Gniewu (maks. 20%)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Oparzenie]

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         38 |        −22 |      1 |           +3 |    1 |
|          3 | Gniew  | Slash |         42 |        −22 |      1 |           +3 |    1 |
|          4 | Gniew  | Slash |         42 |        −22 |      1 |           +3 |    3 |
|          5 | Gniew  | Slash |         42 |        −16 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Umiejętności +2 przeciwko jednostkom posiadającym [Oparzenie]  
[Przy Zabiciu] następnej tury zyskuje 2 [Wzrost Mocy Ataku].  
[Nieudane Zabicie] następnej tury zyskuje 10 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Umiejętności +4 przeciwko jednostkom posiadającym [Oparzenie]  
[Przy Zabiciu] następnej tury zyskuje 3 [Wzrost Mocy Ataku].  
[Nieudane Zabicie] następnej tury zyskuje 3 [Wzrost Mocy Ataku] i 10 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Umiejętności +4 przeciwko jednostkom posiadającym [Oparzenie]  
zadaje +5% obrażeń za każdą 1 Siłę [Oparzenie] celu (maks. 100%)  
[Przy Zabiciu] następnej tury zyskuje 3 [Wzrost Mocy Ataku].  
[Nieudane Zabicie] następnej tury zyskuje 3 [Wzrost Mocy Ataku] i 10 [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Umiejętności +4 przeciwko jednostkom posiadającym [Oparzenie]  
[Przed Atakiem] zadaje +5% obrażeń za każdą 1 sumy [Oparzenie] wszystkich celów ataku (maks. 100%)  
[Przegrane Starcie] Moc Bazowa -16  
[Przy Zabiciu] następnej tury zyskuje 3 [Wzrost Mocy Ataku]  
[Nieudane Zabicie] następnej tury zyskuje 3 [Wzrost Mocy Ataku] i 10 [Oparzenie]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zadaje ((Siła [Oparzenie] celu x 3)% końcowych obrażeń tej Monety) obrażeń Gniewu (maks. 30%)  
Moneta 1: [Przy Trafieniu] nakłada 4 [Oparzenie]

#### Pasywka: Płomień Czwartej Zapałki

Każda 4. użyta Umiejętność tej jednostki zyskuje +4 do Mocy Końcowej i nakłada 4 [Oparzenie] przy trafieniu

#### Pasywka: Płomień Czwartej Zapałki (wersja rozszerzona)

*Skrót: Każda 4. użyta Umiejętność jest wzmocniona*

Każda 4. użyta Umiejętność tej jednostki zyskuje +4 do Mocy Końcowej i nakłada 4 [Oparzenie] przy trafieniu  
- jeżeli to Umiejętność Gniewu, dodatkowo zadaje +(Siła [Oparzenie] wszystkich celów ataku / 2)% obrażeń (maks. 20%)  
- jeżeli to Umiejętność E.G.O, na początku pierwszej Monety stosuje poniższe efekty:  
· jeżeli to Moneta Plus, odzyskuje 10 SP  
· jeżeli to Moneta Minus, traci 15 SP (ten efekt nie obniża SP tej jednostki poniżej -40)

### Czerwone Oczy
TETH · Pąk Pająka · Standard

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No. Czas skosztować.
- **Erozja E.G.O:** Czas zostać pożywką… Hm.

#### Przebudzenie: Czerwone Oczy

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         16 |         +6 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], nakłada 1 Osłabienia Monety Plus następnej tury

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], nakłada 1 Osłabienia Monety Plus następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli Prędkość celu jest niższa niż użytkownika, nakłada 2 Kruchości Cięcia następnej tury

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], nakłada 1 Osłabienia Monety Plus następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli Prędkość celu jest niższa niż użytkownika, nakłada 2 Kruchości Cięcia następnej tury

#### Erozja: Czerwone Oczy

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         24 |         −8 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         26 |         −8 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         26 |         −8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], nakłada 2 Osłabienia Monety Plus następnej tury

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], nakłada 2 Osłabienia Monety Plus następnej tury  
Moneta 1: [Przy Trafieniu] jeżeli Prędkość celu jest niższa niż użytkownika, nakłada 1-3 Kruchości Cięcia następnej tury

#### Pasywka: Pajęczyny

Po wygranym Starciu nakłada 1 [Spętanie] następnej tury (maks. 3 razy na turę)

### Czerwone Oczy (Otwarte)
HE · Pąk Pająka · Standard

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zawsze… cię obserwowałam.
- **Erozja E.G.O:** Jakoś nikt nie kwapi się, żeby cię ratować… Chi, chi, chi.

#### Przebudzenie: Czerwone Oczy (Otwarte)

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         18 |         +8 |      1 |           +2 |    2 |
|          3 | Zazdrość | Slash |         22 |         +8 |      1 |           +2 |    3 |

*Od ulepszenia 1:* jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +4 do Mocy Monety  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +20% obrażeń

*Od ulepszenia 3:* jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +4 do Mocy Monety  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +20% obrażeń  
Moneta 1: [Przy Trafieniu] jeżeli ta Umiejętność Przełamie lub pokona cel, użytkownik i 1 sojusznik z najniższym HP odzyskują 10% Maks. HP

*Od ulepszenia 4:* jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +7 do Mocy Monety  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +40% obrażeń  
Moneta 1: [Przy Trafieniu] jeżeli ta Umiejętność Przełamie lub pokona cel, użytkownik i 1 sojusznik z najniższym HP odzyskują 10% Maks. HP

#### Erozja: Czerwone Oczy (Otwarte)

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         30 |        −14 |      1 |           +2 |    2 |
|          3 | Zazdrość | Slash |         33 |        −14 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +7 do Mocy Końcowej  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +30% obrażeń

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +7 do Mocy Końcowej  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +30% obrażeń  
Moneta 1: [Przy Trafieniu] jeżeli ta Umiejętność Przełamie lub pokona cel, użytkownik i 1 sojusznik z najniższym HP odzyskują 10% Maks. HP

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
jeżeli Prędkość głównego celu ataku jest niższa niż użytkownika o 3 lub więcej, +10 do Mocy Końcowej  
Moneta 1: [Przy Trafieniu] jeżeli cel ma 3+ [Spętanie], zadaje +50% obrażeń  
Moneta 1: [Przy Trafieniu] jeżeli ta Umiejętność Przełamie lub pokona cel, użytkownik i 1 sojusznik z najniższym HP odzyskują 10% Maks. HP

#### Pasywka: Pożeranie

Jeżeli ta jednostka odzyskała w tej turze więcej niż 10% Maks. HP, następnej tury zyskuje 1 [Wzrost Mocy Ataku].

### Soda
ZAYIN · Wellcheers · Season 2: Reminiscence [M.O.R.Z.E.]

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, wszyscy rozdziawić gęby. Chlejcie śmiało, bez obaw. Hm, hm.
- **Aktywacja E.G.O:** No, wszyscy rozdziawić gęby.
- **Erozja E.G.O:** Robi ci się coraz bardziej sennie… co?

#### Przebudzenie: Soda

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         15 |        +10 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Penetrate |         15 |        +10 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Przy Zabiciu] zyskuje 3 zasoby E.G.O 1 losowego Grzechu, którego zasoby aktualnie posiada

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]  
Moneta 1: [Przy Zabiciu] zyskuje 3 zasoby E.G.O 1 losowego Grzechu, którego zasoby aktualnie posiada; wszyscy sojusznicy odzyskują 3 SP

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 6 Zatonięcia  
Moneta 1: [Przy Zabiciu] zyskuje 3 zasoby E.G.O 1 losowego Grzechu, którego zasoby aktualnie posiada; wszyscy sojusznicy odzyskują 3 SP

*Od ulepszenia 5:* jeżeli cel ma mniej niż 25% HP, zadaje +40% obrażeń  
[Przed Atakiem] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku  
  
[Koniec Ataku] nakłada 1 [Zysk Zasobów E.G.O +] następnej tury na (2 + najwyższy Rezonans) losowych sojuszników, wliczając tę jednostkę (maks. 7)  
[Koniec Ataku] jeżeli wśród celów są jednostki Przełamane lub w Panice, zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu; odzyskuje 3 SP  
Moneta 1: [Przy Trafieniu] nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 6 [Zatonięcie]  
Moneta 1: [Przy Zabiciu] zyskuje 3 zasoby E.G.O 1 losowego Grzechu, którego zasoby aktualnie posiada; wszyscy sojusznicy odzyskują 3 SP

#### Erozja: Soda

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         26 |        −12 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Penetrate |         26 |        −12 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Zatonięcie]  
Moneta 1: [Koniec Ataku] wszyscy sojusznicy zyskują +1 Amplifikacji Zasobów E.G.O.

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]  
Moneta 1: [Koniec Ataku] wszyscy sojusznicy zyskują +1 Amplifikacji Zasobów E.G.O.

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 6 Zatonięcia  
Moneta 1: [Koniec Ataku] wszyscy sojusznicy zyskują +1 Amplifikacji Zasobów E.G.O., nakłada 1 Pośpiechu następnej tury

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje losowy cel  
  
jeżeli cel ma mniej niż 25% HP, zadaje +40% obrażeń  
[Przegrane Starcie] Moc Bazowa -12  
[Przed Atakiem] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku  
[Koniec Ataku] jeżeli wśród celów są jednostki Przełamane lub w Panice, zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu; odzyskuje 3 SP  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada 4 [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 6 [Zatonięcie]  
Moneta 1: [Koniec Ataku] wszyscy sojusznicy zyskują 1 [Zysk Zasobów E.G.O +] i 1 [Pośpiech] następnej tury  
Moneta 1: [Koniec Ataku Rewersem] wszyscy sojusznicy zyskują 1 [Zysk Zasobów E.G.O +] następnej tury (1 raz na turę)

#### Pasywka: Otwarta puszka

Przy trafieniu jeżeli cel ma 5+ [Zatonięcie], nakłada 1 [Spadek Mocy Obrony] (maks. 5 razy na turę)

#### Pasywka: Otwarta puszka

Przy trafieniu jeżeli cel ma 5+ [Zatonięcie], nakłada 1 [Spadek Mocy Obrony] (maks. 5 razy na turę)  
  
Przy trafieniu wroga w stanie Przełamania lub Paniki następnej tury zyskuje 1 [Wzrost Poziomu Ataku] (3 razy na turę; w walkach skupionych liczone per Rdzeń)

### Ślepa Obsesja
TETH · Mętny Nurt Pożerający Sny · Season 3: Bon Voyage

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W tych falach poruszać się mogę tylko ja. …Pęknij.
- **Erozja E.G.O:** Nie ruszaj się… nadzieję cię na tę migoczącą lampę!

#### Przebudzenie: Ślepa Obsesja

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          3 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    2 |
|          4 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje 4 Równowagi  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Ładunku o 2  
Moneta 1: [Trafienie Krytyczne] zyskuje +2 Licznika Ładunku

*Od ulepszenia 3:* [Przed Atakiem] zyskuje 4 Równowagi  
[Koniec Ataku] zyskuje 2 Równowagi za każdą jednostkę pokonaną przez tę Umiejętność  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Ładunku o 2  
Moneta 1: [Trafienie Krytyczne] zyskuje +2 Licznika Ładunku

*Od ulepszenia 4:* [Przed Atakiem] zyskuje 4 Równowagi  
[Koniec Ataku] zyskuje 2 Równowagi za każdą jednostkę pokonaną przez tę Umiejętność  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Ładunku o 2  
Moneta 1: [Trafienie Krytyczne] zyskuje +2 Licznika Ładunku

#### Erozja: Ślepa Obsesja

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    1 |
|          3 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    2 |
|          4 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 4 Równowagi. Zużywa 2 Liczników Ładunku, by zyskać 1 Równowagę (maks. 10)  
[Koniec Ataku] zyskuje +4 Licznika Ładunku za każdą jednostkę pokonaną przez tę Umiejętność  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 4 Równowagi. Zużywa 2 Liczników Ładunku, by zyskać 1 Równowagę (maks. 10)  
[Koniec Ataku] zyskuje +4 Licznika Ładunku za każdą jednostkę pokonaną przez tę Umiejętność  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 4 Równowagi. Zużywa 2 Liczników Ładunku, by zyskać 1 Równowagę (maks. 10)  
[Koniec Ataku] zyskuje +4 Licznika Ładunku za każdą jednostkę pokonaną przez tę Umiejętność  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Trafienie Krytyczne] przy 10+ [Oddech] zyskuje +30% obrażeń krytycznych

#### Pasywka: Pożeranie snów

Przy trafieniu krytycznym Umiejętnością Grzechu Pychy zyskuje 1 Licznika [Oddech] (maks. 3 razy na turę)

### Pogarda, Bojaźń
WAW · Spirala Pogardy · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Rozprysnąć się. Niechaj ohyda przyciągnie każde spojrzenie.
- **Erozja E.G.O:** Gardźcie…! Wylejcie gorącą odrazę, co przeszywa na wylot!

#### Przebudzenie: Pogarda, Bojaźń

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |          8 |         +6 |      2 |           +0 |    1 |
|          4 | Żądza  | Slash |         10 |         +7 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższy Rezonans) Wagi Ataku (maks. 2)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Pogardliwe Spojrzenie] (maks. 7)  
[Koniec Ataku] przez 2 tury traci 10 SP na koniec tury  
Moneta 2: [Koniec Ataku] równomiernie rozdziela 10 [Krwawienie] między wszystkie cele ataku

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższy Rezonans) Wagi Ataku (maks. 4)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Pogardliwe Spojrzenie] (maks. 7)  
[Koniec Ataku] przez 2 tury traci 10 SP na koniec tury  
Moneta 2: [Koniec Ataku] równomiernie rozdziela 15 [Krwawienie] między wszystkie cele ataku

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższy Rezonans) Wagi Ataku (maks. 6)  
[Przed Atakiem] zyskuje (najwyższy Rezonans + 1) [Pogardliwe Spojrzenie] w tej i następnej turze (maks. 7)  
[Koniec Ataku] jeżeli w Rezonansie uczestniczyła Żądza, zyskuje po 1 zasobie E.G.O dla Grzechów odpowiadających Umiejętnościom Ataku tej jednostki  
[Koniec Ataku] przez 2 tury traci 10 SP na koniec tury  
Moneta 2: [Koniec Ataku] równomiernie rozdziela 15 [Krwawienie] między wszystkie cele ataku

#### Erozja: Pogarda, Bojaźń

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         40 |        −18 |      1 |           +3 |    1 |
|          4 | Żądza  | Slash |         44 |        −20 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 7 [Pogardliwe Spojrzenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Krwawienie], zadaje +(Siła [Krwawienie] celu + Licznik [Krwawienie] celu)% obrażeń (maks. 20%)  
Moneta 1: [Przy Trafieniu] nakłada (1 + (najwyższy Rezonans x 1,5)) [Krwawienie] (maks. 10, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 7 [Pogardliwe Spojrzenie]  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Krwawienie], zadaje +(Siła [Krwawienie] celu + Licznik [Krwawienie] celu)% obrażeń (maks. 40%)  
Moneta 1: [Przy Trafieniu] nakłada (3 + (najwyższy Rezonans x 2)) [Krwawienie] (maks. 15, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Krwawienie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje 7 [Pogardliwe Spojrzenie]  
[Koniec Ataku] jeżeli w Rezonansie uczestniczyła Żądza, zyskuje po 1 zasobie E.G.O dla Grzechów odpowiadających Umiejętnościom Ataku tej jednostki  
Moneta 1: [Przy Trafieniu] jeżeli cel ma [Krwawienie], zadaje +(Siła [Krwawienie] celu + Licznik [Krwawienie] celu)% obrażeń (maks. 60%)  
Moneta 1: [Przy Trafieniu] nakłada (10 + (najwyższy Rezonans x 2,5)) [Krwawienie] (maks. 25, zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] nakłada +5 Licznika [Krwawienie]

#### Pasywka: Ślad spojrzenia

Za każdym razem gdy ta jednostka używa Umiejętności Podstawowego Ataku na wrogu, dodatkowo zyskuje 1 zasób E.G.O losowego, najmniej posiadanego Grzechu nieodpowiadającego Grzechowi użytej Umiejętności Ataku (2 razy na turę)

### Ból w Piersi
HE · Śpiwór Minionych Dni · Season 5: Oblivion [Okresowe Badania LCB]

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Na nic żal i skrucha. Chciałam tylko czegoś się uchwycić.
- **Erozja E.G.O:** Wdech… wydech… a ten ból nie mija…

#### Przebudzenie: Ból w Piersi

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |          6 |         +5 |      2 |           +3 |    3 |
|          4 | Pycha  | Slash |          8 |         +5 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 4)  
- przy 15+ [Oddech], zamiast tego zyskuje +(najwyższy Rezonans) do Mocy Końcowej (maks. 4)  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Licznika [Oddech] (maks. 2)  
- przy 5+ Licznika [Oddech], zamiast tego zyskuje +(najwyższy Rezonans / 2) do Mocy Monety (maks. 2)  
[Przy Zabiciu Celu] następnej tury zyskuje 1 [Głęboki wdech] (maks. 2 razy na turę)  
Moneta 2: [Przy Trafieniu] zyskuje 2 [Głęboki wdech] (1 raz na turę)

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 6)  
- przy 15+ [Oddech], zamiast tego zyskuje +(najwyższy Rezonans) do Mocy Końcowej (maks. 6)  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Licznika [Oddech] (maks. 2)  
- przy 5+ Licznika [Oddech], zamiast tego zyskuje +(najwyższy Rezonans / 2) do Mocy Monety (maks. 2)  
[Przy Zabiciu Celu] następnej tury zyskuje 2 [Głęboki wdech] (maks. 4 razy na turę)  
Moneta 2: +(Siła [Oddech] + Licznik)% obrażeń krytycznych (maks. 20%)  
Moneta 2: [Przy Trafieniu] zyskuje 2 [Głęboki wdech] (1 raz na turę)

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 6)  
- przy 15+ [Oddech], zamiast tego zyskuje +(najwyższy Rezonans) do Mocy Końcowej (maks. 6)  
[Przed Atakiem] zyskuje (najwyższy Rezonans / 2) Licznika [Oddech] (maks. 3)  
- przy 5+ Licznika [Oddech], zamiast tego zyskuje +(najwyższy Rezonans / 2) do Mocy Monety (maks. 3)  
[Przy Zabiciu Celu] następnej tury zyskuje 2 [Głęboki wdech] (maks. 6 razy na turę)  
Moneta 2: +(Siła [Oddech] + Licznik)% obrażeń krytycznych (maks. 40%)  
Moneta 2: [Przy Trafieniu] zyskuje 4 [Głęboki wdech] (1 raz na turę)

#### Erozja: Ból w Piersi

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         20 |         −8 |      2 |           +5 |    4 |
|          4 | Pycha  | Slash |         24 |         −8 |      2 |           +5 |    4 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
jeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń  
  
[Przed Atakiem] przy [Oddech] niższym niż 15 zużywa 10% HP, by zyskać 5 [Oddech] i +5 Licznika [Oddech]  
- ten efekt nie powoduje Przełamania ani śmierci  
  
[Koniec Ataku] jeżeli cel ginie, następnej tury zyskuje 2 [Głęboki wdech]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:  
- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują 2 [Oddech] i +2 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] zyskuje 4 [Głęboki wdech] (1 raz na turę)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
jeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń  
  
[Przed Atakiem] przy [Oddech] niższym niż 15 zużywa 10% HP, by zyskać 5 [Oddech] i +5 Licznika [Oddech]  
- ten efekt nie powoduje Przełamania ani śmierci  
- za każdego sojusznika w celach tej Umiejętności zyskuje 1 [Oddech] (maks. 2)  
  
[Koniec Ataku] jeżeli cel ginie, następnej tury zyskuje 2 [Głęboki wdech]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:  
- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują 4 [Oddech] i +2 Licznika [Oddech]  
- odzyskuje połowę SP zużytego przez tę Umiejętność  
Moneta 2: +(Siła [Oddech] + Licznik)% obrażeń krytycznych (maks. 20%)  
Moneta 2: [Przy Trafieniu] zyskuje 4 [Głęboki wdech] (1 raz na turę)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Priorytet ataku: cele z najniższym HP (najpierw sojusznicy)  
jeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń  
  
[Przed Atakiem] przy [Oddech] niższym niż 15 zużywa 10% HP, by zyskać 5 [Oddech] i +5 Licznika [Oddech]  
- ten efekt nie powoduje Przełamania ani śmierci  
- za każdego sojusznika w celach tej Umiejętności zyskuje 2 [Oddech] (maks. 4)  
  
[Koniec Ataku] jeżeli cel ginie, następnej tury zyskuje 3 [Głęboki wdech]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:  
- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują 4 [Oddech] i +4 Licznika [Oddech]  
- odzyskuje SP zużyte przez tę Umiejętność i odzyskuje po 1 każdym zużytym zasobie E.G.O  
Moneta 2: +(Siła [Oddech] + Licznik)% obrażeń krytycznych (maks. 40%)  
Moneta 2: [Przy Trafieniu] zyskuje 7 [Głęboki wdech] (1 raz na turę)

#### Pasywka: Oddech

Początek tury następnej po użyciu tej Umiejętności E.G.O: zyskuje 1 [Nebulizer β] (1 raz na turę)  
- jeżeli ta Umiejętność pokonała wrogów, dodatkowo tyle [Nebulizer β], ile celów pokonano  
- jeżeli ta Umiejętność pokonała sojuszników, dodatkowo (pokonane cele x 2) [Nebulizer β]  
- ta wartość kumuluje się przez czas trwania tej walki

### Wielki Trzytysięczny Świat
WAW · Motyl Splątanych Żywotów [羅生蝶] · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Trzy cięcia. Przekuć przeszłość tysiąc razy i ją przeciąć, tysiąc razy rozedrzeć przyszłość pod prąd, w ułamku mgnienia. Znów tysiąc razy rozciąć. Wielki Trzytysięczny Świat.
- **Aktywacja E.G.O:** Trzy cięcia.
- **Aktywacja E.G.O:** Przekuć przeszłość tysiąc razy i ją przeciąć,
- **Aktywacja E.G.O:** tysiąc razy rozedrzeć przyszłość pod prąd,
- **Aktywacja E.G.O:** w ułamku mgnienia. Znów tysiąc razy rozciąć. Wielki Trzytysięczny Świat.
- **Erozja E.G.O:** Zniszczyć przyszłą Kalpę Gwiazd,
- **Erozja E.G.O:** trwać w przeszłej Kalpie Chwały.
- **Erozja E.G.O:** Jednym błyskiem Szczęsnej Kalpy rozbić w drobny mak.
- **Erozja E.G.O:** Wielki Trzytysięczny Świat.

#### Przebudzenie: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |          5 |         +4 |      3 |           +3 |    7 |
|          3 | Gniew  | Slash |          6 |         +4 |      3 |           +3 |    7 |
|          4 | Gniew  | Slash |          6 |         +5 |      3 |           +3 |    7 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
  
[Koniec Ataku] zyskuje 1 [Splecione Życie [羅生]]  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1% obrażeń za każde 5 zużytych [Splecione Życie [羅生]] (maks. 100%)

*Od ulepszenia 3:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
[Przed Atakiem] zyskuje +2 Licznika [Oddech]  
  
[Koniec Ataku] zyskuje 1 [Splecione Życie [羅生]]  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] +3 do Mocy Monety ostatniej Monety (1 raz na Umiejętność)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zadaje +1% obrażeń za każde 10 (Siła [Oparzenie] + Siła [Krwawienie]) na wszystkich celach (maks. 30%)  
Moneta 3: [Początek Monety] +1 do Mocy Monety za każde 10 (Licznik [Oparzenie] + Licznik [Krwawienie]) na wszystkich celach (maks. 3)  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1% obrażeń za każde 5 zużytych [Splecione Życie [羅生]] (maks. 100%)  
- przy ataku na tylko 1 cel powyższy modyfikator obrażeń działa z wartością x 1,5 (w walkach skupionych Rdzeń z połączonymi Częściami liczą się jako 1 cel)

*Od ulepszenia 4:* [Przed Atakiem] zyskuje (najwyższego Rezonansu) [Oddech] (maks. 7)  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
  
[Koniec Ataku] zyskuje 1 [Splecione Życie [羅生]]  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Monety +5 (1 raz na Umiejętność)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zadaje +1% obrażeń za każde 10 (Siła [Oparzenie] + Siła [Krwawienie]) na wszystkich celach (maks. 50%)  
Moneta 3: [Początek Monety] +1 do Mocy Monety za każde 10 (Licznik [Oparzenie] + Licznik [Krwawienie]) na wszystkich celach (maks. 5)  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1% obrażeń za każde 5 zużytych [Splecione Życie [羅生]] (maks. 198%)  
- przy ataku na tylko 1 cel powyższy modyfikator obrażeń działa z wartością x 2 (w walkach skupionych Rdzeń z połączonymi Częściami liczą się jako 1 cel)

#### Erozja: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         12 |         −4 |      3 |           +3 |    7 |
|          3 | Gniew  | Slash |         12 |         −3 |      3 |           +3 |    7 |
|          4 | Gniew  | Slash |         14 |         −3 |      3 |           +3 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zużywa do 20 nadwyżkowych [Oddech] ponad 20 własnego [Oddech], odzyskując za każde zużyte [Oddech] 1% Maks. HP (min. 1 HP) i zadając +1% obrażeń tą Umiejętnością  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] przy 999 [Splecione Życie [羅生]] Moc Bazowa +1  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
  
[Koniec Ataku] zyskuje 10 [Splecione Życie [羅生]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1% obrażeń za każde 5 zużytych [Splecione Życie [羅生]] (maks. 100%)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zużywa do 20 nadwyżkowych [Oddech] ponad 20 własnego [Oddech], odzyskując za każde zużyte [Oddech] 1% Maks. HP (min. 1 HP) i zadając +1% obrażeń tą Umiejętnością  
[Przed Atakiem] zyskuje +3 Licznika [Oddech]  
[Przed Atakiem] przy 999 [Splecione Życie [羅生]] Moc Bazowa +2  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
  
[Koniec Ataku] zyskuje 20 [Splecione Życie [羅生]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] zadaje +30% obrażeń ostatnią Monetą (1 raz na Umiejętność)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zadaje +1% obrażeń za każde 10 (Siła [Oparzenie] + Siła [Krwawienie]) na wszystkich celach (maks. 30%)  
Moneta 3: [Początek Monety] +1 do Mocy Końcowej za każde 10 (Licznik [Oparzenie] + Licznik [Krwawienie]) na wszystkich celach (maks. 3)  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1% obrażeń za każde 5 zużytych [Splecione Życie [羅生]] (maks. 100%)  
- przy ataku na tylko 1 cel powyższy modyfikator obrażeń działa z wartością x 1,5 (w walkach skupionych Rdzeń z połączonymi Częściami liczą się jako 1 cel)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zużywa do 20 nadwyżkowych [Oddech] ponad 20 własnego [Oddech], odzyskując za każde zużyte [Oddech] 1% Maks. HP (min. 1 HP) i zadając +1% obrażeń tą Umiejętnością  
[Przed Atakiem] zyskuje +5 Licznika [Oddech]  
[Przed Atakiem] przy 999 [Splecione Życie [羅生]] Moc Bazowa +3  
[Przed Atakiem] -3 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -9)  
  
[Koniec Ataku] zyskuje 33 [Splecione Życie [羅生]]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Oparzenie]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] zadaje +50% obrażeń ostatnią Monetą (1 raz na Umiejętność)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 3: [Początek Monety] zadaje +1% obrażeń za każde 10 (Siła [Oparzenie] + Siła [Krwawienie]) na wszystkich celach (maks. 50%)  
Moneta 3: [Początek Monety] +1 do Mocy Końcowej za każde 10 (Licznik [Oparzenie] + Licznik [Krwawienie]) na wszystkich celach (maks. 5)  
Moneta 3: [Początek Monety] zużywa wszystkie [Splecione Życie [羅生]] i zadaje +1,25% (maks. 248%) obrażeń za każde 5 zużytych [Splecione Życie [羅生]]  
- przy ataku na tylko 1 cel powyższy modyfikator obrażeń działa z wartością x 2 (w walkach skupionych rozpatrywane na podstawie Rdzenia)

#### Pasywka: Trzy Ścieżki

[Przy Trafieniu] jeżeli cel wpada w Przełamanie lub ginie, następnej tury zyskuje 1 [Wzrost Obrażeń Krytycznych] (3 razy na turę)
