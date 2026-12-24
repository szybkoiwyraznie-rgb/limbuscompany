# Limbus Company — Don Quixote: E.G.O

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

| Karta                       | Podtytuł                  |
| --------------------------- | ------------------------- |
| La Sangre de Sancho         | Bazowe E.G.O: Don Quixote |
| Wodny Pęcherz               | E.G.O: Don Quixote        |
| Słup Telegraficzny          | E.G.O: Don Quixote        |
| Dożywotni Gulasz            | E.G.O: Don Quixote        |
| Kamień Życzeń               | E.G.O: Don Quixote        |
| Elektryczny Wrzask          | E.G.O: Don Quixote        |
| Pragnienie-Mircalla         | E.G.O: Don Quixote        |
| Czerwony Arkusz             | E.G.O: Don Quixote        |
| W Imię Miłości i Nienawiści | E.G.O: Don Quixote        |
| Ja pokażę nożyce, a ty?     | E.G.O: Don Quixote        |
| TV Special: Christmas Shift | Don Quixote’s E.G.O Gear  |

## Karty

### La Sangre de Sancho
ZAYIN · Standard

*Bazowe E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto sposobność, by służyć mości Barwnemu Fikserowi! Naprzó-ód! Rosynancie!!!
- **Aktywacja E.G.O:** Gnaj, Rosynancie! Sprawiedliwość zwycięży!
- **Aktywacja E.G.O:** Gnajmy, Rosynancie! Raz za razem, aż sięgniemy marzenia!

#### Przebudzenie: La Sangre de Sancho

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         12 |        +11 |      1 |           +2 |    1 |
|          4 | Żądza  | Penetrate |         12 |        +14 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Nakłada: Krwawienie 4

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 6  
Moneta 1: [Przy trafieniu orłem] Odzyskuje HP równe 50% zadanych obrażeń

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: Krwawienie 8  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Wariant inscenizacyjny: La Sangre de Sancho

*Wersja inscenizacyjna z karty „La Sangre de Sancho” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         12 |        +11 |      1 |           +2 |    1 |
|          4 | Żądza  | Penetrate |         12 |        +14 |      1 |           +2 |    1 |

Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 8  
Moneta 1: [Przy trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Pasywka: Nadmierna pasja

Przy trafieniu: jeśli cel ma efekt [Krwawienie], odzyskuje 3 pkt HP

### Wodny Pęcherz
HE · Bezgłowa Ryba · Season 1: Orientation

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przyjmijże i to!
- **Erozja E.G.O:** …Zmiażdżyć.

#### Przebudzenie: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         15 |        +18 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         20 |        +18 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         20 |        +18 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu orłem] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 15 pkt obrażeń Poczytalności

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 25 pkt obrażeń Poczytalności  
Moneta 1: Jeśli cel jest w stanie przełamania, niskiego morale lub paniki, dodatkowe obrażenia równe 30% zadanych obrażeń

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Wywołuje: Wybuch Drżenia  
Moneta 1: [Przy trafieniu] Zadaje celowi 25 pkt obrażeń Poczytalności  
Moneta 1: Jeśli cel jest w stanie przełamania, niskiego morale lub paniki, dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 2

#### Erozja: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         37 |        −25 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         42 |        −25 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         42 |        −25 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 5  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 5

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 7  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 7  
Moneta 1: Jeśli cel nie jest w stanie przełamania, niskiego morale ani paniki, dodatkowe obrażenia równe 50% zadanych obrażeń

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: Drżenie 10  
Moneta 1: [Przy trafieniu] Nakłada: Zatonięcie 10  
Moneta 1: Jeśli cel nie jest w stanie przełamania, niskiego morale ani paniki, dodatkowe obrażenia równe 50% zadanych obrażeń

#### Pasywka: Fala przygnębienia

Po ataku zadaje celowi atakowanemu umiejętnością najbardziej na prawo na panelu sterowania obrażenia Poczytalności: (pełny rezonans Przygnębienia x 2)  
(celom bez Poczytalności zadaje je jako obrażenia od Przygnębienia)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Standard

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ha! Wszystkich przypiekę piorunem!!!

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         14 |         +8 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         18 |         +8 |      1 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |         18 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10)

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10)  
Moneta 1: [Przy trafieniu orłem] Nakłada na wszystkich sojuszników licznik Ładunku proporcjonalnie do rezonansu Zazdrości.

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10)  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników licznik Ładunku proporcjonalnie do rezonansu Zazdrości.

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         16 |        +10 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         19 |        +10 |      1 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |         19 |        +10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10), Rozerwanie 10

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10), Rozerwanie 10  
Moneta 1: [Przy trafieniu orłem] Nakłada na wszystkich sojuszników: Podatność 5, Rozerwanie 10, Ładunek (licznik +10)

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Zyskuje: Ładunek (licznik +10), Rozerwanie 10  
Moneta 1: [Po ataku] Nakłada na wszystkich sojuszników: Podatność 5, Rozerwanie 10, Ładunek (licznik +12)

