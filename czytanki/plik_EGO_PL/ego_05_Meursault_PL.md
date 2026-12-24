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

| Karta                  | Podtytuł                |
| ---------------------- | ----------------------- |
| Cudze Łańcuchy         | Bazowe E.G.O: Meursault |
| Cios bez Piątej Klepki | E.G.O: Meursault        |
| Egzekucja              | E.G.O: Meursault        |
| Capote                 | E.G.O: Meursault        |
| Żal                    | E.G.O: Meursault        |
| Elektryczny Wrzask     | E.G.O: Meursault        |
| Pragnienie-Mircalla    | E.G.O: Meursault        |
| Przeszłość na Przemiał | E.G.O: Meursault        |
| Ostrze Spowite Cieniem | E.G.O: Meursault        |
| Dziura                 | E.G.O: Meursault        |

## Karty

### Cudze Łańcuchy
ZAYIN · Standard

*Bazowe E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Związałem przeciwnika. Na krótko obniży to jego skuteczność bojową, Kierowniku.
- **Aktywacja E.G.O:** Tak wiele rzeczy zaciska się wokół mnie…
- **Aktywacja E.G.O:** Choćby niezliczone spojrzenia bez końca mnie osaczały… ja chętnie…!

#### Przebudzenie: Cudze Łańcuchy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +3 |      1 |           −3 |    1 |
|          3 | Pycha  | Hit |         19 |         +3 |      1 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada na następną turę Spętanie 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spętanie 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 2  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spadek Mocy Ataku 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 5  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spętanie 5  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 4  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spadek Mocy Ataku 4  
Moneta 1: [Przy trafieniu orłem] Zyskuje na następną turę: Ochrona 2

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 5  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spętanie 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spadek Mocy Ataku 4  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Spadek Mocy Ataku 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: Ochrona 2

#### Wariant inscenizacyjny: Cudze Łańcuchy

*Wersja inscenizacyjna z karty „Cudze Łańcuchy” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         15 |         +3 |      1 |           −3 |    1 |
|          3 | Pycha  | Hit |         19 |         +3 |      1 |           −3 |    1 |

Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 5  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Spętanie] 3  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spadek Mocy Ataku] 4  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Spadek Mocy Ataku] 3  
Moneta 1: [Przy trafieniu] Zyskuje na następną turę: [Ochrona] 2

#### Pasywka: Odmowa osądu

Jeśli na początku walki jednostkę obrały za cel co najmniej 3 umiejętności, zyskuje Ochronę 3

### Cios bez Piątej Klepki
TETH · Chcesz oberwać? Boleśnie? · Season 1: Orientation

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Eliminuję cel zgodnie z procedurą.
- **Erozja E.G.O:** Przeszkodę zmiażdżyć.

#### Przebudzenie: Cios bez Piątej Klepki

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         18 |         +4 |      1 |           +5 |    1 |
|          3 | Zazdrość | Hit |         23 |         +4 |      1 |           +5 |    1 |
|          4 | Zazdrość | Hit |         23 |         +4 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Po ataku] Zyskuje: Ochrona 3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

*Od ulepszenia 3:* [Po ataku] Zyskuje: Ochrona 3  
[Po ataku] Zyskuje na następną turę: Zabieg 1  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

#### Erozja: Cios bez Piątej Klepki

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         16 |         +8 |      1 |           +5 |    1 |
|          3 | Zazdrość | Hit |         21 |         +8 |      1 |           +5 |    1 |
|          4 | Zazdrość | Hit |         21 |         +8 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Po ataku] Zyskuje na następną turę: Zabieg 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3

*Od ulepszenia 3:* [Po ataku] Zyskuje na następną turę: Zabieg 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Paraliż 3  
Moneta 1: Zadaje obrażenia przełamania równe 30% zadanych obrażeń

#### Pasywka: Ostatnia modyfikacja

Po użyciu umiejętności E.G.O \<Cios bez Piątej Klepki> przy HP poniżej 25% co turę zyskuje Wzrost Mocy Ataku, Wzrost Mocy Obrony i Przyspieszenie 3, a po 3 turach umiera.

### Egzekucja
HE · Pomocnik Niebiańskiego Egzekutora · Standard

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Będę się za ciebie modlił, a ty z pewnością pękniesz.
- **Erozja E.G.O:** Chociaż ty… mi nie przebaczaj.

