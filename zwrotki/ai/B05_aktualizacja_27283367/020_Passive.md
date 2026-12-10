# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `Passive` · elementów: 6

1. [AI · name] 읍루[泣淚]
   źródło: Passive_Ego.json :: dataList[id=2060811].name ; dataList[id=2100811].name ; dataList[id=2081111].name
   limit: do 40 znaków
   EN: Crying Tears [泣淚]
   PL: Płacz łzami [泣淚]


2. [AI · desc] [AlwaysUseEGOPassive2081131]\n기본 스킬 사용시, [Breath] 위력 2, [Breath] 횟수 2 얻음\n자신이 대기 해제 또는 복귀할 때 정신력 15 회복, [Breath] 위력 4, [Breath] 횟수 2 얻음\n자신이 전투에 처음 등장할 때, 정신력이 가장 낮은 <H사> 소속 아군 인격 3명의 정신력 15 회복\n\n[WhenUseEGOPassive]\n자신이 [PersonalityBreath]이면, 턴 시작시 자신의 [Breath] 횟수 1 증가\n자신을 제외한 아군이 대기 해제 또는 복귀할 때 대상에게 [Breath] 위력 4, [Breath] 횟수 2 부여\n- 대상이 <H사> 소속이면 [ParryingResultUp] 2 부여\n\n[Burst]을 보유한 대상에게 기본 스킬 적중시, [Breath] 횟수 1 얻음 (스킬당 1회)
   źródło: Passive_Ego.json :: dataList[id=2081111].desc
   limit: do 840 znaków
   EN: [AlwaysUseEGOPassive2081131]\nOn Base Skill Use, gain 2 [Breath] Potency and +2 [Breath] Count\nWhen this unit Substitutes in or Returns, heal 15 SP and gain 4 [Breath] Potency and +2 [Breath] Count\nWhen this unit enters the Encounter for the first time, 3 allied <H Corp.> Identities that have the lowest SP heal 15 SP\n\n[WhenUseEGOPassive]\nIf this unit is a [PersonalityBreath], gain +1 [Breath] Count at Turn Start\nWhen other allies Substitute in or Return, apply 4 [Breath] Potency and +2 [Breath] Count\n- If the said allies are <H Corp.> units, apply 2 [ParryingResultUp]\n\nOn Base Skill Hit against targets that have [Burst], gain +1 [Breath] Count (once per Skill)
   PL: [AlwaysUseEGOPassive2081131]\nPrzy użyciu Podstawowej Umiejętności zyskuje 2 Siły [Breath], a Licznik [Breath] rośnie o 2\nGdy ta jednostka wejdzie przez Wejście Rezerwy lub Powrót, odzyskuje 15 Poczytalności, zyskuje 4 Siły [Breath], a Licznik [Breath] rośnie o 2\nGdy ta jednostka po raz pierwszy pojawi się w walce, 3 sojusznicze Tożsamości z <H Corp.> o najniższej Poczytalności odzyskują 15 Poczytalności\n\n[WhenUseEGOPassive]\nJeżeli ta jednostka jest [PersonalityBreath], na początku tury Licznik [Breath] rośnie o 1\nGdy inny sojusznik wejdzie przez Wejście Rezerwy lub Powrót, nakłada na niego 4 Siły [Breath] i zwiększa jego Licznik [Breath] o 2\n- Jeżeli cel należy do <H Corp.>, nakłada 2 [ParryingResultUp]\n\nPrzy trafieniu Podstawową Umiejętnością celu z [Burst] Licznik [Breath] rośnie o 1 (raz na Umiejętność)


3. [AI · summary] [Breath] 얻음
   źródło: Passive_Ego.json :: dataList[id=2081111].summary
   limit: do 120 znaków
   EN: Gain [Breath]
   PL: Zyskuje [Breath]


