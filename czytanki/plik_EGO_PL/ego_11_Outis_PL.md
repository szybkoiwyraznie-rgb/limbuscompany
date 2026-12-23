# Limbus Company — Outis: E.G.O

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

| Karta                   | Podtytuł            |
| ----------------------- | ------------------- |
| To Páthos Máthos        | Bazowe E.G.O: Outis |
| Czarna Łodyga           | E.G.O: Outis        |
| Pustka jest formą       | E.G.O: Outis        |
| Ślepy Deszcz            | E.G.O: Outis        |
| Holiday                 | E.G.O: Outis        |
| Więzy                   | E.G.O: Outis        |
| Rozdzieracz Wymiarów    | E.G.O: Outis        |
| Zaczarowana Kula        | E.G.O: Outis        |
| Ja pokażę nożyce, a ty? | E.G.O: Outis        |

## Karty

### To Páthos Máthos
ZAYIN · Standard

*Bazowe E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Tym to zakończę, Kierowniku. Strzał z przyłożenia!
- **Aktywacja E.G.O:** Podróż miała swój cel…

#### Przebudzenie: To Páthos Máthos

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         15 |         +3 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |         +3 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Obrażenia +10%, gdy HP celu jest poniżej 50%  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2

*Od ulepszenia 3:* Obrażenia +30%, gdy HP celu jest poniżej 50%  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 4

*Od ulepszenia 4:* Obrażenia +30%, gdy HP celu jest poniżej 50%  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 4  
Moneta 1: [Po zabiciu wroga] Nakłada na 1 losowego sojusznika: Wzrost Obrażeń 1

#### Wariant inscenizacyjny: To Páthos Máthos

*Wersja inscenizacyjna z karty „To Páthos Máthos” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         10 |         +3 |      1 |           +3 |    1 |
|          3 | Pycha  | Penetrate |         20 |         +3 |      1 |           +3 |    1 |

Obrażenia +30%, gdy HP celu jest poniżej 50%  
Moneta 1: [Przy trafieniu] Nakłada: [Rozerwanie] 4  
Moneta 1: [Po zabiciu wroga] Nakłada na 1 losowego sojusznika: [Wzrost Obrażeń] 1

#### Pasywka: Taktyczna perfekcja

W każdej turze bez przyjęcia ciosu zyskuje na następną turę Wzrost Obrażeń 1 (kumuluje się maks. 3 razy)

### Czarna Łodyga
HE · Jabłko Hebanowej Królowej · Season 1: Orientation

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jeśli to dla zwycięstwa…
- **Erozja E.G.O:** Jeszcze trochę…

#### Przebudzenie: Czarna Łodyga

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         19 |         +7 |      1 |           +0 |    5 |
|          3 | Obżarstwo | Penetrate |         22 |         +7 |      1 |           +0 |    5 |
|          4 | Obżarstwo | Penetrate |         22 |         +7 |      1 |           +0 |    7 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 2

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 2  
Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Obżarstwo 2

#### Erozja: Czarna Łodyga

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         26 |         +7 |      1 |           +0 |    5 |
|          3 | Obżarstwo | Penetrate |         29 |         +7 |      1 |           +0 |    5 |
|          4 | Obżarstwo | Penetrate |         29 |         +7 |      1 |           +0 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 3  
Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 3

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 5  
Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 5  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Obżarstwo 3

#### Pasywka: Łodyga nieufności

Co turę zyskuje: Wzrost Obrażeń od Przebicia 1  
Przy trafieniu orłem nakłada na następną turę: Spętanie 1, Rozerwanie (licznik +1)

### Pustka jest formą
TETH · Moja Postać Się Opróżnia · Standard

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Cała karma powróci i spadnie ci na głowę.
- **Erozja E.G.O:** Ucichnij… jakby od początku nie było żadnej udręki…

#### Przebudzenie: Pustka jest formą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         15 |         +4 |      1 |           −2 |    1 |
|          3 | Żądza  | Slash |         19 |         +4 |      1 |           −2 |    1 |
|          4 | Żądza  | Slash |         19 |         +4 |      1 |           −2 |    2 |

*Od ulepszenia 1:* [Po ataku] Odzyskuje 12 pkt Poczytalności  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Żądzę 1

*Od ulepszenia 3:* [Po ataku] Odzyskuje 18 pkt Poczytalności  
[Po ataku] Nakłada na 2 losowych sojuszników (poza sobą): Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Żądzę 2