#### Przebudzenie: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         20 |         +8 |      1 |           −1 |    1 |
|          3 | Lenistwo | Hit |         26 |         +8 |      1 |           −1 |    1 |
|          4 | Lenistwo | Hit |         26 |         +8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Po ataku] 2 sojuszników z najniższym obecnym HP (bez tej jednostki) odzyskuje HP równe 15% maks. HP  
Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Po ataku] 2 sojuszników z najniższym HP (bez tej jednostki) odzyskuje 30% maks. HP; nakłada na następną turę: Ochrona 2  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

#### Erozja: Egzekucja

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |         −8 |      1 |           −1 |    3 |
|          3 | Lenistwo | Hit |         34 |         −8 |      1 |           −1 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Na 2 sojuszników z najniższym obecnym HP (bez tej jednostki) nakłada na następną turę: Podatność 1, Wzrost Obrażeń 2  
Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Na 2 sojuszników z najniższym obecnym HP (bez tej jednostki) nakłada na następną turę: Podatność 2, Wzrost Obrażeń 3  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

#### Pasywka: Objawienie z niebios

Po wygranym starciu umiejętnością skrajnie z lewej na panelu sterowania nakłada na następną turę na losowego sojusznika: Wzrost Mocy Ataku lub Wzrost Mocy Obrony 1

### Capote
HE · Spiżowy Byk · Season 2: Reminiscence

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Stój. Nie uciekniesz.
- **Erozja E.G.O:** Sam wezmę cię na rogi.

#### Przebudzenie: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         16 |        +15 |      1 |           +0 |    1 |
|          3 | Gniew  | Hit |         20 |        +15 |      1 |           +0 |    1 |
|          4 | Gniew  | Hit |         20 |        +25 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Po ataku] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 4  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -3. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych wrogów +1

*Od ulepszenia 3:* [Po ataku] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 7  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Nakłada na 5 losowych wrogów: Oparzenie 2  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -2. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych wrogów +2

*Od ulepszenia 4:* [Po ataku] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 10  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Nakłada na 5 losowych wrogów: Oparzenie 3  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -2. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych wrogów +3

#### Erozja: Capote

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         33 |        −15 |      1 |           +3 |    1 |
|          3 | Gniew  | Hit |         37 |        −15 |      1 |           +3 |    1 |
|          4 | Gniew  | Hit |         37 |        −15 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 6  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -3. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych postaci +2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 10  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Nakłada na 5 losowych postaci: Oparzenie 2  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -2. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych postaci +3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie 12  
Moneta 1: [Przy trafieniu] Nakłada Drżenie o wartości równej Oparzeniu celu  
Moneta 1: [Przy trafieniu] Nakłada na 5 losowych postaci: Oparzenie 3  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Wybuch Drżenia]: licznik Drżenia -2. Jeśli [Wybuch Drżenia] przełamie cel: licznik Oparzenia 5 losowych postaci +4

#### Pasywka: Nieokiełznane wzburzenie

Jeśli na początku walki jednostkę obrały za cel co najmniej 2 umiejętności: moc bazowa umiejętności +1, a po przyjęciu ciosu nakłada na atakującego: Oparzenie 1 (maks. 5 razy na turę)

### Żal
TETH · Porzucony Morderca · Walpurgisnacht - I

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ten kaftan jest stanowczo za słaby, by powstrzymać moją przemoc.
- **Erozja E.G.O:** Głowa… w metal… mózg… wygładza się… Koniec, początek. Koniec, początek!

#### Przebudzenie: Żal

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         20 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Przed atakiem] Usuwa z siebie 1 losowy usuwalny negatywny efekt  
Moneta 1: [Przy trafieniu] Licznik Drżenia +2, dodatkowo +(pełny rezonans Gniewu)/3  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Przed atakiem] Usuwa z siebie 1 losowy usuwalny negatywny efekt  
Moneta 1: [Przy trafieniu] Licznik Drżenia +2, dodatkowo +(pełny rezonans Gniewu)/3  
Moneta 1: [Przy trafieniu] Wybuch Drżenia  
Jeśli przy nim cel nie ma progów przełamania,  
zadaje obrażenia od Gniewu równe (6 + 2x(pełny rezonans Gniewu))% końcowych obrażeń przełamania