#### Pasywka: Chaotyczne wyładowanie

Na początku walki licznik Ładunku losowego sojusznika z efektem [Ładunek] rośnie o (pełny rezonans Zazdrości / 2)

### Dożywotni Gulasz
TETH · Basilisoup · Season 1: Orientation [Hell’s Chicken]

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Hej, ty!!!!!! Skosztujże zupy, nim odejdziesz!!!!
- **Erozja E.G.O:** Bleee… z-zjedz…

#### Przebudzenie: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         18 |         +4 |      1 |           +3 |    1 |
|          3 | Żądza  | Hit |         21 |         +4 |      1 |           +3 |    1 |
|          4 | Żądza  | Hit |         21 |         +4 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 25%)  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +1)

*Od ulepszenia 3:* [Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +3)

*Od ulepszenia 4:* [Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 50%)  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +3)

*Od ulepszenia 5:* Moc końcowa +1 za każde 4 sumy efektów [Oparzenie] i [Krwawienie] głównego celu (maks. 3)  
[Przed atakiem] Za każde 6 posiadanych zasobów E.G.O Żądzy nakłada na następną turę, w kolejności składu: [Wzrost Mocy Żądzy] 1 (maks. 5 osób)  
[Przed atakiem] Obrażenia +6% za każdy posiadany zasób E.G.O Żądzy (maks. 120%)  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)

#### Erozja: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         19 |         +5 |      1 |           +3 |    1 |
|          3 | Żądza  | Hit |         22 |         +5 |      1 |           +3 |    1 |
|          4 | Żądza  | Hit |         22 |         +5 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje cel z najwyższym obecnym HP  
  
[Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 25%)  
Następnie zużywa zasoby Żądzy w liczbie równej rezonansowi Żądzy. Obrażenia +5% za każdy zużyty zasób  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje cel z najwyższym obecnym HP  
  
[Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 50%)  
Następnie zużywa zasoby Żądzy w liczbie równej rezonansowi Żądzy. Obrażenia +10% za każdy zużyty zasób  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +4)

*Od ulepszenia 4:* [Na oślep]  
Atakuje cel z najwyższym obecnym HP  
  
[Przed atakiem] Obrażenia rosną proporcjonalnie do posiadanych zasobów E.G.O Żądzy (maks. 50%)  
Następnie zużywa zasoby Żądzy w liczbie równej rezonansowi Żądzy. Obrażenia +10% za każdy zużyty zasób  
Moneta 1: [Przy trafieniu] Nakłada: Oparzenie (licznik +4)

*Od ulepszenia 5:* [Na oślep]  
Atakuje cel z najwyższym obecnym HP  
  
Moc końcowa +1 za każde 4 sumy efektów [Oparzenie] i [Krwawienie] głównego celu (maks. 3)  
[Przed atakiem] Za każde 6 posiadanych zasobów E.G.O Żądzy nakłada na następną turę, w kolejności składu: [Wzrost Mocy Żądzy] 1, [Wzrost Obrażeń od Żądzy] 1 (maks. 5 osób)  
[Przed atakiem]  
- Obrażenia +5% za każdy posiadany zasób E.G.O Żądzy (maks. 100%)  
- Następnie zużywa zasoby Żądzy w liczbie (rezonans Żądzy x 2) (maks. 8)  
- Obrażenia +20% za każdy zużyty zasób (maks. 160%)  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Nakłada: [Oparzenie] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +4)

