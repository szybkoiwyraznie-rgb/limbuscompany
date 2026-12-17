# Limbus Company — Meursault: E.G.O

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

| Karta                  | Podtytuł                         |
| ---------------------- | -------------------------------- |
| Cudze Łańcuchy         | Podstawowe E.G.O Meursaulta      |
| Cios bez Piątej Klepki | Wyłączny Sprzęt E.G.O Meursaulta |
| Egzekucja              | Wyłączny Sprzęt E.G.O Meursaulta |
| Capote                 | Wyłączny Sprzęt E.G.O Meursaulta |
| Żal                    | Wyłączny Sprzęt E.G.O Meursaulta |
| Elektryczny Wrzask     | Wyłączny Sprzęt E.G.O Meursaulta |
| Pragnienie-Mircalla    | Wyłączny Sprzęt E.G.O Meursaulta |
| Przeszłość na Przemiał | Wyłączny Sprzęt E.G.O Meursaulta |
| Ostrze Spowite Cieniem | Wyłączny Sprzęt E.G.O Meursaulta |
| Dziura                 | Wyłączny Sprzęt E.G.O Meursaulta |

## Karty

### Cudze Łańcuchy
ZAYIN · Standard

*Podstawowe E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Związałem przeciwnika. Na krótko obniży to jego skuteczność bojową, Kierowniku.
- **Aktywacja E.G.O:** Tak wiele rzeczy zaciska się wokół mnie…
- **Aktywacja E.G.O:** Choćby niezliczone spojrzenia bez końca mnie osaczały… ja chętnie…!

#### Przebudzenie: Cudze Łańcuchy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +3 |      1 |           −3 |    1 |
|          3 | Pycha  | Hit |         19 |         +3 |      1 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 3 Spętania  
Moneta 1: [Przy Trafieniu] zyskuje 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 2 Redukcji Mocy Ataku następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 2 Redukcji Mocy Ataku następnej tury

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 5 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 5 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 4 Redukcji Mocy Ataku następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 4 Redukcji Mocy Ataku następnej tury  
Moneta 1: [Trafienie Awersem] zyskuje 2 Ochrony następnej tury

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 5 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 4 Redukcji Mocy Ataku następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 3 Redukcji Mocy Ataku następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 2 Ochrony następnej tury

#### Wariant inscenizacyjny: Cudze Łańcuchy

*Wersja inscenizacyjna z karty „Cudze Łańcuchy” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +3 |      1 |           −3 |    1 |
|          3 | Pycha  | Hit |         19 |         +3 |      1 |           −3 |    1 |

Moneta 1: [Przy Trafieniu] nakłada 5 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 3 [Spętanie] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 4 [Spadek Mocy Ataku] następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 3 [Spadek Mocy Ataku] następnej tury  
Moneta 1: [Przy Trafieniu] zyskuje 2 [Ochrona] następnej tury

#### Pasywka: Odmowa osądu

Początek walki: przy 3+ Umiejętnościach skierowanych na tę jednostkę zyskuje 3 Ochrony

### Cios bez Piątej Klepki
TETH · Chcesz oberwać? Boleśnie? · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Eliminuję cel zgodnie z procedurą.
- **Erozja E.G.O:** Przeszkodę zmiażdżyć.

#### Przebudzenie: Cios bez Piątej Klepki

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         18 |         +4 |      1 |           +5 |    1 |
|          3 | Zazdrość | Hit |         23 |         +4 |      1 |           +5 |    1 |
|          4 | Zazdrość | Hit |         23 |         +4 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Koniec Ataku] zyskuje 3 Ochrony  
Moneta 1: [Trafienie Awersem] Nakłada 3 Paraliżu

*Od ulepszenia 3:* [Koniec Ataku] zyskuje 3 Ochrony  
[Koniec Ataku] zyskuje 1 Zabiegu następnej tury  
Moneta 1: [Trafienie Awersem] Nakłada 3 Paraliżu

#### Erozja: Cios bez Piątej Klepki

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         16 |         +8 |      1 |           +5 |    1 |
|          3 | Zazdrość | Hit |         21 |         +8 |      1 |           +5 |    1 |
|          4 | Zazdrość | Hit |         21 |         +8 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Koniec Ataku] zyskuje 2 Zabiegu następnej tury  
Moneta 1: [Trafienie Awersem] Nakłada 3 Paraliżu

*Od ulepszenia 3:* [Koniec Ataku] zyskuje 2 Zabiegu następnej tury  
Moneta 1: [Trafienie Awersem] Nakłada 3 Paraliżu  
Moneta 1: podnosi Próg Przełamania o wartość 30% zadanych obrażeń

#### Pasywka: Ostatnia modyfikacja

przy HP niższym niż 25% użycie Umiejętności E.G.O \<Cios bez Piątej Klepki> daje tej jednostce co turę 3 zwiększenia Mocy Umiejętności, Wytrzymałości i Szybkości, ale umiera ona po 3 turach

### Egzekucja
HE · Skribe Niebiańskiego Wykonawcy · Standard

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Będę się za ciebie modlił, a ty z pewnością pękniesz.
- **Erozja E.G.O:** Chociaż ty… mi nie przebaczaj.

#### Przebudzenie: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         20 |         +8 |      1 |           −1 |    1 |
|          3 | Lenistwo | Hit |         26 |         +8 |      1 |           −1 |    1 |
|          4 | Lenistwo | Hit |         26 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Koniec Ataku] leczy 2 innych sojuszników z najniższym HP o 15% Maks. HP  
Moneta 1: [Trafienie Awersem] Wybuch Drżenia

