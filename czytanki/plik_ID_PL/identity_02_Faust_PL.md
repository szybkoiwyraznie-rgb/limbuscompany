# Limbus Company — Faust: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `pl`; wpisy bez przekładu pozostają w oryginale (angielskim); liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Fatal, ×0,5 = Endured).
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Akta więźnia

> Grzesznica, która opracowała silnik Mephistophelesa, autobusu Limbus Company.
> Twierdzi, że w całym Mieście nikt nie dorównuje jej wiedzą ani mądrością,
> i nie ma w tym przesady. Może pana razić jej postawa, jakby rozmawiała
> z Kierownikiem wyłącznie z konieczności. Ponieważ tę samą wyniosłość,
> skrywaną przed światem, okazuje wszystkim, nie ma szans na poprawę;
> zalecamy po prostu kiwnąć głową. To geniusz jak nikt inny, ale my
> nie wiemy, jak z niego korzystać. Może to pan odkryje?

## Katalog Identity

| Rzadkość | Identity                                 |           Sezon | Grzech wyróżniony | Słowa kluczowe        |
| -------: | ---------------------------------------- | --------------: | ----------------- | --------------------- |
|        0 | LCB Grzesznik                            |               0 | Pycha             | —                     |
|       00 | W Corp. L2 Agentka Oczyszczania          |               0 | Zawiść            | Ładowanie             |
|       00 | Ocalała pracownica Lobotomy Corporation  |               1 | Żądza             | Rozdarcie, Oddech     |
|      000 | Ta, Która Ściska                         |               1 | Żądza             | Krwawienie            |
|       00 | Południowe Stowarzyszenie Zwei Sekcja 4  |               0 | Zawiść            | —                     |
|      000 | Południowe Stowarzyszenie Seven Sekcja 4 |               0 | Obżar.            | Rozdarcie             |
|      000 | Lobotomy E.G.O:: Skrucha                 | wydarzenie 9101 | Gniew             | Wstrząs               |
|      000 | Ród Ostrza Salsu                         |               3 | Pycha             | Oddech, Krwawienie    |
|       00 | Wichrowe Wzgórza Kamerdyner              |               4 | Pycha             | Zatonięcie            |
|      000 | Biuro MultiCrack Szefowa                 |               4 | Posępność         | Ładowanie             |
|      000 | LCE E.G.O:: Gwiazda Żarzącego Kwiatu     |               5 | Gniew             | Podpalenie            |
|      000 | Wataha Heishou - Gałąź Mao, Adept        |               6 | Obżar.            | Rozdarcie             |
|      000 | Wschodnie Stowarzyszenie Shi Sekcja 3    |               0 | Gniew             | Krwawienie, Oddech    |
|      000 | Akolitka Wskazującego: 【Karteczka】     |               7 | Lenistwo          | Oddech, Zatonięcie    |
|      000 | Dom Pajęczyn: Uczeń Serdecznego          |               7 | Obżar.            | Krwawienie, Ładowanie |
|      000 | Biuro Świtu Fikser                       | wydarzenie 9109 | Pycha             | Podpalenie, Wstrząs   |

## Profile

### 0 LCB Grzesznik — Faust

> Pierwsza Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 0                                                           |
| Sezon                     | 0                                                           |
| HP                        | 84 (+2,9 za poziom)                                         |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                       |
| Poziom obrony             | poziom +1                                                   |
| Odporności                | Cięcie ×2 (Fatal), Kłucie ×0,5 (Endured), Obuch ×1 (Normal) |
| Progi Stagger (HP)        | 60% / 30% / 15%                                             |
| Grzech wyróżniony         | Pycha                                                       |
| Przynależność             | Limbus_Company, Limbus_Company_Lcb                          |
| Słowa kluczowe            | —                                                           |
| Data aktualizacji         | 20230227                                                    |

#### Umiejętność 1 (×3): Cięcie w Dół

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Obuch |          2 |         +7 |      1 |           −1 |    1 |
|          3 | Pycha  | Obuch |          3 |         +7 |      1 |           −1 |    1 |
|          4 | Pycha  | Obuch |          4 |         +7 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 Paraliżu

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 1 Paraliżu

#### Umiejętność 2 (×2): Cięcie w Górę

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Obuch |          3 |         +4 |      2 |           −1 |    1 |
|          3 | Lenistwo | Obuch |          4 |         +4 |      2 |           −1 |    1 |
|          4 | Lenistwo | Obuch |          5 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada w następnej turze 2 Spadku Poziomu Ataku

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 3 Spadku Poziomu Ataku

#### Umiejętność 3 (×1): Wiercące Pchnięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Kłucie |          6 |         +2 |      2 |           −1 |    1 |
|          4 | Obżar. | Kłucie |          7 |         +2 |      2 |           −1 |    1 |

Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Mocy Ataku  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Mocy Ataku

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |
|          4 | Pycha   | obrona: unik |          2 |        +10 |      1 |           +1 |    1 |

#### Pasywka bojowa: Analiza

*od ulepszenia 1; rezonans 2× Pycha*

Zadaje +10% obrażeń celom z negatywnymi efektami

#### Pasywka wsparcia: Obserwacja

*od ulepszenia 3; posiadane 3× Pycha*

1 Sojusznik z najwyższym Maks. HP: przy trafieniu atakiem z 25% szansą nakłada 2 Spadku Poziomu Ataku

#### Kwestie

- **Pozyskanie Persony:** To Faust. Geniusz, z którym przydarzy ci się zetknąć raz w życiu — i to, jeśli masz szczęście.
- **Poranne pozdrowienie:** Niezmiennie budzę się po trzech godzinach snu. Sądziłam, że to naturalne zjawisko, lecz z czasem odkryłam, że nie dotyczy to każdego.
- **Południowe pozdrowienie:** Faust uważa krótkie przebywanie na słońcu za czynność użyteczną.
- **Wieczorne pozdrowienie:** Choć nie zawracam sobie głowy hobby, niegdyś lubiłam obserwować gwiazdy.
- **Rozmowa #1:** …Jeśli należysz do typu, który najpierw przywołuje innych, a dopiero potem myśli, co powiedzieć, polecam komunikację za pośrednictwem dokumentów.
- **Rozmowa #2:** Rozważam dopasowanie poziomu rozmowy do poszczególnych Grzeszników. Powtarzanie się dwa razy i więcej bywa dość nieefektywne.
- **Rozmowa #3:** Dante, pragnę, byś rozumiał: wszechwiedza nie oznacza chęci odpowiadania na każde twoje pytanie.
- **Bezczynność:** Krótkie uchybienia mieszczą się w dozwolonym zakresie.
- **Wysłanie:** Pójdę z tobą.
- **Wejście na etap:** Jestem gotowa tobie towarzyszyć.
- **Podgląd w bitwie:** Co to za sprawa, Kierowniku?
- **Rozpoczęcie ataku:** Rozpoczynam działanie.
- **Pochwianie wroga:** Oto nadeszła okazja.
- **Pochwianie:** Uch!
- **Zabójstwo wroga:** Oczywisty rezultat.
- **Śmierć sojusznika:** To nie było zbyt efektywne.
- **Test zdany:** Staraj się nie przywiązywać do tego sukcesu.
- **Test niezdany:** Staraj się nie rozmyślać nad tą porażką.
- **Okrzyk zwycięstwa:** Czy jest powód, by cieszyć się z takiej sprawy?
- **Spełnienie dodatkowych warunków:** Wydałeś się nieco bardziej kompetentny, niż można było oczekiwać.
- **Jęk przegranej:** Nie pokładałam w tobie wielkich oczekiwań.

### 00 W Corp. L2 Agentka Oczyszczania — Faust

> Druga Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 00                                                          |
| Sezon                     | 0                                                           |
| HP                        | 88 (+3,05 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                       |
| Poziom obrony             | poziom +3                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×0,5 (Endured), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 60% / 30%                                                   |
| Grzech wyróżniony         | Zawiść                                                      |
| Przynależność             | W_Corp                                                      |
| Słowa kluczowe            | Ładowanie                                                   |
| Data aktualizacji         | 20230227                                                    |

#### Umiejętność 1 (×3): Obieg Energii

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Obuch |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Zawiść | Obuch |          4 |         +6 |      1 |           −1 |    1 |
|          4 | Zawiść | Obuch |          4 |         +8 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Ładowania o 1

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika Ładowania

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje +2 Licznika Ładowania  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika Ładowania

#### Umiejętność 2 (×2): Skok

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | Obuch |          4 |         +4 |      2 |           −1 |    1 |
|          3 | Posępność | Obuch |          5 |         +4 |      2 |           −1 |    1 |
|          4 | Posępność | Obuch |          6 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładowania, aby w następnej turze nałożyć 4 Spętania

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładowania, aby w następnej turze nałożyć 4 Spętania

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Ładowania o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Ładowania o 3  
Moneta 2: [Przy Trafieniu] Zużywa 3 Licznika Ładowania, aby w następnej turze nałożyć 4 Spętania

#### Umiejętność 3 (×1): Nadładowanie

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Obuch |          6 |         +2 |      3 |           −1 |    1 |
|          4 | Gniew  | Obuch |          6 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 3: [Przy Trafieniu] Zużywa 5 Licznika Ładowania, aby w następnej turze nałożyć 2 Spadku Mocy Ataku. Nakłada 3 Paraliżu

*Od ulepszenia 4:* Przy 5+ Licznikach Ładowania Moc Starcia +2  
Moneta 3: [Przy Trafieniu] Zużywa 5 Licznika Ładowania, aby w następnej turze nałożyć 2 Spadku Mocy Ataku. Nakłada 3 Paraliżu

#### Obrona: Garda

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |
|          4 | Zawiść  | obrona: blok |         10 |         +2 |      1 |           +5 |    1 |

#### Pasywka bojowa: Samoładowanie

*od ulepszenia 2; posiadane 4× Zawiść*

Zyskuje 1 Licznik Ładowania na koniec ataku

#### Pasywka bojowa: Self-charging

*od ulepszenia 4; posiadane 4× Zawiść*

po zakończeniu ataku, zyskuje +1 Licznik [Ładowanie]  
po zakończeniu ataku, losowy sojusznik zyskuje +1 Licznik [Ładowanie]

#### Pasywka wsparcia: Krótkofalówka

*od ulepszenia 3; posiadane 3× Zawiść*

1 Sojusznik z najniższym Maks. HP: wartość zyskiwanych Liczników Ładowania +1

#### Kwestie

- **Pozyskanie Persony:** Twoje problemy… zostaną załatwione in actum.
- **Poranne pozdrowienie:** Faust z szczególną niechęcią podróżuje koleją. W podróży nie zawsze to ciało przemieszcza się z miejsca na miejsce.
- **Południowe pozdrowienie:** Ważne jest, by przejrzeć na wylot istotę rzeczy. Na przykład twój zegar nie jest tak naprawdę zegarem, a pociągi WARP nie wypaczają się wcale.
- **Wieczorne pozdrowienie:** Nie pozwól, by plotki umknęły twej uwadze, Dante. Każdy kłamstwo wykiełkowuje z okruchu prawdy.
- **Rozmowa #1:** Mówiąc ci prawdę, Faust nie lubiła sprzątania. Przeciwnie, właściwie.
- **Rozmowa #2:** Czy cel naprawdę uświęca środki? Czy nieznośny ból, który znosisz, naprawdę jest wart przywracania ich?
- **Rozmowa #3:** Nie wyglądasz na tak zaciekawionego swoją sytuacją jak Faust. Czyżbyś raczej postanowił ją przyjąć?
- **Rozmowa po Uptie #1:** Pewnego dnia Faust planuje zebrać wszystkie sekrety Miasta i wypisać je wszystkie na płótnie. Będzie czym podziwiać.
- **Rozmowa po Uptie #2:** Faust lubi przenosić się z miejsca na miejsce. Nie ma pod tym względem zajęcia lepszego od tego.
- **Bezczynność:** …Podobno znikają niekiedy bez zapowiedzi. Koniec zapisu.
- **Uptie:** Zaczynam dobrze rozpoznawać to miejsce.
- **Wysłanie:** Zrozumiano, ruszamy.
- **Wejście na etap:** Faust, rozpoczyna bitwę.
- **Podgląd w bitwie:** Zdąża się dość natłok spraw.
- **Rozpoczęcie ataku:** Będzie to dzieło szybkości.
- **Pochwianie wroga:** Zauważona słabość.
- **Pochwianie:** Cz!
- **Zabójstwo wroga:** Zadanie wykonane.
- **Śmierć sojusznika:** Dlatego to właśnie Faust nie znosi pociągów.
- **Test zdany:** Faust, misja zrealizowana.
- **Test niezdany:** Może działaliśmy zbyt pośpiesznie?
- **Okrzyk zwycięstwa:** Spróbujmy następnym razem zająć się tym prędzej.
- **Spełnienie dodatkowych warunków:** Faust melduje się z kolejnym nieskazitelnie zrealizowanym sukcesem.
- **Jęk przegranej:** Niektóre osobniki wykonały dość zbyteczne ruchy.

### 00 Ocalała pracownica Lobotomy Corporation — Faust

> Trzecia Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 00                                                          |
| Sezon                     | 1                                                           |
| HP                        | 69 (+2,39 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                       |
| Poziom obrony             | poziom −4                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×1 (Normal), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 70% / 40% / 20%                                             |
| Grzech wyróżniony         | Żądza                                                       |
| Przynależność             | L_Corp                                                      |
| Słowa kluczowe            | Rozdarcie, Oddech                                           |
| Data aktualizacji         | 20230227                                                    |

#### Umiejętność 1 (×3): Samotne Uderzenie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +6 |      1 |           +3 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +6 |      1 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          3 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 1 Rozdarcia

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Nakłada 2 Rozdarcia

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa Licznik Oddechu o 2  
Moneta 1: [Przy Trafieniu] Nakłada 2 Rozdarcia

#### Umiejętność 2 (×2): Głębokie Cięcia

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | Kłucie |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Posępność | Kłucie |          4 |         +3 |      3 |           +3 |    1 |
|          4 | Posępność | Kłucie |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Zyskuje w następnej turze 1 Oddechu  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 1 Oddechu  
Moneta 3: [Trafienie Awersem] Zyskuje 2 Pośpiechu w następnej turze

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 4 Pośpiechu w następnej turze

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 2: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 4 Pośpiechu w następnej turze  
Moneta 3: [Przy Trafieniu] Zyskuje 1 Oddech w następnej turze

#### Umiejętność 3 (×1): Celowanie w Okazję

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Zawiść | Cięcie |          4 |         +8 |      2 |           +3 |    1 |

Gdy ta jednostka nie otrzymała obrażeń w poprzedniej turze, Moc Monet +3  
Moneta 2: [Trafienie Awersem] Nakłada 5 Rozdarcia

#### Obrona: Unik

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |
|          4 | Zawiść  | obrona: unik |          3 |        +10 |      1 |           +0 |    1 |

#### Pasywka bojowa: Postanowienie

*od ulepszenia 2; rezonans 2× Żądza*

Na początku następnej tury przy 4+ Liczniku Oddechu zyskuje 2 Pośpiechu

#### Pasywka wsparcia: Poparcie

*od ulepszenia 3; rezonans 2× Żądza*

1 Sojusznik z najniższym Maks. HP: Moc Końcowa Umiejętności obrony +2

#### Kwestie

- **Pozyskanie Persony:** To Faust, błogo mi cię poznać.
- **Poranne pozdrowienie:** Nabrałam nawyku starannego obserwowania otoczenia. Mam też odnotowane twoje obecne przeznaczenie.
- **Południowe pozdrowienie:** Korzystne jest wyznaczyć pory dnia, kiedy wszyscy możemy odetchnąć. Zarządzanie zdrowiem psychicznym potrafi zaskakująco opierać się wysiłkom.
- **Wieczorne pozdrowienie:** Przywykłam do ciemności. Raz spędziłam samotnie w ciasnym pokoju bez prądu 59 dni.
- **Rozmowa #1:** Moje dawne miejsce pracy leżało pod ziemią. Zimne sztuczne światło było wszystkim, co mieliśmy.
- **Rozmowa #2:** Choć staram się pojąć większość praw i mieszkańców tego świata… Niektóre rzeczy po prostu nie są przeznaczone do zrozumienia.
- **Rozmowa #3:** …Moje dawne zajęcie też miało kierownika. Choć nigdy nie przyszła mi sposobność rozmowy z nim bezpośrednio, jak teraz. To nowe dla mnie… ale nie złe.
- **Rozmowa po Uptie #1:** Często musiałam sprzątać ciała wspólników, z którymi dzień wcześniej jadłam obiad. Tu… takich rzeczy nie doświadczam, przynajmniej. Tak, powiedziałabym, że nie jest tu źle.
- **Rozmowa po Uptie #2:** Nieznośny ból, niezgłębione potwory, umierający koledzy… Tego się nie boję. Raczej…
- **Bezczynność:** Nagłe zniknięcie. Często widziane.
- **Uptie:** Przypuszczam, że wkładę wysiłek jeszcze raz.
- **Wysłanie:** Jestem gotowa.
- **Wejście na etap:** Oby poszło dobrze.
- **Podgląd w bitwie:** Co zrobiono źle?
- **Rozpoczęcie ataku:** Obecnie nie ma żadnego strachu.
- **Pochwianie wroga:** Ty jesteś następny.
- **Pochwianie:** Ah!
- **Zabójstwo wroga:** To nie było straszne.
- **Śmierć sojusznika:** Dobrze, że chociaż było cię.
- **Test zdany:** Przygotowanie ułatwia sprawy.
- **Test niezdany:** Jestem aż nazbyt do tego przywykła.
- **Okrzyk zwycięstwa:** To daleko od najcięższej bitwy, jaką staczałam.
- **Spełnienie dodatkowych warunków:** Faust zawsze była kompetentna.
- **Jęk przegranej:** Szczęściem jest to, że mamy jeszcze jedną szansę.

### 000 Ta, Która Ściska — Faust

> Czwarta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 1                                                           |
| HP                        | 66 (+2,28 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 4–5 / 4–6 / 4–7 / 4–7                                       |
| Poziom obrony             | poziom −1                                                   |
| Odporności                | Cięcie ×2 (Fatal), Kłucie ×1 (Normal), Obuch ×0,5 (Endured) |
| Progi Stagger (HP)        | 70% / 40% / 20%                                             |
| Grzech wyróżniony         | Żądza                                                       |
| Przynależność             | N_Corp, N_Corp_Fnatic                                       |
| Słowa kluczowe            | Krwawienie                                                  |
| Data aktualizacji         | 20230323                                                    |

#### Umiejętność 1 (×3): Chichot

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Kłucie |          3 |         +3 |      2 |           +4 |    1 |
|          3 | Zawiść | Kłucie |          4 |         +3 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Wygrane Starcie] Cel traci 3 Poczytalności  
Moneta 1: [Trafienie Awersem] Nakłada 1 Gwoździa  
Moneta 2: [Przy Trafieniu] Nakłada 1 Krwawienia

*Od ulepszenia 2:* [Wygrane Starcie] Cel traci 3 Poczytalności  
Moneta 1: [Przy Trafieniu] Nakłada 1 Gwoździa  
Moneta 2: [Przy Trafieniu] Nakłada 2 Krwawienia

#### Umiejętność 2 (×2): Ściskanie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Kłucie |          4 |         +2 |      3 |           +4 |    1 |
|          3 | Żądza  | Kłucie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze Spojrzenie

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Paraliżu  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze Spojrzenie

*Od ulepszenia 4:* Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Przy Trafieniu] Nakłada 3 Gwoździ  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Paraliżu  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze Spojrzenie

#### Umiejętność 3 (×1): Egzekucja

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pycha  | Obuch |          6 |         +2 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Po zabiciu wroga tą Umiejętnością sojusznicy odzyskują 10 Poczytalności i zyskują 1 Wzrost Obrażeń Kłucia i Uderzenia  
Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Trafienie Awersem] Nakłada 2 Gwoździ  
Moneta 3: Jeżeli cel posiada 5+ Gwoździ, Zadaje +50% obrażeń