#### Pasywka: Kocioł obżarstwa

Na początku tury zamienia 2 zasoby E.G.O losowego typu innego niż Żądza na 1 zasób E.G.O Żądzy

#### Pasywka: Kocioł obżarstwa

Na początku tury zamienia 1 zasób E.G.O losowego typu innego niż Żądza na 1 zasób E.G.O Żądzy  
- Od 20 zasobów E.G.O Żądzy ten efekt nie działa; zamiast tego zyskuje: [Wzrost Mocy Żądzy] 1  
  
Przed atakiem umiejętnością podstawową typu Żądza: obrażenia +1% za każdy posiadany zasób E.G.O Żądzy (maks. 10%)

### Kamień Życzeń
TETH · Okrążanie Pagody · Standard

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nuże, pomódlmy się! Niechaj ten kamień ochoczo w ciebie trafi!
- **Erozja E.G.O:** Żarliwie… módl się… bo inaczej… spotka cię nieszczęście…

#### Przebudzenie: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         +9 |      1 |           −2 |    1 |
|          4 | Lenistwo | Hit |         18 |         +9 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +3)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 4

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Paraliż] 2

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] (licznik +4)  
Moneta 1: [Przy trafieniu] Nakłada: [Drżenie] 5  
Moneta 1: [Przy trafieniu orłem] Nakłada: [Paraliż] 2

#### Erozja: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         24 |        −10 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 4  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie]: licznik -2

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 6  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie]: licznik -2

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu krytycznym] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu krytycznym] Nakłada: [Krwawienie] 8  
Moneta 1: [Przy trafieniu reszką] Wywołuje: [Wybuch Drżenia]  
Moneta 1: [Przy trafieniu] Wywołuje: [Wybuch Drżenia]. [Drżenie]: licznik -2

#### Pasywka: Rozwalona kamienna wieża

Po zabiciu wroga z efektem [Krwawienie] zyskuje: Oddech (moc 2, licznik +2) (3 razy na turę)

### Elektryczny Wrzask
TETH · Śniąca Elektryczna Owca · Season 4: Clear All Cathy

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jakiej barwy jest ta elektryczna iskra… w twych oczach?!
- **Erozja E.G.O:** Nie odbieraj mi… już niczego…

#### Przebudzenie: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         19 |         +8 |      1 |           +3 |    2 |

*Od ulepszenia 1:* [Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 1)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik co najmniej 20, zużywa 20 licznika efektu [Ładunek]: obrażenia +30%  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 3:* [Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 2)  
[Przed atakiem] Obrażenia rosną o (rezonans Zazdrości - 3) x 5% (maks. 15%)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik co najmniej 20, zużywa 20 licznika efektu [Ładunek]: obrażenia +35%  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

*Od ulepszenia 4:* [Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 3)  
[Przed atakiem] Obrażenia rosną o (rezonans Zazdrości - 3) x 10% (maks. 30%)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik co najmniej 20, zużywa 20 licznika efektu [Ładunek]: obrażenia +40%  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +2)

#### Erozja: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         28 |        −12 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 1)  
[Przed atakiem] Obrażenia rosną o (rezonans Zazdrości - 3) x 5% (maks. 15%)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik poniżej 20, zużywa 1,5% maks. HP za każdy brakujący 1 i podnosi ten licznik do 20  
[Przed atakiem] Zużywa do 20 licznika efektu [Ładunek]: obrażenia +2,5% za każdy zużyty 1 (maks. 50%)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +3)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 2)  
[Przed atakiem] Obrażenia rosną o (rezonans Zazdrości - 3) x 8% (maks. 24%)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik poniżej 20, zużywa 1,5% maks. HP za każdy brakujący 1 i podnosi ten licznik do 20  
[Przed atakiem] Zużywa do 20 licznika efektu [Ładunek]: obrażenia +3,5% za każdy zużyty 1 (maks. 70%)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +3)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o (rezonans Zazdrości - 2) (maks. 3)  
[Przed atakiem] Obrażenia rosną o (rezonans Zazdrości - 3) x 12% (maks. 36%)  
[Przed atakiem] Jeśli [Ładunek] na sobie ma licznik poniżej 20, zużywa 1% maks. HP za każdy brakujący 1 i podnosi ten licznik do 20  
[Przed atakiem] Zużywa do 20 licznika efektu [Ładunek]: obrażenia +5% za każdy zużyty 1 (maks. 100%)  
Moneta 1: [Po zabiciu wroga] Zyskuje: [Ładunek] (licznik +3)

