# Zwrotka AI B04 — Aktualizacja 27030324: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `Skills` · elementów: 24

1. [AI · desc] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain +5 [ChargeRouge] Count
   PL: [OnSucceedAttack] zyskuje 5 Licznika [ChargeRouge]

2. [AI · desc] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=600102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=600104].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=600104].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=600105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] nakłada 2 [Laceration]

3. [AI · desc] [WhenUse] 자신의 [ChargeRouge] 횟수 5 증가\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].desc
   limit: do 120 znaków
   EN: [WhenUse] Gain +5 [ChargeRouge] Count\n[WhenUse] If target has 5+ [Laceration], Base Power +1
   PL: [WhenUse] zyskuje 5 Licznika [ChargeRouge]\n[WhenUse] jeżeli cel ma 5+ [Laceration], Moc Bazowa +1

4. [AI · name] 터치
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].name
   limit: do 40 znaków
   EN: A Necessary Touch
   PL: A Necessary Touch

5. [AI · desc] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=600104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] zwiększa Licznik [Laceration] o 2

6. [AI · desc] [WhenUse] 자신의 [ChargeRouge] 횟수 3 증가\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].desc
   limit: do 120 znaków
   EN: [WhenUse] Gain +3 [ChargeRouge] Count\n[WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] zyskuje 3 Licznika [ChargeRouge]\n[WhenUse] jeżeli cel ma 5+ [Laceration], Moc Monety +1

7. [AI · name] 이게 아닙니다
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].name
   limit: do 50 znaków
   EN: Oh, not quite the style we want.
   PL: Nie o to chodzi

8. [AI · desc] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=600103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] nakłada 3 [Laceration]

9. [AI · desc] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [AttackDown] next turn
   PL: [OnSucceedAttack] nakłada 2 [AttackDown] w następnej turze

10. [AI · desc] [WhenUse] 대상의 [Laceration] 횟수 3당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].desc
   limit: do 330 znaków
   EN: [WhenUse] Coin Power +1 for every 3 [Laceration] Count on target (max 2)\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to gain Coin Power +1; convert all Coins on this Skill into [SuperCoin]\n[WhenUse] Gain +5 [ChargeRouge] Count
   PL: [WhenUse] Moc Monety +1 za każde 3 Liczniki [Laceration] celu (maks. 2)\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], by zyskać Moc Monety +1; wszystkie Monety tej Umiejętności zmieniają się w [SuperCoin]\n[WhenUse] zyskuje 5 Licznika [ChargeRouge]

11. [AI · name] 피드백
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].name
   limit: do 40 znaków
   EN: Feedback
   PL: Feedback

12. [AI · desc] [SuperCoin]
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=600104].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=600104].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=600104].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]

13. [AI · desc] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [OnSucceedAttack] uruchamia [Laceration] na celu 1 raz. Cel traci 1 Licznika [Laceration]

14. [AI · desc] [WhenUse] <color=#ff6000><mark=#ff000040><b><u>파괴되지 않은 르루주 시그니처 소맷자락 부위 1개당</u></b></mark></color>, 최종 위력 +2 (최대 10), 가하는 피해량 +10% (최대 50%)\n[WinDuel] 자신의 [ChargeRouge] 횟수를 모두 소모하여, 소모한 횟수 1당 피해량 +5% (최대 100%)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].desc
   limit: do 430 znaków
   EN: [WhenUse] Final Power +2 (max 10) and deal +10% damage (max 50%) <color=#ff6000><mark=#ff000040><b><u>for every Le Rouge Signature Sleeve Hem Part that is not destroyed</u></b></mark></color>\n[WinDuel] Consume all [ChargeRouge] Count on self and deal +5% damage for every [ChargeRouge] Count consumed (max 100%)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>za każdą niezniszczoną Część Firmowego Rąbka Rękawa Le Rouge</u></b></mark></color>: Moc Końcowa +2 (maks. 10), zadaje +10% obrażeń (maks. 50%)\n[WinDuel] zużywa wszystkie Liczniki [ChargeRouge] tej jednostki; zadaje +5% obrażeń za każdy zużyty Licznik (maks. 100%)\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia tej Umiejętności nie Przełamują celu