*Od ulepszenia 4:* Po zabiciu wroga tą Umiejętnością sojusznicy odzyskują 10 Poczytalności i zyskują 1 Wzrost Obrażeń Kłucia i Uderzenia  
Moneta 1: [Przy Trafieniu] Nakłada 2 Gwoździ  
Moneta 2: [Trafienie Awersem] Nakłada 2 Gwoździ  
Moneta 3: Jeżeli cel posiada 5+ Gwoździ, Zadaje +70% obrażeń

#### Obrona: Nieczystość

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |

[Udany Unik] Cel traci 3 Poczytalności

#### Pasywka bojowa: Gwizd

*od ulepszenia 2; rezonans 4× Żądza*

Na początku walki odzyskuje 15 Poczytalności dla 2 sojuszników z najniższą Poczytalnością.  
Jeżeli celem jest Fanatyk Korporacji N, nakłada 1 Fanatyzmu

#### Pasywka bojowa: Whistles

*od ulepszenia 4; rezonans 4× Żądza*

na początku walki: przywraca 15 Poczytalności 2 sojusznikom z najniższą Poczytalnością.  
jeżeli sojusznik jest Fanatykiem Korp. N, nakłada dodatkowo 2 [Fanatyzm]

#### Pasywka wsparcia: Szepty

*od ulepszenia 3; rezonans 3× Żądza*

Na początku walki odzyskuje 15 Poczytalności dla 1 sojusznika z najniższą Poczytalnością.  
Jeżeli celem jest Fanatyk Korporacji N, nakłada 1 Fanatyzmu

#### Pasywka wsparcia: Whispers

*od ulepszenia 4; rezonans 3× Żądza*

na początku walki: przywraca 15 Poczytalności 1 sojusznikowi z najniższą Poczytalnością.  
jeżeli sojusznik jest Fanatykiem Korp. N, nakłada 2 [Fanatyzm]

#### Kwestie

- **Pozyskanie Persony:** Czy przyłączysz się do mnie… w wielkim dziele oczyszczenia odrażającego brudu?
- **Poranne pozdrowienie:** Przybywasz dokładnie na kazania! Huhu, należysz się ci pochwała.
- **Południowe pozdrowienie:** Och… To już czas lunche na zewnątrz? Chihi… Wybacz, obchodzić mnie to mało obchodzi.
- **Wieczorne pozdrowienie:** Nastała pora oczyszczenia… godzina, w której zbierzemy brud z gleby czystości.
- **Rozmowa #1:** Musisz przyjąć ból! Musisz go przenieść ponad siebie… Dopiero wtedy możesz się odrodzić.
- **Rozmowa #2:** Chodź, podążaj za Faust… Moje dłonie ci ściską… Chihi.
- **Rozmowa #3:** Czyni człowieka ciało, krew… i kość. Cała reszta to brud. …Twojej masce wyświadczę litość. To w istocie kawałek odzieży.
- **Rozmowa po Uptie #1:** Czy… nie myjesz rąk, gdy się pobrudzą? Chihi… Widzisz, oczyścić brud to rzecz naturalna.
- **Rozmowa po Uptie #2:** Spółka… nie zawsze ma właściwą odpowiedź. Niekiedy… trzeba wykuć własną ścieżkę, wiesz?
- **Bezczynność:** Trzymasz Faust tu bez niczego do powiedzenia…? Hah, wyświadczę ci wybaczenie tylko tym razem.
- **Uptie:** Wyżej… Jeszcze wyżej! Pozwól mi iść naprzód… ku czystszemu ciału… Huhu!
- **Wysłanie:** Z młotem w dłoni.
- **Wejście na etap:** Niech to będzie godne udziału Faust.
- **Podgląd w bitwie:** Zachowaj spowiedź na później.
- **Rozpoczęcie ataku:** Oczyścić!
- **Pochwianie wroga:** Z brudu…
- **Pochwianie:** …O Boże.
- **Zabójstwo wroga:** …w brud!
- **Śmierć:** Jeszcze… niecała…
- **Test zdany:** Naturalnie!
- **Test niezdany:** Jakże mogło…?
- **Okrzyk zwycięstwa:** Czy oczyszczenie się skończyło…? Heheh.
- **Spełnienie dodatkowych warunków:** Ku światu najczystszemu!
- **Jęk przegranej:** Porażka…? To niewiarygodne. Gdzie są moje młoty?

### 00 Południowe Stowarzyszenie Zwei Sekcja 4 — Faust

> Piąta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 00                                                          |
| Sezon                     | 0                                                           |
| HP                        | 82 (+2,82 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 4–5 / 4–6 / 4–6                                       |
| Poziom obrony             | poziom +2                                                   |
| Odporności                | Cięcie ×2 (Fatal), Kłucie ×1 (Normal), Obuch ×0,5 (Endured) |
| Progi Stagger (HP)        | 55% / 20%                                                   |
| Grzech wyróżniony         | Zawiść                                                      |
| Przynależność             | Zwei                                                        |
| Słowa kluczowe            | —                                                           |
| Data aktualizacji         | 20230810                                                    |

#### Umiejętność 1 (×3): Patrol

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Kłucie |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Zawiść | Kłucie |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [Przegrane Starcie] Zyskuje 2 Wzrosty Poziomu Obrony  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

*Od ulepszenia 2:* [Przegrane Starcie] Zyskuje 3 Wzrosty Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa w następnej turze Prowokację slotu tej Umiejętności o 2  
[Przegrane Starcie] Zyskuje 3 Wzrosty Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 Wzrosty Poziomu Obrony

#### Umiejętność 2 (×2): Ochrona Klienta

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | Cięcie |          3 |         +2 |      3 |           −1 |    1 |
|          3 | Posępność | Cięcie |          3 |         +3 |      3 |           −1 |    1 |
|          4 | Posępność | Cięcie |          4 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Nakłada 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Moneta 1: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Trafienie Awersem] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

*Od ulepszenia 2:* [Przy Użyciu] Nakłada 3 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Przy 5+ Wzrostach Poziomu Obrony Moc Starcia +1  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

*Od ulepszenia 4:* [Przy Użyciu] Nakłada 4 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP (maks. 3 razy na turę)  
Przy 5+ Wzrostach Poziomu Obrony Moc Starcia +2  
Moneta 1: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 Wzrost Poziomu Obrony

#### Umiejętność 3 (×1): Porządek Publiczny

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          5 |         +5 |      2 |           −1 |    1 |
|          4 | Żądza  | Cięcie |          6 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 3:* Przy 5+ Wzrostach Poziomu Obrony Moc Monet +1  
[Wygrane Starcie] Odzyskuje 2 HP  
Moneta 2: Nakłada w następnej turze 1 Pośpiechu i 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP

*Od ulepszenia 4:* Przy 5+ Wzrostach Poziomu Obrony Moc Monet +1  
[Wygrane Starcie] Odzyskuje 4 HP  
Moneta 2: Nakłada w następnej turze 1 Pośpiechu i 2 Wzrosty Poziomu Obrony na sojusznika z najniższym procentem aktualnego HP  
Moneta 2: Jeżeli celem jest Fikser Stowarzyszenia Zwei, nakłada dodatkowo 1 Pośpiechu i 1 Wzrost Poziomu Obrony

#### Obrona: Garda

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |         10 |         +6 |      1 |           +2 |    1 |
|          4 | Posępność | obrona: blok |         12 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa w następnej turze Prowokację slotu tej Umiejętności o 3

#### Pasywka bojowa: Ochrona Obszaru

*od ulepszenia 2; posiadane 4× Posępność*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na sojuszników po obu stronach w Panelu Sterowania

#### Pasywka bojowa: Ochrona Obszaru

*od ulepszenia 4; posiadane 4× Posępność*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na sojuszników po obu stronach w Panelu Sterowania.  
Jeżeli ich HP jest poniżej 50%, nakłada dodatkowo 2 Wzrosty Poziomu Obrony

#### Pasywka wsparcia: Otrzymano Wezwanie do Ochrony

*od ulepszenia 3; rezonans 2× Posępność*

Na początku walki nakłada 2 Wzrosty Poziomu Obrony na 1 sojusznika z najniższym procentem HP.  
Jeżeli jego HP jest poniżej 50%, nakłada dodatkowo 2 Wzrosty Poziomu Obrony

#### Kwestie

- **Pozyskanie Persony:** Zlecenie przyjęte. To Faust. Wyruszam do lokalizacji chronionego celu.
- **Poranne pozdrowienie:** Bezpieczny poranek. Jak zawsze zobowiązujemy się zapewnić bezpieczeństwo okolicznych terenów. Miłego dnia.
- **Południowe pozdrowienie:** Melduję: podczas południowego patrolu nie wykryto żadnych nieprawidłowości. Ah… Nie ma potrzeby martwić się, czy spożyłyśmy posiłek. Podczas gdy Faust je, jej partnerka obsługuje patrol. O, i nie ma potrzeby martwić się o wspominaną partnerkę; Faust pracuje z wybitną jednostką z Sekcji 4. Faust pozostaje jednak nadrzędna.
- **Wieczorne pozdrowienie:** W porze nocnej… Proszę pozostawać w bliskiej odległości od Faust. Zawężone pole widzenia może opóźnić manewry ochronne.
- **Rozmowa #1:** Ochrona terytorium wymaga znaczących sił ludzkich, jak i indywidualnych zdolności, skoro personel musi być rozstawiony na całym obszarze kontraktu. Choć usługa jest kosztowna… dodatkowe bezpieczeństwo warte jest ceny.
- **Rozmowa #2:** Przy kontraktach ochrony terytorium staramy się nosić cywilne ubrania. Lepiej skryć się na jawnym krajobrazie, by rozpoznać tych, którzy chcą skrzywdzić naszych klientów.
- **Rozmowa #3:** Nie wszyscy agenci Zwei przyjmują kontrakty ochrony terytorium. Oczywiście, ochrona terytorium nie jest też wyłącznym przeznaczeniem Sekcji 4.
- **Rozmowa po Uptie #1:** Normalnie kontrakty te podpisuje się, gdy klient zleca ochronę kilku celów. Dlatego… często kończy nam się na bronieniu klientów przed wieloma zagrożeniami. I Faust także.
- **Rozmowa po Uptie #2:** Czy moja praca jest wyczerpująca, pytasz? Takie szczegóły nie wchodzą w zakres moich rozważań. Faust rozważa wyłącznie bezpieczeństwo chronionych przez siebie celów.
- **Bezczynność:** Jeśli nic więcej, chciałabym wyruszyć na następny zaplanowany patrol.
- **Uptie:** Tak, istotnie. To naturalne, że większe zobowiązania powierza się lepszym agentkom. Liczę na owocną współpracę.
- **Wysłanie:** W pogotowiu.
- **Wejście na etap:** Otrzymano zlecenie ochrony.
- **Podgląd w bitwie:** Czy inne terytoria wymagają mej uwagi?
- **Rozpoczęcie ataku:** Przechodzę do ochrony.
- **Pochwianie wroga:** Zostałeś unieruchomiony.
- **Pochwianie:** Ngh...
- **Zabójstwo wroga:** Wrogowie wyeliminowani.
- **Śmierć:** Nie martw… się. Moi koledzy… będą… chronić…
- **Test zdany:** Problem elementarny.
- **Test niezdany:** To nie leżało w kompetencjach Faust.
- **Okrzyk zwycięstwa:** Zlecenie ochrony zrealizowane. Powrót do patrolu.
- **Spełnienie dodatkowych warunków:** Zajęliśmy się wszystkimi potencjalnymi kłopotami w tym terytorium. Zakończmy dzisiejszy patrol tutaj.
- **Jęk przegranej:** Wszystko… w porządku. W Zwei są inne tarcze. Proszę przemyśleć decyzję o rozwiązaniu naszego kontraktu…

### 000 Południowe Stowarzyszenie Seven Sekcja 4 — Faust

> Szósta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 0                                                           |
| HP                        | 76 (+2,4 za poziom)                                         |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                       |
| Poziom obrony             | poziom −2                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×0,5 (Endured), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 70% / 40% / 20%                                             |
| Grzech wyróżniony         | Obżar.                                                      |
| Przynależność             | Seven                                                       |
| Słowa kluczowe            | Rozdarcie                                                   |
| Data aktualizacji         | 20230907                                                    |

#### Umiejętność 1 (×3): Analiza Predykcyjna

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Cięcie |          3 |         +3 |      2 |           +3 |    1 |
|          3 | Zawiść | Cięcie |          4 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Przy Trafieniu] Nakłada 3 Rozdarcia

*Od ulepszenia 2:* Jeżeli cel ma 3+ Rozdarcia, Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozdarcia

*Od ulepszenia 4:* Moc Monet +1 za każde 3 Rozdarcia na celu (maks. 2)  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozdarcia

#### Umiejętność 2 (×2): Rozbieranie Celu

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Posępność | Cięcie |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Trafienie Awersem] Nakłada 3 Rozdarcia  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozdarcia, nakłada w następnej turze Analizę Słabości

*Od ulepszenia 2:* Jeżeli cel ma 6+ Rozdarcia, Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik Rozdarcia celu o 3  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozdarcia  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozdarcia, nakłada w następnej turze Analizę Słabości

*Od ulepszenia 4:* Moc Monet +1 za każde 6 Rozdarcia na celu (maks. 2)  
[Wygrane Starcie] Zwiększa Licznik Rozdarcia celu o 3  
Moneta 1: [Przy Trafieniu] Nakłada 3 Rozdarcia  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 6+ Rozdarcia, nakłada w następnej turze Analizę Słabości

#### Umiejętność 3 (×1): Profilowanie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Zadaje +10% obrażeń za każde 3 Rozdarcia na celu (maks. 20%)  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozdarcia  
Moneta 3: [Koniec Ataku] Jeżeli cel zostanie Ogłuszony lub zginie, zyskuje w następnej turze 1 Pośpiechu i 1 Wzrost Mocy Cięcia

*Od ulepszenia 4:* Zadaje +10% obrażeń za każde 3 Rozdarcia na celu (maks. 50%)  
[Wygrane Starcie] Zwiększa Licznik Rozdarcia celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada 3 Rozdarcia  
Moneta 3: [Koniec Ataku] Jeżeli cel zostanie Ogłuszony lub zginie, zyskuje w następnej turze 1 Pośpiechu i 1 Wzrost Mocy Cięcia

