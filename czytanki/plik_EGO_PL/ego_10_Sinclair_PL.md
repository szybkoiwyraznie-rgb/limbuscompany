# Limbus Company — Sinclair: E.G.O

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

| Karta                 | Podtytuł               |
| --------------------- | ---------------------- |
| Gałąź Drzewa Poznania | Bazowe E.G.O: Sinclair |
| Nadchodzący Dzień     | E.G.O: Sinclair        |
| Dożywotni Gulasz      | E.G.O: Sinclair        |
| Latarnia              | E.G.O: Sinclair        |
| 9:2                   | E.G.O: Sinclair        |
| Głuche Zawodzenie     | E.G.O: Sinclair        |
| Gwóźdź Klątwy         | E.G.O: Sinclair        |
| Łzy Skażonej Krwi     | E.G.O: Sinclair        |
| Harmony               | E.G.O: Sinclair        |

## Karty

### Gałąź Drzewa Poznania
ZAYIN · Standard

*Bazowe E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gdybym mógł odciąć to własnymi rękami…

#### Przebudzenie: Gałąź Drzewa Poznania

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         10 |        +15 |      1 |           +3 |    1 |
|          3 | Obżarstwo | Slash |         14 |        +15 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 6  
Moneta 1: [Przy trafieniu] Traci 10 pkt Poczytalności

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 12  
Moneta 1: [Przy trafieniu orłem] Traci 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu reszką] Odzyskuje 10 pkt Poczytalności

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 12  
Moneta 1: [Przy trafieniu orłem] Traci 10 Poczytalności. Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu reszką] Odzyskuje 10 pkt Poczytalności. Zyskuje na następną turę: Ochrona 1

#### Pasywka: Niestabilność

Jeśli przy trafieniu moneta pokaże inną stronę niż poprzednia w tej umiejętności: Poczytalność -5, w tej turze zyskuje Wzrost Obrażeń 1 (maks. 3 razy na turę)

### Nadchodzący Dzień
TETH · Kalendarz Zagłady · Season 1: Orientation

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zmiażdżę cię…
- **Erozja E.G.O:** I ty stań się żywą ofiarą.

#### Przebudzenie: Nadchodzący Dzień

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −8 |      1 |           +1 |    1 |
|          3 | Gniew  | Hit |         28 |         −8 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Obrażenia +10%, gdy HP celu jest poniżej 25%  
Moneta 1: [Po zabiciu wroga] Każdy sojusznik odzyskuje HP równe 10% swoich maks. HP

*Od ulepszenia 3:* Obrażenia +20%, gdy HP celu jest poniżej 25%  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Po zabiciu wroga] Każdy sojusznik odzyskuje HP równe 15% swoich maks. HP

*Od ulepszenia 4:* Obrażenia +40%, gdy HP celu jest poniżej 25%  
Moneta 1: [Po zabiciu wroga] Zyskuje na następną turę: Wzrost Mocy Ataku 1  
Moneta 1: [Po zabiciu wroga] Każdy sojusznik odzyskuje HP równe 15% swoich maks. HP

#### Erozja: Nadchodzący Dzień

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         24 |         −8 |      1 |           +1 |    1 |
|          3 | Gniew  | Hit |         28 |         −8 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +15%, gdy HP celu jest poniżej 25%  
Moneta 1: [Gdy wróg przeżyje] Zyskuje na następną turę: Krwawienie 10

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +25%, gdy HP celu jest poniżej 25%  
Moneta 1: [Gdy wróg przeżyje] Zyskuje na następną turę: Krwawienie 10  
Moneta 1: [Gdy wróg przeżyje] Zyskuje na następną turę: Wzrost Mocy Ataku 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +50%, gdy HP celu jest poniżej 25%  
Moneta 1: [Gdy wróg przeżyje] Zyskuje na następną turę: Krwawienie 10  
Moneta 1: [Gdy wróg przeżyje] Zyskuje na następną turę: Wzrost Mocy Ataku 3

#### Pasywka: Żywa ofiara

Po zabiciu wroga umiejętnością ataku lub Kontrą zyskuje 5 zasobów E.G.O typu tej umiejętności