4. [AI · desc] '오혈읍루' E.G.O를 장착한 인원이 일정 수 이상이면 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n(2) <통치하는 자>, <보필하는 자> 인격 기본 스킬 합 위력 +1\n<통치하는 자> 또는 <보필하는 자> 인격이 전투에서 체력이 흐트러짐 구간 이하가 되면, 흐트러지지 않고 [YesdragonEnhance] 1 을 얻은 후 자신의 현재 체력보다 높은 흐트러짐 구간 제거  (전투당 1회, 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=50009].desc
   limit: do 690 znaków
   EN: Activate the following effects based on the number of units who have "<noparse>Tears</noparse> of the Tarnished Blood" E.G.O equipped (includes Identities not on the field)\n\n(2) The following applies only to Identities who have either <Those Who Govern> or <Those Who Attend> Trait Keywords:\n- Base Skills gain Clash Power +1\n- When the relevant Identity's HP drops to or below its Stagger Threshold, instead of becoming Staggered, it gains 1 [YesdragonEnhance] and removes the Stagger Threshold above its current HP (once per Encounter; excluding forced Staggers)
   PL: Gdy E.G.O „Łzy Skażonej Krwi” ma wyposażone określona liczba jednostek, aktywują się poniższe efekty (liczą się też Tożsamości spoza pola walki)\n\n(2) Tożsamości <Ci, Którzy Władają> i <Ci, Którzy Służą>: Moc Starcia Podstawowych Umiejętności +1\nGdy HP Tożsamości <Ci, Którzy Władają> lub <Ci, Którzy Służą> spadnie w walce do Progu Przełamania lub niżej, nie ulega Przełamaniu, zyskuje 1 [YesdragonEnhance] i usuwa Próg Przełamania wyższy niż obecne HP (raz na walkę; nie dotyczy wymuszonego Przełamania)


5. [AI · name] 용루성도[龍淚成濤]
   źródło: Passive_Ego.json :: dataList[id=50009].name ; dataList[id=50010].name
   limit: do 50 znaków
   EN: Tides Born of Dragon's Tears [龍淚成濤]
   PL: Fale zrodzone ze smoczych łez


6. [AI · desc] (3) <통치하는 자>, <보필하는 자> 인격 기본 스킬 최종 위력 +1\n\n시너지 (2) 효과의 흐트러짐 해제 효과의 전투당 횟수 제한 +1\n\n모든 <통치하는 자> 또는 <보필하는 자> 인격이 (시너지 (2)의 효과로 흐트러짐을 방지한 횟수 + 전투에서 흐트러진 횟수) 총합 3회마다 모든 <통치하는 자>, <보필하는 자> 인격이 [YesdragonEnhance] 1 얻음 (강제 흐트러짐 제외. 대기 인원 포함)\n\n자신이 <동부> 인격이면, 자신이 사용하는 '오혈읍루' E.G.O 스킬의 공격 시작 전 [YesdragonEnhanceHead] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=50010].desc
   limit: do 740 znaków
   EN: (3) <Those Who Govern> and <Those Who Attend> Identities' Base Skills gain Final Power +1\n\nSynergy (2)'s Per-Encounter Stagger recovery Cap +1\n\nThe following applies to and counts only Identities who have <Those Who Govern> or <Those Who Attend> Trait Keywords:\nFor every 3 total sum of (Staggers prevented via Synergy (2) + Staggers suffered), gain 1 [YesdragonEnhance] (excluding forced Staggers; including Backup Identities)\n\nIf this Identity has the <East> Trait Keyword, Before Attack of the "<noparse>Tears</noparse> of the Tarnished Blood" E.G.O Skill this unit uses, gain 1 [YesdragonEnhanceHead]
   PL: (3) Tożsamości <Ci, Którzy Władają> i <Ci, Którzy Służą>: Moc Końcowa Podstawowych Umiejętności +1\n\nLimit wyjść z Przełamania na walkę z efektu Synergii (2) +1\n\nZa każde łącznie 3 (Przełamania zapobieżone efektem Synergii (2) + Przełamania w walce) wszystkich Tożsamości <Ci, Którzy Władają> lub <Ci, Którzy Służą> wszystkie Tożsamości <Ci, Którzy Władają> i <Ci, Którzy Służą> zyskują 1 [YesdragonEnhance] (nie dotyczy wymuszonego Przełamania; liczy się też rezerwa)\n\nJeżeli ta Tożsamość ma cechę <Wschód>, przed rozpoczęciem ataku własną Umiejętnością E.G.O „Łzy Skażonej Krwi” zyskuje 1 [YesdragonEnhanceHead]
