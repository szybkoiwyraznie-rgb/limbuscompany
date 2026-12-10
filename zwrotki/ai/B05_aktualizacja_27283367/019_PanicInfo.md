# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `PanicInfo` · elementów: 3

1. [AI · lowMoraleDescription] - 피격 시 공격자에게 엉킴 1 부여 (스킬당 3회)\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠르면, 합 위력 +1
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].lowMoraleDescription
   limit: do 200 znaków
   EN: - When hit, inflict 1 Tangling on the attacker (3 times per Skill)\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +1
   PL: - Przy trafieniu nakłada na atakującego 1 Splątania (3 razy na Umiejętność)\n- Przy użyciu Umiejętności, jeżeli głównym celem jest jednostka przydzielona najwcześniej, Moc Starcia +1


2. [AI · panicDescription] - 모든 공격의 대상을 편성 순서가 가장 빠른 인격으로 지정\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠른 인격이면, 합 위력 +3\n- 전투 시작 시 스킬의 모든 코인이 [파괴 불가 코인]으로 변경됨\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 6회)
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].panicDescription
   limit: do 370 znaków
   EN: - All Attacks target the Identity with the earliest Deployment Order\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +3\n- Combat Start: Convert all Skill Coins into [Unbreakable Coin]s\n- When hit, inflict 1 Tangling on the attacker (6 times per Skill)
   PL: - Wszystkie Ataki celują w Tożsamość przydzieloną najwcześniej\n- Przy użyciu Umiejętności, jeżeli głównym celem jest Tożsamość przydzielona najwcześniej, Moc Starcia +3\n- Na początku walki wszystkie Monety Umiejętności stają się [Niezniszczalnymi Monetami]\n- Przy trafieniu nakłada na atakującego 1 Splątania (6 razy na Umiejętność)


3. [AI · panicName] 자식 잃은 것
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].panicName
   limit: do 40 znaków
   EN: Bereaved of Child
   PL: Pogrążone w Żałobie po Dziecku