#### Obrona: Załatwmy to szybko

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |
|          4 | Żądza   | obrona: blok |         10 |         +4 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje w następnej turze 1 Pośpiechu (maks. 3 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje w następnej turze 1 Pośpiechu (maks. 3 razy na turę)

#### Pasywka bojowa: Zanim Herbata Ostygnie...

*od ulepszenia 2; posiadane 3× Obżar.*

Gdy atakuje atrybutem Słabości lub Wrażliwości (przy odporności powyżej 1), zyskuje przed atakiem Oddech w liczbie Rozdarcia celu (maks. 20 na turę)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 3; posiadane 4× Obżar.*

1 Sojusznik z najwyższą Szybkością: gdy atakuje atrybutem Wrażliwości (przy odporności powyżej 1.5), zadaje obrażenia proporcjonalnie do Rozdarcia celu  
(Za każde 1 Rozdarcie 1.5%. Maks. 15%)

#### Pasywka wsparcia: Herbatka Stowarzyszenia Seven

*od ulepszenia 4; posiadane 4× Obżar.*

1 Sojusznik z najwyższą Szybkością: gdy atakuje atrybutem Słabości lub Wrażliwości (przy odporności powyżej 1), zadaje obrażenia proporcjonalnie do Rozdarcia celu  
(Za każde 1 Rozdarcie 1.5%. Maks. 15%)  
Jeżeli sojusznik, który otrzymał ten efekt, jest Fikserem Stowarzyszenia Seven, zadaje dodatkowe obrażenia  
(Za każde 1 Rozdarcie 0.5%. Maks. 5%)

#### Kwestie

- **Pozyskanie Persony:** Witamy. Przyjmę tu zamówienie.
- **Poranne pozdrowienie:** Ta bufetowa nieustannie tętni ruchem, lecz teraz trwa jej największe oblężenie. Całkiem zrozumiałe — przeżyć dzień bez filiżanki herbaty to potykać się przez niego z umysłem na wpół rozbudzonym.
- **Południowe pozdrowienie:** Wyznaczenie pory na szybkie drugie śniadanie albo pięciogodzinną herbatę to mądry wybór Kierownika, skoro wiadomo, że poprawia sprawność pracy. Przyjmę tu zamówienie.
- **Wieczorne pozdrowienie:** Przyjmujemy zamówienia do późnych godzin — dla kolegów na nocnych zmianach czy nadgodzinach. Jeśli masz dziś wolne, czy mogę zaparzyć ci porządną herbatę z nutą sherry lub brandy?
- **Rozmowa #1:** Ta bufetowa to prowadzony przez pracowników lokal, założony przez członków Stowarzyszenia Seven, którzy kochają herbatę ponad wszystko na świecie. Zmiany są całkowicie ochotnicze, a w wolnych chwilach wracamy do naszych zwykłych obowiązków. A, i oczywiście cały zysk idzie na zakupy lepszych gatunkowo liści herbaty i imbryków.
- **Rozmowa #2:** MLEKO!...powinno już być w filiżance, zanim naleje się herbatę. Tak brzmi nasz… polecany sposób.
- **Rozmowa #3:** Chciałbyś… lodu? Wybacz, ale ten lokal nie serwuje herbaty 'mrożonej'. Jeśli to niema kłopotu, czy mogę poświęcić chwilę twego czasu, by wyłożyć, czemu czarna herbata musi być delektowana w wysokich temperaturach?
- **Rozmowa po Uptie #1:** Ah, jestem zajęta w obecnej chwili. Choć zawsze cieszą mnie nasze dysputy herbaciane, muszą poczekać.
- **Rozmowa po Uptie #2:** Precyzyjna etyka pracy i talent do zaparzania herbaty smaku dokładnego i czystego. Faust uważa to za swoje dwa nadrzędne cele.
- **Bezczynność:** Przeparzenie herbaty to dopuszczenie do głosu smaków nieczystych. Proszę tego się wystrzegać.
- **Uptie:** Tak, oczywiście. Możesz przywołać mnie w każdej chwili, gdy zajdzie potrzeba. Chyba że to pora herbaty, rzecz jasna.
- **Wysłanie:** Pilne zamówienie, prawda?
- **Wejście na etap:** Spotkam się z tobą na polu akcji.
- **Podgląd w bitwie:** Zanim herbata ostygnie.
- **Rozpoczęcie ataku:** Nieskazitelnie.
- **Pochwianie wroga:** Jak rozsypane listki herbaty.
- **Pochwianie:** Ah…
- **Zabójstwo wroga:** Nie ma już informacji do zdobycia.
- **Śmierć:** Haah... Ale... nie ma nikogo... kto by mnie zastąpił na następnej zmianie...
- **Test zdany:** Owoc skrupulatnej obserwacji.
- **Test niezdany:** …Powinnam była obserwować staranniej.
- **Okrzyk zwycięstwa:** Misja zakończona sukcesem. Ah, a teraz muszę wyruszyć na moją zmianę w bufecie. Więc, jeśli pozwolisz…
- **Spełnienie dodatkowych warunków:** Herbatę z mlekiem, proszę. Nalaną, nie wymieszaną. Istotnie, herbata smakuje lepiej, gdy jest ci podana, niż gdy sam ją serwujesz.
- **Jęk przegranej:** To było… nieoczekiwane. Musimy wypić za mało herbaty. Odczyńmy się na chwilę na herbatę przed następną próbą.

### 000 Lobotomy E.G.O:: Skrucha — Faust

> Siódma Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | wydarzenie 9101                                             |
| HP                        | 82 (+2,82 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                       |
| Poziom obrony             | poziom +1                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×2 (Fatal), Obuch ×1 (Normal) |
| Progi Stagger (HP)        | 65% / 35%                                                   |
| Grzech wyróżniony         | Gniew                                                       |
| Przynależność             | L_Corp                                                      |
| Słowa kluczowe            | Wstrząs                                                     |
| Data aktualizacji         | 20231026                                                    |

#### Umiejętność 1 (×3): Ściskające Kajdany

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Obuch |          4 |         +6 |      1 |           +3 |    1 |
|          3 | Lenistwo | Obuch |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Nakłada +2 Licznika Wstrząsu

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika Wstrząsu

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 3  
[Przegrane Starcie] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik Wstrząsu o 3  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika Wstrząsu

#### Umiejętność 2 (×2): Metaliczna Dźwięczność

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Obuch |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Obuch |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 4  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 4 Wstrząsu

*Od ulepszenia 2:* [Początek Walki] Zużywa 5 własnego Licznika Wstrząsu, aby zwiększyć wagę ataku tej Umiejętności o 1  
[Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 4  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik Wstrząsu o 1  
Moneta 1: [Trafienie Awersem] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 5 Wstrząsu  
Moneta 3: [Trafienie Awersem] Nakłada w następnej turze 1 Osłabienie Monet Plus

*Od ulepszenia 4:* [Początek Walki] Zużywa 5 własnego Licznika Wstrząsu, aby zwiększyć wagę ataku tej Umiejętności o 1  
[Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 4  
Moneta 1: [Trafienie Awersem] Zwiększa własny Licznik Wstrząsu o 1  
Moneta 1: [Przy Trafieniu] Nakłada w następnej turze 1 Spadku Poziomu Ataku  
Moneta 3: [Przy Trafieniu] Nakłada 5 Wstrząsu  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 Osłabienie Monet Plus

#### Umiejętność 3 (×1): Uwolniona Brutalność

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Obuch |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Początek Walki] Zużywa 5 własnego Licznika Wstrząsu, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)  
[Przegrane Starcie] Traci 20 Poczytalności  
Zadaje +3% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 15%)  
[Przy Zabiciu] Zwiększa własny Licznik Wstrząsu o 2  
Moneta 1: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Oszołomienia (maks. 13)  
Moneta 2: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Oszołomienia (maks. 13)  
Moneta 3: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Oszołomienia (maks. 13)  
Zmniejsza Licznik Wstrząsu o 3

*Od ulepszenia 4:* [Początek Walki] Zużywa 5 własnego Licznika Wstrząsu, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)  
[Przegrane Starcie] Traci 20 Poczytalności  
Zadaje +6% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Zabiciu] Zwiększa własny Licznik Wstrząsu o 2  
Moneta 1: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Oszołomienia (maks. 20)  
Moneta 2: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Oszołomienia (maks. 20)  
Moneta 3: [Przy Trafieniu] Wybuch Wstrząsu  
Przy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Oszołomienia (maks. 20)  
Zmniejsza Licznik Wstrząsu o 3

#### Obrona: Narastająca Uraza

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | obrona: kontra |          9 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 3

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik Wstrząsu o 6

#### Pasywka bojowa: Wymuszona Skrucha

*od ulepszenia 2; posiadane 6× Gniew*

- Podczas Starcia: jeżeli cel ma 3+ rodzajów negatywnych efektów, Moc Starcia celu -1  
- Dopóki ta jednostka żyje, wróg dotknięty [Wybuch Wstrząsu] zyskuje 2 Spadki Poziomu Obrony (maks. 1 raz na turę na wroga)  
- Skażenie Umysłu: jeżeli na koniec tury Poczytalność jest poniżej -25, zyskuje w następnej turze 2 Spętania i 1 Wzrost Mocy Uderzenia

#### Pasywka bojowa: Wymuszona Skrucha

*od ulepszenia 4; posiadane 6× Gniew*

- Podczas Starcia: Moc Starcia celu -1 za każde 3 rodzaje negatywnych efektów (maks. -2 Moc Starcia)  
- Dopóki ta jednostka żyje, wróg dotknięty [Wybuch Wstrząsu] zyskuje 2 Spadki Poziomu Obrony (maks. 3 razy na turę na wroga)  
- Skażenie Umysłu: jeżeli na koniec tury Poczytalność jest poniżej -25, zyskuje w następnej turze 2 Spętania i 1 Wzrost Mocy Uderzenia

#### Pasywka wsparcia: Praca Tłumiąca

*od ulepszenia 3; posiadane 5× Gniew*

Gdy 1 Sojusznik z najniższą Szybkością prowadzi Starcie, jeżeli jego cel ma 3+ rodzajów negatywnych efektów, Moc Starcia celu -1

#### Kwestie

- **Pozyskanie Persony:** Rozpoczynam pracę nad Wyodrębnioną Anomalią T-01-54.
- **Poranne pozdrowienie:** Dzień dobry, Kierowniku. Proszę o dzisiejszy zstępujący spis Prac nad Anomaliami — przekażę go zespołowi.
- **Południowe pozdrowienie:** Zdaje mi się, że Urzędnicy smacznie jedzą razem lunche. Nam, agentom Zespołu Kontroli, nie szczególnie podoba się jedzenie w grupach… Ale zastanawiam się, czy tego chciałaby pani Malkuth.
- **Wieczorne pozdrowienie:** Postęp pracy: 95%. Nie powinno być dziś kłopotu z osiągnięciem naszego celu PE-Boxów. Dobra robota.
- **Rozmowa #1:** 'Porzucony Morderca'? Hm. Wyróżnia się chyba tym, że nie ma szczególnych preferencji co do jakiejkolwiek Pracy. Zdaje się jednak, że unikanie Pracy Tłumienia jest wskazane.
- **Rozmowa #2:** Przewiduję niewiele kłopotów, o ile przydzielony pracownik ma porządne rozumienie tej Pracy. Zły wynik może jednak doprowadzić do wyrwania się Anomalii z wyodrębnienia.
- **Rozmowa #3:** Kombinezony E.G.O przydzielone nam zdają się odpowiednie. Słyszę jednak doniesienia od pracowników o słabszej odporności psychicznej, że wrażenie jest takie, jakby kaftan zaciskał się wokół nich. Te kombinezony są słabe przeciwko BIAŁYM obrażeniom, w końcu…
- **Rozmowa po Uptie #1:** Ten podarunek E.G.O nie jest tak nieprzyjemny, jak oczekiwałam. Choć wyposażono mnie w niego bez mej wiedzy.
- **Rozmowa po Uptie #2:** Ciekawi mnie: jak to jest, gdy jego głowa powoli zamienia się w metal? Czy to czuje? Czy głowa mu dzwoni, gdy ten młot miażdży naszych wrogów?
- **Bezczynność:** …Znowu te stukotliwe hałasy…
- **Uptie:** Kapitan Zespołu Kontroli, agentka Faust. Rozpoczynam stłumienie Próby Zielonego Świtu, zgodnie z rozkazem Kierownika.
- **Wysłanie:** Jestem gotowa.
- **Wejście na etap:** Przygotowania do stłumienia.
- **Podgląd w bitwie:** Czy wymagasz wykonania większej ilości Pracy?
- **Rozpoczęcie ataku:** Potwierdzono wyrwanie się z wyodrębnienia.
- **Pochwianie wroga:** Istota słabnie.
- **Pochwianie:** Uh...
- **Zabójstwo wroga:** Wyrwana istota zneutralizowana.
- **Śmierć:** Praca Tłumienia nieudana...
- **Test zdany:** To była odpowiednia praca poboczna.
- **Test niezdany:** Ta Praca nie leży w moich kompetencjach… Odnotuję to w dzienniku.
- **Okrzyk zwycięstwa:** Możemy tu zakończyć Pracę Tłumienia. Powrót do zarządzania.
- **Spełnienie dodatkowych warunków:** Zagrożenie stłumione. Polecam zaznajomić się z tymi alarmami. Faust wie, że mamy wiele dni do 50. dnia.
- **Jęk przegranej:** Praca Tłumienia Zespołu Kontroli nieudana. Zwracam się o wsparcie do innych działów…

### 000 Ród Ostrza Salsu — Faust

> Ósma Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 3                                                           |
| HP                        | 76 (+2,5 za poziom)                                         |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                       |
| Poziom obrony             | poziom −2                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×1 (Normal), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 65% / 35% / 15%                                             |
| Grzech wyróżniony         | Pycha                                                       |
| Przynależność             | Blade_Lineage                                               |
| Słowa kluczowe            | Oddech, Krwawienie                                          |
| Data aktualizacji         | 20240222                                                    |

#### Umiejętność 1 (×3): Taniec Ostrza przy Księżycu

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +1 |      3 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Przy 5+ [Oddech] Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 2: [Trafienie Awersem] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 1 [Czerwony Kwiat Śliwy]

#### Umiejętność 2 (×2): Akupunktura

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Kłucie |          4 |         +5 |      2 |           +2 |    1 |
|          3 | Pycha  | Kłucie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

*Od ulepszenia 2:* [Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spętania  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Przy 7+ [Oddech] Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje +2 Licznika [Oddech]  
Moneta 1: Zadaje +30% obrażeń przy trafieniu krytycznym  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 Spętania  
Moneta 2: [Trafienie Krytyczne] Nakłada 2 [Czerwony Kwiat Śliwy]

#### Umiejętność 3 (×1): Rozsypane Kwiaty Śliwy

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Posępność | Cięcie |          5 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Zadaje +3% obrażeń za każdy 1 [Czerwony Kwiat Śliwy] na celu  
[Wygrane Starcie] Zużywa połowę własnego Licznika [Oddech], po czym zyskuje [Oddech] w liczbie zużytego Licznika (maks. 10)  
Moneta 1: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 2: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]

*Od ulepszenia 4:* Zadaje +3% obrażeń za każdy 1 [Czerwony Kwiat Śliwy] na celu  
Moc Monet +1 za każde 7 [Oddech] (maks. 3)  
[Wygrane Starcie] Zużywa połowę własnego Licznika [Oddech], po czym zyskuje [Oddech] w liczbie zużytego Licznika (maks. 10)  
Trafienia krytyczne tą Umiejętnością nie zużywają [Czerwony Kwiat Śliwy]  
Moneta 1: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 1: [Trafienie Krytyczne] Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada 1 Wrażliwość na Cięcie  
Moneta 2: [Trafienie Krytyczne] Nakłada 5 [Czerwony Kwiat Śliwy]  
Moneta 2: [Trafienie Krytyczne] Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada 1 Wrażliwość na Cięcie

#### Obrona: Przekierowanie

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Posępność | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Moc Końcowa +1 za każde 4 [Oddech] (maks. 3)

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 [Oddech] (maks. 5)

#### Pasywka bojowa: Krwawe Kwiaty Śliwy

*od ulepszenia 2; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada 1 [Czerwony Kwiat Śliwy] (maks. 3 razy)

#### Pasywka bojowa: Krwawe Kwiaty Śliwy

*od ulepszenia 4; posiadane 4× Pycha*

Przy trafieniu krytycznym nakłada 1 [Czerwony Kwiat Śliwy]. Jeżeli cel ma 10 [Czerwony Kwiat Śliwy], nakłada zamiast tego 1 Spadek Poziomu Obrony (maks. 6 razy)

#### Pasywka wsparcia: Ostrze Karmione Żalem

*od ulepszenia 3; posiadane 4× Pycha*

Gdy sojusznik z pierwszą kolejnością przydziału trafi krytycznie Umiejętnością Cięcia, nakłada 1 Spadek Poziomu Obrony (maks. 3 razy na turę na wroga)

#### Kwestie

- **Pozyskanie Persony:** A night before a battle is always so silent. Ah, and the moon has waxed full tonight, too.
- **Poranne pozdrowienie:** Good morning. This is an opportune time for a modest meal and a warm cup of tea. There is no need for urgency.
- **Południowe pozdrowienie:** I plan to postpone my noon training until next time. I... believe that it is best that I review my book of techniques to ensure that I have not left anything behind.
- **Wieczorne pozdrowienie:** The pale moon glimmers white. With no trace of shadows, bright. Now is the time most apt.
- **Rozmowa #1:** I once trained my precision by casting the red plum petals under the starry sky... and rending them before they hit the floor. The sight of scattering red petals was... I daresay that it was quite beautiful. I witness that beauty still, from time to time. The only difference is that the petals are more liquid than solid.
- **Rozmowa #2:** Obsession with the blade is a shared passion among those who are a part of the Lineage. But I believe that I am past the stage of learning via muscle memory. Now, I train with my mind.
- **Rozmowa #3:** Witness the whirling arc of the blade. Does it not resemble art beyond the realms of martial techniques? Let the sky be the paper upon which my blade draws an arc that breaks not... Ah, I seem to have lost myself for a moment.
- **Rozmowa po Uptie #1:** After going through so much trouble to advance before our gates under the cover of night... is this all you could muster, Kurokumo Clan? You scatter so helplessly.
- **Rozmowa po Uptie #2:** They will not, to their last moments of consciousness, understand that they have become naught but red petals blowing in the wind. Though our tools are much alike, I remain a step above them still.
- **Bezczynność:** You may remain still all day. I shall converse with the moon.
- **Uptie:** This is a good night to engage in a dance of blades. Particularly exquisite are the flowers blossoming from the tip of a moon-dipped blade. Why not go and appreciate the petals?
- **Wysłanie:** So we march.
- **Wejście na etap:** Let the flowers bloom.
- **Podgląd w bitwie:** Are you enjoying yourself?
- **Rozpoczęcie ataku:** Scoundrels.
- **Pochwianie wroga:** Let it blossom.
- **Pochwianie:** Mmm.
- **Zabójstwo wroga:** Like a bed of flowers.
- **Śmierć:** So... the red plum blossom... blooms from me all the same...
- **Test zdany:** No cause for it to be amiss.
- **Test niezdany:** It was fated to be amiss.
- **Okrzyk zwycięstwa:** I have cast the unsightly flowers from here. Let us see where we will now reside.
- **Spełnienie dodatkowych warunków:** When the flowers wither, a new tree shall take root here. It will grow to be a pillar that will protect our home. I am certain of that.
- **Jęk przegranej:** We are... wanderers without destinations. Seeds without soil to take root in... When will our home be found?

### 00 Wichrowe Wzgórza Kamerdyner — Faust

> Dziewiąta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 00                                                          |
| Sezon                     | 4                                                           |
| HP                        | 76 (+2,7 za poziom)                                         |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                       |
| Poziom obrony             | poziom −1                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×2 (Fatal), Obuch ×0,5 (Endured) |
| Progi Stagger (HP)        | 65% / 35% / 15%                                             |
| Grzech wyróżniony         | Pycha                                                       |
| Przynależność             | Wuthering_Heights                                           |
| Słowa kluczowe            | Zatonięcie                                                  |
| Data aktualizacji         | 20240404                                                    |

#### Umiejętność 1 (×3): Konfiskata

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Posępność | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Nakłada 2 [Zatonięcie]

*Od ulepszenia 2:* Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 6+ [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Zatonięcie]

#### Umiejętność 2 (×2): Powitanie Natręta

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Obuch |          3 |         +5 |      2 |           +2 |    1 |
|          3 | Żądza  | Obuch |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Trafienie Awersem] Zwiększa Licznik [Zatonięcie] o 2

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Starcia +1  
Moneta 2: [Przy Trafieniu] Nakłada +2 Licznika [Zatonięcie]

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ [Zatonięcie], Moc Starcia +1  
[Przy Użyciu] Jeżeli cel ma 3+ Licznik [Zatonięcie], Moc Monet +1  
Moneta 2: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]

#### Umiejętność 3 (×1): Sztuka Gościny 4: Pieczęć Serca

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          4 |         +2 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zwiększa Licznik [Zatonięcie] o 3

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 5+ Licznik [Zatonięcie], Moc Monet +2  
Moneta 1: [Przy Trafieniu] Nakłada +3 Licznika [Zatonięcie]  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 2 [Echa Rezydencji]  
Moneta 4: [Przy Trafieniu] Jeżeli cel ma [Echa Rezydencji], zwiększa Licznik [Zatonięcie] o 3

#### Obrona: Przygotowanie do Polowania

| Ulepszenie | Grzech    | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral   | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Posępność | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 10+ [Zatonięcie], Moc Monet +3

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli cel ma 10+ [Zatonięcie], Moc Monet +7

#### Pasywka bojowa: Reakcja według Kamerdynera

*od ulepszenia 2; posiadane 4× Posępność*

- Po wygranym Starciu nakłada na cel 1 [Zatonięcie] (3 razy na turę)

#### Pasywka bojowa: Reakcja według Kamerdynera

*od ulepszenia 4; posiadane 4× Posępność*

- Po wygranym Starciu nakłada na cel 1 [Zatonięcie] (3 razy na turę)  
- Jeżeli cel ma [Echa Rezydencji], nakłada zamiast tego 3 [Zatonięcie]

#### Pasywka wsparcia: Trening na Ten Dzień