*Od ulepszenia 4:* [Przed atakiem] Usuwa z siebie 2 losowe usuwalne negatywne efekty  
Moneta 1: [Przy trafieniu] Licznik Drżenia +3, dodatkowo +(pełny rezonans Gniewu)/3  
Moneta 1: [Przy trafieniu] Wybuch Drżenia  
Jeśli przy nim cel nie ma progów przełamania,  
zadaje obrażenia od Gniewu równe (12 + 3x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.

#### Erozja: Żal

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         30 |        −10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli ma na sobie negatywny efekt: waga ataku +1  
Moneta 1: [Przy trafieniu] Wybuch Drżenia.  
Przy nim obrażenia przełamania rosną o 30% wartości Drżenia.  
Licznik Drżenia -1  
Moneta 1: [Po ataku] Zyskuje na następną turę: Spętanie 3, Wzrost Mocy Uderzenia 1.

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli ma na sobie negatywny efekt: waga ataku +1  
Moneta 1: [Przy trafieniu] Wybuch Drżenia.  
Przy nim obrażenia przełamania rosną o 40% wartości Drżenia.  
Jeśli przy nim cel nie ma progów przełamania,  
zadaje obrażenia od Gniewu równe (6 + 2x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.  
Licznik Drżenia -1  
Moneta 1: [Po ataku] Zyskuje na następną turę: Spętanie 3, Wzrost Mocy Uderzenia 1.

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Jeśli ma na sobie negatywny efekt: waga ataku +2  
Moneta 1: [Przy trafieniu] Wybuch Drżenia.  
Przy nim obrażenia przełamania rosną o 50% wartości Drżenia.  
Jeśli przy nim cel nie ma progów przełamania,  
zadaje obrażenia od Gniewu równe (12 + 3x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.  
Licznik Drżenia -1  
Moneta 1: [Po ataku] Zyskuje na następną turę: Spętanie 3, Wzrost Mocy Uderzenia 1.

#### Pasywka: Spętany gniew

Umiejętność skrajnie z lewej na panelu: moc bazowa -1, moc monety +2  
Na początku tury przy szybkości 4 lub mniej zyskuje: Wzrost Mocy Uderzenia 1.

### Elektryczny Wrzask
TETH · Śniąca Elektryczna Owca · Season 4: Clear All Cathy

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Została mi już tylko ta elektryczność… Kh, nawet ona…!

#### Przebudzenie: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         22 |         +4 |      1 |           +0 |    2 |

*Od ulepszenia 1:* [Przed atakiem] Licznik [Ładunek] na sobie +8  
[Po ataku] 1 sojusznik z najniższym licznikiem [Ładunek] (bez tej jednostki): licznik [Ładunek] +8  
- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 3)  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

*Od ulepszenia 3:* [Przed atakiem] Licznik [Ładunek] na sobie +8  
[Po ataku] 1 sojusznik z najniższym licznikiem [Ładunek] (bez tej jednostki): licznik [Ładunek] +8  
- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 4)  
- Przy najwyższym rezonansie Zazdrości 4+ ta jednostka i te cele otrzymują: [Wzrost Obrażeń od Zazdrości] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

*Od ulepszenia 4:* [Przed atakiem] Licznik [Ładunek] na sobie +12  
[Po ataku] 1 sojusznik z najniższym licznikiem [Ładunek] (bez tej jednostki): licznik [Ładunek] +8  
- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 5)  
- Przy najwyższym rezonansie Zazdrości 4+ ta jednostka i te cele otrzymują: [Wzrost Obrażeń od Zazdrości] 1  
- Przy najwyższym rezonansie Zazdrości 6+ ta jednostka i te cele otrzymują: [Wzrost Obrażeń od Zazdrości] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

