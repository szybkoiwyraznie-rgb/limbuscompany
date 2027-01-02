# Grzesznik #03: Don Quixote — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Don Quixote** (돈키호테) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Haute Couture:: Le Noir Brand Manager — Don Quixote — 오트쿠튀르:: 르누아르 브랜드 매니저
- ID Tożsamości: `10315` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 88 · szybkość: 3–6 / 3–7 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Charge, Tremor

1. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Envy, posiadane 2× Sloth) — opis] 전투 시작 시 전장에 있는 아군 [PersonalityCharge] 1명당, 이번 턴에 모든 아군 [PersonalityCharge]이 받는 피해량 -2% (최소 -10%)
   źródło: Passives.json :: dataList[id=1031521].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge ID
   EN: All allied [PersonalityCharge]s take -2% damage this turn for every allied [PersonalityCharge] on the field at Combat Start (max -10%)
   PL: Na początku walki za każdą sojuszniczą [PersonalityCharge] na polu walki każda sojusznicza [PersonalityCharge] otrzymuje w tej turze obrażenia mniejsze o 2% (min. -10%)
2. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Envy, posiadane 2× Sloth) — podsumowanie] 아군 [PersonalityCharge]이 받는 피해량 감소
   źródło: Passives.json :: dataList[id=1031521].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge ID
   EN: Allied [PersonalityCharge]s take less damage
   PL: Każda sojusznicza [PersonalityCharge] otrzymuje mniejsze obrażenia