#### Pasywka: Wrzask niczym burza

Jeśli po własnej umiejętności typu Cięcie lub typu Zazdrość cel zginął, zyskuje na następną turę: [Wzrost Mocy Ataku] 1 (1 raz na turę)

### Pragnienie-Mircalla
WAW · Czterysta Róż · Season 5: Oblivion

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Chłonąc bez końca wszelką krew… tak…! Kwitnij w zachwycie, kwitnij, kwitnij!
- **Erozja E.G.O:** Nie znacie naszego pragnienia! Spiję choćby waszą krew… i rozkwitnę… jeszcze… jeszcze czerwieniej!

#### Przebudzenie: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          3 |         +3 |      4 |           +3 |    5 |
|          4 | Żądza  | Penetrate |          3 |         +3 |      4 |           +3 |    7 |

*Od ulepszenia 1:* Podczas używania tej umiejętności HP nie spada poniżej 1.  
Siła starcia +1 za każde 100 efektu [Łącznie Zużyta Krwawa Uczta] na sobie (maks. 2)  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 50, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Obrażenia +0,1% za każdy punkt efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10%)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Od 100 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 10%)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Od 200 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 20%)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: Od 300 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 30%)  
Moneta 4: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 3)

*Od ulepszenia 3:* Podczas używania tej umiejętności HP nie spada poniżej 1.  
Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety +1  
Siła starcia +1 za każde 100 efektu [Łącznie Zużyta Krwawa Uczta] na sobie (maks. 3)  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 75, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Obrażenia +0,1% za każdy punkt efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10%)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Od 100 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 15%)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Od 200 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 25%)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: Od 300 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 40%)  
Moneta 4: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 3)

*Od ulepszenia 4:* Podczas używania tej umiejętności HP nie spada poniżej 1.  
Moc monety +1 za każde 10 efektu [Krwawienie] celu (maks. 2)  
Siła starcia +1 za każde 100 efektu [Łącznie Zużyta Krwawa Uczta] na sobie (maks. 5)  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 100, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Po ataku] Przez 3 tury na koniec tury Poczytalność -10.  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: Obrażenia +0,1% za każdy punkt efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10%)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: Od 100 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 20%)  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: Od 200 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 30%)  
Moneta 4: [Niezniszczalna Moneta]  
Moneta 4: Od 300 efektu [Wspólnie Zużyta Krwawa Uczta]: obrażenia +0,1% za punkt (maks. 50%)  
Moneta 4: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 4)