#### Erozja: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         28 |        −12 |      1 |           +3 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 2)  
[Przed atakiem] Jeśli licznik [Ładunek] na sobie wynosi co najmniej 10, zużywa do 20 pkt licznika [Ładunek]; za każdy zużyty punkt [Ładunek] obrażenia +2% (maks. 40%)  
Moneta 1: [Przy trafieniu] Nakłada: [Paraliż] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku + (najwyższy rezonans Zazdrości - 2) (maks. 3)  
[Przed atakiem] Przy liczniku [Ładunek] 10+ zużywa do 20 [Ładunek] (licznik); za każdy zużyty pkt [Ładunek] obrażenia +2,5% (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: [Paraliż] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku + (najwyższy rezonans Zazdrości - 2) (maks. 3)  
[Przed atakiem] Przy liczniku Ładunku 10+ efekty z trafień nakładają się 2 razy  
[Przed atakiem] Przy liczniku [Ładunek] 10+ zużywa do 20 [Ładunek] (licznik); za każdy zużyty punkt [Ładunek] obrażenia +3% (maks. 60%)  
Moneta 1: [Przy trafieniu] Nakłada: [Paraliż] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 3

#### Pasywka: Przeciążone kable

Jeśli na początku walki aktywował się rezonans 4 lub wyższy, zyskuje: [Wzrost Poziomu Ataku] 2, [Wzrost Poziomu Obrony] 2.  
Jeśli był to rezonans Zazdrości, efekt otrzymują też sojusznicy sąsiadujący na panelu sterowania

### Pragnienie-Mircalla
WAW · Czterysta Róż · Season 5: Oblivion

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Wykwitnij z krwi, piękny kwiecie. Chętnie cię posiądę!
- **Erozja E.G.O:** Za mało! To nie ugasi palącego pragnienia… Tamy… przerwać! Wbić korzenie!!!

#### Przebudzenie: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          5 |         +3 |      4 |           +0 |    1 |
|          3 | Żądza  | Penetrate |          5 |         +4 |      4 |           +0 |    1 |

*Od ulepszenia 1:* [Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)

*Od ulepszenia 3:* [Krwawienie] celu 6+: moc monety +1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Przy maks. rezonansie 4+ wywołuje [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Przy maks. rezonansie 4+ wywołuje [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +1)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy; [Krwawienie] celu: licznik -1 za każde wywołanie)

*Od ulepszenia 4:* Moc monety +1 za każde 6 [Krwawienie] celu (maks. 2)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 1: [Przy trafieniu] Przy maks. rezonansie 4+ wywołuje [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Przy maks. rezonansie 4+ wywołuje [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy; [Krwawienie] celu: licznik -1 za każde wywołanie)  
Moneta 4: [Po zabiciu wroga] Obrażenia przekraczające pozostałe HP wroga rozkładają się na wszystkich wrogów jako stałe obrażenia (min. 1)

#### Erozja: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          6 |         +3 |      4 |           +3 |    1 |
|          3 | Żądza  | Penetrate |          6 |         +4 |      4 |           +3 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przy użyciu] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)  
- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Krwawienie] 5 i wywołuje ten efekt 1 raz ([Krwawienie] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Krwawienie] otrzymanym przez sojuszników  
Moneta 1: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 2  
Moneta 2: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +1)  
Moneta 3: - Jeśli cel nie miał efektu [Różany Klin]: [Różany Klin] (moc dodatkowo +4)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu (1 raz) ([Krwawienie] celu: licznik -1)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Jeśli suma efektów [Krwawienie] na sobie i celu wynosi co najmniej 6: moc monety +1  
[Przy użyciu] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)  
- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Krwawienie] 5 i wywołuje ten efekt 1 raz ([Krwawienie] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Krwawienie] otrzymanym przez sojuszników  
Moneta 1: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 3  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +1)  
Moneta 3: - Jeśli cel nie miał efektu [Różany Klin]: [Różany Klin] (moc dodatkowo +4)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy, [Krwawienie] celu: licznik -1 za każde wywołanie)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moc monety +1 za każde 6 pkt sumy efektów [Krwawienie] na sobie i celu (maks. 3)  
[Przy użyciu] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)  
- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Krwawienie] 5 i wywołuje ten efekt 1 raz ([Krwawienie] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Krwawienie] otrzymanym przez sojuszników  
Moneta 1: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 3  
Moneta 1: [Przy trafieniu] Wywołuje efekt [Krwawienie] na sobie i celu (1 raz) ([Krwawienie]: licznik -1)  
Moneta 2: [Przy trafieniu] Nakłada na siebie i cel: [Krwawienie] 3  
Moneta 2: [Przy trafieniu] Wywołuje efekt [Krwawienie] na sobie i celu (1 raz) ([Krwawienie]: licznik -1)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Trafienie po wygranym starciu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: [Przy trafieniu] Nakłada: [Różany Klin] (licznik +2)  
Moneta 3: - Jeśli cel nie miał efektu [Różany Klin]: [Różany Klin] (moc dodatkowo +4)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Trafienie po wygranym starciu] Wywołuje efekt [Krwawienie] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy, [Krwawienie] celu: licznik -1 za każde wywołanie)  
Moneta 4: [Po zabiciu wroga] Obrażenia przekraczające pozostałe HP wroga rozkładają się na wszystkich wrogów jako stałe obrażenia (min. 1)

#### Pasywka: Okrutna uczta

Po zadaniu lub otrzymaniu obrażeń od efektu [Krwawienie] odzyskuje HP równe obrażeniom od efektu [Krwawienie] (maks. 10 na turę)  
- Gdy aktywuje się umiejętność lub efekt monety nakładający [Krwawienie], a cel ma efekt [Różany Klin], nakłada na cel: [Krwawienie] 1. (2 razy na turę)

