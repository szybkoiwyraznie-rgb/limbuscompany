# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część a) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tagi warunków umiejętności (SkillTag)
- Te etykiety (np. `[On Use]`, `[Heads Hit]`) gra wstawia automatycznie w miejsce tagów `[WhenUse]`, `[OnSucceedAttackHead]` w opisach umiejętności.

1. [Tag umiejętności [OnSucceedAttack] — nazwa] [적중시]
   źródło: SkillTag.json :: dataList[id=OnSucceedAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[OnSucceedAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Hit]
   PL: [Przy trafieniu]
2. [Tag umiejętności [WhenUse] — nazwa] [사용시]
   źródło: SkillTag.json :: dataList[id=WhenUse].name
   kontekst: w opisach umiejętności zapisywany jako `[WhenUse]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Use]
   PL: [Przy użyciu]
3. [Tag umiejętności [WinDuel] — nazwa] [합 승리시]
   źródło: SkillTag.json :: dataList[id=WinDuel].name
   kontekst: w opisach umiejętności zapisywany jako `[WinDuel]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Clash Win]
   PL: [Po wygranym starciu]
4. [Tag umiejętności [BeforeAttack] — nazwa] [공격 시작 전]
   źródło: SkillTag.json :: dataList[id=BeforeAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[BeforeAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Before Attack]
   PL: [Przed atakiem]
5. [Tag umiejętności [Wide] — nazwa] [광역]
   źródło: SkillTag.json :: dataList[id=Wide].name
   kontekst: w opisach umiejętności zapisywany jako `[Wide]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [AoE]
   PL: [Atak obszarowy]
6. [Tag umiejętności [nxPostLine] — nazwa] [전열 {n}명]
   źródło: SkillTag.json :: dataList[id=nxPostLine].name
   kontekst: w opisach umiejętności zapisywany jako `[nxPostLine]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [{n} in Front]
   PL: [Pierwsza linia: {n}]
7. [Tag umiejętności [nxCenterLine] — nazwa] [중열 {n}명]
   źródło: SkillTag.json :: dataList[id=nxCenterLine].name
   kontekst: w opisach umiejętności zapisywany jako `[nxCenterLine]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [{n} in Middle]
   PL: [Środkowa linia: {n}]
8. [Tag umiejętności [nxBackLine] — nazwa] [후열 {n}명]
   źródło: SkillTag.json :: dataList[id=nxBackLine].name
   kontekst: w opisach umiejętności zapisywany jako `[nxBackLine]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [{n} in Back]
   PL: [Tylna linia: {n}]
9. [Tag umiejętności [CantIdentify] — nazwa] [피아식별불가]
   źródło: SkillTag.json :: dataList[id=CantIdentify].name
   kontekst: w opisach umiejętności zapisywany jako `[CantIdentify]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Indiscriminate]
   PL: [Na oślep]
10. [Tag umiejętności [CRIMSON] — nazwa] 빨간색
   źródło: SkillTag.json :: dataList[id=CRIMSON].name
   kontekst: w opisach umiejętności zapisywany jako `[CRIMSON]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Crimson
   PL: Czerwony
11. [Tag umiejętności [SCARLET] — nazwa] 주황색
   źródło: SkillTag.json :: dataList[id=SCARLET].name
   kontekst: w opisach umiejętności zapisywany jako `[SCARLET]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Scarlet
   PL: Pomarańczowy
12. [Tag umiejętności [AMBER] — nazwa] 노란색
   źródło: SkillTag.json :: dataList[id=AMBER].name
   kontekst: w opisach umiejętności zapisywany jako `[AMBER]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Amber
   PL: Żółty
13. [Tag umiejętności [SHAMROCK] — nazwa] 초록색
   źródło: SkillTag.json :: dataList[id=SHAMROCK].name
   kontekst: w opisach umiejętności zapisywany jako `[SHAMROCK]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Shamrock
   PL: Zielony
14. [Tag umiejętności [AZURE] — nazwa] 파란색
   źródło: SkillTag.json :: dataList[id=AZURE].name
   kontekst: w opisach umiejętności zapisywany jako `[AZURE]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Azure
   PL: Niebieski
15. [Tag umiejętności [INDIGO] — nazwa] 남색
   źródło: SkillTag.json :: dataList[id=INDIGO].name
   kontekst: w opisach umiejętności zapisywany jako `[INDIGO]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Indigo
   PL: Granatowy
16. [Tag umiejętności [VIOLET] — nazwa] 보라색
   źródło: SkillTag.json :: dataList[id=VIOLET].name
   kontekst: w opisach umiejętności zapisywany jako `[VIOLET]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Violet
   PL: Fioletowy
17. [Tag umiejętności [WHITE] — nazwa] 흰색
   źródło: SkillTag.json :: dataList[id=WHITE].name
   kontekst: w opisach umiejętności zapisywany jako `[WHITE]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: White
   PL: Biały
18. [Tag umiejętności [BLACK] — nazwa] 검정색
   źródło: SkillTag.json :: dataList[id=BLACK].name
   kontekst: w opisach umiejętności zapisywany jako `[BLACK]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: Black
   PL: Czarny
19. [Tag umiejętności [EndSkill] — nazwa] [공격 종료시]
   źródło: SkillTag.json :: dataList[id=EndSkill].name
   kontekst: w opisach umiejętności zapisywany jako `[EndSkill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Attack End]
   PL: [Po ataku]
20. [Tag umiejętności [StartBattle] — nazwa] [전투 시작시]
   źródło: SkillTag.json :: dataList[id=StartBattle].name
   kontekst: w opisach umiejętności zapisywany jako `[StartBattle]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Combat Start]
   PL: [Na początku walki]
21. [Tag umiejętności [DefeatDuel] — nazwa] [합 패배]
   źródło: SkillTag.json :: dataList[id=DefeatDuel].name
   kontekst: w opisach umiejętności zapisywany jako `[DefeatDuel]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Clash Lose]
   PL: [Po przegranym starciu]
22. [Tag umiejętności [OnSucceedAttackHead] — nazwa] [앞면 적중시]
   źródło: SkillTag.json :: dataList[id=OnSucceedAttackHead].name
   kontekst: w opisach umiejętności zapisywany jako `[OnSucceedAttackHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Heads Hit]
   PL: [Przy trafieniu orłem]
23. [Tag umiejętności [OnSucceedAttackTail] — nazwa] [뒷면 적중시]
   źródło: SkillTag.json :: dataList[id=OnSucceedAttackTail].name
   kontekst: w opisach umiejętności zapisywany jako `[OnSucceedAttackTail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Tails Hit]
   PL: [Przy trafieniu reszką]
24. [Tag umiejętności [OnSucceedEvade] — nazwa] [회피 성공시]
   źródło: SkillTag.json :: dataList[id=OnSucceedEvade].name
   kontekst: w opisach umiejętności zapisywany jako `[OnSucceedEvade]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Evade]
   PL: [Po udanym uniku]
25. [Tag umiejętności [AlwaysUse] — nazwa] [상시]
   źródło: SkillTag.json :: dataList[id=AlwaysUse].name
   kontekst: w opisach umiejętności zapisywany jako `[AlwaysUse]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Constant]
   PL: [Stale]
26. [Tag umiejętności [CantDuel] — nazwa] [합 불가능]
   źródło: SkillTag.json :: dataList[id=CantDuel].name
   kontekst: w opisach umiejętności zapisywany jako `[CantDuel]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Unclashable]
   PL: [Wyklucza starcie]
27. [Tag umiejętności [EnemyKill] — nazwa] [적 처치 시]
   źródło: SkillTag.json :: dataList[id=EnemyKill].name
   kontekst: w opisach umiejętności zapisywany jako `[EnemyKill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Kill]
   PL: [Po zabiciu wroga]
28. [Tag umiejętności [EnemyKillFail] — nazwa] [적 처치 실패 시]
   źródło: SkillTag.json :: dataList[id=EnemyKillFail].name
   kontekst: w opisach umiejętności zapisywany jako `[EnemyKillFail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Failed Kill]
   PL: [Gdy wróg przeżyje]
29. [Tag umiejętności [ReUse] — nazwa] [재사용 시]
   źródło: SkillTag.json :: dataList[id=ReUse].name
   kontekst: w opisach umiejętności zapisywany jako `[ReUse]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Reuse]
   PL: [Przy ponownym użyciu]
30. [Tag umiejętności [ReUseOnSucceedAttackHead] — nazwa] [재사용 앞면 적중 시]
   źródło: SkillTag.json :: dataList[id=ReUseOnSucceedAttackHead].name
   kontekst: w opisach umiejętności zapisywany jako `[ReUseOnSucceedAttackHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Reuse - Heads Hit]
   PL: [Ponowne użycie: trafienie orłem]
31. [Tag umiejętności [CriticalOnSucceedAttack] — nazwa] [크리티컬 적중 시]
   źródło: SkillTag.json :: dataList[id=CriticalOnSucceedAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalOnSucceedAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Crit]
   PL: [Przy trafieniu krytycznym]
32. [Tag umiejętności [StartDuel] — nazwa] [합 시작 시]
   źródło: SkillTag.json :: dataList[id=StartDuel].name
   kontekst: w opisach umiejętności zapisywany jako `[StartDuel]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Clash Start]
   PL: [Na początku starcia]
33. [Tag umiejętności [EndBattle] — nazwa] [턴 종료 시]
   źródło: SkillTag.json :: dataList[id=EndBattle].name
   kontekst: w opisach umiejętności zapisywany jako `[EndBattle]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Turn End]
   PL: [Na koniec tury]
34. [Tag umiejętności [OnDefeatEvade] — nazwa] [회피 실패시]
   źródło: SkillTag.json :: dataList[id=OnDefeatEvade].name
   kontekst: w opisach umiejętności zapisywany jako `[OnDefeatEvade]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Failed Evade]
   PL: [Po nieudanym uniku]
35. [Tag umiejętności [EndSkillHead] — nazwa] [앞면 공격 종료 시]
   źródło: SkillTag.json :: dataList[id=EndSkillHead].name
   kontekst: w opisach umiejętności zapisywany jako `[EndSkillHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Heads Attack End]
   PL: [Po ataku orłem]
36. [Tag umiejętności [EndSkillTail] — nazwa] [뒷면 공격 종료 시]
   źródło: SkillTag.json :: dataList[id=EndSkillTail].name
   kontekst: w opisach umiejętności zapisywany jako `[EndSkillTail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Tails Attack End]
   PL: [Po ataku reszką]
37. [Tag umiejętności [WinDuelAttackHead] — nazwa] [합 승리 후 앞면 적중시]
   źródło: SkillTag.json :: dataList[id=WinDuelAttackHead].name
   kontekst: w opisach umiejętności zapisywany jako `[WinDuelAttackHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Heads Hit after Clash Win]
   PL: [Trafienie orłem po wygranym starciu]
38. [Tag umiejętności [WinDuelAttack] — nazwa] [합 승리 후 적중시]
   źródło: SkillTag.json :: dataList[id=WinDuelAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[WinDuelAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Hit after Clash Win]
   PL: [Trafienie po wygranym starciu]
39. [Tag umiejętności [CriticalActivated] — nazwa] [크리티컬 발동 시]
   źródło: SkillTag.json :: dataList[id=CriticalActivated].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalActivated]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Crit]
   PL: [Gdy nastąpi trafienie krytyczne]
40. [Tag umiejętności [CriticalEndSkill] — nazwa] [크리티컬 공격 종료 시]
   źródło: SkillTag.json :: dataList[id=CriticalEndSkill].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalEndSkill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Crit Attack End]
   PL: [Po ataku krytycznym]
41. [Tag umiejętności [CantChangeTarget] — nazwa] [대상 변경 불가]
   źródło: SkillTag.json :: dataList[id=CantChangeTarget].name
   kontekst: w opisach umiejętności zapisywany jako `[CantChangeTarget]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Target Fixed]
   PL: [Nie można zmienić celu]
42. [Tag umiejętności [TurnStartBattle] — nazwa] [턴 시작 시]
   źródło: SkillTag.json :: dataList[id=TurnStartBattle].name
   kontekst: w opisach umiejętności zapisywany jako `[TurnStartBattle]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Turn Start]
   PL: [Na początku tury]
43. [Tag umiejętności [EndSkillAll] — nazwa] [스킬 종료시]
   źródło: SkillTag.json :: dataList[id=EndSkillAll].name
   kontekst: w opisach umiejętności zapisywany jako `[EndSkillAll]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Skill End]
   PL: [Na koniec umiejętności]
44. [Tag umiejętności [WhenUse_Force] — nazwa] <color=#26cfff>[사용시]</color>
   źródło: SkillTag.json :: dataList[id=WhenUse_Force].name
   kontekst: w opisach umiejętności zapisywany jako `[WhenUse_Force]` — gra podstawia tu ten napis
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: <color=#26cfff>, </color>
   EN: <color=#26cfff>[On Use]</color>
   PL: <color=#26cfff>[Przy użyciu]</color>
45. [Tag umiejętności [StartBattle_Force] — nazwa] <color=#93f13e>[전투 시작시]</color>
   źródło: SkillTag.json :: dataList[id=StartBattle_Force].name
   kontekst: w opisach umiejętności zapisywany jako `[StartBattle_Force]` — gra podstawia tu ten napis
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: <color=#93f13e>, </color>
   EN: <color=#93f13e>[Combat Start]</color>
   PL: <color=#93f13e>[Na początku walki]</color>
46. [Tag umiejętności [TargetKill] — nazwa] [대상 처치 시]
   źródło: SkillTag.json :: dataList[id=TargetKill].name
   kontekst: w opisach umiejętności zapisywany jako `[TargetKill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Target Kill]
   PL: [Po zabiciu celu]
47. [Tag umiejętności [CriticalTargetKill] — nazwa] [크리티컬 처치 시]
   źródło: SkillTag.json :: dataList[id=CriticalTargetKill].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalTargetKill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Crit Kill]
   PL: [Po zabiciu trafieniem krytycznym]
48. [Tag umiejętności [BeforeUse] — nazwa] [사용전]
   źródło: SkillTag.json :: dataList[id=BeforeUse].name
   kontekst: w opisach umiejętności zapisywany jako `[BeforeUse]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Before Use]
   PL: [Przed użyciem]
49. [Tag umiejętności [DuelCounter] — nazwa] [합 가능 반격]
   źródło: SkillTag.json :: dataList[id=DuelCounter].name
   kontekst: w opisach umiejętności zapisywany jako `[DuelCounter]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Clashable Counter]
   PL: [Kontra podejmująca starcie]
50. [Tag umiejętności [DuelGuard] — nazwa] [합 가능 가드]
   źródło: SkillTag.json :: dataList[id=DuelGuard].name
   kontekst: w opisach umiejętności zapisywany jako `[DuelGuard]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Clashable Guard]
   PL: [Garda podejmująca starcie]
51. [Tag umiejętności [WhenUseEvade] — nazwa] [회피 사용시]
   źródło: SkillTag.json :: dataList[id=WhenUseEvade].name
   kontekst: w opisach umiejętności zapisywany jako `[WhenUseEvade]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Evade Use]
   PL: [Przy użyciu uniku]
52. [Tag umiejętności [EndCoin] — nazwa] [이 코인 공격 종료 시]
   źródło: SkillTag.json :: dataList[id=EndCoin].name
   kontekst: w opisach umiejętności zapisywany jako `[EndCoin]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Current Coin Attack End]
   PL: [Po ataku tą monetą]
53. [Tag umiejętności [CriticalEnemyTargetKillFail] — nazwa] [크리티컬 적 처치 실패 시]
   źródło: SkillTag.json :: dataList[id=CriticalEnemyTargetKillFail].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalEnemyTargetKillFail]` — gra podstawia tu ten napis
   limit: do 50 znaków
   EN: [On Crit Kill Fail Against Enemy]
   PL: [Gdy wróg przeżyje trafienie krytyczne]
54. [Tag umiejętności [CriticalEnemyTargetKill] — nazwa] [크리티컬 적 처치 시]
   źródło: SkillTag.json :: dataList[id=CriticalEnemyTargetKill].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalEnemyTargetKill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Crit Kill Against Enemy]
   PL: [Po zabiciu wroga trafieniem krytycznym]
55. [Tag umiejętności [DefeatDuelAttack] — nazwa] [합 패배 후 적중]
   źródło: SkillTag.json :: dataList[id=DefeatDuelAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[DefeatDuelAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Hit after Clash Lose]
   PL: [Trafienie po przegranym starciu]
56. [Tag umiejętności [TargetKillFail] — nazwa] [대상 처치 실패시]
   źródło: SkillTag.json :: dataList[id=TargetKillFail].name
   kontekst: w opisach umiejętności zapisywany jako `[TargetKillFail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Target Kill Fail]
   PL: [Gdy cel przeżyje]
57. [Tag umiejętności [AllyKill] — nazwa] [아군 처치 시]
   źródło: SkillTag.json :: dataList[id=AllyKill].name
   kontekst: w opisach umiejętności zapisywany jako `[AllyKill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Ally Kill]
   PL: [Po zabiciu sojusznika]
58. [Tag umiejętności [AllyKillFail] — nazwa] [아군 처치 실패시]
   źródło: SkillTag.json :: dataList[id=AllyKillFail].name
   kontekst: w opisach umiejętności zapisywany jako `[AllyKillFail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Ally Kill Fail]
   PL: [Gdy sojusznik przeżyje]
59. [Tag umiejętności [UnBrokenCoinOnSucceedAttack] — nazwa] [파괴되지 않고 적중시]
   źródło: SkillTag.json :: dataList[id=UnBrokenCoinOnSucceedAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[UnBrokenCoinOnSucceedAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Hit without Cracking]
   PL: [Przy trafieniu całą monetą]
60. [Tag umiejętności [BeforeHit] — nazwa] [피격 직전]
   źródło: SkillTag.json :: dataList[id=BeforeHit].name
   kontekst: w opisach umiejętności zapisywany jako `[BeforeHit]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Before Getting Hit]
   PL: [Tuż przed przyjęciem ciosu]
61. [Tag umiejętności [OnDirectAttack] — nazwa] [일방 공격 시]
   źródło: SkillTag.json :: dataList[id=OnDirectAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[OnDirectAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Unopposed Attack]
   PL: [Przy ataku jednostronnym]
62. [Tag umiejętności [ReUseOnSucceedAttack] — nazwa] [재사용 적중시]
   źródło: SkillTag.json :: dataList[id=ReUseOnSucceedAttack].name
   kontekst: w opisach umiejętności zapisywany jako `[ReUseOnSucceedAttack]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Reuse - On Hit]
   PL: [Ponowne użycie: trafienie]
63. [Tag umiejętności [CriticalOnSucceedAttackHead] — nazwa] [크리티컬 앞면 적중 시]
   źródło: SkillTag.json :: dataList[id=CriticalOnSucceedAttackHead].name
   kontekst: w opisach umiejętności zapisywany jako `[CriticalOnSucceedAttackHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [On Crit - Heads Hit]
   PL: [Trafienie krytyczne orłem]
64. [Tag umiejętności [OnStartCoin] — nazwa] [코인 시작 시]
   źródło: SkillTag.json :: dataList[id=OnStartCoin].name
   kontekst: w opisach umiejętności zapisywany jako `[OnStartCoin]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Coin Start]
   PL: [Przy rzucie monetą]
65. [Tag umiejętności [BeforeBehavior] — nazwa] [행동 시작 전]
   źródło: SkillTag.json :: dataList[id=BeforeBehavior].name
   kontekst: w opisach umiejętności zapisywany jako `[BeforeBehavior]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Before Action]
   PL: [Przed działaniem]
66. [Tag umiejętności [AlwaysUseEGOPassive2050911] — nazwa] [검계 우두머리 뫼르소 전용 상시 효과]
   źródło: SkillTag.json :: dataList[id=AlwaysUseEGOPassive2050911].name
   kontekst: w opisach umiejętności zapisywany jako `[AlwaysUseEGOPassive2050911]` — gra podstawia tu ten napis
   limit: do 90 znaków
   EN: [Always Active - Blade Lineage Mentor Meursault Exclusive Effect]
   PL: [Efekt stały: tylko Przywódca Rodu Ostrza Meursault]
67. [Tag umiejętności [WhenUseEGOPassive] — nazwa] [사용 효과]
   źródło: SkillTag.json :: dataList[id=WhenUseEGOPassive].name
   kontekst: w opisach umiejętności zapisywany jako `[WhenUseEGOPassive]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Effect on Use]
   PL: [Efekt użycia]
68. [Tag umiejętności [WinDuelEndSkill] — nazwa] [합 승리 후 공격 종료 시]
   źródło: SkillTag.json :: dataList[id=WinDuelEndSkill].name
   kontekst: w opisach umiejętności zapisywany jako `[WinDuelEndSkill]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Attack End After Clash Win]
   PL: [Koniec ataku po wygranym starciu]
69. [Tag umiejętności [WhenUseEGOPassive2010911] — nazwa] [로보토미 E.G.O::엄숙한 애도 이상 전용 사용 효과]
   źródło: SkillTag.json :: dataList[id=WhenUseEGOPassive2010911].name
   kontekst: w opisach umiejętności zapisywany jako `[WhenUseEGOPassive2010911]` — gra podstawia tu ten napis
   limit: do 100 znaków
   EN: [Effect on Use - Lobotomy E.G.O::Solemn Lament Yi Sang Exclusive Effect]
   PL: [Efekt użycia: tylko Lobotomy E.G.O::Uroczysta Żałoba Yi Sang]
70. [Tag umiejętności [AlwaysUseEGOPassive2010911] — nazwa] [로보토미 E.G.O::엄숙한 애도 이상 전용 상시 효과]
   źródło: SkillTag.json :: dataList[id=AlwaysUseEGOPassive2010911].name
   kontekst: w opisach umiejętności zapisywany jako `[AlwaysUseEGOPassive2010911]` — gra podstawia tu ten napis
   limit: do 100 znaków
   EN: [Always Active - Lobotomy E.G.O::Solemn Lament Yi Sang Exclusive Effect]
   PL: [Efekt stały: tylko Lobotomy E.G.O::Uroczysta Żałoba Yi Sang]
71. [Tag umiejętności [AlwaysUseEGOPassive] — nazwa] [상시 효과]
   źródło: SkillTag.json :: dataList[id=AlwaysUseEGOPassive].name
   kontekst: w opisach umiejętności zapisywany jako `[AlwaysUseEGOPassive]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Always Active]
   PL: [Efekt stały]
72. [Tag umiejętności [CoinHead] — nazwa] [앞면]
   źródło: SkillTag.json :: dataList[id=CoinHead].name
   kontekst: w opisach umiejętności zapisywany jako `[CoinHead]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Heads]
   PL: [Orzeł]
73. [Tag umiejętności [CoinTail] — nazwa] [뒷면]
   źródło: SkillTag.json :: dataList[id=CoinTail].name
   kontekst: w opisach umiejętności zapisywany jako `[CoinTail]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Tails]
   PL: [Reszka]
74. [Tag umiejętności [OnBattleEnd] — nazwa] [전투 종료 시]
   źródło: SkillTag.json :: dataList[id=OnBattleEnd].name
   kontekst: w opisach umiejętności zapisywany jako `[OnBattleEnd]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Combat End]
   PL: [Na koniec walki]

## Pojęcia bazowe i cechy jednostek: AttributeText
- plik gry: `AttributeText.json`

75. [Pojęcia bazowe i cechy jednostek [CRIMSON] — nazwa] 분노
   źródło: AttributeText.json :: dataList[id=CRIMSON].name
   limit: do 40 znaków
   EN: Wrath
   PL: Gniew
76. [Pojęcia bazowe i cechy jednostek [SCARLET] — nazwa] 색욕
   źródło: AttributeText.json :: dataList[id=SCARLET].name
   limit: do 40 znaków
   EN: Lust
   PL: Żądza
77. [Pojęcia bazowe i cechy jednostek [AMBER] — nazwa] 나태
   źródło: AttributeText.json :: dataList[id=AMBER].name
   limit: do 40 znaków
   EN: Sloth
   PL: Lenistwo
78. [Pojęcia bazowe i cechy jednostek [SHAMROCK] — nazwa] 탐식
   źródło: AttributeText.json :: dataList[id=SHAMROCK].name
   limit: do 40 znaków
   EN: Glut.
   PL: Obżarstwo
79. [Pojęcia bazowe i cechy jednostek [AZURE] — nazwa] 우울
   źródło: AttributeText.json :: dataList[id=AZURE].name
   limit: do 40 znaków
   EN: Gloom
   PL: Przygnębienie
80. [Pojęcia bazowe i cechy jednostek [INDIGO] — nazwa] 오만
   źródło: AttributeText.json :: dataList[id=INDIGO].name
   limit: do 40 znaków
   EN: Pride
   PL: Pycha
81. [Pojęcia bazowe i cechy jednostek [VIOLET] — nazwa] 질투
   źródło: AttributeText.json :: dataList[id=VIOLET].name
   limit: do 40 znaków
   EN: Envy
   PL: Zazdrość
82. [Pojęcia bazowe i cechy jednostek [WHITE] — nazwa] 광기
   źródło: AttributeText.json :: dataList[id=WHITE].name
   limit: do 40 znaków
   EN: Mad.
   PL: Szaleństwo
83. [Pojęcia bazowe i cechy jednostek [BLACK] — nazwa] 비탄
   źródło: AttributeText.json :: dataList[id=BLACK].name
   limit: do 40 znaków
   EN: Angst
   PL: Rozpacz

## Pojęcia bazowe i cechy jednostek: KeywordDictionary
- plik gry: `KeywordDictionary.json`

84. [Pojęcia bazowe i cechy jednostek [Gcorp] — nazwa] G사
   źródło: KeywordDictionary.json :: dataList[id=Gcorp].name
   limit: do 40 znaków
   EN: G Corp.
   PL: G Corp.
85. [Pojęcia bazowe i cechy jednostek [Gcorp] — opis] G사이다.
   źródło: KeywordDictionary.json :: dataList[id=Gcorp].desc
   limit: do 120 znaków
   EN: It’s G Corp.
   PL: To G Corp.
86. [Pojęcia bazowe i cechy jednostek [body] — nazwa] 시체
   źródło: KeywordDictionary.json :: dataList[id=body].name
   limit: do 40 znaków
   EN: Corpse
   PL: Zwłoki
87. [Pojęcia bazowe i cechy jednostek [body] — opis] 사람 혹은 동물이 사망한 후의 육신을 칭하는 말
   źródło: KeywordDictionary.json :: dataList[id=body].desc
   limit: do 120 znaków
   EN: Corpse (NOUN): The body of a person or animal after death.
   PL: Określenie ciała człowieka lub zwierzęcia po śmierci

## Pojęcia bazowe i cechy jednostek: ResistText
- plik gry: `ResistText.json`

88. [Pojęcia bazowe i cechy jednostek [resist_weak] — tekst] 취약
   źródło: ResistText.json :: dataList[id=resist_weak].content
   limit: do 120 znaków
   EN: Fatal
   PL: Podatność
89. [Pojęcia bazowe i cechy jednostek [resist_vulnerable] — tekst] 약점
   źródło: ResistText.json :: dataList[id=resist_vulnerable].content
   limit: do 120 znaków
   EN: Weak
   PL: Słaby punkt
90. [Pojęcia bazowe i cechy jednostek [resist_normal] — tekst] 보통
   źródło: ResistText.json :: dataList[id=resist_normal].content
   limit: do 120 znaków
   EN: Normal
   PL: Norma
91. [Pojęcia bazowe i cechy jednostek [resist_endure] — tekst] 견딤
   źródło: ResistText.json :: dataList[id=resist_endure].content
   limit: do 120 znaków
   EN: Endure
   PL: Wytrzymałość
92. [Pojęcia bazowe i cechy jednostek [resist_resist] — tekst] 내성
   źródło: ResistText.json :: dataList[id=resist_resist].content
   limit: do 120 znaków
   EN: Ineff.
   PL: Odporność
93. [Pojęcia bazowe i cechy jednostek [resist_immune] — tekst] 면역
   źródło: ResistText.json :: dataList[id=resist_immune].content
   limit: do 120 znaków
   EN: Immune
   PL: Niewrażliwość

## Pojęcia bazowe i cechy jednostek: SynergyKeyword
- plik gry: `SynergyKeyword.json`

94. [Pojęcia bazowe i cechy jednostek [MAGICAL_GIRL] — nazwa] 마법 소녀
   źródło: SynergyKeyword.json :: dataList[id=MAGICAL_GIRL].name
   limit: do 40 znaków
   EN: Magical Girl
   PL: Czarodziejka

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c10p1
- plik gry: `UnitKeyword-a1c10p1.json`

95. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SISYPHE] — tekst] 시지프
   źródło: UnitKeyword-a1c10p1.json :: dataList[id=UnitKeyword_SISYPHE].content
   limit: do 120 znaków
   EN: Sisyphe
   PL: Sisyphe
96. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LE_NOIR] — tekst] 르누아르
   źródło: UnitKeyword-a1c10p1.json :: dataList[id=UnitKeyword_LE_NOIR].content
   limit: do 120 znaków
   EN: Le Noir
   PL: Le Noir
97. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LE_ROUGE] — tekst] 르루주
   źródło: UnitKeyword-a1c10p1.json :: dataList[id=UnitKeyword_LE_ROUGE].content
   limit: do 120 znaków
   EN: Le Rouge
   PL: Le Rouge

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c10p3
- plik gry: `UnitKeyword-a1c10p3.json`

98. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FOUR_SQUARE] — tekst] □□□□
   źródło: UnitKeyword-a1c10p3.json :: dataList[id=UnitKeyword_FOUR_SQUARE].content
   limit: do 120 znaków
   EN: □□ □□□□
   PL: □□□□

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c7p1
- plik gry: `UnitKeyword-a1c7p1.json`

99. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLOODBAG] — tekst] 피주머니
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_BLOODBAG].content
   limit: do 120 znaków
   EN: Bloodbag
   PL: Bukłak Krwi
100. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLOODFIEND] — tekst] 혈귀
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_BLOODFIEND].content
   limit: do 120 znaków
   EN: Bloodfiend
   PL: Krwiopijcy
101. [Pojęcia bazowe i cechy jednostek [UnitKeyword_THIRD_DEPENDENT] — tekst] 제3권속
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_THIRD_DEPENDENT].content
   limit: do 120 znaków
   EN: Third Kindred
   PL: Trzeci krewniacy
102. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DEPENDENT] — tekst] 권속
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_DEPENDENT].content
   limit: do 120 znaków
   EN: Kindred
   PL: Krewniacy
103. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FANG_HUNT] — tekst] 송곳니 사냥 사무소
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_FANG_HUNT].content
   limit: do 120 znaków
   EN: Fanghunt Office
   PL: Biuro Łowców Kłów
104. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FULL_STOP] — tekst] 마침표 사무소
   źródło: UnitKeyword-a1c7p1.json :: dataList[id=UnitKeyword_FULL_STOP].content
   limit: do 120 znaków
   EN: Full-Stop Office
   PL: Biuro Kropka

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c7p2
- plik gry: `UnitKeyword-a1c7p2.json`

105. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SECOND_DEPENDENT] — tekst] 제2권속
   źródło: UnitKeyword-a1c7p2.json :: dataList[id=UnitKeyword_SECOND_DEPENDENT].content
   limit: do 120 znaków
   EN: Second Kindred
   PL: Drudzy krewniacy
106. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_GA] — tekst] 가씨 가문
   źródło: UnitKeyword-a1c7p2.json :: dataList[id=UnitKeyword_FAMILY_GA].content
   limit: do 120 znaków
   EN: Jia Family
   PL: Ród Jia
107. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_GA_CANDIDATE] — tekst] 가주 후보
   źródło: UnitKeyword-a1c7p2.json :: dataList[id=UnitKeyword_FAMILY_GA_CANDIDATE].content
   limit: do 120 znaków
   EN: Family Hierarch Candidate
   PL: Kandydat na głowę rodu

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c7p3
- plik gry: `UnitKeyword-a1c7p3.json`

108. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FIRST_DEPENDENT] — tekst] 제1권속
   źródło: UnitKeyword-a1c7p3.json :: dataList[id=UnitKeyword_FIRST_DEPENDENT].content
   limit: do 120 znaków
   EN: First Kindred
   PL: Pierwsi krewniacy
109. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ABNORMALITY_EROSION] — tekst] 환상 침식
   źródło: UnitKeyword-a1c7p3.json :: dataList[id=UnitKeyword_ABNORMALITY_EROSION].content
   limit: do 120 znaków
   EN: Abnormality Corrosion
   PL: Korozja Anomalii

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c8p2
- plik gry: `UnitKeyword-a1c8p2.json`

110. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_SA] — tekst] 사씨 가문
   źródło: UnitKeyword-a1c8p2.json :: dataList[id=UnitKeyword_FAMILY_SA].content
   limit: do 120 znaków
   EN: Shi Family
   PL: Ród Shi
111. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_WANG] — tekst] 왕씨 가문
   źródło: UnitKeyword-a1c8p2.json :: dataList[id=UnitKeyword_FAMILY_WANG].content
   limit: do 120 znaków
   EN: Wang Family
   PL: Ród Wang
112. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_SEOL] — tekst] 설씨 가문
   źródło: UnitKeyword-a1c8p2.json :: dataList[id=UnitKeyword_FAMILY_SEOL].content
   limit: do 120 znaków
   EN: Xue Family
   PL: Ród Xue

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c8p3
- plik gry: `UnitKeyword-a1c8p3.json`

113. [Pojęcia bazowe i cechy jednostek [UnitKeyword_THUMB_FINGER] — tekst] 엄지
   źródło: UnitKeyword-a1c8p3.json :: dataList[id=UnitKeyword_THUMB_FINGER].content
   limit: do 120 znaków
   EN: The Thumb
   PL: Kciuk

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c9p1
- plik gry: `UnitKeyword-a1c9p1.json`

114. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SPIDER_HOUSE] — tekst] 거미집
   źródło: UnitKeyword-a1c9p1.json :: dataList[id=UnitKeyword_SPIDER_HOUSE].content
   limit: do 120 znaków
   EN: The House of Spiders
   PL: Dom Pająków
115. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LITTLE_FINGER] — tekst] 소지
   źródło: UnitKeyword-a1c9p1.json :: dataList[id=UnitKeyword_LITTLE_FINGER].content
   limit: do 120 znaków
   EN: The Pinky
   PL: Mały Palec
116. [Pojęcia bazowe i cechy jednostek [UnitKeyword_INDEX_FINGER] — tekst] 검지
   źródło: UnitKeyword-a1c9p1.json :: dataList[id=UnitKeyword_INDEX_FINGER].content
   limit: do 120 znaków
   EN: The Index
   PL: Wskaziciel
117. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FINGER] — tekst] 손가락
   źródło: UnitKeyword-a1c9p1.json :: dataList[id=UnitKeyword_FINGER].content
   limit: do 120 znaków
   EN: The Fingers
   PL: Palce

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c9p2
- plik gry: `UnitKeyword-a1c9p2.json`

118. [Pojęcia bazowe i cechy jednostek [UnitKeyword_UNIQUE_COLOR] — tekst] 특색
   źródło: UnitKeyword-a1c9p2.json :: dataList[id=UnitKeyword_UNIQUE_COLOR].content
   limit: do 120 znaków
   EN: Color Fixer
   PL: Barwni Fikserzy
119. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCD] — tekst] LCD
   źródło: UnitKeyword-a1c9p2.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCD].content
   limit: do 120 znaków
   EN: LCD
   PL: LCD

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c9p3
- plik gry: `UnitKeyword-a1c9p3.json`

120. [Pojęcia bazowe i cechy jednostek [UnitKeyword_G_CORP_FORMER] — tekst] 구 G사
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_G_CORP_FORMER].content
   limit: do 120 znaków
   EN: Old G Corp.
   PL: dawne G Corp.
121. [Pojęcia bazowe i cechy jednostek [UnitKeyword_KING_OF_ALL_COCKROACHES] — tekst] 모든 바퀴벌레의 왕
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_KING_OF_ALL_COCKROACHES].content
   limit: do 120 znaków
   EN: Lord of all Roaches
   PL: Król wszystkich karaluchów
122. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WINGS_ULTIMATEWEAPON] — tekst] 날개 결전병기
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_WINGS_ULTIMATEWEAPON].content
   limit: do 120 znaków
   EN: A Wing's Decisive Weapon
   PL: Broń ostateczna Skrzydła
123. [Pojęcia bazowe i cechy jednostek [UnitKeyword_EMPEROR_OF_PESTS] — tekst] 해충들의 황제
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_EMPEROR_OF_PESTS].content
   limit: do 120 znaków
   EN: Emperor of Pests
   PL: Cesarz szkodników
124. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ROYAL] — tekst] 왕족
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_ROYAL].content
   limit: do 120 znaków
   EN: Royalty
   PL: Ród królewski
125. [Pojęcia bazowe i cechy jednostek [UnitKeyword_HIDDEN_KEYWORD] — tekst] ???
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_HIDDEN_KEYWORD].content
   limit: do 120 znaków
   EN: ???
   PL: ???
126. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SIGN_FUTURE] — tekst] 표지 [미래]
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_SIGN_FUTURE].content
   limit: do 120 znaków
   EN: The Sign [Future]
   PL: Znak [Przyszłość]
127. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SMOKE_WAR_2ND] — tekst] 제 2차 연기전쟁
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_SMOKE_WAR_2ND].content
   limit: do 120 znaków
   EN: The Second Smoke War
   PL: Druga Wojna Dymna
128. [Pojęcia bazowe i cechy jednostek [UnitKeyword_HIDDEN_KEYWORD_2ND] — tekst] ???
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_HIDDEN_KEYWORD_2ND].content
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ABRAXAS_CHARIOT] — tekst] 아브락사스 전차
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_ABRAXAS_CHARIOT].content
   limit: do 120 znaków
   EN: Abraxas Chariot
   PL: Rydwan Abraxasa
130. [Pojęcia bazowe i cechy jednostek [UnitKeyword_HEAVENLY_KILLING_STAR] — tekst] 천살성
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_HEAVENLY_KILLING_STAR].content
   limit: do 120 znaków
   EN: Tiansha Star
   PL: Gwiazda Rzezi Niebios
131. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BIG_BROTHER_PAST] — tekst] <color=#d40000><s>큰 형님</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_BIG_BROTHER_PAST].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Great Brother</s></color>
   PL: <color=#d40000><s>Wielki Brat</s></color>
132. [Pojęcia bazowe i cechy jednostek [UnitKeyword_UNDERBOSS_FIRED] — tekst] <color=#d40000><s>언더보스</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_UNDERBOSS_FIRED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Sottocapo</s></color>
   PL: <color=#d40000><s>Underboss</s></color>
133. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SMOKE_WAR] — tekst] 연기전쟁
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_SMOKE_WAR].content
   limit: do 120 znaków
   EN: Smoke War
   PL: Wojna Dymna
134. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WAR_HERO] — tekst] 전쟁영웅
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_WAR_HERO].content
   limit: do 120 znaków
   EN: War Hero
   PL: Bohater wojenny
135. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SEVENFAMILIES_CANCELED] — tekst] <color=#d40000><s>7대 패밀리<s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_SEVENFAMILIES_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </color>
   EN: <color=#d40000><s>Le Sette Famiglie<s></color>
   PL: <color=#d40000><s>Siedem Wielkich Rodzin<s></color>
136. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MAESTRO_FORMER] — tekst] <color=#d40000><s>마에스트로<s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_MAESTRO_FORMER].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </color>
   EN: <color=#d40000><s>Maestro<s></color>
   PL: <color=#d40000><s>Maestro<s></color>

## Pojęcia bazowe i cechy jednostek: UnitKeyword-exem
- plik gry: `UnitKeyword-exem.json`

137. [Pojęcia bazowe i cechy jednostek [UnitKeyword_N_CORP_LENSMAN] — tekst] 못
   źródło: UnitKeyword-exem.json :: dataList[id=UnitKeyword_N_CORP_LENSMAN].content
   limit: do 120 znaków
   EN: Les Clous
   PL: Gwoździe
138. [Pojęcia bazowe i cechy jednostek [UnitKeyword_S_CORP] — tekst] S사
   źródło: UnitKeyword-exem.json :: dataList[id=UnitKeyword_S_CORP].content
   limit: do 120 znaków
   EN: S Corp.
   PL: S Corp.
139. [Pojęcia bazowe i cechy jednostek [UnitKeyword_S_CORP_SAL] — tekst] 살 당파
   źródło: UnitKeyword-exem.json :: dataList[id=UnitKeyword_S_CORP_SAL].content
   limit: do 120 znaków
   EN: Court Circle - Sal
   PL: Stronnictwo Ciała

## Pojęcia bazowe i cechy jednostek: UnitKeyword-pilgrimage
- plik gry: `UnitKeyword-pilgrimage.json`

140. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SEA_TERROR] — tekst] 시테러
   źródło: UnitKeyword-pilgrimage.json :: dataList[id=UnitKeyword_SEA_TERROR].content
   limit: do 120 znaków
   EN: Sea Terror
   PL: Sea Terror
141. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SEA_BORN] — tekst] 시본
   źródło: UnitKeyword-pilgrimage.json :: dataList[id=UnitKeyword_SEA_BORN].content
   limit: do 120 znaków
   EN: Seaborn
   PL: Seaborn
142. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LAST_KNIGHT] — tekst] 신탁 대행자
   źródło: UnitKeyword-pilgrimage.json :: dataList[id=UnitKeyword_LAST_KNIGHT].content
   limit: do 120 znaków
   EN: The Oracle's Proxy
   PL: Pełnomocnik wyroczni

## Pojęcia bazowe i cechy jednostek: UnitKeyword-x1p1c1
- plik gry: `UnitKeyword-x1p1c1.json`

143. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_ASSO_1] — tekst] 림버스 유치원
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_ASSO_1].content
   limit: do 120 znaków
   EN: Limbus Kindergarten
   PL: Przedszkole Limbus
144. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_ASSO_2] — tekst] 펭귄반
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_ASSO_2].content
   limit: do 120 znaków
   EN: Perky Penguins
   PL: Grupa Pingwinków
145. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_ASSO_3] — tekst] 병아리반
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_ASSO_3].content
   limit: do 120 znaków
   EN: Cheery Chickies
   PL: Grupa Kurczaczków
146. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_ASSO_4] — tekst] 코끼리반
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_ASSO_4].content
   limit: do 120 znaków
   EN: Early Elephants
   PL: Grupa Słoników
147. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_KEYWORD_1] — tekst] 바삭한 튀김용
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_KEYWORD_1].content
   limit: do 120 znaków
   EN: For Crunchy Frying
   PL: Do chrupiącego smażenia
148. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_KEYWORD_2] — tekst] 달콤한 스튜용
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_KEYWORD_2].content
   limit: do 120 znaków
   EN: For Sweet Stewing
   PL: Do słodkiego gulaszu
149. [Pojęcia bazowe i cechy jednostek [UnitKeyword_X1P1C1_KEYWORD_3] — tekst] 새콤한 조림용
   źródło: UnitKeyword-x1p1c1.json :: dataList[id=UnitKeyword_X1P1C1_KEYWORD_3].content
   limit: do 120 znaków
   EN: For Tangy Braising
   PL: Do kwaskowego duszenia

## Pojęcia bazowe i cechy jednostek: UnitKeyword
- plik gry: `UnitKeyword.json`

150. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLADE_LINEAGE] — tekst] 검계
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLADE_LINEAGE].content
   limit: do 120 znaków
   EN: Blade Lineage
   PL: Ród Ostrza
151. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_CLOUD] — tekst] 흑운회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_CLOUD].content
   limit: do 120 znaków
   EN: Kurokumo Clan
   PL: Klan Kurokumo
152. [Pojęcia bazowe i cechy jednostek [UnitKeyword_YURODIVY] — tekst] 유로지비
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_YURODIVY].content
   limit: do 120 znaków
   EN: Yurodiviye
   PL: Jurodiwi
153. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MACHINE_BOUND_ORGANISM] — tekst] 기계 융화 생명체
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MACHINE_BOUND_ORGANISM].content
   limit: do 120 znaków
   EN: Mechanical Amalgam
   PL: Istota zespolona z maszyną
154. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ON_THE_LAKE] — tekst] 호수의 존재
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_ON_THE_LAKE].content
   limit: do 120 znaków
   EN: Lake Entity
   PL: Istota z Jeziora
155. [Pojęcia bazowe i cechy jednostek [UnitKeyword_N_CORP] — tekst] N사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_N_CORP].content
   limit: do 120 znaków
   EN: N Corp.
   PL: N Corp.
156. [Pojęcia bazowe i cechy jednostek [UnitKeyword_K_CORP] — tekst] K사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_K_CORP].content
   limit: do 120 znaków
   EN: K Corp.
   PL: K Corp.
157. [Pojęcia bazowe i cechy jednostek [UnitKeyword_G_CORP] — tekst] G사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_G_CORP].content
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Pojęcia bazowe i cechy jednostek [UnitKeyword_W_CORP] — tekst] W사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_W_CORP].content
   limit: do 120 znaków
   EN: W Corp.
   PL: W Corp.
159. [Pojęcia bazowe i cechy jednostek [UnitKeyword_R_CORP] — tekst] R사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_R_CORP].content
   limit: do 120 znaków
   EN: R Corp.
   PL: R Corp.
160. [Pojęcia bazowe i cechy jednostek [UnitKeyword_T_CORP] — tekst] T사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_T_CORP].content
   limit: do 120 znaków
   EN: T Corp.
   PL: T Corp.
161. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SEVEN] — tekst] 세븐 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SEVEN].content
   limit: do 120 znaków
   EN: Seven Association
   PL: Stowarzyszenie Seven
162. [Pojęcia bazowe i cechy jednostek [UnitKeyword_CINQ] — tekst] 섕크 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_CINQ].content
   limit: do 120 znaków
   EN: Cinq Association
   PL: Stowarzyszenie Cinq
163. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ZWEI] — tekst] 츠바이 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_ZWEI].content
   limit: do 120 znaków
   EN: Zwei Association
   PL: Stowarzyszenie Zwei
164. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIU] — tekst] 리우 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIU].content
   limit: do 120 znaków
   EN: Liu Association
   PL: Stowarzyszenie Liu
165. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SHI] — tekst] 시 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SHI].content
   limit: do 120 znaków
   EN: Shi Association
   PL: Stowarzyszenie Shi
166. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DIECI] — tekst] 디에치 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DIECI].content
   limit: do 120 znaków
   EN: Dieci Association
   PL: Stowarzyszenie Dieci
167. [Pojęcia bazowe i cechy jednostek [UnitKeyword_OUFI] — tekst] 외우피 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_OUFI].content
   limit: do 120 znaków
   EN: Öufi Association
   PL: Stowarzyszenie Öufi
168. [Pojęcia bazowe i cechy jednostek [UnitKeyword_TROUBLE_SHOOTER] — tekst] 장미스패너 공방
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_TROUBLE_SHOOTER].content
   limit: do 120 znaków
   EN: Rosespanner Workshop
   PL: Warsztat Różany Klucz
169. [Pojęcia bazowe i cechy jednostek [UnitKeyword_ATL] — tekst] 기술해방연합
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_ATL].content
   limit: do 120 znaków
   EN: Technology Liberation Alliance
   PL: Sojusz Wyzwolenia Techniki
170. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MOLAR] — tekst] 어금니 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MOLAR].content
   limit: do 120 znaków
   EN: Molar Office
   PL: Biuro Trzonowiec
171. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MIDDLE_FINGER] — tekst] 중지
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MIDDLE_FINGER].content
   limit: do 120 znaków
   EN: The Middle
   PL: Środkowy Palec
172. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER] — tekst] 약지
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER].content
   limit: do 120 znaków
   EN: The Ring
   PL: Serdeczny Palec
173. [Pojęcia bazowe i cechy jednostek [UnitKeyword_PEQUOD_CREW] — tekst] 피쿼드호
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_PEQUOD_CREW].content
   limit: do 120 znaków
   EN: The Pequod
   PL: Pequod
174. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WUTHERING_HEIGHTS] — tekst] 워더링하이츠
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_WUTHERING_HEIGHTS].content
   limit: do 120 znaków
   EN: Wuthering Heights
   PL: Wuthering Heights
175. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DEAD_RABBITS] — tekst] 데드레빗츠
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DEAD_RABBITS].content
   limit: do 120 znaków
   EN: The Dead Rabbits
   PL: Dead Rabbits
176. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WILD_HUNT] — tekst] 와일드헌트
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_WILD_HUNT].content
   limit: do 120 znaków
   EN: The Wild Hunt
   PL: Wild Hunt
177. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY] — tekst] 림버스 컴퍼니
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY].content
   limit: do 120 znaków
   EN: Limbus Company
   PL: Limbus Company
178. [Pojęcia bazowe i cechy jednostek [UnitKeyword_KONG_KONG] — tekst] 콩콩이파
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_KONG_KONG].content
   limit: do 120 znaków
   EN: Tingtang Gang
   PL: Gang Tingtang
179. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MARIACHI] — tekst] 마리아치
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MARIACHI].content
   limit: do 120 znaków
   EN: Los Mariachis
   PL: Los Mariachis
180. [Pojęcia bazowe i cechy jednostek [UnitKeyword_HOOK_OFFICE] — tekst] 갈고리 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_HOOK_OFFICE].content
   limit: do 120 znaków
   EN: Hook Office
   PL: Biuro Hak
181. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DUAL_HOOK_PIRATE] — tekst] 쌍갈고리 해적단
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DUAL_HOOK_PIRATE].content
   limit: do 120 znaków
   EN: Twinhook Pirates
   PL: Piraci Dwóch Haków
182. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DAWN] — tekst] 새벽 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DAWN].content
   limit: do 120 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
183. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MULTI_CRACK] — tekst] 멀티크랙 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MULTI_CRACK].content
   limit: do 120 znaków
   EN: MultiCrack Office
   PL: Biuro MultiCrack
184. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BACKSTREET_COOK] — tekst] 료.고.파
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BACKSTREET_COOK].content
   limit: do 120 znaków
   EN: R.B.
   PL: R.P.M.
185. [Pojęcia bazowe i cechy jednostek [UnitKeyword_TIEQIU] — tekst] 철공회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_TIEQIU].content
   limit: do 120 znaków
   EN: Tieqiu Crew
   PL: Ekipa Tieqiu
186. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LINTON] — tekst] 에드가 가문
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LINTON].content
   limit: do 120 znaków
   EN: Edgar Family
   PL: Ród Edgarów
187. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LOBOTOMY_HEAD] — tekst] 로보토미 본사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LOBOTOMY_HEAD].content
   limit: do 120 znaków
   EN: Lobotomy Corp. Headquarters
   PL: Centrala Lobotomy
188. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LOBOTOMY_BRANCH] — tekst] 로보토미 지부
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LOBOTOMY_BRANCH].content
   limit: do 120 znaków
   EN: Lobotomy Corp. Branch
   PL: Filia Lobotomy
189. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FIXER] — tekst] 해결사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FIXER].content
   limit: do 120 znaków
   EN: Fixer
   PL: Fikserzy
190. [Pojęcia bazowe i cechy jednostek [UnitKeyword_CLAN] — tekst] 조직
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_CLAN].content
   limit: do 120 znaków
   EN: Syndicate
   PL: Syndykaty
191. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WHITE_PARASITE] — tekst] 백화
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_WHITE_PARASITE].content
   limit: do 120 znaków
   EN: Pallidified
   PL: Zblaknięcie
192. [Pojęcia bazowe i cechy jednostek [UnitKeyword_N_CORP_FNATIC] — tekst] N사 광신도
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_N_CORP_FNATIC].content
   limit: do 120 znaków
   EN: N Corp. Fanatic
   PL: Fanatyk N Corp.
193. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BACK_STREET] — tekst] 뒷골목
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BACK_STREET].content
   limit: do 120 znaków
   EN: The Backstreets
   PL: Zaułki
194. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DEVYAT] — tekst] 제뱌찌 협회
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DEVYAT].content
   limit: do 120 znaków
   EN: Devyat' Association
   PL: Stowarzyszenie Devyat'
195. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LA_MANCHA_LAND] — tekst] 라만차랜드
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LA_MANCHA_LAND].content
   limit: do 120 znaków
   EN: La Manchaland
   PL: La Manchaland
196. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCE] — tekst] LCE
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCE].content
   limit: do 120 znaków
   EN: LCE
   PL: LCE
197. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCC] — tekst] LCC
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCC].content
   limit: do 120 znaków
   EN: LCC
   PL: LCC
198. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCB] — tekst] LCB
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCB].content
   limit: do 120 znaków
   EN: LCB
   PL: LCB
199. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_RABBIT] — tekst] 흑수 - 묘
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_RABBIT].content
   limit: do 120 znaków
   EN: Heishou Pack - Mao Branch
   PL: Wataha Heishou - Gałąź Mao
200. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST] — tekst] 흑수
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST].content
   limit: do 120 znaków
   EN: Heishou Pack
   PL: Heishou
201. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_SNAKE] — tekst] 흑수 - 사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_SNAKE].content
   limit: do 120 znaków
   EN: Heishou Pack - Si Branch
   PL: Wataha Heishou - Gałąź Si
202. [Pojęcia bazowe i cechy jednostek [UnitKeyword_THUMB_LEVEL_CAPO_FOUR] — tekst] 카포 IIII
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_THUMB_LEVEL_CAPO_FOUR].content
   limit: do 120 znaków
   EN: Capo IIII
   PL: Capo IIII
203. [Pojęcia bazowe i cechy jednostek [UnitKeyword_THUMB_LEVEL_SOLDATO_TWO] — tekst] 솔다토 II
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_THUMB_LEVEL_SOLDATO_TWO].content
   limit: do 120 znaków
   EN: Soldato II
   PL: Soldato II
204. [Pojęcia bazowe i cechy jednostek [UnitKeyword_THUMB_LEVEL_SOLDATO_THREE] — tekst] 솔다토 III
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_THUMB_LEVEL_SOLDATO_THREE].content
   limit: do 120 znaków
   EN: Soldato III
   PL: Soldato III
205. [Pojęcia bazowe i cechy jednostek [UnitKeyword_EGO_EQUIPMENT] — tekst] E.G.O 장비
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_EGO_EQUIPMENT].content
   limit: do 120 znaków
   EN: E.G.O Gear
   PL: Ekwipunek E.G.O
206. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_CHIEF] — tekst] 흑수 필두
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_CHIEF].content
   limit: do 120 znaków
   EN: Heishou Pack Adept
   PL: Przodownik Heishou
207. [Pojęcia bazowe i cechy jednostek [UnitKeyword_H_CORP] — tekst] H사
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_H_CORP].content
   limit: do 120 znaków
   EN: H Corp.
   PL: H Corp.
208. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_GA_CANCELED] — tekst] <color=#d40000><s>가씨 가문</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FAMILY_GA_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Jia Family</s></color>
   PL: <color=#d40000><s>Ród Jia</s></color>
209. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_HORSE] — tekst] 흑수 - 오
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_HORSE].content
   limit: do 120 znaków
   EN: Heishou Pack - Wu Branch
   PL: Wataha Heishou - Gałąź Wu
210. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_CHICKEN] — tekst] 흑수 - 유
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_CHICKEN].content
   limit: do 120 znaków
   EN: Heishou Pack - You Branch
   PL: Wataha Heishou -\nGałąź You
211. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_GA_HIERARCH] — tekst] 가주
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FAMILY_GA_HIERARCH].content
   limit: do 120 znaków
   EN: Family Hierarch
   PL: Głowa rodu
212. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_CHIEF_FORMER] — tekst] <color=#d40000><s>흑수 필두</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_CHIEF_FORMER].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Heishou Pack Adept</s></color>
   PL: <color=#d40000><s>Przodownik Heishou</s></color>
213. [Pojęcia bazowe i cechy jednostek [UnitKeyword_NIGHTSTILETTO] — tekst] 밤의 송곳
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_NIGHTSTILETTO].content
   limit: do 120 znaków
   EN: Night Awls
   PL: Nocne szydło
214. [Pojęcia bazowe i cechy jednostek [UnitKeyword_JEONG_OFFICE] — tekst] 정사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_JEONG_OFFICE].content
   limit: do 120 znaków
   EN: Jeong's Office
   PL: Biuro Jeong
215. [Pojęcia bazowe i cechy jednostek [UnitKeyword_OUFI_COOP] — tekst] 협력 사무소 - 외우피
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_OUFI_COOP].content
   limit: do 120 znaków
   EN: Associate Office - Öufi
   PL: Biuro współpracujące - Öufi
216. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_SHEEP] — tekst] 흑수 - 미
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_SHEEP].content
   limit: do 120 znaków
   EN: Heishou Pack - Wei Branch
   PL: Wataha Heishou -\nGałąź Wei
217. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCA] — tekst] LCA
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCA].content
   limit: do 120 znaków
   EN: LCA
   PL: LCA
218. [Pojęcia bazowe i cechy jednostek [UnitKeyword_TRUST_AGENT] — tekst] 신탁 대행자
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_TRUST_AGENT].content
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_MAESTRO] — tekst] 마에스트로
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_MAESTRO].content
   limit: do 120 znaków
   EN: Maestro
   PL: Maestro
220. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_DOCENT] — tekst] 도슨트
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_DOCENT].content
   limit: do 120 znaków
   EN: Docent
   PL: Docent
221. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_STUDENT] — tekst] 스튜던트
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_STUDENT].content
   limit: do 120 znaków
   EN: Student
   PL: Student
222. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_FAUVISM] — tekst] 야수파
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_FAUVISM].content
   limit: do 120 znaków
   EN: School of Fauvism
   PL: Fowizm
223. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_POINTILLISM] — tekst] 점묘파
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_POINTILLISM].content
   limit: do 120 znaków
   EN: School of Pointillism
   PL: Pointylizm
224. [Pojęcia bazowe i cechy jednostek [UnitKeyword_RING_FINGER_PHYSICAL] — tekst] 신체파
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_RING_FINGER_PHYSICAL].content
   limit: do 120 znaków
   EN: School of Corporism
   PL: Korporyzm
225. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FINGER_CANCELED] — tekst] <s>손가락</s>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FINGER_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Fingers</s>
   PL: <s>Palce</s>
226. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MIDDLE_FINGER_CANCELED] — tekst] <s>중지</s>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MIDDLE_FINGER_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Middle</s>
   PL: <s>Środkowy Palec</s>
227. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SPIDER_HOUSE_CANCELED] — tekst] <s>거미집</s>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SPIDER_HOUSE_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The House of Spiders</s>
   PL: <s>Dom Pająków</s>
228. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LIMBUS_COMPANY_LCE_UNSETTLED] — tekst] LCE?
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LIMBUS_COMPANY_LCE_UNSETTLED].content
   limit: do 120 znaków
   EN: LCE?
   PL: LCE?
229. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DIHUI_STAR] — tekst] 지혜성
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DIHUI_STAR].content
   limit: do 120 znaków
   EN: Dihui Star
   PL: Gwiazda Mądrości Ziemi
230. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DIHUI_STAR_CANCELED] — tekst] <color=#d40000><s>지혜성</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DIHUI_STAR_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Dihui Star</s></color>
   PL: <color=#d40000><s>Gwiazda Mądrości Ziemi</s></color>
231. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BIG_SISTER_PAST] — tekst] <color=#d40000><s>큰 누님</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BIG_SISTER_PAST].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#d40000>, <s>, </s>, </color>
   EN: <color=#d40000><s>Great Sister</s></color>
   PL: <color=#d40000><s>Wielka Siostra</s></color>
232. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LE_KHAKI] — tekst] 르카키
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LE_KHAKI].content
   limit: do 120 znaków
   EN: Le Kaki
   PL: Le Kaki
233. [Pojęcia bazowe i cechy jednostek [UnitKeyword_WEDGE] — tekst] 쐐기 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_WEDGE].content
   limit: do 120 znaków
   EN: Wedge Office
   PL: Biuro Klin
234. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FIREPUNCH_OFFICE] — tekst] 불주먹 사무소
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FIREPUNCH_OFFICE].content
   limit: do 120 znaków
   EN: Firefist Office
   PL: Biuro Ognista Pięść

## Słowa kluczowe bitwy — BattleKeywords-BossRaid
- plik gry: `BattleKeywords-BossRaid.json` (opisy wyświetlane w dymkach pomocy podczas walki)

235. [Słowo kluczowe [FavorBuffTwth1stPhaseForUI] — nazwa] 사영 [루주]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth1stPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwth1stPhaseForUI]`
   limit: do 40 znaków
   EN: Shade of Reflection [Rouge]
   PL: Odbicie [Rouge]
236. [Słowo kluczowe [FavorBuffTwth1stPhaseForUI] — opis] - 인격의 스킬 중 <color=#f8c200>출혈 또는 특수 출혈</color>을 부여하거나 <color=#f8c200>색욕</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적이 <color=#f8c200>출혈</color>로 받는 피해량이 1.5배로 증가 (소수점 버림)\n- <color=#f8c200>완전 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth1stPhaseForUI].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' Attack Skills that are <color=#f8c200>Lust Skills</color> or <color=#f8c200>Skills that inflict Bleed or 'Unique Bleed'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- Enemies take x1.5 damage from <color=#f8c200>Bleed</color> (rounded down)\n- Upon <color=#f8c200>A-Reson.</color>, gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for A-Reson. (2 times per turn)
   PL: - Ataki Tożsamości nakładające <color=#f8c200>Krwawienie lub specjalne Krwawienie</color> lub typu <color=#f8c200>Żądza</color>: obrażenia +25% (E.G.O: +100%)\n- Obrażenia otrzymywane przez wrogów od <color=#f8c200>Krwawienia</color> rosną 1,5-krotnie (z zaokrągleniem w dół)\n- Przy <color=#f8c200>pełnym rezonansie</color> +1 zasób E.G.O tego typu i 1 losowy z najrzadszych (2 razy na turę)
237. [Słowo kluczowe [FavorBuffTwth2ndPhaseForUI] — nazwa] 사영 [블뢰]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth2ndPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwth2ndPhaseForUI]`
   limit: do 40 znaków
   EN: Shade of Reflection [Bleu]
   PL: Odbicie [Bleu]
238. [Słowo kluczowe [FavorBuffTwth2ndPhaseForUI] — opis] - 인격의 스킬 중 <color=#f8c200>침잠 또는 특수 침잠</color>을 부여하거나 <color=#f8c200>우울</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 턴 시작 시, <color=#f8c200>패닉 상태</color>인 적이 취약 3 얻음\n- <color=#f8c200>손가락 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth2ndPhaseForUI].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gloom Skills</color> or <color=#f8c200>Skills that inflict Sinking or 'Unique Sinking'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- Turn Start: Enemies in <color=#f8c200>Panic</color> gain 3 Fragile\n- <color=#f8c200>The Finger-faction Identities</color> deal +15% damage to and take -15% damage from enemies
   PL: - Ataki Tożsamości nakładające <color=#f8c200>Zatonięcie lub specjalne Zatonięcie</color> lub typu <color=#f8c200>Przygnębienie</color>: obrażenia +25% (E.G.O: +100%)\n- Na początku tury wrogowie w <color=#f8c200>stanie Paniki</color> zyskują Podatność 3\n- Tożsamości <color=#f8c200>należące do Palców</color>: zadawane wrogom obrażenia +15%, otrzymywane obrażenia -15%
239. [Słowo kluczowe [FavorBuffTwthHardForUI] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHardForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthHardForUI]`
   limit: do 40 znaków
   EN: Tribulation
   PL: Trudy
240. [Słowo kluczowe [FavorBuffTwthHardForUI] — opis] - <color=#ff0000>최대 체력</color> +25%\n- 스킬로 부여하는 <color=#ff0000>출혈 위력, 침잠 위력, 찢긴 색채 [루주], 찢긴 색채 [블뢰]</color> 부여량 +1\n- 대상에게 <color=#ff0000>강렬한 색채</color>가 있으면, 합 위력 +2, 기본 위력 +1\n- [2페이즈 전용] ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’를 사용하는 턴 시작 시, <color=#ff0000>강렬한 색채</color>를 보유한 수감자 1명당 <color=#ff0000>정신력 10 회복</color> (최대 30)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHardForUI].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +25%\n- Skills inflict +1 more <color=#ff0000>Bleed Potency, Sinking Potency, Mauled Color [Rouge], and Mauled Color [Bleu]</color>\n- If target has <color=#ff0000>Palette Vibrante</color>, Clash Power +2 and Base Power +1\n- [Phase 2 exclusive effect] Turn Start: If this unit will use "Burst Forth the Pulsing Crimson under Your Skin" this turn, <color=#ff0000>heal 10 SP on self</color> for every Sinner that has <color=#ff0000>Palette Vibrante</color> (max 30 SP)
   PL: - <color=#ff0000>Maks. HP</color> +25%\n- Umiejętności nakładają: <color=#ff0000>moc Krwawienia, moc Zatonięcia, Rozdarta Barwa [Rouge], Rozdarta Barwa [Bleu]</color> +1\n- Cel z <color=#ff0000>Palette Vibrante</color>: siła starcia +2, moc bazowa +1\n- [Tylko faza 2] Na początku tury, w której używana jest umiejętność ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’, za każdego Grzesznika z efektem <color=#ff0000>Palette Vibrante</color> <color=#ff0000>odzyskuje 10 pkt Poczytalności</color> (maks. 30)
241. [Słowo kluczowe [FavorBuffTwth] — nazwa] 사영 [루주]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwth]`
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Słowo kluczowe [FavorBuffTwth] — opis] - 출혈 또는 특수 출혈을 부여하거나 색욕 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 완전 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Attack Skills that are Lust Skills or Skills that inflict Bleed or 'Unique Bleed' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- Upon A-Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for A-Reson. (2 times per turn)
   PL: - Ataki Tożsamości nakładające Krwawienie lub specjalne Krwawienie lub typu Żądza: obrażenia +25% (E.G.O: +100%)\n- Przy pełnym rezonansie +1 zasób E.G.O tego typu i 1 losowy z najrzadszych (2 razy na turę)
243. [Słowo kluczowe [FavorBuffTwth] — podsumowanie] 출혈, 특수 출혈, 색욕 속성 스킬 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwth].summary
   limit: do 120 znaków
   EN: Bleed Skills, 'Unique Bleed' Skills, and Lust Skills deal more damage
   PL: Krwawienie, specjalne Krwawienie, Żądza: większe obrażenia umiejętności
244. [Słowo kluczowe [FavorBuffTwthEnemy] — nazwa] 사영 [루주]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemy].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthEnemy]`
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Słowo kluczowe [FavorBuffTwthEnemy] — opis] - 출혈로 받는 피해량이 1.5배로 증가 (소수점 버림)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemy].desc
   limit: do 120 znaków
   EN: - Take x1.5 damage from Bleed (rounded down)
   PL: - Obrażenia od Krwawienia rosną 1,5-krotnie (z zaokrągleniem w dół)
246. [Słowo kluczowe [FavorBuffTwthEnemy] — podsumowanie] 출혈로 받는 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemy].summary
   limit: do 120 znaków
   EN: Take more damage from Bleed
   PL: Większe obrażenia otrzymywane od Krwawienia
247. [Słowo kluczowe [FavorBuffTwthTwo] — nazwa] 사영 [블뢰]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthTwo]`
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Słowo kluczowe [FavorBuffTwthTwo] — opis] - 침잠 또는 특수 침잠을 부여하거나 우울 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 손가락 소속 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthTwo].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Attack Skills that are Gloom Skills or Skills that inflict Sinking or 'Unique Sinking' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- The Finger-faction Identities deal +15% damage to and take -15% damage from enemies
   PL: - Ataki Tożsamości nakładające Zatonięcie lub specjalne Zatonięcie lub typu Przygnębienie: obrażenia +25% (E.G.O: +100%)\n- Tożsamości należące do Palców: zadawane wrogom obrażenia +15%, otrzymywane obrażenia -15%
249. [Słowo kluczowe [FavorBuffTwthTwo] — podsumowanie] 침잠, 특수 침잠, 우울 속성 스킬 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthTwo].summary
   limit: do 120 znaków
   EN: Sinking Skills, 'Unique Sinking' Skills, and Gloom Skills deal more damage
   PL: Zatonięcie, specjalne Zatonięcie, Przygnębienie: większe obrażenia umiejętności
250. [Słowo kluczowe [FavorBuffTwthEnemyTwo] — nazwa] 사영 [블뢰]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemyTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthEnemyTwo]`
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Słowo kluczowe [FavorBuffTwthEnemyTwo] — opis] - 턴 시작 시, 패닉 상태면 취약 3 얻음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemyTwo].desc
   limit: do 120 znaków
   EN: - Turn Start: When Panicked, gain 3 Fragile
   PL: - Na początku tury w stanie Paniki zyskuje Podatność 3
252. [Słowo kluczowe [FavorBuffTwthEnemyTwo] — podsumowanie] 패닉 상태면 취약 얻음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthEnemyTwo].summary
   limit: do 120 znaków
   EN: When Panicked, gain Fragile
   PL: W stanie Paniki zyskuje Podatność
253. [Słowo kluczowe [FavorBuffTwthHard] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHard].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthHard]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Słowo kluczowe [FavorBuffTwthHard] — opis] - 최대 체력 +25%\n- 스킬로 부여하는 출혈 위력, 침잠 위력, 찢긴 색채 [루주], 찢긴 색채 [블뢰] 부여량 +1\n- 대상에게 강렬한 색채가 있으면, 합 위력 +2, 기본 위력 +1
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHard].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- Skills inflict +1 more Bleed Potency, Sinking Potency, Mauled Color [Rouge], and Mauled Color [Bleu]\n- If target has Palette Vibrante, Clash Power +2 and Base Power +1
   PL: - Maks. HP +25%\n- Umiejętności nakładają: moc Krwawienia, moc Zatonięcia, Rozdarta Barwa [Rouge], Rozdarta Barwa [Bleu] +1\n- Cel z Palette Vibrante: siła starcia +2, moc bazowa +1
255. [Słowo kluczowe [FavorBuffTwthHard] — podsumowanie] 출혈 위력, 침잠 위력, 찢긴 색채 부여량 증가\n대상에게 강렬한 색채가 있으면 합 위력, 기본 위력이 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHard].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict more Bleed Potency, Sinking Potency, and Mauled Color\nIf target has Palette Vibrante, gain Clash Power and Base Power
   PL: Większe nakładanie mocy Krwawienia, mocy Zatonięcia i Rozdartej Barwy\nJeśli cel ma efekt Palette Vibrante, rosną siła starcia i moc bazowa
256. [Słowo kluczowe [FavorBuffTwthHardTwo] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHardTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffTwthHardTwo]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Słowo kluczowe [FavorBuffTwthHardTwo] — opis] - 최대 체력 +25%\n- 스킬로 부여하는 출혈 위력, 침잠 위력, 찢긴 색채 [루주], 찢긴 색채 [블뢰] 부여량 +1\n- 대상에게 강렬한 색채가 있으면, 합 위력 +2, 기본 위력 +1\n- [2페이즈 전용] ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’를 사용하는 턴 시작 시, 강렬한 색채를 보유한 수감자 1명당 정신력 10 회복 (최대 30)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHardTwo].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- Skills inflict +1 more Bleed Potency, Sinking Potency, Mauled Color [Rouge], and Mauled Color [Bleu]\n- If target has Palette Vibrante, Clash Power +2 and Base Power +1\n- [Phase 2 exclusive effect] Turn Start: If this unit will use "Burst Forth the Pulsing Crimson under Your Skin" this turn, heal 10 SP on self for every Sinner that has Palette Vibrante (max 30 SP)
   PL: - Maks. HP +25%\n- Umiejętności nakładają: moc Krwawienia, moc Zatonięcia, Rozdarta Barwa [Rouge], Rozdarta Barwa [Bleu] +1\n- Cel z Palette Vibrante: siła starcia +2, moc bazowa +1\n- [Tylko faza 2] Na początku tury, w której używana jest umiejętność ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’, za każdego Grzesznika z efektem Palette Vibrante odzyskuje 10 pkt Poczytalności (maks. 30)
258. [Słowo kluczowe [FavorBuffTwthHardTwo] — podsumowanie] 출혈 위력, 침잠 위력, 찢긴 색채 부여량 증가\n대상에게 강렬한 색채가 있으면 합 위력, 기본 위력이 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffTwthHardTwo].summary
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Słowo kluczowe [FavorBuff5001FirstPhaseForUI] — nazwa] 사영 [중지]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001FirstPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001FirstPhaseForUI]`
   limit: do 50 znaków
   EN: Shade of Reflection [The Middle]
   PL: Odbicie [Środkowy Palec]
260. [Słowo kluczowe [FavorBuff5001FirstPhaseForUI] — opis] - 스테이지 시작 시 <color=#f8c200>중지 소속</color> 인격이 4명 이상 출전한 상태면, 리카르도의 첫 번째, 두 번째 <color=#f8c200>패턴이 변경</color>되며, <color=#f8c200>모든 E.G.O 자원을 2개씩 얻음</color>\n- <color=#f8c200>수비 스킬을 장착</color>한 인격에게는 리카르도의 스킬 효과로 <color=#f8c200>마비가 부여되지 않음</color>\n- 인격의 스킬 중 <color=#f8c200>출혈 또는 특수 출혈</color>을 부여하거나 <color=#f8c200>질투</color> 속성에 해당하는 공격 스킬의 피해량 +30% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001FirstPhaseForUI].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - Encounter Start: If 4+ <color=#f8c200>The Middle-faction</color> Identities are on the field, activate the following effects:\n · Ricardo's first and second <color=#f8c200>patterns change</color>\n · <color=#f8c200>Gain 2 E.G.O Resources for all Affinities</color>\n- Ricardo's Skill effects <color=#f8c200>do not inflict Paralyze</color> on Identities that have <color=#f8c200>equipped Defense Skills</color>\n- The Identities' Attack Skills that are <color=#f8c200>Envy</color> Skills or Skills that inflict <color=#f8c200>Bleed or 'Unique Bleed'</color> deal +30% damage (for E.G.O Skills, deal +100% damage instead)\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>
   PL: - Gdy na starcie jest 4+ Tożsamości <color=#f8c200>należące do Środkowego Palca</color>: zmiana <color=#f8c200>wzorców działania</color> 1. i 2. Ricarda, a ponadto <color=#f8c200>zyskuje po 2 wszystkie zasoby E.G.O</color>\n- Na Tożsamości z <color=#f8c200>wyposażoną umiejętnością obronną</color> efekty umiejętności Ricarda <color=#f8c200>nie nakładają Paraliżu</color>\n- Ataki Tożsamości nakładające <color=#f8c200>Krwawienie lub specjalne Krwawienie</color> lub typu <color=#f8c200>Zazdrość</color>: obrażenia +30% (E.G.O: +100%)\n- Gdy na starcie walki jest <color=#f8c200>pełny rezonans</color>, 4 razy <color=#f8c200>+1 zasób E.G.O</color> najrzadszego typu
261. [Słowo kluczowe [FavorBuff5001SecondPhaseForUI] — nazwa] 사영 [급습]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001SecondPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001SecondPhaseForUI]`
   limit: do 50 znaków
   EN: Shade of Reflection [Ambuscade]
   PL: Odbicie [Zasadzka]
262. [Słowo kluczowe [FavorBuff5001SecondPhaseForUI] — opis] - 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- <color=#f8c200>H사 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -30%\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>\n- 리카르도가 <color=#f8c200>흐트러짐 상태</color>일 때 공격자의 속도가 더 빠르면, (속도 차이 x 2)% 만큼 <color=#f8c200>받는 피해량이 증가</color> (최대 20%)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001SecondPhaseForUI].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gluttony</color> Skills or Skills that inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- <color=#f8c200>H Corp.</color> Identities deal +15% damage and take -30% damage\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>\n- If the attacker's Speed is faster than Ricardo's when he is <color=#f8c200>Staggered</color>, Ricardo takes <color=#f8c200>+(Speed difference x 2)% damage</color> (max 20%)
   PL: - Ataki Tożsamości nakładające <color=#f8c200>Rozerwanie</color> lub typu <color=#f8c200>Obżarstwo</color>: obrażenia +25% (E.G.O: +100%)\n- Tożsamości <color=#f8c200>należące do H Corp.</color>: zadawane wrogom obrażenia +15%, otrzymywane obrażenia -30%\n- Gdy na starcie walki jest <color=#f8c200>pełny rezonans</color>, 4 razy <color=#f8c200>+1 zasób E.G.O</color> najrzadszego typu\n- Gdy Ricardo jest w <color=#f8c200>stanie przełamania</color>, a atakujący szybszy, <color=#f8c200>otrzymywane obrażenia rosną</color> o (różnica szybkości x 2)% (maks. 20%)
263. [Słowo kluczowe [FavorBuff5001HardForUI] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001HardForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001HardForUI]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Słowo kluczowe [FavorBuff5001HardForUI] — opis] - <color=#ff0000>최대 체력</color> +25%\n- 스킬로 가하는 피해량 +20%\n- [2페이즈 전용]\n · 리카르도와 아우들의 정신력이 0 미만으로 감소하지 않음\n · 턴 시작시 이전 턴에 리카르도를 공격한 모든 적에게 [장부에 적힘] 2 부여
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001HardForUI].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +25%\n- Skills deal +20% damage\n- [Phase 2 Exclusive Effect]\n · Ricardo and his Siblings' SP do not fall below 0\n · Turn Start: Inflict 2 "Written in the Book" on all enemies that attacked Ricardo in the previous turn
   PL: - <color=#ff0000>Maks. HP</color> +25%\n- Obrażenia umiejętności +20%\n- [Tylko faza 2]\n · Poczytalność Ricarda i jego młodszego rodzeństwa nie spada poniżej 0\n · Na początku tury nakłada na wszystkich wrogów, którzy atakowali Ricarda w poprzedniej turze: [Zapis w Księdze] 2
265. [Słowo kluczowe [FavorBuff5001AllyFirst] — nazwa] 사영 [중지]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyFirst].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001AllyFirst]`
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Słowo kluczowe [FavorBuff5001AllyFirst] — opis] - 스테이지 시작 시 <color=#f8c200>중지 소속</color> 인격이 4명 이상 출전한 상태면, 모든 E.G.O 자원을 2개씩 얻음\n- 인격의 스킬 중 <color=#f8c200>출혈 또는 특수 출혈</color>을 부여하거나 <color=#f8c200>질투</color> 속성에 해당하는 공격 스킬의 피해량 +30% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 E.G.O 자원 1개를 4회 획득
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyFirst].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - Encounter Start: If 4+ <color=#f8c200>The Middle-faction</color> Identities are on the field, gain 2 E.G.O Resources for all Affinities\n- Attack Skills that are <color=#f8c200>Envy</color> Skills or Skills that inflict <color=#f8c200>Bleed or 'Unique Bleed'</color> deal +30% damage (for E.G.O Skills, deal +100% damage instead)\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>
   PL: - Gdy na starcie jest 4+ Tożsamości <color=#f8c200>należące do Środkowego Palca</color>, zyskuje po 2 wszystkie zasoby E.G.O\n- Ataki Tożsamości nakładające <color=#f8c200>Krwawienie lub specjalne Krwawienie</color> lub typu <color=#f8c200>Zazdrość</color>: obrażenia +30% (E.G.O: +100%)\n- Gdy na starcie walki jest <color=#f8c200>pełny rezonans</color>, 4 razy +1 zasób E.G.O najrzadszego typu
267. [Słowo kluczowe [FavorBuff5001AllyFirst] — podsumowanie] 출혈 스킬 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyFirst].summary
   limit: do 120 znaków
   EN: Bleed Skills deal more damage
   PL: Większe obrażenia umiejętności Krwawienia
268. [Słowo kluczowe [FavorBuff5001EnemyFirst] — nazwa] 사영 [중지]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemyFirst].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001EnemyFirst]`
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Słowo kluczowe [FavorBuff5001EnemyFirst] — opis] - 스테이지 시작 시 <color=#f8c200>중지 소속</color> 인격이 4명 이상 출전한 상태면, 리카르도의 첫 번째, 두 번째 <color=#f8c200>패턴이 변경</color>됨\n- <color=#f8c200>수비 스킬을 장착</color>한 인격에게는 리카르도의 스킬 효과로 <color=#f8c200>마비가 부여되지 않음</color>
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemyFirst].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - Encounter Start: If 4+ <color=#f8c200>The Middle-faction</color> Identities are on the field, Ricardo's first and second <color=#f8c200>patterns change</color>\n- Ricardo's Skill effects <color=#f8c200>do not inflict Paralyze</color> on Identities that have <color=#f8c200>equipped Defense Skills</color>
   PL: - Gdy na starcie jest 4+ Tożsamości <color=#f8c200>należące do Środkowego Palca</color>: zmiana <color=#f8c200>wzorców działania</color> 1. i 2. Ricarda\n- Na Tożsamości z <color=#f8c200>wyposażoną umiejętnością obronną</color> efekty umiejętności Ricarda <color=#f8c200>nie nakładają Paraliżu</color>
270. [Słowo kluczowe [FavorBuff5001EnemyFirst] — podsumowanie] 수비 스킬 장착 인격에게는 마비를 부여하지 않음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemyFirst].summary
   limit: do 120 znaków
   EN: Does not inflict Paralyze on Identities that have equipped Defense Skills
   PL: Nie nakłada Paraliżu na Tożsamości z umiejętnością obronną
271. [Słowo kluczowe [FavorBuff5001AllyTwo] — nazwa] 사영 [급습]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001AllyTwo]`
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Słowo kluczowe [FavorBuff5001AllyTwo] — opis] - 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당하는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- <color=#f8c200>H사 소속</color> 인격이 적에게 가하는 피해량 +15%, 받는 피해량 -30%\n- 전투 시작 시 <color=#f8c200>완전 공명</color>이 발동했으면, 가장 수량이 적은 속성의 <color=#f8c200>E.G.O 자원 1개를 4회 획득</color>
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyTwo].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' Attack Skills that are <color=#f8c200>Gluttony</color> Skills or Skills that inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- <color=#f8c200>H Corp.</color> Identities deal +15% damage and take -30% damage\n- Combat Start: Upon <color=#f8c200>A-Reson.</color>, gain <color=#f8c200>1 least-owned E.G.O resource 4 times</color>
   PL: - Ataki Tożsamości nakładające <color=#f8c200>Rozerwanie</color> lub typu <color=#f8c200>Obżarstwo</color>: obrażenia +25% (E.G.O: +100%)\n- Tożsamości <color=#f8c200>należące do H Corp.</color>: zadawane wrogom obrażenia +15%, otrzymywane obrażenia -30%\n- Gdy na starcie walki jest <color=#f8c200>pełny rezonans</color>, 4 razy <color=#f8c200>+1 zasób E.G.O</color> najrzadszego typu
273. [Słowo kluczowe [FavorBuff5001AllyTwo] — podsumowanie] 탐식 스킬 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001AllyTwo].summary
   limit: do 120 znaków
   EN: Gluttony Skills deal more damage
   PL: Większe obrażenia umiejętności Obżarstwa
274. [Słowo kluczowe [FavorBuff5001EnemySecond] — nazwa] 사영 [급습]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemySecond].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001EnemySecond]`
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Słowo kluczowe [FavorBuff5001EnemySecond] — opis] - 리카르도가 <color=#f8c200>흐트러짐 상태</color>일 때 공격자의 속도가 더 빠르면, (속도 차이 x 2)% 만큼 받는 <color=#f8c200>피해량이 증가</color> (최대 20%)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemySecond].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: - If the attacker's Speed is faster than Ricardo's when he is <color=#f8c200>Staggered</color>, Ricardo takes <color=#f8c200>+(Speed difference x 2)% damage</color> (max 20%)
   PL: - Gdy Ricardo jest w <color=#f8c200>stanie przełamania</color>, a atakujący szybszy, otrzymywane <color=#f8c200>obrażenia rosną</color> o (różnica szybkości x 2)% (maks. 20%)
276. [Słowo kluczowe [FavorBuff5001EnemySecond] — podsumowanie] 속도 차이에 비례하여 피해량 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001EnemySecond].summary
   limit: do 120 znaków
   EN: Take more damage based on Speed difference
   PL: Obrażenia rosną proporcjonalnie do różnicy szybkości
277. [Słowo kluczowe [FavorBuff5001Hard] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001Hard].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001Hard]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Słowo kluczowe [FavorBuff5001Hard] — opis] - <color=#ff0000>최대 체력</color> +25%\n- 스킬로 가하는 피해량 +20%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001Hard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +25%\n- Skills deal +20% damage
   PL: - <color=#ff0000>Maks. HP</color> +25%\n- Obrażenia umiejętności +20%
279. [Słowo kluczowe [FavorBuff5001Hard] — podsumowanie] Hard 난이도 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001Hard].summary
   limit: do 120 znaków
   EN: Hard Difficulty Tribulation
   PL: Trudy na poziomie Hard
280. [Słowo kluczowe [FavorBuff5001HardTwo] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001HardTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5001HardTwo]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Słowo kluczowe [FavorBuff5001HardTwo] — opis] - <color=#ff0000>최대 체력</color> +25%\n- 스킬로 가하는 피해량 +20%\n- [2페이즈 전용]\n · 리카르도와 아우들의 정신력이 0 미만으로 감소하지 않음\n · 턴 시작시 이전 턴에 리카르도를 공격한 모든 적에게 [장부에 적힘] 2 부여
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001HardTwo].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Słowo kluczowe [FavorBuff5001HardTwo] — podsumowanie] Hard 난이도 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5001HardTwo].summary
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Słowo kluczowe [RicardoBookRaid] — nazwa] 장부에 적힘
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoBookRaid].name
   kontekst: identyfikator tagu w tekstach: `[RicardoBookRaid]`
   limit: do 40 znaków
   EN: Written in the Book
   PL: Zapis w Księdze
284. [Słowo kluczowe [RicardoBookRaid] — opis] 최댓값 : 30\n수치당 받는 피해량 +3%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoBookRaid].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 30\nTake +3% damage for every Stack
   PL: Maks. wartość : 30\nOtrzymywane obrażenia +3% za każdy punkt wartości
285. [Słowo kluczowe [RicardoTattooRaid] — nazwa] 원한 문신
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoTattooRaid].name
   kontekst: identyfikator tagu w tekstach: `[RicardoTattooRaid]`
   limit: do 40 znaków
   EN: Vengeance Tattoo
   PL: Tatuaż Zemsty
286. [Słowo kluczowe [RicardoTattooRaid] — opis] 최댓값 : 300\n수치 10당 자신의 스킬 공격 레벨 +1
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoTattooRaid].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 300\nSkills gain Offense Level +1 for every 10 Stack
   PL: Maks. wartość : 300\nPoziom ataku własnych umiejętności +1 za każde 10 punktów wartości
287. [Słowo kluczowe [RicardoJokeRaid] — nazwa] 형님의 시험
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoJokeRaid].name
   kontekst: identyfikator tagu w tekstach: `[RicardoJokeRaid]`
   limit: do 40 znaków
   EN: Test of the Big Brother
   PL: Próba Starszego Brata
288. [Słowo kluczowe [RicardoJokeRaid] — opis] 턴 종료시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 2배로 받음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=RicardoJokeRaid].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 1 Stack\nWhile this effect is active, double damage taken from Skills, and double the amount of Stagger threshold raised from Tremor Burst
   PL: Na koniec tury maleje o 1\nDopóki trwa ten efekt, obrażenia od umiejętności i obrażenia przełamania od Wybuchu Drżenia są podwojone
289. [Słowo kluczowe [FavorBuff5012AllyOne] — nazwa] 사영 [곰 사냥]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012AllyOne]`
   limit: do 50 znaków
   EN: Shade of Reflection [Bearhunt]
   PL: Odbicie [Polowanie na Niedźwiedzia]
290. [Słowo kluczowe [FavorBuff5012AllyOne] — opis] - 인격의 스킬 중 화상, 특수 화상을 부여하거나 분노 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 진동 폭발로 흐트러짐 손상을 줄 때 대신 분노 피해를 줌\n· 위 효과로 분노 피해를 줄 때 보호막에 입히는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The Identities' Attack Skills that are Wrath Skills or Skills that inflict Burn or 'Unique Burn' deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via Tremor Burst against enemy Shield, deal Wrath damage instead\n· When dealing Wrath damage via the above effect, deal +50% damage against Shield (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Ataki Tożsamości nakładające Oparzenie, specjalne Oparzenie lub typu Gniew: obrażenia +25% (E.G.O: +100%)\n- Gdy Wybuch Drżenia zadawałby obrażenia przełamania Tarczy wroga, zadaje zamiast nich obrażenia od Gniewu\n· Przy zadawaniu tych obrażeń od Gniewu obrażenia zadawane Tarczy +50% (z zaokrągleniem w dół)\n- Przy rezonansie grzechu +1 zasób E.G.O tego typu i 1 losowy z najrzadszych (2 razy na turę)
291. [Słowo kluczowe [FavorBuff5012AllyOne] — podsumowanie] 화상 스킬 피해량 증가, 흐트러짐 손상으로 분노 피해
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyOne].summary
   limit: do 130 znaków
   EN: Burn Skills and 'Unique Burn' Skills deal more damage; raising Stagger threshold deals Wrath damage
   PL: Większe obrażenia umiejętności Oparzenia; obrażenia od Gniewu zamiast obrażeń przełamania
292. [Słowo kluczowe [FavorBuff5012EnemyOne] — nazwa] 사영 [곰 사냥]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012EnemyOne].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012EnemyOne]`
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Słowo kluczowe [FavorBuff5012EnemyOne] — opis] - 화상 및 특수 화상 피해를 입을 때 보호막이 받는 피해량 +50% (소수점 버림)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012EnemyOne].desc
   limit: do 120 znaków
   EN: - Shield takes +50% damage from Burn and 'Unique Burn' (rounded down)
   PL: - Przy obrażeniach od Oparzenia i specjalnego Oparzenia obrażenia zadawane Tarczy +50% (z zaokrągleniem w dół)
294. [Słowo kluczowe [FavorBuff5012AllyTwo] — nazwa] 사영 [범 사냥]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012AllyTwo]`
   limit: do 50 znaków
   EN: Shade of Reflection [Tigerhunt]
   PL: Odbicie [Polowanie na Tygrysa]
295. [Słowo kluczowe [FavorBuff5012AllyTwo] — opis] - 인격의 스킬 중 호흡 위력 또는 호흡 횟수를 부여하거나 획득하거나 소모하는 효과가 있는 공격 스킬 또는 오만 속성 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 오만 속성 스킬 사용 시 해당 스킬 등급에 해당하는 호흡 위력을 얻고, 호흡 횟수 2 증가 (수감자당 턴당 2회, E.G.O 스킬은 3등급으로 취급함)\n- 검계 소속 인격이면, 아래 효과 적용\n· 맨 앞의 흐트러짐 구간 1개 제거\n· 최종 위력 +2\n· 적에게 가하는 피해량 +30%, 받는 피해량 -15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyTwo].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The Identities' Attack Skills that are Pride Skills, or Attack Skills that apply, gain, or consume Poise deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When using Pride Skills, gain (Skill's Rank) Poise Potency and +2 Poise Count (2 times per turn per Sinner; E.G.O Skills are considered Skill 3 for this purpose)\n- For Blade Lineage Identities, apply the following effects:\n· Remove this unit's first Stagger Threshold\n· Final Power +2\n· Deal +30% damage to and take -15% damage from enemies
   PL: - Obrażenia umiejętności ataku Tożsamości, które nakładają, zyskują lub zużywają moc albo licznik Oddechu, lub są typu Pycha, +25% (E.G.O: zamiast tego +100%)\n- Przy użyciu umiejętności typu Pycha zyskuje moc Oddechu równą stopniowi umiejętności, a licznik Oddechu rośnie o 2 (2 razy na turę na Grzesznika; umiejętności E.G.O liczą się jako stopień 3)\n- Dla Tożsamości z Rodu Ostrza działają dodatkowo:\n· Usuwa 1 najbliższy próg przełamania\n· Moc końcowa +2\n· Zadawane wrogom obrażenia +30%, otrzymywane obrażenia -15%
296. [Słowo kluczowe [FavorBuff5012AllyTwo] — podsumowanie] 호흡 스킬 또는 오만 스킬 피해량 증가, 오만 속성일 시 호흡 얻음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyTwo].summary
   limit: do 120 znaków
   EN: Poise Skills and Pride Skills deal more damage; gain Poise when using Pride Skills
   PL: Większe obrażenia umiejętności Oddechu i Pychy; przy typie Pycha zyskuje Oddech
297. [Słowo kluczowe [FavorBuff5012HardOne] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardOne].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012HardOne]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Słowo kluczowe [FavorBuff5012HardOne] — opis] - 최대 체력 +25%\n- 정신력이 0 미만으로 감소하지 않음\n- [임경업 전용 효과] ‘본국검[살] - 가다듬기’, ‘본국검[살] - 벼리기’ 사용 시 자신의 호흡 횟수가 5 이하면, 자신의 호흡 횟수 2 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardOne].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- SP does not drop below 0\n- [Im Gyeong-eop Exclusive Effect] When using "Sword of the Homeland [Sal] - Reassume Stance" and "Sword of the Homeland [Sal] - Swordhoning", if this unit is at 5 or fewer Poise Count, gain +2 Poise Count
   PL: - Maks. HP +25%\n- Poczytalność nie spada poniżej 0\n- [Efekt tylko dla Im Gyeong-eop] Przy użyciu ‘Ojczysty miecz [Sal] - Powrót do postawy’ lub ‘Ojczysty miecz [Sal] - Hartowanie’, jeśli licznik Oddechu wynosi 5 lub mniej, własny licznik Oddechu rośnie o 2
299. [Słowo kluczowe [FavorBuff5012HardTwo] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012HardTwo]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Słowo kluczowe [FavorBuff5012HardTwo] — opis] - 최대 체력 +25%\n- 정신력이 0 미만으로 감소하지 않음\n- [임경업 전용 효과] ‘본국검[살] - 가다듬기’, ‘본국검[살] - 벼리기’ 사용 시 자신의 호흡 횟수가 5 이하면, 자신의 호흡 횟수 2 증가\n- [2페이즈 전용 효과] ‘본국검술[살] - 태세 변경’ 패시브의 효과로 본국검술[살]이 5로 초기화 될 때, 자신의 본국태세에 따라 본국검술[살] 2을 추가로 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardTwo].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- SP does not drop below 0\n- [Im Gyeong-eop Exclusive Effect] When using "Sword of the Homeland [Sal] - Reassume Stance" and "Sword of the Homeland [Sal] - Swordhoning", if this unit is at 5 or fewer Poise Count, gain +2 Poise Count\n- [Phase 2 Exclusive Effect] When Swordplay of the Homeland [Sal] resets to 5 due to the effects of "Swordplay of the Homeland [Sal] - Shift Battleform" Passive, gain or lose 2 Swordplay of the Homeland [Sal] Stack based on Battleform of the Homeland on self\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Maks. HP +25%\n- Poczytalność nie spada poniżej 0\n- [Efekt tylko dla Im Gyeong-eop] Przy użyciu ‘Ojczysty miecz [Sal] - Powrót do postawy’ lub ‘Ojczysty miecz [Sal] - Hartowanie’, jeśli licznik Oddechu wynosi 5 lub mniej, własny licznik Oddechu rośnie o 2\n- [Efekt tylko w fazie 2] Gdy efekt pasywki ‘Ojczysta szermierka [Sal] - Zmiana postawy’ przywraca Ojczystą szermierkę [Sal] do 5, zależnie od własnej ojczystej postawy dodatkowo zyskuje lub traci 2 punkty Ojczystej szermierki [Sal]\n· Ojczysta postawa - Polowanie na niedźwiedzia: zyskuje\n· Ojczysta postawa - Polowanie na tygrysa: traci
301. [Słowo kluczowe [FavorBuff5012AllyOneForUI] — nazwa] 사영 [곰 사냥]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyOneForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012AllyOneForUI]`
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Słowo kluczowe [FavorBuff5012AllyOneForUI] — opis] - 인격의 스킬 중 <color=#f8c200>화상, 특수 화상을 부여하거나 분노 속성</color>에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 적의 보호막에 <color=#f8c200>진동 폭발</color>로 흐트러짐 손상을 줄 때 대신 <color=#f8c200>분노 피해</color>를 줌\n· 위 효과로 <color=#f8c200>분노 피해</color>를 주거나 대상이 <color=#f8c200>화상 및 특수 화상</color> 피해를 입을 때 <color=#f8c200>보호막</color>이 받는 피해량 +50% (소수점 버림)\n- 죄악 공명 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyOneForUI].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' Attack Skills that are <color=#f8c200>Wrath Skills or Skills that inflict Burn or 'Unique Burn'</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When raising Stagger threshold via <color=#f8c200>Tremor Burst</color> against enemy Shield, deal <color=#f8c200>Wrath damage</color> instead\n· When dealing <color=#f8c200>Wrath damage</color> via the above effect against target, or when target takes <color=#f8c200>Burn or 'Unique Burn'</color> damage, target's <color=#f8c200>Shield</color> takes +50% damage (rounded down)\n- Upon Reson., gain 1 random least-owned E.G.O resource and 1 E.G.O resource of the Affinity used for Reson. (2 times per turn)
   PL: - Ataki Tożsamości nakładające <color=#f8c200>Oparzenie, specjalne Oparzenie lub typu Gniew</color>: obrażenia +25% (E.G.O: +100%)\n- Gdy <color=#f8c200>Wybuch Drżenia</color> zadawałby obrażenia przełamania Tarczy wroga, zadaje zamiast nich <color=#f8c200>obrażenia od Gniewu</color>\n· Przy zadawaniu tych <color=#f8c200>obrażeń od Gniewu</color> lub obrażeniach celu od <color=#f8c200>Oparzenia i specjalnego Oparzenia</color> obrażenia zadawane <color=#f8c200>Tarczy</color> +50% (z zaokrągleniem w dół)\n- Przy rezonansie grzechu +1 zasób E.G.O tego typu i 1 losowy z najrzadszych (2 razy na turę)
303. [Słowo kluczowe [FavorBuff5012AllyTwoForUI] — nazwa] 사영 [범 사냥]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyTwoForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012AllyTwoForUI]`
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Słowo kluczowe [FavorBuff5012AllyTwoForUI] — opis] - 인격의 스킬 중 <color=#f8c200>호흡 위력 또는 호흡 횟수를 부여하거나 획득하거나 소모하는 효과가 있는 공격 스킬 또는 오만 속성</color>공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 오만 속성 스킬 사용 시 해당 스킬 등급에 해당하는 <color=#f8c200>호흡 위력을 얻고</color>, 호흡 횟수 2 증가 (수감자당 턴당 2회, E.G.O 스킬은 3등급으로 취급함)\n- <color=#f8c200>검계 소속 인격</color>이면, 아래 효과 적용\n· 맨 앞의 흐트러짐 구간 1개 제거\n· 최종 위력 +2\n· 적에게 가하는 피해량 +30%, 받는 피해량 -15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012AllyTwoForUI].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - The Identities' <color=#f8c200>Attack Skills that are Pride Skills, or Attack Skills that apply, gain, or consume Poise</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When using Pride Skills, <color=#f8c200>gain (Skill's Rank) Poise Potency</color> and +2 Poise Count (2 times per turn per Sinner; E.G.O Skills are considered Skill 3 for this purpose)\n- For <color=#f8c200>Blade Lineage Identities</color>, apply the following effects:\n· Remove this unit's first Stagger Threshold\n· Final Power +2\n· Deal +30% damage to and take -15% damage from enemies
   PL: - Obrażenia umiejętności ataku Tożsamości, które <color=#f8c200>nakładają, zyskują lub zużywają moc albo licznik Oddechu, lub są typu Pycha</color>, +25% (E.G.O: zamiast tego +100%)\n- Przy użyciu umiejętności typu Pycha <color=#f8c200>zyskuje moc Oddechu</color> równą stopniowi umiejętności, a licznik Oddechu rośnie o 2 (2 razy na turę na Grzesznika; umiejętności E.G.O liczą się jako stopień 3)\n- Dla <color=#f8c200>Tożsamości z Rodu Ostrza</color> działają dodatkowo:\n· Usuwa 1 najbliższy próg przełamania\n· Moc końcowa +2\n· Zadawane wrogom obrażenia +30%, otrzymywane obrażenia -15%
305. [Słowo kluczowe [FavorBuff5012HardTwoForUI] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardTwoForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5012HardTwoForUI]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Słowo kluczowe [FavorBuff5012HardTwoForUI] — opis] - <color=#ff0000>최대 체력</color> +25%\n- 정신력이 0 미만으로 감소하지 않음\n- [임경업 전용 효과] ‘본국검[살] - 가다듬기’, ‘본국검[살] - 벼리기’ 사용 시 자신의 <color=#ff0000>호흡 횟수가 5 이하</color>면, 자신의 호흡 횟수 2 증가\n- [2페이즈 전용 효과] ‘본국검술[살] - 태세 변경’ 패시브의 효과로 본국검술[살]이 <color=#ff0000>5로 초기화 될 때</color>, 자신의 본국태세에 따라 본국검술[살] <color=#ff0000>2을 추가로 얻거나 잃음</color>\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5012HardTwoForUI].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +25%\n- SP does not drop below 0\n- [Im Gyeong-eop Exclusive Effect] When using "Sword of the Homeland [Sal] - Reassume Stance" or "Sword of the Homeland [Sal] - Swordhoning", if this unit is at <color=#ff0000>5- Poise Count</color>, gain +2 Poise Count\n- [Phase 2 Exclusive Effect] When Swordplay of the Homeland [Sal] <color=#ff0000>resets to 5</color> due to the effects of "Swordplay of the Homeland [Sal] - Shift Battleform" Passive, <color=#ff0000>gain or lose an additional 2</color> Swordplay of the Homeland [Sal] Stack based on Battleform of the Homeland on self\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - <color=#ff0000>Maks. HP</color> +25%\n- Poczytalność nie spada poniżej 0\n- [Efekt tylko dla Im Gyeong-eop] Przy użyciu ‘Ojczysty miecz [Sal] - Powrót do postawy’ lub ‘Ojczysty miecz [Sal] - Hartowanie’, jeśli <color=#ff0000>licznik Oddechu wynosi 5 lub mniej</color>, własny licznik Oddechu rośnie o 2\n- [Efekt tylko w fazie 2] Gdy efekt pasywki ‘Ojczysta szermierka [Sal] - Zmiana postawy’ <color=#ff0000>przywraca Ojczystą szermierkę [Sal] do 5</color>, zależnie od własnej ojczystej postawy <color=#ff0000>dodatkowo zyskuje lub traci 2</color> punkty Ojczystej szermierki [Sal]\n· Ojczysta postawa - Polowanie na niedźwiedzia: zyskuje\n· Ojczysta postawa - Polowanie na tygrysa: traci
307. [Słowo kluczowe [FavorBuffLeiheng] — nazwa] 사영 [삽시호]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeiheng]`
   limit: do 50 znaków
   EN: Shade of Reflection [Chachihu]
   PL: Odbicie [Chachihu]
308. [Słowo kluczowe [FavorBuffLeiheng] — opis] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +8 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 인격이 적과 합 진행 시, 메인 타겟의 <color=#f8c200>속박</color> 2당 합 위력 +1 (최대 2)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +8 Base Offense Level and +8 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 1 random least-owned E.G.O resource (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Gluttony</color> Skills or inflict <color=#f8c200>Rupture</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)\n- When an Identity Clashes with an enemy, the Identity gains +1 Clash Power for every 2 <color=#f8c200>Bind</color> on the main target (max 2)
   PL: - Wszystkim Tożsamościom na polu walki <color=#f8c200>usuwa 1 próg przełamania</color>. Bazowy poziom ataku i bazowy poziom obrony +8 (nie kumuluje się)\n- Przy <color=#f8c200>rezonansie grzechu</color> +1 zasób E.G.O tego typu i 1 losowy z najrzadszych (2 razy na turę)\n- Obrażenia umiejętności E.G.O +50%\n- Ataki Tożsamości nakładające <color=#f8c200>Rozerwanie</color> lub typu <color=#f8c200>Obżarstwo</color>: obrażenia +25% (E.G.O: +100%)\n- W starciu siła starcia Tożsamości +1 za każde 2 punkty efektu <color=#f8c200>Spętanie</color> głównego celu (maks. 2)
309. [Słowo kluczowe [FavorBuffLeihengTwo] — nazwa] 사영 [천퇴성]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeihengTwo]`
   limit: do 50 znaków
   EN: Shade of Reflection [Tiantui Star]
   PL: Odbicie [Gwiazda Odwrotu Niebios]
310. [Słowo kluczowe [FavorBuffLeihengTwo] — opis] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +15 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 2개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>화상, 특수 화상</color>을 부여하거나 <color=#f8c200>분노</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengTwo].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - If an Identity is on the field, <color=#f8c200>remove 1 Stagger Threshold</color> and gain +15 Base Offense Level and +15 Base Defense Level (effect does not stack)\n- On <color=#f8c200>Reson.,</color> gain 1 E.G.O resource for the respective Affinity and 2 random least-owned E.G.O resources (2 times per turn)\n- E.G.O Skills deal +50% damage\n- Identity Skills that either are <color=#f8c200>Wrath</color> Skills or inflict <color=#f8c200>Burn or Unique Burn</color> deal +25% damage (for E.G.O Skills, deal +100% damage instead)
   PL: - Wszystkim Tożsamościom na polu walki <color=#f8c200>usuwa 1 próg przełamania</color>. Bazowy poziom ataku i bazowy poziom obrony +15 (nie kumuluje się)\n- Przy <color=#f8c200>rezonansie grzechu</color> zyskuje 1 zasób E.G.O danego typu i 2 losowe z najrzadszych (2 razy na turę)\n- Obrażenia umiejętności E.G.O +50%\n- Ataki Tożsamości nakładające <color=#f8c200>Oparzenie, specjalne Oparzenie</color> lub typu <color=#f8c200>Gniew</color>: obrażenia +25% (E.G.O: +100%)
311. [Słowo kluczowe [FavorBuffLeihengHard] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHard].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeihengHard]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Słowo kluczowe [FavorBuffLeihengHard] — opis] - <color=#ff0000>최대 체력</color> +80%\n- 정신력이 0 미만으로 감소하지 않음\n- <color=#ff0000>사냥감</color>을 보유한 대상에게 가하는 피해량 +50% (대상이 수비 스킬 장착 시, 이 효과는 발동하지 않음), 받는 피해량 -50%\n- 폭쇄참 [爆碎斬] 사용 시 <color=#ff0000>호표탄이 3 이상</color>이면, 피해량 +100%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHard].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +80%\n- SP does not drop below 0\n- Deal +50% damage against targets that have <color=#ff0000>Prey</color> (does not trigger if the target has Defense Skills equipped). Take -50% damage from targets that have <color=#ff0000>Prey</color>\n- <color=#ff0000>If this unit has 3+ Tigermark Rounds</color> when using the Blasting Shatterslash [爆碎斬] Skill, deal +100% damage
   PL: - <color=#ff0000>Maks. HP</color> +80%\n- Poczytalność nie spada poniżej 0\n- Przeciw celowi z efektem <color=#ff0000>Zwierzyna</color> zadawane obrażenia +50% (nie działa, gdy cel ma wyposażoną umiejętność obronną), otrzymywane obrażenia -50%\n- Przy użyciu umiejętności ‘Wybuchowe Cięcie Kruszące’, jeśli <color=#ff0000>Nabój Tygrysiego Znaku wynosi co najmniej 3</color>, obrażenia +100%
313. [Słowo kluczowe [FavorBuffLeihengHard] — podsumowanie] Hard 난이도 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHard].summary
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Słowo kluczowe [FavorBuffLeihengHardTwo] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHardTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeihengHardTwo]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Słowo kluczowe [FavorBuffLeihengHardTwo] — opis] - <color=#ff0000>최대 체력</color> +80%\n- 정신력이 0 미만으로 감소하지 않음\n- <color=#ff0000>사냥감</color>을 보유한 대상에게 가하는 피해량 +50% (대상이 수비 스킬 장착 시, 이 효과는 발동하지 않음), 받는 피해량 -50%\n- 폭쇄참 [爆碎斬] 사용 시 <color=#ff0000>호표탄이 3 이상</color>이면, 피해량 +100%\n- [2페이즈 전용 효과]\n· 스킬 사용 시 <color=#ff0000>메인 타겟이 사냥감</color>을 보유했으면, <color=#ff0000>기본 위력이 5 증가하고 피해량 +200%</color> (대상이 수비 스킬 장착 시, 이 효과는 발동하지 않음), 해당 스킬의 모든 코인이 <color=#ff0000>파괴 불가 코인</color>으로 변경됨\n· <color=#ff0000>사냥감</color>을 보유한 대상에게 합 패배 시, <color=#ff0000>절참 [切斬]</color> 1 얻음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHardTwo].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +80%\n- SP does not drop below 0\n- Deal +50% damage against targets that have <color=#ff0000>Prey</color> (does not trigger if the target has Defense Skills equipped). Take -50% damage from targets that have <color=#ff0000>Prey</color>\n- <color=#ff0000>If this unit has 3+ Tigermark Rounds</color> when using the Blasting Shatterslash [爆碎斬] Skill, deal +100% damage\n- [Phase 2 Exclusive Effect]\n· On Skill Use, <color=#ff0000>if the main target has Prey,</color> <color=#ff0000>gain Base Power +5, deal +200% damage</color> (does not trigger if the target has Defense Skills equipped), and convert all Coins on the Skill into <color=#ff0000>Unbreakable Coins</color>\n· On Clash Lose against targets that have <color=#ff0000>Prey</color>, gain 1 <color=#ff0000>Severing Slash [切斬]</color>
   PL: - <color=#ff0000>Maks. HP</color> +80%\n- Poczytalność nie spada poniżej 0\n- Przeciw celowi z efektem <color=#ff0000>Zwierzyna</color> zadawane obrażenia +50% (nie dotyczy celu z umiejętnością obronną), otrzymywane obrażenia -50%\n- Przy użyciu umiejętności ‘Wybuchowe Cięcie Kruszące’, jeśli <color=#ff0000>Nabój Tygrysiego Znaku wynosi co najmniej 3</color>, obrażenia +100%\n- [Efekt tylko w fazie 2]\n· Przy użyciu umiejętności, jeśli <color=#ff0000>główny cel ma efekt Zwierzyna</color>, <color=#ff0000>moc bazowa +5 i obrażenia +200%</color> (nie dotyczy celu z umiejętnością obronną), a wszystkie monety tej umiejętności stają się <color=#ff0000>Niezniszczalnymi Monetami</color>\n· Po przegranym starciu z celem z efektem <color=#ff0000>Zwierzyna</color> zyskuje <color=#ff0000>Odcinające Cięcie</color> 1
316. [Słowo kluczowe [FavorBuffLeihengHardTwo] — podsumowanie] Hard 난이도 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHardTwo].summary
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Słowo kluczowe [FavorBuffLeiheng1stPhaseForUI] — nazwa] 사영 [삽시호]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng1stPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeiheng1stPhaseForUI]`
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Słowo kluczowe [FavorBuffLeiheng1stPhaseForUI] — opis] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +8 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 1개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)\n- 인격이 적과 합 진행 시, 메인 타겟의 <color=#f8c200>속박</color> 2당 합 위력 +1 (최대 2)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng1stPhaseForUI].desc
   (powtórzenie elementu 308 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Słowo kluczowe [FavorBuffLeiheng2ndPhaseForUI] — nazwa] 사영 [천퇴성]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng2ndPhaseForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeiheng2ndPhaseForUI]`
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Słowo kluczowe [FavorBuffLeiheng2ndPhaseForUI] — opis] - 전장에 참여하는 모든 인격의 <color=#f8c200>흐트러짐 선 하나 제거</color>. 기본 공격 레벨, 기본 방어 레벨 +15 (중첩 불가)\n- <color=#f8c200>죄악 공명</color> 시, 해당 속성의 E.G.O 자원 1개, 가장 적은 무작위 E.G.O 자원 2개 획득 (턴당 2회)\n- E.G.O 스킬의 피해량 +50%\n- 인격의 스킬 중 <color=#f8c200>화상, 특수 화상</color>을 부여하거나 <color=#f8c200>분노</color> 속성에 해당되는 공격 스킬의 피해량 +25% (E.G.O 스킬일 경우, 대신 피해량 +100%)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeiheng2ndPhaseForUI].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Słowo kluczowe [FavorBuffLeihengHardForUI] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHardForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuffLeihengHardForUI]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Słowo kluczowe [FavorBuffLeihengHardForUI] — opis] - <color=#ff0000>최대 체력</color> +80%\n- 정신력이 0 미만으로 감소하지 않음\n- <color=#ff0000>사냥감</color>을 보유한 대상에게 가하는 피해량 +50% (대상이 수비 스킬 장착 시, 이 효과는 발동하지 않음), 받는 피해량 -50%\n- 폭쇄참 [爆碎斬] 사용 시 <color=#ff0000>호표탄이 3 이상</color>이면, 피해량 +100%\n- [2페이즈 전용 효과]\n· 스킬 사용 시 <color=#ff0000>메인 타겟이 사냥감</color>을 보유했으면, <color=#ff0000>기본 위력이 5 증가하고 피해량 +200%</color> (대상이 수비 스킬 장착 시, 이 효과는 발동하지 않음), 해당 스킬의 모든 코인이 <color=#ff0000>파괴 불가 코인</color>으로 변경됨\n· <color=#ff0000>사냥감</color>을 보유한 대상에게 합 패배 시, <color=#ff0000>절참 [切斬]</color> 1 얻음
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuffLeihengHardForUI].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +80%\n- SP does not drop below 0\n- Deal +50% damage against targets that have <color=#ff0000>Prey</color> (does not trigger if the target has Defense Skills equipped). Take -50% damage from targets that have <color=#ff0000>Prey</color>.\n- <color=#ff0000>If this unit has 3+ Tigermark Rounds</color> when using the Blasting Shatterslash [爆碎斬] Skill, deal +100% damage\n- [Phase 2 Exclusive Effect]\n· On Skill Use, <color=#ff0000>if the main target has Prey,</color> <color=#ff0000>gain Base Power +5, deal +200% damage</color> (does not trigger if the target has Defense Skills equipped), and convert all Coins on the Skill into <color=#ff0000>Unbreakable Coins</color>\n· On Clash Lose against targets that have <color=#ff0000>Prey</color>, gain 1 <color=#ff0000>Severing Slash[切斬]</color>
   PL: - <color=#ff0000>Maks. HP</color> +80%\n- Poczytalność nie spada poniżej 0\n- Przeciw celowi z efektem <color=#ff0000>Zwierzyna</color> zadawane obrażenia +50% (nie dotyczy celu z umiejętnością obronną), otrzymywane obrażenia -50%\n- Przy użyciu umiejętności ‘Wybuchowe Cięcie Kruszące’, jeśli <color=#ff0000>Nabój Tygrysiego Znaku wynosi co najmniej 3</color>, obrażenia +100%\n- [Efekt tylko w fazie 2]\n· Przy użyciu umiejętności, jeśli <color=#ff0000>główny cel ma efekt Zwierzyna</color>, <color=#ff0000>moc bazowa +5 i obrażenia +200%</color> (nie dotyczy celu z umiejętnością obronną), a wszystkie monety tej umiejętności stają się <color=#ff0000>Niezniszczalnymi Monetami</color>\n· Po przegranym starciu z celem z efektem <color=#ff0000>Zwierzyna</color> zyskuje <color=#ff0000>Odcinające Cięcie</color> 1
323. [Słowo kluczowe [HugeIrritationReflectrial] — nazwa] 신(心) - 천퇴성[天退星]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=HugeIrritationReflectrial].name
   kontekst: identyfikator tagu w tekstach: `[HugeIrritationReflectrial]`
   limit: do 50 znaków
   EN: Shin (心) - Tiantui Star [天退星]
   PL: Shin - Gwiazda Odwrotu Niebios
324. [Słowo kluczowe [HugeIrritationReflectrial] — opis] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 40%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: BattleKeywords-BossRaid.json :: dataList[id=HugeIrritationReflectrial].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 40%)\n- Convert the final Coins of "Double Slash - Blast" and "Triple Slash - Blast" to Unbreakable Coins
   PL: - Na początku tury za każde 15% utraconego HP zyskuje Wzrost Obrażeń 1 i Wzrost Mocy 1 (maks. po 5)\n- Nakładane wrogom umiejętnościami: moc Drżenia +3, licznik Drżenia +1\n- Jeśli własna szybkość jest o co najmniej 3 wyższa od szybkości celu, obrażenia +(różnica szybkości x 5)% (maks. 40%)\n- Ostatnia moneta umiejętności ‘Podwójne Cięcie - Wybuch’ i ‘Potrójny Cios - Wybuch’ staje się Niezniszczalną Monetą
325. [Słowo kluczowe [Prey_leiheng] — nazwa] 사냥감
   źródło: BattleKeywords-BossRaid.json :: dataList[id=Prey_leiheng].name
   kontekst: identyfikator tagu w tekstach: `[Prey_leiheng]`
   limit: do 40 znaków
   EN: Prey
   PL: Zwierzyna
326. [Słowo kluczowe [Prey_leiheng] — opis] - 적과 합 진행 시, 합 위력 - 5\n- 전투 시작 시,\n· 공격 스킬을 장착하였다면 공격 스킬로 뇌횡에게 가하는 피해량이 50%만큼 감소\n· 수비 스킬을 장착하였다면 뇌횡에게 받는 피해량이 75%만큼 감소\n- 이 효과를 보유한 상태에서 뇌횡과 합하여 승리 시, 제일 적게 보유한 E.G.O 자원 3개 획득\n- 턴 종료 시 사라지고, 자신의 정신력 10 회복
   źródło: BattleKeywords-BossRaid.json :: dataList[id=Prey_leiheng].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash with an enemy, Clash Power -5\n- Combat Start:\n· If this unit equipped an Attack Skill, deal -50% damage against Lei Heng using Attack Skills\n· If this unit equipped a Defense Skill, take -75% damage from Lei Heng\n- If this unit wins a Clash against Lei Heng while under this effect, gain 3 of the least-owned E.G.O Resources\n- Expires at Turn End; this unit heals 10 SP
   PL: - W starciu z wrogiem siła starcia -5\n- Na początku walki:\n· Z wyposażoną umiejętnością ataku obrażenia zadawane Lei Hengowi umiejętnościami ataku maleją o 50%\n· Z wyposażoną umiejętnością obronną obrażenia otrzymywane od Lei Henga maleją o 75%\n- Po wygranym starciu z Lei Hengiem z tym efektem zyskuje po 3 zasoby E.G.O z najsłabiej zgromadzonych\n- Na koniec tury znika i odzyskuje 10 pkt Poczytalności

## Słowa kluczowe bitwy — BattleKeywords-Refraction1BokGak
- plik gry: `BattleKeywords-Refraction1BokGak.json` (opisy wyświetlane w dymkach pomocy podczas walki)

327. [Słowo kluczowe [AggressiveBokgak] — nazwa] 본능
   źródło: BattleKeywords-Refraction1BokGak.json :: dataList[id=AggressiveBokgak].name
   kontekst: identyfikator tagu w tekstach: `[AggressiveBokgak]`
   limit: do 40 znaków
   EN: Instincts
   PL: Instynkt
328. [Słowo kluczowe [AggressiveBokgak] — opis] 최댓값: 5\n턴 종료 시 수치가 4 이상이면 상태가 공격적으로 변경됨.
   źródło: BattleKeywords-Refraction1BokGak.json :: dataList[id=AggressiveBokgak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 5\nTurn End: At 4+ Stack, change to an “aggressive” state.
   PL: Maks. wartość: 5\nJeśli na koniec tury wartość wynosi co najmniej 4, stan zmienia się na agresywny.
329. [Słowo kluczowe [DeadEGOResource] — nazwa] 남겨진 의지
   źródło: BattleKeywords-Refraction1BokGak.json :: dataList[id=DeadEGOResource].name
   kontekst: identyfikator tagu w tekstach: `[DeadEGOResource]`
   limit: do 40 znaków
   EN: Lingering Determination
   PL: Pozostała Wola
330. [Słowo kluczowe [DeadEGOResource] — opis] 사망 시 인격이 보유한 기본 공격 스킬의 속성과 동일한 E.G.O 자원을 등급만큼  얻음
   źródło: BattleKeywords-Refraction1BokGak.json :: dataList[id=DeadEGOResource].desc
   limit: do 140 znaków
   EN: When defeated, gain E.G.O Resources based on the Affinity & Rank of each Attack Skill this Identity has
   PL: Po śmierci zyskuje zasoby E.G.O typów podstawowych umiejętności ataku Tożsamości, w liczbie równej ich stopniowi

## Słowa kluczowe bitwy — BattleKeywords-Refraction2BokGak
- plik gry: `BattleKeywords-Refraction2BokGak.json` (opisy wyświetlane w dymkach pomocy podczas walki)

331. [Słowo kluczowe [PassedPortal_GreenBokGak] — nazwa] 독이 들끓는 차원
   źródło: BattleKeywords-Refraction2BokGak.json :: dataList[id=PassedPortal_GreenBokGak].name
   kontekst: identyfikator tagu w tekstach: `[PassedPortal_GreenBokGak]`
   limit: do 40 znaków
   EN: Poisonous Dimension
   PL: Wymiar Wrzącej Trucizny
332. [Słowo kluczowe [PassedPortal_GreenBokGak] — opis] 본체 최대 체력이 20% 증가
   źródło: BattleKeywords-Refraction2BokGak.json :: dataList[id=PassedPortal_GreenBokGak].desc
   limit: do 120 znaków
   EN: Core's max HP +20%
   PL: Maks. HP Korpusu +20%
333. [Słowo kluczowe [PassedPortal_GreenBokGak] — podsumowanie] 최대 체력 20% 증가
   źródło: BattleKeywords-Refraction2BokGak.json :: dataList[id=PassedPortal_GreenBokGak].summary
   limit: do 120 znaków
   EN: Max HP +20%
   PL: Maks. HP +20%

## Słowa kluczowe bitwy — BattleKeywords-a1c10p1
- plik gry: `BattleKeywords-a1c10p1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

334. [Słowo kluczowe [NoirNoComply] — nazwa] 안내 불이행
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirNoComply].name
   kontekst: identyfikator tagu w tekstach: `[NoirNoComply]`
   limit: do 40 znaków
   EN: Instruction Incompliance
   PL: Lekceważenie Komunikatu
335. [Słowo kluczowe [NoirNoComply] — opis] - 최댓값 : 3\n- 수치당 받는 피해량 +5%
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirNoComply].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Take +5% damage for every Stack
   PL: - Maks. wartość : 3\n- Otrzymywane obrażenia +5% za każdy punkt wartości
336. [Słowo kluczowe [NoirNoComply] — tekst klimatyczny] 브랜드 규정을 지켜주시지 않았기에 브랜드 방향성 보존을 위한 제재에 들어갈 수 있습니다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirNoComply].flavor
   limit: do 180 znaków
   EN: Failure to comply with the brand's doctrine instructions may result in corrective measures to preserve the brand's directional integrity.
   PL: Nieprzestrzeganie standardów marki może skutkować sankcjami w celu zachowania jej kierunku.
337. [Słowo kluczowe [NoirBindArmor] — nazwa] 르누아르 우스티드 원단
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirBindArmor].name
   kontekst: identyfikator tagu w tekstach: `[NoirBindArmor]`
   limit: do 40 znaków
   EN: Le Noir: Worsted
   PL: Le Noir: wełna czesankowa
338. [Słowo kluczowe [NoirBindArmor] — opis] - 최댓값 : 15\n- 수치 5당 속도 최댓값 -1, 공격 레벨 +1, 방어 레벨 +1\n- 턴 종료시 수치 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirBindArmor].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- For every 5 Stacks, Max Speed -1, Offense Level +1, Defense Level +1\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 15\n- Za każde 5 punktów wartości maks. szybkość -1, poziom ataku +1, poziom obrony +1\n- Na koniec tury maleje o 1
339. [Słowo kluczowe [NoirBindArmor] — tekst klimatyczny] 르누아르 원단은 갑옷과 같이 탄탄하고 고정된 실루엣으로 고객의 체형을 보정해준다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirBindArmor].flavor
   limit: do 130 znaków
   EN: Le Noir's Worsted holds the body like armor, accentuating it beneath a firm, fixed silhouette.
   PL: Tkanina Le Noir, mocna jak zbroja, stałą sylwetką koryguje figurę klienta.
340. [Słowo kluczowe [ChargeNoir] — nazwa] 보존
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeNoir].name
   kontekst: identyfikator tagu w tekstach: `[ChargeNoir]`
   limit: do 40 znaków
   EN: Preservation
   PL: Zachowanie
341. [Słowo kluczowe [ChargeNoir] — opis] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeNoir].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Specjalny Ładunek\n- Maks. licznik : 20\n- Efekty zwiększające i zmniejszające moc i licznik Ładunku działają na niego tak samo\n- Na koniec tury licznik maleje o 1
342. [Słowo kluczowe [ChargeNoir] — tekst klimatyczny] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeNoir].flavor
   limit: do 160 znaków
   EN: Force is compressed, gathered, and fixed in place. Sometimes, it takes more force to prevent change than to cause it.
   PL: Skupić, zebrać siłę i unieruchomić. Czasem nie zmieniać wymaga większej siły niż zmieniać.
343. [Słowo kluczowe [ChargeRouge] — nazwa] 맥동
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeRouge].name
   kontekst: identyfikator tagu w tekstach: `[ChargeRouge]`
   limit: do 40 znaków
   EN: Pulsation
   PL: Pulsowanie
344. [Słowo kluczowe [ChargeRouge] — opis] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료시 횟수 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeRouge].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Słowo kluczowe [ChargeRouge] — tekst klimatyczny] 살의 수축과 이완. 피의 흐름. 그 정도에 따라 터져나오는 힘.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ChargeRouge].flavor
   limit: do 130 znaków
   EN: Contraction and relaxation of flesh. The flow of blood. The explosive strength driven by them all.
   PL: Skurcz i rozkurcz ciała. Obieg krwi. I siła, która w tej mierze wybucha.
346. [Słowo kluczowe [RisingMadnessRouge] — nazwa] 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessRouge]`
   limit: do 40 znaków
   EN: Sunshine
   PL: Słońce
347. [Słowo kluczowe [RisingMadnessRouge] — opis] - 최댓값 : 2\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 피해량 증가 1, 취약 1 얻음\n· 모든 스킬이 자신의 맥동만큼 마지막 코인부터 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 1 Damage Up and 1 Fragile\n· Convert Coins on all Skills to Unbreakable Coins, starting from the final Coin (number of Coins converted on each Skill is equal to Pulsation Potency on self)\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 2\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Obrażeń 1 i Podatność 1\n· w każdej umiejętności monety, licząc od ostatniej, w liczbie równej Pulsowaniu na sobie stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
348. [Słowo kluczowe [RisingMadnessRouge] — tekst klimatyczny] …될 수 있어.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge].flavor
   limit: do 120 znaków
   EN: You can be...
   PL: …możesz się stać.
349. [Słowo kluczowe [RisingMadnessRouge2nd] — nazwa] 따가운 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge2nd].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessRouge2nd]`
   limit: do 40 znaków
   EN: Stinging Sunshine
   PL: Kłujące Słońce
350. [Słowo kluczowe [RisingMadnessRouge2nd] — opis] - 최댓값 : 1\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 위력 증가 2, 피해량 증가 2, 취약 3 얻음\n· 모든 스킬이 자신의 맥동만큼 마지막 코인부터 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge2nd].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 2 Power Up, 2 Damage Up, and 3 Fragile\n· Convert Coins on all Skills to Unbreakable Coins, starting from the final Coin (number of Coins converted on each Skill is equal to Pulsation Potency on self)\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 1\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Mocy 2, Wzrost Obrażeń 2 i Podatność 3\n· w każdej umiejętności monety, licząc od ostatniej, w liczbie równej Pulsowaniu na sobie stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
351. [Słowo kluczowe [RisingMadnessRouge2nd] — tekst klimatyczny] 햇빛은 닿는 모든것에 속삭인다. 뜨겁고 따가워져 익어가고 타들어갈지라도 내리쬔다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessRouge2nd].flavor
   limit: do 240 znaków
   EN: The Sunlight whispers into all that it touches, beating down all the same even as its heat grows from a prickle on the skin to unbearable, burning pain and the subject is cooked alive.
   PL: Słońce szepcze do wszystkiego, czego dotyka. Choćby paliło i kłuło, aż się dojrzeje i spłonie, ono i tak praży.
352. [Słowo kluczowe [RisingMadnessNoir] — nazwa] 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessNoir]`
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Słowo kluczowe [RisingMadnessNoir] — opis] - 최댓값 : 2\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 피해량 증가 1, 취약 1 얻음\n· 모든 스킬이 자신의 보존 위력만큼 마지막 코인부터 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 1 Damage Up and 1 Fragile\n· Convert Coins on all Skills to Unbreakable Coins, starting from the final Coin (number of Coins converted on each Skill is equal to Preservation Potency on self)\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 2\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Obrażeń 1 i Podatność 1\n· w każdej umiejętności monety, licząc od ostatniej, w liczbie równej mocy Zachowania na sobie stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
354. [Słowo kluczowe [RisingMadnessNoir] — tekst klimatyczny] …될 수 있어.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir].flavor
   (powtórzenie elementu 348 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Słowo kluczowe [RisingMadnessNoir2nd] — nazwa] 따가운 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir2nd].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessNoir2nd]`
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Słowo kluczowe [RisingMadnessNoir2nd] — opis] - 최댓값 : 1\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 위력 증가 2, 피해량 증가 2, 취약 3 얻음\n· 모든 스킬이 자신의 보존 위력만큼 마지막 코인부터 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir2nd].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 2 Power Up, 2 Damage Up, and 3 Fragile\n· Convert Coins on all Skills to Unbreakable Coins, starting from the final Coin (number of Coins converted on each Skill is equal to Preservation Potency on self)\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 1\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Mocy 2, Wzrost Obrażeń 2 i Podatność 3\n· w każdej umiejętności monety, licząc od ostatniej, w liczbie równej mocy Zachowania na sobie stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
357. [Słowo kluczowe [RisingMadnessNoir2nd] — tekst klimatyczny] 햇빛은 닿는 모든것에 속삭인다. 뜨겁고 따가워져 익어가고 타들어갈지라도 내리쬔다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessNoir2nd].flavor
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Słowo kluczowe [RougeThreeNormal] — nazwa] 부티크 신상옷
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeNormal].name
   kontekst: identyfikator tagu w tekstach: `[RougeThreeNormal]`
   limit: do 40 znaków
   EN: Boutique: New Releases
   PL: Nowość z Butiku
359. [Słowo kluczowe [RougeThreeNormal] — opis] - 최댓값 : 20\n\n스킬 사용시 자신의 최대 체력의 1%를 소모하여, 자신의 스킬 피해량 +(소모한 체력)%
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeNormal].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n\nOn Skill Use, consume 1% of max HP on self to deal +(HP consumed) Skill damage
   PL: - Maks. wartość : 20\n\nPrzy użyciu umiejętności zużywa 1% maks. HP, a obrażenia własnych umiejętności +(zużyte HP)%
360. [Słowo kluczowe [RougeThreeNormal] — tekst klimatyczny] 따듯한 목소리를 따라가면… 새로운 시즌으로…!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeNormal].flavor
   limit: do 120 znaków
   EN: Follow the warm voice... into a new season...!
   PL: Idąc za ciepłym głosem… w nowy sezon…!
361. [Słowo kluczowe [RougeThreeCocoon] — nazwa] 탈의실
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoon].name
   kontekst: identyfikator tagu w tekstach: `[RougeThreeCocoon]`
   limit: do 40 znaków
   EN: Changing Room
   PL: Przymierzalnia
362. [Słowo kluczowe [RougeThreeCocoon] — opis] - 최댓값 : 3\n- 체력 피해를 받지 않음\n- 피격 시, 아래 효과 적용 (턴당 최대 20회)\n\n· 맥동 횟수 1 얻음\n· 피해량 증가 1 얻음\n· 다음 턴에 방어 레벨 감소 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoon].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Does not take HP damage\n- When hit, apply the following effects: (20 times per turn):\n· Gain +1 Pulsation Count\n· Gain 1 Damage Up\n· Gain 1 Defense Level Down next turn
   PL: - Maks. wartość : 3\n- Nie otrzymuje obrażeń HP\n- Po przyjęciu ciosu (maks. 20 razy na turę):\n\n· licznik Pulsowania rośnie o 1\n· zyskuje Wzrost Obrażeń 1\n· zyskuje na następną turę Spadek Poziomu Obrony 1
363. [Słowo kluczowe [RougeThreeCocoon] — tekst klimatyczny] 주의: 망가진 옷 다시 입는 중 입니다. 탈의실 매너는 다들 아시겠죠?
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoon].flavor
   limit: do 120 znaków
   EN: Warning: Fixing a misshapen dress. We all know the changing room manners, don't we?
   PL: Uwaga: trwa ponowne przymierzanie zniszczonego ubrania. Zasady zachowania w przymierzalni chyba wszyscy znają?
364. [Słowo kluczowe [RougeThreeCocoonHit] — nazwa] 핍박
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonHit].name
   kontekst: identyfikator tagu w tekstach: `[RougeThreeCocoonHit]`
   limit: do 40 znaków
   EN: Persecution
   PL: Prześladowanie
365. [Słowo kluczowe [RougeThreeCocoonHit] — opis] - 최댓값 : 20
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonHit].desc
   limit: do 120 znaków
   EN: - Max Stack: 20
   PL: - Maks. wartość : 20
366. [Słowo kluczowe [RougeThreeCocoonHit] — tekst klimatyczny] 탈의실 사용 중에 건들다니… 이건 믿음에 대한 핍박…
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonHit].flavor
   limit: do 150 znaków
   EN: Disturbing someone while they're in a changing room...? This is persecution, persecution against my faith...!
   PL: Zaczepiać kogoś w przymierzalni… to prześladowanie mojej wiary…
367. [Słowo kluczowe [SapsareeShield] — nazwa] 먹어줘...
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeShield].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeShield]`
   limit: do 40 znaków
   EN: Please, eat me...
   PL: Zjedz mnie...
368. [Słowo kluczowe [SapsareeShield] — opis] - 수셰프가 적에게 일방 공격을 당할 때, 수치를 1 소모하여 적의 공격 대상을 자신으로 변경하고 원호 방어 전용 스킬 사용\n- 원호 방어를 보유한 아군이 여러 명이면, 가장 높은 수치를 가진 아군이 우선 사용\n- 이 효과는 원호 방어로 간주되며, 원호 방어 수치를 계산할 때 합산됨\n- 턴 종료 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeShield].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Sous Chef is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to self; then use Assist Defense-exclusive Skill\n- When there are multiple allies that have Assist Defense Stacks, the ally that has the highest Stack has the highest activation priority\n- This effect counts as Assist Defense, and is counted toward calculating Assist Defense Stacks\n- Expires at Turn End
   PL: - Gdy Zastępca szefa kuchni ma przyjąć atak jednostronny wroga, zużywa 1 punkt wartości, przekierowuje cel na siebie i używa umiejętności Osłaniania\n- Gdy Osłanianie ma kilku sojuszników, pierwszeństwo ma ten z najwyższą wartością\n- Ten efekt liczy się jako Osłanianie i sumuje się przy liczeniu jego wartości\n- Znika na koniec tury
369. [Słowo kluczowe [SapsareeYammi] — nazwa] 맛있는거 먹고 힘난다는거예요
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeYammi].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeYammi]`
   limit: do 50 znaków
   EN: Eat yummies and perk up, you hear?
   PL: Pyszne jedzonko dodaje sił, słyszysz?
370. [Słowo kluczowe [SapsareeYammi] — opis] - 최댓값 : 5\n- 수치 1당, 공격 레벨 1 증가\n- 턴 시작 시 보유한 '배고픈 거예요' 1당, 수치 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeYammi].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Offense Level +1 for every Stack\n- Turn Start: Lose 1 Stack for every "Got an appetite, you hear?" on self
   PL: - Maks. wartość : 5\n- Poziom ataku +1 za każdy punkt wartości\n- Na początku tury maleje o 1 za każdy punkt efektu ‘Mam apetyt, słyszysz?’
371. [Słowo kluczowe [SapsareeYammi] — tekst klimatyczny] 맛에 의한 만족이 아닌 포만감에 의한 만족일 뿐.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeYammi].flavor
   limit: do 120 znaków
   EN: Not satiation from flavor, but from unrefined fullness.
   PL: To sytość nie ze smaku, lecz z samego zapchania żołądka.
372. [Słowo kluczowe [SapsareeCooking] — nazwa] 토막난 요리재료
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeCooking].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeCooking]`
   limit: do 40 znaków
   EN: Chopped Ingredients
   PL: Posiekane Składniki
373. [Słowo kluczowe [SapsareeCooking] — opis] - 최댓값 : 5\n- 턴 종료 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeCooking].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Expires at Turn End
   PL: - Maks. wartość : 5\n- Znika na koniec tury
374. [Słowo kluczowe [SapsareeCooking] — tekst klimatyczny] 입에 넣을 수만 있도록 잘랐다. 칼질에는 어떠한 철학도, 손길도 없다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeCooking].flavor
   limit: do 190 znaków
   EN: Hacked up haphazardly with no other purpose than to fit it down the gullet. Not even an ounce of culinary philosophy or care went into each chop.
   PL: Pocięte tylko po to, by zmieściło się w ustach. W tym siekaniu nie ma ani filozofii, ani serca.
375. [Słowo kluczowe [SapsareeHungry] — nazwa] 배고픈 거예요
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeHungry].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeHungry]`
   limit: do 40 znaków
   EN: Got an appetite, you hear?
   PL: Mam apetyt, słyszysz?
376. [Słowo kluczowe [SapsareeHungry] — opis] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 가하는 피해량 +50%\n- 수셰프가 스킬 '앗! 제 식사시간인거예요' 사용 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeHungry].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- At 3 Stacks, deal +50% damage\n- Expires when Sous Chef uses the "Aah! I'm on lunch break, you hear?" Skill
   PL: - Maks. wartość : 3\n- Poziom ataku +1 za każdy punkt wartości\n- Przy wartości 3 zadawane obrażenia +50%\n- Znika, gdy Zastępca szefa kuchni użyje umiejętności ‘Ach! Mam przerwę na posiłek, słyszysz?’
377. [Słowo kluczowe [SapsareeHungry] — tekst klimatyczny] 아무거나 배에 쑤셔넣기만 하면 만족되는 허기. 그게 여기 있는 것들의 본성.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeHungry].flavor
   limit: do 130 znaków
   EN: A hunger content with anything shoved into the gut. Such is the nature of those who subsist here.
   PL: Głód, który zaspokoi byle co wepchnięte do brzucha. Taka już natura tego, co tu żyje.
378. [Słowo kluczowe [SapsareeSpices] — nazwa] 매콤매콤소스
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeSpices].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeSpices]`
   limit: do 50 znaków
   EN: Fiery, Tongue-scorching Sauce
   PL: Piekielnie Ostry Sos
379. [Słowo kluczowe [SapsareeSpices] — opis] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeSpices].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level -1 for every Stack
   PL: - Maks. wartość : 3\n- Poziom ataku -1 za każdy punkt wartości
380. [Słowo kluczowe [SapsareeSpices] — tekst klimatyczny] 재료의 질을 감추기 위한 안일한 방법.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SapsareeSpices].flavor
   limit: do 120 znaków
   EN: A lazy cook's solution for disguising substandard ingredient quality.
   PL: Leniwy sposób na ukrycie lichej jakości składników.
381. [Słowo kluczowe [Sapsaree_LowMorale] — nazwa] 요리갈망
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Sapsaree_LowMorale]`
   limit: do 40 znaków
   EN: Culinary Yearning
   PL: Kulinarne Pragnienie
382. [Słowo kluczowe [Sapsaree_LowMorale] — opis] - 사기 저하\n- 자신의 '배고픈 거예요' 수치 1당, 공격 레벨 1 증가, 받는 피해량 +3%
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Offense Level +1 and take +3% damage for every "Got an appetite, you hear?" Stack on self
   PL: - Niskie morale\n- Za każdy punkt efektu ‘Mam apetyt, słyszysz?’ na sobie: poziom ataku +1, otrzymywane obrażenia +3%
383. [Słowo kluczowe [Sapsaree_LowMorale] — tekst klimatyczny] 넌 요리를 하고 싶은 게 아니다. 요리를 하는 느낌과 식사를 하는 흉내를 내고 싶은 것이지.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_LowMorale].flavor
   limit: do 170 znaków
   EN: Don't delude yourself; you're not yearning for "culinary arts." You just want to feel like you're cooking and pretend to dine.
   PL: Nie chcesz gotować. Chcesz poczuć, że gotujesz, i poudawać, że jesz.
384. [Słowo kluczowe [Sapsaree_Panic] — nazwa] 요리갈망
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Sapsaree_Panic]`
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Słowo kluczowe [Sapsaree_Panic] — opis] - 패닉\n- 자신의 '배고픈 거예요' 수치 1당, 공격 레벨 2 증가, 받는 피해량 +5%
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Offense Level +2 and take +5% damage for every "Got an appetite, you hear?" Stack on self
   PL: - Panika\n- Za każdy punkt efektu ‘Mam apetyt, słyszysz?’ na sobie: poziom ataku +2, otrzymywane obrażenia +5%
386. [Słowo kluczowe [Sapsaree_Panic] — tekst klimatyczny] 넌 요리를 하고 싶은 게 아니다. 요리를 하는 느낌과 식사를 하는 흉내를 내고 싶은 것이지.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Sapsaree_Panic].flavor
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Słowo kluczowe [HungryPeople_LowMorale] — nazwa] FOMO
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[HungryPeople_LowMorale]`
   limit: do 40 znaków
   EN: FOMO
   PL: FOMO
388. [Słowo kluczowe [HungryPeople_LowMorale] — opis] - 사기 저하\n- 자신의 잃은 체력 20%당, 공격 레벨 1 증가 (최대 2)\n- 취약 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Offense Level +1 for every 20% missing HP on self (max 2)\n- Gain 1 Fragile
   PL: - Niskie morale\n- Poziom ataku +1 za każde 20% utraconego HP (maks. 2)\n- Zyskuje Podatność 1
389. [Słowo kluczowe [HungryPeople_LowMorale] — tekst klimatyczny] 이번 유행은 놓치면 안 되는데…!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_LowMorale].flavor
   limit: do 120 znaków
   EN: Not again—I'm not gonna miss out on this season's trend!
   PL: Tej mody nie można przegapić…!
390. [Słowo kluczowe [HungryPeople_Panic] — nazwa] FOMO
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_Panic].name
   kontekst: identyfikator tagu w tekstach: `[HungryPeople_Panic]`
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Słowo kluczowe [HungryPeople_Panic] — opis] - 패닉\n- 자신의 잃은 체력 20%당, 공격 레벨 1 증가 (최대 2)\n- 취약 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Offense Level +1 for every 20% missing HP on self (max 2)\n- Gain 1 Fragile
   PL: - Panika\n- Poziom ataku +1 za każde 20% utraconego HP (maks. 2)\n- Zyskuje Podatność 1
392. [Słowo kluczowe [HungryPeople_Panic] — tekst klimatyczny] 이번 유행은 놓치면 안 되는데…!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HungryPeople_Panic].flavor
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Słowo kluczowe [UnresolvedFeelings] — nazwa] 다층 레이어 패치워크
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=UnresolvedFeelings].name
   kontekst: identyfikator tagu w tekstach: `[UnresolvedFeelings]`
   limit: do 40 znaków
   EN: Layered Patchwork
   PL: Wielowarstwowy Patchwork
394. [Słowo kluczowe [UnresolvedFeelings] — opis] - 최댓값 : 30\n- 수치만큼 방어 레벨 증가\n- 경청에 대한 감사를 보유한 대상에게 피격 시 경청에 대한 감사 수치만큼 감소 (인격 별로 턴당 2회)\n- '들어줘서… 고맙다…' 스킬 합 패배 시 5 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=UnresolvedFeelings].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Gain Defense Level equal to Stack\n- When hit by target that has "Gratitude for Listening", lose Stack equal to "Gratitude for Listening" (2 times per turn per Identity)\n- On Clash Lose using the "Thank you... for listening..." Skill, lose 5 Stacks
   PL: - Maks. wartość : 30\n- Poziom obrony rośnie o wartość efektu\n- Po przyjęciu ciosu od celu z efektem Wdzięczność za wysłuchanie maleje o jego wartość (2 razy na turę na Tożsamość)\n- Po przegranym starciu umiejętnością ‘Dziękuję… że słuchaliście…’ maleje o 5
395. [Słowo kluczowe [UnresolvedFeelings] — tekst klimatyczny] 정작 자신은 이렇게 두꺼운 이불 속에 있는 채로 소리를 듣지 않는다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=UnresolvedFeelings].flavor
   limit: do 130 znaków
   EN: Ironically, it has deafened itself to any voice by hiding under wraps upon wraps of thick blankets.
   PL: A sam siedzi pod tak grubą kołdrą i niczego nie słucha.
396. [Słowo kluczowe [Wariness] — nazwa] 경계심
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Wariness].name
   kontekst: identyfikator tagu w tekstach: `[Wariness]`
   limit: do 40 znaków
   EN: Guarded Caution
   PL: Czujność
397. [Słowo kluczowe [Wariness] — opis] - 최댓값 : 10\n- 수치만큼 공격 레벨 감소, 방어 레벨 감소\n- 이 캐릭터가 합 패배 시, 3 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Wariness].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Lose Offense Level and Defense Level equal to Stack\n- If this unit loses a Clash, lose 3 Stacks
   PL: - Maks. wartość : 10\n- Poziom ataku i poziom obrony maleją o wartość efektu\n- Gdy ta postać przegra starcie, maleje o 3
398. [Słowo kluczowe [Wariness] — tekst klimatyczny] 처음 듣는 목소리라서 경계하는 게 아니다. 마음을 두드리려 하기에 경계하게 되는 것이다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Wariness].flavor
   limit: do 150 znaków
   EN: The unfamiliarity of the Voice is not what makes one wary; it is the Voice knocking on the heart that does so.
   PL: Czujność budzi nie to, że głos słyszy się po raz pierwszy, lecz to, że próbuje zapukać do serca.
399. [Słowo kluczowe [ReliefSense] — nazwa] 경청에 대한 감사
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ReliefSense].name
   kontekst: identyfikator tagu w tekstach: `[ReliefSense]`
   limit: do 40 znaków
   EN: Gratitude for Listening
   PL: Wdzięczność za Wysłuchanie
400. [Słowo kluczowe [ReliefSense] — opis] - 최댓값 : 3\n- 턴 시작 시 수치 1 증가하고 정신력 10 회복\n- 이 스테이지의 보스에게 스킬로 피해를 입힐 때, 피해량 +(수치 x 50)%. 이후 해당 스킬 공격 종료 시 소멸\n- 수치가 3이면, 다층 레이어 패치워크의 방어 레벨 효과를 무시하고 피해를 입힘
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ReliefSense].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Gain 1 Stack and heal 10 SP\n- Skills against this Stage's boss deal +(Stack x 50)% damage; then, this effect expires on Attack End of the Skill used\n- At 3 Stacks, damage dealt by this unit disregards Layered Patchwork's Defense Level effects
   PL: - Maks. wartość : 3\n- Na początku tury rośnie o 1 i odzyskuje 10 pkt Poczytalności\n- Przy zadawaniu obrażeń umiejętnością bossowi tego etapu obrażenia +(wartość x 50)%; potem, po ataku tą umiejętnością, efekt znika\n- Przy wartości 3 zadaje obrażenia z pominięciem efektu poziomu obrony z Wielowarstwowego patchworku
401. [Słowo kluczowe [ReliefSense] — tekst klimatyczny] 들어줘서… 고마워…
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=ReliefSense].flavor
   limit: do 120 znaków
   EN: Thank you... for listening...
   PL: Dziękuję… że słuchaliście…
402. [Słowo kluczowe [HorribleTerror] — nazwa] 끔찍한 반복 재생
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleTerror].name
   kontekst: identyfikator tagu w tekstach: `[HorribleTerror]`
   limit: do 40 znaków
   EN: Horribly Infinite Replay
   PL: Straszliwa Nieskończona Powtórka
403. [Słowo kluczowe [HorribleTerror] — opis] - 최댓값 : 1\n- 턴 시작 시 E.G.O 침식 상태면, 이번 턴 동안 모든 대상에게 가하는 피해량 -50%\n- 턴 종료 시, 현재 체력의 50%만큼 체력 피해를 받고 소멸 (소수점 버림, 이 효과로 흐트러지지 않음)
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleTerror].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn Start: If this unit is in E.G.O Corrosion state, deal -50% damage to all targets this turn\n- Turn End: This unit takes 50% HP damage; then, this effect expires (rounded down, this effect cannot Stagger this unit)
   PL: - Maks. wartość : 1\n- Jeśli na początku tury jest w Korozji E.G.O, w tej turze obrażenia zadawane wszystkim celom -50%\n- Na koniec tury otrzymuje obrażenia HP równe 50% obecnego HP, a efekt znika (z zaokrągleniem w dół; ten efekt nie przełamuje)
404. [Słowo kluczowe [HorribleTerror] — tekst klimatyczny] 들을 때까지… 백화점 방송을 제대로 들을 때까지… 계속… 계속… 들어라…
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleTerror].flavor
   limit: do 140 znaków
   EN: Until you listen... until you truly hear the Grand Magasin's announcement... again... and again... listen...
   PL: Dopóki nie usłyszycie… dopóki porządnie nie usłyszycie komunikatów domu towarowego… dalej… dalej… słuchajcie… słuchajcie…
405. [Słowo kluczowe [HorribleEat] — nazwa] 반복 재생 반복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleEat].name
   kontekst: identyfikator tagu w tekstach: `[HorribleEat]`
   limit: do 40 znaków
   EN: Repeat on Repeat
   PL: Powtórka w Pętli
406. [Słowo kluczowe [HorribleEat] — opis] - 최댓값 : 15\n- 수치만큼 공격 레벨 증가
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleEat].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- Gain Offense Level equal to Stack
   PL: - Maks. wartość : 15\n- Poziom ataku rośnie o wartość efektu
407. [Słowo kluczowe [HorribleEat] — tekst klimatyczny] 모두가 들을 때까지 반복되는 방송은 메아리가 되고, 메아리는 또 다시 반복되고 공명한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HorribleEat].flavor
   limit: do 160 znaków
   EN: The broadcast is repeated until everyone hears it. It becomes an echo, and the echo repeats in turn until it resonates.
   PL: Komunikat powtarzany, aż usłyszą go wszyscy, staje się echem, a echo powtarza się znowu i rezonuje.
408. [Słowo kluczowe [NoirSuit] — nazwa] 르누아르 개버딘 원단 코트
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirSuit].name
   kontekst: identyfikator tagu w tekstach: `[NoirSuit]`
   limit: do 40 znaków
   EN: Le Noir: Gabardine Overcoat
   PL: Płaszcz z Gabardyny Le Noir
409. [Słowo kluczowe [NoirSuit] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 방어 레벨 증가 1 얻음 (최대 4)\n- 자신의 스킬, 패시브 효과로 보존 횟수를 소모하거나 획득하면 그 수치만큼 증가 (턴당 최대 30, 보존 횟수 최대치를 초과하여 얻는 수치 포함)\n- 보호막이 있는 상태에서 피격 시, 2 증가 (턴당 최대 20)\n- 턴 종료 시 보호막이 남아있으면, 10 증가\n- 수치가 100이 되면, 다음 턴에 아르뮈르 에비이예로 변경됨
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirSuit].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Defense Level Up for every 20 Stacks (max 4)\n- Gain Stack equal to Preservation Count this unit consumes or gains due to its Skill or Passive effects (max 30 per turn; this effect's Stack is gained regardless of Preservation's max Count)\n- When hit while this unit has Shield, gain 2 Stacks (20 per turn)\n- Turn End: If this unit has Shield, gain 10 Stacks\n- At 100 Stacks, convert this effect into "Armure Éveillée" next turn
   PL: - Maks. wartość : 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Obrony 1 (maks. 4)\n- Gdy umiejętności i pasywki jednostki zużywają lub zyskują licznik Zachowania, wartość rośnie o tyle samo (maks. 30 na turę, liczone też punkty ponad maks. licznik Zachowania)\n- Po przyjęciu ciosu z aktywną Tarczą rośnie o 2 (maks. 20 na turę)\n- Jeśli na koniec tury Tarcza się utrzymała, rośnie o 10\n- Przy wartości 100 w następnej turze zmienia się w Armure Éveillée
410. [Słowo kluczowe [NoirSuit] — tekst klimatyczny] 경사가 위사보다 훨씬 많도록 트윌하여 만든 코트.\n특유의 높은 밀도로 착용자를 외부로부터 보호한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NoirSuit].flavor
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An overcoat made from twill fabric, a type of weave made by threading several weft threads over fewer warp threads.\nIts characteristic high-density weave protects its wearer from external trauma.
   PL: Płaszcz z tkaniny skośnej, w której osnowy jest znacznie więcej niż wątku.\nDzięki wyjątkowej gęstości chroni noszącego przed światem zewnętrznym.
411. [Słowo kluczowe [Realisation] — nazwa] 아르뮈르 에비이예
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Realisation].name
   kontekst: identyfikator tagu w tekstach: `[Realisation]`
   limit: do 40 znaków
   EN: Armure Éveillée
   PL: Armure Éveillée
412. [Słowo kluczowe [Realisation] — opis] - 최댓값 : 100\n- 턴 시작시 수치 10당 정신력 5 회복\n- 턴 시작시 수치 20당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음 (각각 최대 4)\n- 모든 기본 공격 스킬이 파괴 불가 코인으로 변경됨\n- 변경된 이후 다음 턴부터 턴 종료 시, 10 감소\n- 수치가 0이 되면, 르누아르 개버딘 원단 코트로 변경됨
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Realisation].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Heal 5 SP for every 10 Stacks\n- Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 20 Stacks (max 4 each)\n- Convert all Base Attack Skill Coins into Unbreakable Coins\n- After this effect is converted, starting from the end of the next turn, lose 10 Stacks\n- At 0 Stacks, convert this effect into "Le Noir: Gabardine Overcoat"
   PL: - Maks. wartość : 100\n- Na początku tury odzyskuje 5 pkt Poczytalności za każde 10 punktów wartości\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (maks. po 4)\n- Monety wszystkich podstawowych umiejętności ataku stają się Niezniszczalnymi Monetami\n- Od następnej tury po przemianie na koniec tury maleje o 10\n- Przy wartości 0 zmienia się w Płaszcz z gabardyny Le Noir
413. [Słowo kluczowe [Realisation] — tekst klimatyczny] 외부에서 가해진 힘이 착용자에게 도달하지 못하게 한 르누아르의 원단은, 최종적으로 외부로부터의 변화를 제거하기 위해 깨어난다.\n축적한 에너지를 방출하여 외부 요인을 제거하는 방향으로 작동한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Realisation].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Le Noir's fabric weave prevents external force from reaching its wearer. The purpose for which it awakens is to eliminate change imposed from the outside.\nThe fabric stores energy from attacks it absorbs, then expels all that force in a single burst to remove the external source of change.
   PL: Tkanina Le Noir, która nie dopuszczała zewnętrznych sił do noszącego, budzi się w końcu, by usunąć wszelką zmianę płynącą z zewnątrz.\nUwalnia zgromadzoną energię, działając tak, by wyeliminować czynniki zewnętrzne.
414. [Słowo kluczowe [LaRouge_LowMorale] — nazwa] 가죽 밖으로!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LaRouge_LowMorale]`
   limit: do 40 znaków
   EN: Leave the Leather Behind!
   PL: Precz ze skóry!
415. [Słowo kluczowe [LaRouge_LowMorale] — opis] - 사기 저하\n방어 레벨 -3\n공격 레벨 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Defense Level -3\n- Offense Level +1
   PL: - Niskie morale\nPoziom obrony -3\nPoziom ataku +1
416. [Słowo kluczowe [LaRouge_LowMorale] — tekst klimatyczny] 급한 마음에 튀어나가려는 몸의 내용물들이 피부를 뚫고 나올 지경이다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_LowMorale].flavor
   limit: do 160 znaków
   EN: Organs that ought to stay inside are wriggling in impatient excitement, trying to break through the skin to the other side.
   PL: To, co w ciele, rwie się na zewnątrz tak niecierpliwie, że zaraz przebije skórę.
417. [Słowo kluczowe [LaRouge_Panic] — nazwa] 가죽 밖으로!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LaRouge_Panic]`
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Słowo kluczowe [LaRouge_Panic] — opis] - 패닉\n방어 레벨 -5\n공격 레벨 +2
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Defense Level -5\n- Offense Level +2
   PL: - Panika\nPoziom obrony -5\nPoziom ataku +2
419. [Słowo kluczowe [LaRouge_Panic] — tekst klimatyczny] 급한 마음에 튀어나가려는 몸의 내용물들이 피부를 뚫고 나올 지경이다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaRouge_Panic].flavor
   (powtórzenie elementu 416 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Słowo kluczowe [LaNoir_LowMorale] — nazwa] 껍질 속으로…
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LaNoir_LowMorale]`
   limit: do 40 znaków
   EN: Back into My Shell...
   PL: Do skorupy…
421. [Słowo kluczowe [LaNoir_LowMorale] — opis] - 사기 저하\n속도 최댓값 -1\n방어 레벨 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Max Speed -1\n- Defense Level +1
   PL: - Niskie morale\nMaks. szybkość -1\nPoziom obrony +1
422. [Słowo kluczowe [LaNoir_LowMorale] — tekst klimatyczny] 이대로 단단하게 속으로, 안으로 움츠러든다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_LowMorale].flavor
   limit: do 120 znaków
   EN: Curl inward. Deeper. Tighter. Let the shell harden around what remains.
   PL: Zwinąć się tak twardo, w głąb, do środka.
423. [Słowo kluczowe [LaNoir_Panic] — nazwa] 껍질 속으로…
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LaNoir_Panic]`
   (powtórzenie elementu 420 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Słowo kluczowe [LaNoir_Panic] — opis] - 패닉\n속도 최댓값 -5\n방어 레벨 +3
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Max Speed -5\n- Defense Level +3
   PL: - Panika\nMaks. szybkość -5\nPoziom obrony +3
425. [Słowo kluczowe [LaNoir_Panic] — tekst klimatyczny] 이대로 단단하게 속으로, 안으로 움츠러든다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=LaNoir_Panic].flavor
   (powtórzenie elementu 422 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Słowo kluczowe [NiddlePinned] — nazwa] 박제 상태
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddlePinned].name
   kontekst: identyfikator tagu w tekstach: `[NiddlePinned]`
   limit: do 40 znaków
   EN: Taxidermized
   PL: Wypreparowanie
427. [Słowo kluczowe [NiddlePinned] — opis] - 최댓값 : 2\n\n- 피격시, 출혈 횟수 1 증가 (턴당 3회)\n- 이 효과를 보유한 동안, 행동 불가 상태가 됨\n\n- 턴 종료시 체력 피해 15를 받고 자신의 바늘못 5 감소\n- 턴 종료시 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddlePinned].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n\n- When hit, gain +1 Bleed Count (3 times per turn)\n- Becomes Immobilized while this unit has this effect\n\n- Turn End: Lose 15 HP and 5 Naildle on self\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 2\n\n- Po przyjęciu ciosu licznik Krwawienia rośnie o 1 (3 razy na turę)\n- Mając ten efekt, jest unieruchomiony\n\n- Na koniec tury otrzymuje 15 obrażeń HP, a Igłogwóźdź na sobie maleje o 5\n- Na koniec tury maleje o 1
428. [Słowo kluczowe [NiddlePinned] — tekst klimatyczny] 원하는대로….핸드메이드! 비스포크! 핸드쏜!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddlePinned].flavor
   limit: do 120 znaków
   EN: As you wish... Hand-made! Bespoke! Hand-sown!
   PL: Jak sobie życzycie… Handmade! Bespoke! Ręcznie tkane!
429. [Słowo kluczowe [NiddleExpected] — nazwa] 혀에 꽂힌 바늘
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddleExpected].name
   kontekst: identyfikator tagu w tekstach: `[NiddleExpected]`
   limit: do 40 znaków
   EN: Tongue-pinning Needle
   PL: Igła Wbita w Język
430. [Słowo kluczowe [NiddleExpected] — opis] - 수비 스킬 장착시\n  - 자신의 바늘못 1 감소\n  - 이 효과 소멸\n\n- 턴 종료시, 바늘못 3을 얻고 이 효과 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddleExpected].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit equipped Defense Skills:\n· Lose 1 Naildle on self\n· This effect expires\n\n- Turn End: Gain 3 Naildle; then, this effect expires
   PL: - Z wyposażoną umiejętnością obronną\n  - Igłogwóźdź na sobie -1\n  - Ten efekt znika\n\n- Na koniec tury zyskuje Igłogwóźdź 3, a ten efekt znika
431. [Słowo kluczowe [NiddleExpected] — tekst klimatyczny] 박힌 못을 빼기 위해서 잠시 멈춰야한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddleExpected].flavor
   limit: do 120 znaków
   EN: To remove a fixed nail, one must first come to a brief halt.
   PL: Żeby wyjąć wbity gwóźdź, trzeba się na chwilę zatrzymać.
432. [Słowo kluczowe [HowlingCocoon] — nazwa] 고치의 울음소리 - 미약
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoon].name
   kontekst: identyfikator tagu w tekstach: `[HowlingCocoon]`
   limit: do 40 znaków
   EN: Cry of the Cocoon - Frail
   PL: Płacz Kokonu - Nikły
433. [Słowo kluczowe [HowlingCocoon] — opis] - 가끔씩 고치의 울음소리가 들린다.\n- 스킬 최종 위력 +2
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoon].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The Cocoon is crying intermittently.\n- Skill Final Power +2
   PL: - Od czasu do czasu słychać płacz kokonu.\n- Moc końcowa umiejętności +2
434. [Słowo kluczowe [HowlingCocoon] — tekst klimatyczny] 맞는 정보와 틀린 정보를 뒤섞어 말하는 자들은 되려 무지에서 비롯되어 당당하고 그래서 오히려 그 말들을 무시하기 어렵다고한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoon].flavor
   limit: do 170 znaków
   EN: Those who speak in half-truths and misinformation source their confidence from ignorance, which is what makes them so convincing.
   PL: Mówi się, że ci, co mieszają prawdę z fałszem, są pewni siebie właśnie z niewiedzy, i dlatego tak trudno puścić ich słowa mimo uszu.
435. [Słowo kluczowe [HowlingCocoonTwo] — nazwa] 고치의 울음소리 - 악성
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoonTwo].name
   kontekst: identyfikator tagu w tekstach: `[HowlingCocoonTwo]`
   limit: do 40 znaków
   EN: Cry of the Cocoon - Vicious
   PL: Płacz Kokonu - Złośliwy
436. [Słowo kluczowe [HowlingCocoonTwo] — opis] - 고치의 울음소리가 멈추지 않는다.\n- 스킬 최종 위력 +3
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoonTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The Cocoon does not cease its cries.\n- Skill Final Power +3
   PL: - Płacz kokonu nie ustaje.\n- Moc końcowa umiejętności +3
437. [Słowo kluczowe [HowlingCocoonTwo] — tekst klimatyczny] 리지드랑… 셀비지는… 서로 관계없는거라고…. 으드득… 일부러! 일부러! 알고 그러는거지!!!
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=HowlingCocoonTwo].flavor
   limit: do 200 znaków
   EN: Rigid denim... and selvage... have jack to do with each other... Gnnnngh... You know this! You're just tryin' to piss me off, aren't you?! I knew it!!!
   PL: Rigid i selvage… nie mają ze sobą… nic wspólnego… Grr… Specjalnie! Specjalnie! Wiesz o tym i robisz to specjalnie!!!
438. [Słowo kluczowe [MeursaultBuffet] — nazwa] 못 박는 자
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=MeursaultBuffet].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBuffet]`
   limit: do 40 znaków
   EN: He Who Nails
   PL: Ten, który przybija
439. [Słowo kluczowe [MeursaultBuffet] — opis] - 이번 전투에서 자신의 스킬 사용 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 2회)\n- 턴 시작 시 전장에 다른 아군이 있으면, 이번 턴에 피해로 사망하지 않음\n- 퇴각 불가능
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=MeursaultBuffet].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In this Encounter, if this unit uses its Skill, gain 2 E.G.O Resource of the corresponding Affinity (2 times per turn)\n- Turn Start: If another ally is on the field, damage taken by this unit does not kill this unit this turn\n- Cannot Retreat
   PL: - W tej walce przy użyciu umiejętności zyskuje dodatkowo 2 zasoby E.G.O jej typu (2 razy na turę)\n- Jeśli na początku tury na polu walki jest inny sojusznik, w tej turze nie może zginąć od obrażeń\n- Nie może się wycofać
440. [Słowo kluczowe [MeursaultBuffet] — tekst klimatyczny] 황금못을 쥐고 요람을 찢었고 신을 못 박는다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=MeursaultBuffet].flavor
   limit: do 120 znaków
   EN: Gripping the Golden Nail, he has rent the Cradle open and now nails a god upon a point.
   PL: Ze Złotym Gwoździem w garści rozdarł kołyskę i przybija boga.
441. [Słowo kluczowe [Nutrition] — nazwa] 탈취해낸 무언가.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Nutrition].name
   kontekst: identyfikator tagu w tekstach: `[Nutrition]`
   limit: do 40 znaków
   EN: A Seized Something.
   PL: Coś wydartego.
442. [Słowo kluczowe [Nutrition] — opis] - 최댓값 : 5\n- 턴 종료 시 다음 턴에 (수치 x 2)만큼 자신의 맥동 횟수가 증가하고 소멸\n- 소멸 시 수치가 최댓값이면, 다음 턴에 본체 최대 체력의 3%만큼 모든 부위가 보호막 얻음 (이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Nutrition].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn End: Gain +(Stack x 2) Pulsation Count next turn; then, this effect expires\n- If this effect is at max Stack when expiring, all Parts gain Shield equal to 3% of the Core's HP next turn (Shield gained due to this effect does not expire at Turn End)
   PL: - Maks. wartość : 5\n- Na koniec tury licznik Pulsowania na sobie rośnie w następnej turze o (wartość x 2), a efekt znika\n- Jeśli znika przy maks. wartości, w następnej turze wszystkie części zyskują Tarczę równą 3% maks. HP Korpusu (ta Tarcza nie znika na koniec tury)
443. [Słowo kluczowe [Nutrition] — tekst klimatyczny] 상대가 가진 좋아보이는 모든 것은 본래 자신의 것이어야만 하기에, 이것은 탈취가 아닌 정당한 회수일 뿐.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Nutrition].flavor
   limit: do 180 znaków
   EN: Everything desirable in another's possession should have belonged to me from the start. This is not theft, then, but rightful repossession.
   PL: Wszystko, co dobre i cudze, od początku musiało należeć do mnie, więc to nie grabież, tylko słuszne odebranie swego.
444. [Słowo kluczowe [Gourmandise] — nazwa] 폭주
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Gourmandise].name
   kontekst: identyfikator tagu w tekstach: `[Gourmandise]`
   limit: do 40 znaków
   EN: Uncontrollable Rampage
   PL: Szał
445. [Słowo kluczowe [Gourmandise] — opis] - 기본값 : 3\n- 자신의 출혈 3당, 가하는 피해량 +5% (최대 30%)\n- 모든 부위가 흐트러짐 상태가 되지 않으며, 출혈로 받는 피해량 -75%\n- 턴 종료 시 1 감소\n- 효과가 소멸할 때 맥동 횟수를 모두 소모
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Gourmandise].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Deal +5% damage for every 3 Bleed on self (max 30%)\n- All Parts cannot be Staggered; take -75% damage from Bleed\n- Turn End: Lose 1 Stack\n- Consume all Pulsation Count when this effect expires
   PL: - Wartość bazowa : 3\n- Zadawane obrażenia +5% za każde 3 punkty efektu Krwawienie na sobie (maks. 30%)\n- Żadna część nie zostaje przełamana, obrażenia od Krwawienia -75%\n- Na koniec tury maleje o 1\n- Gdy efekt znika, zużywa cały licznik Pulsowania
446. [Słowo kluczowe [Gourmandise] — tekst klimatyczny] 파편화된 육체 기관마다 갈기갈기 찢겨 나갈듯 뛰쳐나가려 한다. 주체할 수 없는 폭주는 되레 몸이 하나가 되게 한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=Gourmandise].flavor
   limit: do 200 znaków
   EN: Every disparate fragment of its anatomy jerks and convulses, trying to rip itself away. Such uncontrollable rampage brings the body together, ironically.
   PL: Każdy z rozszczepionych organów ciała rwie się, by wyskoczyć, choćby na strzępy. Niepohamowany szał, o dziwo, spaja ciało w jedno.
447. [Słowo kluczowe [BuffetSick] — nazwa] 고통 주머니
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetSick].name
   kontekst: identyfikator tagu w tekstach: `[BuffetSick]`
   limit: do 40 znaków
   EN: Sac of Suffering
   PL: Worek Cierpienia
448. [Słowo kluczowe [BuffetSick] — opis] - 최댓값 : 30\n- 턴 종료 시 폭주 효과가 소멸할 때 함께 소멸하며, 다음 턴에 수치 5당 취약 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetSick].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn End: This effect expires when Uncontrollable Rampage effect expires. Then, this unit gains 1 Fragile next turn for every 5 Stacks
   PL: - Maks. wartość : 30\n- Znika na koniec tury razem z efektem Szał; wtedy w następnej turze zyskuje Podatność 1 za każde 5 punktów wartości
449. [Słowo kluczowe [BuffetSick] — tekst klimatyczny] 아픔은 모두 여기에 모인다. 따라서 이 기관이 터질 때 아픔은 더 오롯해진다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetSick].flavor
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This organ is the terminus of all painful sensory inputs.\nWhen it bursts, it will drown out all reason and reveal pain in its most unalloyed form.
   PL: Tu zbiera się cały ból. Dlatego, gdy ten organ pęka, ból staje się tym pełniejszy.
450. [Słowo kluczowe [SavePlacenta] — nazwa] 자기 보호
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SavePlacenta].name
   kontekst: identyfikator tagu w tekstach: `[SavePlacenta]`
   limit: do 40 znaków
   EN: Self-preservation
   PL: Samoobrona
451. [Słowo kluczowe [SavePlacenta] — opis] - 생명줄이 적에게 일방 공격을 당할 때, 수치를 1 소모하여 적의 공격 대상을 몸통으로 변경하고 원호 방어 전용 스킬 사용\n- 턴 종료 시 소멸
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SavePlacenta].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Lifecord is about to take an Unopposed Attack from an enemy, consume 1 Stack to redirect the enemy's targeting to the Body; then, use Assist Defense-exclusive Skill\n- Turn End: This effect expires
   PL: - Gdy Pępowina ma przyjąć atak jednostronny wroga, zużywa 1 punkt wartości, przekierowuje cel na Tułów i używa umiejętności Osłaniania\n- Znika na koniec tury
452. [Słowo kluczowe [BloodyMucus] — nazwa] 세례[적]
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BloodyMucus].name
   kontekst: identyfikator tagu w tekstach: `[BloodyMucus]`
   limit: do 40 znaków
   EN: Baptism [Crimson]
   PL: Chrzest [Szkarłat]
453. [Słowo kluczowe [BloodyMucus] — opis] - 최댓값 : 5\n- 자신의 출혈 위력 3당, 공격 레벨 1 증가 (최대 3)\n- 수치가 최댓값이면, 출혈 피해를 2배로 받으며 출혈 피해로 인해 사망하지 않음\n- 기본 공격 스킬 사용 시, (수치x2)만큼 자신의 출혈 횟수 증가\n- E.G.O 스킬 혹은 수비 스킬 사용 시, 수치 3 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BloodyMucus].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Effect: 5\n- Offense Level +1 for every 3 Bleed Potency on self (max 3)\n- At max Stack, double the amount of damage taken from Bleed; this unit cannot be defeated due to Bleed damage\n- On Base Attack Skill Use, gain +(Stack x 2) Bleed Count\n- On E.G.O Skill or Defense Skill Use, lose 3 Stacks
   PL: - Maks. wartość : 5\n- Poziom ataku +1 za każde 3 punkty mocy Krwawienia na sobie (maks. 3)\n- Przy maks. wartości obrażenia od Krwawienia są podwojone, ale nie można od nich zginąć\n- Przy użyciu podstawowej umiejętności ataku licznik Krwawienia na sobie rośnie o (wartość x 2)\n- Przy użyciu umiejętności E.G.O lub obronnej wartość maleje o 3
454. [Słowo kluczowe [BloodyMucus] — tekst klimatyczny] ‘피로 살을 씻어내라’
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BloodyMucus].flavor
   limit: do 120 znaków
   EN: "Let blood baptize the flesh"
   PL: ‘Obmyj ciało krwią’
455. [Słowo kluczowe [DeterioratingBody] — nazwa] 생의 본능
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=DeterioratingBody].name
   kontekst: identyfikator tagu w tekstach: `[DeterioratingBody]`
   limit: do 40 znaków
   EN: Instinctive Cling to Life
   PL: Instynkt Życia
456. [Słowo kluczowe [DeterioratingBody] — opis] - 최댓값 : 5\n- 체력이 1 미만으로 감소하지 않음\n- 피격 시 1 감소 (스킬당 2회)\n- 턴 종료 시 1 감소. 효과가 소멸하면 사망
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=DeterioratingBody].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- HP does not drop below 1\n- When hit, lose 1 Stack (2 times per Skill)\n- Turn End: Lose 1 Stack; this unit is defeated when this effect expires
   PL: - Maks. wartość : 5\n- HP nie spada poniżej 1\n- Po przyjęciu ciosu maleje o 1 (2 razy na umiejętność)\n- Na koniec tury maleje o 1. Gdy efekt znika, jednostka umiera
457. [Słowo kluczowe [DeterioratingBody] — tekst klimatyczny] 살고자 발악하는 그 모습은 끈질기지만, 결국 끝은 있다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=DeterioratingBody].flavor
   limit: do 140 znaków
   EN: Its instinct to cling to life is tenacious indeed, but in the end, the time comes when one must let go.
   PL: Ta rozpaczliwa walka o życie jest zawzięta, lecz koniec w końcu nadchodzi.
458. [Słowo kluczowe [BuffetFailed] — nazwa] 탈진
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetFailed].name
   kontekst: identyfikator tagu w tekstach: `[BuffetFailed]`
   limit: do 40 znaków
   EN: Exhausted
   PL: Wyczerpanie
459. [Słowo kluczowe [BuffetFailed] — opis] - 최댓값 : 3\n- 수치 1당, 속도 최솟값 -1, 최댓값 -1\n- 턴 시작 시 취약 1 얻음\n- 턴 종료 시 1 감소\n(모든 부위에 적용)
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetFailed].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Min & Max Speed -1 for every Stack\n- Turn Start: Gain 1 Fragile\n- Turn End: Lose 1 Stack\n(Applies on all Parts)
   PL: - Maks. wartość : 3\n- Min. i maks. szybkość -1/pkt\n- Na początku tury zyskuje Podatność 1\n- Na koniec tury maleje o 1\n(dotyczy wszystkich części)
460. [Słowo kluczowe [BuffetFailed] — tekst klimatyczny] 폭주 후에 찾아오는 제약. 힘의 속도와 크기에 따라 세계는 저마다의 형태로 대가를 치르게 한다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=BuffetFailed].flavor
   limit: do 170 znaków
   EN: Every outburst is followed by limitation. The world levies payment in forms proportionate to force and velocity of the outburst.
   PL: Ograniczenie, które przychodzi po szale. Zależnie od prędkości i wielkości siły świat na swój sposób każe za nią płacić.
461. [Słowo kluczowe [EarlyBuffet_LowMorale] — nazwa] 분열
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[EarlyBuffet_LowMorale]`
   limit: do 40 znaków
   EN: Inner Schism
   PL: Rozszczepienie
462. [Słowo kluczowe [EarlyBuffet_LowMorale] — opis] - 사기 저하\n- 방어 레벨 -3\n- 공격 레벨 +3\n- 세례[적]을 5 보유한 대상과 합 진행 시, 합 위력 +2
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Defense Level -3\n- Offense Level +3\n- In a Clash against targets that have 5 Baptism [Crimson], Clash Power +2
   PL: - Niskie morale\n- Poziom obrony -3\n- Poziom ataku +3\n- W starciu z celem, który ma Chrzest [Szkarłat] 5, siła starcia +2
463. [Słowo kluczowe [EarlyBuffet_LowMorale] — tekst klimatyczny] 대체…왜? 나는 어떻게 생겼어? 나는… 뭐야?
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_LowMorale].flavor
   limit: do 120 znaków
   EN: Why... ? How did I... come to exist? What... am I?
   PL: Dlaczego… czemu? Jak ja wyglądam? Czym… jestem?
464. [Słowo kluczowe [EarlyBuffet_Panic] — nazwa] 분열
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_Panic].name
   kontekst: identyfikator tagu w tekstach: `[EarlyBuffet_Panic]`
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Słowo kluczowe [EarlyBuffet_Panic] — opis] - 패닉\n- 방어 레벨 -5\n- 공격 레벨 +3\n- 가하는 피해량 +10%\n- 세례[적]을 3 이상 보유한 대상과 합 진행 시, 합 위력 +3
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_Panic].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Defense Level -5\n- Offense Level +3\n- Deal +10% damage\n- In a Clash against targets that have 3+ Baptism [Crimson], Clash Power +3
   PL: - Panika\n- Poziom obrony -5\n- Poziom ataku +3\n- Zadawane obrażenia +10%\n- W starciu z celem, który ma Chrzest [Szkarłat] 3 lub więcej, siła starcia +3
466. [Słowo kluczowe [EarlyBuffet_Panic] — tekst klimatyczny] 대체…왜? 나는 어떻게 생겼어? 나는… 뭐야?
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=EarlyBuffet_Panic].flavor
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Słowo kluczowe [SisyphusTopaz] — nazwa] 토파즈
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusTopaz].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusTopaz]`
   limit: do 40 znaków
   EN: Topaz
   PL: Topaz
468. [Słowo kluczowe [SisyphusTopaz] — opis] - 효과 없음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusTopaz].desc
   limit: do 120 znaków
   EN: - No effect
   PL: - Brak efektu
469. [Słowo kluczowe [SisyphusAmethyst] — nazwa] 아메시스트
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusAmethyst].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusAmethyst]`
   limit: do 40 znaków
   EN: Amethyst
   PL: Ametyst
470. [Słowo kluczowe [SisyphusAmethyst] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusAmethyst].desc
   limit: do 120 znaków
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1
471. [Słowo kluczowe [SisyphusAmber] — nazwa] 앰버
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusAmber].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusAmber]`
   limit: do 40 znaków
   EN: Amber
   PL: Bursztyn
472. [Słowo kluczowe [SisyphusAmber] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusAmber].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +1
473. [Słowo kluczowe [SisyphusEmerald] — nazwa] 에메랄드
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusEmerald].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusEmerald]`
   limit: do 40 znaków
   EN: Emerald
   PL: Szmaragd
474. [Słowo kluczowe [SisyphusEmerald] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusEmerald].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +1\n- Przy zyskaniu tego efektu zyskuje licznik Ładunku 10 (1 raz na walkę)
475. [Słowo kluczowe [SisyphusGold] — nazwa] 골드
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusGold].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusGold]`
   limit: do 40 znaków
   EN: Gold
   PL: Złoto
476. [Słowo kluczowe [SisyphusGold] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusGold].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +1\n- Przy zyskaniu tego efektu zyskuje licznik Ładunku 10 (1 raz na walkę)\n- Siła starcia +1
477. [Słowo kluczowe [SisyphusRuby] — nazwa] 루비
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusRuby].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusRuby]`
   limit: do 40 znaków
   EN: Ruby
   PL: Rubin
478. [Słowo kluczowe [SisyphusRuby] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +1\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1\n- 최종 위력 +1
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=SisyphusRuby].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +1 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1\n- Final Power +1
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +1\n- Przy zyskaniu tego efektu zyskuje licznik Ładunku 10 (1 raz na walkę)\n- Siła starcia +1\n- Moc końcowa +1
479. [Słowo kluczowe [RougeThreeCocoonShield] — nazwa] 믿음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonShield].name
   kontekst: identyfikator tagu w tekstach: `[RougeThreeCocoonShield]`
   limit: do 40 znaków
   EN: Devotion
   PL: Wiara
480. [Słowo kluczowe [RougeThreeCocoonShield] — opis] - 턴 시작시 수치만큼 보호막을 얻음\n- 보호막이 감소하면 수치도 감소함
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonShield].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain Shield equal to Stack\n- Lose Stack when losing Shield
   PL: - Na początku tury zyskuje Tarczę równą wartości\n- Gdy Tarcza maleje, maleje też wartość
481. [Słowo kluczowe [RougeThreeCocoonShield] — tekst klimatyczny] ‘믿음은 바라는 것들의 실상이요, 바라는 것들의…’
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RougeThreeCocoonShield].flavor
   limit: do 120 znaków
   EN: "Now faith is the substance of things hoped for, the          of things not seen."
   PL: ‘Wiara zaś jest poręką tego, czego się spodziewamy, tego, czego…’
482. [Słowo kluczowe [RisingMadnessSisyphe] — nazwa] 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessSisyphe]`
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Słowo kluczowe [RisingMadnessSisyphe] — opis] - 최댓값 : 2\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 피해량 증가 1, 취약 1 얻음\n· 모든 스킬이 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 1 Damage Up and 1 Fragile\n· Convert Coins on all Skills to Unbreakable Coins\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 2\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Obrażeń 1 i Podatność 1\n· monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
484. [Słowo kluczowe [RisingMadnessSisyphe] — tekst klimatyczny] …될 수 있어.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe].flavor
   (powtórzenie elementu 348 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Słowo kluczowe [RisingMadnessSisyphe2nd] — nazwa] 따가운 햇살
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe2nd].name
   kontekst: identyfikator tagu w tekstach: `[RisingMadnessSisyphe2nd]`
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Słowo kluczowe [RisingMadnessSisyphe2nd] — opis] - 최댓값 : 1\n- 턴 종료 시, 1 감소\n- 턴 시작 시 수치가 0이면 다음 효과가 적용됨\n· 위력 증가 2, 피해량 증가 2, 취약 3 얻음\n· 모든 스킬이 파괴 불가 코인으로 변경됨\n· 턴 종료 시, 다음 턴에 최댓값으로 회복
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe2nd].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: Lose 1 Stack\n- Turn Start: At 0 Stack, apply the following effects:\n· Gain 2 Power Up, 2 Damage Up, and 3 Fragile\n· Convert Coins on all Skills to Unbreakable Coins\n· Turn End: Restore this effect to Max Stack next turn
   PL: - Maks. wartość : 1\n- Na koniec tury maleje o 1\n- Jeśli na początku tury wartość wynosi 0:\n· zyskuje Wzrost Mocy 2, Wzrost Obrażeń 2 i Podatność 3\n· monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\n· na koniec tury w następnej turze wraca do maks. wartości
487. [Słowo kluczowe [RisingMadnessSisyphe2nd] — tekst klimatyczny] 햇빛은 닿는 모든것에 속삭인다. 뜨겁고 따가워져 익어가고 타들어갈지라도 내리쬔다.
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=RisingMadnessSisyphe2nd].flavor
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Słowo kluczowe [WeakWithering_LowMorale] — nazwa] 헝클어진 재봉
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=WeakWithering_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WeakWithering_LowMorale]`
   limit: do 40 znaków
   EN: Messy Sewing
   PL: Splątane Szycie
489. [Słowo kluczowe [WeakWithering_LowMorale] — opis] - 사기 저하\n- 턴 시작시 공격 위력 감소 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=WeakWithering_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Down
   PL: - Niskie morale\n- Na początku tury zyskuje Spadek Mocy Ataku 1
490. [Słowo kluczowe [WeakWithering_Panic] — nazwa] 헝클어진 재봉
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=WeakWithering_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WeakWithering_Panic]`
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Słowo kluczowe [WeakWithering_Panic] — opis] - 패닉\n- 턴 시작시 공격 위력 감소 1, 피해량 감소 1 얻음
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=WeakWithering_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Down and 1 Damage Down
   PL: - Panika\n- Na początku tury zyskuje Spadek Mocy Ataku 1 i Spadek Obrażeń 1
492. [Słowo kluczowe [NiddlePin] — nazwa] 바늘못
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddlePin].name
   kontekst: identyfikator tagu w tekstach: `[NiddlePin]`
   limit: do 40 znaków
   EN: Naildle
   PL: Igłogwóźdź
493. [Słowo kluczowe [NiddlePin] — opis] - 특수 출혈\n- 관통 피해를 받으면, 출혈 횟수 1 증가하고 수치 1 감소\n- 턴 종료시 출혈 1 얻고 수치 1 감소
   źródło: BattleKeywords-a1c10p1.json :: dataList[id=NiddlePin].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Bleed\n- When taking Pierce damage, gain +1 Bleed Count and reduce this effect's Stack by 1\n- Turn End: Gain 1 Bleed and reduce this effect's Stack by 1
   PL: - Specjalne Krwawienie\n- Po otrzymaniu obrażeń od Przebicia licznik Krwawienia rośnie o 1, a wartość maleje o 1\n- Na koniec tury zyskuje Krwawienie 1, a wartość maleje o 1

## Słowa kluczowe bitwy — BattleKeywords-a1c10p2
- plik gry: `BattleKeywords-a1c10p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

494. [Słowo kluczowe [TangleBlackYarn] — nazwa] 뒤엉킴
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TangleBlackYarn].name
   kontekst: identyfikator tagu w tekstach: `[TangleBlackYarn]`
   limit: do 40 znaków
   EN: Tangling
   PL: Splątanie
495. [Słowo kluczowe [TangleBlackYarn] — opis] - 최댓값 : 30\n- 수치당 받는 피해량 +1%\n- 수치 10당 기본 위력 -1\n- 턴 종료 시 수치 3당, 다음 턴에 속박 1 얻음 (최대 10)\n- <color=#ff6000><mark color=#ff000040><b><u>수비 스킬 사용 시</color></mark></b></u> 수치 절반 감소 (소수점 올림)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TangleBlackYarn].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 30\n- Take +1% damage for every Stack\n- Base Power -1 for every 10 Stacks\n- Turn End: Gain 1 Bind next turn for every 3 Stacks (max 10)\n- <color=#ff6000><mark color=#ff000040><b><u>On Defense Skill Use,</color></mark></b></u> lose half of the Stacks (rounded up)
   PL: - Maks. wartość : 30\n- Otrzym. obrażenia +1%/pkt\n- Moc bazowa -1 co 10 pkt\n- Na koniec tury co 3 pkt: na nast. turę Spętanie 1 (maks. 10)\n- <color=#ff6000><mark color=#ff000040><b><u>Przy obronie</color></mark></b></u> wartość -50% (w górę)
496. [Słowo kluczowe [TangleBlackYarn] — tekst klimatyczny] 백화점은 실과 바늘로 얽힌 봉제의 세계. 이제는 바다에서 온것이라해도 그 몸은 실로 변하여 검은 물이 검은 실로 엉켜간다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TangleBlackYarn].flavor
   limit: do 240 znaków
   EN: The department store is a world of sewing, bound together by thread and needle. Even that which came from the sea now finds its body turned to thread, black water tangling into black yarn.
   PL: Dom towarowy to świat szycia, spleciony nicią i igłą. Nawet to, co przybyło z morza, ma teraz ciało przemienione w nić, a czarna woda plącze się w czarną przędzę.
497. [Słowo kluczowe [SickBlackYarn] — nazwa] 뜯겨져 나가는 검은실밥
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SickBlackYarn].name
   kontekst: identyfikator tagu w tekstach: `[SickBlackYarn]`
   limit: do 40 znaków
   EN: Bursting Blackstitch
   PL: Prujące się Czarne Nitki
498. [Słowo kluczowe [SickBlackYarn] — opis] - 최댓값 : 50\n- 수치당 받는 피해량 +1%\n- 턴 시작 시 수치 25당 취약 1 얻음
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SickBlackYarn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Take +1% damage for every Stack\n- Turn Start: Gain 1 Fragile for every 25 Stacks
   PL: - Maks. wartość : 50\n- Otrzymywane obrażenia +1% za każdy punkt\n- Na początku tury zyskuje Podatność 1 za każde 25 punktów wartości
499. [Słowo kluczowe [SickBlackYarn] — tekst klimatyczny] 검은실에서 터져나온 실밥이 터질때마다 비릿하지만 어딘가 그리운 눈물 냄새가 난다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SickBlackYarn].flavor
   limit: do 170 znaków
   EN: Each time a loose strand bursts from the black yarn, it carries the briny scent of tears... strangely nostalgic despite itself.
   PL: Ilekroć z czarnej nici pryska pęknięta nitka, czuć słonawy, a przecież jakoś tęskny zapach łez.
500. [Słowo kluczowe [HeavyBlackYarn] — nazwa] 검게 뭉친 실
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HeavyBlackYarn].name
   kontekst: identyfikator tagu w tekstach: `[HeavyBlackYarn]`
   limit: do 40 znaków
   EN: Clumped Black Threads
   PL: Zbita Czarna Nić
501. [Słowo kluczowe [HeavyBlackYarn] — opis] - 최댓값 : 5\n- 수치 만큼 부위 별 슬롯 가중치 증가\n- 수치 1당, 받는 피해량 +10%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HeavyBlackYarn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Gain Slot Weight equal to Stack (per Part)\n- Take +10% damage for every Stack
   PL: - Maks. wartość : 5\n- Waga slotu każdej części rośnie o wartość efektu\n- Otrzymywane obrażenia +10% za każdy punkt wartości
502. [Słowo kluczowe [HeavyBlackYarn] — tekst klimatyczny] 검은 것은 죽음과 질량의 도상. 검은 바닷물의 물기를 머금은것이 무거워지는것처럼 검은실이 뭉쳐가는것도 같은 결과를 낸다. 모든것을 품고 응어리져 가라앉고 멈춘다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HeavyBlackYarn].flavor
   limit: do 260 znaków
   EN: Black is an image of death and mass. Just as what holds black seawater grows heavy, black thread gains weight as it clumps together. It gathers everything into itself, knots tight, sinks, and stops.
   PL: Czerń jest obrazem śmierci i ciężaru. Jak to, co nasiąka czarną morską wodą, staje się cięższe, tak i zbijanie się czarnej nici kończy się tym samym. Wszystko w siebie bierze, zbryla się, tonie i zastyga.
503. [Słowo kluczowe [HideBlackYarn] — nazwa] 검은 물 웅덩이
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HideBlackYarn].name
   kontekst: identyfikator tagu w tekstach: `[HideBlackYarn]`
   limit: do 40 znaków
   EN: Pool of Black Water
   PL: Kałuża Czarnej Wody
504. [Słowo kluczowe [HideBlackYarn] — opis] - 위력 최댓값 : 6\n- 횟수 최댓값 : 2\n- <color=#ff6000><mark color=#ff000040><b><u>피격 시 위력 1 감소</color></mark></b></u> (스킬당 1회)\n- 턴 종료 시 횟수 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>위력이나 횟수가 0이 되면 소멸</color></mark></b></u>\n- 흐트러짐 상태가 되지 않음\n- 일방 공격 시 가하는 피해량 +100%\n- 받는 피해량 -100%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HideBlackYarn].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Potency: 6\n- Max Count: 2\n- <color=#ff6000><mark color=#ff000040><b><u>When hit, lose 1 Potency</color></mark></b></u> (once per Skill)\n- Turn End: Lose 1 Count\n- <color=#ff6000><mark color=#ff000040><b><u>Expires if Potency or Count reaches 0</color></mark></b></u>\n- Cannot be Staggered\n- On Unopposed Attack, deal +100% damage\n- Take -100% damage
   PL: - Maks. moc : 6\n- Maks. licznik : 2\n- <color=#ff6000><mark color=#ff000040><b><u>Cios: moc -1</color></mark></b></u> (1/umiej.)\n- Koniec tury: licznik -1\n- <color=#ff6000><mark color=#ff000040><b><u>Znika przy 0</color></mark></b></u>\n- Bez przełam.\n- Atak jednostr.: obr. +100%\n- Otrzym. obr. -100%
505. [Słowo kluczowe [HideBlackYarn] — tekst klimatyczny] 이제는 바다도. 수족관도 아닌. 고인 물 웅덩이지만 그 곳은 큰 그리움을 품고있어서 잠시 몸을 숨길 정도의 넉넉한 슬픔은 고여있다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=HideBlackYarn].flavor
   limit: do 200 znaków
   EN: It is neither sea nor aquarium now, only a stagnant pond. Yet the great longing that has settled there holds enough sorrow to momentarily hide the body.
   PL: To już ani morze, ani akwarium, tylko kałuża stojącej wody. Lecz mieści w sobie wielką tęsknotę, więc smutku nazbierało się w niej dość, by na chwilę się tam ukryć.
506. [Słowo kluczowe [AngryBlackYarn] — nazwa] 옛 포식자의 본능
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AngryBlackYarn].name
   kontekst: identyfikator tagu w tekstach: `[AngryBlackYarn]`
   limit: do 50 znaków
   EN: Instinct of the Predator of Eld
   PL: Instynkt Dawnego Drapieżcy
507. [Słowo kluczowe [AngryBlackYarn] — opis] - 이 효과를 보유한 부위 1개당, 모든 부위의 합 위력 +2\n- 대상의 뒤엉킴 수치 3당, 가하는 피해량 +5% (최대 50%)\n- 턴 종료 시 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AngryBlackYarn].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All Parts gain Clash Power +2 for every Part that has this effect\n- Deal +5% damage for every 3 Tangling Stacks on target (max 50%)\n- Expires at Turn End
   PL: - Siła starcia wszystkich części +2 za każdą część z tym efektem\n- Zadawane obrażenia +5% za każde 3 punkty efektu Splątanie celu (maks. 50%)\n- Znika na koniec tury
508. [Słowo kluczowe [AngryBlackYarn] — tekst klimatyczny] 수족관 마다 포식자가 있었다. 백화점의 플로어 매니저처럼. 지금 포식자는 물고기의 모습이지만, 과거 시지프 시스템에서 아쿠아리움에 물고기의 모습은 없었다. 아쿠아리움속에 살았던 자들의 정신은 물고기여도 모습은 사람이었다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AngryBlackYarn].flavor
   limit: do 380 znaków
   EN: Every aquarium had its predator, much like a Floor Manager in the department store. The predator now wears the shape of a fish, but in an earlier Sisyphe System, there were no fish-shaped beings in the Aquarium. The minds of those who lived there may have been fish, but their forms were human.
   PL: Każde akwarium miało swojego drapieżcę. Jak w domu towarowym menedżera piętra. Teraz drapieżca ma postać ryby, ale w dawnym systemie Syzyfa w akwarium ryb nie było. Ci, którzy w nim żyli, mieli umysły ryb, a postać ludzi.
509. [Słowo kluczowe [BlackYarn_LowMorale] — nazwa] 자식 잃은 것
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BlackYarn_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BlackYarn_LowMorale]`
   limit: do 40 znaków
   EN: Bereaved of Child
   PL: To, co straciło dziecko
510. [Słowo kluczowe [BlackYarn_LowMorale] — opis] - 사기 저하\n- 스킬 사용 시 메인 타겟이 뿌이면, 합 위력 +3, 기본 위력 +2\n- 피격 시 뒤엉킴 1 부여 (스킬당 3회)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BlackYarn_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- On Skill Use, if Pwie is the main target, Clash Power +3, Base Power +2\n- When hit, inflict 1 Tangling (3 times per Skill)
   PL: - Niskie morale\n- Jeśli przy użyciu umiejętności głównym celem jest Pwie: siła starcia +3, moc bazowa +2\n- Po przyjęciu ciosu nakłada Splątanie 1 (3 razy na umiejętność)
511. [Słowo kluczowe [BlackYarn_Panic] — nazwa] 자식 잃은 것
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BlackYarn_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BlackYarn_Panic]`
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Słowo kluczowe [BlackYarn_Panic] — opis] - 패닉\n- 모든 공격의 대상을 뿌이로 지정\n- 스킬 사용 시 메인 타겟이 뿌이면, 합 위력 +6, 기본 위력 +4\n- 전투 시작 시 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 피격 시 뒤엉킴 1 부여 (스킬당 6회)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BlackYarn_Panic].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- All Attacks target Pwie\n- On Skill Use, if Pwie is the main target, Clash Power +6, Base Power +4\n- Combat Start: Convert all Skill Coins into Unbreakable Coins\n- When hit, inflict 1 Tangling (6 times per Skill)
   PL: - Panika\n- Wszystkie ataki celują w Pwie\n- Jeśli przy użyciu umiejętności głównym celem jest Pwie: siła starcia +6, moc bazowa +4\n- Na początku walki wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Po przyjęciu ciosu nakłada Splątanie 1 (6 razy na umiejętność)
513. [Słowo kluczowe [FlowerLaurelWreath] — nazwa] 속죄의 월계관
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FlowerLaurelWreath].name
   kontekst: identyfikator tagu w tekstach: `[FlowerLaurelWreath]`
   limit: do 40 znaków
   EN: Laurel Wreath of Atonement
   PL: Wieniec Laurowy Pokuty
514. [Słowo kluczowe [FlowerLaurelWreath] — opis] - 자신의 흐트러짐 선 모두 제거\n- 합 위력 +2\n- 침잠으로 받는 정신 피해 -50% (소수점 버림)\n- 턴 종료시 정신력 10 회복, 다음 턴에 신속 5 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>합 승리시 본인과 조력자를 포함한 모든 아군의 정신력 5 회복</color></mark></b></u>
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FlowerLaurelWreath].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Remove all Stagger Thresholds\n- Clash Power +2\n- Take -50% SP damage from Sinking (rounded down)\n- Turn End: Heal 10 SP and gain 5 Haste next turn\n- <color=#ff6000><mark color=#ff000040><b><u>Clash Win: Heal 5 SP for all allies including this unit and Assist Units</color></mark></b></u>
   PL: - Usuwa własne progi przełamania\n- Siła starcia +2\n- Obr. Poczytal. od Zatonięcia -50% (w dół)\n- Koniec tury: +10 Poczytal., na nast. turę Przyspieszenie 5\n- <color=#ff6000><mark color=#ff000040><b><u>Wygrane starcie: wszyscy sojusznicy (i wsparcie) +5 Poczytal.</color></mark></b></u>
515. [Słowo kluczowe [FlowerLaurelWreath] — tekst klimatyczny] 죄를 고하는 그 모습, 꽃향기 아래에서 피어나라
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FlowerLaurelWreath].flavor
   limit: do 120 znaków
   EN: Let the confession of its sins bloom beneath the fragrance of flowers.
   PL: Niech postać wyznająca grzech rozkwitnie pod wonią kwiatów.
516. [Słowo kluczowe [AlriuneSillage] — nazwa] 잔향
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriuneSillage].name
   kontekst: identyfikator tagu w tekstach: `[AlriuneSillage]`
   limit: do 40 znaków
   EN: Faint Aroma
   PL: Ulotna Woń
517. [Słowo kluczowe [AlriuneSillage] — opis] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriuneSillage].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn End: Take SP damage equal to Stack\n- If this unit took Sinking damage, gain 1 Stack\n- On Tremor Burst, apply 1 ~ 2 Faint Aroma on 3 other random allies\n- At max Stack:\n · Gain 2 Tremor and trigger Tremor Burst on self\n · Take Gloom damage equal to Sinking on self\n · Faint Aroma expires\n · Cannot gain for the rest of the turn\n- On death, apply half of this unit's Faint Aroma Stack randomly between this unit's allies (rounded down)
   PL: - Maks. wartość : 30\n- Na koniec tury obrażenia Poczytalności równe wartości\n- Po obrażeniach od Zatonięcia wartość rośnie o 1\n- Przy Wybuchu Drżenia nakłada na 3 losowych sojuszników (poza sobą) Ulotną Woń 1-2\n- Przy maks. wartości zyskuje Drżenie 2 i następuje Wybuch Drżenia, otrzymuje obrażenia od Przygnębienia równe własnemu Zatonięciu, a Ulotna Woń znika. W tej turze nie można jej zyskać\n- Po śmierci rozdziela losowo między sojuszników połowę własnej Ulotnej Woni (z zaokrągleniem w dół)
518. [Słowo kluczowe [AlriuneSillage] — tekst klimatyczny] 향기는 그리움을. 그리움은 사무침을.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriuneSillage].flavor
   limit: do 120 znaków
   EN: Fragrance begets longing. Longing, in turn, becomes yearning.
   PL: Woń rodzi tęsknotę, a tęsknota ściska serce.
519. [Słowo kluczowe [AlriunePetal] — nazwa] 꽃잎
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriunePetal].name
   kontekst: identyfikator tagu w tekstach: `[AlriunePetal]`
   limit: do 40 znaków
   EN: Petals
   PL: Płatki
520. [Słowo kluczowe [AlriunePetal] — opis] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>3이면 해당 턴에 강력한 스킬을 사용함</color></mark></b></u>\n- 흐트러진 대상에게 가하는 피해량 (자신의 꽃잎 x 10)% 만큼 증가\n- 턴 종료시 1 증가
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriunePetal].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>At 3 Stacks, use a powerful Skill that turn</color></mark></b></u>\n- Deal +(Petals Stack on self x 10)% damage to Staggered targets\n- Turn End: Gain 1 Stack
   PL: - Maks. wartość: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Przy 3: potężna umiejętność w tej turze</color></mark></b></u>\n- Obr. w przełamanych +(Płatki x 10)%\n- Koniec tury: +1
521. [Słowo kluczowe [AlriunePetal] — tekst klimatyczny] 꽃잎 하나, 꽃잎 둘. 그리고 셋.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=AlriunePetal].flavor
   limit: do 120 znaków
   EN: One petal, two petals... and then, three.
   PL: Jeden płatek, drugi płatek. I trzeci.
522. [Słowo kluczowe [ThreadDye] — nazwa] 염색실
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThreadDye].name
   kontekst: identyfikator tagu w tekstach: `[ThreadDye]`
   limit: do 40 znaków
   EN: Dyed Thread
   PL: Farbowana Nić
523. [Słowo kluczowe [ThreadDye] — opis] - 최댓값: 3\n- 효과 보유 시 신속 효과 획득 불가\n- 턴 종료시 다음 턴에 부여될 신속 제거\n- 턴 종료시 위력 만큼 다음 턴에 속박 부여 후 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>최댓값이면, 이번 턴과 다음 턴에 행동 불가를 얻고 소멸</color></mark></b></u>
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThreadDye].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 3\n- Cannot gain Haste while having this effect\n- Turn End: Remove Haste that will be applied next turn\n- Turn End: Gain Bind next turn equal to Potency and lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>At max Stack, gain Immobilize this turn and next turn; then, this effect expires</color></mark></b></u>
   PL: - Maks. wartość: 3\n- Nie można zyskać Przyspieszenia\n- Koniec tury: usuwa Przyspieszenie na nast. turę\n- Na koniec tury nakłada na następną turę Spętanie równe mocy, a potem maleje o 1\n- <color=#ff6000><mark color=#ff000040><b><u>Przy maks. wartości unieruchomienie w tej i nast. turze, efekt znika</color></mark></b></u>
524. [Słowo kluczowe [ThreadDye] — tekst klimatyczny] 실도 못과 같이 당신을 붙잡아 고정시킨다. 정해진 색으로.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThreadDye].flavor
   limit: do 120 znaków
   EN: Like nails, threads will hold you fast, the color of its binds predetermined.
   PL: Nić, jak gwóźdź, chwyta cię i przytwierdza. W wyznaczonym kolorze.
525. [Słowo kluczowe [SpreadingDye] — nazwa] 글로스 미디엄
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SpreadingDye].name
   kontekst: identyfikator tagu w tekstach: `[SpreadingDye]`
   limit: do 40 znaków
   EN: Gloss Medium
   PL: Medium Nabłyszczające
526. [Słowo kluczowe [SpreadingDye] — opis] - 대상에게 속박이 있으면, 출혈 위력 및 횟수 부여량 +1\n- 스킬 사용시 메인 타겟이 염색실이나 타르 염료를 보유했으면, 해당 스킬의 최종 위력 +1, 가하는 피해량 +20%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SpreadingDye].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If target has Bind, inflict 1 more Bleed Potency and Bleed Count\n- On Skill Use, if the main target has Dyed Thread or Tar Dye, the said Skill gains Final Power +1 and deals +20% damage
   PL: - Jeśli cel ma Spętanie: nakładana moc i licznik Krwawienia +1\n- Jeśli przy użyciu umiejętności główny cel ma Farbowaną Nić lub Barwnik Smołowy: moc końcowa tej umiejętności +1, zadawane obrażenia +20%
527. [Słowo kluczowe [SpreadingDye] — tekst klimatyczny] 대부분의 염료는 색이 정해져 있다.\n하지만 이자의 염료에는 정해진 색이 없다.\n거칠게 칠해져 순수한 빛의 반사·굴절만으로 다양한 색을 내비친다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SpreadingDye].flavor
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Most dyes are meant to have a color.\nBut this one's dye has none.\n\nApplied in rough, uneven strokes, it reveals a spectrum of colors through nothing but the reflection and refraction of pure light.
   PL: Większość barwników ma swój kolor.\nAle ten barwnik koloru nie ma.\nNałożony szorstkimi pociągnięciami, mieni się barwami jedynie dzięki odbiciu i załamaniu czystego światła.
528. [Słowo kluczowe [StickyDye] — nazwa] 타르 염료
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=StickyDye].name
   kontekst: identyfikator tagu w tekstach: `[StickyDye]`
   limit: do 40 znaków
   EN: Tar Dye
   PL: Barwnik Smołowy
529. [Słowo kluczowe [StickyDye] — opis] - 최댓값: 1\n- 속도 최솟값, 최댓값 1 감소 (최소 1)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=StickyDye].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Min & Max Speed -1 (min 1)
   PL: - Maks. wartość: 1\n- Minimalna i maks. szybkość -1 (co najmniej 1)
530. [Słowo kluczowe [StickyDye] — tekst klimatyczny] 염료가 달라 붙어 발을 떼기 어렵다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=StickyDye].flavor
   limit: do 120 znaków
   EN: The dye clings, making every step harder to take.
   PL: Barwnik przywiera tak, że trudno oderwać stopy.
531. [Słowo kluczowe [ChargeKhaki] — nazwa] 표류 관성
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ChargeKhaki].name
   kontekst: identyfikator tagu w tekstach: `[ChargeKhaki]`
   limit: do 40 znaków
   EN: Inertia of Drifting
   PL: Bezwład Dryfu
532. [Słowo kluczowe [ChargeKhaki] — opis] - 특수 충전\n- 횟수 최댓값 : 20\n- 충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음\n- 턴 종료 시, 횟수 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ChargeKhaki].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge\n- Max Count: 20\n- Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency and Count\n- Turn End: Lose 1 Count
   PL: - Specjalny Ładunek\n- Maks. licznik : 20\n- Efekty zwiększające i zmniejszające moc i licznik Ładunku działają na niego tak samo\n- Na koniec tury licznik maleje o 1
533. [Słowo kluczowe [ChargeKhaki] — tekst klimatyczny] 표류하는 자들은 흐름을 바꿀 수는 없어도 흐름을 공고히 하고 흐름 속에서 자신의 일을 한다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ChargeKhaki].flavor
   limit: do 210 znaków
   EN: Those who are carried by the tide like buoys may not be able to change the flow of things, but they can still bolster the tide and commit to their acts within.
   PL: Dryfujący nie mogą zmienić prądu, ale umacniają go i robią w nim swoje.
534. [Słowo kluczowe [FinishedFabric] — nazwa] 재단된 원단
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FinishedFabric].name
   kontekst: identyfikator tagu w tekstach: `[FinishedFabric]`
   limit: do 40 znaków
   EN: Cut Fabric
   PL: Przykrojona Tkanina
535. [Słowo kluczowe [FinishedFabric] — opis] - 최댓값 : 30\n- 충전 횟수(특수 충전 포함)를 획득하거나 소모하는 스킬의 피해량 +(수치)% (최대 30%)\n- 턴 종료 시, 5 감소\n· 이번 턴에 보호막이 파괴되었으면, 대신 10 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FinishedFabric].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Skills that gain or consume Charge Count (including Unique Charge) deal +(Stack)% damage (max 30%)\n- Turn End: Lose 5 Stacks\n  · If Shield was broken this turn, lose 10 Stacks instead
   PL: - Maks. wartość : 30\n- Obrażenia umiejętności zyskujących lub zużywających licznik Ładunku (także specjalnego) +(wartość)% (maks. 30%)\n- Na koniec tury maleje o 5\n· Jeśli w tej turze Tarcza została zniszczona, maleje zamiast tego o 10
536. [Słowo kluczowe [FinishedFabric] — tekst klimatyczny] 저마다의 기능을 가진 원단은 제대로 재단되어야만 제 기능을 발휘한다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=FinishedFabric].flavor
   limit: do 120 znaków
   EN: Fabrics with functions of their own can only serve their purpose when properly cut.
   PL: Tkanina o własnym przeznaczeniu spełni je tylko wtedy, gdy zostanie właściwie skrojona.
537. [Słowo kluczowe [LargeTailoringShears] — nazwa] 꽃가위
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LargeTailoringShears].name
   kontekst: identyfikator tagu w tekstach: `[LargeTailoringShears]`
   limit: do 40 znaków
   EN: Blossom Scissors
   PL: Nożyce do Kwiatów
538. [Słowo kluczowe [LargeTailoringShears] — opis] - 최댓값 : 3\n- 수감자에게 가하는 피해량 +(5 + 수치 x 5)% (최대 20%)\n- 수선 대상을 보유한 수감자에게 스킬 사용 시, 수치만큼 합 위력이 증가
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LargeTailoringShears].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Deal +(5 + Stack x 5)% damage against Sinners (max 20%)\n- On Skill Use against Alteration Target Sinners, gain Clash Power equal to Stack
   PL: - Maks. wartość : 3\n- Obrażenia zadawane Grzesznikom +(5 + wartość x 5)% (maks. 20%)\n- Przy użyciu umiejętności na Grzeszniku z efektem Cel Przeróbki siła starcia rośnie o wartość efektu
539. [Słowo kluczowe [LargeTailoringShears] — tekst klimatyczny] 지하에서 만들어진 원초의 재료를 끊어 내기 위한 가위는 더욱 특별하고 거대하다. 처음으로 직조된 천을 자르고 잘라 왔던 이 가위에서 꽃이 피어나는 건 근원을 잘라 왔기 때문이며, 자연스러운 현상이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LargeTailoringShears].flavor
   limit: do 370 znaków
   EN: The scissors used to sever the primordial materials produced underground are larger and more extraordinary still. These scissors have cut and recut the very first cloth ever woven. That flowers should bloom from them is only natural, for they have always cut things at their very roots.
   PL: Nożyce do przecinania pierwotnego materiału, który powstał w podziemiu, są szczególne i ogromne. Kwiat rozkwitający na tych nożycach, które tyle razy cięły pierwszą utkaną tkaninę, to zjawisko naturalne, bo cięły u samego źródła.
540. [Słowo kluczowe [TailoringTarget] — nazwa] 수선 대상
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TailoringTarget].name
   kontekst: identyfikator tagu w tekstach: `[TailoringTarget]`
   limit: do 40 znaków
   EN: Alteration Target
   PL: Cel Przeróbki
541. [Słowo kluczowe [TailoringTarget] — opis] - 속도 최솟값, 최댓값 +5\n- 이번 턴에 처음으로 사용하는 스킬의 합 위력 +3\n- 전투 시작 시 수비 스킬을 장착하였다면, 수선사 아네트에게 받는 피해량이 80%만큼 감소\n- 턴 종료 시, 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TailoringTarget].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +5\n- This turn's first-used Skill gains Clash Power +3\n- Combat Start: If this unit has an equipped Defense Skill, take -80% damage from Annette the Alterationist\n- Turn End: Lose 1 Stack
   PL: - Minimalna i maks. szybkość +5\n- Siła starcia pierwszej umiejętności użytej w tej turze +3\n- Z umiejętnością obronną wyposażoną na początku walki obrażenia otrzymywane od Krawcowej Annette maleją o 80%\n- Na koniec tury maleje o 1
542. [Słowo kluczowe [TailoringTarget] — tekst klimatyczny] 사람에 맞춰 옷을 수선하는 것이 아니라, 옷에 맞춰 사람을 수선한다. 이곳에서는 옷이 사람을 결정하기에, 옷은 보존하고 대신 사람을 수선하는 것이 가치를 지키고, 고객을 위하는 일이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=TailoringTarget].flavor
   limit: do 310 znaków
   EN: Rather than altering the clothes to fit the person, she alters the person to fit the clothes. Here, clothes are what define the wearer; preserving the garment and altering the person is how worth is protected and how the customer is served.
   PL: Nie ubranie przerabia się pod człowieka, lecz człowieka pod ubranie. Tutaj to strój stanowi o człowieku, więc zachować strój, a przerobić człowieka, znaczy chronić wartość i służyć klientowi.
543. [Słowo kluczowe [ScissorsMark] — nazwa] 마름질 표식
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ScissorsMark].name
   kontekst: identyfikator tagu w tekstach: `[ScissorsMark]`
   limit: do 40 znaków
   EN: Mark of Shearing
   PL: Znak Kroju
544. [Słowo kluczowe [ScissorsMark] — opis] - 최댓값 : 9\n- 수치만큼 방어 레벨이 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ScissorsMark].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- Lose Defense Level equal to Stack
   PL: - Maks. wartość : 9\n- Poziom obrony maleje o wartość efektu
545. [Słowo kluczowe [ScissorsMark] — tekst klimatyczny] 옷감이나 재목 따위를 치수에 맞게 베어 내기 위한 표식
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ScissorsMark].flavor
   limit: do 120 znaków
   EN: A cutting mark used to trim fabric and other materials to the required measurements.
   PL: Znak do przycinania tkaniny czy budulca na wymiar
546. [Słowo kluczowe [DamagedFabric] — nazwa] 재단되어버린
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=DamagedFabric].name
   kontekst: identyfikator tagu w tekstach: `[DamagedFabric]`
   limit: do 40 znaków
   EN: Sheared Apart
   PL: Rozkrojenie
547. [Słowo kluczowe [DamagedFabric] — opis] - 최댓값 : 30\n- 턴 시작 시, 수치 6당 체력 회복 감소 1 얻음 (최대 5)\n- ‘패턴 따기’, ‘쉬르필 아 라 셴’ 스킬과 합 진행 시, 수치만큼 합 위력이 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=DamagedFabric].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn Start : Gain 1 HP Healing Down for every 6 Stacks (max 5)\n- Upon Clashing against "Patterning" or "Surfile à la Chaîne", lose Clash Power equal to Stack
   PL: - Maks. wartość : 30\n- Na początku tury zyskuje Osłabienie Leczenia HP 1 za każde 6 punktów wartości (maks. 5)\n- W starciu z umiejętnościami ‘Kopiowanie Wykroju’ i ‘Surfile à la Chaîne’ siła starcia maleje o wartość efektu
548. [Słowo kluczowe [DamagedFabric] — tekst klimatyczny] 마름질된 천은 다시 꿰매더라도 패치워크가 될 뿐, 여러 가닥으로 이어졌던 원래의 천으로는 되돌아갈 수 없다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=DamagedFabric].flavor
   limit: do 210 znaków
   EN: Once the fabric has been cut apart, sewing the scraps back together only makes patchwork. It can never return to a single fabric woven from its original threads.
   PL: Skrojonej tkaniny, choćby ją zszyć na nowo, nie da się zmienić w nic prócz patchworku; nie wróci do tego, czym była, spleciona z wielu nitek.
549. [Słowo kluczowe [ThirdTailor_LowMorale] — nazwa] 손떨림
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ThirdTailor_LowMorale]`
   limit: do 40 znaków
   EN: Trembling Hands
   PL: Trzęsące się Ręce
550. [Słowo kluczowe [ThirdTailor_LowMorale] — opis] - 사기 저하\n받는 피해량 +7.5%\n피격받을 때마다 자신의 진동 횟수 1 증가 (스킬당 1회, 턴당 최대 5)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +7.5% damage\n- Every time this unit is hit, gain +1 Tremor Count (once per Skill, max 5 per turn)
   PL: - Niskie morale\nOtrzymywane obrażenia +7,5%\nPo każdym przyjęciu ciosu licznik Drżenia na sobie rośnie o 1 (1 raz na umiejętność, maks. 5 na turę)
551. [Słowo kluczowe [ThirdTailor_LowMorale] — tekst klimatyczny] 손이 떨리면, 가위질도 흔들려… 이대로는 재단할 수 없어…
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_LowMorale].flavor
   limit: do 160 znaków
   EN: My hands are starting to shake, and even the scissors won't stay steady... I won't be able to cut the pattern anymore...
   PL: Gdy drżą ręce, drży i cięcie… w tym stanie nie skroję…
552. [Słowo kluczowe [ThirdTailor_Panic] — nazwa] 손떨림
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ThirdTailor_Panic]`
   (powtórzenie elementu 549 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Słowo kluczowe [ThirdTailor_Panic] — opis] - 패닉\n받는 피해량 +15%\n피격받을 때마다 자신의 진동 위력 1, 진동 횟수 1 증가 (스킬당 1회, 턴당 최대 5)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Take +15% damage\n- Every time this unit is hit, gain 1 Tremor Potency and +1 Tremor Count (once per Skill, max 5 per turn)
   PL: - Panika\nOtrzymywane obrażenia +15%\nPo każdym przyjęciu ciosu moc i licznik Drżenia na sobie rosną o 1 (1 raz na umiejętność, maks. 5 na turę)
554. [Słowo kluczowe [ThirdTailor_Panic] — tekst klimatyczny] 손이 떨리면, 가위질도 흔들려… 이대로는 재단할 수 없어…
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThirdTailor_Panic].flavor
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Słowo kluczowe [GoldenLeatherEnhance] — nazwa] 따갑게 내리쬐는 햇살[바느질의 왕]
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenLeatherEnhance].name
   kontekst: identyfikator tagu w tekstach: `[GoldenLeatherEnhance]`
   limit: do 70 znaków
   EN: Shower of Stinging Sunshine [King of Needleworks]
   PL: Palące Promienie Słońca [Król Szycia]
556. [Słowo kluczowe [GoldenLeatherEnhance] — opis] 대상의 바늘못 3당 자신의 스킬 최종 위력 +1 (최대 3)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenLeatherEnhance].desc
   limit: do 120 znaków
   EN: Skill Final Power +1 for every 3 Naildle on the target (max 3)
   PL: Moc końcowa własnych umiejętności +1 za każde 3 punkty efektu Igłogwóźdź celu (maks. 3)
557. [Słowo kluczowe [GoldenLeatherEnhance] — tekst klimatyczny] ‘듣지 않아도돼. 들리지 않게하면돼. 네가 원한다면 그렇게 하는거야. 부정하지 않아도돼.’
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenLeatherEnhance].flavor
   limit: do 170 znaków
   EN: "You don't have to listen anymore. You only have to make it so you cannot hear them. Simply do what you want. Don't deny yourself."
   PL: ‘Nie musisz słuchać. Wystarczy, że nie będziesz słyszeć. Skoro tego chcesz, tak właśnie zrób. Nie musisz temu zaprzeczać.’
558. [Słowo kluczowe [NoirShieldUp] — nazwa] 검은 신의 가호
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldUp].name
   kontekst: identyfikator tagu w tekstach: `[NoirShieldUp]`
   limit: do 40 znaków
   EN: Blessing of the Obsidian God
   PL: Błogosławieństwo Czarnego Boga
559. [Słowo kluczowe [NoirShieldUp] — opis] - 위력 최댓값 : 999\n- 횟수 기본값 : 2\n- 흐트러짐 면역\n- 턴 시작시 수치만큼 부위가 보호막 얻음\n- 이 효과는 보호막 관리 효과로 취급됨\n- 보호막이 감소하면 수치도 감소함\n- 턴 종료시 횟수 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldUp].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 999\n- Base Count: 2\n- Cannot be Staggered\n- Turn Start: The Part gains Shield equal to Stack\n- This effect counts as a "Shield Management" effect\n- Lose Stack when losing Shield\n- Turn End: Lose 1 Count
   PL: - Maks. moc : 999\n- Licznik bazowy : 2\n- Niewrażliwość na przełamanie\n- Na początku tury część zyskuje Tarczę równą wartości\n- Ten efekt liczy się jako efekt zarządzający Tarczą\n- Gdy Tarcza maleje, maleje też wartość\n- Na koniec tury licznik maleje o 1
560. [Słowo kluczowe [NoirShieldUp] — tekst klimatyczny] 검은 신. 검은 거인. 망치의 신부. 보존의 권능을 담당하는 백화점의 검은 신이 가장 직접적인 접촉적 가호. 망치는 단단하며 검은색은 모든것을 흡수하여 정지시킨다. 마치 죽음의 속성처럼.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldUp].flavor
   limit: do 390 znaków
   EN: The Obsidian God. The Obsidian Giant. The Chaplain of the Hammer. The Obsidian God of the Grand Magasin, whose domain is the power of preservation, grants his blessing through direct contact. The hammer is hard, and its black hue absorbs all things and brings them to a halt... much like death itself.
   PL: Czarny bóg. Czarny olbrzym. Oblubienica młota. Najbardziej bezpośrednie, dotykalne błogosławieństwo czarnego boga domu towarowego, władającego mocą zachowania. Młot jest twardy, a czerń wszystko wchłania i zatrzymuje. Niczym przymiot śmierci.
561. [Słowo kluczowe [NoirShieldPiece] — nazwa] 묵시적 형벌
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldPiece].name
   kontekst: identyfikator tagu w tekstach: `[NoirShieldPiece]`
   limit: do 40 znaków
   EN: Apocalyptic Vengeance
   PL: Apokaliptyczna Kara
562. [Słowo kluczowe [NoirShieldPiece] — opis] - 최댓값 : 2\n- 받는 피해량 -10%\n- 수치가 2면, 최종 위력 -2
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldPiece].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take -10% damage\n- At 2 Stacks, Final Power -2
   PL: - Maks. wartość : 2\n- Otrzymywane obrażenia -10%\n- Przy wartości 2 moc końcowa -2
563. [Słowo kluczowe [NoirShieldPiece] — tekst klimatyczny] 가상의 질량 조각이 몸을 짓누르는듯하다. 거인의 형벌을 유사하게 구현한것. 언약에 따르면 높은곳으로 향하는것은 무거운 돌을 떠안고 묵묵히 오르는 형벌과 같다고 한다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirShieldPiece].flavor
   limit: do 300 znaków
   EN: It feels as though a fragment of imaginary mass is pressing down upon the body—a crude imitation of a Giant's punishment. According to the covenant, ascending to a higher place is akin to bearing a heavy boulder and climbing in silence.
   PL: Jakby ciało przygniatał urojony okruch masy. Marne naśladownictwo kary Olbrzyma. Według przymierza droga ku górze jest jak kara, w której milcząco wspina się z ciężkim głazem w objęciach.
564. [Słowo kluczowe [VibrationResonance] — nazwa] 보존 상쇄
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=VibrationResonance].name
   kontekst: identyfikator tagu w tekstach: `[VibrationResonance]`
   limit: do 40 znaków
   EN: Negation of Conservation
   PL: Zniesienie Zachowania
565. [Słowo kluczowe [VibrationResonance] — opis] - 최댓값 : 2\n- 진동 폭발로 받는 피해량, 흐트러짐 피해량 -90%\n- 가하는 피해량 +20%\n- 턴 종료시 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=VibrationResonance].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take -90% damage from Tremor Burst; -90% to Stagger Threshold raised\n- Deal +20% damage\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 2\n- Obrażenia i obrażenia przełamania od Wybuchu Drżenia -90%\n- Zadawane obrażenia +20%\n- Na koniec tury maleje o 1
566. [Słowo kluczowe [VibrationResonance] — tekst klimatyczny] 보존하고자하는 그 모든 움직임에 대한 반대 파장으로의 흔들림은 보존이 성립되지 못하게 한다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=VibrationResonance].flavor
   limit: do 170 znaków
   EN: A counterwave set against every motion that seeks preservation shakes preservation itself apart, preventing it from taking hold.
   PL: Kołysanie przeciwną falą wobec każdego ruchu, który chce zachować, nie pozwala zachowaniu zaistnieć.
567. [Słowo kluczowe [NoirField] — nazwa] 보존 신역
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirField].name
   kontekst: identyfikator tagu w tekstach: `[NoirField]`
   limit: do 40 znaków
   EN: Sanctum of Conservation
   PL: Święta Domena Zachowania
568. [Słowo kluczowe [NoirField] — opis] - 최댓값 : 2\n- 턴 시작 시, 잃은 체력 20%당 위력 증가 1, 피해량 증가 1 얻음 (각각 최대 3)\n- 턴 시작시 모든 누아르 소속 아군의 스킬 최종 위력이 이 버프 수치만큼 증가\n\n- 수치가 1 이상이면, 턴 시작시 자신을 포함한 누아르 소속인 모든 대상에게 아래 효과 적용\n· 정신력 +10\n· 공격 위력 +2\n· 방어 레벨 +2\n\n- 수치가 2 이상이면, 턴 시작시 누아르 소속이 아닌 모든 적에게 아래 효과 적용\n· 속도 최댓값 -1\n· 공격 레벨 -6\n· 방어 레벨 -2
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirField].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn Start: Gain 1 Power Up and 1 Damage Up for every 20% missing HP (max 3 respectively)\n- Turn Start: All "Le Noir" allies' Skills gain Final Power equal to Stack\n\n- Turn Start: At 1+ Stack, apply the following effects to all "Le Noir" allies, including this unit:\n · SP +10\n · Attack Power +2\n · Defense Level +2\n\n- Turn Start: At 2+ Stacks, apply the following effects to all non-"Le Noir" enemies:\n · Max Speed -1\n · Offense Level -6\n · Defense Level -2
   PL: - Maks. wartość : 2\n- Na początku tury za każde 20% utraconego HP zyskuje Wzrost Mocy 1 i Wzrost Obrażeń 1 (maks. po 3)\n- Na początku tury moc końcowa umiejętności wszystkich sojuszników z Le Noir rośnie o wartość tego efektu\n\n- Przy wartości co najmniej 1 na początku tury wszystkie cele z Le Noir, w tym ta jednostka, otrzymują:\n· Poczytalność +10\n· Moc ataku +2\n· Poziom obrony +2\n\n- Przy wartości co najmniej 2 na początku tury wszyscy wrogowie spoza Le Noir otrzymują:\n· Maks. szybkość -1\n· Poziom ataku -6\n· Poziom obrony -2
569. [Słowo kluczowe [NoirField] — tekst klimatyczny] 르누아르가 추구하는 보존의 가치가 보존되는 영역. 보존하는것을 보존하기위한 모든 르누아르적 행동이 이 영역안에서 이롭게 보존된다.이 영역은 영원한 보존의 영역이자 죽음에 한없이 가까워지고자하는 충동이 자극되는 영역이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirField].flavor
   limit: do 320 znaków
   EN: A sanctuary in which the value of conservation pursued by Le Noir is preserved. Within it, the Noirs' preservative actions are retained to their benefit. It is a realm of eternal conservation—a place that stirs the drive to infinitely approach death.
   PL: Domena, w której zachowana zostaje wartość zachowania, ku której dąży Le Noir. Każde lenoirowskie działanie służące zachowaniu zachowywanego zostaje w niej korzystnie zachowane. To domena wiecznego zachowania i zarazem miejsce, w którym budzi się pragnienie, by bez końca zbliżać się do śmierci.
570. [Słowo kluczowe [NoirSquareCollapse] — nazwa] 진형 붕괴
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirSquareCollapse].name
   kontekst: identyfikator tagu w tekstach: `[NoirSquareCollapse]`
   limit: do 40 znaków
   EN: Formation Collapse
   PL: Załamanie Szyku
571. [Słowo kluczowe [NoirSquareCollapse] — opis] - 최댓값 : 10\n- 수치만큼 방어 레벨 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirSquareCollapse].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Lose Defense Level equal to Stack
   PL: - Maks. wartość : 10\n- Poziom obrony maleje o wartość efektu
572. [Słowo kluczowe [NoirSquareCollapse] — tekst klimatyczny] 각자가 맡은 바를 자리에서 충실히 이행할거라 생각한 믿음이 무너질때 균열에서 의심이 싹튼다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirSquareCollapse].flavor
   limit: do 170 znaków
   EN: When faith—the faith that each will dutifully carry out their assigned role—begins to crumble, doubt takes root in the cracks.
   PL: Gdy pęka wiara, że każdy wiernie spełni na swoim miejscu to, co do niego należy, w szczelinie kiełkuje zwątpienie.
573. [Słowo kluczowe [NoirNail] — nazwa] 약속된 못
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirNail].name
   kontekst: identyfikator tagu w tekstach: `[NoirNail]`
   limit: do 40 znaków
   EN: Promised Nail
   PL: Obiecany Gwóźdź
574. [Słowo kluczowe [NoirNail] — opis] - 최댓값 : 3\n- 자신에게 진동 폭발 발생 시,\n· 자신의 진동 위력만큼 나태 피해를 입음\n· 취약 1 얻음\n· 수치 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirNail].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When Tremor Burst is triggered on this unit,\n · Take Sloth damage equal to Tremor Potency on self\n · Gain 1 Fragile\n · Lose 1 Stack
   PL: - Maks. wartość : 3\n- Gdy na sobie nastąpi Wybuch Drżenia:\n· otrzymuje obrażenia od Lenistwa równe mocy Drżenia na sobie\n· zyskuje Podatność 1\n· wartość maleje o 1
575. [Słowo kluczowe [NoirNail] — tekst klimatyczny] 약속의 망치는 반드시 못을 박기로 약속됐다. 그렇기에 망치가 휘둘러진다면 그곳에 못이 없더라도 못이 있어야한다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=NoirNail].flavor
   limit: do 190 znaków
   EN: The promised hammer is bound by promise to drive in a nail. Therefore, whenever the hammer falls, a nail must exist there... even if there is none.
   PL: Młot obietnicy przyrzekł, że wbije gwóźdź bez wyjątku. Kiedy więc opada, gwóźdź musi tam być, nawet jeśli go nie ma.
576. [Słowo kluczowe [BuffetField] — nazwa] 르 보미스망 (Le Vomissement)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField].name
   kontekst: identyfikator tagu w tekstach: `[BuffetField]`
   limit: do 40 znaków
   EN: Le Vomissement
   PL: Le Vomissement
577. [Słowo kluczowe [BuffetField] — opis] - 전투에 등장한 후, 2턴마다 턴 시작시 르 보미스망의 영향 범위가 확산됨\n· 1단계 : 뿌이\n· 2단계 : 모든 아군 수감자에게 적용\n· 3단계 : 모든 대상에게 적용
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - After entering the Encounter, Le Vomissement's influence expands at Turn Start every 2 turns\n· Stage 1: Pwie\n· Stage 2: All allied Sinners\n· Stage 3: All targets
   PL: - Od pojawienia się w walce zasięg Le Vomissement rozszerza się na początku tury co 2 tury\n· Stadium 1 : Pwie\n· Stadium 2 : wszyscy sojuszniczy Grzesznicy\n· Stadium 3 : wszystkie cele
578. [Słowo kluczowe [BuffetField] — tekst klimatyczny] 생존하기 위해, 성장하기 위해 먹어치운 것들은 밖의 것은 내 것이되었고, 다시 분출되어 내 것은 밖의 것이 되어버린다. 이것은 반복적이고 확장적이며 고갈적이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField].flavor
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What is devoured for survival, for growth, incorporates what was outside into what is mine. Then it is expelled once more, and what was mine becomes part of the outside.\n\nIt is cyclical, expansive, and consumptive.
   PL: To, co pożarte, by przeżyć, by rosnąć, z zewnętrznego staje się moim, a potem znów tryska i moje staje się zewnętrznym. I tak w kółko, coraz szerzej, aż do wyczerpania.
579. [Słowo kluczowe [BuffetField_0] — nazwa] 르 보미스망 (Le Vomissement)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_0].name
   kontekst: identyfikator tagu w tekstach: `[BuffetField_0]`
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Słowo kluczowe [BuffetField_0] — opis] - 전투에 등장한 후, 2턴마다 턴 시작시 르 보미스망의 영향 범위가 확산됨
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_0].desc
   limit: do 130 znaków
   EN: - After entering the Encounter, Le Vomissement's influence expands at Turn Start every 2 turns
   PL: - Od pojawienia się w walce zasięg Le Vomissement rozszerza się na początku tury co 2 tury
581. [Słowo kluczowe [BuffetField_0] — tekst klimatyczny] 생존하기 위해, 성장하기 위해 먹어치운 것들은 밖의 것은 내 것이되었고, 다시 분출되어 내 것은 밖의 것이 되어버린다. 이것은 반복적이고 확장적이며 고갈적이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_0].flavor
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Słowo kluczowe [BuffetField_1] — nazwa] 르 보미스망 (Le Vomissement)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_1].name
   kontekst: identyfikator tagu w tekstach: `[BuffetField_1]`
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Słowo kluczowe [BuffetField_1] — opis] - 전투에 등장한 후, 2턴마다 턴 시작시 르 보미스망의 영향 범위가 확산됨
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_1].desc
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Słowo kluczowe [BuffetField_1] — tekst klimatyczny] 생존하기 위해, 성장하기 위해 먹어치운 것들은 밖의 것은 내 것이되었고, 다시 분출되어 내 것은 밖의 것이 되어버린다. 이것은 반복적이고 확장적이며 고갈적이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_1].flavor
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Słowo kluczowe [BuffetField_2] — nazwa] 르 보미스망 (Le Vomissement)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_2].name
   kontekst: identyfikator tagu w tekstach: `[BuffetField_2]`
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Słowo kluczowe [BuffetField_2] — opis] - 전투에 등장한 후, 2턴마다 턴 시작시 르 보미스망의 영향 범위가 확산됨
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_2].desc
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Słowo kluczowe [BuffetField_2] — tekst klimatyczny] 생존하기 위해, 성장하기 위해 먹어치운 것들은 밖의 것은 내 것이되었고, 다시 분출되어 내 것은 밖의 것이 되어버린다. 이것은 반복적이고 확장적이며 고갈적이다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetField_2].flavor
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Słowo kluczowe [GourmandiseAlly] — nazwa] 폭주
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GourmandiseAlly].name
   kontekst: identyfikator tagu w tekstach: `[GourmandiseAlly]`
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Słowo kluczowe [GourmandiseAlly] — opis] - 기본 위력 +1, 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 자신의 출혈 3당, 가하는 피해량 +5% (최대 30%), 대상의 체력 회복량 +10% (최대 100%, 소수점 버림)\n- 흐트러짐 상태가 되지 않으며, 출혈로 받는 피해량 -90% (강제 흐트러짐 제외)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GourmandiseAlly].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Power +1, convert all Coins on all Skills into Unbreakable Coins\n- Deal +5% damage for every 3 Bleed on self (max 30%); heal +10% more HP on target (max 100%, rounded down)\n- Cannot be Staggered; take -90% damage from Bleed (excluding forced Staggers)\n- Turn End: Lose 1 Stack
   PL: - Moc bazowa +1, wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Za każde 3 punkty efektu Krwawienie na sobie zadawane obrażenia +5% (maks. 30%) i leczenie HP celu +10% (maks. 100%, z zaokrągleniem w dół)\n- Nie zostaje przełamany, obrażenia od Krwawienia -90% (poza przełamaniem wymuszonym)\n- Na koniec tury maleje o 1
590. [Słowo kluczowe [GourmandiseAlly] — podsumowanie] 스킬이 강화됨
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GourmandiseAlly].summary
   limit: do 120 znaków
   EN: Skills are strengthened
   PL: Umiejętności zostają wzmocnione
591. [Słowo kluczowe [BloodyMucusAlly] — nazwa] 세례[적]
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BloodyMucusAlly].name
   kontekst: identyfikator tagu w tekstach: `[BloodyMucusAlly]`
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Słowo kluczowe [BloodyMucusAlly] — opis] - 최댓값 : 3\n- 공격 스킬 사용 시, 수치만큼 자신의 출혈 횟수 증가 (스킬당 1회)\n- 수비 스킬 사용 시, 수치 1 감소\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BloodyMucusAlly].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- On Attack Skill Use, gain Bleed Count equal to Stack (once per Skill)\n- On Defense Skill Use, lose 1 Stack\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość : 3\n- Atak: licznik Krwawienia +(wartość) (1/umiej.)\n- Obrona: wartość -1\n- Na koniec tury maleje o 1
593. [Słowo kluczowe [BuffetGold] — nazwa] 황금계시
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGold].name
   kontekst: identyfikator tagu w tekstach: `[BuffetGold]`
   limit: do 40 znaków
   EN: Golden Revelation
   PL: Złote Objawienie
594. [Słowo kluczowe [BuffetGold] — opis] - 최댓값 : 5\n- 수치 1당, 받는 피해량 +5%\n- 수치가 최댓값이면, 출혈이 있을 때 받는 피해량 +10%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGold].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Speed: 5\n- Take +5% damage for every Stack\n- At max Stack, take +10% damage if this unit has Bleed
   PL: - Maks. wartość : 5\n- Otrzymywane obrażenia +5% za każdy punkt\n- Przy maks. wartości, gdy ma Krwawienie, otrzymywane obrażenia +10%
595. [Słowo kluczowe [BuffetGold] — tekst klimatyczny] 금빛은 아이를 인도한다. 다음은 누구를 해해야하는지. 그 유도에도 아이는 그 판단이 자신의 선택이라 여기게 된다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGold].flavor
   limit: do 200 znaków
   EN: The golden light guides the child toward whom they should harm next. Even under that guidance, the child believes the judgment to be entirely their own.
   PL: Złoty blask prowadzi dziecko. Kogo teraz ma skrzywdzić. A dziecko, choć jest prowadzone, sądzi, że to jego własny wybór.
596. [Słowo kluczowe [BuffetShoes] — nazwa] 분홍색 메리 제인
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetShoes].name
   kontekst: identyfikator tagu w tekstach: `[BuffetShoes]`
   limit: do 40 znaków
   EN: Pink Mary Janes
   PL: Różowe Pantofelki Mary Jane
597. [Słowo kluczowe [BuffetShoes] — opis] - 속도 최솟값 +3, 최댓값 +3
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetShoes].desc
   limit: do 120 znaków
   EN: - Min & Max Speed +3
   PL: - Minimalna szybkość +3, maks. +3
598. [Słowo kluczowe [BuffetShoes] — tekst klimatyczny] 신발… 고마워. 이걸 신으면 어디든 갈수있는거야? 같이 여행… 가고 싶어.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetShoes].flavor
   limit: do 120 znaków
   EN: Thanks... for the shoes. Can I go anywhere if I put these on? I wanna... travel with you.
   PL: Dziękuję… za buty. Jak je założę, to pójdę wszędzie? Chcę… iść z tobą w podróż.
599. [Słowo kluczowe [BuffetGoldenClothes] — nazwa] 황금 수의
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGoldenClothes].name
   kontekst: identyfikator tagu w tekstach: `[BuffetGoldenClothes]`
   limit: do 40 znaków
   EN: Golden Shroud
   PL: Złoty Całun
600. [Słowo kluczowe [BuffetGoldenClothes] — opis] - 방어 레벨 +10\n- 턴 종료 시 흐트러짐 상태이면, 흐트러짐 상태를 해제하고 최대 체력의 50%만큼 체력 회복 (전투당 1회)
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGoldenClothes].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +10\n- Turn End: If this unit is Staggered, recover from Stagger and heal 50% HP (once per Encounter)
   PL: - Poziom obrony +10\n- Jeśli na koniec tury jest w stanie przełamania, wychodzi z niego i odzyskuje HP równe 50% maks. HP (1 raz na walkę)
601. [Słowo kluczowe [BuffetGoldenClothes] — tekst klimatyczny] 아이는 어른의 옷을 걸쳤다. 다른 옷도아닌 누군가의 죽음으로 만들어진 가죽 옷이기에  어른으로 한걸음 나아갈수있다.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=BuffetGoldenClothes].flavor
   limit: do 220 znaków
   EN: The child has donned the clothes of an adult. Not just any clothes, but a hide garment made from another's death. And so, the child takes one step closer to adulthood.
   PL: Dziecko przywdziało strój dorosłego. A że to nie byle strój, lecz skórzana szata zrobiona z czyjejś śmierci, może zrobić krok ku dorosłości.
602. [Słowo kluczowe [Buffet_LowMorale] — nazwa] 잊혀지지 않은 아픔
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=Buffet_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Buffet_LowMorale]`
   limit: do 40 znaków
   EN: Unforgotten Pain
   PL: Niezapomniany Ból
603. [Słowo kluczowe [Buffet_LowMorale] — opis] - 사기 저하\n- 보호 3 얻음
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=Buffet_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 3 Protection
   PL: - Niskie morale\n- Zyskuje Ochronę 3
604. [Słowo kluczowe [Buffet_Panic] — nazwa] 잊혀지지 않은 아픔
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=Buffet_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Buffet_Panic]`
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Słowo kluczowe [Buffet_Panic] — opis] - 패닉\n- 보호 5 얻음
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=Buffet_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 5 Protection
   PL: - Panika\n- Zyskuje Ochronę 5
606. [Słowo kluczowe [RestrictMob] — nazwa] 규칙: 원피 손상 금지
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictMob].name
   kontekst: identyfikator tagu w tekstach: `[RestrictMob]`
   limit: do 50 znaków
   EN: Rule: Raw Hide Damage Prohibited
   PL: Zasada: Zakaz niszczenia surowej skóry
607. [Słowo kluczowe [RestrictMob] — opis] 무두질된 죄수에게 공격 스킬을 지정하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictMob].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Combat Start: When Tanned Prisoner is targeted with an Attack Skill, this effect expires, and the attacker gains 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Jeśli na początku walki umiejętność ataku jest wycelowana w Wygarbowanego Więźnia, to wzmocnienie znika, a jednostka zyskuje Złamanie Zasad Garbarni 1\nZnika na koniec tury
608. [Słowo kluczowe [RestrictBoss] — nazwa] 규칙: 무두질 재촉 금지
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictBoss].name
   kontekst: identyfikator tagu w tekstach: `[RestrictBoss]`
   limit: do 50 znaków
   EN: Rule: Tanning Rush Prohibited
   PL: Zasada: Zakaz ponaglania garbowania
609. [Słowo kluczowe [RestrictBoss] — opis] 통제자에게 공격 스킬을 지정하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictBoss].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Combat Start: When the Overseer is targeted with an Attack Skill, this effect expires, and the attacker gains 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Jeśli na początku walki umiejętność ataku jest wycelowana w Nadzorcę, to wzmocnienie znika, a jednostka zyskuje Złamanie Zasad Garbarni 1\nZnika na koniec tury
610. [Słowo kluczowe [RestrictTier1] — nazwa] 규칙: 공격적 태도 금지
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictTier1].name
   kontekst: identyfikator tagu w tekstach: `[RestrictTier1]`
   limit: do 50 znaków
   EN: Rule: Offensive Behavior Prohibited
   PL: Zasada: Zakaz agresywnej postawy
611. [Słowo kluczowe [RestrictTier1] — opis] 공격 스킬을 장착하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음 (EGO 스킬 제외)\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictTier1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Combat Start: When an Attack Skill is equipped, this effect expires and gain 1 Tannery Rule Violation (excluding E.G.O Skills)\n- Turn End: This effect expires
   PL: Jeśli na początku walki ma wyposażoną umiejętność ataku, to wzmocnienie znika, a jednostka zyskuje Złamanie Zasad Garbarni 1 (nie dotyczy umiejętności E.G.O)\nZnika na koniec tury
612. [Słowo kluczowe [RestrictDef] — nazwa] 규칙: 방어적 태도 금지
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDef].name
   kontekst: identyfikator tagu w tekstach: `[RestrictDef]`
   limit: do 50 znaków
   EN: Rule: Defensive Behavior Prohibited
   PL: Zasada: Zakaz postawy obronnej
613. [Słowo kluczowe [RestrictDef] — opis] 수비 스킬을 장착하고 전투 시작시, 이 버프가 소멸하고 태너리 규칙 위반 1 얻음\n턴 종료시 이 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDef].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Combat Start: When a Defense Skill is equipped, this effect expires and gain 1 Tannery Rule Violation\n- Turn End: This effect expires
   PL: Jeśli na początku walki ma wyposażoną umiejętność obronną, to wzmocnienie znika, a jednostka zyskuje Złamanie Zasad Garbarni 1\nZnika na koniec tury
614. [Słowo kluczowe [RestrictDenied] — nazwa] 태너리 규칙 위반
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDenied].name
   kontekst: identyfikator tagu w tekstach: `[RestrictDenied]`
   limit: do 40 znaków
   EN: Tannery Rule Violation
   PL: Złamanie Zasad Garbarni
615. [Słowo kluczowe [RestrictDenied] — opis] 최댓값 : 1\n통제자에게 받는 피해량 +30%\n자신의 공격 종료시, 통제자가 자신에게 ‘퍼니싱 버니싱 피니싱’ 스킬을 사용하고 버프 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDenied].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take +30% damage from the Overseer\n- At this unit's Attack End, the Overseer uses the "Punishing Burnishing Finishing" Skill on this unit; then, this effect expires
   PL: Maks. wartość : 1\nObrażenia otrzymywane od Nadzorcy +30%\nPo własnym ataku Nadzorca używa na tej jednostce umiejętności ‘Punishing Burnishing Finishing’, a wzmocnienie znika
616. [Słowo kluczowe [RestrictDenied] — tekst klimatyczny] 대상은 이 세계에 정의된 규칙을 위반한 죄인
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictDenied].flavor
   limit: do 120 znaków
   EN: The target is a transgressor who has violated the rules by which this world is bound.
   PL: Cel to grzesznik, który złamał zasady ustanowione dla tego świata
617. [Słowo kluczowe [B3FreshMob] — nazwa] 주름잡히지 않은 가죽
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=B3FreshMob].name
   kontekst: identyfikator tagu w tekstach: `[B3FreshMob]`
   limit: do 40 znaków
   EN: Uncreased Hide
   PL: Niepomarszczona Skóra
618. [Słowo kluczowe [B3FreshMob] — opis] 최댓값 : 1\n턴 시작시 보호막 20 얻음\n턴 시작시 보호 2 얻음\n턴 종료시 소멸
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=B3FreshMob].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn Start: Gain 20 Shield\n- Turn End: Gain 2 Protection\n- Expires at Turn End
   PL: Maks. wartość : 1\nNa początku tury zyskuje 20 pkt Tarczy\nNa początku tury zyskuje Ochronę 2\nZnika na koniec tury
619. [Słowo kluczowe [B3FreshMob] — tekst klimatyczny] 다룰 때 조심해주세요. 가죽 옷을 시착하고 몸을 구부리면 주름이 생겨버려 가치가 떨어지니까요.
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=B3FreshMob].flavor
   limit: do 160 znaków
   EN: Please handle with care. If you try on a hide garment and bend too much, it will crease... and that lowers its worth.
   PL: Proszę ostrożnie. Jeśli ktoś przymierzy skórzany strój i się w nim zegnie, powstaną zmarszczki i spadnie jego wartość.
620. [Słowo kluczowe [RestrictFailed] — nazwa] 규칙의 붕괴
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictFailed].name
   kontekst: identyfikator tagu w tekstach: `[RestrictFailed]`
   limit: do 40 znaków
   EN: Rule Collapse
   PL: Upadek Zasad
621. [Słowo kluczowe [RestrictFailed] — opis] 공격 레벨 +3\n방어 레벨 -3
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictFailed].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3\n- Defense Level -3
   PL: Poziom ataku +3\nPoziom obrony -3
622. [Słowo kluczowe [RestrictFailed] — tekst klimatyczny] 규칙과 법칙의 차이를 아는가?
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RestrictFailed].flavor
   limit: do 120 znaków
   EN: Do you know the difference between a rule and a law?
   PL: Znasz różnicę między zasadą a prawem?
623. [Słowo kluczowe [targetDye_LowMorale] — nazwa] 머신 잼
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=targetDye_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[targetDye_LowMorale]`
   limit: do 40 znaków
   EN: Jammed Machine
   PL: Zacięcie Maszyny
624. [Słowo kluczowe [targetDye_LowMorale] — opis] 자신보다 속도가 낮은 대상에게 가하는 스킬 피해량 -5%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=targetDye_LowMorale].desc
   limit: do 120 znaków
   EN: Skills deal -5% damage against targets with slower Speed than this unit's
   PL: Obrażenia umiejętności przeciw celom o niższej szybkości -5%
625. [Słowo kluczowe [targetDye_Panic] — nazwa] 머신 잼
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=targetDye_Panic].name
   kontekst: identyfikator tagu w tekstach: `[targetDye_Panic]`
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
626. [Słowo kluczowe [targetDye_Panic] — opis] 자신보다 속도가 낮은 대상에게 가하는 스킬 피해량 -10%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=targetDye_Panic].desc
   limit: do 120 znaków
   EN: Skills deal -10% damage against targets with slower Speed than this unit's
   PL: Obrażenia umiejętności przeciw celom o niższej szybkości -10%
627. [Słowo kluczowe [targetDye_Panic] — tekst klimatyczny] 자신보다 빠른 것을 고정시킬 수 있는가?
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=targetDye_Panic].flavor
   limit: do 120 znaków
   EN: Can that which moves faster than oneself truly be fixed in place?
   PL: Czy da się unieruchomić coś szybszego od siebie?
628. [Słowo kluczowe [RouteBOneLeg] — nazwa] 원레그 B루트 강화
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RouteBOneLeg].name
   kontekst: identyfikator tagu w tekstach: `[RouteBOneLeg]`
   limit: do 40 znaków
   EN: 원레그 B루트 강화
   PL: Wzmocnienie: Jednonóg (trasa B)
629. [Słowo kluczowe [RouteBOneLeg] — opis] - 기본 공격 레벨 +25\n- 기본 방어 레벨 +25
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=RouteBOneLeg].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +25\n- Base Defense Level +25
   PL: - Bazowy poziom ataku +25\n- Bazowy poziom obrony +25
630. [Słowo kluczowe [SapsareeGold] — nazwa] 따갑게 내리쬐는 햇살[수셰프]
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SapsareeGold].name
   kontekst: identyfikator tagu w tekstach: `[SapsareeGold]`
   limit: do 60 znaków
   EN: Shower of Stinging Sunshine [Sous Chef]
   PL: Palące Promienie Słońca [Zastępca szefa kuchni]
631. [Słowo kluczowe [SapsareeGold] — opis] - 스킬 사용 시 대상의 매콤매콤소스 1당, 최종 위력 +1 (최대 3)\n- 자신의 스킬로 아군 처치 시 정신력 15 증가
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SapsareeGold].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Skill Use, Final Power +1 for every "Fiery, Tongue-scorching Sauce" on target (max 3)\n- Gain 15 SP upon killing an ally with this unit's Skill
   PL: - Przy użyciu umiejętności moc końcowa +1 za każdy punkt efektu Piekielnie ostry sos celu (maks. 3)\n- Po zabiciu sojusznika własną umiejętnością Poczytalność +15
632. [Słowo kluczowe [SapsareeGold] — tekst klimatyczny] ‘수셰프는 마음이 뜨끈한거예요. 자신감이 배부른 거예요!’
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SapsareeGold].flavor
   limit: do 130 znaków
   EN: "Sous-chef has a warm, hearty heart, you hear? Sous-chef is stuffed full of confidence, you hear?!"
   PL: ‘Zastępca szefa kuchni ma gorące serce. I jest syty pewnością siebie, słyszysz?’
633. [Słowo kluczowe [GoldenManager] — nazwa] 따갑게 내리쬐는 햇살[3층 플로어 매니저]
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenManager].name
   kontekst: identyfikator tagu w tekstach: `[GoldenManager]`
   limit: do 70 znaków
   EN: Shower of Stinging Sunshine [3F Floor Manager]
   PL: Palące Promienie Słońca [Menedżer 3. piętra]
634. [Słowo kluczowe [GoldenManager] — opis] - 대상의 경계심 1당, 가하는 피해량 +5% (최대 50%)\n- 정신력 0 이하의 대상에게 스킬 사용 시 기본 위력 +3
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenManager].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +5% damage for every Guarded Caution on target (max 50%)\n- Base Power +3 On Skill Use against target that has 0 or less SP
   PL: - Zadawane obrażenia +5% za każdy punkt efektu Czujność celu (maks. 50%)\n- Przy użyciu umiejętności na celu z Poczytalnością 0 lub mniej moc bazowa +3
635. [Słowo kluczowe [GoldenManager] — tekst klimatyczny] 햇빛이 뜨겁지만 천들을 떨쳐내지 못하고 마음은 이불속으로… 이불속으로…
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=GoldenManager].flavor
   limit: do 180 znaków
   EN: The sunshine burns hot, yet the cloth cannot be cast aside, and the heart retreats beneath the blankets... deeper beneath the blankets...
   PL: Słońce pali, a materii nie sposób z siebie strząsnąć, więc serce chowa się pod kołdrę… pod kołdrę…
636. [Słowo kluczowe [SisyphusSapphire] — nazwa] 사파이어
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusSapphire].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusSapphire]`
   limit: do 40 znaków
   EN: Sapphire
   PL: Szafir
637. [Słowo kluczowe [SisyphusSapphire] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +1\n- 최종 위력 +1
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusSapphire].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +1\n- Final Power +1
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +2\n- Przy zyskaniu tego efektu zyskuje licznik Ładunku 10 (1 raz na walkę)\n- Siła starcia +1\n- Moc końcowa +1
638. [Słowo kluczowe [SisyphusOnyx] — nazwa] 오닉스
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusOnyx].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusOnyx]`
   limit: do 40 znaków
   EN: Onyx
   PL: Onyks
639. [Słowo kluczowe [SisyphusOnyx] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +2\n- 최종 위력 +1
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusOnyx].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +2\n- Final Power +1
   PL: - Nakładane wrogom umiejętnościami: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +2\n- Przy zyskaniu tego efektu zyskuje licznik Ładunku 10 (1 raz na walkę)\n- Siła starcia +2\n- Moc końcowa +1
640. [Słowo kluczowe [SisyphusDiamond] — nazwa] 다이아몬드
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusDiamond].name
   kontekst: identyfikator tagu w tekstach: `[SisyphusDiamond]`
   limit: do 40 znaków
   EN: Diamond
   PL: Diament
641. [Słowo kluczowe [SisyphusDiamond] — opis] - 적에게 스킬로 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 부여량 +1\n- 충전 횟수, 호흡 횟수 획득량 +2\n- 이 효과 획득 시 충전 횟수 10 얻음 (전투당 1회)\n- 합 위력 +2\n- 최종 위력 +1\n- 가하는 피해량 +10%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SisyphusDiamond].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skills inflict 1 more Burn, Bleed, Tremor, Rupture, and Sinking Potency against enemies\n- Gain +2 more Count when gaining Charge Count and Poise Count\n- Gain +10 Charge Count when gaining this effect (once per Encounter)\n- Clash Power +2\n- Final Power +1\n- Deal +10% damage
   PL: - Nakładana wrogom umiejętnościami moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia +1\n- Zyskiwany licznik Ładunku i Oddechu +2\n- Przy zyskaniu tego efektu zyskuje Ładunek (licznik +10) (1 raz na walkę)\n- Siła starcia +2\n- Moc końcowa +1\n- Zadawane obrażenia +10%
642. [Słowo kluczowe [OutOfControl_LowMorale] — nazwa] 통제 불능
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=OutOfControl_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[OutOfControl_LowMorale]`
   limit: do 40 znaków
   EN: Disabled Overseeing
   PL: Utrata Kontroli
643. [Słowo kluczowe [OutOfControl_LowMorale] — opis] - 사기 저하\n스킬 최종 위력 +1\n턴 시작시 자신을 제외한 모든 아군에게 공격 위력 감소 1 부여
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=OutOfControl_LowMorale].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Skill Final Power +1\n- Turn Start: Apply 1 Attack Power Down to all other allies
   PL: - Niskie morale\nMoc końcowa umiejętności +1\nNa początku tury nakłada na wszystkich sojuszników prócz siebie Spadek Mocy Ataku 1
644. [Słowo kluczowe [OutOfControl_Panic] — nazwa] 통제 불능
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=OutOfControl_Panic].name
   kontekst: identyfikator tagu w tekstach: `[OutOfControl_Panic]`
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Słowo kluczowe [OutOfControl_Panic] — opis] - 패닉\n스킬 최종 위력 +1\n턴 시작시 자신을 제외한 모든 아군에게 공격 위력 감소 1, 피해량 감소 1 부여
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=OutOfControl_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Skill Final Power +1\n- Turn Start: Apply 1 Attack Power Down and 1 Damage Down to all other allies
   PL: - Panika\nMoc końcowa umiejętności +1\nNa początku tury nakłada na pozostałych sojuszników Spadek Mocy Ataku 1 i Spadek Obrażeń 1
646. [Słowo kluczowe [LaNoirSuperior_LowMorale] — nazwa] 첫 껍질속으로…
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LaNoirSuperior_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LaNoirSuperior_LowMorale]`
   limit: do 40 znaków
   EN: Into the First Shell...
   PL: W pierwszą skorupę…
647. [Słowo kluczowe [LaNoirSuperior_LowMorale] — opis] - 사기 저하\n공격 레벨 -2\n방어 레벨 +2
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LaNoirSuperior_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Offense Level -2\n- Defense Level +2
   PL: - Niskie morale\nPoziom ataku -2\nPoziom obrony +2
648. [Słowo kluczowe [LaNoirSuperior_Panic] — nazwa] 첫 껍질속으로…
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LaNoirSuperior_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LaNoirSuperior_Panic]`
   (powtórzenie elementu 646 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Słowo kluczowe [LaNoirSuperior_Panic] — opis] - 패닉\n공격 레벨 -3\n방어 레벨 +4
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=LaNoirSuperior_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Offense Level -3\n- Defense Level +4
   PL: - Panika\nPoziom ataku -3\nPoziom obrony +4

## Słowa kluczowe bitwy — BattleKeywords-a1c10p3
- plik gry: `BattleKeywords-a1c10p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

650. [Słowo kluczowe [GoldenHideWarderFirstPhase] — nazwa] 박동
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenHideWarderFirstPhase]`
   limit: do 40 znaków
   EN: Thumping Pulse
   PL: Puls
651. [Słowo kluczowe [GoldenHideWarderFirstPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 합 위력 +1, 받는 피해량 -25%\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Clash Power +1, take -25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Siła starcia +1, otrzymywane obrażenia -25%\n- Znika na koniec tury
652. [Słowo kluczowe [GoldenHideWarderFirstPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].summary
   limit: do 120 znaków
   EN: Gain Clash Power, take less damage
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia
653. [Słowo kluczowe [GoldenHideWarderFirstPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: The domain of life. The will of change and birth.
   PL: Władza życia. Wola przemiany i narodzin.
654. [Słowo kluczowe [GoldenFabricWarderFirstPhase] — nazwa] 정지
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenFabricWarderFirstPhase]`
   limit: do 40 znaków
   EN: Stillness
   PL: Zatrzymanie
655. [Słowo kluczowe [GoldenFabricWarderFirstPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +1, 가하는 피해량 +15%\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +1, deal +15% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +1, zadawane obrażenia +15%\n- Znika na koniec tury
656. [Słowo kluczowe [GoldenFabricWarderFirstPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].summary
   limit: do 120 znaków
   EN: Gain Final Power, deal more damage
   PL: Wzrost mocy końcowej i zadawanych obrażeń
657. [Słowo kluczowe [GoldenFabricWarderFirstPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: The domain of death. The urge for conservation and stillness.
   PL: Władza śmierci. Popęd ku zachowaniu i bezruchowi.
658. [Słowo kluczowe [MeursaultBuffWarderFirstPhase] — nazwa] 이방인
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBuffWarderFirstPhase]`
   limit: do 40 znaków
   EN: The Stranger
   PL: Obcy
659. [Słowo kluczowe [MeursaultBuffWarderFirstPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 간수와 합 진행 시,\n· 합 위력 +1\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 20%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 2개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- When Clashing against the Warden:\n · Clash Power +1\n · Deal +(missing HP percentage on self / 2)% damage (max 20%)\n · On Clash Win, gain 1 E.G.O resource for each of the 2 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- W starciu ze Strażnikiem Więziennym:\n· Siła starcia +1\n· Obrażenia +(odsetek własnego utraconego HP/2)% (maks. 20%)\n· Po wygranym starciu zyskuje łącznie 2 zasoby E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Odwrót niemożliwy
660. [Słowo kluczowe [MeursaultBuffWarderFirstPhase] — podsumowanie] 간수와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and deal more damage when Clashing with the Warden\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: W starciu ze Strażnikiem Więziennym wzrost siły starcia i obrażeń\nBez przełamania; nie ginie, dopóki żyje inny sojusznik
661. [Słowo kluczowe [MeursaultBuffWarderFirstPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: Was I an alien, a foreign element in both the department store and the City?
   PL: Czy w domu towarowym, tak jak w Mieście, byłem kimś odmiennym, czy ciałem obcym?
662. [Słowo kluczowe [UnstableConnection] — nazwa] 불안정한 현현
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=UnstableConnection].name
   kontekst: identyfikator tagu w tekstach: `[UnstableConnection]`
   limit: do 40 znaków
   EN: Precarious Theophany
   PL: Niestabilna Manifestacja
663. [Słowo kluczowe [UnstableConnection] — opis] - 최댓값 : 2\n- 턴 시작 시, (수치 x 4)만큼 합 위력 감소, 취약 얻음\n- 턴 종료 시, (45 - 현재 정신력)/2만큼 정신력 회복(소수점 버림)하고 수치 1 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=UnstableConnection].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn Start: Gain (Stack x 4) Clash Power Down and Fragile\n- Turn End: Heal ((45 - current SP) / 2) SP (rounded down); then, lose 1 Stack
   PL: - Maks. wartość: 2\n- Na początku tury siła starcia -(wartość x 4), Podatność\n- Na koniec tury odzyskuje (45 - Poczytalność)/2 pkt Poczytalności (w dół), wartość -1
664. [Słowo kluczowe [UnstableConnection] — podsumowanie] 턴 시작 시 합 위력 감소, 취약 얻음\n턴 종료 시 정신력 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=UnstableConnection].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power Down and Fragile at Turn Start\nHeal SP at Turn End
   PL: Na początku tury spadek siły starcia i Podatność\nNa koniec tury odzyskanie Poczytalności
665. [Słowo kluczowe [UnstableConnection] — tekst klimatyczny] “어휴. 하필 이럴 때 연결이…”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=UnstableConnection].flavor
   limit: do 120 znaków
   EN: "*sigh* Bad time for connection issues..."
   PL: “Ech. Że też akurat teraz to połączenie…”
666. [Słowo kluczowe [Dominion] — nazwa] 시지프 시스템 보존
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Dominion].name
   kontekst: identyfikator tagu w tekstach: `[Dominion]`
   limit: do 40 znaków
   EN: Sisyphe System Preservation
   PL: Zachowanie Systemu Sisyphe
667. [Słowo kluczowe [Dominion] — opis] - 최댓값 : 25\n- 가하는 피해량 +(수치)% (최대 25%)\n- 받는 피해량 -(수치)% (최대 25%)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Dominion].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 25\n- Deal +(Stack)% damage (max 25%)\n- Take -(Stack)% damage (max 25%)
   PL: - Maks. wartość: 25\n- Zadawane obrażenia +(wartość)% (maks. 25%)\n- Otrzymywane obrażenia -(wartość)% (maks. 25%)
668. [Słowo kluczowe [Dominion] — podsumowanie] 가하는 피해량 증가, 받는 피해량 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Dominion].summary
   limit: do 120 znaków
   EN: Deal more and take less damage
   PL: Większe zadawane i mniejsze otrzymywane obrażenia
669. [Słowo kluczowe [Dominion] — tekst klimatyczny] “다른 구역에서 와서 그런가? 왜 이렇게 몰라주는지 모르겠군. 시지프 탑이 무너지면, 말레우스 말레피카룸이니 뭐니 하는 놈들이… 하아.”\n\n“이방인들이 다 그렇지 뭐. N사 사정이나 세상 돌아가는 거엔 관심도 없고. 어휴… 됐다, 됐어. 어디 끝까지 해보자고.”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Dominion].flavor
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Is it because you're from another District or something? How do you people still not get it? If Sisyphe Tower goes down, those Malleus Maleficarum or whatever they're called are going to—*sigh*"\n\n"Same old strangers and outsiders, I suppose. You people don't give two hoots what happens to N Corp. or what the world is coming to. Ugh... never mind. Now let's see just how far you're willing to take this."
   PL: “Może dlatego, że są z innej strefy? Nie pojmuję, czemu tak do nich nie dociera. Jeśli Wieża Sisyphe runie, te typki od Malleus Maleficarum i innych… ech.”\n\n“Obcy już tacy są. Ani sprawy N Corp., ani to, co dzieje się na świecie, ich nie obchodzi. Ech… dość już, dość. Zobaczmy, kto wytrzyma do końca.”
670. [Słowo kluczowe [BlackStigmata] — nazwa] 죄악감
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata].name
   kontekst: identyfikator tagu w tekstach: `[BlackStigmata]`
   limit: do 40 znaków
   EN: Compunction
   PL: Poczucie Grzechu
671. [Słowo kluczowe [BlackStigmata] — opis] - 정신력이 있는 대상이면, 패닉 유형이 '죄악감'으로 변경됨\n- 정신력이 없는 대상이면, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 죄악감 패닉 효과\n- 사기 저하 : 속도 최솟값, 최댓값 -1, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 패닉 : 속도 최솟값, 최댓값 -2, 자신보다 속도가 높은 대상에게 받는 피해량 +15%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: Panic Type changes to "Compunction"\n- Non-SP Units: Take +10% damage from targets with faster Speed than self\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Units without SP" conditional to certain enemies that have SP but cannot change their Panic Types\n\n※ Compunction Panic Effect:\n- Low Morale: Min & Max Speed -1; take +10% damage from targets with faster Speed than this unit's\n- Panic: Min & Max Speed -2; take +15% damage from targets with faster Speed than this unit's
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Poczucie Grzechu’\n- U celów bez Poczytalności obrażenia otrzymywane od szybszych od nich +10%\n- Na koniec tury maleje o 1\n- Efekt się nie sumuje, tylko odnawia\n- U części wrogów z Poczytalnością, którym nie można zmienić typu paniki, działa jak u celów bez Poczytalności\n\n※ Efekt paniki Poczucie Grzechu\n- Niskie morale: min. i maks. szybkość -1, obrażenia otrzymywane od szybszych +10%\n- Panika: min. i maks. szybkość -2, obrażenia otrzymywane od szybszych +15%
672. [Słowo kluczowe [BlackStigmata] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose Min & Max Speed\nTake more damage from targets with faster Speed than self
   PL: Spadek min. i maks. szybkości\nWiększe obrażenia otrzymywane od szybszych
673. [Słowo kluczowe [BlackStigmata] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata].flavor
   limit: do 120 znaków
   EN: "You feel your sins crawling on your back."
   PL: ‘Czujesz, jak grzech wspina ci się po plecach.’
674. [Słowo kluczowe [BlackStigmata_Main] — nazwa] 죄악감
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Main].name
   kontekst: identyfikator tagu w tekstach: `[BlackStigmata_Main]`
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Słowo kluczowe [BlackStigmata_Main] — opis] - 정신력이 있는 대상이면, 패닉 유형이 '죄악감'으로 변경됨\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Main].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: Change their Panic Type to "Compunction"\n- Turn End: Lose 1 Stack
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Poczucie Grzechu’\n- Na koniec tury maleje o 1
676. [Słowo kluczowe [BlackStigmata_Main] — podsumowanie] 패닉 유형이 '죄악감'으로 변경
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Main].summary
   limit: do 120 znaków
   EN: Change Panic Type to "Compunction"
   PL: Typ paniki zmienia się na ‘Poczucie Grzechu’
677. [Słowo kluczowe [BlackStigmata_Main] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Main].flavor
   (powtórzenie elementu 673 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Słowo kluczowe [BlackStigmata_Sub] — nazwa] 죄악감
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Sub].name
   kontekst: identyfikator tagu w tekstach: `[BlackStigmata_Sub]`
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Słowo kluczowe [BlackStigmata_Sub] — opis] - 정신력이 없는 대상이면, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Sub].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Non-SP Units: Take +10% damage from targets with faster Speed than self\n- Turn End: Lose 1 Stack
   PL: - U celów bez Poczytalności obrażenia otrzymywane od szybszych od nich +10%\n- Na koniec tury maleje o 1
680. [Słowo kluczowe [BlackStigmata_Sub] — podsumowanie] 자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Sub].summary
   limit: do 120 znaków
   EN: Take more damage from targets with faster Speed than self
   PL: Większe obrażenia otrzymywane od szybszych
681. [Słowo kluczowe [BlackStigmata_Sub] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Sub].flavor
   (powtórzenie elementu 673 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Słowo kluczowe [BlackStigmata_LowMorale] — nazwa] 죄악감
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BlackStigmata_LowMorale]`
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Słowo kluczowe [BlackStigmata_LowMorale] — opis] - 사기 저하\n- 속도 최솟값, 최댓값 -1, 자신보다 속도가 높은 대상에게 받는 피해량 +10%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Min & Max Speed -1; take +10% damage from targets with faster Speed than self
   PL: - Niskie morale\n- Min. i maks. szybkość -1, obrażenia otrzymywane od szybszych +10%
684. [Słowo kluczowe [BlackStigmata_LowMorale] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].summary
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Słowo kluczowe [BlackStigmata_LowMorale] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].flavor
   (powtórzenie elementu 673 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Słowo kluczowe [BlackStigmata_Panic] — nazwa] 죄악감
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BlackStigmata_Panic]`
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Słowo kluczowe [BlackStigmata_Panic] — opis] - 패닉\n- 속도 최솟값, 최댓값 -2, 자신보다 속도가 높은 대상에게 받는 피해량 +15%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Min & Max Speed -2; take +15% damage from targets with faster Speed than self
   PL: - Panika\n- Min. i maks. szybkość -2, obrażenia otrzymywane od szybszych +15%
688. [Słowo kluczowe [BlackStigmata_Panic] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Panic].summary
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Słowo kluczowe [BlackStigmata_Panic] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BlackStigmata_Panic].flavor
   (powtórzenie elementu 673 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Słowo kluczowe [GoldenHideWarderSecondPhase] — nazwa] 박동
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenHideWarderSecondPhase]`
   (powtórzenie elementu 650 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Słowo kluczowe [GoldenHideWarderSecondPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 이 효과를 보유한 수감자가 간수의 <color=#ff6000><mark=#ff000040><b><u>‘사형 집행’</u></b></mark></color> 스킬과 <color=#ff6000><mark=#ff000040><b><u>합하여 승리</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 250%만큼 보호막</u></b></mark></color> 얻음 (간수의 ‘사형 집행’ 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함)\n- 합 위력 +2, 받는 피해량 -25%\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Turn Start: A random Sinner gains this effect\n- On Clash Win, if the Sinner who has this effect <color=#ff6000><mark=#ff000040><b><u>won the Clash</u></b></mark></color> against the Warden's <color=#ff6000><mark=#ff000040><b><u>"Death Unto the Condemned"</u></b></mark></color> Skill, gain <color=#ff6000><mark=#ff000040><b><u>Shield equal to 250% of the Sinner's max HP</u></b></mark></color> (Shield gained from this effect is removed from the Sinner's total Shield at Attack End of the Warden's "Death Unto the Condemned")\n- Clash Power +2, take -25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Jeśli Grzesznik z tym efektem <color=#ff6000><mark=#ff000040><b><u>wygra starcie</u></b></mark></color> z umiejętnością <color=#ff6000><mark=#ff000040><b><u>‘Wykonanie Wyroku’</u></b></mark></color> Strażnika Więziennego, zyskuje <color=#ff6000><mark=#ff000040><b><u>Tarczę równą 250% maks. HP</u></b></mark></color> (po ataku ‘Wykonanie Wyroku’ Tarcza z tego efektu jest odejmowana)\n- Siła starcia +2, otrzymywane obrażenia -25%\n- Znika na koniec tury
692. [Słowo kluczowe [GoldenHideWarderSecondPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소\n'사형 집행'과 합 승리 시 보호막 얻음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and take less damage\nOn Clash Win against "Death Unto the Condemned", gain Shield
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia\nTarcza po wygranym starciu z ‘Wykonaniem wyroku’
693. [Słowo kluczowe [GoldenHideWarderSecondPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].flavor
   (powtórzenie elementu 653 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [Słowo kluczowe [GoldenFabricWarderSecondPhase] — nazwa] 정지
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenFabricWarderSecondPhase]`
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Słowo kluczowe [GoldenFabricWarderSecondPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +2, 가하는 피해량 +25%\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +2, deal +25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +2, zadawane obrażenia +25%\n- Znika na koniec tury
696. [Słowo kluczowe [GoldenFabricWarderSecondPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].summary
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Słowo kluczowe [GoldenFabricWarderSecondPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].flavor
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [Słowo kluczowe [MeursaultBuffWarderSecondPhase] — nazwa] 이방인
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBuffWarderSecondPhase]`
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Słowo kluczowe [MeursaultBuffWarderSecondPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +1\n- 간수와 합 진행 시,\n· 합 위력 +2\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 40%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 2 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +1\n- When Clashing against the Warden:\n · Clash Power +2\n · Deal +(missing HP percentage on self / 2)% damage (max 40%)\n · On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 2 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i maks. szybkość +1\n- W starciu ze Strażnikiem Więziennym:\n· Siła starcia +2\n· Obrażenia +(odsetek własnego utraconego HP/2)% (maks. 40%)\n· Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 2 (bez limitu na walkę)\n- Odwrót niemożliwy
700. [Słowo kluczowe [MeursaultBuffWarderSecondPhase] — podsumowanie] 간수와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].summary
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Słowo kluczowe [MeursaultBuffWarderSecondPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].flavor
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [Słowo kluczowe [EncompassingVoiceSecondPhase] — nazwa] 검은 신의 목소리
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[EncompassingVoiceSecondPhase]`
   limit: do 40 znaków
   EN: Voice of the Obsidian God
   PL: Głos Czarnego Boga
703. [Słowo kluczowe [EncompassingVoiceSecondPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1 얻음 (최대 4)\n- 자신의 스킬 효과로 보존 횟수를 소모하거나 획득하면 그 수치만큼 증가 (턴당 최대 40, 보존 횟수 최대치를 초과하여 얻는 수치 포함)\n- 턴 종료 시, 10 증가\n- 수치가 100이 되면, 다음 턴에 검은 신의 권능으로 변경됨
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up for every 20 Stacks (max 4)\n- Gain Stack equal to Preservation Count this unit consumes or gains due to its Skill effects (max 40 per turn; this effect's Stack is gained regardless of Preservation's max Count)\n- Turn End: Gain 10 Stacks\n- At 100 Stacks, convert this effect into "Divinity of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 4)\n- Rośnie o tyle, ile własne efekty umiejętności zużywają lub dają licznika Zachowania (maks. 40 na turę, wliczając nadwyżkę ponad maks. licznik Zachowania)\n- Na koniec tury rośnie o 10\n- Gdy wartość wynosi 100, w następnej turze zmienia się w Potęgę Czarnego Boga
704. [Słowo kluczowe [EncompassingVoiceSecondPhase] — podsumowanie] 수치에 따라 공격 레벨 증가\n수치가 최대가 되면 검은 신의 권능으로 변경
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level based on Stack\nAt max Stack, converted into "Divinity of the Obsidian God"
   PL: Wzrost poziomu ataku zależny od wartości\nPrzy maks. wartości zmienia się w Potęgę Czarnego Boga
705. [Słowo kluczowe [EncompassingVoiceSecondPhase] — tekst klimatyczny] 보존의 규율을 설파하는 목소리.\n다시 야만으로 돌아갈 수는 없다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A voice preaching the Rule of Conservation.\nThere can be no return to barbarism.
   PL: Głos głoszący dyscyplinę zachowania.\nNie ma już powrotu do dzikości.
706. [Słowo kluczowe [EncompassingVoiceThirdPhase] — nazwa] 검은 신의 목소리
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[EncompassingVoiceThirdPhase]`
   (powtórzenie elementu 702 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Słowo kluczowe [EncompassingVoiceThirdPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1 얻음 (최대 4)\n- 자신의 스킬 효과로 보존 횟수를 소모하거나 획득하면 그 수치만큼 증가 (턴당 최대 40, 보존 횟수 최대치를 초과하여 얻는 수치 포함)\n- 턴 종료 시, 10 증가\n- 수치가 100이 되면, 다음 턴에 검은 신의 권능으로 변경됨
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].desc
   (powtórzenie elementu 703 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Słowo kluczowe [EncompassingVoiceThirdPhase] — podsumowanie] 수치에 따라 공격 레벨 증가\n수치가 최대가 되면 검은 신의 권능으로 변경
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].summary
   (powtórzenie elementu 704 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Słowo kluczowe [EncompassingVoiceThirdPhase] — tekst klimatyczny] 보존의 규율을 설파하는 목소리.\n다시 야만으로 돌아갈 수는 없다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].flavor
   (powtórzenie elementu 705 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Słowo kluczowe [SpreadingVoiceSecondPhase] — nazwa] 검은 신의 권능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[SpreadingVoiceSecondPhase]`
   limit: do 40 znaków
   EN: Divinity of the Obsidian God
   PL: Potęga Czarnego Boga
711. [Słowo kluczowe [SpreadingVoiceSecondPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음 (각각 최대 4)\n- 모든 스킬의 코인이 파괴 불가 코인으로 변경됨\n- 수치가 0이 되면, 다음 턴에 검은 신의 목소리로 변경됨
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 20 Stacks (max 4 respectively)\n- Convert all Skill Coins into Unbreakable Coins\n- At 0 Stacks, convert this effect into "Voice of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (każdy maks. 4)\n- Monety wszystkich umiejętności zmieniają się w Niezniszczalne Monety\n- Gdy wartość wynosi 0, w następnej turze zmienia się w Głos Czarnego Boga
712. [Słowo kluczowe [SpreadingVoiceSecondPhase] — podsumowanie] 모든 스킬의 코인이 파괴 불가 코인으로 변경\n수치에 따라 공격 레벨, 방어 레벨 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Convert all Skill Coins into Unbreakable Coins\nGain Offense Level and Defense Level based on Stack
   PL: Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\nWzrost poziomu ataku i obrony zależny od wartości
713. [Słowo kluczowe [SpreadingVoiceSecondPhase] — tekst klimatyczny] 검은 신. 시지프 시스템에서 창조와 시간을 관장한다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].flavor
   limit: do 120 znaków
   EN: The Obsidian God—He whose domain is creation and time itself within the Sisyphe System.
   PL: Czarny Bóg. W Systemie Sisyphe włada stworzeniem i czasem.
714. [Słowo kluczowe [SpreadingVoiceThirdPhase] — nazwa] 검은 신의 권능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[SpreadingVoiceThirdPhase]`
   (powtórzenie elementu 710 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Słowo kluczowe [SpreadingVoiceThirdPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음 (각각 최대 4)\n- 모든 스킬의 코인이 파괴 불가 코인으로 변경됨 (적출 코인 제외)\n- 수치가 0이 되면, 다음 턴에 검은 신의 목소리로 변경됨
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 20 Stacks (max 4 respectively)\n- Convert all Skill Coins into Unbreakable Coins (excluding Excision Coins)\n- At 0 Stacks, convert this effect into "Voice of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (każdy maks. 4)\n- Monety wszystkich umiejętności zmieniają się w Niezniszczalne Monety (z wyjątkiem monet ekscyzji)\n- Gdy wartość wynosi 0, w następnej turze zmienia się w Głos Czarnego Boga
716. [Słowo kluczowe [SpreadingVoiceThirdPhase] — podsumowanie] 모든 스킬의 코인이 파괴 불가 코인으로 변경 (적출 코인 제외)\n수치에 따라 공격 레벨, 방어 레벨 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Convert all Skill Coins into Unbreakable Coins (excluding Excision Coins)\nGain Offense Level and Defense Level based on Stack
   PL: Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami (prócz monet ekscyzji)\nWzrost poziomu ataku i obrony zależny od wartości
717. [Słowo kluczowe [SpreadingVoiceThirdPhase] — tekst klimatyczny] 검은 신. 시지프 시스템에서 창조와 시간을 관장한다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].flavor
   (powtórzenie elementu 713 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Słowo kluczowe [LeaderVoiceSecondPhase] — nazwa] 시지프 형벌의 간수
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[LeaderVoiceSecondPhase]`
   limit: do 50 znaków
   EN: Warden of the Sisyphe Penalty
   PL: Strażnik Więzienny Kary Sisyphe
719. [Słowo kluczowe [LeaderVoiceSecondPhase] — opis] - 최댓값 : 5\n- 수치 1당 공격 레벨 +1, 방어 레벨 +2\n- 수치가 3 이상이면, 스킬로 부여하는 못[형벌], 못[속죄] 부여량 +1
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Offense Level +1 and Defense Level +2 for every Stack\n- At 3+ Stacks, inflict +1 more "Nail [Punishment]" and "Nail [Penance]" using Skills
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości poziom ataku +1, poziom obrony +2\n- Jeśli wartość wynosi co najmniej 3, ilość nakładanych umiejętnościami Gwoździ [Kara] i Gwoździ [Pokuta] +1
720. [Słowo kluczowe [LeaderVoiceSecondPhase] — podsumowanie] 수치에 따라 공격 레벨, 방어 레벨 증가\n수치 3 이상이면 못[형벌], 못[속죄] 부여량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level and Defense Level based on Stack\nAt 3+ Stack, inflict more "Nail [Punishment]" and "Nail [Penance]"
   PL: Wzrost poziomu ataku i obrony zależny od wartości\nPrzy wartości co najmniej 3 więcej nakładanych Gwoździ [Kara] i [Pokuta]
721. [Słowo kluczowe [LeaderVoiceSecondPhase] — tekst klimatyczny] 뜻대로 행동하지 않는 자들에게 간수가 나타난다. 이것은 시스템이기 때문이다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].flavor
   limit: do 130 znaków
   EN: The Warden appears before those who refuse to act as intended. For that is how the system works.
   PL: Przed tymi, którzy nie postępują wedle woli, staje strażnik. Albowiem jest to system.
722. [Słowo kluczowe [ConfessionSecondPhase] — nazwa] 고해의 증거
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[ConfessionSecondPhase]`
   limit: do 40 znaków
   EN: Proof of Confession
   PL: Dowód Spowiedzi
723. [Słowo kluczowe [ConfessionSecondPhase] — opis] - 다음 효과를 아울러 고해의 증거로 지칭함\n· 망치 못[단죄]\n· 망치 못[심판]\n· 못[형벌]\n· 못[속죄]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionSecondPhase].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The following effects are collectively referred to as "Proof of Confession":\n · Hammernail [Condemnation]\n · Hammernail [Judgment]\n · Nail [Punishment]\n · Nail [Penance]
   PL: - Zbiorcza nazwa następujących efektów\n· Gwóźdź-Młot [Potępienie]\n· Gwóźdź-Młot [Sąd]\n· Gwóźdź [Kara]\n· Gwóźdź [Pokuta]
724. [Słowo kluczowe [ConfessionSecondPhase] — podsumowanie] 간수가 부여하는 못과 망치 못을 아울러 지칭
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionSecondPhase].summary
   limit: do 120 znaków
   EN: Collectively refers to "Nails" and "Hammernails" the Warden inflicts
   PL: Zbiorcza nazwa gwoździ i gwoździ-młotów nakładanych przez Strażnika Więziennego
725. [Słowo kluczowe [ConfessionSecondPhase] — tekst klimatyczny] 업보만큼 못을 박아, 속죄하였음을 증명하라.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionSecondPhase].flavor
   limit: do 120 znaków
   EN: Drive in as many nails as thy sins demand, and prove thy repentance.
   PL: Wbij tyle gwoździ, ile waży twoja karma, i dowiedź, że winy są odkupione.
726. [Słowo kluczowe [LeaderVoiceThirdPhase] — nazwa] 시지프 형벌의 신부
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[LeaderVoiceThirdPhase]`
   limit: do 50 znaków
   EN: Chaplain of the Sisyphe Penalty
   PL: Kapelan Kary Sisyphe
727. [Słowo kluczowe [LeaderVoiceThirdPhase] — opis] - 최댓값 : 5\n- 수치 1당 공격 레벨 +2, 방어 레벨 +3\n- 수치가 3 이상이면, 스킬로 부여하는 못[Console] 부여량 +1
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Offense Level +2 and Defense Level +3 for every Stack\n- At 3+ Stacks, inflict +1 more "Nail [Console]" using Skills
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości poziom ataku +2, poziom obrony +3\n- Jeśli wartość wynosi co najmniej 3, nakładane umiejętnościami Gwoździe [Console] +1
728. [Słowo kluczowe [LeaderVoiceThirdPhase] — podsumowanie] 수치에 따라 공격 레벨, 방어 레벨 증가\n수치 3 이상이면 못[Console] 부여량 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level and Defense Level based on Stack\nAt 3+ Stack, inflict more "Nail [Console]"
   PL: Wzrost poziomu ataku i obrony zależny od wartości\nPrzy wartości co najmniej 3 więcej nakładanych Gwoździ [Console]
729. [Słowo kluczowe [LeaderVoiceThirdPhase] — tekst klimatyczny] 뜻대로 행동하지 않는 자들에게 신부가 나타난다. 이것은 시스템이기 때문이다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].flavor
   limit: do 130 znaków
   EN: The Chaplain appears before those who refuse to act as intended. For that is how the system works.
   PL: Przed tymi, którzy nie postępują wedle woli, staje kapelan. Albowiem jest to system.
730. [Słowo kluczowe [ConfessionThirdPhase] — nazwa] 〜
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[ConfessionThirdPhase]`
   limit: do 40 znaków
   EN: 〜
   PL: ~
731. [Słowo kluczowe [ConfessionThirdPhase] — opis] - 다음 효과를 아울러 〜로 지칭함\n· 못[Exception]\n· 못[Breakpoint]\n· 못[Console]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionThirdPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The following effects are collectively referred to as "〜":\n· Nail [Exception]\n· Nail [Breakpoint]\n· Nail [Console]
   PL: - Następujące efekty określa się łącznie jako ~\n· Gwóźdź [Exception]\n· Gwóźdź [Breakpoint]\n· Gwóźdź [Console]
732. [Słowo kluczowe [ConfessionThirdPhase] — podsumowanie] 신부가 부여하는 못을 아울러 지칭
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionThirdPhase].summary
   limit: do 120 znaków
   EN: Collectively refers to "Nails" the Chaplain inflicts
   PL: Zbiorcza nazwa gwoździ nakładanych przez kapelana
733. [Słowo kluczowe [ConfessionThirdPhase] — tekst klimatyczny] “너희가 이 시스템에 있으면 안 될 이물질이라는 걸 확실히 알겠군. 그러니까… 이제라도 매뉴얼을 봐야겠어. 규율과 규칙에는 없는 게 없거든.”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConfessionThirdPhase].flavor
   limit: do 250 znaków
   EN: "Now I'm sure of it. You're all foreign elements that shouldn't be allowed into this system. I guess it's time I actually checked the manual. There's nothing the laws and rules don't account for."
   PL: “Teraz już mam pewność, że jesteście ciałem obcym, którego nie powinno być w tym systemie. Więc… pora wreszcie zajrzeć do instrukcji. W dyscyplinie i przepisach jest wszystko.”
734. [Słowo kluczowe [ExecutionNailSecondPhase] — nazwa] 망치 못[심판]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[ExecutionNailSecondPhase]`
   limit: do 40 znaków
   EN: Hammernail [Judgment]
   PL: Gwóźdź-Młot [Sąd]
735. [Słowo kluczowe [ExecutionNailSecondPhase] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 5)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 5%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe (wartość x 5)% maks. HP</u></b></mark></color> (min. 10)\n· Jeśli na początku walki ma wyposażoną umiejętność obronną, otrzymuje połowę tych obrażeń i nie ginie ani nie ulega przełamaniu od tego efektu
736. [Słowo kluczowe [ExecutionNailSecondPhase] — podsumowanie] 발동 시 고정 피해 입음\n수비 스킬 장착 시 피해 절반, 사망하지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activated, take fixed damage\nWhen Defense Skill is equipped, halve damage taken and this unit cannot be killed
   PL: Stałe obrażenia przy aktywacji\nZ umiejętnością obronną połowa obrażeń i brak śmierci
737. [Słowo kluczowe [ExecutionNailSecondPhase] — tekst klimatyczny] 이는 못이되, 못이 아니요, 심판을 선고하는 망치일지니라.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].flavor
   limit: do 120 znaków
   EN: For this is a nail, yet no nail. 'Tis a hammer that pronounceth judgment.
   PL: To gwóźdź, a nie gwóźdź; to młot, który ogłasza wyrok.
738. [Słowo kluczowe [RestrainingNailSecondPhase] — nazwa] 망치 못[단죄]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[RestrainingNailSecondPhase]`
   limit: do 40 znaków
   EN: Hammernail [Condemnation]
   PL: Gwóźdź-Młot [Potępienie]
739. [Słowo kluczowe [RestrainingNailSecondPhase] — opis] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 해당 턴 종료 시 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, and this effect expires at Turn End
   PL: - Maks. wartość: 9\n- Jeśli na początku tury ma ten efekt, popada w <color=#ff6000><mark=#ff000040><b><u>przełamanie</u></b></mark></color>\n· Po aktywacji efekt znika na koniec tury\n· Mając Puls, nie ulega przełamaniu od tego efektu, a efekt znika na koniec tej tury
740. [Słowo kluczowe [RestrainingNailSecondPhase] — podsumowanie] 턴 시작 시 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered
   PL: Na początku tury stan przełamania\nZ efektem Puls brak przełamania
741. [Słowo kluczowe [RestrainingNailSecondPhase] — tekst klimatyczny] 네가 뽑아내지 못한 못마다 네 업보의 증거가 되리니, 심판의 날이 도래하여 뽑히지 아니한 못들이 네 몸과 마음에 더욱 깊숙이 박히리라.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].flavor
   limit: do 250 znaków
   EN: Each nail thou hast failed to draw forth shall stand as witness to thy sins; and when the Day of Judgment cometh, every nail left within thee shall be driven deeper still into thy flesh and soul.
   PL: Każdy gwóźdź, którego nie wyrwiesz, stanie się dowodem twojej karmy, a gdy nadejdzie dzień sądu, niewyrwane gwoździe wbiją się jeszcze głębiej w twe ciało i duszę.
742. [Słowo kluczowe [CeremonialNail] — nazwa] 못[형벌]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=CeremonialNail].name
   kontekst: identyfikator tagu w tekstach: `[CeremonialNail]`
   limit: do 40 znaków
   EN: Nail [Punishment]
   PL: Gwóźdź [Kara]
743. [Słowo kluczowe [CeremonialNail] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, 수치만큼 침잠 얻음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=CeremonialNail].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", gain Sinking equal to Stack
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, zyskuje Zatonięcie o wartości efektu
744. [Słowo kluczowe [CeremonialNail] — podsumowanie] 발동 시 침잠 얻음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=CeremonialNail].summary
   limit: do 120 znaków
   EN: When activated, gain Sinking
   PL: Zyskuje Zatonięcie przy aktywacji
745. [Słowo kluczowe [CeremonialNail] — tekst klimatyczny] 형벌은 규율과 규범을 어긴 자의 도덕적 가책이라.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=CeremonialNail].flavor
   limit: do 120 znaków
   EN: For punishment is the pang of conscience borne by those who transgress rule and ordinance.
   PL: Kara to wyrzut sumienia tego, kto złamał dyscyplinę i normy.
746. [Słowo kluczowe [MarkingNail] — nazwa] 못[속죄]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MarkingNail].name
   kontekst: identyfikator tagu w tekstach: `[MarkingNail]`
   limit: do 40 znaków
   EN: Nail [Penance]
   PL: Gwóźdź [Pokuta]
747. [Słowo kluczowe [MarkingNail] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, (수치 x 2)만큼 흐트러짐 손상
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MarkingNail].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", raise Stagger Threshold by (Stack x 2)
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, otrzymuje obrażenia przełamania równe (wartość x 2)
748. [Słowo kluczowe [MarkingNail] — podsumowanie] 발동 시 흐트러짐 손상
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MarkingNail].summary
   limit: do 120 znaków
   EN: When activated raise Stagger Threshold
   PL: Obrażenia przełamania przy aktywacji
749. [Słowo kluczowe [MarkingNail] — tekst klimatyczny] 속죄하지 않은 자의 가슴에 박히는 못.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MarkingNail].flavor
   limit: do 120 znaków
   EN: This is a nail driven into the hearts of the impenitent.
   PL: Gwóźdź wbijany w pierś tego, kto nie odpokutował.
750. [Słowo kluczowe [GoldenHideWarderThirdPhase] — nazwa] 박동
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenHideWarderThirdPhase]`
   (powtórzenie elementu 650 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [Słowo kluczowe [GoldenHideWarderThirdPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 이 효과를 보유한 수감자가 신부의 <color=#ff6000><mark=#ff000040><b><u>‘강제 퇴장’</u></b></mark></color> 스킬과 <color=#ff6000><mark=#ff000040><b><u>합하여 승리</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 250%만큼 보호막</u></b></mark></color> 얻음 (신부의 ‘강제 퇴장’ 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함)\n- 합 위력 +3, 받는 피해량 -50%\n- 적중 시, 공격 레벨 감소 1 부여 (최대 9)\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Turn Start: A random Sinner gains this effect\n- On Clash Win, if the Sinner who has this effect <color=#ff6000><mark=#ff000040><b><u>won the Clash</u></b></mark></color> against the Chaplain's <color=#ff6000><mark=#ff000040><b><u>"Systemwide Ban"</u></b></mark></color> Skill, gain <color=#ff6000><mark=#ff000040><b><u>Shield equal to 250% of the Sinner's max HP</u></b></mark></color> (Shield gained from this effect is removed from the Sinner's total Shield at Attack End of the Chaplain's "Systemwide Ban")\n- Clash Power +3, take -50% damage\n- On Hit, inflict 1 Offense Level Down (max 9)\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Jeśli Grzesznik z tym efektem <color=#ff6000><mark=#ff000040><b><u>wygra starcie</u></b></mark></color> z umiejętnością <color=#ff6000><mark=#ff000040><b><u>‘Przymusowe Usunięcie’</u></b></mark></color> kapelana, zyskuje <color=#ff6000><mark=#ff000040><b><u>Tarczę równą 250% maks. HP</u></b></mark></color> (po ataku ‘Przymusowe Usunięcie’ Tarcza z tego efektu jest odejmowana)\n- Siła starcia +3, otrzymywane obrażenia -50%\n- Po trafieniu nakłada Spadek Poziomu Ataku 1 (maks. 9)\n- Znika na koniec tury
752. [Słowo kluczowe [GoldenHideWarderThirdPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소\n'강제 퇴장'과 합 승리 시 보호막 얻음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and take less damage\nOn Clash Win against "Systemwide Ban", gain Shield
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia\nTarcza po wygranym starciu z ‘Przymusowym usunięciem’
753. [Słowo kluczowe [GoldenHideWarderThirdPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].flavor
   (powtórzenie elementu 653 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Słowo kluczowe [GoldenFabricWarderThirdPhase] — nazwa] 정지
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[GoldenFabricWarderThirdPhase]`
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Słowo kluczowe [GoldenFabricWarderThirdPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +2, 가하는 피해량 +25%\n- 적중 시, 방어 레벨 감소 1 부여 (최대 9)\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +2, deal +25% damage\n- On Hit, inflict 1 Defense Level Down (max 9)\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +2, zadawane obrażenia +25%\n- Po trafieniu nakłada Spadek Poziomu Obrony 1 (maks. 9)\n- Znika na koniec tury
756. [Słowo kluczowe [GoldenFabricWarderThirdPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가\n적중 시 방어 레벨 감소 부여
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Final Power and deal more damage\nOn Hit, inflict Defense Level Down
   PL: Wzrost mocy końcowej i zadawanych obrażeń\nPrzy trafieniu spadek poziomu obrony
757. [Słowo kluczowe [GoldenFabricWarderThirdPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].flavor
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Słowo kluczowe [MeursaultBuffWarderThirdPhase] — nazwa] 이방인
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBuffWarderThirdPhase]`
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
759. [Słowo kluczowe [MeursaultBuffWarderThirdPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +3\n- 최종 위력 +3, 피해량 +30%\n- 신부와 합 진행 시,\n· 피해량 +(자신의 잃은 체력 비율)% (최대 90%)\n· 합 승리 시, 정신력 8 회복\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 5개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 3 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +3\n- Final Power +3 and deal +30% damage\n- When Clashing against the Chaplain:\n · Deal +(missing HP percentage on self)% damage (max 90%)\n · On Clash Win, heal 8 SP\n · On Clash Win, gain 1 E.G.O resource for each of the 5 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 3 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i maks. szybkość +3\n- Moc końcowa +3, obrażenia +30%\n- W starciu z kapelanem:\n· Obrażenia +(odsetek własnego utraconego HP)% (maks. 90%)\n· Po wygranym starciu odzyskuje 8 pkt Poczytalności\n· Po wygranym starciu zyskuje łącznie 5 zasobów E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 3 (bez limitu na walkę)\n- Odwrót niemożliwy
760. [Słowo kluczowe [MeursaultBuffWarderThirdPhase] — podsumowanie] 신부와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and deal more damage when Clashing with the Chaplain\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: W starciu z kapelanem wzrost siły starcia i obrażeń\nBez przełamania; nie ginie, dopóki żyje inny sojusznik
761. [Słowo kluczowe [MeursaultBuffWarderThirdPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].flavor
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Słowo kluczowe [GoldenNail] — nazwa] 못[Console]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenNail].name
   kontekst: identyfikator tagu w tekstach: `[GoldenNail]`
   limit: do 40 znaków
   EN: Nail [Console]
   PL: Gwóźdź [Console]
763. [Słowo kluczowe [GoldenNail] — opis] - 최댓값 : 9\n- 전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>수치가 9</u></b></mark></color>이면, 이번 턴 동안 이 효과를 보유한 수감자가 신부에게 <color=#ff6000><mark=#ff000040><b><u>공격 적중 시 자신의 최대 체력 2%만큼 고정 체력 피해</u></b></mark></color>를 입음 (이 효과로 흐트러지지 않음)\n- ‘시지프 시스템을 진짜 망가트리려고?’로 인하여 이 효과가 발동될 때, 수치만큼 침잠 얻고 (수치 x 2)만큼 흐트러짐 손상
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenNail].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Combat Start: <color=#ff6000><mark=#ff000040><b><u>At 9 Stacks, On Hit against the Chaplain</u></b></mark></color>, the Sinner who has this effect for this turn <color=#ff6000><mark=#ff000040><b><u>takes fixed damage equal to 2% of max HP</u></b></mark></color> (this effect cannot Stagger this unit)\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", gain Sinking equal to Stack and raise Stagger Threshold by (Stack x 2)
   PL: - Maks. wartość: 9\n- Jeśli na starcie walki <color=#ff6000><mark=#ff000040><b><u>wartość wynosi 9</u></b></mark></color>, w tej turze jednostka z tym efektem po <color=#ff6000><mark=#ff000040><b><u>trafieniu kapelana atakiem otrzymuje stałe obrażenia HP równe 2% maks. HP</u></b></mark></color> (nie przełamuje)\n- Gdy ‘Naprawdę chcesz zepsuć System Sisyphe?’ go aktywuje: zyskuje Zatonięcie o wartości efektu, obrażenia przełamania (wartość x 2)
764. [Słowo kluczowe [GoldenNail] — podsumowanie] 발동 시 침잠 얻음, 흐트러짐 손상\n최대 수치면 공격 적중 시 고정 피해 입음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenNail].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activated, gain Sinking and raise Stagger Threshold\nAt max Stack, take fixed damage when hit
   PL: Przy aktywacji Zatonięcie i obrażenia przełamania\nPrzy maks. wartości stałe obrażenia po trafieniu atakiem
765. [Słowo kluczowe [GoldenNail] — tekst klimatyczny] “어디 보자, 이 못에 대한 매뉴얼이… ‘당신은 죄악이 등을 타고…’ 음, 이건 아니고,”\n\n“여기 이쪽 42번째 서랍에… 있었는데… 아, 여기 있었군! ‘르누아르를 담당하는 시지프 시스템 관리자를 위한 콘솔 매뉴얼’.”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GoldenNail].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Let's see, the manual for this nail... 'You feel your sins crawling on your back...' Mm, no, not this one."\n\n"It should be in Drawer 42 over here... I know I put it... ah, there it is! 'Le Noir Administrator's Guide to the Sisyphe System Console Commands'."
   PL: “Zobaczmy, instrukcja do tego gwoździa… ‘Czujesz, jak grzech po plecach…’ hm, to nie to,”\n\n“Tu, w 42. szufladzie… była… o, tutaj! ‘Instrukcja konsoli dla administratora Systemu Sisyphe odpowiedzialnego za Le Noir’.”
766. [Słowo kluczowe [VibrationFocusing] — nazwa] 진동 - 보존
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=VibrationFocusing].name
   kontekst: identyfikator tagu w tekstach: `[VibrationFocusing]`
   limit: do 40 znaków
   EN: Tremor - Conservation
   PL: Drżenie - Zachowanie
767. [Słowo kluczowe [VibrationFocusing] — opis] - 진동 폭발 시 진동 위력의 (60 + 공격자의 충전 위력 또는 특수 충전 x 8)%만큼\n나태 피해를 입고 횟수 1 감소 (최대 120%)\n· 르누아르 소속 캐릭터의 스킬, 패시브 효과로 진동 폭발 시 이 효과로 횟수가 감소하지 않음\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=VibrationFocusing].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Sloth Damage equal to (60 + sum of Charge Potency or Unique Charge on the attacker x 8)% of Tremor Potency, and reduce the Count by 1 (max 120%)\n · When "Le Noir" units' Skills and Passives trigger Tremor Burst, the above effect does not reduce the Count\n- When hit by Tremor Burst Skills, raise Stagger Threshold by this effect's Potency\n- Turn End: Lose 1 Count\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Lenistwa równe (60 + moc Ładunku atakującego lub specjalnego Ładunku x 8)% mocy Drżenia i licznik spada o 1 (maks. 120%)\n· Przy Wybuchu Drżenia z umiejętności lub pasywki postaci Le Noir licznik nie spada od tego efektu\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Na koniec tury licznik -1\n(podlega tym samym efektom zwiększającym i zmniejszającym moc i licznik Drżenia)
768. [Słowo kluczowe [VibrationFocusing] — podsumowanie] 진동 폭발 시 나태 피해 입음\n진동 폭발 스킬로 피격 시 흐트러짐 손상
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=VibrationFocusing].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Tremor Burst, take Sloth Damage\nWhen hit by Skills that trigger Tremor Burst, raise Stagger Threshold
   PL: Obrażenia od Lenistwa przy Wybuchu Drżenia\nObrażenia przełamania po ciosie umiejętnością z Wybuchem Drżenia
769. [Słowo kluczowe [ExecutionNailThirdPhase] — nazwa] 못[Breakpoint]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[ExecutionNailThirdPhase]`
   limit: do 40 znaków
   EN: Nail [Breakpoint]
   PL: Gwóźdź [Breakpoint]
770. [Słowo kluczowe [ExecutionNailThirdPhase] — opis] - 최댓값 : 9\n- '시지프 시스템을 진짜 망가트리려고?'로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 10)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 10%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. wartość: 9\n- Gdy ‘Naprawdę chcesz zepsuć System Sisyphe?’ aktywuje ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe (wartość x 10)% maks. HP</u></b></mark></color> (min. 10)\n· Jeśli na początku walki ma wyposażoną umiejętność obronną, otrzymuje połowę tych obrażeń i nie ginie ani nie ulega przełamaniu od tego efektu
771. [Słowo kluczowe [ExecutionNailThirdPhase] — podsumowanie] 발동 시 고정 피해 입음\n수비 스킬 장착 시 피해 절반, 사망하지 않음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].summary
   (powtórzenie elementu 736 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Słowo kluczowe [ExecutionNailThirdPhase] — tekst klimatyczny] “관리 매뉴얼에 써 있더라고. 시스템 안에서 이 명령어에 못 박히면, 아무것도 못 한다고.”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].flavor
   limit: do 150 znaków
   EN: "The admin manual says it plain enough. Once this command nails you down inside the system, you can't do a thing."
   PL: “Było w instrukcji obsługi. Kogo w systemie przybije się tą komendą, ten nic już nie zrobi.”
773. [Słowo kluczowe [RestrainingNailThirdPhase] — nazwa] 못[Exception]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].name
   kontekst: identyfikator tagu w tekstach: `[RestrainingNailThirdPhase]`
   limit: do 40 znaków
   EN: Nail [Exception]
   PL: Gwóźdź [Exception]
774. [Słowo kluczowe [RestrainingNailThirdPhase] — opis] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>현재 체력의 50%만큼 고정 피해</u></b></mark></color>를 입고 <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 받는 피해가 절반으로 줄어들며, 해당 턴 종료 시 사라짐
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to 50% current HP</u></b></mark></color> and become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, halve damage taken, and this effect expires at Turn End
   PL: - Maks. wartość: 9\n- Jeśli na początku tury ma ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 50% obecnego HP</u></b></mark></color> i popada w <color=#ff6000><mark=#ff000040><b><u>przełamanie</u></b></mark></color>\n· Po aktywacji efekt znika na koniec tury\n· Mając Puls, nie ulega przełamaniu od tego efektu, obrażenia o połowę mniejsze, znika na koniec tury
775. [Słowo kluczowe [RestrainingNailThirdPhase] — podsumowanie] 턴 시작 시 고정 피해 입고 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않고 피해 절반
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Take fixed damage and become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered and take only half damage
   PL: Na początku tury stałe obrażenia i stan przełamania\nZ efektem Puls brak przełamania i połowa obrażeń
776. [Słowo kluczowe [RestrainingNailThirdPhase] — tekst klimatyczny] “예외적인 모든 것들도, 이 못에는 걸릴 수밖에 없지.”
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].flavor
   limit: do 120 znaków
   EN: "Even the exceptions can't help but get caught on this nail."
   PL: “Ten gwóźdź musi zahaczyć nawet o wszystko, co wyjątkowe.”
777. [Słowo kluczowe [ConnectionError_LowMorale] — nazwa] 싱크 오류
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ConnectionError_LowMorale]`
   limit: do 40 znaków
   EN: Sync Error
   PL: Błąd Synchronizacji
778. [Słowo kluczowe [ConnectionError_LowMorale] — opis] - 사기 저하\n- 받는 피해량 +12.5%\n- 속도 최솟값, 최댓값 -1\n- 보존을 소모하는 스킬의 피해량 -15%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +12.5% damage\n- Min & Max Speed -1\n- Deal -15% damage using Skills that consume Preservation
   PL: - Niskie morale\n- Otrzymywane obrażenia +12,5%\n- Min. i maks. szybkość -1\n- Obrażenia umiejętności zużywających Zachowanie -15%
779. [Słowo kluczowe [ConnectionError_LowMorale] — podsumowanie] 속도 최솟값, 최댓값 감소, 받는 피해량 증가\n보존을 소모하는 스킬의 피해량 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose Min & Max Speed, take more damage\nSkills that consume Preservation deal less damage
   PL: Spadek min. i maks. szybkości, większe otrzymywane obrażenia\nMniejsze obrażenia umiejętności zużywających Zachowanie
780. [Słowo kluczowe [ConnectionError_Panic] — nazwa] 싱크 오류
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ConnectionError_Panic]`
   (powtórzenie elementu 777 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [Słowo kluczowe [ConnectionError_Panic] — opis] - 패닉\n- 받는 피해량 +20%\n- 속도 최솟값, 최댓값 -2\n- 보존을 소모하는 스킬의 피해량 -25%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Take +20% damage\n- Min & Max Speed -2\n- Deal -25% damage using Skills that consume Preservation
   PL: - Panika\n- Otrzymywane obrażenia +20%\n- Min. i maks. szybkość -2\n- Obrażenia umiejętności zużywających Zachowanie -25%
782. [Słowo kluczowe [ConnectionError_Panic] — podsumowanie] 속도 최솟값, 최댓값 감소, 받는 피해량 증가\n보존을 소모하는 스킬의 피해량 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=ConnectionError_Panic].summary
   (powtórzenie elementu 779 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Słowo kluczowe [JeanneDesign] — nazwa] 못 박힘
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneDesign].name
   kontekst: identyfikator tagu w tekstach: `[JeanneDesign]`
   limit: do 40 znaków
   EN: Nailed
   PL: Przybicie
784. [Słowo kluczowe [JeanneDesign] — opis] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>코인 앞면 확률 95% 고정</color></mark></b></u>\n- 2이면, 자신과 합 하는 <color=#ff6000><mark color=#ff000040><b><u>대상의 합 위력 -2</color></mark></b></u>\n- 3이면, 전부 소모하여 다음 턴에 <color=#ff6000><mark color=#ff000040><b><u>앙가즈망(engagement)</color></mark></b></u>을 얻음\n- 턴 종료시 1 감소 (해당 효과를 얻은 턴에는 감소하지 않음)\n- 앙가즈망(engagement)이 있을 경우, 획득할 수 없음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneDesign].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>This unit has 95% chance to flip Heads</color></mark></b></u>\n- At 2 Stacks, <color=#ff6000><mark color=#ff000040><b><u>Clash Power -2 for targets</color></mark></b></u> Clashing with this unit\n- At 3 Stacks, consume all Stacks and gain <color=#ff6000><mark color=#ff000040><b><u>Engagement</color></mark></b></u> next turn\n- Turn End: Lose 1 Stack (does not lose Stack in the turn this effect is gained)\n- Cannot gain this effect if this unit has Engagement
   PL: - Maks. wartość: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Orzeł: stałe 95%</color></mark></b></u>\n- Przy 2 <color=#ff6000><mark color=#ff000040><b><u>siła starcia celu -2</color></mark></b></u> w starciu z nią\n- Przy 3 zużywa całość, w następnej turze: <color=#ff6000><mark color=#ff000040><b><u>Engagement</color></mark></b></u>\n- Koniec tury: -1 (nie w turze zyskania)\n- Niedostępny przy Engagement
785. [Słowo kluczowe [JeanneDesign] — tekst klimatyczny] 실존은 본질에 앞선다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneDesign].flavor
   limit: do 120 znaków
   EN: Existence precedes essence.
   PL: Egzystencja poprzedza esencję.
786. [Słowo kluczowe [JeanneManager] — nazwa] 앙가즈망(engagement)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneManager].name
   kontekst: identyfikator tagu w tekstach: `[JeanneManager]`
   limit: do 40 znaków
   EN: Engagement
   PL: Engagement
787. [Słowo kluczowe [JeanneManager] — opis] - <color=#ff6000><mark color=#ff000040><b><u>자신의 코인 앞면 확률 100% 고정</color></mark></b></u>\n- 자신과 합을 진행하거나 자신을 공격하는 <color=#ff6000><mark color=#ff000040><b><u>대상의 스킬 더하기 코인 뒷면 확률 100% 고정</color></mark></b></u>\n· 빼기 코인이면, 앞면 코인 확률 100% 고정\n- 포착 스킬 장착 또는 흐트러짐 시 효과 해제
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneManager].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - <color=#ff6000><mark color=#ff000040><b><u>This unit has 100% chance to flip Heads</color></mark></b></u>\n- Targets Clashing with or attacking this unit have <color=#ff6000><mark color=#ff000040><b><u>100% chance to flip Tails for Plus Coins</color></mark></b></u>\n · The said units' Minus Coins have 100% chance to flip Heads\n- Remove this effect upon equipping the "Focusing" Skill, or if this unit becomes Staggered
   PL: - <color=#ff6000><mark color=#ff000040><b><u>Własna szansa na orła stale 100%</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Szansa na reszkę monet dodatnich celu stale 100%</color></mark></b></u> w starciu z tą jednostką lub ataku na nią\n· Przy monetach ujemnych szansa na orła stale 100%\n- Znika przy umiejętności pochwycenia lub przełamaniu
788. [Słowo kluczowe [JeanneManager] — tekst klimatyczny] 나는 백화점을 세웠어. 그리고 지금은 런웨이 위의 모델이자, 무대 위의 배우지.\n\n마 퓌스, 당신은… 시네마겠지?
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneManager].flavor
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I designed the department store. And now, I'm a model on its runway, an actress on its stage.\n\nAnd you, ma puce... you'd be the cinéma itself, wouldn't you?
   PL: Zbudowałam dom towarowy. A teraz jestem modelką na wybiegu i aktorką na scenie.\n\nMa puce, ty jesteś… kinem, prawda?
789. [Słowo kluczowe [JeannePartner] — nazwa] 에트르 뿌르 오트뤼(être-pour-autrui)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartner].name
   kontekst: identyfikator tagu w tekstach: `[JeannePartner]`
   limit: do 40 znaków
   EN: Être-pour-autrui
   PL: Être-pour-autrui
790. [Słowo kluczowe [JeannePartner] — opis] - 이 효과 획득 시 대상의 모든 부정적인 효과 제거\n- 정신력을 45로 고정\n· 빼기 코인을 사용하는 인격일 경우, 정신력을 -30으로 고정\n- 흐트러짐 상태가 되지 않음\n- 잔느의 페이즈 변경 시 제거
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartner].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Targets that gain this effect lose all negative effects\n- Fix SP to 45\n · For Minus Coin Identities, fix SP to -30\n- Cannot be Staggered\n- Remove this effect when Jeanne enters a new phase
   PL: - Po zyskaniu tego efektu usuwa wszystkie negatywne efekty celu\n- Poczytalność stale wynosi 45\n· U Tożsamości z monetami ujemnymi stale -30\n- Nie ulega przełamaniu\n- Znika przy zmianie fazy Jeanne
791. [Słowo kluczowe [JeannePartner] — tekst klimatyczny] 당신은 내게 어떻게 보여지고 있을 것 같아?\n당신이 보는 자기 자신과 내가 보는 당신은 전혀 다를 거야.\n마 퓌스, 당신은 내 안에서 못 박혔어.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartner].flavor
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: How do you suppose you look to me? The self you see and the you I see must be entirely different.\nMa puce... you've already been nailed into place within me.
   PL: Jak myślisz, jak cię widzę?\nTo, jak widzisz siebie, i to, jak widzę cię ja, to pewnie zupełnie co innego.\nMa puce, we mnie przybito cię gwoździem.
792. [Słowo kluczowe [JeannePartnerTwo] — nazwa] 에트르 뿌르 수아(être-pour-soi)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartnerTwo].name
   kontekst: identyfikator tagu w tekstach: `[JeannePartnerTwo]`
   limit: do 40 znaków
   EN: Être-pour-soi
   PL: Être-pour-soi
793. [Słowo kluczowe [JeannePartnerTwo] — opis] - 정신력을 45로 고정\n- 피해를 받지 않음\n- 잔느의 페이즈 변경 시 제거
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartnerTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fix SP to 45\n- Does not take damage\n- Remove this effect when Jeanne enters a new phase
   PL: - Poczytalność stale wynosi 45\n- Nie otrzymuje obrażeń\n- Znika przy zmianie fazy Jeanne
794. [Słowo kluczowe [JeannePartnerTwo] — tekst klimatyczny] 의식을 가진다는 건 무서운 일이야. 어딘가 구멍이 생겨버릴 수밖에 없거든.\n\n채워줄래, 마 퓌스?
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePartnerTwo].flavor
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Consciousness is a frightening thing, you know. Somewhere within it, a hollow is bound to open.\n\nWill you fill it for me, ma puce?
   PL: Mieć świadomość to straszna rzecz. Gdzieś zawsze musi powstać dziura.\n\nWypełnisz ją, ma puce?
795. [Słowo kluczowe [JeannePathos] — nazwa] 파토스 - 데지르 데트르(désir d'être)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePathos].name
   kontekst: identyfikator tagu w tekstach: `[JeannePathos]`
   limit: do 40 znaków
   EN: Pathos - Désir d'être
   PL: Pathos - Désir d’être
796. [Słowo kluczowe [JeannePathos] — opis] - 최댓값: 100\n- 합 승리시 3 증가\n- 합 패배시 5 증가\n- 합 횟수만큼 증가\n- 턴 종료시 최댓값이면, 페이즈를 변경함
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePathos].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- On Clash Win, gain 3 Stacks\n- On Clash Lose, gain 5 Stacks\n- Gain Stack equal to Clash count\n- Turn End: At max Stack, enter a new phase
   PL: - Maks. wartość: 100\n- Po wygranym starciu rośnie o 3\n- Po przegranym starciu rośnie o 5\n- Rośnie o liczbę starć\n- Jeśli na koniec tury jest maksymalna, następuje zmiana fazy
797. [Słowo kluczowe [JeannePathos] — tekst klimatyczny] 열정과 정열. 붉은 파토스로 난 붉게 피어나고 싶었어.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeannePathos].flavor
   limit: do 140 znaków
   EN: I wanted to bloom red... with all that red passion, all that fervor, all that pathos burning within me.
   PL: Żar i namiętność. Czerwonym patosem chciałam rozkwitnąć na czerwono.
798. [Słowo kluczowe [JeanneLogos] — nazwa] 로고스 - 망끄 데트르(manque d'être)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneLogos].name
   kontekst: identyfikator tagu w tekstach: `[JeanneLogos]`
   limit: do 40 znaków
   EN: Logos - Manque d'être
   PL: Logos - Manque d’être
799. [Słowo kluczowe [JeanneLogos] — opis] - 최댓값: 100\n- 합 승리시 5 증가\n- 합 횟수만큼 증가\n- 수치 10당 공격 레벨 +1\n- 수치 20당 합 위력 +1
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneLogos].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- On Clash Win, gain 5 Stacks\n- Gain Stack equal to Clash count\n- Offense Level +1 for every 10 Stacks\n- Clash Power +1 for every 20 Stacks
   PL: - Maks. wartość: 100\n- Po wygranym starciu rośnie o 5\n- Rośnie o liczbę starć\n- Za każde 10 punktów wartości poziom ataku +1\n- Za każde 20 punktów wartości siła starcia +1
800. [Słowo kluczowe [JeanneLogos] — tekst klimatyczny] 당신에게는 무언가 결여되어 있어. 나도 그렇지. 그러니까 서로 채워줄 수 있어.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneLogos].flavor
   limit: do 120 znaków
   EN: There's something missing in you—in me, too. We can fill each other.
   PL: Czegoś ci brakuje. Mnie także. Dlatego możemy się nawzajem wypełnić.
801. [Słowo kluczowe [JeanneCheat] — nazwa] 데제스푸아르(désespoir)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneCheat].name
   kontekst: identyfikator tagu w tekstach: `[JeanneCheat]`
   limit: do 40 znaków
   EN: Désespoir
   PL: Désespoir
802. [Słowo kluczowe [JeanneCheat] — opis] - 코인 뒷면 확률 100%로 고정 (빼기 코인일 경우, 앞면으로 고정)\n- 턴 종료시 1 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneCheat].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This unit has 100% chance to flip Tails (for Minus Coins, Heads)\n- Turn End: Lose 1 Stack
   PL: - Szansa na reszkę stale 100% (przy monetach ujemnych stale orzeł)\n- Na koniec tury maleje o 1
803. [Słowo kluczowe [JeanneCheat] — tekst klimatyczny] …마 퓌스, 도피할 거야? 판단으로부터, 이 빛으로부터…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneCheat].flavor
   limit: do 120 znaków
   EN: ... Ma puce, are you running away? From judgment, from this light...?
   PL: …Ma puce, uciekniesz? Przed osądem, przed tym światłem…
804. [Słowo kluczowe [JeanneBlueprint] — nazwa] 델레스망(délaissement)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneBlueprint].name
   kontekst: identyfikator tagu w tekstach: `[JeanneBlueprint]`
   limit: do 40 znaków
   EN: Délaissement
   PL: Délaissement
805. [Słowo kluczowe [JeanneBlueprint] — opis] - 최댓값: 5\n- 수치당 합 위력 +1\n- 수치당 스킬로 받는 피해량 +10%\n- 턴 시작시 4이상이면, 아래 효과 적용\n· 모든 흐트러짐 선 제거\n· 흐트러짐 시 흐트러짐 상태 해제\n· 슬롯 가중치 +1
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneBlueprint].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Clash Power +1 for every Stack\n- Take +10% damage from Skills for every Stack\n- Turn Start: At 4+ Stacks, apply the following effects:\n · Remove all Stagger Thresholds\n · When Staggered, recover from Stagger\n · Slot Weight +1
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości siła starcia +1\n- Za każdy punkt wartości obrażenia otrzymywane od umiejętności +10%\n- Jeśli na początku tury wartość wynosi co najmniej 4:\n· Usuwa wszystkie progi przełamania\n· W stanie przełamania wychodzi z niego\n· Waga slotu +1
806. [Słowo kluczowe [JeanneBlueprint] — tekst klimatyczny] 그 무엇도 보장해 주지 않는 절망적 자유 속에서도, 시지프 백화점 안에서만큼은 설계와 시선에 따라 재단되고, 유지되는 축복을 누릴 수 있다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneBlueprint].flavor
   limit: do 250 znaków
   EN: Amid the freedom of despair that promises nothing, Grand Magasin Sisyphe alone offers a blessing: to be cut to measure by design and gaze, and in doing so, be given certainty and continuity.
   PL: Nawet w rozpaczliwej wolności, która niczego nie gwarantuje, w Domu Towarowym Sisyphe można zaznać błogosławieństwa: dać się skroić i utrzymać wedle projektu i spojrzenia.
807. [Słowo kluczowe [BoneNail] — nazwa] 라브젝트(l'abject)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BoneNail].name
   kontekst: identyfikator tagu w tekstach: `[BoneNail]`
   limit: do 40 znaków
   EN: L'Abject
   PL: L'Abject
808. [Słowo kluczowe [BoneNail] — opis] - 최댓값 : 5\n- 수치 1당, 속도 1 감소\n- 수치 1당, 출혈로 받는 피해 +20% (소수점 버림)\n- 기본 공격 스킬 사용 시, 수치만큼 자신의 출혈 횟수 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BoneNail].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Lose 1 Speed for every Stack\n- Take +20% damage from Bleed for every Stack (rounded down)\n- On Base Attack Skill Use, gain Bleed Count equal to Stack
   PL: - Maks. wartość: 5\n- Za każdy punkt szybkość -1\n- Za każdy punkt obrażenia od Krwawienia +20% (w dół)\n- Podstawowa umiejętność ataku: licznik Krwawienia + wartość
809. [Słowo kluczowe [BoneNail] — tekst klimatyczny] 내던져진 부속기관. 뷔페가 밀어내고, 뱉어내고, 쏟아냈다.\n\n자신의 몸에서 나왔으나, 밖으로 나온 이상 자신의 것이 아니다. 그러나 설령 상대에게 박히게 되더라도, 그것은 상대의 것이 아니다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BoneNail].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cast-off appendage. Buffet pushed it out, spat it forth, spilled it from within.\n\nThough it came from one's own body, once cast outside, it ceased to belong to the self. And even should it be inserted into another, it would never belong to that body either.
   PL: Odrzucony wyrostek. Buffet odepchnęła go, wypluła, wylała z siebie.\n\nWyszedł z jej ciała, lecz skoro znalazł się na zewnątrz, już do niej nie należy. A choćby utkwił w przeciwniku, nie będzie też jego.
810. [Słowo kluczowe [BuffetDream] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream]`
   limit: do 40 znaków
   EN: Pwie's Memories
   PL: Pamięć Pwie
811. [Słowo kluczowe [BuffetDream] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- For every Stack,\n · Base Offense Level -5\n · Base Defense Level -5\n · Clash Power -1\n- Turn Start: Heal (8 x Stack) SP
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości bazowy poziom ataku -5, bazowy poziom obrony -5, siła starcia -1\n- Na początku tury odzyskuje (8 x wartość) pkt Poczytalności
812. [Słowo kluczowe [BuffetDream1] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream1].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream1]`
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [Słowo kluczowe [BuffetDream1] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream1].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Słowo kluczowe [BuffetDream1] — tekst klimatyczny] 신발… 기뻤어…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream1].flavor
   limit: do 120 znaków
   EN: The shoes... made me really happy...
   PL: Buty… co za radość…
815. [Słowo kluczowe [BuffetDream2] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream2].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream2]`
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Słowo kluczowe [BuffetDream2] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream2].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [Słowo kluczowe [BuffetDream2] — tekst klimatyczny] 눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream2].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Dziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
818. [Słowo kluczowe [BuffetDream3] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream3].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream3]`
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Słowo kluczowe [BuffetDream3] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream3].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Słowo kluczowe [BuffetDream3] — tekst klimatyczny] 같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream3].flavor
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Wspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
821. [Słowo kluczowe [BuffetDream4] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream4].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream4]`
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Słowo kluczowe [BuffetDream4] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream4].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Słowo kluczowe [BuffetDream4] — tekst klimatyczny] 배고팠어… 아프게 하고 싶지 않았어… 괴로웠어…\n\n같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream4].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I was hungry... I didn't want to hurt anybody... It hurt so much...\n\nWe went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Ten głód… Bez chęci ranienia… To tak bolało…\n\nWspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
824. [Słowo kluczowe [BuffetDream5] — nazwa] 뿌이의 기억
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream5].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDream5]`
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Słowo kluczowe [BuffetDream5] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream5].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Słowo kluczowe [BuffetDream5] — tekst klimatyczny] 멈출 수 없었어… 보고 싶었어… 계속 혼자여서… 같이 가고 싶었어…\n\n배고팠어… 아프게 하고 싶지 않았어… 괴로웠어…\n\n같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDream5].flavor
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I couldn't stop... I missed you... I was all alone, so... I wanted to come with you...\n\nI was hungry... I didn't want to hurt anybody... It hurt so much...\n\nWe went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Nie dało się przestać… Ta tęsknota… Wciąż w samotności… Tak chciało się iść razem…\n\nTen głód… Bez chęci ranienia… To tak bolało…\n\nWspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
827. [Słowo kluczowe [BuffetDreamEnd] — nazwa] 나는… ‘뿌이’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDreamEnd].name
   kontekst: identyfikator tagu w tekstach: `[BuffetDreamEnd]`
   limit: do 40 znaków
   EN: I... am "Pwie".
   PL: Jestem… ‘Pwie’
828. [Słowo kluczowe [BuffetDreamEnd] — opis] - 기본 공격 레벨 -30\n- 기본 방어 레벨 -30\n- 받는 피해량 +100%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDreamEnd].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -30\n- Base Defense Level -30\n- Take +100% damage
   PL: - Bazowy poziom ataku -30\n- Bazowy poziom obrony -30\n- Otrzymywane obrażenia +100%
829. [Słowo kluczowe [BuffetDreamEnd] — tekst klimatyczny] 날 뿌이라 기억해줘.\n고마워.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetDreamEnd].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remember me as "Pwie," okay?\nThank you... for everything.
   PL: Pamiętaj mnie jako Pwie.\nDziękuję.
830. [Słowo kluczowe [BuffetRevival] — nazwa] 붉은 신의 목소리
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRevival].name
   kontekst: identyfikator tagu w tekstach: `[BuffetRevival]`
   limit: do 40 znaków
   EN: Voice of the Crimson God
   PL: Głos Szkarłatnego Boga
831. [Słowo kluczowe [BuffetRevival] — opis] - 최댓값 : 3\n- 사망하지 않음\n- 턴 종료 시 1 감소\n- 이 효과 소멸 시 본래의 모습(르루주 고위 스태프)으로 돌아가며, 붉은 신의 뜯긴 살점 상태에서 남아있던 체력 10당, 정신력 5 회복. 맥동 횟수 2 얻음\n· 얻은 맥동 횟수가 10 이상이면, 맥동 횟수를 모두 소모하고 소모한 수치 5당, 다음 턴에 폭주[르 데지르] 1 얻음
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRevival].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Cannot be defeated\n- Turn End: Lose 1 Stack\n- When this effect expires,\n · Return to "Le Rouge Senior Staff" form\n · Heal 5 SP for every 10 HP that remained while this unit was in "Ripped Flesh of the Crimson God" form; gain +2 Pulsation Count\n · If this unit gained 10+ Pulsation Count, consume all Pulsation Count; then, gain 1 Uncontrollable Rampage [Le Désir] next turn for every 5 Stacks consumed
   PL: - Maks. wartość: 3\n- Nie ginie\n- Na koniec tury maleje o 1\n- Gdy efekt znika, wraca do pierwotnej postaci (starszy rangą personel Le Rouge) i za każde 10 pkt HP pozostałych w stanie Wyrwanego Ciała Szkarłatnego Boga odzyskuje 5 pkt Poczytalności. Zyskuje Pulsowanie (licznik 2)\n· Jeśli zyskany licznik Pulsowania wynosi co najmniej 10, zużywa cały licznik Pulsowania i za każde 5 zużytych zyskuje na następną turę Szał [Le Désir] 1
832. [Słowo kluczowe [BuffetRevival] — tekst klimatyczny] 살고 또 살아라.\n\n경험한다는 것은, 산다는 것은.\n\n의식이 현재가 아닌 미래에 가 있는 것.\n기대하기 때문에 경험하고 싶은 것. 경험하고 싶기 때문에 살려는 것.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRevival].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Live, and live again.\n\nTo experience, to live, is for the mind to dwell not in the present, but already in the future.\n\nBecause one looks forward to what is yet to come, one longs to experience. And because one longs to experience, one chooses to go on living.
   PL: Żyj i żyj dalej.\n\nDoświadczać to żyć.\n\nTo świadomością być nie w teraźniejszości, lecz w przyszłości.\nChce się doświadczać, bo się czegoś oczekuje. Chce się żyć, bo chce się doświadczać.
833. [Słowo kluczowe [BuffetRouge] — nazwa] 폭주[르 데지르]
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRouge].name
   kontekst: identyfikator tagu w tekstach: `[BuffetRouge]`
   limit: do 50 znaków
   EN: Uncontrollable Rampage [Le Désir]
   PL: Szał [Le Désir]
834. [Słowo kluczowe [BuffetRouge] — opis] - 최댓값 : 3\n- 속도 최솟값 +1, 최댓값 +1\n- 출혈로 받는 피해량 -50%\n- 출혈 피해로 사망하지 않음\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRouge].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Min & Max Speed +1\n- Take -50% damage from Bleed\n- Cannot be defeated by Bleed damage\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Min. szybkość +1, maks. szybkość +1\n- Obrażenia otrzymywane od Krwawienia -50%\n- Nie ginie od obrażeń od Krwawienia\n- Na koniec tury maleje o 1
835. [Słowo kluczowe [BuffetRouge] — tekst klimatyczny] 절대 만족할 수 없다. 내 욕망이 아님에도, 내 것이라 착각하고 있기 때문에.\n\n이건 당신으로 인한, 당신으로부터 터져 나오는 욕망.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetRouge].flavor
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I can never be satisfied.\n\nEven though the desire is not truly mine, I mistake it for something that belongs to me.\n\nThis is a desire born of you—a desire that bursts forth from you, because of you.
   PL: Nigdy nie zaznasz sytości. Bo choć to nie twoje pragnienie, łudzisz się, że jest twoje.\n\nTo pragnienie, które wytryska z ciebie i przez ciebie.
836. [Słowo kluczowe [BuffetScruple] — nazwa] 뿌이와의 경험
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetScruple].name
   kontekst: identyfikator tagu w tekstach: `[BuffetScruple]`
   limit: do 40 znaków
   EN: Shared with Pwie
   PL: Przeżycia z Pwie
837. [Słowo kluczowe [BuffetScruple] — opis] - 속도 최솟값 +3, 최댓값 +3\n- 턴 시작 시 정신력 15 회복\n- 붉은 신[완숙]에게 받는 최종 피해량 -75%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetScruple].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Turn Start: Heal 15 SP\n- Take -75% final damage from The Crimson God [Adulthood]
   PL: - Min. i maks. szybkość +3\n- Początek tury: +15 Poczytalności\n- Końc. obr. od Szkarłatnego Boga [Pełna Dojrzałość] -75%
838. [Słowo kluczowe [BuffetScruple] — tekst klimatyczny] 분명 우리는 뿌이와 함께했다.\n\n망설임이, 그런 느낌이 떠오른다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetScruple].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We shared an experience with Pwie. Together. That much is certain.\n\nHesitation begins to surface.
   PL: Na pewno byliśmy razem z Pwie.\n\nPrzypomina się wahanie i tamto uczucie.
839. [Słowo kluczowe [BuffetResolve] — nazwa] 결단
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetResolve].name
   kontekst: identyfikator tagu w tekstach: `[BuffetResolve]`
   limit: do 40 znaków
   EN: Decision
   PL: Decyzja
840. [Słowo kluczowe [BuffetResolve] — opis] - 최댓값 : 1\n- 붉은 신[완숙]에게 가하는 피해량 +30%\n- 턴 시작 시 정신력 15 회복
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetResolve].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Deal +30% damage to The Crimson God [Adulthood]\n- Turn Start: Heal 15 SP
   PL: - Maks. wartość: 1\n- Obr. w Szkarłatnego Boga [Pełna Dojrzałość] +30%\n- Początek tury: +15 Poczytalności
841. [Słowo kluczowe [BuffetResolve] — tekst klimatyczny] ‘관리자로서 선택해야만 하겠지.’\n‘그렇습니다.’\n‘…….’\n‘…….’\n‘…결정했어.’
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=BuffetResolve].flavor
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "As Manager... I have to choose, don't I?"\n\n"Correct, Manager."\n\n"......."\n\n"......."\n\n"... I've made my decision."
   PL: ‘Jako Kierownik muszę dokonać wyboru.’\n‘Zgadza się.’\n‘…….’\n‘…….’\n‘…Postanowione.’
842. [Słowo kluczowe [MeursaultBuffetEnd] — nazwa] 못 박는 자
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffetEnd].name
   kontekst: identyfikator tagu w tekstach: `[MeursaultBuffetEnd]`
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Słowo kluczowe [MeursaultBuffetEnd] — opis] - 속도 최솟값 +3, 최댓값 +3\n- 최종 위력 +3\n- 이번 전투에서 자신의 스킬 사용 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=MeursaultBuffetEnd].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Final Power +3\n- On Skill Use, gain 2 additional E.G.O Resource for the said Skill's Affinity (2 times per turn)\n- Cannot Retreat
   PL: - Min. szybkość +3, maks. szybkość +3\n- Moc końcowa +3\n- W tej walce przy użyciu umiejętności zyskuje dodatkowo 2 zasoby E.G.O jej typu (2 razy na turę)\n- Odwrót niemożliwy
844. [Słowo kluczowe [GrandBuffet_LowMorale] — nazwa] 르 데지르(le désir)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GrandBuffet_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[GrandBuffet_LowMorale]`
   limit: do 40 znaków
   EN: Le Désir
   PL: Le Désir
845. [Słowo kluczowe [GrandBuffet_LowMorale] — opis] - 사기 저하\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GrandBuffet_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Offense Level +3\n- Defense Level +3
   PL: - Niskie morale\n- Poziom ataku +3\n- Poziom obrony +3
846. [Słowo kluczowe [GrandBuffet_Panic] — nazwa] 르 데지르(le désir)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GrandBuffet_Panic].name
   kontekst: identyfikator tagu w tekstach: `[GrandBuffet_Panic]`
   (powtórzenie elementu 844 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Słowo kluczowe [GrandBuffet_Panic] — opis] - 패닉\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=GrandBuffet_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Offense Level +5\n- Defense Level +5
   PL: - Panika\n- Poziom ataku +5\n- Poziom obrony +5
848. [Słowo kluczowe [LaRougeSuperior_LowMorale] — nazwa] 좀 더 가죽 밖으로!
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LaRougeSuperior_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LaRougeSuperior_LowMorale]`
   limit: do 40 znaków
   EN: Farther Past the Hide!
   PL: Jeszcze dalej poza skórę!
849. [Słowo kluczowe [LaRougeSuperior_LowMorale] — opis] - 사기 저하\n- 방어 레벨 2 감소\n- 공격 레벨 2 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LaRougeSuperior_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Defense Level -2\n- Offense Level +2
   PL: - Niskie morale\n- Poziom obrony -2\n- Poziom ataku +2
850. [Słowo kluczowe [LaRougeSuperior_Panic] — nazwa] 좀 더 가죽 밖으로!
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LaRougeSuperior_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LaRougeSuperior_Panic]`
   (powtórzenie elementu 848 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Słowo kluczowe [LaRougeSuperior_Panic] — opis] - 패닉\n- 방어 레벨 5 감소\n- 공격 레벨 3 증가
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=LaRougeSuperior_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Defense Level -5\n- Offense Level +3
   PL: - Panika\n- Poziom obrony -5\n- Poziom ataku +3
852. [Słowo kluczowe [Jeanne_LowMorale] — nazwa] 라 노제(la nausée)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Jeanne_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Jeanne_LowMorale]`
   limit: do 40 znaków
   EN: La Nausée
   PL: La Nausée
853. [Słowo kluczowe [Jeanne_LowMorale] — opis] - 사기 저하\n- 가하는 피해량 -10%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Jeanne_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -10% damage
   PL: - Niskie morale\n- Zadawane obrażenia -10%
854. [Słowo kluczowe [Jeanne_Panic] — nazwa] 라 노제(la nausée)
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Jeanne_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Jeanne_Panic]`
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
855. [Słowo kluczowe [Jeanne_Panic] — opis] - 패닉\n- 기본 위력 -1\n가하는 피해량 -10%
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=Jeanne_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Base Power -1\n- Deal -10% damage
   PL: - Panika\n- Moc bazowa -1\nZadawane obrażenia -10%

## Słowa kluczowe bitwy — BattleKeywords-a1c5p1
- plik gry: `BattleKeywords-a1c5p1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

856. [Słowo kluczowe [AaCePaBa] — nazwa] 강박
   źródło: BattleKeywords-a1c5p1.json :: dataList[id=AaCePaBa].name
   kontekst: identyfikator tagu w tekstach: `[AaCePaBa]`
   limit: do 40 znaków
   EN: Compulsion
   PL: Przymus
857. [Słowo kluczowe [AaCePaBa] — opis] 정신력 -25상태로 전투 시작. 턴 시작 시 정신력이 0 미만일 때 공격 위력 증가 3을 얻음.
   źródło: BattleKeywords-a1c5p1.json :: dataList[id=AaCePaBa].desc
   limit: do 120 znaków
   EN: Starts encounter with -25 SP. At less than 0 SP at Turn Start, gain 3 Attack Power Up.
   PL: Zaczyna walkę z Poczytalnością -25. Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.
858. [Słowo kluczowe [AaCePaBa] — podsumowanie] 정신력이 0 미만일 때 공격 위력 증가 3을 얻음
   źródło: BattleKeywords-a1c5p1.json :: dataList[id=AaCePaBa].summary
   limit: do 120 znaków
   EN: At less than 0 SP, gain 3 Attack Power Up
   PL: Przy Poczytalności poniżej 0 zyskuje Wzrost Mocy Ataku 3

## Słowa kluczowe bitwy — BattleKeywords-a1c5p2
- plik gry: `BattleKeywords-a1c5p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

859. [Słowo kluczowe [AaCePbBa] — nazwa] 창백한 소음
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBa].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBa]`
   limit: do 40 znaków
   EN: Pallid Noise
   PL: Blady Szum
860. [Słowo kluczowe [AaCePbBa] — opis] 정신력 감소 효율 +2.\n이 버프를 가지고 있을 때, 정신력이 -45이하라면 다음 턴에 소음 공황을 얻는다.\n턴 종료시 1 감소
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBa].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: SP Loss Efficiency +2\nIf at less than or equal to -45 SP and inflicted with this buff, gain Noise Panic next turn.\nTurn End: Reduce this effect by 1
   PL: Skuteczność obniżania Poczytalności +2.\nJeśli z tym efektem Poczytalność wynosi -45 lub mniej, w następnej turze zyskuje Panikę Szumu.\nNa koniec tury maleje o 1
861. [Słowo kluczowe [AaCePbBa] — podsumowanie] 정신력 감소 효율 +2
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBa].summary
   limit: do 120 znaków
   EN: SP Loss Efficiency +2
   PL: Skuteczność obniżania Poczytalności +2
862. [Słowo kluczowe [AaCePbBb] — nazwa] 소음 공황
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBb].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBb]`
   limit: do 40 znaków
   EN: Noise Panic
   PL: Panika Szumu
863. [Słowo kluczowe [AaCePbBb] — opis] 자신이 사용하는 모든 코인이 뒷면이 나옴.\n다음 턴에 사라짐
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBb].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every Coin this unit flips lands on tails.\nExpires next turn
   PL: Na wszystkich monetach używanych przez tę jednostkę wypada reszka.\nZnika w następnej turze
864. [Słowo kluczowe [AaCePbBb] — podsumowanie] 모든 코인이 뒷면이 나옴
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBb].summary
   limit: do 120 znaków
   EN: Every Coin lands on tails
   PL: Na wszystkich monetach wypada reszka
865. [Słowo kluczowe [AaCePbBc] — nazwa] 불순
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBc].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBc]`
   limit: do 40 znaków
   EN: Impurity
   PL: Nieczystość
866. [Słowo kluczowe [AaCePbBc] — opis] - 사기 저하\n- 취약 1을 얻음. 합 패배시 대상의 정신력 -2
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBc].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile. If this unit loses a clash, the target loses 2 SP
   PL: - Niskie morale\n- Zyskuje Podatność 1. Po przegranym starciu Poczytalność celu -2
867. [Słowo kluczowe [AaCePbBc] — podsumowanie] 합 패배시 대상의 정신력 -2
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBc].summary
   limit: do 120 znaków
   EN: Target loses 2 SP if this unit loses the clash
   PL: Po przegranym starciu Poczytalność celu -2
868. [Słowo kluczowe [AaCePbBd] — nazwa] 불순
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBd].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBd]`
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [Słowo kluczowe [AaCePbBd] — opis] - 패닉\n- 취약 2를 얻음. 합 패배시 대상의 정신력 -5
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBd].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Fragile. If this unit loses a clash, the target loses 5 SP
   PL: - Panika\n- Zyskuje Podatność 2. Po przegranym starciu Poczytalność celu -5
870. [Słowo kluczowe [AaCePbBd] — podsumowanie] 합 패배시 대상의 정신력 -5
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBd].summary
   limit: do 120 znaków
   EN: Target loses 5 SP if this unit loses the clash
   PL: Po przegranym starciu Poczytalność celu -5
871. [Słowo kluczowe [AaCePbBi] — nazwa] 형님의 시험
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBi].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBi]`
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
872. [Słowo kluczowe [AaCePbBi] — opis] 턴 종료 시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 3배로 받음.\n이 효과가 사라질 때 흐트러짐 상태가 아닌 경우, 다음 턴 시작 시 피해량 증가 5를 얻음
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBi].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Lose 1 Stack\n- While this effect is active, triple the damage taken from Skills and the amount of Stagger Threshold raised from Tremor Burst\n- If this unit is not Staggered when this effect expires, gain 5 Damage Up at the next Turn Start
   PL: Na koniec tury maleje o 1\nDopóki trwa ten efekt, obrażenia przełamania od umiejętności i Wybuchu Drżenia są potrójne.\nJeśli przy zniknięciu efektu jednostka nie jest w stanie przełamania, na początku następnej tury zyskuje Wzrost Obrażeń 5
873. [Słowo kluczowe [AaCePbBe] — nazwa] 앙갚음
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBe].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBe]`
   limit: do 40 znaków
   EN: Vengeance
   PL: Odwet
874. [Słowo kluczowe [AaCePbBe] — opis] - 사기 저하\n- 턴 시작 시 공격 위력 증가 1, 방어 레벨 감소 3을 얻고, 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음. (최대 체력의 3%당 피해량 증가 1을 얻음)
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBe].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Attack Power Up and 3 Defense Level Down. Gain Damage Up based on the amount of damage taken last turn (1 Damage Up for every 3% of Max HP lost)
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3 oraz Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze. (Wzrost Obrażeń 1 za każde 3% maks. HP)
875. [Słowo kluczowe [AaCePbBe] — podsumowanie] 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음.
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBe].summary
   limit: do 120 znaków
   EN: Gain Damage Up based on total damage taken last turn.
   PL: Zyskuje Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze.
876. [Słowo kluczowe [AaCePbBf] — nazwa] 앙갚음
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBf].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBf]`
   (powtórzenie elementu 873 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Słowo kluczowe [AaCePbBf] — opis] - 패닉\n- 턴 시작 시 공격 위력 증가 2, 방어 레벨 감소 6을 얻고, 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음. (최대 체력의 3%당 피해량 증가 1을 얻음)
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBf].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Attack Power Up and 6 Defense Level Down. Gain Damage Up based on the amount of damage taken last turn\n(1 Damage Up for every 3% of Max HP lost)
   PL: - Panika\n- Na początku tury zyskuje Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6 oraz Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze. (Wzrost Obrażeń 1 za każde 3% maks. HP)
878. [Słowo kluczowe [AaCePbBf] — podsumowanie] 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음.
   źródło: BattleKeywords-a1c5p2.json :: dataList[id=AaCePbBf].summary
   (powtórzenie elementu 875 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-a1c5p3
- plik gry: `BattleKeywords-a1c5p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

879. [Słowo kluczowe [AaCePcBa] — nazwa] 표식
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBa].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBa]`
   limit: do 40 znaków
   EN: Marked
   PL: Naznaczenie
880. [Słowo kluczowe [AaCePcBa] — opis] 우선 공격 지정 대상이 됨.\n피격시 얻는 모든 화상 위력, 화상 횟수의 2배를 추가로 얻음
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBa].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Will be primarily targeted.\nWhen hit, gain additional Burn Potency and Burn Count equal to 2 times the amount gained.
   PL: Staje się priorytetowym celem ataków.\nPo przyjęciu ciosu zyskuje dodatkowo dwukrotność całej zyskiwanej mocy i licznika Oparzenia
881. [Słowo kluczowe [AaCePcBb] — nazwa] 형광등 파편
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBb].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBb]`
   limit: do 40 znaków
   EN: Fluorescence Shard
   PL: Odłamek Świetlówki
882. [Słowo kluczowe [AaCePcBb] — opis] 턴 시작 시 호흡 3 얻음, 호흡 횟수 2 증가
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBb].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 3 Poise and +2 Poise Count
   PL: Na początku tury zyskuje Oddech 3, licznik Oddechu +2
883. [Słowo kluczowe [AaCePcBc] — nazwa] 맹목
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBc].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBc]`
   limit: do 40 znaków
   EN: Blind Obsession
   PL: Ślepa Obsesja
884. [Słowo kluczowe [AaCePcBc] — opis] 수치가 3이 되면 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBc].desc
   limit: do 120 znaków
   EN: At 3+ value, this unit becomes staggered.
   PL: Gdy wartość osiągnie 3, popada w przełamanie.
885. [Słowo kluczowe [AaCePcBg] — nazwa] 유충
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBg].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBg]`
   limit: do 40 znaków
   EN: Larva
   PL: Larwa
886. [Słowo kluczowe [AaCePcBg] — opis] 턴 종료 시 현재 체력이 가장 높은 아군에게 유충이 옮겨감.\n턴 시작 시 수치만큼 정신력 피해를 얻음.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBg].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Move Larva to the ally with the highest HP.\nTurn Start: Lose SP equal to the value of Larva on self.
   PL: Na koniec tury larwa przenosi się na sojusznika z najwyższym obecnym HP.\nNa początku tury zyskuje obrażenia Poczytalności równe wartości efektu.
887. [Słowo kluczowe [AaCePcBh] — nazwa] 녹색 점액
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBh].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBh]`
   limit: do 40 znaków
   EN: Green Slime
   PL: Zielony Śluz
888. [Słowo kluczowe [AaCePcBh] — opis] 감소할 때마다, 다음 턴에 녹색 점액을 생성함.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBh].desc
   limit: do 120 znaków
   EN: Generates Green Slime next turn every time this value shrinks
   PL: Przy każdym spadku w następnej turze powstaje Zielony Śluz.
889. [Słowo kluczowe [AaCePcBi] — nazwa] 거친 호흡
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBi].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBi]`
   limit: do 40 znaków
   EN: Uneven Breathing
   PL: Ciężkie Dyszenie
890. [Słowo kluczowe [AaCePcBi] — opis] 턴 종료 시 호흡을 5 잃음.\n가하는 피해량 +50%, 받는 피해량 +50%
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBi].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 5 Poise.\nDeal +50% damage and receive +50% damage
   PL: Na koniec tury traci 5 Oddechu.\nZadawane obrażenia +50%, otrzymywane obrażenia +50%
891. [Słowo kluczowe [AaCePcBj] — nazwa] 사냥감의 징표
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBj].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBj]`
   limit: do 40 znaków
   EN: Prey Mark
   PL: Piętno Zwierzyny
892. [Słowo kluczowe [AaCePcBj] — opis] 모든 피쿼드 선원의 타겟이 됨\n피쿼드 선원에게 받는 피해 50% 증가
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBj].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All Pequod crew targets this unit\nTake +50% damage from Pequod crew
   PL: Staje się celem wszystkich marynarzy Pequoda\nObrażenia otrzymywane od marynarzy Pequoda +50%
893. [Słowo kluczowe [AaCePcBk] — nazwa] 결박
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBk].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBk]`
   limit: do 40 znaków
   EN: Tangle
   PL: Skrępowanie
894. [Słowo kluczowe [AaCePcBk] — opis] 포획 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨. 이미 흐트러짐 상태인 대상에게는 이 효과가 적용되지 않음.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBk].desc
   limit: do 150 znaków
   EN: If inflicted against targets with Capture, Stagger target. Does not work against targets that are already Staggered.
   PL: Nałożone na ten sam cel co Pochwycenie, wprawia go w stan przełamania. Nie działa na cel już przełamany.
895. [Słowo kluczowe [AaCePcBl] — nazwa] 포획
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBl].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBl]`
   limit: do 40 znaków
   EN: Capture
   PL: Pochwycenie
896. [Słowo kluczowe [AaCePcBl] — opis] 결박 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨. 이미 흐트러짐 상태인 대상에게는 이 효과가 적용되지 않음.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBl].desc
   limit: do 150 znaków
   EN: If inflicted against targets with Tangle, Stagger target. Does not work against targets that are already Staggered.
   PL: Nałożone na ten sam cel co Skrępowanie, wprawia go w stan przełamania. Nie działa na cel już przełamany.
897. [Słowo kluczowe [AaCePcBn] — nazwa] 거역할 수 없는 명령
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBn].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBn]`
   limit: do 40 znaków
   EN: Undefiable Command
   PL: Nieodparty Rozkaz
898. [Słowo kluczowe [AaCePcBn] — opis] 스킬 사용 시 체력이 현재 체력의 10%만큼 감소. 스킬 최종 위력 +1,\n적중 시 에이해브의 정신력 8 회복, 자신과 에이해브에게 호흡 2 부여
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBn].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 10% of current HP when using a Skill. Skill Final Power +1\nOn Hit, Ahab heals 8 SP; apply 2 Poise to self and Ahab
   PL: Przy użyciu umiejętności HP spada o 10% obecnego HP. Moc końcowa umiejętności +1,\npo trafieniu Ahab odzyskuje 8 Poczytalności; Oddech 2 dla siebie i Ahaba
899. [Słowo kluczowe [AaCePcBn] — podsumowanie] 스킬 사용 시 체력 감소, 최종 위력 +1.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBn].summary
   limit: do 120 znaków
   EN: Lose HP when using a Skill; Final Power +1
   PL: Przy użyciu umiejętności spadek HP, moc końcowa +1.
900. [Słowo kluczowe [AaCePcBo] — nazwa] 핍의 자아
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBo].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBo]`
   limit: do 40 znaków
   EN: Pip's Ego
   PL: Jaźń Pipa
901. [Słowo kluczowe [AaCePcBo] — opis] 턴 시작 시 수치 1당 정신력 3 회복.\n회피 실패 시, 죄책감의 무게 스킬 사용 시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBo].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Heal 3 SP per value.\nDecreases when using Weight of Guilt after failing Evade.\nTurn End: If at 0, get Staggered.
   PL: Początek tury: +3 Poczytalności za punkt.\nMaleje po nieudanym uniku i przy Ciężarze winy.\nWartość 0 na koniec tury: przełamanie.
902. [Słowo kluczowe [AaCePcBo] — podsumowanie] 수치에 비례하여 정신력 회복. 회피 실패 시, 특정 스킬 사용 시 감소.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBo].summary
   limit: do 120 znaków
   EN: Heal SP by value. Reduce value when using a certain Skill after failing Evade.
   PL: Odzyskuje Poczytalność proporcjonalnie do wartości. Maleje po nieudanym uniku i przy użyciu określonej umiejętności.
903. [Słowo kluczowe [AaCePcBp] — nazwa] 스타벅의 자아
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBp].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBp]`
   limit: do 40 znaków
   EN: Starbuck's Ego
   PL: Jaźń Starbucka
904. [Słowo kluczowe [AaCePcBp] — opis] 턴 시작 시 수치 5당 보호 1 얻음.\n사냥감의 징표 가 있는 대상과의 합 패배 시 합에서 파괴된 코인 수만큼 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBp].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Gain 1 Protection for every 5 value.\nDecreases for every Coin destroyed in Clash against targets with Prey Mark.\nTurn End: If at 0, get Staggered.
   PL: Na początku tury za każde 5 punktów wartości zyskuje Ochronę 1.\nPo przegranym starciu z Piętnem Zwierzyny maleje o liczbę zniszczonych monet.\nWartość 0 na koniec tury: przełamanie.
905. [Słowo kluczowe [AaCePcBp] — podsumowanie] 수치에 비례하여 보호 얻음. 특정 대상과의 합 패배 시 감소.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBp].summary
   limit: do 120 znaków
   EN: Gain Protection by value. Reduce value when losing Clash against certain targets.
   PL: Zyskuje Ochronę proporcjonalnie do wartości. Maleje po przegranym starciu z określonym celem.
906. [Słowo kluczowe [AaCePcBq] — nazwa] 퀴케그의 자아
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBq].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBq]`
   limit: do 40 znaków
   EN: Queequeg's Ego
   PL: Jaźń Queequeg
907. [Słowo kluczowe [AaCePcBq] — opis] 턴 종료 시 보호막이 남아있으면 수치 증가\n턴 종료 시 보호막이 없거나 탈색된 참회 스킬 사용시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBq].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Gain value if Shielded\nTurn End: Lose value when without Shield or when using Bleached Atonement.\nTurn End: At 0, get Staggered.
   PL: Jeśli na koniec tury zostaje Tarcza, wartość rośnie\nMaleje bez Tarczy na koniec tury lub przy Wyblakłej Skrusze.\nWartość 0 na koniec tury: przełamanie.
908. [Słowo kluczowe [AaCePcBq] — podsumowanie] 턴 종료 시 보호막 유무에 따라 수치 증가 또는 감소.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBq].summary
   limit: do 120 znaków
   EN: Turn End: Depending on whether this unit is Shielded or not, lose or gain value.
   PL: Na koniec tury wartość rośnie lub maleje zależnie od tego, czy jest Tarcza.
909. [Słowo kluczowe [AaCePcBe] — nazwa] 하얀 공황
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBe].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBe]`
   limit: do 40 znaków
   EN: Pallid Panic
   PL: Biała Panika
910. [Słowo kluczowe [AaCePcBe] — opis] 정신력 감소 효율 +2
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBe].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Słowo kluczowe [AaCePcBf] — nazwa] 하얀 공황
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBf].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBf]`
   (powtórzenie elementu 909 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
912. [Słowo kluczowe [AaCePcBf] — opis] 턴 종료 시 속박 2를 얻음.\n자신이 사용하는 모든 코인이 뒷면이 나옴.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBf].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 2 Bind at Turn End.\nEvery Coin this unit flips lands on tails.
   PL: Na koniec tury zyskuje Spętanie 2.\nNa wszystkich monetach używanych przez tę jednostkę wypada reszka.
913. [Słowo kluczowe [AaCePcBr] — nazwa] 원호 방어 보호막
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBr].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBr]`
   limit: do 40 znaków
   EN: Assist Barrier
   PL: Tarcza Osłaniania
914. [Słowo kluczowe [AaCePcBr] — opis] 피격 시 피해만큼 수치 감소.\n턴 종료 시 사라지지 않음.\n턴 종료 시 수치가 0이 되면 다음 턴에 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBr].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduce value by the amount of damage taken.\nDoes not expire at the end of the turn.\nTurn End: If this value is at 0, get Staggered next turn.
   PL: Po przyjęciu ciosu wartość maleje o otrzymane obrażenia.\nNie znika na koniec tury.\nJeśli na koniec tury wartość wynosi 0, w następnej turze popada w przełamanie.
915. [Słowo kluczowe [AaCePcBs] — nazwa] 원호 방어
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBs].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBs]`
   limit: do 40 znaków
   EN: Assist Defense
   PL: Osłanianie
916. [Słowo kluczowe [AaCePcBs] — opis] 에이해브를 공격하는 스킬의 타겟팅이 자신의 슬롯으로 이동됨.\n이 효과를 가진 캐릭터의 슬롯 가중치가 무제한으로 증가함.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBs].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Pull skills targeting Ahab to this unit's slot.\nThe unit with this effect has unlimited Slot Weight.
   PL: Umiejętności atakujące Ahaba zostają przekierowane na slot tej jednostki.\nWaga slotu postaci z tym efektem rośnie bez ograniczeń.
917. [Słowo kluczowe [AaCePcBt] — nazwa] 원호 공격
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBt].name
   kontekst: identyfikator tagu w tekstach: `[AaCePcBt]`
   limit: do 40 znaków
   EN: Assist Attack
   PL: Atak Wspierający
918. [Słowo kluczowe [AaCePcBt] — opis] 에이해브의 공격 스킬 종료 시 에이해브가 공격한 대상을 1회 일방 공격함.\n이 때 사용하는 스킬은 '명령을 받들어...' 스킬과 동일한 코인 값, 코인 효과, 공격 레벨을 가짐.
   źródło: BattleKeywords-a1c5p3.json :: dataList[id=AaCePcBt].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After Ahab's attack, commence unopposed attack against the same target Ahab attacked.\nThe Skill used in this action has the same Offense Level, Coin values and effects as this unit's 'I Follow Orders...' Skill.
   PL: Po zakończeniu umiejętności ataku Ahaba wykonuje 1 atak jednostronny na zaatakowany przez Ahaba cel.\nUżyta wtedy umiejętność ma te same wartości monet, efekty monet i poziom ataku co umiejętność ‘Wykonuję rozkazy…’.

## Słowa kluczowe bitwy — BattleKeywords-a1c6p2
- plik gry: `BattleKeywords-a1c6p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

919. [Słowo kluczowe [AaCfPbBe] — nazwa] 사냥감 표시
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBe].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBe]`
   limit: do 40 znaków
   EN: Marked Prey
   PL: Oznaczenie Zwierzyny
920. [Słowo kluczowe [AaCfPbBe] — opis] - 이번 턴동안 피해 받지 않고 공격 종료시, 열등감 1 부여 이후 소멸\n- 최대 1
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBe].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit does not take damage during this turn, inflict 1 Inferiority Complex at Attack End then expires\n- Max Stack: 1
   PL: - Jeśli w tej turze zakończy atak bez otrzymania obrażeń, nakłada Kompleks niższości 1 i znika\n- Maks. 1
921. [Słowo kluczowe [AaCfPbBf] — nazwa] 열등감
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBf].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBf]`
   limit: do 40 znaków
   EN: Inferiority Complex
   PL: Kompleks Niższości
922. [Słowo kluczowe [AaCfPbBf] — opis] - 피격시마다 받는 체력 피해량의 (20% * 수치)만큼 피해를 입음.\n- 최대 5
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBf].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Every time this unit is hit, take ((20% of HP damage taken) * Value) damage\n- Max Value: 5
   PL: - Po każdym przyjęciu ciosu otrzymuje obrażenia równe (20% x wartość) otrzymanych obrażeń HP.\n- Maks. 5
923. [Słowo kluczowe [AaCfPbBf] — podsumowanie] 받는 체력 피해량의 (20% * 수치)만큼 피해를 입음.
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBf].summary
   limit: do 120 znaków
   EN: Take ((20% of HP damage taken) * Value) damage
   PL: Otrzymuje obrażenia równe (20% x wartość) otrzymanych obrażeń HP.
924. [Słowo kluczowe [AaCfPbBa] — nazwa] 폭발하는 우울
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBa].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBa]`
   limit: do 40 znaków
   EN: Explosive Gloom
   PL: Wybuchowe Przygnębienie
925. [Słowo kluczowe [AaCfPbBa] — opis] - 우울 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 정신력 피해 3, 자신은 침잠 횟수를 1 얻고, 다음 턴에 공격 레벨 증가 1 얻음 (턴 당 최대 9회 발동)
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBa].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gloom Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: inflict 3 SP damage on the attacker, gain 1 Sinking Count, and gain 1 Offense Level Up next turn (9 times per turn)
   PL: - Odporność na typ Przygnębienie +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu zadaje celowi 3 pkt obrażeń Poczytalności, zyskuje Zatonięcie (licznik 1) i w następnej turze Wzrost Poziomu Ataku 1 (maks. 9 razy na turę)
926. [Słowo kluczowe [AaCfPbBb] — nazwa] 폭발하는 질투
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBb].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBb]`
   limit: do 40 znaków
   EN: Explosive Envy
   PL: Wybuchowa Zazdrość
927. [Słowo kluczowe [AaCfPbBb] — opis] - 질투 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 공격 레벨 증가 1, 출혈 2, 출혈 횟수 2 부여, 다음 턴에 방어 레벨 감소 1 얻음 (턴 당 최대 9회 발동)
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBb].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Envy Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: apply 1 Offense Level Up, inflict 2 Bleed, and 2 Bleed Count on attacker, and gain 1 Defense Level Down next turn (9 times per turn)
   PL: - Odporność na typ Zazdrość +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu nakłada na cel Wzrost Poziomu Ataku 1, Krwawienie 2 (licznik 2) i w następnej turze zyskuje Spadek Poziomu Obrony 1 (maks. 9 razy na turę)
928. [Słowo kluczowe [AaCfPbBc] — nazwa] 폭발하는 분노
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBc].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBc]`
   limit: do 40 znaków
   EN: Explosive Wrath
   PL: Wybuchowy Gniew
929. [Słowo kluczowe [AaCfPbBc] — opis] - 분노 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 다음 턴에 공격 레벨 증가 1, 방어 레벨 감소 1 얻음 (턴 당 최대 9회 발동)
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBc].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wrath Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: Gain 1 Offense Level Up and 1 Defense Level Down next turn (9 times per turn)
   PL: - Odporność na typ Gniew +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu w następnej turze zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1 (maks. 9 razy na turę)
930. [Słowo kluczowe [AaCfPbBd] — nazwa] 깊은 상실
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBd].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPbBd]`
   limit: do 40 znaków
   EN: Deep Bereavement
   PL: Głęboka Strata
931. [Słowo kluczowe [AaCfPbBd] — opis] 턴 시작 시 속도 5 감소, 방어 레벨 감소 5 얻음
   źródło: BattleKeywords-a1c6p2.json :: dataList[id=AaCfPbBd].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 5 Speed and gain 5 Defense Level Down
   PL: Na początku tury szybkość -5, zyskuje Spadek Poziomu Obrony 5

## Słowa kluczowe bitwy — BattleKeywords-a1c6p3
- plik gry: `BattleKeywords-a1c6p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

932. [Słowo kluczowe [AaCfPcBe] — nazwa] 깊은 상실
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBe].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBe]`
   (powtórzenie elementu 930 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Słowo kluczowe [AaCfPcBe] — opis] 공격 종료 시 정신력 5 피해 입힘.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBe].desc
   limit: do 120 znaków
   EN: Inflict 5 SP damage at Attack End.
   PL: Po zakończeniu ataku zadaje 5 pkt obrażeń Poczytalności.
934. [Słowo kluczowe [AaCfPcBf] — nazwa] 해방되지 못한 서글픔
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBf].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBf]`
   limit: do 40 znaków
   EN: Fettered Woe
   PL: Niewyzwolony Smutek
935. [Słowo kluczowe [AaCfPcBf] — opis] 특정 조건에서 턴 종료시 3이상이면, 다음 턴에 모든 부위가 흐트러짐 상태가 됨.\n사슬 부위에 취약을 3 얻고 소멸함.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBf].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Under a certain condition, and at 3+ Value, all Parts become Staggered next turn.\nExpires after applying 3 Fragile to the Chain Part
   PL: Jeśli przy określonym warunku na koniec tury wynosi co najmniej 3, w następnej turze przełamanie wszystkich części.\nZyskuje Podatność 3 na części z łańcuchem i znika.
936. [Słowo kluczowe [AaCfPcBg] — nazwa] 분노의 대상
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBg].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBg]`
   limit: do 40 znaków
   EN: Subject of Wrath
   PL: Obiekt Gniewu
937. [Słowo kluczowe [AaCfPcBg] — opis] 마음이 찢겨진 히스클리프의 공격에 우선 지정 당함.\n죽음을 맞이할 때, 다른 인격에게 부여가 됨.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBg].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Becomes a priority attack target for Heathcliff the Heartbroken.\nWhen this unit is killed, this effect moves to a different Identity.
   PL: Priorytetowy cel ataków Heathcliffa o rozdartym sercu.\nPo śmierci efekt przechodzi na inną Tożsamość
938. [Słowo kluczowe [AaCfPcBb] — nazwa] 버틀러의 표식
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBb].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBb]`
   limit: do 40 znaków
   EN: Butler's Mark
   PL: Znak Butlera
939. [Słowo kluczowe [AaCfPcBb] — opis] 특정 공격 스킬의 가중치 증가에 사용됨
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBb].desc
   limit: do 120 znaków
   EN: Used to raise Atk Weight of certain Attack Skills
   PL: Służy do zwiększania wagi określonych umiejętności ataku
940. [Słowo kluczowe [AaCfPcBc] — nazwa] 포박술
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBc].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBc]`
   limit: do 40 znaków
   EN: Binding Technique
   PL: Sztuka Pętania
941. [Słowo kluczowe [AaCfPcBc] — opis] - 최대 3\n- 턴 종료시 1 증가\n- 턴 종료 시 다음 턴에 속박을 수치만큼 얻음.\n- 턴 종료 시 수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.\n 소멸하지 않음.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBc].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max 3\n- Turn End: increases by 1\n- Turn End: gain Bind equal to the Value of this effect.\n- Turn End: if at 3 Value, become Staggered for the rest of the Encounter.\nDoes not expire.
   PL: - Maks. 3\n- Na koniec tury rośnie o 1\n- Na koniec tury zyskuje na następną turę Spętanie o wartości efektu.\n- Jeśli na koniec tury wartość wynosi 3, popada w przełamanie do końca tej walki.\n Nie znika.
942. [Słowo kluczowe [AaCfPcBc] — podsumowanie] 다음 턴에 속박을 수치만큼 얻음.\n수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBc].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Bind equal to the Value next turn.\nIf at 3 Value, become Staggered for the rest of the Encounter.
   PL: Zyskuje na następną turę Spętanie o wartości efektu.\nPrzy wartości 3 przełamanie do końca tej walki.
943. [Słowo kluczowe [AaCfPcBh] — nazwa] 고통스러운 분노
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBh].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBh]`
   limit: do 40 znaków
   EN: Excruciating Rage
   PL: Bolesny Gniew
944. [Słowo kluczowe [AaCfPcBh] — opis] 공격자에게 폭발하는 분노가 있으면 받는 피해 +100%
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBh].desc
   limit: do 120 znaków
   EN: If the attacker has Explosive Wrath, take +100% damage
   PL: Jeśli atakujący ma efekt Wybuchowy gniew, otrzymywane obrażenia +100%
945. [Słowo kluczowe [AaCfPcBm] — nazwa] 고통의 벼락
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBm].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBm]`
   limit: do 40 znaków
   EN: Lightning of Suffering
   PL: Grom Udręki
946. [Słowo kluczowe [AaCfPcBm] — opis] - 합 승리 시 대상에게 찢어지는 마음을 부여하고, 대상에게 체력 피해를 7 준다.\n- 합 패배 또는 일방 공격 종료 시 찢어지는 마음을 얻고, 체력 피해를 7 받는다.\n- 스킬 종료 시 1 감소
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBm].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Win: Inflict Breaking Heart and deal 7 HP damage.\n- Clash Lose or After Unopposed Attack: Gain Breaking Heart and take 7 HP damage.\n- Reduced by 1 at Skill End
   PL: - Po wygranym starciu nakłada na cel Pękające serce i zadaje mu 7 pkt obrażeń HP.\n- Po przegranym starciu lub ataku jednostronnym zyskuje Pękające serce, 7 obrażeń HP.\n- Po zakończeniu umiejętności maleje o 1
947. [Słowo kluczowe [AaCfPcBn] — nazwa] 찢어지는 마음
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBn].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBn]`
   limit: do 40 znaków
   EN: Breaking Heart
   PL: Pękające Serce
948. [Słowo kluczowe [AaCfPcBn] — opis] - (수치 X 0.2)만큼 모든 죄악 속성 내성 증가\n- 수치가 3이 되면 흐트러짐 상태가 된다.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Every Sin Affinity Resistance is increased by (Value x 0.2)\n- At 3 Value, become Staggered.
   PL: - Odporności na wszystkie typy grzechu rosną o (wartość x 0,2)\n- Gdy wartość osiągnie 3, popada w przełamanie.
949. [Słowo kluczowe [AaCfPcBp] — nazwa] 다가갈 용기
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBp].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBp]`
   limit: do 40 znaków
   EN: Courage to Approach
   PL: Odwaga, by Podejść
950. [Słowo kluczowe [AaCfPcBp] — opis] - 턴 종료시 정신력 10 회복\n- 매 턴마다 공격 위력 증가 3, 보호 5 얻음\n- 피격 시 정신력 5 회복. 다음 턴에 공격 레벨 증가 1 얻음.(턴 당 3회)\n- 턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.\n- 이번 전투동안 생존한 아군이 자신을 제외하여 1명 이상 있을 때, 히스클리프의 체력이 1 미만으로 감소하지 않는다.\n이번 전투동안 자신의 퇴각 관련 기능이 작동하지 않음.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBp].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Heal 10 SP\n- Gain 3 Attack Power Up and 5 Protection every turn\n- When attacked, heal 5 SP. Gain 1 Offense Level Up next turn. (3 times per turn)\n- Turn Start: If at less than 0 SP, gain 3 Attack Power Up.\n- As long as there are 1 or more other surviving ally in this Encounter, Heathcliff's HP does not drop below 1.\nThis unit's Retreat abilities do not activate for the duration of this Encounter.
   PL: - Na koniec tury odzyskuje 10 pkt Poczytalności\n- Co turę zyskuje Wzrost Mocy Ataku 3 i Ochronę 5\n- Po przyjęciu ciosu odzyskuje 5 pkt Poczytalności. W następnej turze zyskuje Wzrost Poziomu Ataku 1. (3 razy na turę)\n- Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.\n- Gdy w tej walce żyje co najmniej 1 inny sojusznik, HP Heathcliffa nie spada poniżej 1.\nW tej walce funkcje związane z odwrotem nie działają.
951. [Słowo kluczowe [AaCfPcBo] — nazwa] 각오
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBo].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBo]`
   limit: do 40 znaków
   EN: Determination
   PL: Determinacja
952. [Słowo kluczowe [AaCfPcBo] — opis] - 턴 종료시 정신력 10 회복\n- 피격 시 다음 턴에 공격 레벨 증가 1 얻음. (턴 당 3회)\n- 턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.\n- 이번 전투동안 생존한 아군이 자신을 제외하여 1명 이상 있을 때, 히스클리프의 체력이 1 미만으로 감소하지 않는다.\n이번 전투동안 퇴각 관련 기능이 작동하지 않음.
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBo].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Heal 10 SP\n- When attacked, gain 1 Offense Level Up next turn. (3 times per turn)\n- Turn Start: If at less than 0 SP, gain 3 Attack Power Up.\n- As long as there are 1 or more other surviving ally in this Encounter, Heathcliff's HP does not drop below 1.\nThis unit's Retreat abilities do not activate for the duration of this Encounter.
   PL: - Na koniec tury odzyskuje 10 pkt Poczytalności\n- Po przyjęciu ciosu w następnej turze zyskuje Wzrost Poziomu Ataku 1. (3 razy na turę)\n- Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.\n- Gdy w tej walce żyje co najmniej 1 inny sojusznik, HP Heathcliffa nie spada poniżej 1.\nW tej walce funkcje związane z odwrotem nie działają.
953. [Słowo kluczowe [AaCfPcBq] — nazwa] 찢긴 마음
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBq].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBq]`
   limit: do 40 znaków
   EN: Broken Heart
   PL: Rozdarte Serce
954. [Słowo kluczowe [AaCfPcBq] — opis] - 최대 속도 값 +2\n- 매 턴마다 피해량 증가, 취약 3 얻음\n- 메인 공격 대상이 히스클리프면 공격 스킬의 최종 위력 +2\n- 히스클리프에게 합 패배 시 다음 턴에 속박 3, 피해량 감소 3 얻음
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBq].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Speed +2\n- Gain 3 Damage Up and 3 Fragile every turn\n- If the main target is Heathcliff, the Attack Skill gains Final Power +2\n- Clash Lose against Heathcliff: gain 3 Bind and 3 Damage Down next turn
   PL: - Maks. szybkość +2\n- Co turę zyskuje Wzrost Obrażeń i Podatność 3\n- Jeśli głównym celem ataku jest Heathcliff, moc końcowa umiejętności ataku +2\n- Po przegranym starciu z Heathcliffem w następnej turze zyskuje Spętanie 3 i Spadek Obrażeń 3
955. [Słowo kluczowe [AaCfPcBr] — nazwa] 고통 속에서...비참하게 깨어나기를!
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBr].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBr]`
   limit: do 40 znaków
   EN: May She... Wake in Torment!
   PL: Obyś nędznie ocknął się… w męce!
956. [Słowo kluczowe [AaCfPcBr] — opis] 고통의 벼락이 부여된 대상과 합 진행 시 합 위력 -6
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBr].desc
   limit: do 120 znaków
   EN: Clash Power -6 in a Clash against targets with Lightning of Suffering
   PL: W starciu z celem, na którym jest Grom Udręki, siła starcia -6
957. [Słowo kluczowe [AaCfPcBi] — nazwa] 고열기전
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBi].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBi]`
   limit: do 40 znaków
   EN: Superthermogenesis
   PL: Mechanizm Gorączki
958. [Słowo kluczowe [AaCfPcBi] — opis] 턴 종료 시 수치에 비례하여 고정 피해를 받고 효과 소멸
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBi].desc
   limit: do 120 znaków
   EN: Turn End: Take fixed damage based on Stack and lose this effect
   PL: Na koniec tury otrzymuje stałe obrażenia proporcjonalne do wartości, a efekt znika
959. [Słowo kluczowe [Unobservable] — nazwa] 관측 불가
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=Unobservable].name
   kontekst: identyfikator tagu w tekstach: `[Unobservable]`
   limit: do 40 znaków
   EN: Unobservable
   PL: Niemożliwe do Zaobserwowania
960. [Słowo kluczowe [AaCfPcBs] — nazwa] 방해하지마
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBs].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBs]`
   limit: do 40 znaków
   EN: Away With You
   PL: Nie Przeszkadzaj
961. [Słowo kluczowe [AaCfPcBs] — opis] 남은 보호막 수치
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=AaCfPcBs].desc
   limit: do 120 znaków
   EN: Remaining Shield Value
   PL: Pozostała wartość Tarczy
962. [Słowo kluczowe [RageResonance] — nazwa] 움켜쥔 분노
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=RageResonance].name
   kontekst: identyfikator tagu w tekstach: `[RageResonance]`
   limit: do 40 znaków
   EN: Seized Wrath
   PL: Zaciśnięty Gniew
963. [Słowo kluczowe [RageResonance] — opis] 턴 종료 시, 다음 턴에 공격 레벨 증가를 {0} 얻음 (매 턴마다 효과 강화됨)
   źródło: BattleKeywords-a1c6p3.json :: dataList[id=RageResonance].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn End: gain {0} Offense Level Up next turn (effect intensifies with each turn)
   PL: Na koniec tury zyskuje na następną turę Wzrost Poziomu Ataku {0} (efekt rośnie z każdą turą)

## Słowa kluczowe bitwy — BattleKeywords-a1c7p1
- plik gry: `BattleKeywords-a1c7p1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

964. [Słowo kluczowe [BloodScissor] — nazwa] 핏빛 가위날
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissor].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissor]`
   limit: do 40 znaków
   EN: Blood-tinged Scissorblades
   PL: Krwawe Ostrza Nożyc
965. [Słowo kluczowe [BloodScissor] — opis] - 최댓값 : 10\n- 핏빛 가위날 1단계\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Blood-tinged Scissorblades\n- Used for special skills
   PL: - Maks. wartość: 10\n- Krwawe Ostrza Nożyc, stopień 1\n- Służy umiejętnościom specjalnym
966. [Słowo kluczowe [BloodScissorTwo] — nazwa] 핏빛 가위날 II
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorTwo].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorTwo]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades II
   PL: Krwawe Ostrza Nożyc II
967. [Słowo kluczowe [BloodScissorTwo] — opis] - 최댓값 : 20\n- 핏빛 가위날 2단계\n- 턴 시작시 수치 5당 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorTwo].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartość: 20\n- Krwawe Ostrza Nożyc, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1\n- Służy umiejętnościom specjalnym
968. [Słowo kluczowe [BloodScissorThree] — nazwa] 핏빛 가위날 III
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorThree].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorThree]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades III
   PL: Krwawe Ostrza Nożyc III
969. [Słowo kluczowe [BloodScissorThree] — opis] - 최댓값 : 30\n- 핏빛 가위날 3단계\n- 턴 시작시 수치 5당 공격 레벨 증가 2, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorThree].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Blood-tinged Scissorblades\n- Turn Start: gain 2 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartość: 30\n- Krwawe Ostrza Nożyc, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 2 i Spadek Poziomu Obrony 1\n- Służy umiejętnościom specjalnym
970. [Słowo kluczowe [BloodDinner] — nazwa] 혈찬
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner].name
   kontekst: identyfikator tagu w tekstach: `[BloodDinner]`
   limit: do 40 znaków
   EN: Bloodfeast
   PL: Krwawa Uczta
971. [Słowo kluczowe [BloodDinner] — opis] - 최댓값 : 999\n- 해당 장소에서 발생한 출혈 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함\n- 아군 중 같은 턴에 혈찬을 소모하는 상위 권속이 있으면, 해당 캐릭터가 혈찬을 소모할 때까지 혈찬을 소모할 수 없음
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 999\n- Stores all Bleed damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters\n- If there is a higher Kindred among the allies who also consumes Bloodfeast, this unit cannot consume Bloodfeast until that ally consumes it first.
   PL: - Maks. wartość: 999\n- Gromadzi obrażenia od Krwawienia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci\n- Jeśli w tej samej turze Krwawą Ucztę zużywa sojuszniczy wyższy rangą krewniak, nie można jej zużyć, dopóki ta postać jej nie zużyje
972. [Słowo kluczowe [BloodDinner_Accumulation] — nazwa] 누적 소모 혈찬
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].name
   kontekst: identyfikator tagu w tekstach: `[BloodDinner_Accumulation]`
   limit: do 40 znaków
   EN: Bloodfeast Consumed
   PL: Łącznie Zużyta Krwawa Uczta
973. [Słowo kluczowe [BloodDinner_Accumulation] — opis] - 최댓값 : 999\n- 이번 전투 동안 누적 소모한 혈찬이 표시됨
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 999\n- Displays the total amount of Bloodfeast consumed in this Encounter
   PL: - Maks. wartość: 999\n- Pokazuje łączne zużycie Krwawej Uczty w tej walce
974. [Słowo kluczowe [FamineBlood_LowMorale] — nazwa] 굶주림
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FamineBlood_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[FamineBlood_LowMorale]`
   limit: do 40 znaków
   EN: Hunger
   PL: Głód
975. [Słowo kluczowe [FamineBlood_LowMorale] — opis] - 사기 저하\n턴 시작 시, 속박 1, 공격 위력 증가 2 얻음.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FamineBlood_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 1 Bind and 2 Attack Power Up.
   PL: - Niskie morale\nNa początku tury zyskuje Spętanie 1 i Wzrost Mocy Ataku 2.
976. [Słowo kluczowe [FamineBlood_Panic] — nazwa] 굶주림
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FamineBlood_Panic].name
   kontekst: identyfikator tagu w tekstach: `[FamineBlood_Panic]`
   (powtórzenie elementu 974 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Słowo kluczowe [FamineBlood_Panic] — opis] - 패닉\n턴 시작 시, 속박 2, 공격 위력 증가 4 얻음.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FamineBlood_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 2 Bind and 4 Attack Power Up.
   PL: - Panika\nNa początku tury zyskuje Spętanie 2 i Wzrost Mocy Ataku 4.
978. [Słowo kluczowe [DuelDeclaration_Camille] — nazwa] 결투 선포 - 까미유
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=DuelDeclaration_Camille].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclaration_Camille]`
   limit: do 40 znaków
   EN: Declared Duel - Camille
   PL: Wyzwanie na Pojedynek - Camille
979. [Słowo kluczowe [DuelDeclaration_Camille] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1\n공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회)\n부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸.\n다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=DuelDeclaration_Camille].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash between the unit that inflicted Declared Duel and the unit with the status, the declarer has +1 Clash Power. On Hit, the declarer gains 1 Haste next turn. (4 times per turn)\n- Expires when the unit inflicts Declared Duel on a different target. \n- Replaced when another unit inflicts Declared Duel on the same target.
   PL: Gdy nakładający toczy starcie z oznaczoną postacią, siła starcia +1\nPo trafieniu atakiem w następnej turze zyskuje Przyspieszenie 1. (maks. 4 razy na turę)\nZnika, gdy nakładający nałoży ten efekt na inny cel.\nZastępuje go Wyzwanie na Pojedynek innej postaci.
980. [Słowo kluczowe [RecklessDuel] — nazwa] 무모한 결투
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RecklessDuel].name
   kontekst: identyfikator tagu w tekstach: `[RecklessDuel]`
   limit: do 40 znaków
   EN: Foolhardy Duel
   PL: Zuchwały Pojedynek
981. [Słowo kluczowe [RecklessDuel] — opis] 턴 종료시 전투 중 전체 체력의 잃어버린 체력 10%당 다음 턴에 합 위력 증가를 얻음. (최대 5)\n턴 종료시 전투 중 전체 체력의 잃어버린 체력 10%당 다음 턴에 속박을 얻음. (최대 5)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RecklessDuel].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: gain 1 Clash Power Up next turn for every 10% of the missing HP. (max 5)\nTurn End: gain 1 Bind next turn for every 10% of the missing HP. (max 5)
   PL: Koniec tury: za każde 10% utraconego HP na następną turę Wzrost Siły Starcia (maks. 5)\nNa koniec tury za każde 10% HP utraconego w walce zyskuje na następną turę Spętanie. (maks. 5)
982. [Słowo kluczowe [ConcentratedAttack] — nazwa] 집중 공격
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttack].name
   kontekst: identyfikator tagu w tekstach: `[ConcentratedAttack]`
   limit: do 40 znaków
   EN: Focused Attack
   PL: Skupiony Atak
983. [Słowo kluczowe [ConcentratedAttack] — opis] 이전 턴에 공격 성공한 슬롯에 스킬 사용시 누적된 공격 성공 턴 수에 따라 다음과 같은 효과를 얻음.\n- 공격 성공 누적 1턴: 합 위력 +1\n- 공격 성공 누적 2턴: 기본 위력 + 1\n- 공격 성공 누적 3턴: 기본 위력 + 1, 코인 위력 + 1
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttack].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When using a Skill against the same Slot this unit successfully hit last turn, gain the following effects based on the number of consecutive turns it successfully hit the Slot\n- 1 Consecutive hit: Clash Power +1\n- 2 Consecutive hits: Base Power +1\n- 3 Consecutive hits: Base Power +1, Coin Power +1
   PL: Przy użyciu umiejętności na slot trafiony atakiem w poprzedniej turze zyskuje efekty zależnie od liczby tur z udanym atakiem:\n- 1 tura: siła starcia +1\n- 2 tury: moc bazowa +1\n- 3 tury: moc bazowa +1, moc monety +1
984. [Słowo kluczowe [TrulyWeak] — nazwa] 약자
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=TrulyWeak].name
   kontekst: identyfikator tagu w tekstach: `[TrulyWeak]`
   limit: do 40 znaków
   EN: The Weak
   PL: Słabeusz
985. [Słowo kluczowe [TrulyWeak] — opis] - 가하는 피해량 -10%
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=TrulyWeak].desc
   limit: do 120 znaków
   EN: - Damage Dealt -10%
   PL: - Zadawane obrażenia -10%
986. [Słowo kluczowe [RealPaperBear] — nazwa] 진짜 곰
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RealPaperBear].name
   kontekst: identyfikator tagu w tekstach: `[RealPaperBear]`
   limit: do 40 znaków
   EN: An Actual Bear
   PL: Prawdziwy Niedźwiedź
987. [Słowo kluczowe [RealPaperBear] — opis] - 사람까지 잡아먹는 무시무시한 곰
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RealPaperBear].desc
   limit: do 120 znaków
   EN: - It eats people. How fearsome!
   PL: - Straszliwy niedźwiedź, który pożera nawet ludzi
988. [Słowo kluczowe [BloodScissorScars] — nazwa] 깊게 베인 상처
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorScars].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorScars]`
   limit: do 40 znaków
   EN: Deep Laceration
   PL: Głęboka Rana Cięta
989. [Słowo kluczowe [BloodScissorScars] — opis] - 출혈 횟수가 3 증가하고, 자신의 출혈이 발동됨. 이후  출혈 횟수 1 감소.\n- 턴 종료 시 제거
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodScissorScars].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +3 Bleed Count and trigger Bleed on self. Then, lose 1 Bleed Count.\n- Expires at Turn End
   PL: - Licznik Krwawienia +3 i wywołuje efekt własnego Krwawienia. Następnie licznik Krwawienia -1.\n- Znika na koniec tury
990. [Słowo kluczowe [LineCutting] — nazwa] 재봉 대상
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=LineCutting].name
   kontekst: identyfikator tagu w tekstach: `[LineCutting]`
   limit: do 40 znaków
   EN: Sewing Target
   PL: Cel Szycia
991. [Słowo kluczowe [LineCutting] — opis] - ???의 우선 공격 대상이 됨.\n- 턴 종료 시 제거
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=LineCutting].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Prioritized by ???.\n- Expires at Turn End
   PL: - Staje się priorytetowym celem ataków ???.\n- Znika na koniec tury
992. [Słowo kluczowe [StarvingBarberOne] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=StarvingBarberOne].name
   kontekst: identyfikator tagu w tekstach: `[StarvingBarberOne]`
   limit: do 40 znaków
   EN: Withered
   PL: Zgrzybiałość
993. [Słowo kluczowe [StarvingBarberOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=StarvingBarberOne].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 15 Base Offense Level\n- Lose 15 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -15\n- Bazowy poziom obrony -15
994. [Słowo kluczowe [StarvingBarberTwo] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=StarvingBarberTwo].name
   kontekst: identyfikator tagu w tekstach: `[StarvingBarberTwo]`
   (powtórzenie elementu 992 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
995. [Słowo kluczowe [StarvingBarberTwo] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=StarvingBarberTwo].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 25 Base Offense Level\n- Lose 25 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -25\n- Bazowy poziom obrony -25
996. [Słowo kluczowe [BloodShooting] — nazwa] 블러드슈팅!!
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodShooting].name
   kontekst: identyfikator tagu w tekstach: `[BloodShooting]`
   limit: do 40 znaków
   EN: Blood-shooting!!
   PL: Blood-shooting!!
997. [Słowo kluczowe [BloodShooting] — opis] 사망 시\n- 혈찬 30 증가\n- 가장 수량이 적은 E.G.O 자원 2 증가\n- 다음 턴에 자신과 같은 팀의 캐릭터의 모든 물리 내성이 0.1 증가. 이 효과는 중첩됨. (최대 5)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=BloodShooting].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Death:\n- Bloodfeast +30\n- gain 2 E.G.O resource for the least-owned E.G.O resource\n- Next turn: all allies gain 0.1 to all Phys. Resistances. This effect can stack. (max 5)
   PL: Po śmierci:\n- Krwawa Uczta +30\n- Najsłabiej zgromadzony zasób E.G.O +2\n- W następnej turze wszystkie odporności fizyczne postaci z drużyny tej jednostki rosną o 0,1. Efekt się kumuluje. (maks. 5)
998. [Słowo kluczowe [RighteousFeeling] — nazwa] 정의로운 기분이라네!!
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RighteousFeeling].name
   kontekst: identyfikator tagu w tekstach: `[RighteousFeeling]`
   limit: do 40 znaków
   EN: HOW RIGHTEOUS!!
   PL: Ależ to prawe uczucie!!
999. [Słowo kluczowe [RighteousFeeling] — opis] - 매 턴 종료 시, 다음 턴에 신속 1, 공격 레벨 증가 3, 방어 레벨 감소 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RighteousFeeling].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At every Turn End: gain 1 Haste, 3 Offense Level Up, and 3 Defense Level Down next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Na koniec każdej tury zyskuje na następną turę Przyspieszenie 1, Wzrost Poziomu Ataku 3 i Spadek Poziomu Obrony 3\n- Co 3 minione tury dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga, na następną turę: Wzrost Siły Starcia 1 (1 raz na turę)
1000. [Słowo kluczowe [DuelDeclarationMeursault] — nazwa] 결투 선포 - 뫼르소
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=DuelDeclarationMeursault].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclarationMeursault]`
   limit: do 40 znaków
   EN: Declared Duel - Meursault
   PL: Wyzwanie na Pojedynek - Meursault
1001. [Słowo kluczowe [DuelDeclarationMeursault] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1\n공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회)\n부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸.\n다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=DuelDeclarationMeursault].desc
   (powtórzenie elementu 979 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Słowo kluczowe [ConcentratedAttackMeursault] — nazwa] 집중 공격 - 뫼르소
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].name
   kontekst: identyfikator tagu w tekstach: `[ConcentratedAttackMeursault]`
   limit: do 40 znaków
   EN: Focused Attack - Meursault
   PL: Skupiony Atak - Meursault
1003. [Słowo kluczowe [ConcentratedAttackMeursault] — opis] <집중 전투 전용>\n집중 공격을 부여한 캐릭터가 대상 슬롯의 집중 공격 수치에 따라 다음 효과를 얻음\n1스택: 합 위력 +1\n2스택: 기본 위력 + 1\n3스택: 기본 위력 + 1, 코인 위력 + 1\n- 부여한 캐릭터가 한 턴 동안 집중 공격이 부여된 슬롯에 공격을 성공하지 못하면, 소멸.\n- 부여한 캐릭터가 다른 슬롯에 이 효과를 부여하면 소멸.\n- 부여된 슬롯에 다른 캐릭터의 집중 공격이 부여될 경우, 교체됨.\n- 다음 턴 시작시 제거된 슬롯에 집중 공격이 있었다면, 해당 부위의 모든 슬롯에 부여된 집중 공격을 편성 순서 순으로 재배치함.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Focused Encounters Only>\nThe unit that inflicted this Focused Attack gains the following effects based on the target Slot's Focused Attack Stack.\n  · 1x Stack: Gain Clash Power +1\n  · 2x Stack: Gain Base Power +1\n  · 3x Stack: Gain Base Power +1 and Coin Power +1\n- Expires if, for a turn, the unit that inflicted it fails to hit the Slot inflicted with their Focused Attack.\n- Expires if the unit that inflicted Focused Attack inflicts it on a different Slot.\n- Replaced if a different unit inflicts Focused Attack on a Slot already inflicted with Focused Attack.\n- At the start of the next turn, if a Slot inflicted with Focused Attack is no longer present, rearrange all Focused Attacks inflicted against the Slots of that Part in the order of Deployment
   PL: <Tylko skupiona walka>\nNakładający skupiony atak zyskuje efekty zależnie od wartości skupionego ataku na slocie celu:\nwartość 1: siła starcia +1\nwartość 2: moc bazowa +1\nwartość 3: moc bazowa +1, moc monety +1\n- Znika, gdy nakładający przez turę nie trafi w slot ze skupionym atakiem.\n- Znika, gdy nakładający nałoży efekt na inny slot.\n- Zastępuje go skupiony atak innej postaci na tym samym slocie.\n- Jeśli na początku następnej tury usunięty slot miał skupiony atak, przenosi skupione ataki wszystkich slotów tej części według kolejności formacji.
1004. [Słowo kluczowe [Duello_LowMorale] — nazwa] 1:1 전력
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=Duello_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Duello_LowMorale]`
   limit: do 40 znaków
   EN: Duel Specialist
   PL: Cała Moc 1:1
1005. [Słowo kluczowe [Duello_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 2 얻음. 합 패배 시 방어 레벨 감소 1얻음 (턴 당 최대 3). 속도 최솟값 -1
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=Duello_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Offense Level Up. On Clash Lose, gain 1 Defense Level Down(max 3 per turn). Min. Speed -1
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2. Po przegranym starciu zyskuje Spadek Poziomu Obrony 1 (maks. 3 na turę). Min. szybkość -1
1006. [Słowo kluczowe [Duello_Panic] — nazwa] 1:1 전력
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=Duello_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Duello_Panic]`
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Słowo kluczowe [Duello_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 증가 4 얻음. 합 패배 시 방어 레벨 감소 2얻음 (턴 당 최대 6). 속도 최솟값 -1
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=Duello_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 4 Offense Level Up. On Clash Lose, gain 2 Defense Level Down(max 6 per turn). Min. Speed -1
   PL: - Panika\n- Na początku tury zyskuje Wzrost Poziomu Ataku 4. Po przegranym starciu zyskuje Spadek Poziomu Obrony 2 (maks. 6 na turę). Min. szybkość -1
1008. [Słowo kluczowe [RighteousFeelingSancho] — nazwa] 피눈물을 머금고, 내가 책임지겠다.
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RighteousFeelingSancho].name
   kontekst: identyfikator tagu w tekstach: `[RighteousFeelingSancho]`
   limit: do 70 znaków
   EN: I will take responsibility, through my bloody tears.
   PL: Przełykając krwawe łzy, biorę to na siebie.
1009. [Słowo kluczowe [RighteousFeelingSancho] — opis] - 경혈을 얻을 때마다, 경혈을 1 추가로 얻음. (턴 당 최대 5회)\n- 매 턴 종료 시, 다음 턴에 신속 2, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=RighteousFeelingSancho].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 additional Hardblood every time this unit gains Hardblood. (5 times per turn)\n- At every Turn End: gain 2 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Przy każdym zyskaniu Twardej Krwi zyskuje dodatkowo 1 Twardej Krwi. (maks. 5 razy na turę)\n- Na koniec każdej tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Ataku 3\n- Za każde 3 minione tury zyskuje dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga w następnej turze zyskuje Wzrost Siły Starcia 1 (1 raz na turę)
1010. [Słowo kluczowe [UnfinishedDreamSancho] — nazwa] 물보다 진한 피에서 벗어나지 못하여,
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=UnfinishedDreamSancho].name
   kontekst: identyfikator tagu w tekstach: `[UnfinishedDreamSancho]`
   limit: do 90 znaków
   EN: In which is recounted the thralldom to blood thicker than water.
   PL: Nie mogąc się wyrwać z krwi gęstszej niż woda,
1011. [Słowo kluczowe [UnfinishedDreamSancho] — opis] - 경혈을 얻을 때마다, 경혈을 2 추가로 얻음. (턴 당 최대 5회)\n- 매 턴 종료 시, 다음 턴에 신속 2, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=UnfinishedDreamSancho].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 2 additional Hardblood every time this unit gains Hardblood. (5 times per turn)\n- At every Turn End: gain 2 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 2 Clash Power Up next turn (once per turn)
   PL: - Przy każdym zyskaniu Twardej Krwi zyskuje dodatkowo 2 Twardej Krwi. (maks. 5 razy na turę)\n- Na koniec każdej tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Ataku 3\n- Za każde 3 minione tury zyskuje dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga w następnej turze zyskuje Wzrost Siły Starcia 1 (1 raz na turę)
1012. [Słowo kluczowe [FragmentOfHopeSancho] — nazwa] 고통 받은 가족들을 위해 피의 만찬을 열고,
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FragmentOfHopeSancho].name
   kontekst: identyfikator tagu w tekstach: `[FragmentOfHopeSancho]`
   limit: do 90 znaków
   EN: Which treats the banquet of blood for the Family's suffering.
   PL: Wyprawiając krwawą ucztę dla udręczonej rodziny,
1013. [Słowo kluczowe [FragmentOfHopeSancho] — opis] 수치만큼 합 위력 증가\n가하는 피해량 +10%
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FragmentOfHopeSancho].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power Up equal to Stack\nDeal +10% damage
   PL: Siła starcia rośnie o wartość efektu\nZadawane obrażenia +10%
1014. [Słowo kluczowe [FragmentOfHopeTwoSancho] — nazwa] 자식을 등진 어버이를 처단하여 모든 죄악감을 짊어진 어느 혈귀에 대하여
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FragmentOfHopeTwoSancho].name
   kontekst: identyfikator tagu w tekstach: `[FragmentOfHopeTwoSancho]`
   limit: do 100 znaków
   EN: Of how a certain Bloodfiend came to bear the guilt of patricide alone.
   PL: O pewnym Krwiopijcy, który zgładził Ojca odwróconego od dzieci i wziął na siebie wszystkie winy
1015. [Słowo kluczowe [FragmentOfHopeTwoSancho] — opis] - 수치당 합 위력 +4\n- 전투 시작 시 자신과 아군에게 보호막 부여\n- 가하는 피해량 +20%\n- 적중시마다 고정 피해 1 입힘
   źródło: BattleKeywords-a1c7p1.json :: dataList[id=FragmentOfHopeTwoSancho].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power +4 for every value\n- Apply Shield to self and all allies at Combat Start\n- Deal +20% damage\n- On Hit, deal 1 fixed damage as well
   PL: - Za każdy punkt wartości siła starcia +4\n- Na początku walki nakłada Tarczę na siebie i sojuszników\n- Zadawane obrażenia +20%\n- Przy każdym trafieniu zadaje 1 pkt stałych obrażeń

## Słowa kluczowe bitwy — BattleKeywords-a1c7p2
- plik gry: `BattleKeywords-a1c7p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1016. [Słowo kluczowe [BloodyHand] — nazwa] 피로 물든 손
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloodyHand].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHand]`
   limit: do 40 znaków
   EN: Bloodied Hand
   PL: Ręka Zbroczona Krwią
1017. [Słowo kluczowe [BloodyHand] — opis] - 최댓값: 10\n- 기본값 : 0\n- 수치가 10이면, 자신의 스킬 적중시 파열 1 추가로 부여
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloodyHand].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Base Value: 0\n- At 10 Stack: inflict +1 additional Rupture On Hit with this unit's Skill
   PL: - Maks. wartość: 10\n- Wartość bazowa: 0\n- Przy wartości 10 trafienie umiejętnością nakłada dodatkowo Rozerwanie 1
1018. [Słowo kluczowe [BloomingThorns] — nazwa] 피어나는 가시
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThorns]`
   limit: do 40 znaków
   EN: Blooming Thorn
   PL: Kwitnący Cierń
1019. [Słowo kluczowe [BloomingThorns] — opis] - 최댓값 : 10\n- 스킬로 피해를 받을 때, 공격자에게 스택의 절반만큼 출혈을 부여하고 1 감소 (올림하여 처리)
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- When taking damage from Skills, inflict Bleed equal to half of this effect's Stack against the Attacker (rounded up)
   PL: - Maks. wartość: 10\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe połowie wartości i maleje o 1 (zaokrąglenie w górę)
1020. [Słowo kluczowe [BloomingThorns] — podsumowanie] 공격자에게 스택 절반만큼 출혈 부여
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns].summary
   limit: do 120 znaków
   EN: Inflict Bleed equal to Stack against the Attacker
   PL: Nakłada na atakującego Krwawienie równe połowie wartości
1021. [Słowo kluczowe [BloomingThorns_2nd] — nazwa] 피를 엮은 가시
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_2nd].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThorns_2nd]`
   limit: do 40 znaków
   EN: Bloodwoven Thorn
   PL: Cierń z Uplecionej Krwi
1022. [Słowo kluczowe [BloomingThorns_2nd] — opis] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 3당 공격 레벨 증가 1 얻음 (최대 3)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +1\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 1을 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +1
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_2nd].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 3 Stack (max 3)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +1 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 1 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +1
   PL: - Efekty dające Kwitnący Cierń dają zamiast niego ten efekt\n- Maks. wartość: 10\n- Na początku tury za każde 3 punkty wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 3)\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe wartości i maleje o 1 (zaokrąglenie w górę)\n- Nakładane przy trafieniu efektami umiejętności Krwawienie i licznik Krwawienia +1\n- Gdy efektem monety nakłada na sojusznika (prócz siebie) Wzrost Poziomu Ataku lub Obrony, nakłada dodatkowo na następną turę Wzrost Siły Starcia 1\n- Moc monety umiejętności zużywających Krwawą Ucztę +1
1023. [Słowo kluczowe [BloomingThorns_2nd] — podsumowanie] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +1\n아군일 경우 합 위력 증가 1 부여\n혈찬 소모 스킬일 경우 코인 위력 +1
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_2nd].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +1 more Bleed Potency & Count\nApply 1 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +1
   PL: Nakłada na atakującego Krwawienie równe wartości\nNakładane Krwawienie i licznik +1\nSojusznikom Wzrost Siły Starcia 1\nUmiejętności zużywające Krwawą Ucztę: moc monety +1
1024. [Słowo kluczowe [BloomingThorns_3rd] — nazwa] 피로 빚은 가시
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_3rd].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThorns_3rd]`
   limit: do 40 znaków
   EN: Bloodmolded Thorn
   PL: Cierń Ulepiony z Krwi
1025. [Słowo kluczowe [BloomingThorns_3rd] — opis] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 2당 공격 레벨 증가 1 얻음 (최대 5)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +2\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 2를 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +2, 피해량 +50%\n- '퍼레이드는 영원히 반복될거야' 스킬 사용 시, 체력을 회복하는 대신 그 수치만큼 정신력을 회복
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_3rd].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 2 Stack (max 5)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +2 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 2 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +2 and deal +50% damage\n- When using 'The Parade Repeats for Eternity' Skill, instead of healing HP, heal the same value as SP
   PL: - Efekty dające Kwitnący Cierń dają zamiast niego ten efekt\n- Maks. wartość: 10\n- Na początku tury za każde 2 punkty wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 5)\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe wartości i maleje o 1 (zaokrąglenie w górę)\n- Nakładane przy trafieniu efektami umiejętności Krwawienie i licznik Krwawienia +2\n- Gdy efektem monety nakłada na sojusznika (prócz siebie) Wzrost Poziomu Ataku lub Obrony, nakłada dodatkowo na następną turę Wzrost Siły Starcia 2\n- Umiejętności zużywające Krwawą Ucztę: moc monety +2, obrażenia +50%\n- Przy użyciu umiejętności ‘Parada Będzie Trwać w Nieskończoność’ zamiast HP odzyskuje tyle samo Poczytalności
1026. [Słowo kluczowe [BloomingThorns_3rd] — podsumowanie] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +2\n아군일 경우 합 위력 증가 2 부여\n혈찬 소모 스킬일 경우 코인 위력 +2, 피해량 +50%
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=BloomingThorns_3rd].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +2 more Bleed Potency & Count\nApply 2 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +2 and deal +50% damage
   PL: Nakłada na atakującego Krwawienie równe wartości\nNakładane Krwawienie i licznik +2\nSojusznikom Wzrost Siły Starcia 2\nUmiejętności zużywające Krwawą Ucztę: moc monety +2, obrażenia +50%
1027. [Słowo kluczowe [FestivalFever] — nazwa] 축제의 열기
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FestivalFever].name
   kontekst: identyfikator tagu w tekstach: `[FestivalFever]`
   limit: do 40 znaków
   EN: Festive Fever
   PL: Festynowy Żar
1028. [Słowo kluczowe [FestivalFever] — opis] - 최댓값 : 10\n- 턴 시작 시, 수치 3당 공격 레벨 증가 1 얻음 (최대 3)\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FestivalFever].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 3 Stack (max 3)\n- Used for special skills
   PL: - Maks. wartość: 10\n- Początek tury: co 3 punkty Wzrost Poziomu Ataku 1 (maks. 3)\n- Dla umiejętności specjalnych
1029. [Słowo kluczowe [IncompleteParade] — nazwa] 불완전한 퍼레이드
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=IncompleteParade].name
   kontekst: identyfikator tagu w tekstach: `[IncompleteParade]`
   limit: do 40 znaków
   EN: Imperfect Parade
   PL: Niepełna Parada
1030. [Słowo kluczowe [IncompleteParade] — opis] - 최댓값 : 50\n- 피주머니 사망 시, 2 얻음\n- 혈귀 사망 시, 3 얻음\n- 턴 시작 시, 누적 소모한 수치 5당 취약 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=IncompleteParade].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 50\n- Gain 2 when a Bloodbag dies\n- Gain 3 when a Bloodfiend dies\n- Turn Start: gain 1 Fragile every time this unit consumes 5 cumulative Stack
   PL: - Maks. wartość: 50\n- Po śmierci Worka Krwi zyskuje 2\n- Po śmierci Krwiopijcy zyskuje 3\n- Na początku tury za każde 5 łącznie zużytych punktów zyskuje Podatność 1
1031. [Słowo kluczowe [FamineBloodDolci_LowMorale] — nazwa] 허무의 굴레
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[FamineBloodDolci_LowMorale]`
   limit: do 40 znaków
   EN: Bridle of Nihility
   PL: Jarzmo Nicości
1032. [Słowo kluczowe [FamineBloodDolci_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 위력 증가 1, 방어 레벨 감소 3을 얻음\n- 턴 종료 시, 정신력 5 피해
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Attack Power Up and 3 Defense Level Down\n- Turn End: take 5 SP damage
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3\n- Na koniec tury 5 pkt obrażeń Poczytalności
1033. [Słowo kluczowe [FamineBloodDolci_LowMorale] — podsumowanie] 공격 위력 증가 1, 방어 레벨 감소 3 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].summary
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up & 3 Defense Level Down
   PL: Zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3
1034. [Słowo kluczowe [FamineBloodDolci_Panic] — nazwa] 허무의 굴레
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].name
   kontekst: identyfikator tagu w tekstach: `[FamineBloodDolci_Panic]`
   (powtórzenie elementu 1031 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Słowo kluczowe [FamineBloodDolci_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 위력 증가 2, 방어 레벨 감소 6을 얻음\n- 턴 종료 시, 정신력 10 회복
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: gain 2 Attack Power Up and 6 Defense Level Down\n- Turn End: heal 10 SP
   PL: - Panika\n- Początek tury: Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6\n- Koniec tury: +10 Poczytalności
1036. [Słowo kluczowe [FamineBloodDolci_Panic] — podsumowanie] 공격 위력 증가 2, 방어 레벨 감소 6 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].summary
   limit: do 120 znaków
   EN: Gain 2 Attack Power Up & 6 Defense Level Down
   PL: Zyskuje Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6
1037. [Słowo kluczowe [StarvingDolcineaOne] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingDolcineaOne].name
   kontekst: identyfikator tagu w tekstach: `[StarvingDolcineaOne]`
   (powtórzenie elementu 992 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Słowo kluczowe [StarvingDolcineaOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingDolcineaOne].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 35 Base Offense Level\n- Lose 35 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
1039. [Słowo kluczowe [StarvingDolcineaServant] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingDolcineaServant].name
   kontekst: identyfikator tagu w tekstach: `[StarvingDolcineaServant]`
   (powtórzenie elementu 992 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Słowo kluczowe [StarvingDolcineaServant] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingDolcineaServant].desc
   (powtórzenie elementu 993 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Słowo kluczowe [ThornyFall_LowMorale] — nazwa] 가시
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ThornyFall_LowMorale]`
   limit: do 40 znaków
   EN: Thorns
   PL: Ciernie
1042. [Słowo kluczowe [ThornyFall_LowMorale] — opis] 합 승리 시, 피해량 증가 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].desc
   limit: do 120 znaków
   EN: Clash Win: gain 1 Damage Up
   PL: Po wygranym starciu zyskuje Wzrost Obrażeń 1
1043. [Słowo kluczowe [ThornyFall_LowMorale] — podsumowanie] 합 승리 시, 피해량 증가 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].summary
   (powtórzenie elementu 1042 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Słowo kluczowe [ThornyFall_Panic] — nazwa] 가시
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ThornyFall_Panic]`
   (powtórzenie elementu 1041 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Słowo kluczowe [ThornyFall_Panic] — opis] 합 승리 시, 피해량 증가 1 얻음\n턴 종료 시, 다음 턴에 합 위력 증가 2 얻음.
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Win: gain 1 Damage Up\nTurn End: gain 2 Clash Power Up next turn
   PL: Po wygranym starciu zyskuje Wzrost Obrażeń 1\nNa koniec tury zyskuje na następną turę Wzrost Siły Starcia 2.
1046. [Słowo kluczowe [ThornyFall_Panic] — podsumowanie] 합 승리 시, 피해량 증가 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=ThornyFall_Panic].summary
   (powtórzenie elementu 1042 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Słowo kluczowe [HonorableDuel_Don] — nazwa] 명예로운 결투
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=HonorableDuel_Don].name
   kontekst: identyfikator tagu w tekstach: `[HonorableDuel_Don]`
   limit: do 40 znaków
   EN: Honorable Duel
   PL: Honorowy Pojedynek
1048. [Słowo kluczowe [HonorableDuel_Don] — opis] 기억 속 모험담\n능력치가 대폭 증가함
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=HonorableDuel_Don].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Reminisced Tale of Adventures\nBecome immensely powerful
   PL: Przygoda z pamięci\nStatystyki znacznie rosną
1049. [Słowo kluczowe [HonorableDuel_Knight] — nazwa] 명예로운 결투
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=HonorableDuel_Knight].name
   kontekst: identyfikator tagu w tekstach: `[HonorableDuel_Knight]`
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Słowo kluczowe [HonorableDuel_Knight] — opis] 기억 속 모험담
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=HonorableDuel_Knight].desc
   limit: do 120 znaków
   EN: Reminisced Tales of Adventure
   PL: Przygoda z pamięci
1051. [Słowo kluczowe [StarvingPriestOne] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingPriestOne].name
   kontekst: identyfikator tagu w tekstach: `[StarvingPriestOne]`
   (powtórzenie elementu 992 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Słowo kluczowe [StarvingPriestOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=StarvingPriestOne].desc
   (powtórzenie elementu 993 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1053. [Słowo kluczowe [FamineBloodPriestServant_LowMorale] — nazwa] 굶주림
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodPriestServant_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[FamineBloodPriestServant_LowMorale]`
   (powtórzenie elementu 974 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Słowo kluczowe [FamineBloodPriestServant_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 합 위력 증가 1, 방어 레벨 감소 3을 얻음\n- 턴 종료 시, 정신력 5 피해
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodPriestServant_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Clash Power Up and 3 Defense Level Down\n- Turn End: take 5 SP damage
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Siły Starcia 1 i Spadek Poziomu Obrony 3\n- Na koniec tury 5 pkt obrażeń Poczytalności
1055. [Słowo kluczowe [FamineBloodPriestServant_Panic] — nazwa] 굶주림
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodPriestServant_Panic].name
   kontekst: identyfikator tagu w tekstach: `[FamineBloodPriestServant_Panic]`
   (powtórzenie elementu 974 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Słowo kluczowe [FamineBloodPriestServant_Panic] — opis] - 패닉\n- 턴 시작 시, 합 위력 증가 2, 방어 레벨 감소 6을 얻음\n- 턴 종료 시, 정신력 10 회복
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=FamineBloodPriestServant_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: gain 2 Clash Power Up and 6 Defense Level Down\n- Turn End: heal 10 SP
   PL: - Panika\n- Początek tury: Wzrost Siły Starcia 2 i Spadek Poziomu Obrony 6\n- Koniec tury: +10 Poczytalności
1057. [Słowo kluczowe [UnstoppableFunny] — nazwa] 멈출 수 없는 환희
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=UnstoppableFunny].name
   kontekst: identyfikator tagu w tekstach: `[UnstoppableFunny]`
   limit: do 40 znaków
   EN: Unstoppable Bliss
   PL: Nieposkromiona Radość
1058. [Słowo kluczowe [UnstoppableFunny] — opis] 사망 시\n- 가장 수량이 적은 E.G.O 자원 3종 각각 1씩 증가\n- 적 하나의 출혈 횟수 3 증가 (자신을 처치한 대상을 우선으로 함)\n- 축제의 열기가 5 이상인 모든 아군이 다음 턴에 신속 1 얻음\n- 축제의 열기가 없는 모든 아군이 다음 턴에 합 위력 증가 1 얻음
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=UnstoppableFunny].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Death:\n- Gain 1 E.G.O resource for 3 least-owned E.G.O resources\n- Inflict +3 Bleed Count against an enemy (prioritizes the unit that killed this unit)\n- All allies at 5+ Festive Fever gain 1 Haste next turn\n- All allies without Festive Fever gain 1 Clash Power Up
   PL: Po śmierci:\n- 3 najsłabiej zgromadzone zasoby E.G.O: każdy +1\n- Licznik Krwawienia 1 wroga +3 (najpierw tego, kto zadał śmierć)\n- Wszyscy sojusznicy z Festynowym Żarem co najmniej 5 zyskują w następnej turze Przyspieszenie 1\n- Wszyscy sojusznicy bez Festynowego Żaru zyskują w następnej turze Wzrost Siły Starcia 1
1059. [Słowo kluczowe [UnstoppableFunny] — podsumowanie] E.G.O 자원 3종 하나씩 획득\n출혈 횟수 3 증가
   źródło: BattleKeywords-a1c7p2.json :: dataList[id=UnstoppableFunny].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 1 of each 3 E.G.O resources\nInflict +3 Bleed Count
   PL: Zyskuje po jednym z 3 zasobów E.G.O\nLicznik Krwawienia +3
