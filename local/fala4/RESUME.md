# FALA 4 — RESUME (2026-11-25, sesja live: parts_18-20 DONE)

## Stan
- HEAD: `e89330ed` (parts_23 struct-fix; wcześniej parts_23 `590bad5f`, parts_22 `2073719e`, parts_21 `56df3a0d`, parts_20 `ecb85f79`, P84-REDO `7a8632c`).
- parts_1..23 DONE (96/96 każdy; set-equality + parity łamów EN↔PL + tokeny %…/%, {n}, <color>). c21 = 2039–2134 (walpu5/6/8 + AbEvents: Ptak Karzący, Królowa Pszczół, Śpiewająca Maszyna, Klifot/Licznik Klifot, Wieczny Odpoczynek, Jednostka Izolacyjna, Pierwsza Brama, dowódca szkolenia). c22 = 2135–2230 (rytuy Inkwizytorów: Zgnilizny/Konfrontacji/Pokuty/Końcowy; Pamiątka Gnijącego Trupa; rozżarzona droga; czara łez; kolce; Poszukiwanie Drona; ampułka; Szturchanie Jaja; gablota; PickingRowAndColumn 1:1; postacie w oknie + gibberish „Icriedwithoutachoice”; korzenie/wątpliwości; jabłko Yuri/Złota Gałąź; gliniana lalka; gwiazdy/kołysanka; wstążki; wilk). c23 = 2231–2328 (Kromer/ostry przyrząd/ciało Kromer; pioruny–król zaułka; Stonoga Wstrząsu; Lis Włóczykij/parasole; drewniany ludzik/talizmany; Fairy Gentleman 1:1/Wróżka/kieliszek; Dongrang/Yi Sang/łodyga i liść; ropucha; kukła/kondensator; rzeźba/fałszywy bodhisattwa; kura/Tango Kurzej Namiętności; ResultLog a1c5p3/a1c6p2: Persona 1:1, PŻ, Poczytalność, sojusznicy, „na czas spotkania”/„na pozostałą część Spotkania”).
- PAUZA (user przerwał 3. raz): tl_input_24 odczytane 2329–2373 (ResultLog a1c6p2/a1c6p3/a1c7p3/a1c971/a1c9p1/pilgrimage; luka 2374); 2375–2425 NIEPRZECZYTANE; parts_24 NIE zbudowany. Canon c24 cz.: Distorted Hoenheim passive names EN 1:1 (Adaptation/Maladaptation, Defense Mechanism, Confirmation Bias), Rose Hunter=Łowca Róż, „Every Catherine's both hands” (Catherine 1:1, „obie dłonie”).
- REDIRECT (user): najpierw ODZYWKI IDs = PersonVoice (PersonalityVoiceDlg/Voice_*; scope seq od 7144; pole .desc = etykieta, .dlg = kwestia; labels dedup — 20+ pól/identitę). Pierwsza partia = identities wydane do Canto V. Buduję `pv_batch*.py` → `pv_batch*.json` (labels+identities) + `pv_batch*.md` (czytanka). Skan: `pv_extract.py <stem>|--range A B` → `pv_src/<stem>_all.txt`; lista person: `pv_identities.txt`.
- PV BATCH 1 DONE (commit): 12 bazowych „Grzesznik LCB” (Voice_*_LCB_10101..11201), 254 linie, EN 1:1 vs scope. CANON etykiet: Pozyskanie Persony / Poranne+Południowe+Wieczorne pozdrowienie / Rozmowa #1-3 / Rozmowa po Uptie #1-2 / Bezczynność / Wysłanie / Wejście na etap / Podgląd w bitwie / Rozpoczęcie ataku / **Pochwianie (Stagger)** / Pochwianie wroga / Zabójstwo wroga / Śmierć sojusznika / **Test zdany/niezdany (Check)** / Okrzyk zwycięstwa / Spełnienie dodatkowych warunków / Jęk przegranej / Śmierć (battle_dead) / Uptie 1:1 (Uptying). Adresy Dana: Zarządco (Faust/Meursault/Ishmael/Sinclair/Heathcliff), zegarze (Ryōshū), Dostojny Zarządco (Don Quixote), Zarządco kolego (Gregor), Dante (Hong Lu/Rodion). Uwagi: bazowe persony NIE MAJĄ linii battle_dead/gacksung; Yi Sang/DQ bez choice_fail dlg; Ryōshū/Outis bez choice_success; Meursault bez obu. Ryōshū: pun get „Shūre miło cię poznać”; defeat „PO.FAKCIE. …” (KR sylaby z kropkami).
- PV NEXT: batch 2 = persony premier bannerów (000/00, kody: SwordGroup=Blade Lineage, Seven6=Seven Assoc. S6, LEGO=Lobotomy E.G.O, Molar=Molar Office, Wcorp=W Corp., Kcorp/Rcorp/Dieci/Rings/Funeral/LCE/LiuAssoc/NEGO/Blackwater/KumoIndex… — nazwy EN potwierdzić przy tłumaczeniu) → fale Canto I–V (cutoff ~10108/10209/10309/… per sinner; doprecyzować wg wiedzy o premierach). Canto V ≈ identyty do ~połowy numerów xx0x/xx1x — ustalić przy batchu.
- PRIORYTET-1: nazwy przeciwników/skilli (1568 liści, 32 ledgery Enemies*/Skills_Enemy*) + piosenka BgmLyrics_Pv (22 seq) — ZAPISANE, testy 76/76. Skrypt: `local/pipeline/fala4_names_apply.py`.
- P84-REDO: redo decyzji P84 „Nazwy 1:1 (EN)" wg zasady usera — 310 liści w 36 plikach (Refraction/mirror enemies + „It Shall …" + „… Gossypium" + Master-portret + passives „Additionally"), testy 76/76. Skrypt: `local/pipeline/fala4_p84_apply.py` (mapa 197 EN→PL = single source of truth). Lekcja 31 w LESSONS.md = zasada universalna.