15. [AI · name] 디렉팅
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].name
   limit: do 40 znaków
   EN: Directing
   PL: Directing

16. [AI · desc] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] nakłada 2 [Binding] w następnej turze

17. [AI · desc] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   EN: [OnSucceedAttack] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], by użyć tej Monety ponownie (1 raz na Umiejętność)

18. [AI · desc] [WhenUse] 대상의 [Laceration] 횟수 3당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRouge] 횟수 5 증가\n[WinDuel] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].desc
   limit: do 380 znaków
   EN: [WhenUse] Coin Power +1 for every 3 [Laceration] Count on target (max 2)\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to gain Coin Power +1; convert all Coins on this Skill into [SuperCoin]\n[WhenUse] Gain +5 [ChargeRouge] Count\n[WinDuel] Gain +5 [ChargeRouge] Count
   PL: [WhenUse] Moc Monety +1 za każde 3 Liczniki [Laceration] celu (maks. 2)\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], by zyskać Moc Monety +1; wszystkie Monety tej Umiejętności zmieniają się w [SuperCoin]\n[WhenUse] zyskuje 5 Licznika [ChargeRouge]\n[WinDuel] zyskuje 5 Licznika [ChargeRouge]

19. [AI · flavor] 일 처리를 누가 이렇게 한 거죠?
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Just <b>who</b> in their right mind considered this a job well done? Show of hands?
   PL: Kto niby tak to załatwił?

20. [AI · name] 강력 피드백
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].name
   limit: do 40 znaków
   EN: Forceful Feedback
   PL: Mocny Feedback

21. [AI · desc] [CantDuel]\n[SupportEnemy]\n\n[WhenUse] 자신을 제외한 모든 아군의 [ChargeRouge] 횟수 10 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600106].levelList[level=1].desc
   limit: do 120 znaków
   EN: [CantDuel]\n[SupportEnemy]\n\n[WhenUse] All other allies gain +10 [ChargeRouge] Count
   PL: [CantDuel]\n[SupportEnemy]\n\n[WhenUse] wszyscy pozostali sojusznicy zyskują 10 Licznika [ChargeRouge]

22. [AI · name] 아아, 르루주 여러분! 브랜딩 방향 공지합니다.
   źródło: Skills_Enemy-schema.json :: dataList[id=600106].levelList[level=1].name
   limit: do 120 znaków
   EN: Your attention, please! I'd like to announce Le Rouge's branding direction going forward.
   PL: Ach, drodzy z Le Rouge! Ogłaszam nowy kierunek marki.

23. [AI · desc] [CantDuel]\n[CantIdentify]\n\n[WhenUse] 이번 턴 종료 시 살아 있는 르루주 고위 스태프를 모두 처치하고, 처치한 스태프 1명당 [RougeManagerInterior] 1 얻음\n- 해당 스태프의 남은 현재 체력 25%당 1 (최대 4) 추가로 얻음\n[EndBattle] 다음 턴에 르루주 고위 스태프 3명 소환
   źródło: Skills_Enemy-schema.json :: dataList[id=600107].levelList[level=1].desc
   limit: do 440 znaków
   EN: [CantDuel]\n[CantIdentify]\n\n[WhenUse] Turn End: Kill all remaining Le Rouge Senior Staff and gain 1 [RougeManagerInterior] for every Le Rouge Senior Staff killed\n- Gain 1 additional [RougeManagerInterior] Stack for every 25% current HP remaining on the said Le Rouge Senior Staff unit (max 4)\n[EndBattle] Summon 3 Le Rouge Senior Staff next turn
   PL: [CantDuel]\n[CantIdentify]\n\n[WhenUse] na koniec tej tury zabija cały żyjący Starszy personel Le Rouge i zyskuje 1 [RougeManagerInterior] za każdego zabitego członka personelu\n- dodatkowo zyskuje 1 za każde 25% pozostałego obecnego HP tego członka personelu (maks. 4)\n[EndBattle] w następnej turze przywołuje 3 członków Starszego personelu Le Rouge

24. [AI · name] 리브랜딩
   źródło: Skills_Enemy-schema.json :: dataList[id=600107].levelList[level=1].name
   limit: do 40 znaków
   EN: Rebranding
   PL: Rebranding