*od ulepszenia 3; posiadane 4× Posępność*

Gdy 1 Sojusznik z najniższą Poczytalnością trafi wroga z 5+ [Zatonięcie], odzyskuje 2 Poczytalności (4 razy na turę)

#### Pasywka wsparcia: Trening na Ten Dzień

*od ulepszenia 4; posiadane 4× Posępność*

Gdy 1 Sojusznik z najniższą Poczytalnością trafi wroga z 5+ [Zatonięcie], odzyskuje 3 Poczytalności (4 razy na turę)

#### Kwestie

- **Pozyskanie Persony:** Excuse me. Here is a cup of afternoon tea, courtesy of this house. Please, enjoy your time here.
- **Poranne pozdrowienie:** We have prepared a simple spread of custard and a glass of wine for your breakfast. Please relax and enjoy; a cup of black tea will be provided after this meal.
- **Południowe pozdrowienie:** This manor rarely gets any sunlight. Fuel has been added to the wood stove as per Chief Butler Outis' orders. Warm yourself by the flame, if you will.
- **Wieczorne pozdrowienie:** A warm, thick duck-down bedding has been prepared in anticipation of the cold. Please have a restful night. We must depart to join a meeting regarding a hunt.
- **Rozmowa #1:** Chief Butler Outis converses day and night with the Mistress in our stead. Some nights, her communication with the mistress lasts until sunrise.
- **Rozmowa #2:** You may hear some... commotion coming from the basement. The Butlers are training in preparation for the hunt; please do not allow the sounds of clashing metal to worry your mind.
- **Rozmowa #3:** This tea is prepared using leaves delivered to this location by the Devyat' Association, which are then infused directly without being broken. It would be no hyperbole to say that this tea variety represents the utmost excellence of Wuthering Heights that has been passed down through the generations.
- **Rozmowa po Uptie #1:** Ah, has the noise disturbed you? Our sincere apologies. An uninvited guest had appeared on the premises... and it took the Butlers quite the effort to persuade them to leave the premises. Please, do understand.
- **Rozmowa po Uptie #2:** Naturally, any and all damages or stains incurred in response to the uninvited guests will be taken care of by the excellent cleaning-expert Butlers of this manor. There is no need for the Master to worry; it will all be returned to as it was before.
- **Bezczynność:** ... If my presence disturbs your deliberation, then the room will be vacated for your sole use.
- **Uptie:** ... Come this way, dear guests. For any and all uninvited guests, though we sincerely apologize for this impudence, we must ask you to immediately vacate the premises.
- **Wysłanie:** Always ready to be summoned.
- **Wejście na etap:** Faust will receive the guests.
- **Podgląd w bitwie:** Is something not to your liking?
- **Rozpoczęcie ataku:** ... This way, please.
- **Pochwianie wroga:** How ill-mannered.
- **Pochwianie:** Hup...
- **Zabójstwo wroga:** Please vacate the premises. Immediately.
- **Śmierć:** My deepest apologies, Lady Outis, Mistress. I have failed to complete my... duties...
- **Test zdany:** Effortless.
- **Test niezdany:** These deficiencies were unexpected...
- **Okrzyk zwycięstwa:** The uninvited guests have been properly taken care of. A few possible points of failure for the hunt have been identified. They will be addressed.
- **Spełnienie dodatkowych warunków:** A perfect response. Let this success inspire us to lead the Chief Butler's hunt to victory.
- **Jęk przegranej:** My most sincere apologies; our response was far from acceptable. ... I shall try my utmost to not disappoint you.

### 000 Biuro MultiCrack Szefowa — Faust

> Dziesiąta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 4                                                           |
| HP                        | 66 (+2,28 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                       |
| Poziom obrony             | poziom −1                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×2 (Fatal), Obuch ×0,5 (Endured) |
| Progi Stagger (HP)        | 70% / 40% / 20%                                             |
| Grzech wyróżniony         | Posępność                                                   |
| Przynależność             | Multi_Crack                                                 |
| Słowa kluczowe            | Ładowanie                                                   |
| Data aktualizacji         | 20240808                                                    |

#### Umiejętność 1 (×3): Aktywacja 40Y-3

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Żądza  | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zużywa 5 Licznika [Ładowanie], aby zyskać Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o 2

*Od ulepszenia 2:* [Przy Użyciu] Zużywa 5 Licznika [Ładowanie], aby zyskać Moc Monet +1  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o 3

*Od ulepszenia 4:* [Przy Użyciu] Zużywa 5 Licznika [Ładowanie], aby zyskać Moc Monet +2  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o 3

#### Umiejętność 2 (×2): Wsteczny Prąd Ładowania

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Obuch |          4 |         +3 |      3 |           +4 |    1 |
|          3 | Zawiść | Obuch |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli Licznik [Ładowanie] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładowanie])% Maks. HP, aby zwiększyć Licznik [Ładowanie] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładowanie], aby zyskać Moc Monet +1  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładowanie] i zadaje +([Ładowanie])% obrażeń za każdy 1 [Ładowanie] zużyty tą Umiejętnością (maks. 60%)

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli Licznik [Ładowanie] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładowanie])% Maks. HP, aby zwiększyć Licznik [Ładowanie] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładowanie], aby zyskać Moc Monet +1  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładowanie] i zadaje obrażenia +([Ładowanie] + 3)% za każdy 1 [Ładowanie] zużyty tą Umiejętnością (maks. 120%)

*Od ulepszenia 4:* [Przy Użyciu] Jeżeli Licznik [Ładowanie] wynosi od 5 do 9, zużywa HP równe 2 x (10 - Licznik [Ładowanie])% Maks. HP, aby zwiększyć Licznik [Ładowanie] do 10  
[Przy Użyciu] Zużywa 10 Licznika [Ładowanie], aby zyskać Moc Monet +2  
Moneta 3: Jeżeli Rezonans (z tą Umiejętnością włącznie) wynosi 3 lub więcej, zużywa cały posiadany Licznik [Ładowanie] i zadaje obrażenia +([Ładowanie] + 4)% za każdy 1 [Ładowanie] zużyty tą Umiejętnością (maks. 180%)

#### Umiejętność 3 (×1): Ładowanie 40Y-3

| Ulepszenie | Grzech    | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Posępność | Obuch |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Przy 2+ [Ładowanie] Moc Monet +2  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o ([Ładowanie] + 4) (maks. 7)  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o ([Ładowanie] + 4) (maks. 7)  
Moneta 4: Przy 3+ [Ładowanie] zadaje +4% obrażeń za każdy 1 [Ładowanie] (maks. 20%)

*Od ulepszenia 4:* Moc Monet +1 za każdy 1 [Ładowanie] (maks. 4)  
Moneta 1: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o ([Ładowanie] + 5) (maks. 8)  
Moneta 2: [Przy Trafieniu] Zwiększa własny Licznik [Ładowanie] o ([Ładowanie] + 5) (maks. 8)  
Moneta 4: Przy 3+ [Ładowanie] zadaje +8% obrażeń za każdy 1 [Ładowanie] (maks. 40%)  
Moneta 4: [Przy Trafieniu] Nakłada w następnej turze 1 Wrażliwość na Zazdrość  
- Przy 2+ [Ładowanie] nakłada dodatkowo 1 Wrażliwość na Zazdrość

#### Obrona: Ładowanie

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Zawiść  | obrona: blok |         12 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zwiększa własny Licznik [Ładowanie] o 2 (2 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zwiększa własny Licznik [Ładowanie] o 4 (2 razy na turę)

#### Pasywka bojowa: Rozkład Prądem

*od ulepszenia 2; posiadane 3× Zawiść*

Za każde łączne zużycie 10 własnego Licznika [Ładowanie] podczas walki zyskuje 1 [Ładowanie]  
Przy 2+ [Ładowanie] zadaje +([Ładowanie] x 3)% obrażeń (maks. 15%)  
  
Przy zabiciu wroga ta jednostka i 1 Sojusznik z najniższym Licznikiem [Ładowanie] zyskują Licznik [Ładowanie] równy [Ładowanie] (maks. 3; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładowanie])

#### Pasywka bojowa: Rozkład Prądem

*od ulepszenia 4; posiadane 3× Zawiść*

Za każde łączne zużycie 10 własnego Licznika [Ładowanie] podczas walki zyskuje 1 [Ładowanie]  
Przy 2+ [Ładowanie] zadaje +([Ładowanie] x 3)% obrażeń (maks. 15%)  
- Jeżeli cel ma poniżej 50% HP, zadaje dodatkowo +([Ładowanie] x 5)% obrażeń (maks. 25%)  
  
Przy zabiciu wroga ta jednostka i 2 Sojuszników z najniższym Licznikiem [Ładowanie] zyskują Licznik [Ładowanie] równy (2 + [Ładowanie]) (maks. 5; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładowanie])

#### Pasywka wsparcia: Pomocniczy Prąd Rozkładu

*od ulepszenia 3; posiadane 5× Zawiść*

Gdy 1 Sojusznik z najniższym Licznikiem [Ładowanie] zabije wroga, zyskuje 2 Licznika [Ładowanie] (1 raz na turę; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładowanie])

#### Pasywka wsparcia: Pomocniczy Prąd Rozkładu

*od ulepszenia 4; posiadane 5× Zawiść*

Gdy 1 Sojusznik z najniższym Licznikiem [Ładowanie] zabije wroga, zyskuje 3 Licznika [Ładowanie] (1 raz na turę; najpierw sojusznicy z Umiejętnościami zużywającymi lub samodzielnie zyskującymi [Ładowanie])

#### Kwestie

- **Pozyskanie Persony:** While there are numerous deficiencies and points of failure to this plan, Faust will hone it into utter, unfailing perfection.
- **Poranne pozdrowienie:** An arm can always be spared for a cup of coffee in the morning. There are three more arms to utilize, after all.
- **Południowe pozdrowienie:** Please remember to submit the receipts after using a corporate credit card. This Office may no longer provide a lunch budget should the employees continuously fail to submit their receipts.
- **Wieczorne pozdrowienie:** The prosthetic body does not feel muscular pain, even if it were to be put to work from sunrise to sunset. ... However, a regular maintenance may be needed to prevent creaking.
- **Rozmowa #1:** If you would ever consider replacing more parts of your body than your head with prostheses, a good recommendation would be the Tres Association certified G10 model prosthetic legs. A high-performance ambulatory apparatus is very useful for making oneself scarce from high-risk situations.
- **Rozmowa #2:** The WARP train round trip ticket has been purchased via private funds, with Faust reserving a first class seat. I do not yet know why the first class ticket has been purchased instead of the economy class ticket; however, Faust must know of the reason.
- **Rozmowa #3:** A whole-body prosthetic has been considered, yes. ... However, the upgrade budget for higher-quality prosthetics and the related risks were too significant to be followed through. Faust believed it would be more efficient to slowly upgrade this body toward an increasingly stronger partial prosthetic.
- **Rozmowa po Uptie #1:** A greatsword of this size can be wielded by any individual as long as they possess sufficient budget, enough time to acclimatize, and the work of a trusted workshop. Of course, it is up to each individual as to what kind of combat style they wish to employ.
- **Rozmowa po Uptie #2:** Prosthetic bodies are rarely installed with pain receptors. Therefore, Fixers such as ourselves who utilize prosthetic bodies do not fear pain or injury. ... It is much more expensive to fix a prosthetic than it is to heal flesh, however.
- **Bezczynność:** To summon someone and not address them is a highly inefficient action.
- **Uptie:** The contract target has been taken care of. The meticulous preparation for this contract expedition has certainly borne fruit.
- **Wysłanie:** All preparations have been made. Let us depart.
- **Wejście na etap:** Model 40Y-3 fully charged. Ready for deployment.
- **Podgląd w bitwie:** Have you forgotten the plan?
- **Rozpoczęcie ataku:** Attack range confirmed.
- **Pochwianie wroga:** Efficiently...
- **Pochwianie:** Uh...
- **Zabójstwo wroga:** ... dispatched.
- **Śmierć:** I have... insurance...
- **Test zdany:** As per Faust's calculations.
- **Test niezdany:** There was an error.
- **Okrzyk zwycięstwa:** A predictable victory, guided by Faust's knowledge.
- **Spełnienie dodatkowych warunków:** This contract was completed far ahead of schedule. A majority of credit would go to Faust and my expertise, but your effort was at an acceptable level as well.
- **Jęk przegranej:** This expedition was a failure. Expeditious retreat and prosthetic replacement are necessary before we prepare for the expedition once again.

### 000 LCE E.G.O:: Gwiazda Żarzącego Kwiatu — Faust

> Jedenasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 5                                                           |
| HP                        | 66 (+2,28 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                       |
| Poziom obrony             | poziom −1                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×2 (Fatal), Obuch ×0,5 (Endured) |
| Progi Stagger (HP)        | 50% / 20%                                                   |
| Grzech wyróżniony         | Gniew                                                       |
| Przynależność             | Limbus_Company, Limbus_Company_Lce                          |
| Słowa kluczowe            | Podpalenie                                                  |
| Data aktualizacji         | 20250123                                                    |

#### Umiejętność 1 (×3): Zapłon

| Ulepszenie | Grzech   | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Obuch |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Obuch |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Przy 10+ [Podpalenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Podpalenie] i zwiększa własny Licznik [Podpalenie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Podpalenie]

*Od ulepszenia 2:* [Przy Użyciu] Przy 10+ [Podpalenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Podpalenie] i zwiększa własny Licznik [Podpalenie] o 1  
[Przy Użyciu] Przy 10+ ([Podpalenie] własnej + [Podpalenie] celu) Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Przy 10+ [Podpalenie] nakłada dodatkowo 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Podpalenie]

*Od ulepszenia 4:* [Przy Użyciu] Przy 10+ [Podpalenie] zadaje +10% obrażeń  
[Przy Użyciu] Zyskuje 7 [Podpalenie] i zwiększa własny Licznik [Podpalenie] o 1  
[Przy Użyciu] Moc Monet +1 za każde 10 ([Podpalenie] własnej + [Podpalenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Przy 10+ [Podpalenie] nakłada dodatkowo 3 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Podpalenie]

#### Umiejętność 2 (×2): E.G.O Gwiazda Żarzącego Kwiatu

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Obuch |          2 |         +4 |      3 |           +3 |    1 |
|          3 | Pycha  | Obuch |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Pycha  | Obuch |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Przy 10+ [Podpalenie] zadaje +10% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Podpalenie] o 4  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 2 [Podpalenie]

*Od ulepszenia 2:* Zadaje +10% obrażeń za każde 10 [Podpalenie] (maks. 20%)  
[Przy Użyciu] Zwiększa własny Licznik [Podpalenie] o 4  
[Przy Użyciu] Przy 4+ ([Podpalenie] własnej + [Podpalenie] celu) Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 3 [Podpalenie]

*Od ulepszenia 4:* Zadaje +10% obrażeń za każde 10 [Podpalenie] (maks. 20%)  
[Przy Użyciu] Zwiększa własny Licznik [Podpalenie] o 4  
[Przy Użyciu] Moc Monet +1 za każde 4 ([Podpalenie] własnej + [Podpalenie] celu) (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Trafienie bez Pęknięcia] Nakłada 3 [Podpalenie]  
Moneta 3: [Przy Trafieniu] Jeżeli cel ma 15+ [Podpalenie], zwiększa Licznik [Podpalenie] celu o 2

#### Umiejętność 3 (×1): Pociągnięta Płomieniem

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Obuch |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Obuch |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [Początek Walki] Zyskuje 7 [Podpalenie] i zwiększa własny Licznik [Podpalenie] o 1  
[Przed Użyciem] Przy 30+ [Podpalenie] zamiast tego uruchamia „Maks. Dostrojenie Gwiazdy Żarzącego Kwiatu 【Degradacja】”  
Zadaje +7.5% obrażeń za każde 5 [Podpalenie] (maks. 30%)  
[Przy Użyciu] Przy 10+ ([Podpalenie] własnej + [Podpalenie] celu) Moc Bazowa +1  
[Przy Użyciu] Jeżeli brakuje tej jednostce 30%+ HP, Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Podpalenie]

*Od ulepszenia 4:* [Początek Walki] Zyskuje 7 [Podpalenie] i zwiększa własny Licznik [Podpalenie] o 1  
[Przed Użyciem] Przy 30+ [Podpalenie] zamiast tego uruchamia „Maks. Dostrojenie Gwiazdy Żarzącego Kwiatu 【Degradacja】”  
Zadaje +12.5% obrażeń za każde 5 [Podpalenie] (maks. 50%)  
[Przy Użyciu] Moc Bazowa +1 za każde 10 ([Podpalenie] własnej + [Podpalenie] celu) (maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Podpalenie]