*Od ulepszenia 3:* [Koniec Ataku] leczy 2 innych sojuszników z najniższym HP o 30% Maks. HP; nakłada 2 Ochrony następnej tury  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

#### Erozja: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |         −8 |      1 |           −1 |    3 |
|          3 | Lenistwo | Hit |         34 |         −8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada 1 [Wrażliwość] i 2 zwiększenia zadawanych obrażeń następnej tury na 2 innych sojuszników z najniższym HP  
Moneta 1: [Trafienie Awersem] Wybuch Drżenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] nakłada 2 [Wrażliwość] i 3 zwiększenia zadawanych obrażeń następnej tury na 2 innych sojuszników z najniższym HP  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

#### Pasywka: Objawienie z niebios

po wygranej Walce lewym Umiejętnością Panelu Sterowania nakłada 1 [Wzrost Mocy Ataku] lub [Wzrost Mocy Obrony] na losowego sojusznika następnej tury

### Capote
HE · Spiżowy Byk · Season 2: Reminiscence

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Stój. Nie uciekniesz.
- **Erozja E.G.O:** Sam wezmę cię na rogi.

#### Przebudzenie: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         16 |        +15 |      1 |           +0 |    1 |
|          3 | Gniew  | Hit |         20 |        +15 |      1 |           +0 |    1 |
|          4 | Gniew  | Hit |         20 |        +25 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Koniec Ataku] zyskuje 1 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 4 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 3; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +1 Licznika [Oparzenie] na 5 losowych wrogów

*Od ulepszenia 3:* [Koniec Ataku] zyskuje 2 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 7 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] nakłada 2 Oparzenia na 5 losowych wrogów  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 2; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +2 Licznika [Oparzenie] na 5 losowych wrogów

*Od ulepszenia 4:* [Koniec Ataku] zyskuje 2 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 10 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] nakłada 3 Oparzenia na 5 losowych wrogów  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 2; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +3 Licznika [Oparzenie] na 5 losowych wrogów

#### Erozja: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         33 |        −15 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         37 |        −15 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         37 |        −15 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] zyskuje 1 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 6 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 3; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +2 Licznika [Oparzenie] na 5 losowych jednostek

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] zyskuje 2 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 10 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] nakłada 2 Oparzenia na 5 losowych jednostek  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 2; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +3 Licznika [Oparzenie] na 5 losowych jednostek

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Koniec Ataku] zyskuje 2 [Pośpiech], 1 zwiększenia Mocy Gniewu i 1 zwiększenia Mocy Uderzenia następnej tury  
Moneta 1: [Przy Trafieniu] nakłada 12 Oparzenia  
Moneta 1: [Przy Trafieniu] nakłada [Drżenie] w ilości równej [Oparzenie] celu  
Moneta 1: [Przy Trafieniu] nakłada 3 Oparzenia na 5 losowych jednostek  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia], po czym zmniejsza Licznik [Drżenie] o 2; jeżeli [Wybuch Drżenia] Przełamał cel, nakłada +4 Licznika [Oparzenie] na 5 losowych jednostek

#### Pasywka: Nieokiełznane wzburzenie

Początek walki: przy 2+ Umiejętnościach skierowanych na tę jednostkę Moc Bazowa Umiejętności tej jednostki +1; przy trafieniu nakłada 1 [Oparzenie] na atakującego (5 razy na turę)

### Żal
TETH · Porzucony Morderca · Walpurgisnacht - I

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ten kaftan jest stanowczo za słaby, by powstrzymać moją przemoc.
- **Erozja E.G.O:** Głowa… w metal… mózg… wygładza się… Koniec, początek. Koniec, początek!

#### Przebudzenie: Żal

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         20 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przed Atakiem] usuwa 1 losowy usuwalny negatywny efekt nałożony na tę jednostkę  
Moneta 1: [Przy Trafieniu] nakłada +2 Licznika [Drżenie]; nakłada dodatkowo (Absolutnego Rezonansu Gniewu / 3) Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] Wybuch Drżenia

