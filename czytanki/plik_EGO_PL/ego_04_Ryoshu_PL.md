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

| Karta                      | Podtytuł             |
| -------------------------- | -------------------- |
| Wszechświat w Płomieniach  | Bazowe E.G.O: Ryōshū |
| Płomień Czwartej Zapałki   | E.G.O: Ryōshū        |
| Czerwone Oczy              | E.G.O: Ryōshū        |
| Czerwone Oczy (Otwarte)    | E.G.O: Ryōshū        |
| Soda                       | E.G.O: Ryōshū        |
| Ślepa Obsesja              | E.G.O: Ryōshū        |
| Pogarda, Bojaźń            | E.G.O: Ryōshū        |
| Ból w Piersi               | E.G.O: Ryōshū        |
| Wielki Trzytysięczny Świat | E.G.O: Ryōshū        |

## Karty

### Wszechświat w Płomieniach
ZAYIN · Standard

*Bazowe E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** S.W.D.A. (Spalić wszystko - dla artyzmu.)
- **Aktywacja E.G.O:** S.W.D.A. (Spalić wszystko - dla Arai.)

#### Przebudzenie: Wszechświat w Płomieniach

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         14 |         +6 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         18 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Oparzenie 4

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 6  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Podatność 1

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Podatność 1  
Moneta 1: [Przy trafieniu orłem] Nakłada na następną turę: Podatność 1

#### Pasywka: Sztuka

Za każdego wroga zabitego w poprzedniej turze: zadawane obrażenia +5%, otrzymywane obrażenia +5%

### Płomień Czwartej Zapałki
HE · Spalona Dziewczynka · Season 1: Orientation

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** I ten ogień to artystyczna ekstaza.
- **Erozja E.G.O:** Tym, co spala wszystko, jest…

#### Przebudzenie: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         16 |        +16 |      1 |           +3 |    1 |
|          3 | Gniew  | Slash |         21 |        +16 |      1 |           +3 |    1 |
|          4 | Gniew  | Slash |         21 |        +16 |      1 |           +3 |    3 |