#### Erozja: Pustka jest formą

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Slash |         21 |         −8 |      1 |           −2 |    1 |
|          3 | Żądza  | Slash |         25 |         −8 |      1 |           −2 |    1 |
|          4 | Żądza  | Slash |         25 |         −8 |      1 |           −2 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Żądzę 1  
Moneta 1: [Przy trafieniu reszką] Nakłada: Podatność 1  
Moneta 1: [Przy trafieniu reszką] Zyskuje: Podatność 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Po ataku] Nakłada na 2 losowych sojuszników (poza sobą): Wzrost Mocy Ataku 1  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na Żądzę 2  
Moneta 1: [Przy trafieniu] Nakłada: Podatność 2  
Moneta 1: [Przy trafieniu reszką] Zyskuje: Podatność 2

#### Pasywka: Opróżnienie

Co turę zyskuje: Wzrost Obrażeń od Żądzy 1. Jeśli własna Poczytalność jest poniżej 0, zyskuje jeszcze 1

### Ślepy Deszcz
TETH · Włóczęga Lis · Season 2: Reminiscence

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Obejdzie się… bez zbędnej troski!
- **Erozja E.G.O:** Tym razem… nie odchodź…

#### Przebudzenie: Ślepy Deszcz

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         19 |         +7 |      1 |           +2 |    1 |
|          3 | Obżarstwo | Penetrate |         26 |         +7 |      1 |           +2 |    1 |
|          4 | Obżarstwo | Penetrate |         26 |         +7 |      1 |           +2 |    2 |

*Od ulepszenia 1:* [Przed atakiem] Zyskuje: Oddech (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Przed atakiem] Zyskuje: Oddech (licznik +6)  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 4  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +2)

*Od ulepszenia 4:* [Przed atakiem] Zyskuje: Oddech (licznik +7)  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 3  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +3)

#### Erozja: Ślepy Deszcz

| Ulepszenie | Grzech    | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Penetrate |         22 |         −7 |      1 |           +2 |    1 |
|          3 | Obżarstwo | Penetrate |         29 |         −7 |      1 |           +2 |    1 |
|          4 | Obżarstwo | Penetrate |         29 |         −7 |      1 |           +2 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najniższym HP  
[Przed atakiem] Zyskuje: Oddech (licznik +5)  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najniższym HP  
[Przed atakiem] Zyskuje: Oddech (licznik +7)  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 4  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 4  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 2  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +2), Rozerwanie (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najniższym HP  
[Przed atakiem] Zyskuje: Oddech (licznik +7)  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 6  
Moneta 1: [Przy trafieniu] Nakłada: Rozerwanie 6  
Moneta 1: [Przy trafieniu] Nakłada na następną turę: Spętanie 3  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +3), Rozerwanie (licznik +3)

#### Pasywka: Oddech łowów

Po starciu zyskuje: Oddech 2  
W stanie przełamania zyskuje: Ochrona 2; po wyjściu z niego: Oddech 5

### Holiday
HE · Sandolph · Season 3: Bon Voyage [Cud w Dystrykcie 20]

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Zapakuję twój marny gniew… i obrzucę cię tym prezentem.
- **Erozja E.G.O:** Nawet płaczące dzieci… dostały prezenty…!

#### Przebudzenie: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         20 |        +11 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Po ataku] Nakłada na 2 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1  
Moneta 1: [Po ataku] 2 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Po ataku] Nakłada na 3 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1  
Moneta 1: [Po ataku] 3 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Po ataku] Nakłada na 4 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1  
Moneta 1: [Po ataku] 4 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności

#### Erozja: Holiday

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    3 |
|          3 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    4 |
|          4 | Gniew  | Hit |         34 |        −15 |      1 |           +3 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] HP -10% maks. HP  
Moneta 1: [Przy trafieniu] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu reszką] Nakłada: Podatność na typ o najwyższym rezonansie 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] HP -10% maks. HP  
Moneta 1: [Przy trafieniu] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu reszką] Nakłada: Podatność na typ o najwyższym rezonansie 2  
Moneta 1: [Po ataku reszką] Zyskuje: Wzrost Obrażeń od typu o najwyższym rezonansie 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] HP -10% maks. HP  
Moneta 1: [Przy trafieniu] Zadaje celowi 10 pkt obrażeń Poczytalności  
Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Nakłada: Podatność na typ o najwyższym rezonansie 2  
Moneta 1: [Po ataku reszką] Zyskuje: Wzrost Obrażeń od typu o najwyższym rezonansie 1