*Od ulepszenia 3:* [Przed Atakiem] usuwa 1 losowy usuwalny negatywny efekt nałożony na tę jednostkę  
Moneta 1: [Przy Trafieniu] nakłada +2 Licznika [Drżenie]; nakłada dodatkowo (Absolutnego Rezonansu Gniewu / 3) Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia]  
jeżeli cel nie ma Progu Przełamania podczas [Wybuch Drżenia],  
zadaje obrażenia Gniewu równe (6 + 2x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania

*Od ulepszenia 4:* [Przed Atakiem] usuwa 2 losowe usuwalne negatywne efekty nałożone na tę jednostkę  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Drżenie]; nakłada dodatkowo (Absolutnego Rezonansu Gniewu / 3) Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia]  
jeżeli cel nie ma Progu Przełamania podczas [Wybuch Drżenia],  
zadaje obrażenia Gniewu równe (12 + 3x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania.

#### Erozja: Żal

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         30 |        −10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] jeżeli ta jednostka ma negatywny efekt, Waga Ataku +1  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia].  
podniesienie Progu Przełamania przez [Wybuch Drżenia] zwiększa się o 30% [Drżenie] celu.  
zmniejsza Licznik [Drżenie] o 1  
Moneta 1: [Koniec Ataku] zyskuje 3 [Spętanie] i 1 zwiększenia Mocy Uderzenia następnej tury.

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] jeżeli ta jednostka ma negatywny efekt, Waga Ataku +1  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia]  
podniesienie Progu Przełamania przez [Wybuch Drżenia] zwiększa się o 40% [Drżenie] celu.  
jeżeli cel nie ma Progu Przełamania podczas [Wybuch Drżenia],  
zadaje obrażenia Gniewu równe (6 + 2x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania  
zmniejsza Licznik [Drżenie] o 1  
Moneta 1: [Koniec Ataku] zyskuje 3 [Spętanie] i 1 zwiększenia Mocy Uderzenia następnej tury.

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] jeżeli ta jednostka ma negatywny efekt, Waga Ataku +2  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia]  
podniesienie Progu Przełamania przez [Wybuch Drżenia] zwiększa się o 50% [Drżenie] celu.  
jeżeli cel nie ma Progu Przełamania podczas [Wybuch Drżenia],  
zadaje obrażenia Gniewu równe (12 + 3x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania  
zmniejsza Licznik [Drżenie] o 1  
Moneta 1: [Koniec Ataku] zyskuje 3 [Spętanie] i 1 zwiększenia Mocy Uderzenia następnej tury.

#### Pasywka: Spętany gniew

Moc Bazowa lewej Umiejętności Panelu Sterowania tej jednostki -1, Moc Monety +2  
Początek tury: przy Szybkości 4- zyskuje 1 zwiększenia Mocy Uderzenia

### Elektryczny Wrzask
TETH · Śniąca Elektryczna Owca · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Została mi już tylko ta elektryczność… Kh, nawet ona…!

#### Przebudzenie: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |         +4 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje +8 Licznika [Ładunek]  
[Koniec Ataku] nakłada +8 Licznika [Ładunek] na 1 innego sojusznika z najniższym Licznikiem [Ładunek]  
- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

*Od ulepszenia 3:* [Przed Atakiem] zyskuje +8 Licznika [Ładunek]  
[Koniec Ataku] nakłada +8 Licznika [Ładunek] na 1 innego sojusznika z najniższym Licznikiem [Ładunek]  
- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. 4)  
- przy Absolutnym Rezonansie Zazdrości 4+ nakłada 1 [Wzrost Obrażeń Zazdrości] na tę jednostkę i objętych sojuszników  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

*Od ulepszenia 4:* [Przed Atakiem] zyskuje +12 Licznika [Ładunek]  
[Koniec Ataku] nakłada +8 Licznika [Ładunek] na 1 innego sojusznika z najniższym Licznikiem [Ładunek]  
- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. 5)  
- przy Absolutnym Rezonansie Zazdrości 4+ nakłada 1 [Wzrost Obrażeń Zazdrości] na tę jednostkę i objętych sojuszników  
- przy Absolutnym Rezonansie Zazdrości 6+ nakłada 1 [Wzrost Obrażeń Zazdrości] na tę jednostkę i objętych sojuszników  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

#### Erozja: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         28 |        −12 |      1 |           +3 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. 2)  
[Przed Atakiem] przy 10+ Licznika [Ładunek] zużywa do 20 Licznika [Ładunek], zadając +2% obrażeń za każdy 1 zużyty Licznik [Ładunek] (maks. 40%)  
Moneta 1: [Przy Trafieniu] nakłada 1 [Paraliż]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. 3)  
[Przed Atakiem] przy 10+ Licznika [Ładunek] zużywa do 20 Licznika [Ładunek], zadając +2,5% obrażeń za każdy 1 zużyty Licznik [Ładunek] (maks. 50%)  
Moneta 1: [Przy Trafieniu] nakłada 1 [Paraliż]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. 3)  
[Przed Atakiem] przy 10+ Licznika [Ładunek] efekty nakładane przy trafieniu są nakładane dwukrotnie  
[Przed Atakiem] przy 10+ Licznika [Ładunek] zużywa do 20 Licznika [Ładunek], zadając +3% obrażeń za każdy 1 zużyty Licznik [Ładunek] (maks. 60%)  
Moneta 1: [Przy Trafieniu] nakłada 1 [Paraliż]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Rozerwanie]

#### Pasywka: Przeciążone kable

Początek walki: przy Rezonansie 4+ zyskuje 2 [Wzrost Poziomu Ataku] i 2 [Wzrost Poziomu Obrony].  
jeżeli ten Rezonans był Rezonansem Zazdrości, nakłada powyższe efekty także na 2 sojuszników sąsiadujących z tą jednostką przy Panelu Sterowania

### Pragnienie-Mircalla
WAW · Czterysta Róż · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wykwitnij z krwi, piękny kwiecie. Chętnie cię posiądę!
- **Erozja E.G.O:** Za mało! To nie ugasi palącego pragnienia… Tamy… przerwać! Wbić korzenie!!!

#### Przebudzenie: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          5 |         +3 |      4 |           +0 |    1 |
|          3 | Żądza  | Penetrate |          5 |         +4 |      4 |           +0 |    1 |

*Od ulepszenia 1:* [Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])

*Od ulepszenia 3:* przy 6+ [Krwawienie] celu Moc Monety +1  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 1: [Przy Trafieniu] przy Absolutnym Rezonansie 4+ uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] przy Absolutnym Rezonansie 4+ uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia [Krwawienie] celu 1 + (Absolutny Rezonans / 2) razy. (maks. 3 razy, cel traci Liczniki [Krwawienie] równe liczbie uruchomień)