### Przeszłość na Przemiał
WAW · Parowa Maszyna Transportowa · Season 6: Zàng Huā Yín [Czas Zabijania Czasu]

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zniesiono limit ciśnienia tłoka sprężania pary, obliczanie zaobserwowanego wektora czasu zakończone… Przekształcenie zgromadzonej przeszłości, wartość momentu utrzymana… Strzał.
- **Erozja E.G.O:** Sprężanie, sprężanie. Zignorować wsteczny przepływ pary… niemożliwe. Korozja przeszłości, korozja pamięci. Wsteczny przepływ czasu u użytkownika, kgh… Zrozumienie… niemożliwe…

#### Przebudzenie: Przeszłość na Przemiał

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |          3 |         +3 |      4 |           +2 |    6 |
|          3 | Lenistwo | Hit |          4 |         +3 |      4 |           +2 |    6 |
|          4 | Lenistwo | Hit |          4 |         +4 |      4 |           +2 |    6 |

*Od ulepszenia 1:* [Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa / 2)) (maks. 3)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 3: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy punkt efektu [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy punkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

*Od ulepszenia 3:* [Przed atakiem] Jeśli (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu wynosi co najmniej 30: waga ataku +1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa / 2)) (maks. 3)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 3: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy pkt [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy pkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

*Od ulepszenia 4:* [Przed atakiem] Jeśli (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu wynosi co najmniej 30: waga ataku +1  
- Przy co najmniej 100: zamiast tego waga ataku +3  
[Przed atakiem] Za każde 2 pkt najwyższego rezonansu nakłada na wszystkie atakowane cele Drżenie 1 (maks. 3)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
[Po ataku] Odzyskuje HP równe ([Nagromadzona Przeszłość] x 2)% maks. HP  
[Po ataku] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa / 2)) (maks. 3)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 2: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 3: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy pkt [Drżenie] głównego celu (maks. 50%)  
Moneta 4: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy pkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 4: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie] celu: licznik -1  
Moneta 4: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 50%, wywołuje: [Wybuch Drżenia] (1 raz).  
Moneta 4: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

#### Erozja: Przeszłość na Przemiał

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         28 |        −12 |      1 |           +4 |    7 |
|          3 | Lenistwo | Hit |         30 |        −12 |      1 |           +4 |    7 |
|          4 | Lenistwo | Hit |         30 |        −10 |      1 |           +4 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)  
- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)  
[Przed atakiem] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%  
Moneta 1: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy punkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5, [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa)) (maks. 6)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2  
Moneta 1: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)  
- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)  
[Przed atakiem] Jeśli (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu wynosi co najmniej 30: waga ataku +2  
[Przed atakiem] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%  
Moneta 1: [Przy rzucie monetą] Obrażenia tej monety +1% za każdy pkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5, [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa)) (maks. 6)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2  
Moneta 1: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)  
- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)  
[Przed atakiem] Jeśli (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu wynosi co najmniej 30: waga ataku +2  
[Przed atakiem] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%  
[Po ataku] Odzyskuje HP równe ([Nagromadzona Przeszłość] x 3)% maks. HP  
Moneta 1: [Przy rzucie monetą] Obrażenia tej monety +2% za każdy punkt (moc efektu [Drżenie] + licznik efektu [Drżenie]) głównego celu (maks. 100%)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5, [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +(rezonans Lenistwa)) (maks. 6)  
Moneta 1: [Przy trafieniu] Wobec głównego celu wywołuje: [Splątanie Amplitud] (z jego obecnym efektem [Drżenie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2  
Moneta 1: [Przy trafieniu] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [Wybuch Drżenia] (2 razy). [Drżenie] celu: licznik -2

#### Pasywka: Metronom

Na początku tury zyskuje: w nieparzystej turze [Wzrost Obrażeń] 1, w parzystej [Ochrona] 1  
- Nie kumuluje się z E.G.O Giftem Metronom. (Jeśli ten Dar jest ulepszony, najpierw odejmuje się wartość tego efektu)  
- Nie wpływa na efekty nadawane innym sojusznikom  
  
Po użyciu umiejętności E.G.O zyskuje na następną turę: [Nagromadzona Przeszłość] 1 (1 raz na walkę)  
- Potem na koniec każdej tury zyskuje: [Nagromadzona Przeszłość] 1

### Ostrze Spowite Cieniem
HE · Geseundae · Season 7: Kumo no ito · oti on akA [Pamięć Doświadczeń]

*E.G.O: Meursault*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Pod tęsknym księżycem, cięcie w kark! Odbiorę ci ostatni dech!
- **Aktywacja E.G.O:** Pod tęsknym księżycem, cięcie w kark!
- **Aktywacja E.G.O:** Odbiorę ci ostatni dech!
- **Erozja E.G.O:** Ścięcie!

#### Przebudzenie: Ostrze Spowite Cieniem

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         12 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Przy pierwszym użyciu w walce zużycie Poczytalności -15  
- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio 4 i 12%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +60%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +120%  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Oddech] +4  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 3:* Przy pierwszym użyciu w walce zużycie Poczytalności -15  
- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio 6 i 24%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +80%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +160%  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Oddech] +4  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 4:* Przy pierwszym użyciu w walce zużycie Poczytalności -15  
- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio 8 i 30%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +100%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +200%  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)  
[Przed atakiem] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Oddech] +4  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