### Dożywotni Gulasz
TETH · Basilisoup · Season 1: Orientation [Hell’s Chicken]

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto o-ostateczny…! Uch, uaaa…
- **Erozja E.G.O:** Uff… trawienie… zakończone…

#### Przebudzenie: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         16 |         −8 |      1 |           −2 |    3 |
|          3 | Żądza  | Hit |         18 |         −8 |      1 |           −2 |    3 |
|          4 | Żądza  | Hit |         18 |         −8 |      1 |           −2 |    7 |
|          5 | Żądza  | Hit |         24 |         −8 |      1 |           −2 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP  
Obrażenia zadawane sojusznikowi to zawsze 0  
Moneta 1: [Przy trafieniu orłem] Sojuszniczy cel odzyskuje HP równe 5% maks. HP tej jednostki  
Moneta 1: [Przy trafieniu reszką] Nakłada: Oparzenie 7. Na sojusznika nakłada na następną turę: Przyspieszenie 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP  
Obrażenia zadawane sojusznikowi to zawsze 0  
Moneta 1: [Przy trafieniu orłem] Sojuszniczy cel odzyskuje HP równe 10% maks. HP tej jednostki  
Moneta 1: [Przy trafieniu reszką] Nakłada: Oparzenie 7. Na sojusznika nakłada na następną turę: Przyrost Zasobów E.G.O + 1, Przyspieszenie 2

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP  
Obrażenia zadawane sojusznikowi to zawsze 0  
Moneta 1: [Przy trafieniu orłem] Sojuszniczy cel odzyskuje HP równe 10% maks. HP tej jednostki  
Moneta 1: [Przy trafieniu reszką] Nakłada: Oparzenie 7. Na sojusznika nakłada na następną turę: Przyrost Zasobów E.G.O + 1, Przyspieszenie 2

*Od ulepszenia 5:* [Na oślep]  
Atakuje cel z obecnie najniższym HP  
Koszt zasobów E.G.O Obżarstwa tej umiejętności zmienia się na 0  
Sojusznik zawsze otrzymuje 0 obrażeń i nie używa umiejętności obronnych (także podejmujących starcie)  
[Po przegranym starciu] Moc bazowa -8  
[Po ataku] Po trafieniu sojusznika odzyskuje Poczytalność równą liczbie sojuszników wskazanych jako cel  
[Po ataku] Odzyskuje HP równe (5 x liczba wskazanych sojuszników)% maks. HP (min. 5%, maks. 20%)  
[Po ataku] Zyskuje na następną turę: [Przyrost Zasobów E.G.O +] 1, [Przyspieszenie] 2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Jeśli cel to sojusznik,  
Moneta 1: - Cel odzyskuje HP: (5 x liczba wskazanych sojuszników)% maks. HP tej jednostki (maks. 20%)  
Moneta 1: - Nakłada na następną turę: [Przyrost Zasobów E.G.O +] 1, [Przyspieszenie] 2  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Oparzenie] 7

#### Erozja: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         20 |        −12 |      1 |           +1 |    3 |
|          3 | Żądza  | Hit |         24 |        −12 |      1 |           +1 |    3 |
|          5 | Żądza  | Hit |         28 |        −12 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP  
  
[Przed atakiem] Zużywa 3 losowe zasoby E.G.O: obrażenia +10%  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP  
  
[Przed atakiem] Zużywa 3 losowe zasoby E.G.O: obrażenia +20%  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP  
  
[Przed atakiem] Zużywa 3 losowe zasoby E.G.O: obrażenia +30%  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +2)

*Od ulepszenia 5:* [Na oślep]  
Atakuje cel z obecnie najniższym HP  
Koszt zasobów E.G.O Obżarstwa tej umiejętności zmienia się na 0  
[Po przegranym starciu] Moc bazowa -12  
[Przed atakiem] Obrażenia +15% za każde 4 pkt sumy mocy [Oparzenie] wszystkich celów ataku (maks. 60%)  
[Przed atakiem] Zużywa do 3 zasobów E.G.O, których ma najwięcej; obrażenia +10% za każdy zużyty (maks. 30%)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +2)  
Moneta 1: [Przy trafieniu całą monetą] Jeśli umiejętność zużyła zasoby E.G.O: obrażenia typu Żądza równe 50% obrażeń końcowych tej monety

#### Pasywka: Wytrysk gulaszu