*Od ulepszenia 4:* Moc Monety +1 za każde 6 [Krwawienie] celu (maks. 2)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 1: [Przy Trafieniu] przy Absolutnym Rezonansie 4+ uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]  
Moneta 2: [Przy Trafieniu] przy Absolutnym Rezonansie 4+ uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +2 Licznika [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia [Krwawienie] celu 1 + (Absolutny Rezonans / 2) razy. (maks. 3 razy, cel traci Liczniki [Krwawienie] równe liczbie uruchomień)  
Moneta 4: [Przy Zabiciu] jeżeli zadane obrażenia przekroczyły pozostałe HP wroga, zadaje nadwyżkę jako obrażenia stałe, rozdzielane między wszystkich wrogów. (min. 1)

#### Erozja: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          6 |         +3 |      4 |           +3 |    1 |
|          3 | Żądza  | Penetrate |          6 |         +4 |      4 |           +3 |    1 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przy Użyciu] zużywa 10% Maks. HP tej jednostki, zadając wszystkim wrogom i sojusznikom obrażenia równe (zużyte HP / 2)  
- przy HP niższym niż 50% Maks. HP zamiast tego nakłada na wszystkich sojuszników 5 [Krwawienie] i uruchamia je 1 raz (cel traci 1 Licznik [Krwawienie]); leczy HP równe obrażeniom [Krwawienie] zadanym sojusznikom  
Moneta 1: [Przy Trafieniu] nakłada 2 [Krwawienie] na tę jednostkę i cel  
Moneta 2: [Przy Trafieniu] nakłada 2 [Krwawienie] na tę jednostkę i cel  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Klin Róży]  
Moneta 3: - jeżeli cel nie miał [Klin Róży], nakłada dodatkowo 4 Mocy [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia 1x [Krwawienie] celu (cel traci 1 Licznik [Krwawienie])

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy sumie 6+ ([Krwawienie] na tej jednostce + [Krwawienie] na celu) Moc Monety +1  
[Przy Użyciu] zużywa 10% Maks. HP tej jednostki, zadając wszystkim wrogom i sojusznikom obrażenia równe (zużyte HP / 2)  
- przy HP niższym niż 50% Maks. HP zamiast tego nakłada na wszystkich sojuszników 5 [Krwawienie] i uruchamia je 1 raz (cel traci 1 Licznik [Krwawienie]); leczy HP równe obrażeniom [Krwawienie] zadanym sojusznikom  
Moneta 1: [Przy Trafieniu] nakłada 3 [Krwawienie] na tę jednostkę i cel  
Moneta 2: [Przy Trafieniu] nakłada 3 [Krwawienie] na tę jednostkę i cel  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +1 Licznika [Klin Róży]  
Moneta 3: - jeżeli cel nie miał [Klin Róży], nakłada dodatkowo 4 Mocy [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia [Krwawienie] celu 1 + (Absolutny Rezonans / 2) razy. (maks. 3 razy, cel traci Liczniki [Krwawienie] równe liczbie uruchomień)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Monety +1 za każde 6 ([Krwawienie] na tej jednostce + [Krwawienie] na celu) (maks. 3)  
[Przy Użyciu] zużywa 10% Maks. HP tej jednostki, zadając wszystkim wrogom i sojusznikom obrażenia równe (zużyte HP / 2)  
- przy HP niższym niż 50% Maks. HP zamiast tego nakłada na wszystkich sojuszników 5 [Krwawienie] i uruchamia je 1 raz (cel traci 1 Licznik [Krwawienie]); leczy HP równe obrażeniom [Krwawienie] zadanym sojusznikom  
Moneta 1: [Przy Trafieniu] nakłada 3 [Krwawienie] na tę jednostkę i cel  
Moneta 1: [Przy Trafieniu] uruchamia 1x [Krwawienie] na tej jednostce i celu (obaj tracą 1 Licznik [Krwawienie])  
Moneta 2: [Przy Trafieniu] nakłada 3 [Krwawienie] na tę jednostkę i cel  
Moneta 2: [Przy Trafieniu] uruchamia 1x [Krwawienie] na tej jednostce i celu (obaj tracą 1 Licznik [Krwawienie])  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie po Wygranym Starciu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: [Przy Trafieniu] nakłada +2 Licznika [Klin Róży]  
Moneta 3: - jeżeli cel nie miał [Klin Róży], nakłada dodatkowo 4 Mocy [Klin Róży]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Trafienie po Wygranym Starciu] uruchamia [Krwawienie] celu 1 + (Absolutny Rezonans / 2) razy. (maks. 3 razy, cel traci Liczniki [Krwawienie] równe liczbie uruchomień)  
Moneta 4: [Przy Zabiciu] jeżeli zadane obrażenia przekroczyły pozostałe HP wroga, zadaje nadwyżkę jako obrażenia stałe, rozdzielane między wszystkich wrogów. (min. 1)

#### Pasywka: Okrutna uczta

przy zadawaniu lub otrzymywaniu obrażeń [Krwawienie] leczy HP równe obrażeniom [Krwawienie] (maks. 10 na turę)  
- przy uruchomieniu efektu Umiejętności/Monety nakładającej [Krwawienie], jeżeli cel ma [Klin Róży], nakłada na cel 1 [Krwawienie] (2 razy na turę)

### Przeszłość na Przemiał
WAW · Parowa Maszyna Transportowa · Season 6: Zàng Huā Yín [Czas Zabijania Czasu]

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zniesiono limit ciśnienia tłoka sprężania pary, obliczanie zaobserwowanego wektora czasu zakończone… Przekształcenie zgromadzonej przeszłości, wartość momentu utrzymana… Strzał.
- **Erozja E.G.O:** Sprężanie, sprężanie. Zignorować wsteczny przepływ pary… niemożliwe. Korozja przeszłości, korozja pamięci. Wsteczny przepływ czasu u użytkownika, kgh… Zrozumienie… niemożliwe…

#### Przebudzenie: Przeszłość na Przemiał

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          3 |         +3 |      4 |           +2 |    6 |
|          3 | Lenistwo | Hit |          4 |         +3 |      4 |           +2 |    6 |
|          4 | Lenistwo | Hit |          4 |         +4 |      4 |           +2 |    6 |

*Od ulepszenia 1:* [Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] przy Rezonansie Nieczułości o nieparzystej wartości w nieparzystych turach albo o parzystej wartości w parzystych turach odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości / 2) Licznika [Drżenie] (maks. 3)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Drżenie]  
Moneta 3: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 3:* [Przed Atakiem] przy 30+ ([Drżenie] + Licznik [Drżenie]) głównego celu Waga Ataku +1  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] przy Rezonansie Nieczułości o nieparzystej wartości w nieparzystych turach albo o parzystej wartości w parzystych turach odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości / 2) Licznika [Drżenie] (maks. 3)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 2: [Przy Trafieniu] nakłada 4 [Drżenie]  
Moneta 3: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 4:* [Przed Atakiem] przy 30+ ([Drżenie] + Licznik [Drżenie]) głównego celu Waga Ataku +1  
- przy 100+ zamiast tego Waga Ataku +3  
[Przed Atakiem] za każde 2 Absolutnego Rezonansu nakłada 1 [Drżenie] na wszystkie cele ataku tej jednostki (maks. 3)  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury  
[Koniec Ataku] leczy HP równe ([Zakumulowana Przeszłość] x 2)% Maks. HP tej jednostki  
[Koniec Ataku] przy Rezonansie Nieczułości o nieparzystej wartości w nieparzystych turach albo o parzystej wartości w parzystych turach odzyskuje 10 SP  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości / 2) Licznika [Drżenie] (maks. 3)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 2: [Przy Trafieniu] nakłada 4 [Drżenie]  
Moneta 3: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy Trafieniu] Wywołuje [Wybuch Drżenia]. Zmniejsza Licznik [Drżenie] celu o 1  
Moneta 4: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 50%+, uruchamia [Wybuch Drżenia] 1 raz.  
Moneta 4: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