#### Erozja: Ostrze Spowite Cieniem

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Slash |         13 |         −2 |      4 |           +4 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio 8 i 12%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +60%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +120%  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Przed atakiem] Wszyscy wrogowie i sojusznicy zyskują: [Oddech] (licznik +4), [Wzrost Obrażeń od Cięcia] 1, [Podatność na Cięcie] 1  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio 12 i 24%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +80%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +160%  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Przed atakiem] Wszyscy wrogowie i sojusznicy zyskują: [Oddech] (licznik +4), [Wzrost Obrażeń od Cięcia] 1, [Podatność na Cięcie] 1  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Za każde 4 pkt efektu [Oddech] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio 16 i 30%)  
Jeśli w tej walce zyskano [Toast za Poległych]: obrażenia zadawane głównemu celowi +100%  
- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +200%  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)  
[Przed atakiem] Wszyscy wrogowie i sojusznicy zyskują: [Oddech] (licznik +4), [Wzrost Obrażeń od Cięcia] 1, [Podatność na Cięcie] 1  
[Po ataku] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności  
[Po ataku] Zyskuje na następną turę: [Toast za Poległych] 4  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 2: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu krytycznym] Moc końcowa ostatniej monety +2 (1 raz na monetę)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 1  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +2)

#### Pasywka: Krople trunku na sztychu

[Efekt stały: tylko Przywódca Rodu Ostrza Meursault]  
  
Przy trafieniu bazową umiejętnością nakłada na cel: [Krwawienie] 2 (1 raz na umiejętność)  
  
Ta Tożsamość liczy się jako nakładająca [Krwawienie], [Oddech]  
- Przez to bazowe umiejętności liczą się jako nakładające [Krwawienie] i [Oddech]  
  
[Efekt użycia]  
  
Gdy zginie sojusznik, zyskuje na następną turę: [Toast za Poległych] 1  
- Jeśli należał do Rodu Ostrza, zamiast tego zyskuje: [Toast za Poległych] 2  
  
Jeśli na początku tury ma efekt [Toast za Poległych], zyskuje stan: [Uraza]  
- Przywódca Rodu Ostrza Meursault zyskuje dodatkowo: [Pochwa Pełna Żalu]  
  
Jeśli na początku tury nie ma efektu [Toast za Poległych], znikają: [Uraza], [Narastająca Uraza], [Pochwa Pełna Żalu]  
  
Po otrzymaniu obrażeń zbijających HP do 0, gdy ma efekt [Toast za Poległych], odzyskuje HP równe (wartość [Toast za Poległych] x 25)% maks. HP, a [Toast za Poległych] znika (1 raz na walkę; pasywka Tożsamości ma pierwszeństwo)  
- W stanie przełamania wychodzi z niego (nie dotyczy wymuszonego przełamania)

### Dziura
WAW · Przedziurawiony Człowiek · Season 8: Punctum

*E.G.O: Meursault*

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

*Od ulepszenia 1:* Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)  
  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 5)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
  
[Przed atakiem] Licznik [Oddech] +3, licznik [Ładunek] +5  
[Przed atakiem] Zużywa (5 - posiadany [Popielaty Nabój]) x 3 pkt Poczytalności i zyskuje [Popielaty Nabój] do maksimum  
  
[Po ataku] Zyskuje: [Czarne Skrzydło] 2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: This Coin attacks only the main target  
Moneta 1: Zużywa: [Popielaty Nabój] 1  
Moneta 1: Obrażenia krytyczne +10%  
Moneta 1: Jeśli to pierwsza użyta moneta:  
- Obrażenia +(licznik [Ładunek] na sobie x 5)% (maks. 100%)  
- Obrażenia krytyczne +(moc x licznik [Oddech] na sobie)% (maks. 100%)  
- Ta moneta: odporność celu na Przebicie = Podatność  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Po ataku tą monetą] Jeśli [Popielaty Nabój] wynosi co najmniej 1: ponów monetę (4 razy na umiejętność)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia krytyczne +30%  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 3:* Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)  
  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 7)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
  