*Od ulepszenia 1:* Jeśli cel ma efekt [Oparzenie]: moc umiejętności +2.  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* Jeśli cel ma efekt [Oparzenie]: moc umiejętności +2.  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 4:* Jeśli cel ma efekt [Oparzenie]: moc umiejętności +2.  
Obrażenia +5% za każdy 1 mocy Oparzenia celu (maks. 100%)  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 5:* Jeśli cel ma efekt [Oparzenie]: moc umiejętności +2.  
[Przed atakiem] Suma [Oparzenie] wszystkich celów: za każdy 1, obrażenia +5% (maks. 100%)  
[Po zabiciu wroga] Zyskuje na następną turę: [Wzrost Mocy Ataku] 2  
Moneta 1: [Przy trafieniu] Obrażenia od Gniewu: (moc efektu [Oparzenie] celu x 2)% końcowych obrażeń tej monety (maks. 20%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4

#### Erozja: Płomień Czwartej Zapałki

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         38 |        −22 |      1 |           +3 |    1 |
|          3 | Gniew  | Slash |         42 |        −22 |      1 |           +3 |    1 |
|          4 | Gniew  | Slash |         42 |        −22 |      1 |           +3 |    3 |
|          5 | Gniew  | Slash |         42 |        −16 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Oparzenie]: moc umiejętności +2.  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 2.  
[Gdy wróg przeżyje] Zyskuje na następną turę: Oparzenie 10  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Oparzenie]: moc umiejętności +4.  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 3.  
[Gdy wróg przeżyje] Zyskuje na następną turę: Wzrost Mocy Ataku 3, Oparzenie 10  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Oparzenie]: moc umiejętności +4.  
Obrażenia +5% za każdy 1 mocy Oparzenia celu (maks. 100%)  
[Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 3.  
[Gdy wróg przeżyje] Zyskuje na następną turę: Wzrost Mocy Ataku 3, Oparzenie 10  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 5:* [Na oślep]  
Atakuje losowy cel  
Jeśli cel ma efekt [Oparzenie]: moc umiejętności +4.  
[Przed atakiem] Suma [Oparzenie] wszystkich celów: za każdy 1, obrażenia +5% (maks. 100%)  
[Po przegranym starciu] Moc bazowa -16  
[Po zabiciu wroga] Zyskuje na następną turę: [Wzrost Mocy Ataku] 3  
[Gdy wróg przeżyje] Zyskuje na następną turę: [Wzrost Mocy Ataku] 3, [Oparzenie] 10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Obrażenia od Gniewu: (moc efektu [Oparzenie] celu x 3)% końcowych obrażeń tej monety (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 4

#### Pasywka: Płomień Czwartej Zapałki

4. użyta umiejętność: moc końcowa +4, przy każdym trafieniu nakłada: Oparzenie 4

#### Pasywka: Płomień Czwartej Zapałki (wersja rozszerzona)

*Skrót: 4. użyta umiejętność zostaje wzmocniona*

4. użyta umiejętność: moc końcowa +4, przy każdym trafieniu nakłada: [Oparzenie] 4  
- Jeśli to umiejętność typu Gniew, dodatkowo obrażenia +(moc Oparzenia wszystkich celów / 2)% (maks. 20%)  
- Jeśli to umiejętność E.G.O, przy rzucie pierwszą monetą:  
· moneta dodatnia: odzyskuje 10 pkt Poczytalności  
· moneta ujemna: Poczytalność -15 (ten efekt nie obniży Poczytalności poniżej -40)

### Czerwone Oczy
TETH · Pajęczy Pąk · Standard

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No. Czas skosztować.
- **Erozja E.G.O:** Czas zostać pożywką… Hm.

#### Przebudzenie: Czerwone Oczy

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         16 |         +6 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         18 |         +6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3, nakłada na następną turę: Osłabienie Monet Dodatnich 1

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3, nakłada na następną turę: Osłabienie Monet Dodatnich 1  
Moneta 1: [Przy trafieniu] Gdy szybkość celu jest niższa niż własna, nakłada na następną turę: Podatność na Cięcie 2

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3, nakłada na następną turę: Osłabienie Monet Dodatnich 1  
Moneta 1: [Przy trafieniu] Gdy szybkość celu jest niższa niż własna, nakłada na następną turę: Podatność na Cięcie 2

#### Erozja: Czerwone Oczy

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         24 |         −8 |      1 |           +0 |    1 |
|          3 | Żądza  | Slash |         26 |         −8 |      1 |           +0 |    1 |
|          4 | Żądza  | Slash |         26 |         −8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3, nakłada na następną turę: Osłabienie Monet Dodatnich 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3, nakłada na następną turę: Osłabienie Monet Dodatnich 2  
Moneta 1: [Przy trafieniu] Gdy szybkość celu jest niższa niż własna, nakłada na następną turę: Podatność na Cięcie 1-3

#### Pasywka: Pajęczyny

Po wygranym starciu nakłada na następną turę: Spętanie 1 (maks. 3 razy na turę)

### Czerwone Oczy (Otwarte)
HE · Pajęczy Pąk · Standard

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zawsze… cię obserwowałam.
- **Erozja E.G.O:** Jakoś nikt nie kwapi się, żeby cię ratować… Chi, chi, chi.

#### Przebudzenie: Czerwone Oczy (Otwarte)

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         18 |         +8 |      1 |           +2 |    2 |
|          3 | Zazdrość | Slash |         22 |         +8 |      1 |           +2 |    3 |

*Od ulepszenia 1:* Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc monety +4  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +20%

*Od ulepszenia 3:* Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc monety +4  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +20%  
Moneta 1: [Przy trafieniu] Jeśli ta umiejętność przełamie lub zabije cel, ta jednostka i sojusznik z najniższym HP odzyskują HP równe 10% maks. HP

*Od ulepszenia 4:* Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc monety +7  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +40%  
Moneta 1: [Przy trafieniu] Jeśli ta umiejętność przełamie lub zabije cel, ta jednostka i sojusznik z najniższym HP odzyskują HP równe 10% maks. HP

#### Erozja: Czerwone Oczy (Otwarte)

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         30 |        −14 |      1 |           +2 |    2 |
|          3 | Zazdrość | Slash |         33 |        −14 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc końcowa +7  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +30%

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc końcowa +7  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +30%  
Moneta 1: [Przy trafieniu] Jeśli ta umiejętność przełamie lub zabije cel, ta jednostka i sojusznik z najniższym HP odzyskują HP równe 10% maks. HP

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc końcowa +10  
Moneta 1: [Przy trafieniu] Gdy [Spętanie] celu wynosi co najmniej 3: obrażenia +50%  
Moneta 1: [Przy trafieniu] Jeśli ta umiejętność przełamie lub zabije cel, ta jednostka i sojusznik z najniższym HP odzyskują HP równe 10% maks. HP

#### Pasywka: Pożeranie

Jeśli w tej turze odzyskano HP ponad 10% maks. HP, zyskuje na następną turę: Wzrost Mocy Ataku 1

### Soda
ZAYIN · Wellcheers · Season 2: Reminiscence [M.O.R.Z.E.]

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** No, wszyscy rozdziawić gęby. Chlejcie śmiało, bez obaw. Hm, hm.
- **Aktywacja E.G.O:** No, wszyscy rozdziawić gęby.
- **Erozja E.G.O:** Robi ci się coraz bardziej sennie… co?

#### Przebudzenie: Soda

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         15 |        +10 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Penetrate |         15 |        +10 |      1 |           +0 |    2 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 4  
Moneta 1: [Po zabiciu wroga] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
Moneta 1: [Po zabiciu wroga] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu. Wszyscy sojusznicy odzyskują 3 pkt Poczytalności

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 6  
Moneta 1: [Po zabiciu wroga] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu. Wszyscy sojusznicy odzyskują 3 pkt Poczytalności

*Od ulepszenia 5:* Jeśli obecne HP celu jest poniżej 25% maks. HP: obrażenia +40%  
[Przed atakiem] Przy najwyższym rezonansie co najmniej 4: waga ataku +1  
  
[Po ataku] Nakłada na następną turę na (2 + najwyższy rezonans) losowych sojuszników (w tym siebie): [Przyrost Zasobów E.G.O +] 1 (maks. 7)  
[Po ataku] Jeśli wśród celów ataku jest ktoś w stanie przełamania lub paniki, zyskuje 1 zasób E.G.O, którego ma najmniej. Odzyskuje 3 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 6  
Moneta 1: [Po zabiciu wroga] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu. Wszyscy sojusznicy odzyskują 3 pkt Poczytalności

#### Erozja: Soda

| Ulepszenie | Grzech        | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Penetrate |         26 |        −12 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Penetrate |         26 |        −12 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 4  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników: Przyrost Zasobów E.G.O +1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników: Przyrost Zasobów E.G.O +1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 6  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników: Przyrost Zasobów E.G.O +1, a na następną turę: Przyspieszenie 1

*Od ulepszenia 5:* [Na oślep]  
Atakuje losowy cel  
  
Jeśli obecne HP celu jest poniżej 25% maks. HP: obrażenia +40%  
[Po przegranym starciu] Moc bazowa -12  
[Przed atakiem] Przy najwyższym rezonansie co najmniej 4: waga ataku +1  
[Po ataku] Jeśli wśród celów ataku jest ktoś w stanie przełamania lub paniki, zyskuje 1 zasób E.G.O, którego ma najmniej. Odzyskuje 3 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 6  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników: [Przyrost Zasobów E.G.O +] 1, a na następną turę: [Przyspieszenie] 1  
Moneta 1: [Po ataku reszką] Nakłada na następną turę na wszystkich sojuszników: [Przyrost Zasobów E.G.O +] 1 (1 raz na turę)

#### Pasywka: Otwarta puszka

Trafienie wroga z [Zatonięcie] co najmniej 5 nakłada: Spadek Mocy Obrony 1 (maks. 5 razy na turę)

#### Pasywka: Otwarta puszka

Trafienie wroga z [Zatonięcie] co najmniej 5 nakłada: [Spadek Mocy Obrony] 1 (maks. 5 razy na turę)  
  
Po trafieniu wroga w stanie przełamania lub Paniki zyskuje na następną turę: [Wzrost Poziomu Ataku] 1 (3 razy na turę. W skupionej walce liczy się Korpus)

### Ślepa Obsesja
TETH · Mętny Nurt Pożerający Sny · Season 3: Bon Voyage

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** W tych falach poruszać się mogę tylko ja. …Pęknij.
- **Erozja E.G.O:** Nie ruszaj się… nadzieję cię na tę migoczącą lampę!

#### Przebudzenie: Ślepa Obsesja

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    1 |
|          3 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    2 |
|          4 | Pycha  | Slash |         18 |         +6 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: Oddech 4  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +2)  
Moneta 1: [Przy trafieniu krytycznym] Zyskuje: Ładunek (licznik +2)

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: Oddech 4  
[Po ataku] Oddech +2 za każdy trafiony cel, który zginął  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +2)  
Moneta 1: [Przy trafieniu krytycznym] Zyskuje: Ładunek (licznik +2)

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: Oddech 4  
[Po ataku] Oddech +2 za każdy trafiony cel, który zginął  
Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +2)  
Moneta 1: [Przy trafieniu krytycznym] Zyskuje: Ładunek (licznik +2)