#### Erozja: Przeszłość na Przemiał

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |        −12 |      1 |           +4 |    7 |
|          3 | Lenistwo | Hit |         30 |        −12 |      1 |           +4 |    7 |
|          4 | Lenistwo | Hit |         30 |        −10 |      1 |           +4 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +10% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
- jeżeli Absolutny Rezonans był Rezonansem Nieczułości, zamiast tego zadaje +20% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
[Przed Atakiem] przy Rezonansie Nieczułości o parzystej wartości w nieparzystych turach albo o nieparzystej wartości w parzystych turach zadaje +12% obrażeń  
Moneta 1: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości) Licznika [Drżenie] (maks. 6)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2  
Moneta 1: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +10% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
- jeżeli Absolutny Rezonans był Rezonansem Nieczułości, zamiast tego zadaje +20% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
[Przed Atakiem] przy 30+ ([Drżenie] + Licznik [Drżenie]) głównego celu Waga Ataku +2  
[Przed Atakiem] przy Rezonansie Nieczułości o parzystej wartości w nieparzystych turach albo o nieparzystej wartości w parzystych turach zadaje +12% obrażeń  
Moneta 1: [Początek Monety] ta Moneta zadaje +1% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości) Licznika [Drżenie] (maks. 6)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2  
Moneta 1: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
zadaje +10% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
- jeżeli Absolutny Rezonans był Rezonansem Nieczułości, zamiast tego zadaje +20% obrażeń za każde Absolutnego Rezonansu (maks. 100%)  
[Przed Atakiem] przy 30+ ([Drżenie] + Licznik [Drżenie]) głównego celu Waga Ataku +2  
[Przed Atakiem] przy Rezonansie Nieczułości o parzystej wartości w nieparzystych turach albo o nieparzystej wartości w parzystych turach zadaje +12% obrażeń  
[Koniec Ataku] leczy HP równe ([Zakumulowana Przeszłość] x 3)% Maks. HP tej jednostki  
Moneta 1: [Początek Monety] ta Moneta zadaje +2% obrażeń za każde 1 ([Drżenie] + Licznik [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy Trafieniu] nakłada 5 [Drżenie] i +2 Licznika [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada +(Rezonans Nieczułości) Licznika [Drżenie] (maks. 6)  
Moneta 1: [Przy Trafieniu] na głównym celu uruchamia [Splątanie Amplitudy] odpowiadający aktualnemu typowi [Drżenie] celu  
Moneta 1: [Przy Trafieniu] uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2  
Moneta 1: [Przy Trafieniu] jeżeli efekty tej Monety zwiększyły zadawane obrażenia o 100%+, uruchamia [Wybuch Drżenia] 2 razy, po czym zmniejsza Licznik [Drżenie] celu o 2

#### Pasywka: Metronom

Początek tury: w nieparzystych turach zyskuje 1 [Wzrost Obrażeń], w parzystych turach 1 [Ochrona]  
- nie kumuluje się z Prezentem E.G.O Metronom. (jeżeli ten Prezent jest w stanie wzmocnionym, najpierw odejmowane są jego wartości)  
- nie wpływa na instancje tego efektu nakładane na innych sojuszników  
  
przy użyciu Umiejętności E.G.O zyskuje 1 [Zakumulowana Przeszłość] następnej tury (1 raz na Encounter)  
- po tym zyskuje 1 [Zakumulowana Przeszłość] przy każdym kolejnym zakończeniu tury

### Ostrze Spowite Cieniem
HE · Geseundae · Season 7: Kumo no ito · oti on akA [Pamięć Doświadczeń]

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Pod tęsknym księżycem, cięcie w kark! Odbiorę ci ostatni dech!
- **Aktywacja E.G.O:** Pod tęsknym księżycem, cięcie w kark!
- **Aktywacja E.G.O:** Odbiorę ci ostatni dech!
- **Erozja E.G.O:** Ścięcie!

#### Przebudzenie: Ostrze Spowite Cieniem

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         12 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* pierwsze użycie w walce zużywa 15 mniej SP  
- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości  
Moc Walce +1 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 4, maks. 12%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +60% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +120% obrażeń głównemu celowi  
[Przed Atakiem] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Oddech]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 3:* pierwsze użycie w walce zużywa 15 mniej SP  
- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości  
Moc Walce +1 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 6, maks. 24%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +80% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +160% obrażeń głównemu celowi  
[Przed Atakiem] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Oddech]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 4:* pierwsze użycie w walce zużywa 15 mniej SP  
- jeżeli to Przywódca Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości  
Moc Walce +1 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 8, maks. 30%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +100% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje zamiast tego +200% obrażeń głównemu celowi  
[Przed Atakiem] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)  
[Przed Atakiem] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Oddech]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