#### Erozja: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         30 |        −10 |      2 |           +5 |    5 |
|          4 | Żądza  | Penetrate |         30 |        −10 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Podczas używania tej umiejętności HP nie spada poniżej 1.  
Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety -1  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 150, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Przed atakiem] Zyskuje: [Krwawienie] 20, po czym aktywuje się ten efekt. [Krwawienie]: licznik -2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1 za 50 efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10)  
Moneta 1: [Przy trafieniu] Jeśli [Krwawa Uczta] wynosi 100 lub mniej, nakłada: [Krwawienie] 10  
Moneta 2: Obrażenia +5% za każde 100 punktów efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 25%)  
Moneta 2: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 3)  
Moneta 2: [Trafienie po wygranym starciu] Odzyskuje HP równe 50% zadanych obrażeń HP (maks. 10)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Podczas używania tej umiejętności HP nie spada poniżej 1.  
Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety -1  
Jeśli [Łącznie Zużyta Krwawa Uczta] na sobie wynosi co najmniej 200: moc monety -1  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 150, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Przed atakiem] Zyskuje: [Krwawienie] 20, po czym aktywuje się ten efekt. [Krwawienie]: licznik -2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1 za 50 efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10)  
Moneta 1: [Przy trafieniu] Jeśli [Krwawa Uczta] wynosi 100 lub mniej, nakłada: [Krwawienie] 10  
Moneta 2: Obrażenia +10% za każde 100 punktów efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 50%)  
Moneta 2: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 4)  
Moneta 2: [Trafienie po wygranym starciu] Odzyskuje HP równe 50% zadanych obrażeń HP (maks. 10)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Podczas używania tej umiejętności HP nie spada poniżej 1.  
Jeśli [Krwawienie] celu wynosi co najmniej 10: moc monety -1  
Jeśli [Łącznie Zużyta Krwawa Uczta] na sobie wynosi co najmniej 200: moc monety -1  
[Przed atakiem] Jeśli [Krwawa Uczta] wynosi poniżej 150, przy każdym trafieniu nakłada: [Krwawienie] 1  
[Przed atakiem] Zyskuje: [Krwawienie] 20, po czym aktywuje się ten efekt. [Krwawienie]: licznik -2  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 1 za 50 efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 10)  
Moneta 1: [Przy trafieniu] Jeśli [Krwawa Uczta] wynosi 100 lub mniej, nakłada: [Krwawienie] 10  
Moneta 2: Obrażenia +20% za 100 efektu [Wspólnie Zużyta Krwawa Uczta] (maks. 100%)  
Moneta 2: [Trafienie po wygranym starciu] Nakłada: [Spragniona Róża] wg najwyższego pełnego rezonansu Żądzy (maks. 5)  
Moneta 2: [Trafienie po wygranym starciu] Odzyskuje HP równe 50% zadanych obrażeń HP (maks. 10)

#### Pasywka: Strzelisty szkarłatny kwiat

Za każdym razem, gdy efekt [Krwawienie] zadaje co najmniej 10 obrażeń, odzyskuje 1 pkt Poczytalności (maks. 10 na turę)

### Czerwony Arkusz
HE · Aby Nikt Nie Płakał · Season 6: Zàng Huā Yín

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Hu, hu! Spośród tych niezliczonych życzeń… któreż pragniesz spełnić?!
- **Erozja E.G.O:** Uff… Nadzieje, żądze, wszelkie strapienia skruszę…! I wyzwolę cię!

#### Przebudzenie: Czerwony Arkusz

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         16 |         +4 |      2 |           +3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 4 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 4)) (maks. 2, w dół)

*Od ulepszenia 3:* Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 4 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: Obrażenia +3% za punkt efektu [Splątany Talizman Klątwy] celu (maks. 30%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 4)) (maks. 2, w dół)

*Od ulepszenia 4:* Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 4 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: Obrażenia +5% za punkt efektu [Splątany Talizman Klątwy] celu (maks. 50%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 4, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 4)) (maks. 2, w dół)

#### Erozja: Czerwony Arkusz

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżarstwo | Slash |         26 |        −10 |      2 |           +5 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 6 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: Obrażenia +5% za punkt efektu [Splątany Talizman Klątwy] celu (maks. 50%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 3)) (maks. 2, w dół)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 6 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: Obrażenia +10% za punkt efektu [Splątany Talizman Klątwy] celu (maks. 100%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 3, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 3)) (maks. 2, w dół)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moneta 1: [Przy trafieniu] Nakłada: [Splątany Talizman Klątwy] 6 + (rezonans Obżarstwa) (maks. 10)  
Moneta 2: Obrażenia +10% za punkt efektu [Splątany Talizman Klątwy] celu (maks. 100%)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] ([Splątany Talizman Klątwy] celu / 2) (maks. 4, w dół)  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] (licznik +([Splątany Talizman Klątwy] celu / 3)) (maks. 2, w dół)

#### Pasywka: Talizman osłabienia

Przy trafieniu własną umiejętnością: jeśli [Rozerwanie] celu wynosi co najmniej 15 lub zadano obrażenia krytyczne, nakłada: [Spadek Poziomu Obrony] 1 (maks. 6)  
- Gdy działa efekt tej pasywki, nie aktywuje się razem z efektem E.G.O Gift “Stara Drewniana Lalka”.