#### Erozja: Ślepa Obsesja

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    1 |
|          3 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    2 |
|          4 | Pycha  | Slash |         30 |        −12 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: Oddech 4. Zużywa Ładunek po 2 pkt licznika, by zyskać Oddech 1 (maks. 10)  
[Po ataku] Licznik Ładunku +4 za każdą postać zabitą wśród trafionych celów  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: Oddech 4. Zużywa Ładunek po 2 pkt licznika, by zyskać Oddech 1 (maks. 10)  
[Po ataku] Licznik Ładunku +4 za każdą postać zabitą wśród trafionych celów  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: Oddech 4. Zużywa Ładunek po 2 pkt licznika, by zyskać Oddech 1 (maks. 10)  
[Po ataku] Licznik Ładunku +4 za każdą postać zabitą wśród trafionych celów  
Moneta 1: [Przy trafieniu] Zyskuje: Oddech (licznik +1)  
Moneta 1: [Przy trafieniu krytycznym] Jeśli [Oddech] na sobie wynosi co najmniej 10: obrażenia krytyczne +30%

#### Pasywka: Pożeranie snów

Po trafieniu krytycznym umiejętnością typu Pycha: licznik Oddechu +1 (maks. 3 razy na turę)

### Pogarda, Bojaźń
WAW · Spirala Pogardy · Season 4: Clear All Cathy

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Rozprysnąć się. Niechaj ohyda przyciągnie każde spojrzenie.
- **Erozja E.G.O:** Gardźcie…! Wylejcie gorącą odrazę, co przeszywa na wylot!