#### Erozja: Ostrze Spowite Cieniem

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         13 |         −2 |      4 |           +4 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walce +2 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 8, maks. 12%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +60% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje 120% obrażeń głównemu celowi  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Przed Atakiem] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Oddech], 1 [Wzrost Obrażeń Cięcia] i 1 [Wrażliwość na Cięcie]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walce +2 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 12, maks. 24%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +80% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje +160% obrażeń głównemu celowi  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Przed Atakiem] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Oddech], 1 [Wzrost Obrażeń Cięcia] i 1 [Wrażliwość na Cięcie]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moc Walce +2 i zadaje +6% obrażeń za każde 4 [Oddech] na tej jednostce (odpowiednio maks. 16, maks. 30%)  
jeżeli ta jednostka zyskała [Trunek Pamięci] w tej walce, zadaje +100% obrażeń głównemu celowi  
- Przywódca Rodu Ostrza Meursault zadaje +200% obrażeń głównemu celowi  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -8)  
[Przed Atakiem] wszyscy wrogowie i sojusznicy zyskują +4 Licznika [Oddech], 1 [Wzrost Obrażeń Cięcia] i 1 [Wrażliwość na Cięcie]  
[Koniec Ataku] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP  
[Koniec Ataku] zyskuje 4 [Trunek Pamięci] następnej tury  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Końcowa +2 (1 raz na Monetę)  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2

#### Pasywka: Krople trunku na sztychu

[Efekt Stały - Wyłącznie dla Przywódcy Rodu Ostrza Meursaulta]  
  
przy trafieniu Podstawową Umiejętnością Ataku nakłada 2 [Krwawienie] na cel (1 raz na Umiejętność)  
  
ta Tożsamość liczy się jako Tożsamość nakładająca [Krwawienie] i [Oddech]  
- przez ten efekt Podstawowe Umiejętności tej jednostki liczą się jako Umiejętności nakładające [Krwawienie] i [Oddech]  
  
[Efekt Użycia]  
  
przy pokonaniu sojusznika zyskuje 1 [Trunek Pamięci] następnej tury  
- jeżeli pokonany sojusznik należy do Rodu Ostrza, zamiast tego zyskuje 2 [Trunek Pamięci]  
  
Początek tury: jeżeli ta jednostka ma [Trunek Pamięci], wchodzi w stan [Uraza]  
- Przywódca Rodu Ostrza Meursault zyskuje przy tym dodatkowo [Pochwa przesiąknięta żalem]  
  
Początek tury: jeżeli ta jednostka nie ma [Trunek Pamięci], wygasają następujące efekty: [Uraza], [Narastająca uraza] i [Pochwa przesiąknięta żalem]  
  
jeżeli ta jednostka ma [Trunek Pamięci] i otrzymuje obrażenia sprowadzające jej HP do 0, leczy HP równe (Licznik [Trunek Pamięci] x 25)% Maks. HP, po czym [Trunek Pamięci] wygasa (1 raz na walkę; ten efekt uruchamia się po Pasywach Tożsamości o podobnym działaniu)  
- w stanie Przełamania dochodzi do siebie (poza wymuszonym Przełamaniem)

### Dziura
WAW · Wydrążony Człowiek · Season 8: Punctum

*Wyłączny Sprzęt E.G.O Meursaulta*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jeden wystrzał. Ku ciemnej nocy w migoczącym polu widzenia… kula napotka spojrzenie Innego.
- **Aktywacja E.G.O:** Jeden wystrzał. Ku ciemnej nocy w migoczącym polu widzenia… kula,
- **Aktywacja E.G.O:** napotka spojrzenie Innego.
- **Erozja E.G.O:** En joue, lufa w stronę ludzkiej głowy.
- **Erozja E.G.O:** Kulę wymierzyć w plamę na słońcu,
- **Erozja E.G.O:** przeszyć w oślepiającym blasku.

#### Przebudzenie: Dziura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         10 |         +1 |      2 |           +3 |    7 |
|          3 | Pycha  | Penetrate |         12 |         +1 |      2 |           +3 |    7 |
|          4 | Pycha  | Penetrate |         12 |         +2 |      2 |           +3 |    7 |

*Od ulepszenia 1:* jeżeli cel ginie podczas trwania Umiejętności, wybiera jako cel jednostkę ataku z najniższym HP (w walkach skupionych rozpatrywane per Część)  
  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 5)  