Po trafieniu reszką, gdy cel to wróg, nakłada: Oparzenie 1

#### Pasywka: Wytrysk gulaszu (wersja rozszerzona)

*Skrót: Po trafieniu reszką nakłada [Oparzenie], zmienia Poczytalność lub zwiększa obrażenia*

Po trafieniu reszką, gdy cel to wróg, nakłada: [Oparzenie] 1  
  
Przy bazowej umiejętności ataku nakładającej moc lub licznik efektu [Oparzenie]  
  
- Moneta dodatnia  
· Poczytalność poniżej 40: odzyskuje 4 pkt Poczytalności  
· Poczytalność 40 lub więcej: obrażenia +10%  
  
- Moneta ujemna  
· Poczytalność powyżej -25: traci 4 pkt (nie spadnie przez to poniżej -40)  
· Poczytalność -25 lub mniej: obrażenia +10%

### Latarnia
HE · Wróżkowa Latarnia · Standard

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zetnę pana… razem z drzewami.
- **Erozja E.G.O:** Wchodząc do lasu… trzeba było uważać!

#### Przebudzenie: Latarnia

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         18 |         +6 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 3  
Moneta 1: [Przy trafieniu] 2 sojuszników z najniższym procentem HP odzyskuje 10% maks. HP.

*Od ulepszenia 3:* [Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Rozerwanie 3  
Moneta 1: [Przy trafieniu] 2 sojuszników z najniższym procentem HP odzyskuje 12% maks. HP.

*Od ulepszenia 4:* [Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +2  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 1: [Przy trafieniu] 2 sojuszników z najniższym procentem HP odzyskuje 15% maks. HP.

#### Erozja: Latarnia

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         30 |        −12 |      1 |           +1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najwyższym HP  
Moneta 1: [Przy trafieniu reszką] Nakłada: Rozerwanie (licznik +2)  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 30% zadanych obrażeń

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najwyższym HP  
[Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +1  
Moneta 1: [Przy trafieniu reszką] Nakłada: Rozerwanie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 3  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najwyższym HP  
[Przed atakiem] Jeśli własne HP jest poniżej 50%: waga ataku +2  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: Spadek Poziomu Obrony 5  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Pasywka: Wróżkowa przynęta

Po zabiciu na początku walki celu, którego główny cel to ta jednostka, odzyskuje HP równe (3 + pełny rezonans Obżarstwa)% maks. HP

### 9:2
HE · Prorok ze Skóry · Season 3: Bon Voyage

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tu jest też zapisana twoja słabość… O, tutaj!
- **Erozja E.G.O:** Zguba, zagłada, zguba…! @#()*!%&#@&(!*)

#### Przebudzenie: 9:2

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         26 |        −10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 4  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* [Przed atakiem] Jeśli (rezonans Żądzy) wynosi co najmniej 4: waga ataku +1  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 4  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 4:* [Przed atakiem] Przy rezonansie Żądzy 4+: waga ataku +1  
[Przed atakiem] Przy najwyższym pełnym rezonansie Żądzy 4+: jeszcze +1  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 4  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu reszką] Jeśli [Oparzenie] celu to co najmniej 10, nakłada na następną turę: Spadek Mocy Ataku 1, Spadek Mocy Obrony 1

#### Erozja: 9:2

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         33 |        −16 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli (rezonans Żądzy) wynosi co najmniej 4: waga ataku +1  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu reszką] Jeśli [Oparzenie] celu to co najmniej 10, nakłada na następną turę: Podatność na Żądzę 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy rezonansie Żądzy 4+: waga ataku +1  
[Przed atakiem] Przy najwyższym pełnym rezonansie Żądzy 4+: jeszcze +1  
Moneta 1: [Przy trafieniu] Jeśli cel nie ma efektu [Oparzenie]: nakłada Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu reszką] Jeśli [Oparzenie] celu to co najmniej 10, nakłada na następną turę: Podatność na Żądzę 2

#### Pasywka: Proroctwo zguby

Trafienie orłem umiejętnością typu Żądza zadaje 4 pkt obrażeń Poczytalności tej jednostce i celowi.  
(Cele bez Poczytalności nie otrzymują tych obrażeń)  
Po zabiciu umiejętnością typu Żądza zyskuje 5 zasobów E.G.O Żądzy