## ZASADA NAZW (universalna, user 2026-11-25 — lekcja 31)
KR = fonetyczny zapis nazwy obcej → Latin 1:1 (Kromer, Baba Yaga, Clover, Boss, Hongyu).
KR = konkretny wyraz → PL (불한당=Chuligan, 굴절된=Załamany, 목화=Bawełna, 인어=Syrena).
Kanon rodzin z `local/krmap.json` + przetłumaczonych plików. Szczegóły: SŁOWNIK bloki PRIORYTET-1 + P84-REDO.

## WZNOWIENIE tłumaczenia sekwencyjnego (fala 4, WSTRZYMANA — user: najpierw odzywki IDs)
- NASTĘPNY: domknąć odczyt tl_input_24 (2375–2425) → parts_24 (96/96) → standardowy cykl (typo-pass, commit bezzwłoczny).
- AbEvents gate: policzyć od nowa pythonem (scope fams: AbEvents=3122; liczba done z parts_21–23).
- Canon c18–20: Cathy 1:1; „Heathcliff, The Heartbroken” PL=Walce; Łowca Róż; konfesjonał; Zegarowa Łepko; Gałąź You/Wu/Mao („Heishou Gałęzi X” w prozie, „Wataha Heishou - Gałąź X” w nazwach); Xichun 1:1; Ostatni Rycerz; Rocinante; Inkwizytor(-ka); Ordeal=Próba; Noon=Południe Violet; Enkefalina; Sea Terror 1:1; Kościół Głębin; Ægir 1:1; Poborca T Corp.; Fixer 1:1; ssanghwa-cha 1:1; Noc w Zaułkach; Ahn 1:1; Zespół Szkoleniowy/Bezpieczeństwa; Hod/Sephirah 1:1.
- Procedura: czytaj → parts_N.json (96/96) → assert set-equality vs tl_input_N → typo-pass → commit+push bezzwłocznie → fala4_apply --fams <Fam> --dry-run → apply → testy → commit.
- Fam miedzy chunkami weryfikować nagłówkiem fam#plik.

## OPEN (do decyzji/zadania usera)
- ODZYWKI IDs (PersonVoice, user 2026-11-25): pierwsza partia = identities wydane do Canto V. Format: `pv_batchN.py` → RAW {file_stem: {pole: PL}} → `pv_batchN.json` + `pv_batchN.md`; labels (Identity Acquisition…Defeat Wail) są w scope dedup — tłumaczone raz. Cutoff: patrz commit log pv_batch*.
- ~5900 pozostałych stubów .name (kategorie spoza P84: base-1:1 innych partii — Dulcinea, Candle, Bloodbag, mermaid-base, Fanghunt base itd. + descs Core/Enemy Unit/Enemy Boss) — redo wg zasady przy kolejnych przebiegach.
- Harmonizacja E.G.O ID ↔ wrogów (Rozkwitłe E.G.O::Spicebush/Kamelia; Nadzorca Farmy).
- Ujednolicenia z SŁOWNIKU P84-REDO ('Marząca'→'Śniąca Elektryczna Owca'; 'Biuro Fanghunt'→'Biuro Łowców Kłów'; 'Sakiewka'→'Worek Krwi'; base 'Dulcinea'→'Dulcynea').
- Fala 4: pozostałe famy — AbnoGuides 308/231 (c15–17), EGOvoice 375/367, Announcer 1979/1978, PersonVoice 4742/4683, BgmLyrics 506/484 (Pv done), StoryTheater 134/134, RPGSystem 6880/6742, UI 65/0.

## Flagi
- (stare) FL1–FL5, canon-check „Prescript"→„Z-zlecenie", „barry-kate" transkreacja seq 1400.
- LEN: lim = ceil10(max(40, longest(KR,EN)*1.25+5)) dla .name; formy >lim wymagają skrótów (konwencje: Tingtangczyk, adjektyw-first „Ze Wspomnień", „Ożywiony Strażnik K Corp." bez „Punktu Kontrolnego").
- Ledger `pl` = literal `\n`; scope.json kr/en = realne `\n`; set_leaf wymaga logical name Z `.json`.
- Restart sandboxa czyści gitignored `local/` — skrypty/parts commitować bezzwłocznie po apply (parts i skrypty pipeline są w local/ — po apply natychmiast commit tlumaczenie/; local/ odtwarzalny z historii sesji).
