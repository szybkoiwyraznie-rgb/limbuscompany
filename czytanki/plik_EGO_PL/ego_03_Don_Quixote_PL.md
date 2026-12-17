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

| Karta                       | Podtytuł                          |
| --------------------------- | --------------------------------- |
| La Sangre de Sancho         | Podstawowe E.G.O Don Quixote      |
| Wodny Pęcherz               | Wyłączny Sprzęt E.G.O Don Quixote |
| Słup Telegraficzny          | Wyłączny Sprzęt E.G.O Don Quixote |
| Dożywotni Gulasz            | Wyłączny Sprzęt E.G.O Don Quixote |
| Kamień Życzeń               | Wyłączny Sprzęt E.G.O Don Quixote |
| Elektryczny Wrzask          | Wyłączny Sprzęt E.G.O Don Quixote |
| Pragnienie-Mircalla         | Wyłączny Sprzęt E.G.O Don Quixote |
| Czerwony Arkusz             | Wyłączny Sprzęt E.G.O Don Quixote |
| W Imię Miłości i Nienawiści | Wyłączny Sprzęt E.G.O Don Quixote |
| Ja pokażę nożyce, a ty?     | Wyłączny Sprzęt E.G.O Don Quixote |

## Karty

### La Sangre de Sancho
ZAYIN · Standard

*Podstawowe E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Oto sposobność, by służyć mości Barwnemu Fikserowi! Naprzó-ód! Rosynancie!!!
- **Aktywacja E.G.O:** Gnaj, Rosynancie! Sprawiedliwość zwycięży!
- **Aktywacja E.G.O:** Gnajmy, Rosynancie! Raz za razem, aż sięgniemy marzenia!

#### Przebudzenie: La Sangre de Sancho

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         12 |        +11 |      1 |           +2 |    1 |
|          4 | Żądza  | Penetrate |         12 |        +14 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 4 Krwawienia

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada 6 Krwawienia  
Moneta 1: [Trafienie Awersem] Odzyskuje HP równy 50% zadanych obrażeń

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada 8 Krwawienia  
Moneta 1: [Przy Trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Wariant inscenizacyjny: La Sangre de Sancho

*Wersja inscenizacyjna z karty „La Sangre de Sancho” — sprzęt wyłącznie do scen, ta sama Pasywka.*

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         12 |        +11 |      1 |           +2 |    1 |
|          4 | Żądza  | Penetrate |         12 |        +14 |      1 |           +2 |    1 |

Moneta 1: [Przy Trafieniu] nakłada 8 [Krwawienie]  
Moneta 1: [Przy Trafieniu] Odzyskuje HP równe 50% zadanych obrażeń

#### Pasywka: Nadmierna pasja

Przy trafieniu jeżeli cel ma [Krwawienie], odzyskuje 3 HP

### Wodny Pęcherz
HE · Bezgłowa Ryba · Season 1: Orientation

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przyjmijże i to!
- **Erozja E.G.O:** …Zmiażdżyć.

#### Przebudzenie: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         15 |        +18 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         20 |        +18 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         20 |        +18 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje 15 obrażeń SP

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje 25 obrażeń SP  
Moneta 1: jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, zadaje dodatkowe obrażenia równe 30% zadanych obrażeń

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Wybuch Drżenia  
Moneta 1: [Przy Trafieniu] zadaje 25 obrażeń SP  
Moneta 1: jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, zadaje dodatkowe obrażenia równe 30% zadanych obrażeń  
Moneta 1: [Przy Trafieniu] Nakłada 2 Zatonięcia

#### Erozja: Wodny Pęcherz

| Ulepszenie | Grzech        | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Przygnębienie | Hit |         37 |        −25 |      1 |           +0 |    1 |
|          3 | Przygnębienie | Hit |         42 |        −25 |      1 |           +0 |    1 |
|          4 | Przygnębienie | Hit |         42 |        −25 |      1 |           +0 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] Nakłada 5 Drżenia  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Zatonięcie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 7 [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 7 [Zatonięcie]  
Moneta 1: jeżeli cel NIE jest Przełamany, w Niskim Moralu ani w Panice, zadaje dodatkowe obrażenia równe 50% zadanych obrażeń

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada 10 [Drżenie]  
Moneta 1: [Przy Trafieniu] nakłada 10 [Zatonięcie]  
Moneta 1: jeżeli cel NIE jest Przełamany, w Niskim Moralu ani w Panice, zadaje dodatkowe obrażenia równe 50% zadanych obrażeń

#### Pasywka: Fala przygnębienia

Cel najbardziej prawej Umiejętności na panelu sterowania traci na koniec Ataku tej Umiejętności (2 x Rezonans Absolutny Przygnębienia) SP  
(celami bez SP są jednostki otrzymujące zamiast tego obrażenia Przygnębienia)

### Słup Telegraficzny
HE · Zaułkowy Pies Stróżujący · Standard

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Ha! Wszystkich przypiekę piorunem!!!

#### Przebudzenie: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         14 |         +8 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         18 |         +8 |      1 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |         18 |         +8 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Trafienie Awersem] daje wszystkim sojusznikom Liczniki [Ładunek] proporcjonalnie do Rezonansu Zazdrości.

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek]  
Moneta 1: [Koniec Ataku] daje wszystkim sojusznikom Liczniki [Ładunek] proporcjonalnie do Rezonansu Zazdrości.