### Głuche Zawodzenie
ZAYIN · Zapłakana Ropucha · Standard

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Gdybym mógł zebrać cały smutek i wszystkie łzy, i wypłakać je za nich…

#### Przebudzenie: Głuche Zawodzenie

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         16 |         +8 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Jeśli najwyższy rezonans to co najmniej 4: waga ataku +1  
Moneta 1: [Po ataku] Ta jednostka i 1 sojusznik z najmniejszym HP zyskują Tarczę równą 10% maks. HP tej jednostki i efekt: [Bulgoczący Bąbel] 2  
Moneta 1: - Przy najwyższym rezonansie 4 lub wyższym: liczba obdarowanych +1  
Moneta 1: - Jeśli cel ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3

*Od ulepszenia 3:* [Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Po ataku] Ta jednostka i sojusznicy z najmniejszym HP w liczbie 1+(najwyższy rezonans-2) zyskują Tarczę równą 14% maks. HP tej jednostki i efekt: [Bulgoczący Bąbel] 2 (maks. liczba bez tej jednostki: 3)  
Moneta 1: - Jeśli cel ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3

*Od ulepszenia 4:* [Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
Moneta 1: [Po ataku] Ta jednostka i sojusznicy z najmniejszym HP w liczbie 1+(najwyższy rezonans-2) zyskują Tarczę równą 20% maks. HP tej jednostki i efekt: [Bulgoczący Bąbel] 2 (maks. liczba bez tej jednostki: 3)  
Moneta 1: - Jeśli cel ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3

#### Erozja: Głuche Zawodzenie

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         24 |         −8 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli najwyższy rezonans to co najmniej 4: waga ataku +1  
[Przed atakiem] W następnej turze [Prowokacja] tego slotu +5  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 1: [Po ataku] Zyskuje Tarczę równą (15 + najwyższy rezonans x 2,5)% maks. HP i efekt: [Bulgoczący Bąbel] 2. (maks. 25%)  
Moneta 1: - Jeśli ta jednostka ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
[Przed atakiem] W nast. turze [Prowokacja] slotu +10  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2  
Moneta 1: [Po ataku] Tarcza: (18 + najwyższy rezonans x 3)% maks. HP oraz [Bulgoczący Bąbel] 2. (maks. 30%)  
Moneta 1: - Jeśli ta jednostka ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
[Przed atakiem] W następnej turze [Prowokacja] tego slotu +10  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 2, [Zatonięcie] (licznik +3)  
Moneta 1: [Po ataku] Tarcza: (20 + najwyższy rezonans x 5)% maks. HP oraz [Bulgoczący Bąbel] 2. (maks. 40%)  
Moneta 1: - Jeśli ta jednostka ma już [Bulgoczący Bąbel]: wartość [Bulgoczący Bąbel] zmienia się na 2  
Moneta 1: - Przy najwyższym pełnym rezonansie Przygnębienia 4 lub wyższym: ta umiejętność daje [Bulgoczący Bąbel] o wartości 3  
Moneta 1: - Przy rezonansie Przygnębienia 4 lub wyższym zyskuje dodatkowo Tarczę równą 10% maks. HP

#### Pasywka: Film łzowy

Jeśli na początku tury ma Tarczę, zyskuje: [Ochrona] 1  
Jeśli ma efekt [Bulgoczący Bąbel], zyskuje dodatkowo: [Ochrona] 1

### Gwóźdź Klątwy
TETH · Obolały Miś · Season 5: Oblivion

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Niech pan też da się przebić. I poczuje, jak to jest, gdy ktoś rzuca na pana klątwę…
- **Erozja E.G.O:** Rozdarłem! To teraz trzeba zszyć! Hi, hi… Chodź tu!

#### Przebudzenie: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |          7 |         +6 |      2 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |          9 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, po czym [Klątwa] -2  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
- Za każde 3 negatywne efekty celu (poza [Klątwa] i [Gwoździe]) dodatkowo: [Klątwa] 1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 2

*Od ulepszenia 3:* [Przed atakiem] Przy rezonansie Zazdrości 4 lub wyższym (z nią): waga ataku +1  
[Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, po czym [Klątwa] -2  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
- Za każde 3 negatywne efekty celu (poza [Klątwa] i [Gwoździe]) dodatkowo: [Klątwa] 1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 3  
Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę: [Spętanie] 2 (1 raz na turę)

*Od ulepszenia 4:* [Przed atakiem] Waga ataku +1 za każde 3 pkt rezonansu z tą umiejętnością (maks. 2)  
[Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, po czym [Klątwa] -2  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
- Za każde 2 negatywne efekty celu (poza [Klątwa] i [Gwoździe]) dodatkowo: [Klątwa] 1 (maks. 2)  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 3  
Moneta 2: [Przy trafieniu] Przy [Klątwa] celu 4+, nakłada: [Spadek Siły Starcia] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę: [Spętanie] 2 (1 raz na turę)

#### Erozja: Gwóźdź Klątwy

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |         −6 |      2 |           +2 |    3 |
|          4 | Zazdrość | Penetrate |         25 |         −6 |      2 |           +2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, po czym [Klątwa] -2  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, potem [Klątwa] -2  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 3  
Moneta 2: [Przy trafieniu reszką] Nakłada na następną turę: [Spętanie] 2 (1 raz na turę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Jeśli cel ma efekt [Klątwa]: natychmiast wywołuje go 2 razy, potem [Klątwa] -2  
Moneta 1: [Przy trafieniu reszką] Nakłada: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Gwoździe] 3  
Moneta 2: [Przy trafieniu] Przy rezonansie Zazdrości 4+ (z nią) nakłada: [Spadek Siły Starcia] 1 (1 raz na turę)  
Moneta 2: [Przy trafieniu reszką] Nakłada na następną turę: [Spętanie] 2 (1 raz na turę)  
Moneta 2: [Przy trafieniu reszką] Nakłada na następną turę: [Spadek Poziomu Obrony] 2 (1 raz na turę)

#### Pasywka: Przywarta skóra

Jeśli na początku walki ma negatywny efekt, zyskuje: [Wzrost Siły Starcia] 1, [Wzrost Mocy Obrony] 1  
- Za każde 3 negatywne efekty na sobie zyskuje: [Ochrona] 1 (maks. 2)

### Łzy Skażonej Krwi
WAW · Yinglong · Season 6: Zàng Huā Yín

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Choć do nieba już nie wstąpię… żeby pana objąć - w dół, bez końca.
- **Erozja E.G.O:** Za pańskie grzechy… ta ziemia nie wymierzy kary. Proszę zamknąć oczy i przyjąć karę, jaką nakazało niebo.

#### Przebudzenie: Łzy Skażonej Krwi [汚血泣淚]

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |          8 |         +6 |      2 |           +0 |    5 |

*Od ulepszenia 1:* [Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa) (maks. 5)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

*Od ulepszenia 3:* Jeśli [Szpila Grzebiąca Kwiaty] na sobie to co najmniej 6: moc monety +1  
[Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa) (maks. 5)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

*Od ulepszenia 4:* Moc monety +1 za każde 6 pkt efektu [Szpila Grzebiąca Kwiaty] na sobie (maks. 3)  
[Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa) (maks. 5)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 2: Obrażenia +1% za każde 2% utraconego HP (maks. 40%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

#### Erozja: Łzy Skażonej Krwi [汚血泣淚]

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         20 |         −8 |      2 |           +2 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa+4) (maks. 10)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 2  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli [Szpila Grzebiąca Kwiaty] na sobie to co najmniej 10: moc bazowa +1  
[Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa+4) (maks. 10)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moc bazowa +1 za każde 10 pkt efektu [Szpila Grzebiąca Kwiaty] na sobie (maks. 2)  
[Na początku walki] Zyskuje: [Odmowa]  
[Przed atakiem] Zyskuje: [Szpila Grzebiąca Kwiaty] (rezonans Obżarstwa+4) (maks. 10)  
[Przed atakiem] Otrzymuje obrażenia HP równe ([Szpila Grzebiąca Kwiaty] x 2)  
- Jeśli HP spadnie tak do progu przełamania, przełamanie nie następuje, a progi powyżej obecnego HP znikają  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +1)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3  
Moneta 2: Obrażenia +1% za każde 2% utraconego HP (maks. 40%)  
Moneta 2: [Przy trafieniu] Jeśli HP jest poniżej 30% maks. lub wartość [Szpila Grzebiąca Kwiaty] wynosi 20: ponowne użycie monety (1 raz na umiejętność)  
Moneta 2: [Ponowne użycie: trafienie] Zużywa całe własne HP: obrażenia tej monety +20% (1 raz na turę)

#### Pasywka: Płacz łzami [泣淚]

- Jeśli na koniec tury ma w tej turze negatywny efekt lub spadło jej HP albo Poczytalność, odzyskuje 5 pkt Poczytalności.  
- Po śmierci sojusznika lub własnej nakłada na następną turę na wszystkich wrogów: [Podatność] 1 (1 raz na turę)

### Harmony
HE · Śpiewająca Maszyna · Walpurgisnacht - VIII

*E.G.O: Sinclair*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Proszę chwilę wytrzymać, choć boli…! Zapewniam, nic nie tworzy tak wspaniałej muzyki jak człowiek… nic!
- **Aktywacja E.G.O:** Proszę chwilę wytrzymać, choć boli…!
- **Aktywacja E.G.O:** Zapewniam, nic nie tworzy tak wspaniałej muzyki jak człowiek… nic!
- **Erozja E.G.O:** Bliżej, jeszcze trochę… Ha, ha, tak! Akord nonowy z tego krzyku! Najwspanialsza… harmonia.
- **Erozja E.G.O:** Bliżej, jeszcze trochę…
- **Erozja E.G.O:** Ha, ha, tak! Akord nonowy z tego krzyku!
- **Erozja E.G.O:** Najwspanialsza… harmonia.

#### Przebudzenie: Harmony

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |          6 |         +2 |      3 |           +2 |    3 |

*Od ulepszenia 1:* Siła starcia +1 za każde 2 pkt sumy efektów [Krwawienie] i [Oparzenie] głównego celu (maks. 6)  
Obrażenia rosną o procent utraconego HP (maks. 10%)  
Obrażenia zadawane celom pobocznym -50%  
[Po zabiciu celu] Wszyscy sojusznicy zyskują na następną turę: [Rytm] 2 (1 raz na umiejętność)  
[Po ataku] (1 + najwyższy rezonans) innych sojuszników o najniższej Poczytalności odzyskuje 8 pkt (maks. 4)  
[Po ataku] Przez 2 tury na koniec walki Poczytalność -8  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Przy trafieniu orłem] Jeśli własne HP to co najmniej 10%, otrzymuje 4~8 pkt obrażeń HP (1 raz na monetę)  
- Potem ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] 1 losowy sojusznik zyskuje na następną turę: [Rytm] 1 (1 raz na monetę)