#### Przebudzenie: Pogarda, Bojaźń

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |          8 |         +6 |      2 |           +0 |    1 |
|          4 | Żądza  | Slash |         10 |         +7 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Waga ataku rośnie o najwyższy rezonans (maks. 2)  
[Przed atakiem] Zyskuje efekt [Pogardliwe Spojrzenie] o wartości (najwyższy rezonans + 1) (maks. 7)  
[Po ataku] Przez 2 tury na koniec tury Poczytalność -10  
Moneta 2: [Po ataku] Nakłada po równo między cele ataku: [Krwawienie] 10

*Od ulepszenia 3:* [Przed atakiem] Waga ataku +(najwyższy rezonans) (maks. 4)  
[Przed atakiem] Zyskuje: [Pogardliwe Spojrzenie] (najwyższy rezonans + 1) (maks. 7)  
[Po ataku] Przez 2 tury na koniec tury Poczytalność -10  
Moneta 2: [Po ataku] Nakłada po równo między cele ataku: [Krwawienie] 15

*Od ulepszenia 4:* [Przed atakiem] Waga ataku +(najwyższy rezonans) (maks. 6)  
[Przed atakiem] W tej i następnej turze zyskuje: [Pogardliwe Spojrzenie] (najwyższy rezonans + 1) (maks. 7)  
[Po ataku] Po rezonansie Żądzy z tą umiejętnością: +1 zasób E.G.O typu własnych bazowych umiejętności ataku  
[Po ataku] Przez 2 tury na koniec tury Poczytalność -10  
Moneta 2: [Po ataku] Nakłada po równo między cele ataku: [Krwawienie] 15

