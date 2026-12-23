# Grzesznik #12: Gregor — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Gregor** (그레고르) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Haute Couture:: Le Rouge B2F Skein Nest — Gregor — 오트쿠튀르:: 르루주 B2F 타래둥지
- ID Tożsamości: `11217` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 80 · szybkość: 2–6 / 3–6 / 3–7 / 3–7
- odporności: Slash ×2 (Fatal), Penetrate ×0,5 (Endured), Hit ×1 (Normal) · słowa kluczowe: Bleed, Charge

1. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[SupportAlly]\n아군을 지정했으면, 이 스킬로 [CantDuel]\n\n[StartBattle] [RougeGregAutoHeal] 2 얻음 (턴당 1회)\n<style="highlight">[StartBattle] 자신을 포함한 색욕 스킬을 장착한 모든 아군 인격에게 [Charge] 횟수 2 부여 (턴당 1회)</style>\n[StartBattle] 자신의 [ChargeRougeAlly] 횟수 4 증가 (턴당 2회)\n[StartBattle] 아군을 지정했으면, 대상 아군에게 ‘매듭 짓기’ 사용 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121704].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [SupportAlly], [CantDuel], [StartBattle], [RougeGregAutoHeal], [Charge], [ChargeRougeAlly]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportAlly] = 양극성 / Duality; [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregAutoHeal] = 스티치 / Stitched; [Charge] = 충전 / Charge; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CanDuelGuard]\n[SupportAlly]\nIf this Skill targeted an ally, this Skill becomes [CantDuel]\n\n[StartBattle] Gain 2 [RougeGregAutoHeal] (once per turn) \n<style="highlight">[StartBattle] Apply +2 [Charge] Count on all allied Identities that have equipped Lust Skills (including this unit; once per turn)</style>\n[StartBattle] Gain +4 [ChargeRougeAlly] Count (2 times per turn)\n[StartBattle] If this Skill targeted an ally, use the "Tying Up Loose Ends" Skill on the targeted ally (once per turn)
   PL: [CanDuelGuard]\n[SupportAlly]\nPo wskazaniu sojusznika tą umiejętnością: [CantDuel]\n\n[StartBattle] Zyskuje: [RougeGregAutoHeal] 2 (1 raz na turę)\n<style="highlight">[StartBattle] Nakłada: [Charge] (licznik +2) na wszystkie sojusznicze Tożsamości z umiejętnością Żądzy, wliczając tę jednostkę (1 raz na turę)</style>\n[StartBattle] Zyskuje: [ChargeRougeAlly] (licznik +4) (2 razy na turę)\n[StartBattle] Po wskazaniu sojusznika używa na nim ‘Wiązania węzła’ (1 raz na turę)