### W Imię Miłości i Nienawiści
WAW · Królowa Nienawiści · Walpurgisnacht - VI

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Arcana Slave!
- **Aktywacja E.G.O:** Ty, coś błękitniejszy nad sprawiedliwość, ty, coś czerwieńszy nad miłość,
- **Aktywacja E.G.O:** na imię twe, w przeznaczeniu pogrzebane,
- **Aktywacja E.G.O:** przysięgam tu oto na światło:
- **Aktywacja E.G.O:** tym nienawistnym bytom, co drogę nam zastępują,
- **Aktywacja E.G.O:** złączywszy moc moją i twoją, ukażemy wielką potęgę miłości…
- **Erozja E.G.O:** O nienawistny bycie, co drogę mi zastępujesz…
- **Erozja E.G.O:** Kh… Ty, coś ni dobrem, ni złem, co zniknąć winno…
- **Erozja E.G.O:** Wielką potęgę miłości…
- **Erozja E.G.O:** Ha. Po co to wszystko.
- **Erozja E.G.O:** Ktoś musi być czarnym charakterem. I tym kimś jesteś ty.
- **Erozja E.G.O:** Zostałam wybrana… Nie jestem taka jak wy, jestem inna!!!

#### Przebudzenie: W Imię Miłości i Nienawiści - Major Arcana Slave!!!

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         16 |         +5 |      2 |           +3 |    5 |

*Od ulepszenia 1:* [Przed atakiem] Nakłada na 1 + (rezonans Zazdrości / 3) losowych sojuszników (bez siebie): [Inkantacja Magicznej Dziewczyny] 1 (maks. 3)  
  
[Przed atakiem] Waga ataku rośnie o (wartość efektu [Ładunek] - 1) (maks. 3)  
  
[Po ataku] Zużywa cały licznik efektu [Ładunek]; 2 + (rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje (zużyty licznik)% HP (maks. 5 os., maks. 5%)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Magical Arcana] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1) (maks. 5 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] równe (wartość efektu [Ładunek] - 1) (maks. 2)

*Od ulepszenia 3:* [Przed atakiem] Nakłada na 1 + (rezonans Zazdrości / 3) losowych sojuszników (bez siebie): [Inkantacja Magicznej Dziewczyny] 1 (maks. 3)  
- Jeśli ma efekt [Wkracza Magiczna Dziewczyna!], zamiast tego na 1 + (rezonans Zazdrości / 3) nakłada: [Inkantacja Magicznej Dziewczyny] 2 (maks. 3)  
  
[Przed atakiem] Waga ataku rośnie o (wartość efektu [Ładunek] - 1) (maks. 5)  
[Po ataku] Zużywa cały licznik efektu [Ładunek]; 2 + (rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje (zużyty licznik)% HP (maks. 5 os., maks. 8%)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Magical Arcana] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1) (maks. 5 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu orłem] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] równe (wartość efektu [Ładunek] - 1) (maks. 3)

*Od ulepszenia 4:* [Przed atakiem] Nakłada na 1 + (rezonans Zazdrości / 2) losowych sojuszników (bez siebie): [Inkantacja Magicznej Dziewczyny] 1 (maks. 4)  
- Jeśli ma efekt [Wkracza Magiczna Dziewczyna!], zamiast tego na 1 + (rezonans Zazdrości /  2) nakłada: [Inkantacja Magicznej Dziewczyny] 2 (maks. 4)  
  
[Przed atakiem] Waga ataku rośnie o (wartość efektu [Ładunek] - 1) (maks. 5)  
- Jeśli ma efekt [Wkracza Magiczna Dziewczyna!], zamiast tego waga ataku rośnie o wartość efektu [Ładunek] (maks. 5)  
  
[Po ataku] Zużywa cały licznik efektu [Ładunek]; 2 + (rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje (zużyty licznik)% HP (maks. 5 os., maks. 10%)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Magical Arcana] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2) (maks. 10 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Rozerwanie] równe (wartość efektu [Ładunek] - 1) (maks. 4)  
Moneta 2: - Jeśli ma efekt [Wkracza Magiczna Dziewczyna!], nakłada: [Rozerwanie] (licznik +1)

#### Erozja: Maximized Reversed Arcana Slave - Erasure of Hatred

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         31 |        −12 |      2 |           +5 |    5 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o wartość efektu [Ładunek] (maks. 5)  
  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek]: obrażenia +1% za każdy zużyty 1 (maks. 20%)  
  