#### Erozja: Pogarda, Bojaźń

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         40 |        −18 |      1 |           +3 |    1 |
|          4 | Żądza  | Slash |         44 |        −20 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Pogardliwe Spojrzenie] 7  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Krwawienie]: obrażenia +(moc efektu [Krwawienie] + licznik efektu [Krwawienie] celu)% (maks. 20%)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (1 + najwyższy rezonans x 1,5) (maks. 10, z zaokrągleniem w dół)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Pogardliwe Spojrzenie] 7  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Krwawienie]: obrażenia +(moc efektu [Krwawienie] + licznik efektu [Krwawienie] celu)% (maks. 40%)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (3 + rezonans x 2) (maks. 15, w dół)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zyskuje: [Pogardliwe Spojrzenie] 7  
[Po ataku] Jeśli z tą umiejętnością nastąpił rezonans Żądzy: +1 zasób E.G.O typu takiego jak posiadane bazowe umiejętności ataku  
Moneta 1: [Przy trafieniu] Jeśli cel ma efekt [Krwawienie]: obrażenia +(moc efektu [Krwawienie] + licznik efektu [Krwawienie] celu)% (maks. 60%)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (10 + rezonans x 2,5) (maks. 25, w dół)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +5)

#### Pasywka: Ślad spojrzenia

Po każdym użyciu bazowej umiejętności ataku przeciw wrogowi zyskuje dodatkowo 1 zasób E.G.O losowego, najsłabiej zgromadzonego typu innego niż typ użytej umiejętności (maks. 2 razy na turę)

### Ból w Piersi
HE · Śpiwór Minionych Dni · Season 5: Oblivion [Okresowe Badania LCB]

*E.G.O: Ryōshū*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Na nic żal i skrucha. Chciałam tylko czegoś się uchwycić.
- **Erozja E.G.O:** Wdech… wydech… a ten ból nie mija…

#### Przebudzenie: Ból w Piersi

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |          6 |         +5 |      2 |           +3 |    3 |
|          4 | Pycha  | Slash |          8 |         +5 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: [Oddech] (najwyższy rezonans) (maks. 4)  
- Przy [Oddech] 15+ zamiast tego moc końcowa +(rezonans) (maks. 4)  
[Przed atakiem] [Oddech]: licznik +(rezonans / 2) (maks. 2)  
- Gdy [Oddech] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. 2)  
[Po zabiciu celu] Zyskuje na następną turę: [Głęboki Wdech] 1 (maks. 2 na turę)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 2 (1 raz na turę)

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: [Oddech] (najwyższy rezonans) (maks. 6)  
- Przy [Oddech] 15+ zamiast tego moc końcowa +(rezonans) (maks. 6)  
[Przed atakiem] [Oddech]: licznik +(rezonans / 2) (maks. 2)  
- Gdy [Oddech] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. 2)  
[Po zabiciu celu] Zyskuje na następną turę: [Głęboki Wdech] 2 (maks. 4 na turę)  
Moneta 2: Obrażenia krytyczne +(moc efektu [Oddech] + licznik efektu [Oddech])% (maks. 20%)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 2 (1 raz na turę)

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: [Oddech] (najwyższy rezonans) (maks. 6)  
- Przy [Oddech] 15+ zamiast tego moc końcowa +(rezonans) (maks. 6)  
[Przed atakiem] [Oddech]: licznik +(rezonans / 2) (maks. 3)  
- Gdy [Oddech] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. 3)  
[Po zabiciu celu] Zyskuje na następną turę: [Głęboki Wdech] 2 (maks. 6 na turę)  
Moneta 2: Obrażenia krytyczne +(moc efektu [Oddech] + licznik efektu [Oddech])% (maks. 40%)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 4 (1 raz na turę)