#### Pasywka: Sprawiedliwe prezenty

Gdy efektem umiejętności lub monety nakłada na innego sojusznika pozytywne wzmocnienie, nakłada na 1 losowego wroga moc 1 losowego efektu: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (maks. 5 razy na turę; maks. 5 razy na wroga; u Anomalii: na losową część).

### Więzy
WAW · Spętany Król · Season 4: Clear All Cathy

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nużące… Czyżbym musiała zająć się tym osobiście?
- **Erozja E.G.O:** Śmiesz… podważać moją władzę?!

#### Przebudzenie: Więzy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         20 |        +10 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 3:* [Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
Przy [Wybuch Drżenia] obrażenia przełamania +50%  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -9  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 4:* [Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
Przy [Wybuch Drżenia] obrażenia przełamania +100%  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -8  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 6  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

#### Erozja: Więzy

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Hit |         32 |        −14 |      1 |           +0 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
Przy [Wybuch Drżenia] obrażenia przełamania +50%  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +2)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)  
Przy [Wybuch Drżenia] obrażenia przełamania +50%  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 6  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Wywołuje: [Przekształcenie Amplitudy] (nowy rodzaj: [Drżenie - Pęknięcie])  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]

#### Pasywka: Wystawne Powitanie

Po własnym ataku, jeśli cel został przełamany lub zginął: zasoby E.G.O Pychy +1 i losowego innego typu +1 (maks. 3 razy na turę)

### Rozdzieracz Wymiarów
HE · Zabłąkany Pasażer · Season 4: Clear All Cathy [Morderstwo w Warp Expressie]

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nie odrywaj wzroku. Jeśli przegapisz choć chwilę, będziesz błądzić wiecznie.
- **Erozja E.G.O:** Którekolwiek drzwi otworzę… nie widać… drogi… mojej drogi…!

#### Przebudzenie: Rozdzieracz Wymiarów

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         21 |         +9 |      1 |           +5 |    3 |
|          4 | Zazdrość | Slash |         21 |         +9 |      1 |           +5 |    4 |

*Od ulepszenia 1:* [Przed atakiem] Przy najwyższym rezonansie co najmniej 4: waga ataku +1  
[Przed atakiem] Gdy [Ładunek] ma licznik poniżej 10, traci HP równe 15% maks. HP i zyskuje: [Ładunek] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +1% za punkt efektu [Ładunek] (maks. 10%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 1)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 1/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 3:* [Przed atakiem] Przy najwyższym rezonansie co najmniej 3: waga ataku +1  
[Przed atakiem] Gdy [Ładunek] ma licznik poniżej 10, traci HP równe 15% maks. HP i zyskuje: [Ładunek] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +1% za punkt efektu [Ładunek] (maks. 20%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 2)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 2/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 4:* [Przed atakiem] Waga ataku +(najwyższy rezonans - 2) (maks. 2)  
[Przed atakiem] Gdy [Ładunek] ma licznik poniżej 10, traci HP równe 10% maks. HP i zyskuje: [Ładunek] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +1% za punkt efektu [Ładunek] (maks. 30%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 2)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 3/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