#### Erozja: Słup Telegraficzny

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         16 |        +10 |      1 |           +0 |    1 |
|          3 | Zazdrość | Penetrate |         19 |        +10 |      1 |           +0 |    1 |
|          4 | Zazdrość | Penetrate |         19 |        +10 |      1 |           +0 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek] i 10 [Rozerwanie]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek] i 10 [Rozerwanie]  
Moneta 1: [Trafienie Awersem] daje wszystkim sojusznikom +10 Licznika [Ładunek], 5 [Wrażliwość] i 10 [Rozerwanie]

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] zyskuje +10 Licznika [Ładunek] i 10 [Rozerwanie]  
Moneta 1: [Koniec Ataku] daje wszystkim sojusznikom 5 [Wrażliwość], 10 [Rozerwanie] i +12 Licznika [Ładunek]

#### Pasywka: Chaotyczne wyładowanie

Początek walki: losowy sojusznik posiadający [Ładunek] zyskuje +(Rezonans Absolutny Zazdrości / 2) Licznika [Ładunek]

### Dożywotni Gulasz
TETH · Bazylizupa · Season 1: Orientation [Hell’s Chicken]

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Hej, ty!!!!!! Skosztujże zupy, nim odejdziesz!!!!
- **Erozja E.G.O:** Bleee… z-zjedz…

#### Przebudzenie: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         18 |         +4 |      1 |           +3 |    1 |
|          3 | Żądza  | Hit |         21 |         +4 |      1 |           +3 |    1 |
|          4 | Żądza  | Hit |         21 |         +4 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 25%)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika Oparzenia

*Od ulepszenia 3:* [Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 50%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Oparzenia o 3

*Od ulepszenia 4:* [Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 50%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik Oparzenia o 3

*Od ulepszenia 5:* +1 do Mocy Końcowej za każde 4 (sumy [Oparzenie] i [Krwawienie]) na celu głównym (maks. 3)  
[Przed Atakiem] za każde 6 posiadanych zasobów E.G.O Żądzy nakłada następnej tury 1 [Wzrost Mocy Żądzy] sojusznikom według Kolejności Przydziału (maks. 5 jednostek)  
[Przed Atakiem] zadaje +6% obrażeń za każdy 1 posiadany zasób E.G.O Żądzy (maks. 120%)  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada +3 Licznika [Krwawienie]

#### Erozja: Dożywotni Gulasz

| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Hit |         19 |         +5 |      1 |           +3 |    1 |
|          3 | Żądza  | Hit |         22 |         +5 |      1 |           +3 |    1 |
|          4 | Żądza  | Hit |         22 |         +5 |      1 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje jednostkę z najwyższym HP  
  
[Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 25%)  
Następnie zużywa (Rezonans Żądzy) zasobów Żądzy; +5% obrażeń za każdy zużyty zasób  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Oparzenia

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje jednostkę z najwyższym HP  
  
[Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 50%)  
Następnie zużywa (Rezonans Żądzy) zasobów Żądzy; +10% obrażeń za każdy zużyty zasób  
Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Oparzenie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje jednostkę z najwyższym HP  
  
[Przed Atakiem] zwiększa obrażenia proporcjonalnie do posiadanych zasobów E.G.O Żądzy (do 50%)  
Następnie zużywa (Rezonans Żądzy) zasobów Żądzy; +10% obrażeń za każdy zużyty zasób  
Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Oparzenie]

*Od ulepszenia 5:* [Bez Rozróżnienia]  
Atakuje jednostkę z najwyższym HP  
  
+1 do Mocy Końcowej za każde 4 (sumy [Oparzenie] i [Krwawienie]) na celu głównym (maks. 3)  
[Przed Atakiem] za każde 6 posiadanych zasobów E.G.O Żądzy nakłada następnej tury 1 [Wzrost Mocy Żądzy] i 1 [Wzrost Obrażeń Żądzy] sojusznikom według Kolejności Przydziału (maks. 5 jednostek)  
[Przed Atakiem]  
- zadaje +5% obrażeń za każdy 1 posiadany zasób E.G.O Żądzy (maks. 100%)  
- następnie zużywa (Rezonans Żądzy x 2) zasobów E.G.O Żądzy (maks. 8)  
- zadaje +20% obrażeń za każdy 1 zużyty zasób (maks. 160%)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Oparzenie]  
Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Krwawienie]