#### Erozja: Ból w Piersi

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         20 |         −8 |      2 |           +5 |    4 |
|          4 | Pycha  | Slash |         24 |         −8 |      2 |           +5 |    4 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (najpierw sojuszników)  
Jeśli wśród celów ataku jest sojusznik: obrażenia +30%  
  
[Przed atakiem] Jeśli [Oddech] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Oddech] 5, [Oddech] (licznik +5)  
- Ten efekt nie może przełamać ani zabić  
  
[Po ataku] Jeśli cel zginął, zyskuje na następną turę: [Głęboki Wdech] 2 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:  
- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Oddech] 2, [Oddech] (licznik +2)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 4 (1 raz na turę)

*Od ulepszenia 3:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (najpierw sojuszników)  
Jeśli wśród celów ataku jest sojusznik: obrażenia +30%  
  
[Przed atakiem] Jeśli [Oddech] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Oddech] 5, [Oddech] (licznik +5)  
- Ten efekt nie może przełamać ani zabić  
- Za każdego sojusznika wśród celów ataku zyskuje: [Oddech] 1 (maks. 2)  
  
[Po ataku] Jeśli cel zginął, zyskuje na następną turę: [Głęboki Wdech] 2 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:  
- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Oddech] 4, [Oddech] (licznik +2)  
- Odzyskuje połowę Poczytalności zużytej na tę umiejętność  
Moneta 2: Obrażenia krytyczne +(moc efektu [Oddech] + licznik efektu [Oddech])% (maks. 20%)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 4 (1 raz na turę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje najpierw cel z najniższym HP (najpierw sojuszników)  
Jeśli wśród celów ataku jest sojusznik: obrażenia +30%  
  
[Przed atakiem] Jeśli [Oddech] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Oddech] 5, [Oddech] (licznik +5)  
- Ten efekt nie może przełamać ani zabić  
- Za każdego sojusznika wśród celów ataku zyskuje: [Oddech] 2 (maks. 4)  
  
[Po ataku] Jeśli cel zginął, zyskuje na następną turę: [Głęboki Wdech] 3 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:  
- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Oddech] 4, [Oddech] (licznik +4)  
- Odzyskuje Poczytalność zużytą na tę umiejętność i zyskuje po 1 zasobie E.G.O każdego zużytego typu  
Moneta 2: Obrażenia krytyczne +(moc efektu [Oddech] + licznik efektu [Oddech])% (maks. 40%)  
Moneta 2: [Przy trafieniu] Zyskuje: [Głęboki Wdech] 7 (1 raz na turę)

#### Pasywka: Oddech

Na początku tury po użyciu tej umiejętności E.G.O zyskuje: [Nebulizer β] 1 (1 raz na turę)  
- Za zabicia wrogów tą umiejętnością zyskuje dodatkowo: [Nebulizer β] (liczba zabitych celów)  
- Za zabicia sojuszników tą umiejętnością zyskuje dodatkowo: [Nebulizer β] (liczba zabitych celów x 2)  
- Ta wartość kumuluje się przez całą walkę

### Wielki Trzytysięczny Świat
WAW · Motyl Splątanych Żywotów · Season 7: Kumo no ito · oti on akA