[Przed atakiem] Jeśli główny cel ma efekt [Znak Złoczyńcy]: obrażenia +3% za każdy punkt efektu [Ładunek] (maks. 15%)  
  
[Przed atakiem] Obrażenia +5% za każde 3 rezonansu Zazdrości (maks. 10%, z zaokrągleniem w dół)  
  
[Przed atakiem] Moc bazowa -12 za każdą zniszczoną monetę (maks. -24)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Histeria] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +1) (maks. 7 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu reszką] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] równe (wartość efektu [Ładunek] - 1) (maks. 2)

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o wartość efektu [Ładunek] (maks. 5)  
- Jeśli ma efekt [Zwrot Wstecz - Reversed], zamiast tego waga ataku rośnie o (wartość efektu [Ładunek] + 1) (maks. 5)  
  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek]: obrażenia +2% za każdy zużyty 1 (maks. 40%)  
  
[Przed atakiem] Jeśli główny cel ma efekt [Znak Złoczyńcy]: obrażenia +5% za każdy punkt efektu [Ładunek] (maks. 25%)  
- Jeśli ma efekt [Histeria], zamiast tego obrażenia +7% za każdy punkt efektu [Ładunek] (maks. 35%)  
  
[Przed atakiem] Obrażenia +7% za każde 2 rezonansu Zazdrości (maks. 21%, z zaokrągleniem w dół)  
  
[Przed atakiem] Moc bazowa -12 za każdą zniszczoną monetę (maks. -24)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Histeria] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2) (maks. 10 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu reszką] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] równe (wartość efektu [Ładunek] - 1) (maks. 3)

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
[Przed atakiem] Waga ataku rośnie o wartość efektu [Ładunek] (maks. 5)  
- Jeśli ma efekt [Zwrot Wstecz - Reversed], zamiast tego waga ataku rośnie o (wartość efektu [Ładunek] + 1) (maks. 5)  
  
[Przed atakiem] Zużywa cały licznik efektu [Ładunek]: obrażenia +2,5% za każdy zużyty 1 (maks. 50%)  
  
[Przed atakiem] Jeśli główny cel ma efekt [Znak Złoczyńcy]: obrażenia +5% za każdy punkt efektu [Ładunek] (maks. 25%)  
- Jeśli ma efekt [Histeria], zamiast tego obrażenia +10% za każdy punkt efektu [Ładunek] (maks. 50%)  
  
[Przed atakiem] Obrażenia +10% za każde 2 rezonansu Zazdrości (maks. 30%, z zaokrągleniem w dół)  
  
[Przed atakiem] Moc bazowa -12 za każdą zniszczoną monetę (maks. -24)  
  
[Po ataku] Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), zyskuje: [Histeria] 1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Przy trafieniu] Zyskuje: [Ładunek] (licznik +2) (maks. 14 na turę)  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 2: [Przy trafieniu] Nakłada na następną turę na główny cel: [Znak Złoczyńcy]  
Moneta 2: [Przy trafieniu] Nakłada: [Zatonięcie] równe (wartość efektu [Ładunek] - 1) (maks. 4)  
Moneta 2: - Jeśli ma efekt [Zwrot Wstecz - Reversed], nakłada: [Zatonięcie] (licznik +1)

#### Pasywka: Obwód predyspozycji Arcana

Za każde łącznie 10 licznika efektu [Ładunek] zużyte w walce zyskuje: [Ładunek] 1  
- Nie kumuluje się, jeśli już zyskuje efekt [Ładunek] za zużywanie własnego licznika  
- Obrażenia podstawowych umiejętności ataku zużywających własny licznik efektu [Ładunek] +5% za każdy punkt efektu [Ładunek] na sobie (maks. 25%)  
  
Jeśli to Don Quixote (Lobotomy E.G.O::W Imię Miłości i Nienawiści), dochodzi 1 kopia Umiejętności 3

### Ja pokażę nożyce, a ty?
ZAYIN · Pobawisz się ze mną? · Season 7: Kumo no ito · oti on akA