#### Pasywka: Kocioł obżarstwa

Na początku tury zamienia 2 losowe zasoby E.G.O innego Grzechu niż Żądza na 1 zasób E.G.O Żądzy

#### Pasywka: Kocioł obżarstwa

Na początku tury zamienia 1 losowy zasób E.G.O innego Grzechu niż Żądza na 1 zasób E.G.O Żądzy  
- przy 20+ zasobach E.G.O Żądzy ten efekt się nie uruchamia; zamiast tego ta jednostka zyskuje 1 [Wzrost Mocy Żądzy]  
  
Umiejętności Podstawowe Żądzy zadają +1% obrażeń za każdy posiadany zasób Żądzy przed atakiem (maks. 10%)

### Kamień Życzeń
TETH · Układanie Pagodek · Standard

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Nuże, pomódlmy się! Niechaj ten kamień ochoczo w ciebie trafi!
- **Erozja E.G.O:** Żarliwie… módl się… bo inaczej… spotka cię nieszczęście…

#### Przebudzenie: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         18 |         +9 |      1 |           −2 |    1 |
|          4 | Lenistwo | Hit |         18 |         +9 |      1 |           −2 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 3  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Drżenie]

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 2 [Paraliż]

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada +4 Licznika [Krwawienie]  
Moneta 1: [Przy Trafieniu] Nakłada 5 [Drżenie]  
Moneta 1: [Trafienie Awersem] nakłada 2 [Paraliż]

#### Erozja: Kamień Życzeń

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Hit |         24 |        −10 |      1 |           −2 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Trafienie Krytyczne] wyzwala [Wybuch Drżenia]  
Moneta 1: [Trafienie Krytyczne] nakłada 4 [Krwawienie]  
Moneta 1: [Trafienie Rewersem] wyzwala [Wybuch Drżenia]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]; następnie zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Trafienie Krytyczne] wyzwala [Wybuch Drżenia]  
Moneta 1: [Trafienie Krytyczne] nakłada 6 [Krwawienie]  
Moneta 1: [Trafienie Rewersem] wyzwala [Wybuch Drżenia]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]; następnie zmniejsza Licznik [Drżenie] celu o 2

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Trafienie Krytyczne] wyzwala [Wybuch Drżenia]  
Moneta 1: [Trafienie Krytyczne] nakłada 8 [Krwawienie]  
Moneta 1: [Trafienie Rewersem] wyzwala [Wybuch Drżenia]  
Moneta 1: [Przy Trafieniu] wyzwala [Wybuch Drżenia]; następnie zmniejsza Licznik [Drżenie] celu o 2

#### Pasywka: Rozwalona kamienna wieża

zyskuje 2 [Oddech] i +2 Licznika [Oddech] przy pokonaniu wroga posiadającego [Krwawienie] (maks. 3 razy na turę)

### Elektryczny Wrzask
TETH · Śniąca Elektryczna Owca · Season 4: Clear All Cathy

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Jakiej barwy jest ta elektryczna iskra… w twych oczach?!
- **Erozja E.G.O:** Nie odbieraj mi… już niczego…

#### Przebudzenie: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         19 |         +8 |      1 |           +3 |    2 |

