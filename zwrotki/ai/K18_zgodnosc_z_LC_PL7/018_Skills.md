# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 13

1. [AI · desc] [CantDuel]\n[CantChangeTarget]\n이 스킬은 홍루를 제외한 인원을 공격함\n다음 턴에 홍루를 제외한 다른 인격들을 흑수 - 묘를 이용해 흐트러짐 상태로 만듦, 자신의 흐트러짐 상태를 해제함\n[EndSkill] 턴이 종료함
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=114110].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\nThis Skill attacks targets that aren't Hong Lu\nUses the Heishou Pack - Mao Branch to Stagger every Identity except for Hong Lu next turn; this unit recovers from Stagger\n[EndSkill] Ends turn
   PL: [CantDuel]\n[CantChangeTarget]\nta Umiejętność atakuje cele inne niż Hong Lu\nw następnej turze używa Watahy Heishou - Gałąź Mao, by Przełamać wszystkie Tożsamości poza Hong Lu; ta jednostka dochodzi do siebie z Przełamania\n[EndSkill] kończy turę

2. [AI · desc] [WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n- 공격 대상이 1이면, 추가로 피해량 +100%\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n[EndSkill] 약지 소속 인격의 정신력을 10 회복하고, 해당 아군에게 [MelodyBodyArt] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].desc ; dataList[id=1061406].levelList[level=4].desc
   EN: [WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n- When attacking just 1 target, deal +100% additional damage\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n[EndSkill] For all Identities in The Ring faction, heal 10 SP and apply [MelodyBodyArt]
   PL: [WhenUse] Zadaje +30% obrażeń za każdego nadmiarowego celu ataku poza Wagą ataku tej Umiejętności (w walkach skupionych sądzi się w Partach)\n- Przy ataku na jednego celu zadaje dodatkowo +100% obrażeń\n[WhenUse] Przy 10+ Licznika [ChargeBodyArt] zużywa do 20 Licznika [ChargeBodyArt], aby stosować poniższe efekty:\n- Moc Końcowa +2\n- Zadaje +1% obrażeń za każde zużyte 1 Licznika [ChargeBodyArt]\n- Przy 3+/5+ [ChargeBodyArt] Waga ataku +1/+2\n[EndSkill] Odzyskuje 10 Poczytalności dla Tożsamości frakcji Serdecznego Palca i nakłada na nich [MelodyBodyArt]

3. [AI · desc] 턴 시작시 탄환이 0이면 '엄폐'로 변경됨\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071104].levelList[level=1].desc
   EN: Turn Start: At 0 Ammo, this Skill activates as 'Taking Cover' instead\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: Na początku tury przy 0 amunicji stosuje się jako „Za osłoną”\n[WhenUse] Jeżeli Tożsamość Szef Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

4. [AI · desc] 턴 시작시 탄환이 0이면 '엄폐'로 변경됨\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n<style="highlight">[OnSucceedEvade] [Breath] 3 얻음 (턴 당 최대 3회)</style>\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071104].levelList[level=4].desc
   EN: Turn Start: At 0 Ammo, this Skill activates as 'Taking Cover' instead\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 3 [Breath] (3 times per turn)</style>\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: Na początku tury przy 0 amunicji stosuje się jako „Za osłoną”\n[WhenUse] Jeżeli Tożsamość Szef Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje 3 [Breath] (maks. 3 razy na turę)</style>\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

5. [AI · desc] [CanDuelGuard]\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071106].levelList[level=1].desc
   EN: [CanDuelGuard]\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: [CanDuelGuard]\n[WhenUse] Jeżeli Tożsamość Szef Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