[Przed atakiem] Licznik [Oddech] +3, licznik [Ładunek] +5  
[Przed atakiem] Zużywa (5 - posiadany [Popielaty Nabój]) x 3 pkt Poczytalności i zyskuje [Popielaty Nabój] do maksimum  
  
[Po ataku] Zyskuje: [Czarne Skrzydło] 2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: This Coin attacks only the main target  
Moneta 1: Zużywa: [Popielaty Nabój] 1  
Moneta 1: Obrażenia krytyczne +15%  
Moneta 1: Jeśli to pierwsza użyta moneta:  
- Obrażenia +(licznik [Ładunek] na sobie x 5)% (maks. 100%)  
- Obrażenia krytyczne +(moc x licznik [Oddech] na sobie)% (maks. 100%)  
- Ta moneta: odporność celu na Przebicie = Podatność  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu krytycznym] Moc ostatniej monety +1  
Moneta 1: [Po ataku tą monetą] Jeśli [Popielaty Nabój] wynosi co najmniej 1: ponów monetę (4 razy na umiejętność)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia krytyczne +50%  
Moneta 2: [Przy rzucie monetą] Jeśli cel ataku jest tylko 1: obrażenia +50% (w skupionej walce: Korpus)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 4:* Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)  
  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 10)  
Siła starcia +2 za każdy punkt efektu [Popielaty Nabój] na sobie  
  
[Przed atakiem] Licznik [Oddech] +3, licznik [Ładunek] +5  
[Przed atakiem] Zużywa (5 - posiadany [Popielaty Nabój]) x 3 pkt Poczytalności i zyskuje [Popielaty Nabój] do maksimum  
  
[Po ataku] Zyskuje: [Czarne Skrzydło] 2  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: This Coin attacks only the main target  
Moneta 1: Zużywa: [Popielaty Nabój] 1  
Moneta 1: Obrażenia krytyczne +20%  
Moneta 1: Jeśli to pierwsza użyta moneta:  
- Obrażenia +(licznik [Ładunek] na sobie x 5)% (maks. 100%)  
- Obrażenia krytyczne +(moc x licznik [Oddech] na sobie)% (maks. 100%)  
- Ta moneta: odporność celu na Przebicie = Podatność  
Moneta 1: [Przy trafieniu] Nakłada: [Podatność na Przebicie] 1 (1 raz na umiejętność)  
Moneta 1: [Przy trafieniu] Nakłada: [Zatonięcie] 1  
Moneta 1: [Przy trafieniu krytycznym] Moc ostatniej monety +1  
Moneta 1: [Po ataku tą monetą] Jeśli [Popielaty Nabój] wynosi co najmniej 1: ponów monetę (4 razy na umiejętność)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Obrażenia krytyczne +50%  
Moneta 2: [Przy rzucie monetą] Jeśli cel ataku jest tylko 1: obrażenia +100% (w skupionej walce liczy się Korpus)  
Moneta 2: [Przy rzucie monetą] Moc monety +1 za każde 4 licznika efektu [Ładunek] na sobie (maks. 5)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

#### Erozja: Dziura

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         14 |         −3 |      2 |           +5 |    7 |
|          3 | Pycha  | Penetrate |         16 |         −2 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Nie aktywuje umiejętności obronnych (także tych zdolnych do starcia)  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 5)  
[Przed atakiem] Jeśli nie ma na sobie efektu [Popielaty Nabój], zyskuje: [Popielaty Nabój] 1  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Czarne Skrzydło] 5  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Oddech] 5  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Szansa na reszkę tej monety wynosi, niezależnie od Poczytalności, (posiadany [Popielaty Nabój] x 20)%  
Moneta 2: [Orzeł]  
- Ta moneta nie trafia  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] 5  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] (licznik +3)  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Popielaty Nabój] 2  
Moneta 2: - [Po ataku tą monetą] Odzyskuje połowę zasobów E.G.O zużytych na tę umiejętność (z zaokrągleniem w dół)  
Moneta 2: [Reszka]  
- Obrażenia +(licznik Ładunku na sobie x 3)% (maks. 60%)  
Moneta 2: - Obrażenia krytyczne +70%  
Moneta 2: - [Przy trafieniu] Obrażenia od Przebicia równe 10% końcowych obrażeń tej monety  
Moneta 2: - [Po ataku tą monetą] Zużywa: [Popielaty Nabój] (całość)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Nie aktywuje umiejętności obronnych (także tych zdolnych do starcia)  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 7)  
  