*Od ulepszenia 1:* [Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 1)  
[Przed Atakiem] jeżeli ta jednostka ma 20+ Licznika [Ładunek], zużywa 20 Liczników [Ładunek], zadając +30% obrażeń  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] zadaje +((Rezonans Zazdrości - 3) x 5)% obrażeń (maks. 15)  
[Przed Atakiem] przy 20+ Licznika [Ładunek] zużywa 20, zadając +35% obrażeń  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 3)  
[Przed Atakiem] zadaje +((Rezonans Zazdrości - 3) x 10)% obrażeń (maks. 30)  
[Przed Atakiem] przy 20+ Licznika [Ładunek] zużywa 20, zadając +40% obrażeń  
Moneta 1: [Przy Zabiciu] zyskuje +2 Licznika [Ładunek]

#### Erozja: Elektryczny Wrzask

| Ulepszenie | Grzech   | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Penetrate |         28 |        −12 |      1 |           +5 |    2 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 1)  
[Przed Atakiem] zadaje +((Rezonans Zazdrości - 3) x 5)% obrażeń (maks. 15%)  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 20 zużywa 1,5% Maks. HP za każdy brakujący Licznik [Ładunek], podnosząc Licznik [Ładunek] do 20  
[Przed Atakiem] zużywa do 20 Liczników [Ładunek], zadając +2,5% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 50%)  
Moneta 1: [Przy Zabiciu] zyskuje +3 Licznika [Ładunek]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 2)  
[Przed Atakiem] zadaje +((Rezonans Zazdrości - 3) x 8)% obrażeń (maks. 24%)  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 20 zużywa 1,5% Maks. HP za każdy brakujący Licznik [Ładunek], podnosząc Licznik [Ładunek] do 20  
[Przed Atakiem] zużywa do 20 Liczników [Ładunek], zadając +3,5% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 70%)  
Moneta 1: [Przy Zabiciu] zyskuje +3 Licznika [Ładunek]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 3)  
[Przed Atakiem] zadaje +((Rezonans Zazdrości - 3) x 12)% obrażeń (maks. 36%)  
[Przed Atakiem] przy Liczniku [Ładunek] niższym niż 20 zużywa 1%% Maks. HP za każdy brakujący Licznik [Ładunek], podnosząc Licznik [Ładunek] do 20  
[Przed Atakiem] zużywa do 20 Liczników [Ładunek], zadając +5% obrażeń za każdy zużyty Licznik [Ładunek] (maks. 100%)  
Moneta 1: [Przy Zabiciu] zyskuje +3 Licznika [Ładunek]

#### Pasywka: Wrzask niczym burza

Jeżeli cel ginie na koniec Umiejętności Cięcia lub Grzechu Zazdrości tej jednostki, następnej tury zyskuje 1 [Wzrost Mocy Ataku] (1 raz na turę)

### Pragnienie-Mircalla
WAW · Czterysta Róż · Season 5: Oblivion

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Chłonąc bez końca wszelką krew… tak…! Kwitnij w zachwycie, kwitnij, kwitnij!
- **Erozja E.G.O:** Nie znacie naszego pragnienia! Spiję choćby waszą krew… i rozkwitnę… jeszcze… jeszcze czerwieniej!

#### Przebudzenie: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |          3 |         +3 |      4 |           +3 |    5 |
|          4 | Żądza  | Penetrate |          3 |         +3 |      4 |           +3 |    7 |

*Od ulepszenia 1:* Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
+1 do Mocy Starcia za każde 100 [Skonsumowana Krwawa uczta] tej jednostki (maks. 2)  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 50, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: zadaje +0,1% obrażeń za każdy [Krwawa uczta (wspólna)] (maks. 10%)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: przy 100+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 10%)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: przy 200+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 20%)  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: przy 300+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 30%)  
Moneta 4: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 3)

*Od ulepszenia 3:* Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
jeżeli cel ma 10+ [Krwawienie], +1 do Mocy Monety  
+1 do Mocy Starcia za każde 100 [Skonsumowana Krwawa uczta] tej jednostki (maks. 3)  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 75, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: zadaje +0,1% obrażeń za każdy [Krwawa uczta (wspólna)] (maks. 10%)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: przy 100+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 15%)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: przy 200+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 25%)  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: przy 300+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 40%)  
Moneta 4: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 3)