Moc Walce +2 za każde [Popielaty Pocisk] na tej jednostce  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa (5 - posiadane [Popielaty Pocisk]) x 3 SP, zyskując [Popielaty Pocisk] do maksimum  
  
[Koniec Ataku] zyskuje 2 [Czarne Skrzydła]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ta Moneta trafia tylko główny cel  
Moneta 1: zużywa 1 [Popielaty Pocisk]  
Moneta 1: Zadaje +10% obrażeń przy trafieniu krytycznym  
Moneta 1: jeżeli to pierwsza Moneta,  
- zadaje +((Licznik [Ładunek] x 5)% obrażeń (maks. 100%)  
- przy trafieniu krytycznym +(Siła [Oddech] x Licznik [Oddech])% obrażeń (maks. 100%)  
- tylko dla tej Monety zmienia Odporność celu na Przebicie na Kruchość  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 1: [Koniec Ataku Tej Monety] przy 1+ [Popielaty Pocisk] używa tej Monety ponownie (4 razy na Umiejętność)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]

*Od ulepszenia 3:* jeżeli cel ginie podczas trwania Umiejętności, wybiera jako cel jednostkę ataku z najniższym HP (w walkach skupionych rozpatrywane per Część)  
  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 7)  
Moc Walce +2 za każde [Popielaty Pocisk] na tej jednostce  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa (5 - posiadane [Popielaty Pocisk]) x 3 SP, zyskując [Popielaty Pocisk] do maksimum  
  
[Koniec Ataku] zyskuje 2 [Czarne Skrzydła]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ta Moneta trafia tylko główny cel  
Moneta 1: zużywa 1 [Popielaty Pocisk]  
Moneta 1: zadaje +15% obrażeń krytycznych  
Moneta 1: jeżeli to pierwsza Moneta,  
- zadaje +((Licznik [Ładunek] x 5)% obrażeń (maks. 100%)  
- przy trafieniu krytycznym +(Siła [Oddech] x Licznik [Oddech])% obrażeń (maks. 100%)  
- tylko dla tej Monety zmienia Odporność celu na Przebicie na Kruchość  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 1: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Monety +1  
Moneta 1: [Koniec Ataku Tej Monety] przy 1+ [Popielaty Pocisk] używa tej Monety ponownie (4 razy na Umiejętność)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: Zadaje +50% obrażeń przy trafieniu krytycznym  
Moneta 2: [Początek Monety] przy ataku na 1 cel zadaje +50% obrażeń (w walkach skupionych rozpatrywane na Rdzeniu)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3

*Od ulepszenia 4:* jeżeli cel ginie podczas trwania Umiejętności, wybiera jako cel jednostkę ataku z najniższym HP (w walkach skupionych rozpatrywane per Część)  
  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 10)  
Moc Walce +2 za każde [Popielaty Pocisk] na tej jednostce  
  
[Przed Atakiem] zyskuje +3 Licznika [Oddech] i +5 Licznika [Ładunek]  
[Przed Atakiem] zużywa (5 - posiadane [Popielaty Pocisk]) x 3 SP, zyskując [Popielaty Pocisk] do maksimum  
  
[Koniec Ataku] zyskuje 2 [Czarne Skrzydła]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: ta Moneta trafia tylko główny cel  
Moneta 1: zużywa 1 [Popielaty Pocisk]  
Moneta 1: zadaje +20% obrażeń krytycznych  
Moneta 1: jeżeli to pierwsza Moneta,  
- zadaje +((Licznik [Ładunek] x 5)% obrażeń (maks. 100%)  
- przy trafieniu krytycznym +(Siła [Oddech] x Licznik [Oddech])% obrażeń (maks. 100%)  
- tylko dla tej Monety zmienia Odporność celu na Przebicie na Kruchość  
Moneta 1: [Przy Trafieniu] nakłada 1 [Wrażliwość na Przebicie] (1 raz na Umiejętność)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 1: [Trafienie Krytyczne] ostatnia Moneta zyskuje Moc Monety +1  
Moneta 1: [Koniec Ataku Tej Monety] przy 1+ [Popielaty Pocisk] używa tej Monety ponownie (4 razy na Umiejętność)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: zadaje +50% obrażeń krytycznych  
Moneta 2: [Początek Monety] przy ataku na 1 cel zadaje +100% obrażeń (w walkach skupionych rozpatrywane na Rdzeniu)  
Moneta 2: [Początek Monety] Moc Monety +1 za każde 4 Licznika [Ładunek] (maks. 5)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3

#### Erozja: Dziura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         14 |         −3 |      2 |           +5 |    7 |
|          3 | Pycha  | Penetrate |         16 |         −2 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
ta Umiejętność nie uruchamia Umiejętności Obrony (w tym Obron nadających się do Walec)  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 5)  
[Przed Atakiem] jeżeli ta jednostka nie ma [Popielaty Pocisk], zyskuje 1 [Popielaty Pocisk]  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Początek Monety] zyskuje 5 [Czarne Skrzydła]  
Moneta 1: [Początek Monety] zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Początek Monety] zyskuje 5 [Oddech]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: rewers tej Monety wypada z prawdopodobieństwem (posiadane [Popielaty Pocisk] x 20)% niezależnie od SP tej jednostki  
Moneta 2: [Awers]  
- ta Moneta nie trafia  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 5 [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje +3 Licznika [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 2 [Popielaty Pocisk]  
Moneta 2: - [Koniec Ataku Tej Monety] odzyskuje połowę zasobów E.G.O zużytych przez tę Umiejętność (zaokrąglone w dół)  
Moneta 2: [Rewers]  
- zadaje +((Licznik [Ładunek] tej jednostki) x 3)% obrażeń (maks. 60%)  
Moneta 2: - zadaje +70% obrażeń krytycznych  
Moneta 2: - [Przy Trafieniu] zadaje obrażenia Przebicia równe 10% końcowych obrażeń tej Monety  
Moneta 2: - [Koniec Ataku Tej Monety] zużywa wszystkie [Popielaty Pocisk] tej jednostki  
Moneta 2: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
ta Umiejętność nie uruchamia Umiejętności Obrony (w tym Obron nadających się do Walec)  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 7)  
[Przed Atakiem] jeżeli ta jednostka nie ma [Popielaty Pocisk], zyskuje 1 [Popielaty Pocisk]  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -4)  
  