[Przed atakiem] Jeśli cel ataku jest tylko 1: obrażenia +100% (w skupionej walce liczy się Korpus)  
[Przed atakiem] Jeśli nie ma na sobie efektu [Popielaty Nabój], zyskuje: [Popielaty Nabój] 1  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Czarne Skrzydło] 5  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Oddech] 5  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Szansa na reszkę tej monety wynosi, niezależnie od Poczytalności, (posiadany [Popielaty Nabój] x 20)%  
Moneta 2: [Orzeł]  
- Ta moneta nie trafia  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] 5  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] (licznik +3)  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Popielaty Nabój] 2  
Moneta 2: - [Po ataku tą monetą] Odzyskuje połowę zasobów E.G.O zużytych na tę umiejętność (z zaokrągleniem w dół)  
Moneta 2: [Reszka]  
- Obrażenia +(licznik Ładunku na sobie x 4)% (maks. 80%)  
Moneta 2: - Obrażenia krytyczne +100%  
Moneta 2: - [Przy trafieniu] Obrażenia od Przebicia równe 15% końcowych obrażeń tej monety  
Moneta 2: - [Po ataku tą monetą] Zużywa: [Popielaty Nabój] (całość)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Nie aktywuje umiejętności obronnych (także tych zdolnych do starcia)  
Siła starcia +1 za każde 4 pkt (moc [Oddech] + licznik [Ładunek] na sobie) (maks. 10)  
  
[Przed atakiem] Jeśli cel ataku jest tylko 1: obrażenia +200% (w skupionej walce liczy się Korpus)  
[Przed atakiem] Moc końcowa +(wartość [Popielaty Nabój] na sobie)  
[Przed atakiem] Jeśli nie ma na sobie efektu [Popielaty Nabój], zyskuje: [Popielaty Nabój] 1  
[Przed atakiem] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)  
[Po zabiciu wroga] Odzyskuje 5 pkt Poczytalności  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Czarne Skrzydło] 5  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Ładunek] (licznik +5)  
Moneta 1: [Przy rzucie monetą] Zyskuje: [Oddech] 5  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: [Spętanie] 1  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Szansa na reszkę tej monety wynosi, niezależnie od Poczytalności, (posiadany [Popielaty Nabój] x 20)%  
Moneta 2: [Orzeł]  
- Ta moneta nie trafia  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] 5  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Oddech] (licznik +3)  
Moneta 2: - [Po ataku tą monetą] Usuwa 1 losowy, możliwy do usunięcia negatywny efekt nałożony na siebie  
Moneta 2: - [Po ataku tą monetą] Zyskuje: [Popielaty Nabój] 2  
Moneta 2: - [Po ataku tą monetą] Odzyskuje połowę zasobów E.G.O zużytych na tę umiejętność (z zaokrągleniem w dół)  
Moneta 2: [Reszka]  
- Obrażenia +(licznik Ładunku na sobie x 5)% (maks. 100%)  
Moneta 2: - Obrażenia krytyczne +130%  
Moneta 2: - [Przy trafieniu] Obrażenia od Przebicia równe 20% końcowych obrażeń tej monety  
Moneta 2: - [Po zabiciu wroga] Odzyskuje HP równe 5% własnych maks. HP  
Moneta 2: - [Po ataku tą monetą] Zużywa: [Popielaty Nabój] (całość)  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] 5  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] (licznik +3)

#### Pasywka: L'Hémorragie interne

[Efekt stały]  
Jeśli [Popielaty Nabój] na sobie wynosi 5, umiejętności E.G.O ‘Dziura’ (przebudzenie, korozja) nie zużywają zasobów E.G.O  
  
Na początku tury zyskuje: [Popielaty Nabój] 1  
  
[Efekt użycia]  
Na początku tury zyskuje: [Czarne Skrzydło] 1  
  
Za każde łącznie 3 zużyte lub utracone [Amunicja] odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [Wzrost Mocy] 1 (w tym specjalny [Amunicja]; liczy się maks. 9 [Amunicja] na turę)

*Cudze spojrzenie wbija się we mnie, wybija dziurę i wylewa przez nią wszystko. To, co się wylało, staje się kulą, która leci z powrotem w ciebie i przebija cię na wylot.*