#### Umiejętność 4 (×0): Maks. Dostrojenie Gwiazdy Żarzącego Kwiatu 【Degradacja】

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Obuch |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Gniew  | Obuch |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 1:* Ta jednostka umiera po zakończeniu ataku tą Umiejętnością.  
- Jeżeli podczas używania tej Umiejętności HP spadnie do 1, pozostaje na poziomie 1 do końca działania Umiejętności.  
[Przy Użyciu] Zadaje +7.5% obrażeń za każde 5 [Podpalenie] (maks. 30%)  
[Przy Użyciu] Przy 10+ ([Podpalenie] własnej + [Podpalenie] celu) Moc Bazowa +1  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 2)  
[Przed Atakiem] Waga ataku +1 za każde 20% brakującego HP tej jednostki (maks. 2)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Podpalenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 3 [Podpalenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zadaje +10% obrażeń za każde 20% brakującego HP tej jednostki (maks. 30%)

*Od ulepszenia 4:* Ta jednostka umiera po zakończeniu ataku tą Umiejętnością.  
- Jeżeli podczas używania tej Umiejętności HP spadnie do 1, pozostaje na poziomie 1 do końca działania Umiejętności.  
[Przy Użyciu] Zadaje +12.5% obrażeń za każde 5 [Podpalenie] (maks. 50%)  
[Przy Użyciu] Moc Bazowa +1 za każde 10 ([Podpalenie] własnej + [Podpalenie] celu) (maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 30% brakującego HP tej jednostki (maks. 3)  
[Przed Atakiem] Waga ataku +1 za każde 20% brakującego HP tej jednostki (maks. 4)  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Podpalenie]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 2: [Przy Trafieniu] Nakłada 4 [Podpalenie]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: [Przy Trafieniu] Zadaje +10% obrażeń za każde 20% brakującego HP tej jednostki (maks. 30%)

#### Obrona: Rezonans przez Dostrojenie Gwiazdy Żarzącego Kwiatu.

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           −2 |    1 |
|          4 | Gniew   | obrona: unik |          4 |        +10 |      1 |           −2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Traci 5 [Podpalenie] (1 raz na turę)  
[Udany Unik] Traci 5 [Podpalenie] (1 raz na turę)

*Od ulepszenia 4:* [Przy Użyciu] Przy 10+ [Podpalenie] Moc Monet +3  
[Przy Użyciu] Traci 5 [Podpalenie] (1 raz na turę)  
[Udany Unik] Traci 5 [Podpalenie] (1 raz na turę)

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 1*

Nie może zostać Ogłuszona ani spaść poniżej 1 HP od obrażeń [Podpalenie].

#### Pasywka bojowa: Ognioodporność

*od ulepszenia 2*

Nie może zostać Ogłuszona ani spaść poniżej 1 HP od obrażeń [Podpalenie].

#### Pasywka bojowa: Ćma Płomieni

*od ulepszenia 2; posiadane 3× Gniew*

Na początku walki, jeżeli brakuje tej jednostce 80%+ HP i [Podpalenie] jest poniżej 30, zyskuje [Podpalenie] do 30. (1 raz na spotkanie)  
  
Na koniec tury zyskuje w następnej turze 1 [Wzrost Poziomu Ataku] za każde 6 [Podpalenie] (maks. 5)  
  
Po śmierci uruchamia następujące efekty:  
- Nakłada 2 [Podpalenie] na wszystkich wrogów i dzieli własne [Podpalenie] między nich (maks. 3 na wroga)  
- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie  
  
Jeżeli ta jednostka umarła wskutek efektu Umiejętności „Maks. Dostrojenie Gwiazdy Żarzącego Kwiatu 【Degradacja】”, efekt jest wzmocniony:  
- Nakłada 3 [Podpalenie] na wszystkich wrogów i dzieli własne [Podpalenie] między nich (maks. 5 na wroga)  
- Zyskuje po 2 zasoby E.G.O dla 2 atrybutów o najmniejszym stanie  
- Jeżeli ta jednostka miała 30+ [Podpalenie], nakłada 3 [Wzrost Poziomu Ataku] na 1 Sojusznika wchodzącego z rezerwy

#### Pasywka wsparcia: Ciepło Resztkowe

*od ulepszenia 3; rezonans 3× Gniew*

Gdy 1 Sojusznik z najniższą Poczytalnością nakłada [Podpalenie] efektem trafienia Umiejętności podstawowej, nakłada dodatkowo 2 [Podpalenie] (maks. 3 razy)  
- Jeżeli atakowany cel ma 30+ [Podpalenie], zamiast tego zwiększa Licznik [Podpalenie] o 1 (maks. 3 razy)

#### Kwestie

- **Pozyskanie Persony:** Subject's engagement threat level: moderately high. However, considering its self-destructive nature under specific circumstances... Ardor Blossom Moth final designation: WAW-5.
- **Poranne pozdrowienie:** The following tasks must be completed this morning: Distortion progression rate check, Peccatula population inspection, and Abnormality containment work. There is much to be done today.
- **Południowe pozdrowienie:** The After Team of the Clearance department has captured a new Abnormality, which is currently en route to this facility. It may be best that we replace today's allotted lunchtime with... research time for the new Abnormality.
- **Wieczorne pozdrowienie:** Yi Sang. Your passion is admirable, but delayed bedtime may adversely affect the efficacy of your research contributions. LCE promotes the timely departure of its employees— ... Well, I don't suppose mere words will make him budge. J-just a moment, I implore you to leave the lights on for now. There is still much—
- **Rozmowa #1:** Mm. If merit were to be the sole criterion by which one's aptitude for the LCE Chief researcher position may be measured, then that role would have rightly gone to Faust. Yet... that is simply not my place to be as I am now.
- **Rozmowa #2:** Unless one is a genius of Faust's caliber, one mustn't approach Distortions and Abnormalities equipped with only basic statistics and theories. The other ingredients include intuition to be able to identify and read the trends, passion for the academics, and... some luck.
- **Rozmowa #3:** LCE extracts Enkephalin in PE-Box forms and even employs a former L Corp. branch researcher... It would be no hyperbole to say that LCE has, in every way that matters, succeeded Lobotomy Corporation. Though we are still quite busy playing catch-up, we will one day surpass them.
- **Rozmowa po Uptie #1:** Given that wings were not originally a part of the human set of limbs, the very first attempts at flight with this E.G.O gear resulted in several... trials and errors. Using this experience as a lesson, perhaps it would be wise to raise the ceilings of the experiment sector somewhat.
- **Rozmowa po Uptie #2:** Most researchers here at the LCE were enticed by the promise of new knowledge—like moths drawn to a flicker of flame. So was Faust. Perhaps that explains the assignment of this E.G.O.
- **Bezczynność:** ... If you have completed your observation, it is recommended that you turn off the device.
- **Uptie:** Those enticed by the lapping flames will be incinerated without a trace.
- **Wysłanie:** What kind of experiment is it, this time?
- **Wejście na etap:** Subject type identified.
- **Podgląd w bitwie:** Keep your distance. This flame spreads far.
- **Rozpoczęcie ataku:** Proceeding with subject repression.
- **Pochwianie wroga:** Structural integrity collapse confirmed.
- **Pochwianie:** Hngh...
- **Zabójstwo wroga:** Subject incinerated.
- **Śmierć:** This experiment... will be a failure...
- **Test zdany:** Experiment success. As expected.
- **Test niezdany:** ... New variable identified. The hypothesis will have to be updated.
- **Okrzyk zwycięstwa:** Experiment complete. No progress from the preceding research data. Not a failure, but this can hardly be deemed a success.
- **Spełnienie dodatkowych warunków:** E.G.O Synchronization rate normal. Subject behavior pattern extraction complete. Progressing to the next research seems viable at this level of success.
- **Jęk przegranej:** ... E.G.O:Ardor Blossom Star damage level at 70%. Experiment continuation is infeasible. ... Further preparation seems necessary before the continuation of this experiment.

### 000 Wataha Heishou - Gałąź Mao, Adept — Faust

> Dwunasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 6                                                           |
| HP                        | 76 (+3,19 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 4–7 / 4–7                                       |
| Poziom obrony             | poziom +3                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×1 (Normal), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 50%                                                         |
| Grzech wyróżniony         | Obżar.                                                      |
| Przynależność             | Black_Beast_Rabbit, H_Corp                                  |
| Słowa kluczowe            | Rozdarcie                                                   |
| Data aktualizacji         | 20250522                                                    |

#### Umiejętność 1 (×3): Szybki Krok

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 6+ [Rozdarcie], Moc Monet +1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozdarcie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa od celu o 3 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozdarcie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

#### Umiejętność 2 (×2): Przedrę drogę, mój Panie.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +6 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozdarcie], Moc Monet +1  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +30% obrażeń

*Od ulepszenia 2:* [Przy Użyciu] Jeżeli cel ma 4+ [Rozdarcie], Moc Monet +1  
[Przy Użyciu] Zyskuje w następnej turze 2 [Pośpiech] (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +30% obrażeń

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x własne [Ostrze Gwiazdy Tianjiu])% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 3 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 4+ [Rozdarcie], Moc Monet +1  
[Przy Użyciu] Zyskuje w następnej turze 2 [Pośpiech] (1 raz na turę)  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: Jeżeli cel ma [Obrzęd Śmierci 【Haste】] lub [Obrzęd Śmierci 【Szczelina】], zadaje +50% obrażeń

#### Umiejętność 3 (×1): Ani oko, ani ucho nie dogoni.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +3 |      3 |           +3 |    1 |
|          4 | Obżar. | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozdarcie] celu)% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 2 lub więcej, Moc Monet +1  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Tianjiu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozdarcie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozdarcie] celu)% obrażeń (maks. 50%)  
Zyskuje Moc Monet zależnie od przewagi Szybkości (Moc Monet +1 za każde 2 różnicy Szybkości; maks. 2)  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Tianjiu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozdarcie], Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 2  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozdarcie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]

#### Umiejętność 4 (×0): Wyższy Heishou - Technika Mao: Objawienie Morza Chmur

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | Cięcie |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżar. | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozdarcie] celu)% obrażeń (maks. 50%)  
Jeżeli Szybkość tej jednostki jest większa od celu o 2 lub więcej, Moc Monet +1  
[Przy Użyciu] Jeżeli cel ma 15+ [Rozdarcie], Moc Monet +1  
[Przy Użyciu] Przy 10+ Szybkości zyskuje 20 [Oddech]; jeżeli Licznik [Oddech] jest poniżej 4, zyskuje Licznik [Oddech] do maks. 4  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 2  
[Koniec Ataku] Zużywa 10 [Ostrze Gwiazdy Tianjiu]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozdarcie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]

*Od ulepszenia 4:* Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +(różnica Szybkości x Moc [Rozdarcie] celu)% obrażeń (maks. 50%)  
Zyskuje Moc Monet zależnie od przewagi Szybkości (Moc Monet +1 za każde 2 różnicy Szybkości; maks. 2)  
[Przy Użyciu] Moc Monet +1 za każde 10 [Rozdarcie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Szybkości zyskuje 20 [Oddech]; jeżeli Licznik [Oddech] jest poniżej 4, zyskuje Licznik [Oddech] do maks. 4  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Wygrane Starcie] Zwiększa Licznik [Rozdarcie] o 2  
[Koniec Ataku] Zużywa 10 [Ostrze Gwiazdy Tianjiu]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Rozdarcie]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 1: [Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 3: Przy 10+ Szybkości zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 3 [Rozdarcie]  
Moneta 3: [Przy Trafieniu] Przy 10+ Szybkości używa tej monety ponownie (1 raz na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Szczelina】]  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada [Obrzęd Śmierci 【Haste】]

#### Obrona: Zostanie to wykonane.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Ataku za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]

*Od ulepszenia 4:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Ataku za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Zyskuje 3 [Biegacz【Mao】]  
[Przy Użyciu] Zyskuje Moc Bazową zależnie od przewagi Szybkości (Moc Bazowa +1 za każde 2 różnicy Szybkości; maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Rozdarcie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Rozdarcie]

#### Obrona: Ochrona Zwinnych Stóp

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | obrona: blok |          4 |         +8 |      1 |           +2 |    1 |
|          4 | Obżar. | obrona: blok |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Tianjiu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Do końca działania tej Umiejętności nie zostaje Ogłuszona przez obrażenia  
[Przy Użyciu] Zyskuje 2 [Ochrona] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
[Przed Użyciem] Przy 10+ [Ostrze Gwiazdy Tianjiu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”  
[Przy Użyciu] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)  
[Przy Użyciu] Do końca działania tej Umiejętności nie zostaje Ogłuszona przez obrażenia  
[Przy Użyciu] Zyskuje 2 [Ochrona] (1 raz na turę)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: 1021207

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Obżar. | obrona: kontra |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Obżar. | obrona: kontra |          5 |         +4 |      3 |           +4 |    1 |

#### Pasywka bojowa: Gwiazda Tianjiu

*od ulepszenia 1*

Gdy Licznik [Obrzęd Śmierci 【Szczelina】] spadnie do 0 i efekt wygaśnie, zyskuje [Znak Rozkładu]

#### Pasywka bojowa: 1021202

*od ulepszenia 1*



#### Pasywka bojowa: Gwiazda Tianjiu

*od ulepszenia 2*

Gdy Licznik [Obrzęd Śmierci 【Szczelina】] spadnie do 0 i efekt wygaśnie, zyskuje [Znak Rozkładu]

#### Pasywka bojowa: Mutacja Heishou [Mao] / Adept Gałęzi Mao

*od ulepszenia 2; posiadane 5× Obżar.*

Jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +2% obrażeń za każde 1 różnicy Szybkości (maks. 10%)  
  
Za każdym razem, gdy sojusznik uruchomi Obrzęd Śmierci podczas walki, zyskuje 1 [Ostrze Gwiazdy Tianjiu] (maks. 5 razy na turę)  
- Jeżeli ta jednostka go uruchomiła, zyskuje dodatkowo 1 [Ostrze Gwiazdy Tianjiu]  
Przy uruchomieniu efektu [Obrona Wsparcia] zyskuje 5 [Ostrze Gwiazdy Tianjiu]

#### Pasywka bojowa: 1021202

*od ulepszenia 2*



#### Pasywka wsparcia: Błyskawiczne Ostrze

*od ulepszenia 3; rezonans 4× Obżar.*

Gdy sojusznik z najwyższą Szybkością zadaje obrażenia [Rozdarcie], zyskuje w następnej turze 1 [Wzrost Poziomu Ataku] (maks. 3 razy na turę)

#### Kwestie

- **Pozyskanie Persony:** That answer will suffice, my lord.
- **Poranne pozdrowienie:** The outcome of the night's assignment can be reviewed here. All has been done as willed.
- **Południowe pozdrowienie:** Though there is no immediate path toward learning all of my lord's teachings, I will attempt to acquire them in full while the sun shines. It is Faust's expertise.
- **Wieczorne pozdrowienie:** My purpose is to fade with the night's glint of the moon. Yet, should I be summoned, I shall stand by my lord as the moon shelters behind the clouds.
- **Rozmowa #1:** What use is there to learning, to questioning...? A conundrum that had once harrowed my mind. Were it not for my lord... I would have been a mere ordinary human, not Faust.
- **Rozmowa #2:** A Heishou may be but a tool... but Faust is different. As a beast of the Heishou - Mao Branch... as a Pinky... I am, with my name restored, a loyal blade and a devoted disciple of my lord.
- **Rozmowa #3:** Accessing the Gesellschaft is... necessary, but I do so with reluctance. They attempt again and again to instruct and enlighten me, but gaining an understanding of my lord's teachings already consumes a majority of my days. ... Yet, one must face their disinclinations for the pursuit of learning.
- **Rozmowa po Uptie #1:** Cloudsplitting Manifestation(雲解顯現). Beasts of the Mao must follow in my wake, for my lord has bestowed me the leash.
- **Rozmowa po Uptie #2:** My lord has impressed upon us many times that the righteous do not make weapons of their might. Yet... even I, a brute whose blade swings before her lips speak, persevere toward righteousness... perhaps that is a road, a way(道) for one to walk down.
- **Bezczynność:** I must be one of the great humans as well, as I have no resentment or covetousness in me. ... My lord, do not laugh.
- **Uptie:** Your will is understood; that vision of righteousness shall swiftly be realized.
- **Wysłanie:** To restore the righteousness that was lost.
- **Wejście na etap:** Adept Heishou, into the fray.
- **Podgląd w bitwie:** Command without hesitation.
- **Rozpoczęcie ataku:** Futility inheres in impossibility(不可違也). I will not be restrained.
- **Pochwianie wroga:** Futile.
- **Pochwianie:** ... Indeed.
- **Zabójstwo wroga:** Find your enlightenment, now.
- **Śmierć:** ... Please straighten my bamboo hat. Yes. That is... enough...
- **Test zdany:** There are times when a blade has the makings of a solution.
- **Test niezdany:** Failed to read the situation at hand.
- **Okrzyk zwycięstwa:** Perpetual flawlessness is an impossibility. Yet, perseverance in that infinite approach to perfection makes this a non-issue.
- **Spełnienie dodatkowych warunków:** Today was a day of no shame, for I have made my contributions to bringing about righteousness. I shall face tomorrow with pride.
- **Jęk przegranej:** ... The rising sun brings me shame. ... My display of incompetence today was no different from my years as an ordinary human.

### 000 Wschodnie Stowarzyszenie Shi Sekcja 3 — Faust

> Trzynasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 0                                                           |
| HP                        | 60 (+2,82 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                       |
| Poziom obrony             | poziom −1                                                   |
| Odporności                | Cięcie ×1 (Normal), Kłucie ×0,5 (Endured), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 70% / 50% / 20%                                             |
| Grzech wyróżniony         | Gniew                                                       |
| Przynależność             | Shi                                                         |
| Słowa kluczowe            | Krwawienie, Oddech                                          |
| Data aktualizacji         | 20251009                                                    |

#### Umiejętność 1 (×3): Rozcięcie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Gniew  | Cięcie |          4 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zyskuje 1 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 2:* [Przy Użyciu] Przy 4+ (suma własnej [Oddech] i [Krwawienie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Przy 4+ (suma własnej [Oddech] i [Krwawienie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Umiejętność 2 (×2): Zabezpieczenie Dystansu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 2:* [Przy Użyciu] Moc Starcia +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 3: [Trafienie Krytyczne] Nakłada 2 [Krwawienie]

*Od ulepszenia 4:* [Przy Użyciu] Moc Starcia +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 4)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zadaje +11% obrażeń za każdy 1 zużyty [Strzała - Shi] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Umiejętność 3 (×1): Lśniący Łuk [弓閃]

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          4 |         +2 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [Przy Użyciu] Moc Monet +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 1: [Trafienie Krytyczne] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Trafienie Krytyczne] Zwiększa Licznik [Krwawienie] celu o 1  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 4: [Trafienie Krytyczne] Nakłada w następnej turze 1 [Spadek Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* [Przy Użyciu] Moc Monet +1 za każde 4 (suma własnej [Oddech] i [Krwawienie] celu) (maks. 2)  
[Przy Użyciu] Zadaje +11% obrażeń za każde 4 [Oddech] (maks. 44%)  
[Przy Użyciu] Zadaje +11% obrażeń za każdy 1 zużyty [Strzała - Shi] (maks. 44%)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 1: [Trafienie Krytyczne] Zyskuje +1 Licznika [Oddech]  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Trafienie Krytyczne] Zwiększa Licznik [Krwawienie] celu o 1  
Moneta 3: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 4: [Trafienie Krytyczne] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)

#### Umiejętność 4 (×0): Błysk Łuku [閃弓]

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Kłucie |          4 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* [Niestarciowy]  
Zewnętrzne efekty nie mogą ponownie uruchomić tej Umiejętności  
Zadaje +24% obrażeń za każdy 1 [Namierzenie Celu] (maks. 72%)  
Zadaje +24% obrażeń przy trafieniu krytycznym za każdy 1 [Namierzenie Celu] (maks. 72%)  
- Przy 4 [Namierzenie Celu] zamiast dwóch powyższych efektów zadaje +444% obrażeń przy trafieniu krytycznym  
[Przy Użyciu] Przy 4+ [Oddech] Moc Bazowa +2  
[Przy Użyciu] Moc Monet +2 za każdy 1 [Namierzenie Celu] (maks. 4)  
[Przy Użyciu] Zyskuje 5 [Oddech] za każdy 1 [Namierzenie Celu]  
[Koniec Ataku] Traci ([Namierzenie Celu] x 5) [Oddech]  
[Koniec Ataku] Usuwa [Postawa Snajperska] i [Namierzenie Celu]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Wbita Strzała]; przy pomyślnym nałożeniu traci 1 [Strzała - Shi]  
Moneta 1: [Przy Zabiciu] Zyskuje w następnej turze 1 [Kres Życia]