[Przed Atakiem] przy ataku na 1 cel zadaje +100% obrażeń (w walkach skupionych rozpatrywane na Rdzeniu)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Początek Monety] zyskuje 5 [Czarne Skrzydła]  
Moneta 1: [Początek Monety] zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Początek Monety] zyskuje 5 [Oddech]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: rewers tej Monety wypada z prawdopodobieństwem (posiadane [Popielaty Pocisk] x 20)% niezależnie od SP tej jednostki  
Moneta 2: [Awers]  
- ta Moneta nie trafia  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 5 [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje +3 Licznika [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 2 [Popielaty Pocisk]  
Moneta 2: - [Koniec Ataku Tej Monety] odzyskuje połowę zasobów E.G.O zużytych przez tę Umiejętność (zaokrąglone w dół)  
Moneta 2: [Rewers]  
- zadaje +((Licznik [Ładunek] tej jednostki) x 4)% obrażeń (maks. 80%)  
Moneta 2: zadaje +100% obrażeń krytycznych  
Moneta 2: - [Przy Trafieniu] zadaje obrażenia Przebicia równe 15% końcowych obrażeń tej Monety  
Moneta 2: - [Koniec Ataku Tej Monety] zużywa wszystkie [Popielaty Pocisk] tej jednostki  
Moneta 2: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
ta Umiejętność nie uruchamia Umiejętności Obrony (w tym Obron nadających się do Walec)  
Moc Walce +1 za każde 4 (Siła [Oddech] + Licznik [Ładunek]) na tej jednostce (maks. 10)  
[Przed Atakiem] jeżeli ta jednostka nie ma [Popielaty Pocisk], zyskuje 1 [Popielaty Pocisk]  
[Przed Atakiem] Moc Bazowa -2 za każdą zniszczoną Monetę (maks. -4)  
  
[Przed Atakiem] przy ataku na 1 cel zadaje +200% (w walkach skupionych rozpatrywane na Rdzeniu)  
[Przed Atakiem] Moc Końcowa +(posiadane [Popielaty Pocisk])  
[Przy Zabiciu] odzyskuje 5 SP  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Początek Monety] zyskuje 5 [Czarne Skrzydła]  
Moneta 1: [Początek Monety] zyskuje +5 Licznika [Ładunek]  
Moneta 1: [Początek Monety] zyskuje 5 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: rewers tej Monety wypada z prawdopodobieństwem (posiadane [Popielaty Pocisk] x 20)% niezależnie od SP tej jednostki  
Moneta 2: [Awers]  
- ta Moneta nie trafia  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 5 [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje +3 Licznika [Oddech]  
Moneta 2: - [Koniec Ataku Tej Monety] usuwa 1 losowy usuwalny negatywny efekt nałożony na tę jednostkę  
Moneta 2: - [Koniec Ataku Tej Monety] zyskuje 2 [Popielaty Pocisk]  
Moneta 2: - [Koniec Ataku Tej Monety] odzyskuje połowę zasobów E.G.O zużytych przez tę Umiejętność (zaokrąglone w dół)  
Moneta 2: [Rewers]  
- zadaje +((Licznik [Ładunek] tej jednostki) x 5)% obrażeń (maks. 100%)  
Moneta 2: - zadaje +130% obrażeń krytycznych  
Moneta 2: - [Przy Trafieniu] zadaje obrażenia Przebicia równe 20% końcowych obrażeń tej Monety  
Moneta 2: - [Przy Zabiciu] leczy HP równe 5% Maks. HP tej jednostki  
Moneta 2: - [Koniec Ataku Tej Monety] zużywa wszystkie [Popielaty Pocisk] tej jednostki  
Moneta 2: [Przy Trafieniu] nakłada 5 [Zatonięcie]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Zatonięcie] o 3

#### Pasywka: L'Hémorragie interne

[Efekt Stały]  
jeżeli ta jednostka ma 5 [Popielaty Pocisk], użycie Umiejętności E.G.O „Hollow” (zarówno Przebudzenia, jak i Erozji) nie zużywa zasobów E.G.O  
  
Początek tury: zyskuje 1 [Popielaty Pocisk]  
  
[Efekt Użycia]  
Początek tury: zyskuje 1 [Czarne Skrzydła]  
  
za każde skumulowane zużycie lub utratę 3 [Amunicja] odzyskuje 5 SP i zyskuje 1 [Wzrost Mocy] następnej tury (w tym unikalne [Amunicja]; rozpatrywane do maks. 9 [Amunicja] na turę)

*Spojrzenie innego wbija się we mnie, wydrążając otwór, z którego wysypuje się mnóstwo. To wyładowanie zostaje obite w pocisk, który znów wierci w tobie otwór.*