#### Erozja: Rozdzieracz Wymiarów

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         32 |        −13 |      1 |           +5 |    3 |
|          4 | Zazdrość | Slash |         32 |        −13 |      1 |           +5 |    4 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie co najmniej 4: waga ataku +1  
[Przed atakiem] Jeśli [Ładunek] ma licznik poniżej maksimum, traci HP równe (brakujący licznik [Ładunek] x 1,5)% maks. HP i zyskuje: [Ładunek] (licznik do maksimum) (maks. zysk efektu [Ładunek]: 30. Te obrażenia nie obniżają HP do 0; z zaokrągleniem w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +2% za punkt efektu [Ładunek] (maks. 20%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 2)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 2/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Przy najwyższym rezonansie co najmniej 4: waga ataku +1  
[Przed atakiem] Jeśli [Ładunek] ma licznik poniżej maksimum, traci HP równe (brakujący licznik [Ładunek] x 1,2)% maks. HP i zyskuje: [Ładunek] (licznik do maksimum) (maks. zysk efektu [Ładunek]: 30. Te obrażenia nie obniżają HP do 0; z zaokrągleniem w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +2% za punkt efektu [Ładunek] (maks. 40%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 2)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 2/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)  
[Przed atakiem] Jeśli [Ładunek] ma licznik poniżej maksimum, traci HP równe (brakujący licznik [Ładunek])% maks. HP i zyskuje: [Ładunek] (licznik do maksimum) (maks. zysk efektu [Ładunek]: 30. Nie obniża HP do 0; zaokrągla w dół)  
[Przed atakiem] Zużywa: [Ładunek] (licznik maks. 40); obrażenia +2% za punkt efektu [Ładunek] (maks. 60%)  
Moneta 1: [Przy trafieniu] Nakłada: [Pęknięcie Wymiaru] o wartości ([Ładunek] - 1) (maks. 4)  
Moneta 1: [Przy trafieniu] Za wartość [Ładunek] zyskuje na następną turę: [Przyspieszenie] 1, [Obciążenie] 1 (maks. 3/umiejętność)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

#### Pasywka: Błądzący

Maks. licznik efektu [Ładunek] +5  
Umiejętności zużywające [Ładunek] (licznik) zadają +2% obrażeń za każdy punkt ([Ładunek] - 1) (maks. 10%)

### Zaczarowana Kula
HE · Strzelec Zaczarowanej Kuli · Walpurgisnacht - V

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Rzeczywiście, jak mówiłeś. Zaczarowana kula, która trafi każdego.
- **Aktywacja E.G.O:** Moja kula zawsze leci w to samo miejsce. Nieuchronnie. Bez krzty przypadku.
- **Aktywacja E.G.O:** Skoro strzeliłam aż tutaj, nie ma odwrotu. Nawet jeśli po pociągnięciu spustu dotrę tylko do piekła.
- **Aktywacja E.G.O:** Nie proś mnie o litość. Przede mną nie zostanie nic.
- **Aktywacja E.G.O:** Bez wahania. Ucisz wszystko, co staje na drodze, i ruszaj wzdłuż lądowego horyzontu.
- **Aktywacja E.G.O:** Zrozpaczone serce płonie na czarno, a jednak nie znika. Tylko wzbiera przenikliwym chłodem.
- **Aktywacja E.G.O:** Choćbym pragnęła rozpaczy, cel kuli… jest przesądzony!
- **Erozja E.G.O:** Wystrzelono zaczarowaną kulę, która trafi każdego.
- **Erozja E.G.O:** Przyjmij swój los. Ta kula nie chybi.
- **Erozja E.G.O:** Mając tę kulę, czułam, że mogę wszystko.
- **Erozja E.G.O:** Bez sprawiedliwości i bez złej woli. Po prostu strzelać, jak popadnie.
- **Erozja E.G.O:** Bez żadnej zmiany. Wzdłuż morskiego horyzontu przeszyć wszystkich.
- **Erozja E.G.O:** W końcu zostanę w tym piekle sama.
- **Erozja E.G.O:** Choćbym nie miała woli, by iść naprzód, kula… leci naprzód. Na zawsze.

#### Przebudzenie: Zaczarowana Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         22 |        +14 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Obrażenia +1% za każde 3 punkty efektu [Oparzenie] celu (maks. 10%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Oparzenie]: [Czarny Płomień] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 3:* Obrażenia +2% za każde 3 punkty efektu [Oparzenie] celu (maks. 20%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Oparzenie]: [Czarny Płomień] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 4:* Obrażenia +3% za każde 3 punkty efektu [Oparzenie] celu (maks. 30%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Oparzenie]: [Czarny Płomień] 4  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

#### Erozja: Zaczarowana Kula

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Penetrate |         40 |        −20 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +1% za każde 3 punkty efektu [Oparzenie] celu (maks. 10%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Oparzenie]: [Czarny Płomień] 3  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +2% za każde 3 punkty efektu [Oparzenie] celu (maks. 20%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Oparzenie]: [Czarny Płomień] 5  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +([Zaczarowana Kula] / 3)) (z zaokrągleniem w dół)  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Obrażenia +3% za każde 3 punkty efektu [Oparzenie] celu (maks. 30%)  
[Przed atakiem] Jeśli [Zaczarowana Kula] wynosi 0, zyskuje: [Zaczarowana Kula] 1.  
- Wartość efektu [Zaczarowana Kula] wyznacza wystrzeliwany pocisk  
· [Pierwsza Zaczarowana Kula]  
· [Druga Zaczarowana Kula]  
· [Trzecia Zaczarowana Kula]  
· [Czwarta Zaczarowana Kula]  
· [Piąta Zaczarowana Kula]  
· [Szósta Zaczarowana Kula]  
· [Siódma Zaczarowana Kula]  
[Po ataku] Zyskuje efekt [Zaczarowana Kula] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)  
[Po ataku] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Oparzenie]: [Czarny Płomień] 7  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] o wartości efektu [Zaczarowana Kula]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +([Zaczarowana Kula] / 2)) (zaokrągla w dół)  
Moneta 1: [Przy trafieniu] Nakłada: [Czarny Płomień] o wartości [Zaczarowana Kula] (maks. 1 raz na turę na każdy cel)