*Od ulepszenia 3:* Siła starcia +1 za 2 pkt sumy [Krwawienie] i [Oparzenie] głównego celu (maks. 8)  
Obrażenia rosną o % utraconego HP (maks. 15%)  
Obrażenia dla celów pobocznych -50%  
[Po zabiciu celu] Sojusznicy na nast. turę zyskują: [Rytm] 2 (1 raz na umiejętność)  
[Po ataku] (1 + najwyższy rezonans) innych o najniższej Poczytalności: odzyskują 10 (maks. 4)  
[Po ataku] Przez 2 tury na koniec walki Poczytalność -8  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Przy trafieniu orłem] Jeśli własne HP to co najmniej 10%, otrzymuje 4~8 pkt obrażeń HP (1 raz na monetę)  
- Potem ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Losowy sojusznik zyskuje na nast. turę: [Rytm] 1 ~ 2 (raz na monetę)

*Od ulepszenia 4:* Siła starcia +1 za 2 pkt sumy [Krwawienie] i [Oparzenie] głównego celu (maks. 10)  
Obrażenia rosną o % utraconego HP (maks. 20%)  
Obrażenia dla celów pobocznych -50%  
[Po zabiciu celu] Sojusznicy na nast. turę zyskują: [Rytm] 2 (1 raz na umiejętność)  
[Po ataku] (1 + najwyższy rezonans) innych o najniższej Poczytalności: odzyskują 12 (maks. 4)  
[Po ataku] Przez 2 tury na koniec walki Poczytalność -8  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Przy trafieniu orłem] Jeśli własne HP to co najmniej 10%, otrzymuje 4~8 pkt obrażeń HP (1 raz na monetę)  
- Potem ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Losowy sojusznik zyskuje na nast. turę: [Rytm] 1 ~ 3 (raz na monetę)