6. [AI · desc] [CanDuelGuard]\n[WhenUse] 마침표 사무소 대표 홍루 인격이 전투에 등장해 있으면, 대상에게 [MeleeCover] 요청 (턴 당 1회)\n<style="highlight">[WinDuel] 대상에게 [PenetrateResistDown] 1 부여 (턴 당 1회)</style>\n[EndBattle] 다음 턴에 [LogicAtelierAM] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071106].levelList[level=4].desc
   EN: [CanDuelGuard]\n[WhenUse] If Full-Stop Office Rep. Hong Lu is on the field, request [MeleeCover] from that unit (once per turn)\n<style="highlight">[WinDuel] Inflict 1 [PenetrateResistDown] (once per turn)</style>\n[EndBattle] Gain 1 [LogicAtelierAM] next turn (once per turn)
   PL: [CanDuelGuard]\n[WhenUse] Jeżeli Tożsamość Szef Biura Kropka Hong Lu jest na polu, prosi ją o [MeleeCover] (1 raz na turę)\n<style="highlight">[WinDuel] Nakłada 1 [PenetrateResistDown] (1 raz na turę)</style>\n[EndBattle] Zyskuje 1 [LogicAtelierAM] w następnej turze (1 raz na turę)

7. [AI · desc] [DuelCounter]\n흑운회 부조장 이스마엘 인격이 전투에 등장해 있으면, 아래 효과가 적용됨\n- 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n- 합 패배시 이 스킬의 최종 위력 +3\n[WhenUse] 자신이 [CloudWall]을 보유하고 있으면, 이 스킬 코인의 재사용 효과를 조건 없이 모두 발동
   źródło: Skills_personality-07.json :: dataList[id=1071204].levelList[level=1].desc
   EN: [DuelCounter]\nIf Kurokumo Clan Captain Ishmael is on the field, activate the following:\n- Convert all Coins in this Skill into [SuperCoin]s\n- Final Power +3 to this Skill upon Clash Lose\n[WhenUse] If this unit has [CloudWall], unconditionally activate all Reuse effects on this Skill's Coins
   PL: [DuelCounter]\nJeżeli Wicedowódca Klanu Kurokumo Ishmael jest na polu, stosują się poniższe efekty:\n- Wszystkie monety tej Umiejętności stają się [SuperCoin]ami\n- Przy przegranej w starciu Moc Końcowa tej Umiejętności +3\n[WhenUse] Jeżeli ma [CloudWall], uruchamia bezwarunkowo wszystkie efekty ponownego użycia monet tej Umiejętności

8. [AI · desc] [DuelCounter]\n흑운회 부조장 이스마엘 인격이 전투에 등장해 있으면, 아래 효과가 적용됨\n- 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n- 합 패배시 이 스킬의 최종 위력 <style="highlight">+4\n대상이 보유한 부정적인 효과 1개당 피해량 +10% (최대 100%)</style>\n[WhenUse] 자신이 [CloudWall]을 보유하고 있으면, 이 스킬 코인의 재사용 효과를 조건 없이 모두 발동
   źródło: Skills_personality-07.json :: dataList[id=1071204].levelList[level=4].desc
   EN: [DuelCounter]\nIf Kurokumo Clan Captain Ishmael is on the field, activate the following:\n- Convert all Coins in this Skill into [SuperCoin]s\n- Final Power +4 to this Skill upon Clash Lose\n<style="highlight">Deal +10% damage for every type of negative effect on target (max 100%)</style>\n[WhenUse] If this unit has [CloudWall], unconditionally activate all Reuse effects on this Skill's Coins
   PL: [DuelCounter]\nJeżeli Wicedowódca Klanu Kurokumo Ishmael jest na polu, stosują się poniższe efekty:\n- Wszystkie monety tej Umiejętności stają się [SuperCoin]ami\n- Przy przegranej w starciu Moc Końcowa tej Umiejętności <style="highlight">+4\nZadaje +10% obrażeń za każdy 1 rodzaj negatywnego efektu na celu (maks. 100%)</style>\n[WhenUse] Jeżeli ma [CloudWall], uruchamia bezwarunkowo wszystkie efekty ponownego użycia monet tej Umiejętności

9. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].coinlist[#0].coindescs[#7].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Szef Gregor\n- Zadaje +30% obrażeń\n- [OnSucceedAttack] Zwiększa Licznik [Vibration] o 2

10. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=3].desc
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: [WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. 3)\n[WhenUse] Zyskuje 2 [Breath]\n[WhenUse] Zyskuje +3 Licznika [Breath]\n\n[ComboSkill]: Biuro Jutrzenka[TabExplain] Szef Gregor\n- [WhenUse] Zyskuje 1 [ComboWedgeDawn] (1 raz na Umiejętność)

11. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +30%\n- [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].coinlist[#0].coindescs[#8].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +30% damage\n- [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Szef Gregor\n- Zadaje +30% obrażeń\n- [OnSucceedAttack] Zwiększa Licznik [Vibration] o 2<style="highlight"></style>

12. [AI · desc] <style="highlight">[WhenUse] 피해량 +(대상의 [Vibration] 위력 x [Vibration] 횟수)% (최대 100%)</style>\n<style="highlight">[WhenUse] 크리티컬 피해량 +(자신의 [Breath] 위력 x [Breath] 횟수)% (최대 100%)</style>\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">5</style>)\n<style="highlight">[WhenUse] 자신의 [WedgeOffice]가 3이면, 합 위력 +6</style>\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n\n[ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- [WhenUse] [ComboWedgeDawn] 1 얻음 (스킬당 1회)
   źródło: Skills_personality-11.json :: dataList[id=1111603].levelList[level=4].desc
   EN: <style="highlight">[WhenUse] Deal +([Vibration] Potency x [Vibration] Count on target)% damage (max 100%)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency x [Breath] Count on self)% damage on Critical Hit (max 100%)</style>\n[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">5</style>)\n<style="highlight">[WhenUse] At 3 [WedgeOffice], Clash Power +6</style>\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Gain +3 [Breath] Count\n\n[ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- [WhenUse] Gain 1 [ComboWedgeDawn] (once per Skill)
   PL: <style="highlight">[WhenUse] Zadaje +(Moc [Vibration] celu x Licznik [Vibration] celu)% obrażeń (maks. 100%)</style>\n<style="highlight">[WhenUse] Zadaje +(Moc [Breath] własna x Licznik [Breath])% obrażeń krytycznych (maks. 100%)</style>\n[WhenUse] Moc Końcowa +1 za każde 4 (suma Mocy [Breath] własnej i Mocy [Vibration] celu) (maks. <style="highlight">5</style>)\n<style="highlight">[WhenUse] Przy 3 stosach [WedgeOffice] Moc Starcia +6</style>\n[WhenUse] Zyskuje 2 [Breath]\n[WhenUse] Zyskuje +3 Licznika [Breath]\n\n[ComboSkill]: Biuro Jutrzenka[TabExplain] Szef Gregor\n- [WhenUse] Zyskuje 1 [ComboWedgeDawn] (1 raz na Umiejętność)

13. [AI · desc] [ComboSkill] : 새벽 사무소[TabExplain] 대표 그레고르\n- 피해량 +20%\n- [OnSucceedAttack] [Combustion] 2 부여\n- [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1111606].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1111608].levelList[level=3].coinlist[#0].coindescs[#3].desc
   EN: [ComboSkill]: Dawn Office[TabExplain] Rep Gregor\n- Deal +20% damage\n- [OnSucceedAttack] Inflict 2 [Combustion]\n- [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- [OnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count
   PL: [ComboSkill]: Biuro Jutrzenka[TabExplain] Szef Gregor\n- Zadaje +20% obrażeń\n- [OnSucceedAttack] Nakłada 2 [Combustion]\n- [OnSucceedAttack] Wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] celu o 1\n- [OnSucceedAttack] Uruchamia [Combustion] celu. Cel traci 1 Licznika [Combustion]