#### Pasywka: Siedem kul

Przy trafieniu podstawową umiejętnością ataku nakłada: [Oparzenie] o wartości ([Zaczarowana Kula] / 3) (maks. 3 razy na turę)  
- Tożsamość Outis Lobotomy E.G.O::Zaczarowana Kula nakłada zamiast tego: [Oparzenie] o wartości efektu [Zaczarowana Kula] (maks. 3 razy na turę)  
- Jeśli [Oparzenie] celu ma moc co najmniej 30, zamiast powyższego efektu nakłada: [Czarny Płomień] 1 (maks. 2 razy na turę)

### Ja pokażę nożyce, a ty?
ZAYIN · Pobawisz się ze mną? · Season 7: Kumo no ito · oti on akA

*E.G.O: Outis*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** …Nie uwierzyłeś. Przecież wyraźnie mówiłam, że pokażę nożyce!
- **Erozja E.G.O:** Nożyce biją kamień. Hi, hi. Więc ty. Przegrałeś!

#### Przebudzenie: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         12 |        +12 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Przy ataku jednostronnym efekt [Przy trafieniu całą monetą] tej umiejętności nie działa  
[Po wygranym starciu] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 4)  
[Po przegranym starciu] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 20)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 6% swoich maks. HP (1 raz na umiejętność)  
- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Gwoździe] 1

*Od ulepszenia 3:* Przy ataku jednostronnym efekt [Przy trafieniu całą monetą] tej umiejętności nie działa  
[Po wygranym starciu] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 5)  
[Po przegranym starciu] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 25)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 8% swoich maks. HP (1 raz na umiejętność)  
- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Gwoździe] 1

*Od ulepszenia 4:* Przy ataku jednostronnym efekt [Przy trafieniu całą monetą] tej umiejętności nie działa  
[Po wygranym starciu] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 6)  
[Po przegranym starciu] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 30)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu całą monetą] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 10% swoich maks. HP (1 raz na umiejętność)  
- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 2  
Moneta 1: [Przy trafieniu] Nakłada: [Klątwa] 1  
Moneta 1: [Przy trafieniu] Nakłada: [Gwoździe] 1

#### Erozja: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Przy rezonansie Zazdrości 2 lub wyższym: moc końcowa +1  
[Po wygranym starciu] Waga ataku +1 za każde 2 rezonansu Zazdrości (maks. 2)  
[Po przegranym starciu] Zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 20)  
[Po przegranym starciu] Ta umiejętność nakłada: [Igła], [Gwoździe] w ilości +1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Gwoździe] 1

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +1 za każde 2 rez. Zazdrości (maks. 2)  
[Po wygranym starciu] Waga ataku +1 za każde 2 rez. Zazdrości (maks. 2)  
[Po przegranym starciu] Tarcza: (rez. Zazdrości x 5) (maks. 25)  
[Po przegranym starciu] Ta umiejętność nakłada +1: [Igła], [Klątwa], [Gwoździe]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Gwoździe] 1

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +1 za każde 2 rez. Zazdrości (maks. 3)  
[Po wygranym starciu] Waga ataku +1 za każde 2 rez. Zazdrości (maks. 2)  
[Po przegranym starciu] Tarcza: (rez. Zazdrości x 5) (maks. 30)  
[Po przegranym starciu] Ta umiejętność nakłada +1: [Igła], [Klątwa], [Gwoździe]  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Igła] 3  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada: [Klątwa] 2  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada: [Gwoździe] 1

#### Pasywka: Kara dla przegranego: klątwa

Po wygranym starciu zadaje celowi 4 pkt obrażeń od Zazdrości  
- Jeśli HP celu lub własne HP jest poniżej 33%, nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę)  
- W turze, w której zadziałał E.G.O Gift Laleczka Klątwy, ta pasywka nie nakłada: [Spadek Mocy]