*Od ulepszenia 4:* Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
+1 do Mocy Monety za każde 10 [Krwawienie] celu (maks. 2)  
+1 do Mocy Starcia za każde 100 [Skonsumowana Krwawa uczta] tej jednostki (maks. 5)  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 100, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Koniec Ataku] przez 3 tury traci 10 SP na koniec tury.  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: zadaje +0,1% obrażeń za każdy [Krwawa uczta (wspólna)] (maks. 10%)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: przy 100+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 20%)  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: przy 200+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 30%)  
Moneta 4: [Moneta Niezniszczalna]  
Moneta 4: przy 300+ [Krwawa uczta (wspólna)]: zadaje +0,1% obrażeń za każdą wartość (maks. 50%)  
Moneta 4: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 4)

#### Erozja: Pragnienie - Mircalla

| Ulepszenie | Grzech | Typ       | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | --------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Penetrate |         30 |        −10 |      2 |           +5 |    5 |
|          4 | Żądza  | Penetrate |         30 |        −10 |      2 |           +5 |    7 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
jeżeli cel ma 10+ [Krwawienie], -1 do Mocy Monety  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 150, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Przed Atakiem] zyskuje 20 [Krwawienie] i natychmiast wywołuje [Krwawienie]. Traci 2 Licznika [Krwawienie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Krwawienie] za każde 50 [Krwawa uczta (wspólna)] (maks. 10).  
Moneta 1: [Przy Trafieniu] przy 100- [Krwawa uczta], nakłada 10 [Krwawienie]  
Moneta 2: Zadaje +5% obrażeń za każde 100 [Krwawa uczta (wspólna)] (maks. 25%)  
Moneta 2: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 3)  
Moneta 2: [Trafienie po Wygranym Starciu] leczy 50% zadanych obrażeń HP (maks. 10)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
jeżeli cel ma 10+ [Krwawienie], -1 do Mocy Monety  
przy 200+ [Skonsumowana Krwawa uczta] tej jednostki, -1 do Mocy Monety  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 150, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Przed Atakiem] zyskuje 20 [Krwawienie] i natychmiast wywołuje [Krwawienie]. Traci 2 Licznika [Krwawienie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Krwawienie] za każde 50 [Krwawa uczta (wspólna)] (maks. 10).  
Moneta 1: [Przy Trafieniu] przy 100- [Krwawa uczta], nakłada 10 [Krwawienie]  
Moneta 2: Zadaje +10% obrażeń za każde 100 [Krwawa uczta (wspólna)] (maks. 50%)  
Moneta 2: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 4)  
Moneta 2: [Trafienie po Wygranym Starciu] leczy 50% zadanych obrażeń HP (maks. 10)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Podczas użycia tej Umiejętności HP tej jednostki nie spada poniżej 1.  
jeżeli cel ma 10+ [Krwawienie], -1 do Mocy Monety  
przy 200+ [Skonsumowana Krwawa uczta] tej jednostki, -1 do Mocy Monety  
[Przed Atakiem] przy [Krwawa uczta] niższym niż 150, nakłada 1 [Krwawienie] przy każdym trafieniu  
[Przed Atakiem] zyskuje 20 [Krwawienie] i natychmiast wywołuje [Krwawienie]. Traci 2 Licznika [Krwawienie]  
Moneta 1: [Przy Trafieniu] nakłada 1 [Krwawienie] za każde 50 [Krwawa uczta (wspólna)] (maks. 10).  
Moneta 1: [Przy Trafieniu] przy 100- [Krwawa uczta], nakłada 10 [Krwawienie]  
Moneta 2: zadaje +20% obrażeń za każde 100 [Krwawa uczta (wspólna)] (maks. 100%)  
Moneta 2: [Trafienie po Wygranym Starciu] nakłada [Spragniona Róża] proporcjonalnie do najwyższego Rezonansu Absolutnego Żądzy (maks. 5)  
Moneta 2: [Trafienie po Wygranym Starciu] leczy 50% zadanych obrażeń HP (maks. 10)

#### Pasywka: Strzelisty szkarłatny kwiat

Za każdym razem gdy wystąpi 10+ obrażeń od [Krwawienie], odzyskuje 1 SP (maks. 10 na turę)