#### Erozja: Harmony

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Slash |         14 |         −2 |      3 |           +4 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 2 pkt sumy efektów [Krwawienie] i [Oparzenie] głównego celu (maks. 6)  
Obrażenia rosną o procent utraconego HP (maks. 10%)  
Obrażenia zadawane celom pobocznym -50%  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
[Po ataku] 4 sojuszników o najniższej Poczytalności odzyskuje 10 pkt  
[Po ataku] Wszyscy sojusznicy zyskują na następną turę: [Rytm] 2, [Wzrost Obrażeń od Gniewu] 1, [Wzrost Obrażeń od Żądzy] 1, [Wzrost Obrażeń od Zazdrości] 1, [Podatność] 1  
- Po zabiciu celu ten efekt działa jeszcze raz  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli własne HP to co najmniej 10%, otrzymuje 10~20 pkt obrażeń HP (1 raz na monetę)  
- Potem, jeśli suma zużytego tak HP jest poniżej 50, ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] 1 losowy sojusznik zyskuje na następną turę: [Rytm] 1 (1 raz na monetę)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 2 pkt sumy efektów [Krwawienie] i [Oparzenie] głównego celu (maks. 8)  
Obrażenia rosną o procent utraconego HP (maks. 15%)  
Obrażenia zadawane celom pobocznym -50%  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
[Po ataku] 4 sojuszników o najniższej Poczytalności odzyskuje 12 pkt  
[Po ataku] Wszyscy sojusznicy zyskują na następną turę: [Rytm] 2, [Wzrost Obrażeń od Gniewu] 1, [Wzrost Obrażeń od Żądzy] 1, [Wzrost Obrażeń od Zazdrości] 1, [Podatność] 1  
- Po zabiciu celu ten efekt działa jeszcze raz  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli własne HP to co najmniej 10%, otrzymuje 10~20 pkt obrażeń HP (1 raz na monetę)  
- Potem, jeśli suma zużytego tak HP jest poniżej 50, ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Losowy sojusznik zyskuje na nast. turę: [Rytm] 1 ~ 2 (raz na monetę)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Siła starcia +1 za każde 2 pkt sumy efektów [Krwawienie] i [Oparzenie] głównego celu (maks. 10)  
Obrażenia rosną o procent utraconego HP (maks. 20%)  
Obrażenia zadawane celom pobocznym -50%  
[Przed atakiem] Waga ataku +(najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -6)  
[Po ataku] 4 sojuszników o najniższej Poczytalności odzyskuje 15 pkt  
[Po ataku] Wszyscy sojusznicy zyskują na następną turę: [Rytm] 2, [Wzrost Obrażeń od Gniewu] 1, [Wzrost Obrażeń od Żądzy] 1, [Wzrost Obrażeń od Zazdrości] 1, [Podatność] 1  
- Po zabiciu celu ten efekt działa jeszcze raz  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Oparzenie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Jeśli własne HP to co najmniej 10%, otrzymuje 10~20 pkt obrażeń HP (1 raz na monetę)  
- Potem, jeśli suma zużytego tak HP jest poniżej 50, ponowne użycie monety (maks. 4 razy na umiejętność)  
- Ten efekt nie przełamuje ani nie obniża HP poniżej 1  
Moneta 3: [Przy trafieniu] Nakłada: [Oparzenie] 1  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Przy trafieniu] Losowy sojusznik zyskuje na nast. turę: [Rytm] 1 ~ 3 (raz na monetę)

#### Pasywka: To… był naprawdę rytm

Na początku tury zyskuje: [Rytm] 2  
  
Po zabiciu celu odzyskuje HP równe 5% maks. HP i 5 pkt Poczytalności (1 raz na turę)  
- Po zabiciu umiejętnością E.G.O - Harmony ten efekt jest podwojony  
  
Jeśli Poczytalność spadła w tej turze, na koniec tury odzyskuje (4 + suma mocy [Oparzenie] i [Krwawienie] wszystkich wrogów / 10) pkt Poczytalności (maks. 10, w dół)