*E.G.O: Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przegrałeś! Reguły to reguły… nuże, dawajże tu to ramię!
- **Erozja E.G.O:** Przyjaciel! Przyjaciel przyszedł! No, to… p-pokażę nożyce…! A ty co pokażesz?!

#### Przebudzenie: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         12 |        +12 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Koniec ataku po wygranym starciu] (2 + rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje 2% swojego maks. HP i 5 pkt Poczytalności (maks. 3)  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 20)  
[Po przegranym starciu] Obrażenia zadawane głównemu celowi +100%  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Trafienie po wygranym starciu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4

*Od ulepszenia 3:* [Koniec ataku po wygranym starciu] (2 + rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje 4% swojego maks. HP i 5 pkt Poczytalności (maks. 4)  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 25)  
[Po przegranym starciu] Obrażenia zadawane głównemu celowi +150%  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Trafienie po wygranym starciu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4

*Od ulepszenia 4:* [Koniec ataku po wygranym starciu] (2 + rezonans Zazdrości / 2) sojuszników z najniższym % HP odzyskuje 6% swojego maks. HP i 5 pkt Poczytalności (maks. 4)  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 30)  
[Po przegranym starciu] Obrażenia zadawane głównemu celowi +200%  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 1: [Trafienie po wygranym starciu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 1: [Przy trafieniu] Nakłada: [Krwawienie] 4

#### Erozja: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          4 |         +4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Na oślep]  
Atakuje losowy cel  
Przy rezonansie Zazdrości co najmniej 2: moc końcowa +1  
[Po wygranym starciu] Obrażenia zadawane głównemu celowi +60%  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 20)  
[Po przegranym starciu] Ta umiejętność nakłada: [Spadek Mocy] +1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 6

*Od ulepszenia 3:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +1 za każde 2 pkt rezonansu Zazdrości (maks. 2)  
[Po wygranym starciu] Obrażenia zadawane głównemu celowi +80%  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 25)  
[Po przegranym starciu] Ta umiejętność nakłada: [Spadek Mocy] +1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 6

*Od ulepszenia 4:* [Na oślep]  
Atakuje losowy cel  
Moc końcowa +1 za każde 2 rezonansu Zazdrości (maks. 3)  
[Po wygranym starciu] Obrażenia zadawane głównemu celowi +100%  
[Po przegranym starciu] Tarcza: rezonans Zazdrości x 5 (maks. 30)  
[Po przegranym starciu] Ta umiejętność nakłada: [Spadek Mocy] +1  
Moneta 1: [Niezniszczalna Moneta]  
Moneta 2: [Niezniszczalna Moneta]  
Moneta 3: [Niezniszczalna Moneta]  
Moneta 3: [Przy trafieniu] Nakłada na następną turę: [Spadek Mocy] 1 (1 raz na turę na każdy cel)  
Moneta 3: [Przy trafieniu] Nakłada: [Krwawienie] 6

#### Pasywka: Teraz kolej waćpana połknąć igłę…!

Obrażenia umiejętności typu Zazdrość +10%  
- Za każdy 1 rezonansu Zazdrości obrażenia tych umiejętności dodatkowo +1% (maks. 7%)  
  
Na początku tury zyskuje: [Wzrost Poziomu Ataku] w liczbie (obrażenia HP otrzymane łącznie w tej walce, wliczając obrażenia Tarczy, / 20) (maks. 3)  
  
Jeśli na początku walki nastąpił pełny rezonans Zazdrości, nakłada na wszystkich wrogów: [Igła] 1 (w skupionej walce liczy się część)

### TV Special: Christmas Shift
— · The Tenth Reindeer · —

*Don Quixote’s E.G.O Gear*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Phew...! I'faith, what an unrelentingly busy day it is! Ah, is that yet another gift to box? A wrapping here, a ribbon there...! And lo, 'tis done!
- **Aktywacja E.G.O:** Phew...! I'faith, what an unrelentingly busy day it is! Ah, is that yet another gift to box?
- **Aktywacja E.G.O:** A wrapping here, a ribbon there...! And lo, 'tis done!
- **Erozja E.G.O:** Kegh... Yay... *choke* no... more... overtime...
- **Erozja E.G.O:** ... Fie! FIE!! I could have perished and taken time off this holiday!!!