### Czerwony Arkusz
HE · Aby Nikt Nie Płakał · Season 6: Zàng Huā Yín

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Hu, hu! Spośród tych niezliczonych życzeń… któreż pragniesz spełnić?!
- **Erozja E.G.O:** Uff… Nadzieje, żądze, wszelkie strapienia skruszę…! I wyzwolę cię!

#### Przebudzenie: Czerwony Arkusz

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         16 |         +4 |      2 |           +3 |    3 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] nakłada (4 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 4) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] nakłada (4 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: zadaje +3% obrażeń za każdy [Spleciony Talizman Klątwy] celu (maks. 30%)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 4) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] nakłada (4 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: zadaje +5% obrażeń za każdy [Spleciony Talizman Klątwy] celu (maks. 50%)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 4, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 4) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

#### Erozja: Czerwony Arkusz

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Slash |         26 |        −10 |      2 |           +5 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada (6 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: zadaje +5% obrażeń za każdy [Spleciony Talizman Klątwy] celu (maks. 50%)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 3) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada (6 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: zadaje +10% obrażeń za każdy [Spleciony Talizman Klątwy] celu (maks. 100%)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 3, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 3) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
Moneta 1: [Przy Trafieniu] nakłada (6 + Rezonans Obżarstwa) [Spleciony Talizman Klątwy] (maks. 10)  
Moneta 2: zadaje +10% obrażeń za każdy [Spleciony Talizman Klątwy] celu (maks. 100%)  
Moneta 2: [Przy Trafieniu] nakłada ([Spleciony Talizman Klątwy] celu / 2) [Rozerwanie] (maks. 4, zaokrąglone w dół)  
Moneta 2: [Przy Trafieniu] nakłada +([Spleciony Talizman Klątwy] celu / 3) Licznika [Rozerwanie] (maks. 2, zaokrąglone w dół)

#### Pasywka: Talizman osłabienia

Przy trafieniu Umiejętnościami tej jednostki: jeżeli cel ma 15+ [Rozerwanie] albo ta jednostka zadała Trafienie Krytyczne, nakłada 1 [Spadek Poziomu Obrony] (maks. 6)  
- gdy ten efekt Pasywnego się uruchamia, nie kumuluje się z efektem E.G.O Gift „Stara Drewniana Lalka”.

### W Imię Miłości i Nienawiści
WAW · Królowa Nienawiści · Walpurgisnacht - VI

*Wyłączny Sprzęt E.G.O Don Quixote*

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

*Od ulepszenia 1:* [Przed Atakiem] nakłada 1 [Inkantacja Czarodziejki] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)  
  
[Przed Atakiem] zyskuje +([Ładunek] - 1) Wagi Ataku (maks. 3)  
  
[Koniec Ataku]  zużywa wszystkie Liczniki [Ładunek] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Ładunek])% HP  (maks. 5 sojuszników, maks. 5%)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Magical Arcana]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +1 Licznika [Ładunek] (maks. 5 na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Awersem] nakłada [Znak Złoczyńcy] na cel główny następnej tury  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Rozerwanie] (maks. 2)

*Od ulepszenia 3:* [Przed Atakiem] nakłada 1 [Inkantacja Czarodziejki] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)  
- jeżeli ta jednostka ma [Pojawia się Czarodziejka!], zamiast tego nakłada 2 [Inkantacja Czarodziejki] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)  
  
[Przed Atakiem] zyskuje +([Ładunek] - 1) Wagi Ataku (maks. 5)  
  
[Koniec Ataku] zużywa wszystkie Liczniki [Ładunek] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Ładunek])% HP (maks. 5 sojuszników, maks. 8%)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Magical Arcana]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +1 Licznika [Ładunek] (maks. 5 na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Awersem] nakłada [Znak Złoczyńcy] na cel główny następnej tury  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Rozerwanie] (maks. 3)

*Od ulepszenia 4:* [Przed Atakiem] nakłada 1 [Inkantacja Czarodziejki] na (1 + (Rezonans Zazdrości / 2)) losowych innych sojuszników (maks. 4 sojuszników)  
- jeżeli ta jednostka ma [Pojawia się Czarodziejka!], zamiast tego nakłada 2 [Inkantacja Czarodziejki] na (1 + (Rezonans Zazdrości / 2)) losowych innych sojuszników (maks. 4 sojuszników)  
  