*E.G.O: Ryōshū*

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

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: [Oddech] (najwyższy rezonans) (maks. 7)  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: [Oddech] (maks. rezonans) (maks. 7)  
[Przed atakiem] [Oddech]: licznik +2  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu krytycznym] Moc ostatniej monety +3 (1 raz na umiejętność)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Obrażenia +1% za każde 10 pkt (moc [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 30%)  
Moneta 3: [Przy rzucie monetą] Moc monety +1 za każde 10 pkt (licznik [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 3)  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)  
- Jeśli cel ataku jest tylko 1, efekt działa 1,5 raza mocniej (w skupionej walce liczy się Korpus)

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: [Oddech] (maks. rezonans) (maks. 7)  
[Przed atakiem] [Oddech]: licznik +3  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu krytycznym] Moc ostatniej monety +5 (1 raz na umiejętność)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Obrażenia +1% za każde 10 pkt (moc [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 50%)  
Moneta 3: [Przy rzucie monetą] Moc monety +1 za każde 10 pkt (licznik [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 5)  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 198%)  
- Jeśli cel ataku jest tylko 1, efekt działa 2 razy mocniej (w skupionej walce liczy się Korpus)

#### Erozja: Wielki Trzytysięczny Świat

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         12 |         −4 |      3 |           +3 |    7 |
|          3 | Gniew  | Slash |         12 |         −3 |      3 |           +3 |    7 |
|          4 | Gniew  | Slash |         14 |         −3 |      3 |           +3 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zużywa do 20 pkt [Oddech] ponad 20; za każdy zużyty punkt [Oddech] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%  
[Przed atakiem] [Oddech]: licznik +3  
[Przed atakiem] Jeśli [Splątane Żywoty] wynosi 999: moc bazowa +1  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 10  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zużywa do 20 pkt [Oddech] ponad 20; za każdy zużyty punkt [Oddech] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%  
[Przed atakiem] [Oddech]: licznik +3  
[Przed atakiem] Jeśli [Splątane Żywoty] wynosi 999: moc bazowa +2  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 20  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu krytycznym] Obrażenia ostatniej monety +30% (1 raz na umiejętność)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Obrażenia +1% za każde 10 pkt (moc [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 30%)  
Moneta 3: [Przy rzucie monetą] Moc końcowa +1 za każde 10 pkt (licznik [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 3)  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)  
- Jeśli cel ataku jest tylko 1, efekt działa 1,5 raza mocniej (w skupionej walce liczy się Korpus)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Zużywa do 20 pkt [Oddech] ponad 20; za każdy zużyty punkt [Oddech] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%  
[Przed atakiem] [Oddech]: licznik +5  
[Przed atakiem] Jeśli [Splątane Żywoty] wynosi 999: moc bazowa +3  
[Przed atakiem] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)  
  
[Po ataku] Zyskuje: [Splątane Żywoty] 33  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu krytycznym] Obrażenia ostatniej monety +50% (1 raz na umiejętność)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Obrażenia krytyczne +30%  
Moneta 3: [Przy rzucie monetą] Obrażenia +1% za każde 10 pkt (moc [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 50%)  
Moneta 3: [Przy rzucie monetą] Moc końcowa +1 za każde 10 pkt (licznik [Oparzenie] + [Krwawienie] wszystkich celów) (maks. 5)  
Moneta 3: [Przy rzucie monetą] Zużywa cały efekt [Splątane Żywoty] na sobie; obrażenia za każde 5 zużytych punktów +1,25% (maks. 248%)  
- Jeśli cel ataku jest tylko 1, efekt działa 2 razy mocniej (w skupionej walce liczy się Korpus)

#### Pasywka: Trzy Ścieżki

Po ataku, jeśli wróg wpadł w stan przełamania lub zginął, zyskuje na następną turę: [Wzrost Obrażeń Krytycznych] 1 (maks. 3 razy na turę)