*Od ulepszenia 4:* [Niestarciowy]  
Zewnętrzne efekty nie mogą ponownie uruchomić tej Umiejętności  
Zadaje +48% obrażeń za każdy 1 [Namierzenie Celu] (maks. 144%)  
Zadaje +48% obrażeń przy trafieniu krytycznym za każdy 1 [Namierzenie Celu] (maks. 144%)  
- Przy 4 [Namierzenie Celu] zamiast dwóch powyższych efektów zadaje +444% obrażeń przy trafieniu krytycznym  
[Przy Użyciu] Moc Bazowa +2 za każde 4 [Oddech] (maks. 10)  
[Przy Użyciu] Moc Monet +4 za każdy 1 [Namierzenie Celu] (maks. 10)  
[Przy Użyciu] Zyskuje 5 [Oddech] za każdy 1 [Namierzenie Celu]  
[Koniec Ataku] Traci (([Namierzenie Celu] - 1) x 5) [Oddech]  
[Koniec Ataku] Usuwa [Postawa Snajperska] i [Namierzenie Celu]  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Wbita Strzała]; przy pomyślnym nałożeniu traci 1 [Strzała - Shi]  
Moneta 1: [Przy Zabiciu] Zyskuje w następnej turze 1 [Kres Życia]  
Moneta 1: [Zabójstwo Krytyczne Wroga] Zwiększa własny Licznik [Oddech] o 4

#### Obrona: Rozwinięcie Łuk-Ostrza [弓刀]

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |
|          3 | Żądza   | obrona: blok |         14 |         +4 |      1 |           +1 |    1 |

*Od ulepszenia 3:* Jeżeli ta jednostka nie ma [Strzała - Shi], zamiast tego uruchamia „Unik”  
  
[Początek Walki] Jeżeli ma zostać użyty „Błysk Łuku”, zamiast tego używa „Uniku”  
[Początek Walki] Jeżeli ta jednostka ma [Postawa Snajperska], zyskuje Tarczę równą (36 / stos [Namierzenie Celu]) na tę turę (1 raz na turę)  
  
[Koniec Tury] Jeżeli ta jednostka ma [Postawa Snajperska] i nie użyła w tej turze Umiejętności ataku, zyskuje w następnej turze 1 [Namierzenie Celu] (1 raz na turę)  
[Koniec Tury] Jeżeli ta jednostka nie ma [Postawa Snajperska] i ma 1+ [Strzała - Shi], zyskuje w następnej turze po 1 [Postawa Snajperska] i [Namierzenie Celu] (1 raz na turę)

*Od ulepszenia 4:* Jeżeli ta jednostka nie ma [Strzała - Shi], zamiast tego uruchamia „Unik”  
  
[Początek Walki] Jeżeli ma zostać użyty „Błysk Łuku”, zamiast tego używa „Uniku”  
[Początek Walki] Jeżeli ta jednostka ma [Postawa Snajperska], zyskuje Tarczę równą (60 / stos [Namierzenie Celu]) na tę turę (1 raz na turę)  
  
[Koniec Tury] Jeżeli ta jednostka ma [Postawa Snajperska] i nie użyła w tej turze Umiejętności ataku, zyskuje w następnej turze 1 [Namierzenie Celu] (1 raz na turę)  
[Koniec Tury] Jeżeli ta jednostka nie ma [Postawa Snajperska] i ma 1+ [Strzała - Shi], zyskuje w następnej turze po 1 [Postawa Snajperska] i [Namierzenie Celu] (1 raz na turę)

#### Obrona: Unik

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | obrona: unik |          4 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Udany Unik] Zwiększa własny Licznik [Oddech] o 1 (2 razy na turę)

*Od ulepszenia 4:* [Udany Unik] Zwiększa własny Licznik [Oddech] o 1 (3 razy na turę)

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 2; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (2 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia]

#### Pasywka bojowa: Celowanie - Łuk

*od ulepszenia 3*

Jeżeli ta jednostka jest w stanie [Postawa Snajperska], zamienia skrajnie lewą podstawową Umiejętność ataku na „Błysk Łuku” i używa jej na początku walki.  
- Jeżeli przy uruchomieniu tego efektu [Namierzenie Celu] osiąga maksimum, a Umiejętność 3 nie ma ani w Panelu Sterowania, ani w rezerwowym slocie Umiejętności,  
umiejętność obrony w skrajnie lewym slocie jest traktowana jako Umiejętność 3 i zamieniana na „Błysk Łuku”  
  
Zależnie od użytej podstawowej Umiejętności ataku stosuje poniższe efekty (atrybut Grzechu pochodzi z użytej Umiejętności)  
- Umiejętność 1: Moc Bazowa +1, obrażenia +11%  
- Umiejętność 2: Moc Bazowa +1, Moc Monet +1, obrażenia +22%  
- Umiejętność 3: Moc Bazowa +4, Moc Monet +4, obrażenia +44%  
  
※ Jeżeli na początku walki wyposażono Umiejętność E.G.O, [Postawa Snajperska] zostaje zdjęty, a „Błysk Łuku” nie jest używany.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 3; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (2 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia]

#### Pasywka bojowa: Celowanie - Łuk

*od ulepszenia 4*

Jeżeli ta jednostka jest w stanie [Postawa Snajperska], zamienia skrajnie lewą podstawową Umiejętność ataku na „Błysk Łuku” i używa jej na początku walki.  
- Jeżeli przy uruchomieniu tego efektu [Namierzenie Celu] osiąga maksimum, a Umiejętność 3 nie ma ani w Panelu Sterowania, ani w rezerwowym slocie Umiejętności,  
umiejętność obrony w skrajnie lewym slocie jest traktowana jako Umiejętność 3 i zamieniana na „Błysk Łuku”  
  
Zależnie od użytej podstawowej Umiejętności ataku stosuje poniższe efekty (atrybut Grzechu pochodzi z użytej Umiejętności)  
- Umiejętność 1: Moc Bazowa +1, obrażenia +11%  
- Umiejętność 2: Moc Bazowa +1, Moc Monet +1, obrażenia +22%  
- Umiejętność 3: Moc Bazowa +4, Moc Monet +4, obrażenia +44%  
  
※ Jeżeli na początku walki wyposażono Umiejętność E.G.O, [Postawa Snajperska] zostaje zdjęty, a „Błysk Łuku” nie jest używany.

#### Pasywka bojowa: Shi-no-Yumi

*od ulepszenia 4; posiadane 3× Żądza*

Przy 4 [Strzała - Shi]: gdy ta jednostka zyskuje Moc [Oddech] efektem podstawowej Umiejętności ataku, zwiększa Licznik [Oddech] o 1 (3 razy na spotkanie; licznik limitu resetuje się, gdy [Strzała - Shi] spadnie do 3)  
Jeżeli ta jednostka użyła Umiejętności „Błysk Łuku” przy 2+ [Namierzenie Celu], zyskuje w następnej turze 2 [Wzrost Obrażeń Cięcia]

#### Pasywka wsparcia: Celowanie w Punkt

*od ulepszenia 3; rezonans 4× Żądza*

Na koniec tury nakłada w następnej turze 1 [Wzrost Obrażeń Przebicia] na sojusznika, który w tej walce nałożył najwięcej Mocy [Krwawienie] na wrogów Umiejętnościami i Pasywkami (łącznie z Umiejętnościami E.G.O; przy remisie wygrywa Tożsamość wcześniejsza w kolejności przydziału; nie uruchamia się, jeżeli nikt nie nałożył Mocy [Krwawienie] w tej turze)

#### Kwestie

- **Pozyskanie Persony:** Rain pelts awake hearts, Alleyways puddle with steps; The rest is silence.
- **Poranne pozdrowienie:** It is an unfounded rumor that the Association operates only at night; there is no specific time during which we carry out our operations, as they are practicality-based decisions that vary for each target. We also exist in the liminal space between the first light and the early scent of dawn.
- **Południowe pozdrowienie:** Will you not take a moment to imbibe a cup of tea? One must never forget to take breaks, even when swamped by continuous work. By disregarding this simple fact, one may even be forced to let live a life that was not supposed to see tomorrow.
- **Wieczorne pozdrowienie:** The hour is late. Rest, and do not unnecessarily expose yourself to the night air. ... Faust prefers to see only one type of life at this hour: moving targets.
- **Rozmowa #1:** There is no single correct answer to assassinations. Anything—a sword, an arrow, or even a pebble on the ground—can be an effective tool for the task. Each branch has simply chosen different weapons that fit their environs better. And for us, it happens to be the bowblade.
- **Rozmowa #2:** One may wonder if the supply is far behind demand in this business... and so does Faust, to a degree. Resentment floods the City like this pouring rain, after all. ... Which is why... it cannot be helped that only a few can carry out the deed.
- **Rozmowa #3:** A straight shot will always strike true. If it hasn't, there can be only one explanation: an excessive, unnecessary attachment to the target. The target has no face, no history, no family or friends. Those who see them have no place in this business.
- **Rozmowa po Uptie #1:** Even in the City of inequities, one thing remains fair: death. Fairness for the beggar who kneels over the wet pavement... and for the loan shark who disparages him from above. ... Both contracts completed.
- **Rozmowa po Uptie #2:** Bows are not universally applicable tools, of course, and that is why it has a blade as well. An assassin equipped for both ranged and melee combat makes for a rather... formidable opponent.
- **Bezczynność:** ... Will you listen to the rain, together?
- **Uptie:** Nock the arrow, pull, loose—it punches through the target, felling it. It is simple, manual labor with very little chance of error.
- **Wysłanie:** Has the target been designated?
- **Wejście na etap:** Uchiokoshi.
- **Podgląd w bitwie 1:** Waiting for the right moment.
- **Podgląd w bitwie 2:** ... Target locked.
- **Rozpoczęcie ataku:** Let the pelting rain bury you.
- **Pochwianie wroga:** Clean shot through the lung.
- **Pochwianie:** Mm...
- **Zabójstwo wroga:** Bullseye.
- **Śmierć:** Again, fairness is simply a universal concept—even... for me.
- **Test zdany:** Elementary work for an assassin.
- **Test niezdany:** ... Aimed too high.
- **Okrzyk zwycięstwa:** Contract fulfilled. While having to resort to melee was regrettable... as always, there were no witnesses.
- **Spełnienie dodatkowych warunków:** The pelting raindrops shroud the falling arrows, and they will die in the downpour without knowing what killed them. This is how the eastern branch kills.
- **Jęk przegranej:** Though I infused this bow with my very own blood... neither opportunity nor luck were on my side. As a failure to complete a contract results in death... this shall be my end, for I have slipped to the wrong side of the boundary of death.

### 000 Akolitka Wskazującego: 【Karteczka】 — Faust

> Czternasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 7                                                           |
| HP                        | 57 (+2,69 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                       |
| Poziom obrony             | poziom +1                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×2 (Fatal), Obuch ×1 (Normal) |
| Progi Stagger (HP)        | 60% / 30%                                                   |
| Grzech wyróżniony         | Lenistwo                                                    |
| Przynależność             | Index_Finger                                                |
| Słowa kluczowe            | Oddech, Zatonięcie                                          |
| Data aktualizacji         | 20251231                                                    |

#### Umiejętność 1 (×3): Niezawodnie, zgodnie z Nakazem

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lenistwo | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +10% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 2:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +10% obrażeń  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1 i zadaje +20% obrażeń  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 2: [Trafienie Krytyczne] Nakłada 1 [Zatonięcie]

#### Umiejętność 2 (×2): Wypełnia Nakaz i doskonali siebie.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1  
[Przy Użyciu] Zyskuje 3 [Oddech]  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 2:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Starcia +1  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Przy Użyciu] Zyskuje 3 [Oddech] i zwiększa własny Licznik [Oddech] o 1  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Końcowa +1  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 3 [Oddech] i zwiększa własny Licznik [Oddech] o 2  
Moneta 1: [Przy Trafieniu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 2

#### Umiejętność 3 (×1): Zgodnie z Nakazem, zostaniesz wyeliminowany.

| Ulepszenie | Grzech    | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Posępność | Cięcie |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Posępność | Cięcie |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], zadaje +20% obrażeń przy trafieniu krytycznym  
Przy 6+ (suma własnej [Oddech] i [Zatonięcie] celu) Moc Monet +1  
[Początek Walki] Przy 6+ [Łaska Nakazu] wszystkie Monety tej Umiejętności zmieniają się w [Moneta Niezniszczalna]  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: Zadaje +2.5% obrażeń za każdy 1 [Łaska Nakazu] (maks. 20%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +30% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 2

*Od ulepszenia 4:* Jeżeli ta Umiejętność ma wyryte [Znak Nakazu], Moc Końcowa +1 i zadaje +30% obrażeń przy trafieniu krytycznym  
Moc Monet +1 za każde 6 (suma własnej [Oddech] i [Zatonięcie] celu) (maks. 2)  
[Początek Walki] Przy 6+ [Łaska Nakazu] wszystkie Monety tej Umiejętności zmieniają się w [Moneta Niezniszczalna] i zadaje +30% obrażeń  
[Przy Użyciu] Zwiększa własny Licznik [Oddech] o 3  
- Zyskuje Oddech równy ([Łaska Nakazu]/3) (zaokrąglone w dół)  
Moneta 1: [Przy Trafieniu] Zyskuje 1 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: Zadaje +5% obrażeń za każdy 1 [Łaska Nakazu] (maks. 40%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +60% obrażeń  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Trafienie Krytyczne] Zwiększa Licznik [Zatonięcie] celu o 3

#### Obrona: Tkanina utkana z zesłanego Nakazu

| Ulepszenie | Grzech    | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | --------- | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Posępność | obrona: kontra |          3 |         +2 |      3 |           +2 |    1 |
|          4 | Posępność | obrona: kontra |          3 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moc Końcowa +1 za każde 3 [Łaska Nakazu] (maks. 3)  
[Początek Walki] Zyskuje Tarczę równą 10% Maks. HP (1 raz na turę)  
- Za każde 5 [Karma] wartość Tarczy uzyskiwanej tym efektem maleje o 1%; przy 50+ [Karma] nie zyskuje Tarczy  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

*Od ulepszenia 4:* Moc Końcowa +1 i zadaje +10% obrażeń za każde 3 [Łaska Nakazu] (maks. odpowiednio 3 i 30%)  
[Początek Walki] Zyskuje Tarczę równą 15% Maks. HP (1 raz na turę)  
- Za każde 5 [Karma] wartość Tarczy uzyskiwanej tym efektem maleje o 1.5%; przy 50+ [Karma] nie zyskuje Tarczy  
[Przy Użyciu] Zyskuje 2 [Oddech]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Zatonięcie]  
Moneta 3: [Przy Trafieniu] Nakłada 1 [Zatonięcie]

#### Pasywka bojowa: Nakaz przekazany Karteczką

*od ulepszenia 1*

Na początku tury  
- Zyskuje [Nakaz [Kartka] I] / [Nakaz [Kartka] II] / [Nakaz [Kartka] III] / [Nakaz [Kartka] IV] zależnie od własnej wartości [Łaska Nakazu]  
- Nakłada [Cel Nakazu] na 1 losowego wroga (w walce skupionej: na część ciała)  
- Nakłada [Znak Nakazu] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)  
· Przy 6+ [Łaska Nakazu] efekt nakłada najpierw na Umiejętność 3  
- Jeżeli ta jednostka jest Ogłuszona, Niezdolna do działania, w Panice lub w Korozji E.G.O, żaden z powyższych efektów ani warunek wykonania [Nakaz] nie działa

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 1*

Na koniec tury: jeżeli [Nakaz] został wykonany w tej turze, odzyskuje 4 Poczytalności i zyskuje 1 [Łaska Nakazu] (1 raz na turę)  
- Jeżeli przy wykonywaniu [Nakaz] główny cel ma [Cel Nakazu], zamiast tego odzyskuje 8 Poczytalności i zyskuje 3 [Łaska Nakazu]  
  
Na koniec tury: jeżeli [Nakaz] nie został wykonany w tej turze, zyskuje 5 [Karma]  
- Przy 9 [Łaska Nakazu] nie zyskuje [Karma]  
- Jeżeli ta jednostka próbowała wykonać [Nakaz] na początku walki, ale nie mogła namierzyć celu podczas walki, nie zyskuje [Karma]

#### Pasywka bojowa: Nakaz przekazany Karteczką

*od ulepszenia 2*

Na początku tury  
- Zyskuje [Nakaz [Kartka] I] / [Nakaz [Kartka] II] / [Nakaz [Kartka] III] / [Nakaz [Kartka] IV] zależnie od własnej wartości [Łaska Nakazu]  
- Nakłada [Cel Nakazu] na 1 losowego wroga (w walce skupionej: na część ciała)  
- Nakłada [Znak Nakazu] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)  
· Przy 6+ [Łaska Nakazu] efekt nakłada najpierw na Umiejętność 3  
- Jeżeli ta jednostka jest Ogłuszona, Niezdolna do działania, w Panice lub w Korozji E.G.O, żaden z powyższych efektów ani warunek wykonania [Nakaz] nie działa

#### Pasywka bojowa: Wola Nakazu

*od ulepszenia 2*

Na koniec tury: jeżeli [Nakaz] został wykonany w tej turze, odzyskuje 4 Poczytalności i zyskuje 1 [Łaska Nakazu] (1 raz na turę)  
- Jeżeli przy wykonywaniu [Nakaz] główny cel ma [Cel Nakazu], zamiast tego odzyskuje 8 Poczytalności i zyskuje 3 [Łaska Nakazu]  
  
Na koniec tury: jeżeli [Nakaz] nie został wykonany w tej turze, zyskuje 5 [Karma]  
- Przy 9 [Łaska Nakazu] nie zyskuje [Karma]  
- Jeżeli ta jednostka próbowała wykonać [Nakaz] na początku walki, ale nie mogła namierzyć celu podczas walki, nie zyskuje [Karma]

#### Pasywka bojowa: Ostrze Akolity

*od ulepszenia 2; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Posępność*

Zadaje +2% obrażeń Umiejętnościami z [Znak Nakazu] za każdy 1 [Łaska Nakazu] (maks. 16%)  
- Przy 9 [Łaska Nakazu] zamiast tego zadaje +20% obrażeń podstawowymi Umiejętnościami  
  
Przy trafieniu podstawową Umiejętnością w cel z [Cel Nakazu], zyskuje 1 [Oddech] i nakłada 1 [Zatonięcie] (1 raz na turę)  
- Za każde 3 [Łaska Nakazu] liczba uruchomień tego efektu na turę rośnie o 1 (maks. 2)  
  
Przy 9 [Łaska Nakazu] podstawowe Umiejętności nakładają +1 więcej Mocy Zatonięcia, a ta jednostka zyskuje +1 więcej Mocy Oddechu

#### Pasywka wsparcia: Tak, jak Nakaz nakazuje...

*od ulepszenia 3; posiadane 1× Lenistwo, posiadane 1× Pycha, posiadane 1× Posępność*

Efekt stosuje do Tożsamości pierwszej w kolejności przydziału  
- Najpierw Tożsamości frakcji Wskazującego  
  
