# Grzesznik #02: Faust — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Faust** (파우스트) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Heishou Pack - Mao Branch Adept — Faust — 흑수 - 묘 필두
- ID Tożsamości: `10212` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 76 · szybkość: 3–6 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Rupture

1. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 순보[瞬步]
   źródło: Skills_personality-02.json :: dataList[id=1021201].levelList[level=1].name ; dataList[id=1021201].levelList[level=2].name ; dataList[id=1021201].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Blinkstep [瞬步]
   PL: Błyskawiczny krok
2. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 흑수 묘 오의 - 운해현현[雲解顯現]
   źródło: Skills_personality-02.json :: dataList[id=1021205].levelList[level=3].name ; dataList[id=1021205].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 100 znaków
   EN: Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation [雲解顯現]
   PL: Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur
3. [Obrona (ulepszenia 1,4) — nazwa] 초속호위[超速護衛]
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=1].name ; dataList[id=1021206].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: blok · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Swiftfeet Protection [超速護衛]
   PL: Błyskawiczna osłona
4. [Pasywka bojowa (od ulepszenia 1) — nazwa] 천구성[天究星]
   źródło: Passives.json :: dataList[id=1021203].name
   limit: do 40 znaków
   EN: Tianjiu Star [天究星]
   PL: Gwiazda Dociekań Niebios
5. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Glut.) — nazwa] 쾌도[快刀]
   źródło: Passives.json :: dataList[id=1021221].name
   limit: do 40 znaków
   EN: Blinkblade [快刀]
   PL: Błyskawiczne ostrze