[Przed Atakiem] zyskuje +([Ładunek] - 1) Wagi Ataku (maks. 5)  
- jeżeli ta jednostka ma [Pojawia się Czarodziejka!], zamiast tego zyskuje +([Ładunek]) Wagi Ataku (maks. 5)  
  
[Koniec Ataku] zużywa wszystkie Liczniki [Ładunek] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Ładunek])% HP (maks. 5 sojuszników, maks. 10%)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Magical Arcana]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +2 Licznika [Ładunek] (10 razy na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] nakłada [Znak Złoczyńcy] na cel główny następnej tury  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Rozerwanie] (maks. 4)  
Moneta 2: - jeżeli ta jednostka ma [Pojawia się Czarodziejka!], nakłada +1 Licznika [Rozerwanie]

#### Erozja: Maximized Reversed Arcana Slave - Erasure of Hatred

| Ulepszenie | Grzech   | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | --- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Hit |         31 |        −12 |      2 |           +5 |    5 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +([Ładunek]) Wagi Ataku (maks. 5)  
  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek], zadając +1% więcej obrażeń za każdy zużyty Licznik [Ładunek] (maks. 20%)  
  
[Przed Atakiem] jeżeli cel główny ma [Znak Złoczyńcy], zadaje +3% obrażeń za każde [Ładunek] (maks. 15%)  
  
[Przed Atakiem] +5% obrażeń za każde 3 Rezonansu Zazdrości (maks. 10%, zaokrąglone w dół)  
  
[Przed Atakiem] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Histeria]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +1 Licznika [Ładunek] (maks. 7 razy na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Rewersem] nakłada [Znak Złoczyńcy] na cel główny następnej tury  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Zatonięcie] (maks. 2)

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +([Ładunek]) Wagi Ataku (maks. 5)  
- jeżeli ta jednostka ma [Transformacja Wsteczna - Odwrócona], zamiast tego zyskuje +([Ładunek] + 1) Wagi Ataku (maks. 5)  
  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek], zadając +2% więcej obrażeń za każdy zużyty Licznik [Ładunek] (maks. 40%)  
  
[Przed Atakiem] jeżeli cel główny ma [Znak Złoczyńcy], zadaje +5% obrażeń za każde [Ładunek] (maks. 25%)  
- jeżeli ta jednostka ma [Histeria], zamiast tego zadaje +7% obrażeń za każde [Ładunek] (maks. 35%)  
  
[Przed Atakiem] +7% obrażeń za każde 2 Rezonansu Zazdrości (maks. 21%, zaokrąglone w dół)  
  
[Przed Atakiem] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Histeria]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +2 Licznika [Ładunek] (10 razy na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Trafienie Rewersem] nakłada [Znak Złoczyńcy] na cel główny następnej tury  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Zatonięcie] (maks. 3)

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
[Przed Atakiem] zyskuje +([Ładunek]) Wagi Ataku (maks. 5)  
- jeżeli ta jednostka ma [Transformacja Wsteczna - Odwrócona], zamiast tego zyskuje +([Ładunek] + 1) Wagi Ataku (maks. 5)  
  
[Przed Atakiem] zużywa wszystkie Liczniki [Ładunek], zadając +2,5% więcej obrażeń za każdy zużyty Licznik [Ładunek] (maks. 50%)  
  
[Przed Atakiem] jeżeli cel główny ma [Znak Złoczyńcy], zadaje +5% obrażeń za każde [Ładunek] (maks. 25%)  
- jeżeli ta jednostka ma [Histeria], zamiast tego zadaje +10% obrażeń za każde [Ładunek] (maks. 50%)  
  
[Przed Atakiem] +10% obrażeń za każde 2 Rezonansu Zazdrości (maks. 30%, zaokrąglone w dół)  
  
[Przed Atakiem] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)  
  
[Koniec Ataku] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [Histeria]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] zyskuje +2 Licznika [Ładunek] (14 razy na turę)  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze [Znak Złoczyńcy] na główny cel  
Moneta 2: [Przy Trafieniu] nakłada ([Ładunek] - 1) [Zatonięcie] (maks. 4)  
Moneta 2: - jeżeli ta jednostka ma [Transformacja Wsteczna - Odwrócona], nakłada +1 Licznika [Zatonięcie]

#### Pasywka: Obwód predyspozycji Arcana