Na początku walki, jeżeli inni sojusznicy namierzyli ten sam slot wroga, co skrajnie lewa Umiejętność tej jednostki w Panelu Sterowania, ta Umiejętność zadaje +5% obrażeń za każdego 1 sojusznika namierzającego ten slot, nie licząc tej jednostki  
(maks. 15%; działa, gdy ta jednostka i sojusznicy namierzają główny cel podstawową Umiejętnością ataku)

#### Kwestie

- **Pozyskanie Persony:** You may brood over curiosities regarding the Will of the Prescript, yet inquiry bears no weight in its execution. What is absolute can only be obeyed.
- **Poranne pozdrowienie:** I drink a liter of juice in the morning and warm up before I set out to escort the Proxies. This Prescript has no defined time limit—thus, I remain in perpetual execution of it.
- **Południowe pozdrowienie:** ... The appointed time has lapsed. The Prescript's deadline was until noon. ... It's unfortunate, but you were the fifth person who smiled at me among all the people I encountered yesterday, so I must proceed by severing your left earlobe. Resistance is ill-advised. Such cases, with prevailing regularity, result in new Prescripts that dictate deeper and broader excision of the flesh.
- **Wieczorne pozdrowienie:** "Split the nocturnal lights of the Backstreets thrice before 6 months pass." ... I have yet to determine the exact method of carrying out this Prescript. And so each night, I pace the neon-lit alleys in nocturnal contemplation.
- **Rozmowa #1:** It is said that the Will of the Prescript and the Will of the City are one and the same. Whether this is true or not, the Prescript's intent is not to be fathomed—just as my following the Prescript does not require Faust's understanding. The true value of things lies solely in undertaking and fulfilling the Prescript.
- **Rozmowa #2:** At times, the Prescript feels reminiscent of Faust. Through its Messengers, the Prescript busily wends its way through the City, as Faust once did in pursuit of curiosity. But such moments must now be set aside. Follow where the Prescript leads, and the Will of the City shall reveal itself in due course.
- **Rozmowa #3:** Faust seems blind to the reality that the accumulation and interpretation of knowledge is ultimately futile within the City. Perhaps that nescience explains their attempts to seize my access rights... that failed at every turn. That, too, must be the Will of the Prescript.
- **Rozmowa po Uptie #1:** The index finger points; as does the Prescript that indicates the path we must tread. That is what gives the Index its name. None of this is mere happenstance. Even should individuals unite in defiance of the Prescript, such resistance falls within the Will of the Prescript.
- **Rozmowa po Uptie #2:** To be appointed a Proxy or a Messenger holds no particular appeal for Faust; such things are not for Faust to decide. Cutting these people down, receiving the Prescript, assuming any role within the Index—it is all the same.
- **Bezczynność:** Hmm. Refraction of light through a polygonal mirror... This cannot be an appropriate interpretation of the Prescript to "split the lights."
- **Uptie:** A new Prescript has arrived: "Behead seven dwellers of the Backstreets who resist when a blade touches their throat." The tally aligns—seven of you stand before me. I shall commence.
- **Wysłanie:** The Prescript is received.
- **Wejście na etap:** To where the Prescript points.
- **Podgląd w bitwie:** To converse is not a violation of the Prescript.
- **Rozpoczęcie ataku:** As the Prescript commands—my blade strikes.
- **Pochwianie wroga:** Please hold. You are to be cleaved five more times.
- **Pochwianie:** Nngh...
- **Zabójstwo wroga:** It is done.
- **Śmierć:** Did the Prescript... point toward death...? If not... whose will... could this be...?
- **Test zdany:** It is concluded.
- **Test niezdany:** The Prescript has demanded this failure.
- **Okrzyk zwycięstwa:** Those who have neglected to carry out the Prescript are being taken care of in order. The process is slightly delayed as I perform the following task: "Shear 663 strands of hair and enclose them in an envelope, to be deposited at Ticket Gate 3." There is no cause for concern.
- **Spełnienie dodatkowych warunków:** The Prescript has been carried out. Its clarity made its execution simple and convenient. Though there were many who resisted, their defiance proved meaningless, as you have witnessed.
- **Jęk przegranej:** ... I do not deem this a failure of the Prescript—it is I who have failed, and that, too, is part of the Prescript's design. I am but a speck that will fade from the City, and soon, another Proselyte or Proxy will arrive to take my place. Such must be the direction to which the Prescript points.

### 000 Dom Pajęczyn: Uczeń Serdecznego — Faust

> Piętnasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | 7                                                           |
| HP                        | 92 (+3,19 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–4 / 3–5 / 3–6 / 3–6                                       |
| Poziom obrony             | poziom +2                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×1 (Normal), Obuch ×2 (Fatal) |
| Progi Stagger (HP)        | 50% / 30%                                                   |
| Grzech wyróżniony         | Obżar.                                                      |
| Przynależność             | Ring_Finger_Physical, Ring_Finger, Spider_House             |
| Słowa kluczowe            | Krwawienie, Ładowanie                                       |
| Data aktualizacji         | 20260402                                                    |

#### Umiejętność 1 (×3): Ubój - Żebra

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Iron Maiden]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

#### Umiejętność 2 (×2): Fascia jest głodna.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Cięcie |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Zawiść | Cięcie |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Starcia +1 za każdy 1 rodzaj negatywnych efektów na celu (maks. 2)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 4)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

#### Umiejętność 3 (×1): Tłumione Ciało

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +3% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Iron Maiden]  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +3% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

#### Umiejętność 4 (×0): Ubój - Żebra

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Obżar. | Cięcie |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Obżar. | Cięcie |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 3)  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 2 [Spadek Poziomu Obrony] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 2 [Wzrost Poziomu Obrony] (1 raz na turę)

#### Umiejętność 5 (×0): Czas na Posiłek dla Fascii.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Zawiść | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          3 | Zawiść | Cięcie |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 2:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na celu (maks. 4)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Krwawienie] celu o 2  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zwiększa własny Licznik [Materiał Biologiczny] o 4

#### Umiejętność 6 (×0): Wyzwolenie Tłumionego Ciała

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Żądza  | Cięcie |          3 |         +3 |      4 |           +5 |    1 |
|          4 | Żądza  | Cięcie |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Zadaje +30% obrażeń za każdego 1 nadmiarowego celu ataku ponad wagę ataku tej Umiejętności (w walce skupionej: liczy się części ciała)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na głównym celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +1% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
- Przy 3+/5+ [Materiał Biologiczny] Waga ataku +1/+2  
- Wszystkie Monety tej Umiejętności stają się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Przy Użyciu] Zadaje +30% obrażeń za każdego 1 nadmiarowego celu ataku ponad wagę ataku tej Umiejętności (w walce skupionej: liczy się części ciała)  
[Przy Użyciu] Moc Końcowa +1 za każde 4 [Krwawienie] na głównym celu (maks. 3)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa do 20 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Końcowa +2  
- Zadaje +1% obrażeń za każdy 1 zużytego Licznika [Materiał Biologiczny]  
- Przy 3+/5+ [Materiał Biologiczny] Waga ataku +1/+2  
- Wszystkie Monety tej Umiejętności stają się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada 4 [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada w następnej turze 1 [Spętanie] (1 raz na turę)  
Moneta 2: [Przy Trafieniu] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Nakłada w następnej turze 1 [Spadek Obrażeń] (1 raz na turę)  
Moneta 3: [Przy Trafieniu] Zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)  
Moneta 4: Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
Moneta 4: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

#### Obrona: Przygotowanie Wystawy

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          3 |        +10 |      1 |           +5 |    1 |
|          4 | Żądza   | obrona: blok |          4 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Iron Maiden]  
[Wygrane Starcie] Zwiększa Licznik [Krwawienie] atakującego o 1 (maks. 2 razy na turę)  
[Wygrane Starcie] Zadaje atakującemu obrażenia Kłucia równe jego Mocy [Krwawienie] (maks. 20 obrażeń)  
Moneta 1: [Moneta Niezniszczalna]

*Od ulepszenia 4:* [Blok Zdatny do Starcia]  
Umiejętność wyłącznie dla [Iron Maiden]  
[Wygrane Starcie] Zwiększa Licznik [Krwawienie] atakującego o 2 (maks. 2 razy na turę)  
[Wygrane Starcie] Zadaje atakującemu obrażenia Kłucia równe (Moc [Krwawienie] atakującego x 2) (maks. 30 obrażeń)  
Moneta 1: [Moneta Niezniszczalna]

#### Obrona: Wystawa się rozpoczęła

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Żądza   | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Udany Unik] Nakłada w następnej turze 1 [Spętanie] na atakującego (1 raz na turę)

*Od ulepszenia 4:* Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
[Początek Walki] Zyskuje 1 [Obrona Wsparcia] (1 raz na turę)  
[Udany Unik] Nakłada w następnej turze 1 [Spętanie] na atakującego (1 raz na turę)  
[Udany Unik] Zyskuje w następnej turze 1 [Pośpiech] (1 raz na turę)

#### Obrona: Wandalizmy się nie toleruje.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Żądza  | obrona: kontra |          3 |         +4 |      2 |           +2 |    1 |
|          4 | Żądza  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
Zadaje +5% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 20%)  
[Przy Użyciu] Jeżeli cel ma 6+ [Krwawienie], Moc Monet +1  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]

*Od ulepszenia 4:* [Kontra Starciowa]  
Umiejętność wyłącznie dla [Uwolnienie Jaźni - Stan Przepływu]  
Umiejętność wyłącznie dla [Obrona Wsparcia]  
Zadaje +10% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)  
[Przy Użyciu] Moc Monet +1 za każde 6 [Krwawienie] na celu (maks. 2)  
[Przy Użyciu] Przy 10+ Liczniku [Materiał Biologiczny] zużywa 5 Licznika [Materiał Biologiczny] i stosuje poniższe efekty:  
- Moc Starcia +1  
- Ostatnia Moneta tej Umiejętności staje się [Moneta Niezniszczalna]  
Moneta 1: [Przy Trafieniu] Nakłada +1 Licznika [Krwawienie]  
Moneta 2: [Przy Trafieniu] Nakłada 2 [Krwawienie]

#### Pasywka bojowa: Fascia, Moje Ukochane Dzieło

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładowanie]

#### Pasywka bojowa: Zbroja dla Ochrony i Tłumienia

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Ogłuszona, dochodzi do siebie z Ogłuszenia (nie licząc wymuszonego Ogłuszenia)

#### Pasywka bojowa: Fascia, Moje Ukochane Dzieło

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładowanie]

#### Pasywka bojowa: Zbroja dla Ochrony i Tłumienia

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Ogłuszona, dochodzi do siebie z Ogłuszenia (nie licząc wymuszonego Ogłuszenia)

#### Pasywka bojowa: Natchnienie z Krytyki

*od ulepszenia 2; posiadane 4× Żądza*

Efekty [Melodia Drgającego Ciała] zwiększające Szybkość, Moc Starcia i obrażenia działają 2 razy silniej  
  
Przy trafieniu: jeżeli ta Umiejętność ataku nałożyła negatywny efekt, odzyskuje 4 Poczytalności na koniec ataku (2 razy na turę)

#### Pasywka bojowa: Fascia, Moje Ukochane Dzieło

*od ulepszenia 4*

Przy pierwszym pojawieniu się na polu zyskuje (liczba sojuszników frakcji Serdecznego na polu x 2) Licznika [Materiał Biologiczny] (maks. 10)  
  
Na koniec Umiejętności: jeżeli ta Umiejętność zadała obrażenia HP lub Tarczy, zwiększa własny Licznik [Materiał Biologiczny] o 5  
- Jeżeli cel zginął, zwiększa Licznik dodatkowo o 3  
  
Za każde łączne zużycie 10 własnego Licznika [Materiał Biologiczny] podczas walki zyskuje 1 [Materiał Biologiczny]  
- Jeżeli wskutek tego efektu Moc [Materiał Biologiczny] osiągnie 2 lub więcej, zyskuje [Dzieło: Fascia]  
  
Podstawowe Umiejętności ataku i Kontrę zdolną do Starcia traktuje się jak Umiejętności zyskujące Licznik [Ładowanie]

#### Pasywka bojowa: Zbroja dla Ochrony i Tłumienia

*od ulepszenia 4*

Przy pierwszym pojawieniu się na polu zyskuje [Iron Maiden]  
  
Na koniec tury: jeżeli ta jednostka ma [Dzieło: Fascia], traci [Iron Maiden] i zyskuje [Uwolnienie Jaźni - Stan Przepływu] (1 raz na spotkanie)  
- Jeżeli jest Ogłuszona, dochodzi do siebie z Ogłuszenia (nie licząc wymuszonego Ogłuszenia)

#### Pasywka bojowa: Natchnienie z Krytyki

*od ulepszenia 4; posiadane 4× Żądza*

Efekty [Melodia Drgającego Ciała] zwiększające Szybkość, Moc Starcia i obrażenia działają 2 razy silniej  
  
Przy trafieniu: jeżeli ta Umiejętność ataku nałożyła negatywny efekt, odzyskuje 4 Poczytalności na koniec ataku (2 razy na turę)  
- Jeżeli Poczytalność tej jednostki jest pełna, odzyskując Poczytalność tym efektem zyskuje w następnej turze 1 [Wzrost Obrażeń Cięcia] (1 raz na turę)

#### Pasywka wsparcia: Żelazna Dziewica - Kolce

*od ulepszenia 3; posiadane 1× Żądza, posiadane 2× Zawiść*

Gdy w tej turze sojusznik z wyposażoną Umiejętnością obrony zostanie trafiony, nakłada 4 [Krwawienie] na atakującego (2 razy na turę)  
- Jeżeli atakujący ma już [Krwawienie], zamiast tego zwiększa jego Licznik [Krwawienie] o 2

#### Kwestie

- **Pozyskanie Persony:** Have you woken up, Fascia? Faust has been waiting—there is a new friend Faust wants to introduce to Fascia. How is it? Such a splendid piece of corpus our new friend has, yes?
- **Poranne pozdrowienie:** Fascia is a sleepyhead. Please refrain from visiting Faust in the early hours.
- **Południowe pozdrowienie:** The critique session has been canceled—now there is some time left. How would you propose we spend this leisure in a more creative manner, Fascia? Hmm... Yes. *chuckle* Faust is in agreement.
- **Wieczorne pozdrowienie:** When sunlight fades and luminous intensity attenuates, new ideas, untethered from prior renderings, begin to articulate themselves. It is a time when bright-red organs desaturate into earthen brown, and their three-dimensionality, released from chiaroscuro, returns to a state of unmediated neutrality... Ah, of course...! The assignment was never about amending the work, but light itself!
- **Rozmowa #1:** A pleasure. Would you be willing to spend some time getting to know each other? Surely it won't be too hard to become friends—even for those who aren't geniuses like Faust. It's as simple as sharing the things we love, our hobbies, our dreams... yes, such things should be enough. Ah, but preferably, something that excludes Fixer stories and the Prescripts. There has been an overload of such tales lately.
- **Rozmowa #2:** If it's not too much trouble, could you gift a piece of your brain to Faust? Friends are supposed to exchange gifts, aren't they? Faust wishes to give Fascia a fresh taste of an unfamiliar brain, you see. She's already had a few slices of Faust's own, and carving away more would risk losing Faust... Please, your generosity would be most welcome.
- **Rozmowa #3:** Aesthetics concerns itself entirely with the visible, yet this self-evident familiarity often invites neglect that overlooks the inherent significance of what is seen. It is because of this that Faust forged this panoply. Not merely to provide a veil behind which the bashful Fascia might reside, but also to stage a dual aesthetic: the weighted inertia of the armored body against the beautiful liberation of the repressed flesh upon shedding the encasement. The thrill of the gap that arises when the unseen becomes seen... does it resonate with you?
- **Rozmowa po Uptie #1:** Now then, shall we deepen our friendship one step further? Let us examine the artistry of anatomization together as you critique the assembly that forms my body. A candid, impartial assessment would be most welcome—Faust is eager to identify areas for further refinement.
- **Rozmowa po Uptie #2:** Let the cadence of your heartbeat surge, Fascia. As your blood quickens, so too will hunger. Today is a day that calls for a feast. Please eat up—there is no need to hold yourself back. Grow corpulent with each piece of corpus consumed. Such excess will elevate you into a more beautiful composition.
- **Bezczynność:** ... Fascia needs rest. Perhaps Faust does, too.
- **Uptie:** Focus your ears and listen. Listen to Fascia's heartbeat... this pulsating sound of life!
- **Wysłanie:** This quivering... Are you excited too, Fascia?
- **Wejście na etap:** A critique salon! Exhilarating prospect.
- **Podgląd w bitwie:** Please observe from a distance—it's for viewing only.
- **Rozpoczęcie ataku:** A spark of inspiration.
- **Pochwianie wroga:** These blood vessels are sufficiently thick. Not bad at all.
- **Pochwianie:** Are you afraid, Fascia?
- **Zabójstwo wroga:** Only now have we become friends.
- **Śmierć:** Fa... scia...
- **Test zdany:** Che bello. Exquisite.
- **Test niezdany:** Non è bello. Devoid of beauty.
- **Okrzyk zwycięstwa:** The artwork is only a borderline pass at best; however, the critique salon this time around yielded neither improvement nor insight for further refinement. Fascia is anxious to reach completion... Perhaps it will be more fruitful to return and work on practice pieces among embalmed corpora.
- **Spełnienie dodatkowych warunków:** At long last, Faust has completed the masterpiece that even the Maestro will have no choice but to approve. *chuckle* Oh, Fascia also agrees with Faust.
- **Jęk przegranej:** Faust only wished to be friends with you... Is this where the curtains are drawn upon Faust's art? Ah... Sorry, Fascia... Faust was in too much of a hurry...

### 000 Biuro Świtu Fikser — Faust

> Szesnasta Tożsamość Faust

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | wydarzenie 9109                                             |
| HP                        | 66 (+2,88 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                       |
| Poziom obrony             | poziom +0                                                   |
| Odporności                | Cięcie ×0,5 (Endured), Kłucie ×2 (Fatal), Obuch ×1 (Normal) |
| Progi Stagger (HP)        | 55% / 25%                                                   |
| Grzech wyróżniony         | Pycha                                                       |
| Przynależność             | Dawn                                                        |
| Słowa kluczowe            | Podpalenie, Wstrząs                                         |
| Data aktualizacji         | 20260709                                                    |

#### Umiejętność 1 (×3): Błysk Świtu

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pycha  | Cięcie |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Pycha  | Cięcie |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 2)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]

*Od ulepszenia 2:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Podpalenie] i [Wstrząs] celu) (maks. 2)  
[Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 2)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Podpalenie]  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Podpalenie] i [Wstrząs] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 4 [Trumna Ognistych Motyli]  
[Przy Użyciu] Moc Starcia +1 za każde 10 [Trumna Ognistych Motyli] (maks. 3)  
[Przy Użyciu] Przy 20+ [Trumna Ognistych Motyli] używa ostatniej monety ponownie  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Podpalenie] i zwiększa Licznik [Podpalenie] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]

#### Umiejętność 2 (×2): Cięcie Motyla

| Ulepszenie | Grzech   | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | -------- | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lenistwo | Cięcie |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Lenistwo | Cięcie |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik [Wstrząs] celu o 1 (1 raz na Umiejętność)

*Od ulepszenia 2:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Podpalenie] i [Wstrząs] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 3 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Przy 10+ [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Zwiększa Licznik [Podpalenie] o 1  
- Zwiększa Licznik [Wstrząs] o 1  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik [Wstrząs] celu o 1 (1 raz na Umiejętność)

*Od ulepszenia 4:* [Przy Użyciu] Moc Końcowa +1 za każde 4 (suma [Podpalenie] i [Wstrząs] celu) (maks. 3)  
[Przy Użyciu] Zyskuje 6 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 3)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Zwiększa Licznik [Podpalenie] o 1 (maks. 2)  
- Zwiększa Licznik [Wstrząs] o 1 (maks. 2)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Podpalenie]  
Moneta 2: [Ponowne Użycie - Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik [Wstrząs] celu o 1 (1 raz na Umiejętność)

#### Umiejętność 3 (×1): Wystrzał

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +4 |    1 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* [Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Wystrzał - Południe” (1 raz na turę)  
[Przy Użyciu] Jeżeli cel ma 6+ (suma [Podpalenie] i [Wstrząs]), Moc Monet +1  
[Przy Użyciu] Zyskuje 5 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 2)  
- Zwiększa Licznik [Podpalenie] celu o 1 (maks. 2)  
- Zwiększa Licznik [Wstrząs] celu o 1 (maks. 2)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Nakłada 2 [Wstrząs]  
Moneta 2: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar]  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik [Wstrząs] celu o 1 (2 razy na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Podpalenie]

*Od ulepszenia 4:* [Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Wystrzał - Południe” (1 raz na turę)  
[Przy Użyciu] Moc Monet +1 za każde 6 (suma [Podpalenie] i [Wstrząs] celu) (maks. 2)  
[Przy Użyciu] Zyskuje 8 [Trumna Ognistych Motyli]  
[Przy Użyciu] Za każde 10 [Trumna Ognistych Motyli] zyskuje następujące efekty:  
- Moc Starcia +1 (maks. 3)  
- Zwiększa Licznik [Podpalenie] celu o 1 (maks. 3)  
- Zwiększa Licznik [Wstrząs] celu o 1 (maks. 3)  
- Używa ostatniej monety ponownie (maks. 2 razy na Umiejętność)  
Moneta 1: [Przy Trafieniu] Nakłada 3 [Wstrząs]  
Moneta 2: [Przy Trafieniu] Wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar]  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik [Wstrząs] celu o 1 (3 razy na Umiejętność)  
Moneta 3: [Ponowne Użycie - Przy Trafieniu] Nakłada 1 [Podpalenie]

#### Umiejętność 4 (×0): Łączenie

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          2 | Obżar. | Cięcie |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Obżar. | Cięcie |          4 |         +3 |      2 |           +1 |    1 |

*Od ulepszenia 2:* Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Wstrząs] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Podpalenie] o 1 (2 razy na turę)

*Od ulepszenia 3:* [Przy Użyciu] Zadaje +1% obrażeń za każdy 1 [Trumna Ognistych Motyli] (maks. 30%)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Wstrząs] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Podpalenie] o 1 (2 razy na turę)

*Od ulepszenia 4:* [Przy Użyciu] Zyskuje następujące efekty zależnie od stosu [Trumna Ognistych Motyli]:  
- Zadaje +2% obrażeń za każdy 1 stos (maks. 60%)  
- Moc Końcowa +1 za każde 10 stosów (maks. 3)  
Moneta 1: [Przy Trafieniu] Zwiększa Licznik [Wstrząs] o 1 (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Zwiększa Licznik [Podpalenie] o 1 (2 razy na turę)

#### Umiejętność 5 (×0): Wystrzał - Południe

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | Cięcie |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | Cięcie |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Podpalenie] lub 1 [Wstrząs]  
- Jeżeli cel nie ma [Wstrząs - Żar], wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Jeżeli główny cel ma 6+ (suma [Podpalenie] i [Wstrząs]), Moc Monet +1 i Moc Starcia +2  
- Zwiększa Licznik [Podpalenie] wszystkich celów o 2  
- Zwiększa Licznik [Wstrząs] wszystkich celów o 2  
[Koniec Ataku]  
- Nakłada w następnej turze 1 [Spadek Mocy] na wszystkich trafionych celów (1 raz na turę)  
- Zyskuje 1 [Wyczucie Walki]  
- Zyskuje 1 [Przegrzana Trumna]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik Wstrząsu celu o 1 (2 razy na Umiejętność)

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Zadaje +(suma Mocy [Podpalenie] tej jednostki i celu)% obrażeń (maks. 20%; liczone osobno dla każdego celu)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Podpalenie] lub 1 [Wstrząs]  
- Jeżeli cel nie ma [Wstrząs - Żar], wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Moc Monet +1 i Moc Starcia +2 za każde 6 (suma [Podpalenie] i [Wstrząs] głównego celu) (maks. odpowiednio 2 i 4)  
- Zwiększa Licznik [Podpalenie] wszystkich celów o 3  
- Zwiększa Licznik [Wstrząs] wszystkich celów o 3  
[Koniec Ataku]  
- Nakłada w następnej turze 1 [Spadek Mocy] na wszystkich trafionych celów (1 raz na turę)  
- Zyskuje 1 [Wyczucie Walki]  
- Zyskuje 1 [Przegrzana Trumna]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: Jeżeli ta jednostka ma [Wyczucie Walki], zadaje +(Moc [Podpalenie] celu / 2)% obrażeń (maks. 20%)  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik Wstrząsu celu o 1 (3 razy na Umiejętność)

#### Obrona: Napiętnowanie

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gniew  | obrona: kontra |          3 |         +4 |      2 |           +1 |    1 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [Kontra Starciowa]  
[Przy Użyciu] Przy 5+ [Podpalenie] Moc Monet +1  
[Przy Użyciu] Traci 5 [Podpalenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Podpalenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs] (2 razy na turę)

*Od ulepszenia 3:* [Kontra Starciowa]  
[Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Rozczłonkowanie w Południe” (1 raz na turę)  
- Jeżeli ta jednostka ma [Przegrzana Trumna], ten efekt nie uruchamia się  
[Przy Użyciu] Przy 5+ [Podpalenie] Moc Monet +1  
[Przy Użyciu] Traci 5 [Podpalenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Podpalenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs] (2 razy na turę)

*Od ulepszenia 4:* [Kontra Starciowa]  
[Początek Walki] Zyskuje 6 [Trumna Ognistych Motyli] (1 raz na spotkanie)  
[Przed Użyciem] Przy 30 [Trumna Ognistych Motyli] zamiast tego uruchamia „Rozczłonkowanie w Południe” (1 raz na turę)  
- Jeżeli ta jednostka ma [Przegrzana Trumna], ten efekt nie uruchamia się  
[Przy Użyciu] Moc Monet +1 za każde 5 [Podpalenie] (maks. 2)  
[Przy Użyciu] Traci 5 [Podpalenie] (1 raz na turę)  
[Wygrane Starcie] Traci 3 [Podpalenie] (1 raz na turę)  
Moneta 1: [Przy Trafieniu] Nakłada 1 [Podpalenie] (2 razy na turę)  
Moneta 2: [Przy Trafieniu] Nakłada 1 [Wstrząs] (2 razy na turę)

#### Obrona: Rozczłonkowanie w Południe

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gniew  | obrona: kontra |          3 |         +4 |      3 |           +5 |    3 |
|          4 | Gniew  | obrona: kontra |          5 |         +4 |      3 |           +5 |    3 |

*Od ulepszenia 3:* [Ostrzał Bez Celowania]  
Zadaje +(brakujące % HP tej jednostki / 2)% obrażeń (maks. 25%)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Podpalenie] lub 1 [Wstrząs]  
- Jeżeli cel nie ma [Wstrząs - Żar], wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Jeżeli główny cel ma 6+ (suma [Podpalenie] i [Wstrząs]), Moc Monet +1 i Moc Starcia +2  
- Zwiększa Licznik [Podpalenie] wszystkich celów o 2  
- Zwiększa Licznik [Wstrząs] wszystkich celów o 2  
[Koniec Ataku]  
- Zużywa do 30 [Podpalenie] i odzyskuje HP równe (5 + zużyte [Podpalenie])% Maks. HP (maks. 35%)  
- Zużywa całe [Trumna Ognistych Motyli]  
- Zyskuje 3 [Wyczucie Walki]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik Wstrząsu celu o 1 (2 razy na Umiejętność)

*Od ulepszenia 4:* [Ostrzał Bez Celowania]  
Zadaje +(brakujące % HP tej jednostki)% obrażeń (maks. 50%)  
Zadaje +(Moc [Podpalenie] celu)% obrażeń (maks. 20%; liczone osobno dla każdego celu)  
Przy każdym trafieniu tej Umiejętności stosuje na celu następujące efekty:  
- Nakłada 1 [Podpalenie] lub 1 [Wstrząs]  
- Jeżeli cel nie ma [Wstrząs - Żar], wywołuje [Konwersja Amplitudy] do [Wstrząs - Żar] (1 raz na cel)  
[Przy Użyciu]  
- Moc Starcia +3  
- Moc Monet +1 i Moc Starcia +2 za każde 6 (suma [Podpalenie] i [Wstrząs] głównego celu) (maks. odpowiednio 2 i 4)  
- Zwiększa Licznik [Podpalenie] wszystkich celów o 3  
- Zwiększa Licznik [Wstrząs] wszystkich celów o 3  
[Koniec Ataku]  
- Zużywa do 30 [Podpalenie] i odzyskuje HP równe (20 + zużyte [Podpalenie])% Maks. HP (maks. 50%)  
- Zużywa całe [Trumna Ognistych Motyli]  
- Zyskuje 3 [Wyczucie Walki]  
Moneta 1: [Moneta Niezniszczalna]  
Moneta 2: [Moneta Niezniszczalna]  
Moneta 3: [Moneta Niezniszczalna]  
Moneta 3: Używa tej monety ponownie (maks. 2 razy)  
Moneta 3: Jeżeli ta jednostka ma [Wyczucie Walki], zadaje +(Moc [Podpalenie] celu)% obrażeń (maks. 20%)  
Moneta 3: [Przy Trafieniu] [Wybuch Wstrząsu]. Zmniejsza Licznik Wstrząsu celu o 1 (3 razy na Umiejętność)

#### Pasywka bojowa: Płaszcz Termiczny

*od ulepszenia 1*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Ogłuszona ani spaść poniżej 1 HP od obrażeń [Podpalenie]  
Otrzymuje -50% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)

#### Pasywka bojowa: Seonbae

*od ulepszenia 1*

Jeżeli na polu jest Fikser Biura Świtu Sinclair, uruchamia następujące efekty:  
- Fikser Biura Świtu Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Świtu Faust jest pokonana, [Samo Południe] Fiksera Biura Świtu Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Płaszcz Termiczny

*od ulepszenia 2*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Ogłuszona ani spaść poniżej 1 HP od obrażeń [Podpalenie]  
Otrzymuje -50% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)

#### Pasywka bojowa: Seonbae

*od ulepszenia 2*

Jeżeli na polu jest Fikser Biura Świtu Sinclair, uruchamia następujące efekty:  
- Fikser Biura Świtu Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Świtu Faust jest pokonana, [Samo Południe] Fiksera Biura Świtu Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Pracownia Stigmy]

*od ulepszenia 2; posiadane 3× Gniew*

Jeżeli inne Tożsamości Biura Świtu spełnią poniższe warunki, Fikserka Biura Świtu Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)  
- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Ogłuszony, używa „Łączenia” na tym wrogu  
(Nie uruchamia się, jeżeli wróg był już Ogłuszony przed atakiem tej Umiejętności)  
- Na koniec ataku Umiejętności „Ostrze Rozcinające Świt” i „Biały Świt” Szefa Biura Świtu Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Świtu Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Ogłuszeni)  
  
Jeżeli na polu jest Fikser Biura Świtu Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Świtu Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Podpalenie] namierzonego wroga (maks. 10, maks. 20 na turę)  
- Liczy się jako uruchomienie [Podpalenie]

#### Pasywka bojowa: Płaszcz Termiczny

*od ulepszenia 3*

Przy pierwszym pojawieniu się na polu zyskuje 0 [Trumna Ognistych Motyli]  
  
Nie może zostać Ogłuszona ani spaść poniżej 1 HP od obrażeń [Podpalenie]  
Otrzymuje -50% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)  
- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Podpalenie] (zaokrąglone w dół)

#### Pasywka bojowa: Seonbae

*od ulepszenia 3*

Jeżeli na polu jest Fikser Biura Świtu Sinclair, uruchamia następujące efekty:  
- Fikser Biura Świtu Sinclair zyskuje [Samo Południe]  
- Na początku tury: jeżeli Fikserka Biura Świtu Faust jest pokonana, [Samo Południe] Fiksera Biura Świtu Sinclaira zmienia się w [Samotne Południe]

#### Pasywka bojowa: Feuerfalter [Pracownia Stigmy]

*od ulepszenia 3; posiadane 3× Gniew*

Na początku walki, gdy ta jednostka ma [Wyczucie Walki], zyskuje (stos x 3) [Trumna Ognistych Motyli]  
  
Jeżeli inne Tożsamości Biura Świtu spełnią poniższe warunki, Fikserka Biura Świtu Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)  
- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Ogłuszony, używa „Łączenia” na tym wrogu  
(Nie uruchamia się, jeżeli wróg był już Ogłuszony przed atakiem tej Umiejętności)  
- Na koniec ataku Umiejętności „Ostrze Rozcinające Świt” i „Biały Świt” Szefa Biura Świtu Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Świtu Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Ogłuszeni)  
  
Jeżeli na polu jest Fikser Biura Świtu Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Świtu Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Podpalenie] namierzonego wroga (maks. 10, maks. 20 na turę)  
- Liczy się jako uruchomienie [Podpalenie]

#### Pasywka wsparcia: Samotny Fixer

*od ulepszenia 3; posiadane 3× Gniew, posiadane 3× Żądza*

Na początku walki, jeżeli na polu jest tylko 1 Tożsamość — łącznie z rezerwą —  
ta Tożsamość zyskuje 3 [Wzrost Poziomu Ataku] i 3 [Wzrost Poziomu Obrony]

#### Kwestie

- **Pozyskanie Persony:** Black needles. Symbols of an irregular, atypical pattern. Faust has surmised correctly. The architect of this incident... appears to have been that individual.
- **Poranne pozdrowienie:** Warm tea in the early morning is, from a medical perspective, recommended for the regulation of circadian rhythm and the stimulation of gastrointestinal tract reflexes.... *cough* However, may I recommend broadening your options to other forms of beverages, Herr Gregor? ... If you are opposed to the idea, then please consider giving the room some much-needed ventilation, at the very least.
- **Południowe pozdrowienie:** A surprise explosion of such nature in the very center of downtown at high noon... This incident hardly seems to reflect the ordinary reality of urban violence. Balloons, swollen far past their elastic tension would allow, popped synchronically and without warning—except, they were actually people swelling up and scattering thousands of needles in every direction. If the phenomenon is to be put into words... perhaps that would be the closest approximation.
- **Wieczorne pozdrowienie:** You haven't clocked out yet, Herr Gregor? Not yet... You staying to clear some backlog, too? No. Though Faust has concluded all assigned tasks, she will not be calling it a day just yet—please feel free to share any remaining workload with Faust. Thanks, really... But what's got you sticking around this late when you don't have to? There is something... I would personally like to investigate. Lemme guess... Brainstem Focus Resonator, is it? You're trying to trace where it came from. ... Correct.
- **Rozmowa #1:** It strains the realm of believability... But this observation leads one to conjecture that "magic"—or what could crudely be described as such, at least—does exist... No, Faust would rather dignify the hypothesis that it involves something of Outskirts origin that has not yet been cataloged by Faust... for lack of a better explanation. Perhaps this matter calls Faust to confer with the other Fausts.
- **Rozmowa #2:** While it is undeniably problematic that embedded needles can dissolve the structural body of buildings... More hazardous would be the chain reaction they cause: civilians and passersby explode simply by being struck by those needles.
- **Rozmowa #3:** Entrusting this sort of rote drudgery to Faust is no less than a tremendous waste of her operational capacity. Sinclair, you certainly possess a remarkable ability in brewing ssanghwa-cha, but I trust that you did not register as a Fixer to be this Office's resident Grade 5 Tea-brewer. Please take over this task instead. You sure you're not just shirking your duties and offloading your work on him? ... Please stop with the absurd jokes, Herr Gregor. It does not contribute in any shape or form to Sinclair's progress as a Fixer.
- **Rozmowa po Uptie #1:** Yesterday's Promise... Faust knows that you are the mastermind behind not only the Thousand Needles, but also the series of incidents that have occurred throughout the City of late. All that's left is to gather a threadable clue on the rumored "contract" of which you are the point of origin...
- **Rozmowa po Uptie #2:** If Faust is to arrive at the truth she seeks... Settling this Office's monthly rent should be the priority. With our Office located in a Nest, the rent payable is astronomical... But Herr Gregor said that resolving this contract on the "Library" will keep us afloat for at least 3 months. Let us deal with these Librarians first and slowly pace the investigation into the true nature of the demon.
- **Bezczynność:** There is sufficient time to spare. I will finalize our expense calculations in the meantime. Sinclair? Milk tea for me, please.
- **Uptie:** Let us cut the conversation short, shall we? Herr Gregor, Sinclair... Let us proceed at once.
- **Wysłanie:** Has this request been assigned exclusively to our Office?
- **Wejście na etap:** Faust shall launch a preemptive strike before the opponents begin their offensive.
- **Podgląd w bitwie:** This place offers many hazards. There is no need to overdo it—please stay behind and focus on providing support.
- **Rozpoczęcie ataku:** Ejecting blades.
- **Pochwianie wroga:** Not a bad attempt.
- **Pochwianie:** Hngh...
- **Zabójstwo wroga:** Suffice it to say that you could not capitalize on your skills.
- **Śmierć:** The fault lies... in Faust's—no, my ineptitude...
- **Test zdany:** At times, it feels as though Faust is the only working member who sustains this Office.
- **Test niezdany:** Every responsibility has been mine thus far. I would like to entrust this one to you.
- **Okrzyk zwycięstwa:** This should have been a trivial enough request... for an Office of our level to handle. *sigh* In any case, we did manage to accomplish at least some part of the objective. Limited satisfaction would be permissible.
- **Spełnienie dodatkowych warunków:** This ended smoothly, without overstrenuous complications initially anticipated... An outcome that may be attributed to your competence that Faust had possibly underestimated. Let us utilize this opportunity and retrieve the Book of Zwei Association per the request.
- **Jęk przegranej:** The house party... will have to be canceled, Herr Gregor. Sinclair... I wonder if he has made his escape unharmed...