zyskuje 1 [Ładunek] za każde skumulowane zużycie 10 Liczników [Ładunek]  
- jeżeli ta jednostka już zyskuje [Ładunek] zużywając własne Liczniki [Ładunek], ten efekt nie kumuluje się z tamtym  
- Umiejętności Podstawowego Ataku tej jednostki zużywające Liczniki [Ładunek]: zadają +5% obrażeń za każde własne [Ładunek] (maks. 25%)  
  
Jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 dodatkowe użycie Umiejętności 3

### Ja pokażę nożyce, a ty?
ZAYIN · Pobawisz się ze mną? · Season 7: Kumo no ito · oti on akA

*Wyłączny Sprzęt E.G.O Don Quixote*

*Kwestie bojowe tej karty:*

- **Aktywacja E.G.O:** Przegrałeś! Reguły to reguły… nuże, dawajże tu to ramię!
- **Erozja E.G.O:** Przyjaciel! Przyjaciel przyszedł! No, to… p-pokażę nożyce…! A ty co pokażesz?!

#### Przebudzenie: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |         12 |        +12 |      1 |           +2 |    3 |

*Od ulepszenia 1:* [Koniec Ataku po Wygranym Starciu] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po 2% HP i 5 SP każdego (maks. 3 jednostek)  
[Przegrane Starcie] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. 20)  
[Przegrane Starcie] zadaje +100% obrażeń celowi głównemu  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie po Wygranym Starciu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]

*Od ulepszenia 3:* [Koniec Ataku po Wygranym Starciu] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po 4% HP i 5 SP każdego (maks. 4 jednostek)  
[Przegrane Starcie] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. 25)  
[Przegrane Starcie] zadaje +150% obrażeń celowi głównemu  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie po Wygranym Starciu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]

*Od ulepszenia 4:* [Koniec Ataku po Wygranym Starciu] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po 6% HP i 5 SP każdego (maks. 4 jednostek)  
[Przegrane Starcie] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. 30)  
[Przegrane Starcie] zadaje +200% obrażeń celowi głównemu  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Trafienie po Wygranym Starciu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]

#### Erozja: Ja pokażę nożyce, a ty?

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zazdrość | Slash |          4 |         +4 |      3 |           +3 |    3 |

*Od ulepszenia 1:* [Bez Rozróżnienia]  
Atakuje losowy cel  
przy Rezonansie Zazdrości 2+ +1 do Mocy Końcowej  
[Wygrane Starcie] zadaje +60% obrażeń celowi głównemu  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 20)  
[Przegrane Starcie] ta Umiejętność nakłada +1 więcej [Spadek Mocy]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 3: [Przy Trafieniu] Nakłada 6 [Krwawienie]

*Od ulepszenia 3:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Końcowej za każde 2 Rezonansu Zazdrości (maks. 2)  
[Wygrane Starcie] zadaje +80% obrażeń celowi głównemu  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 25)  
[Przegrane Starcie] ta Umiejętność nakłada +1 więcej [Spadek Mocy]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 3: [Przy Trafieniu] Nakłada 6 [Krwawienie]

*Od ulepszenia 4:* [Bez Rozróżnienia]  
Atakuje losowy cel  
+1 do Mocy Końcowej za każde 2 Rezonansu Zazdrości (maks. 3)  
[Wygrane Starcie] zadaje +100% obrażeń celowi głównemu  
[Przegrane Starcie] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 30)  
[Przegrane Starcie] ta Umiejętność nakłada +1 więcej [Spadek Mocy]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] nakłada 1 [Spadek Mocy] następnej tury (1 raz na turę na cel)  
Moneta 3: [Przy Trafieniu] Nakłada 6 [Krwawienie]

#### Pasywka: Teraz kolej waćpana połknąć igłę…!

Umiejętności Zazdrości zadają +10% obrażeń  
- te Umiejętności zadają +1% więcej obrażeń za każdy 1 Rezonans Zazdrości (maks. 7%)  
  
Na początku tury zyskuje [Wzrost Poziomu Ataku] równy (skumulowane obrażenia HP otrzymane przez tę jednostkę w tej walce (wliczając obrażenia Tarczy) / 20) (maks. 3)  
  
Początek walki: przy Rezonansie Absolutnym Zazdrości nakłada 1 [Igła] na wszystkich wrogów (w walkach skupionych na wszystkich Częściach)
