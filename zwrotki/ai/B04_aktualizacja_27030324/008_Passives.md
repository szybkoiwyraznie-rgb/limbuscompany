# Zwrotka AI B04 — Aktualizacja 27030324: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `Passives` · elementów: 20

1. [AI · desc] 턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955301].desc
   limit: do 260 znaków
   EN: Turn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: na początku tury nakłada 1 [ObservedPerson] na cele bez [ObservedPerson]\n\nza każde 10 [ObservedPerson] na celu Umiejętności tej jednostki nakładają o 1 więcej Siły [Vibration] i Licznika [Vibration] (maks. 3)

2. [AI · desc] 전투 중 누적으로 자신의 [ChargeRouge] 횟수를 20 소모할 때마다 [ChargeRouge] 위력 1 얻음\n\n자신의 [ChargeRouge] 위력이 3/5 이상이면, 모든 스킬의 코인 위력 +1/+2
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].desc
   limit: do 230 znaków
   EN: Gain 1 [ChargeRouge] Potency for every 20 cumulative [ChargeRouge] Count this unit consumes in this Encounter\n\nAt 3+/5+ [ChargeRouge] Potency, all Skills gain Coin Power +1/+2
   PL: zyskuje 1 Siły [ChargeRouge] za każde 20 łącznie zużytych Liczników [ChargeRouge] tej jednostki w tej walce\n\nprzy 3+/5+ Siły [ChargeRouge] wszystkie Umiejętności zyskują Moc Monety +1/+2

3. [AI · name] 더욱 비울수록, 더욱 채워질 것이랍니다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].name
   limit: do 70 znaków
   EN: The more you empty, the more shall you beget.
   PL: Im więcej opróżnisz, tym więcej się wypełni.

4. [AI · summary] 맥동 위력에 따라 코인 위력 증가
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].summary
   limit: do 120 znaków
   EN: Gain Coin Power based on Pulsation Potency
   PL: Zyskuje Moc Monety zależnie od Siły Pulsacji

5. [AI · desc] 2페이즈에서 특정 턴마다 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성하고 정신력 15 회복\n- 생성된 소맷자락[TabExplain] 부위는 [RougeManagerTentacle] 얻음\n- 소맷자락[TabExplain] 부위가 있으면, 흐트러짐 상태가 되지 않음\n- 소맷자락[TabExplain] 부위가 파괴될 때마다 가장 적은 무작위 E.G.O 자원 +2, 부위를 파괴한 대상의 정신력 10 회복\n\n소맷자락[TabExplain] 부위를 생성한 턴 종료 시 <color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위가 하나라도 남아 있으면</u></b></mark></color>, 다음 턴에 ‘디렉팅’ 사용\n- 남은 소맷자락[TabExplain] 부위는 ‘디렉팅’을 사용한 턴 종료 시 모두 사라짐\n\n<color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위를 모두 파괴했거나 ‘디렉팅’이 합에서 패배</u></b></mark></color>하면, 다음 턴에 공격 슬롯이 줄어듦\n- 소맷자락[TabExplain] 부위를 모두 파괴한 경우, 다음 턴 동안 [Vulnerable] 3, [Binding] 2 얻음
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].desc
   limit: do 950 znaków
   EN: On certain turns during Phase 2, spawn 6 Le Rouge Signature Sleeve Hem Parts and heal 15 SP\n- The spawned Sleeve Hem Parts gain [RougeManagerTentacle]\n- This unit cannot be Staggered while any Sleeve Hem Part remains\n- Every time a Sleeve Hem Part is destroyed, gain 2 random least-owned E.G.O resources; the unit that destroyed the Part heals 10 SP\n\n<color=#ff6000><mark=#ff000040><b><u>If at least 1 Sleeve Hem Part remains</u></b></mark></color> at the end of the turn it was spawned, use "Directing" next turn\n- All remaining Sleeve Hem Parts disappear at the end of the turn this unit uses "Directing"\n\n<color=#ff6000><mark=#ff000040><b><u>If all Sleeve Hem Parts are destroyed or "Directing" loses a Clash</u></b></mark></color>, this unit's Slots are reduced next turn\n- If all Sleeve Hem Parts are destroyed, this unit gains 3 [Vulnerable] and 2 [Binding] next turn
   PL: w 2. fazie w określonych turach tworzy 6 Części Firmowego Rąbka Rękawa Le Rouge[TabExplain] i przywraca 15 SP\n- utworzone Części Rąbka Rękawa[TabExplain] zyskują [RougeManagerTentacle]\n- dopóki istnieje Część Rąbka Rękawa[TabExplain], ta jednostka nie przechodzi w Przełamanie\n- za każdą zniszczoną Część Rąbka Rękawa[TabExplain] zyskuje 2 losowe zasoby E.G.O, których ma najmniej; niszczący ją przywraca 10 SP\n\nna koniec tury, w której utworzono Części Rąbka Rękawa[TabExplain], <color=#ff6000><mark=#ff000040><b><u>jeżeli pozostaje choć jedna Część Rąbka Rękawa[TabExplain]</u></b></mark></color>, w następnej turze używa „Directing”\n- pozostałe Części Rąbka Rękawa[TabExplain] znikają na koniec tury, w której użyto „Directing”\n\n<color=#ff6000><mark=#ff000040><b><u>jeżeli wszystkie Części Rąbka Rękawa[TabExplain] zostaną zniszczone albo „Directing” przegra Starcie</u></b></mark></color>, w następnej turze ta jednostka ma mniej slotów ataku\n- jeżeli zniszczono wszystkie Części Rąbka Rękawa[TabExplain], w następnej turze zyskuje 3 [Vulnerable] i 2 [Binding]

6. [AI · flavor] 브랜드는 생명과 같죠… 계속 돌봐주고 보살펴줘야 한답니다. 특히 이번처럼 새로운 방향성이 태어나려 할 때는요.
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].flavor
   limit: do 230 znaków
   EN: I like to think of a brand as a living thing. It needs a nurturing hand, someone to care for it—all the more so <b>now</b>, with a new direction about to draw its very first breath.
   PL: Marka jest jak żywa istota… trzeba ją nieustannie pielęgnować i otaczać troską. Zwłaszcza teraz, gdy ma się narodzić nowy kierunek.

7. [AI · name] 요람을 떠받치는 손
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].name
   limit: do 50 znaków
   EN: The Hand That Bears the Cradle
   PL: Dłoń, Która Podtrzymuje Kołyskę

8. [AI · summary] 르루주 시그니처 소맷자락[TabExplain] 부위가 남으면 다음 턴에 ‘디렉팅’ 사용\n소맷자락[TabExplain] 부위를 모두 파괴하면 다음 턴에 공격 슬롯 감소
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].summary
   limit: do 160 znaków
   EN: Use "Directing" next turn if any Sleeve Hem Part remains\nSlots are reduced next turn if all Sleeve Hem Parts are destroyed
   PL: zostaje Część Firmowego Rąbka Rękawa Le Rouge[TabExplain] → „Directing” w następnej turze\nwszystkie Części Rąbka Rękawa[TabExplain] zniszczone → mniej slotów

9. [AI · desc] 1페이즈 동안, 턴 시작 시 <color=#ff6000><mark=#ff000040><b><u>르루주 고위 스태프가 모두 사망한 상태</u></b></mark></color>이면, 이번 턴 동안 공격 슬롯이 줄어들고 턴 종료 시 르루주 고위 스태프 3명을 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)\n\n이번 전투에서 처음으로 체력이 70% 미만이 되었을 때 턴이 즉시 종료되고, 2페이즈로 전환\n- 전장의 르루주 고위 스태프가 모두 퇴장함\n\n2페이즈에서 처음으로 체력이 35% 미만이 되었을 때 턴이 즉시 종료되고, 다음 턴에 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성\n- 소맷자락[TabExplain] 부위를 생성한 턴에는 발동하지 않음
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].desc
   limit: do 830 znaków
   EN: Turn Start: During Phase 1, <color=#ff6000><mark=#ff000040><b><u>if all Le Rouge Senior Staff have been defeated</u></b></mark></color>, this unit's Slots are reduced for the turn, and this unit summons 3 Le Rouge Senior Staff at Turn End (newly-summoned units enter the field with 30 SP)\n\nIf this unit's HP drops below 70% for the first time in this Encounter, immediately end the turn and enter Phase 2\n- All Le Rouge Senior Staff on the field leave the battlefield\n\nIf this unit's HP drops below 35% for the first time in Phase 2, immediately end the turn and spawn 6 Le Rouge Signature Sleeve Hem Parts next turn\n- This effect does not activate on the turn when Le Rouge Signature Sleeve Hem Parts have been spawned
   PL: w 1. fazie, na początku tury, <color=#ff6000><mark=#ff000040><b><u>jeżeli cały Starszy personel Le Rouge nie żyje</u></b></mark></color>, w tej turze ta jednostka ma mniej slotów ataku, a na koniec tury przywołuje 3 członków Starszego personelu Le Rouge (nowo przybyłe jednostki wchodzą na pole z 30 SP)\n\ngdy HP tej jednostki po raz pierwszy w tej walce spadnie poniżej 70%, tura natychmiast się kończy i jednostka przechodzi do 2. fazy\n- cały Starszy personel Le Rouge opuszcza pole walki\n\ngdy HP tej jednostki po raz pierwszy w 2. fazie spadnie poniżej 35%, tura natychmiast się kończy, a w następnej turze tworzy 6 Części Firmowego Rąbka Rękawa Le Rouge[TabExplain]\n- nie uruchamia się w turze, w której utworzono Części Rąbka Rękawa[TabExplain]

10. [AI · flavor] 이번 시즌은 끝났습니다. 이제부터 러프아웃 시즌입니다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].flavor
   limit: do 120 znaków
   EN: This season has taken its final bow. Our new season begins now with Rough-out fashion theme.
   PL: Ten sezon dobiegł końca. Od teraz trwa sezon Rough-out.

11. [AI · name] 시즌 교체 공지
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].name
   limit: do 40 znaków
   EN: Seasonal Change Notice
   PL: Ogłoszenie o zmianie sezonu

12. [AI · summary] 르루주 고위 스태프가 모두 사망하면 공격 슬롯 감소\n체력 70% 미만 시 2페이즈로 전환
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].summary
   limit: do 130 znaków
   EN: Slots are reduced if all Le Rouge Senior Staff are defeated\nEnter Phase 2 when HP drops below 70%
   PL: gdy cały Starszy personel Le Rouge zginie: mniej slotów ataku\nponiżej 70% HP: przejście do 2. fazy

13. [AI · desc] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n르루주 시그니처 소맷자락[TabExplain] 부위가 공격 스킬 사용 시 정신력 5 회복
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].desc
   limit: do 260 znaków
   EN: Apply the [PanicChangeLock] effect\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nWhen the Le Rouge Signature Sleeve Hem Part uses an Attack Skill, heal 5 SP
   PL: stosuje efekt [PanicChangeLock]\nPoczytalność nie spada poniżej -15\nprzy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Posępności\n\ngdy Część Firmowego Rąbka Rękawa Le Rouge[TabExplain] użyje Umiejętności ataku, przywraca 5 SP

14. [AI · flavor] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].flavor
   limit: do 420 znaków
   EN: "A series of representations, crafted in groupings of schema. There's a great deal you can experience through this training, so... bon courage, Manager. You in particular, well... I must say this suits you especially well."\n\n"If Sisyphe Tower were still standing, I wonder what form your iteration of the system would've taken?"
   PL: „Ciąg reprezentacji, zbudowany w grupowaniu schematów. Przez ten trening można doświadczyć bardzo wiele, więc... powodzenia, Kierowniku. Zwłaszcza Tobie, cóż... powiem, że pasuje to do Ciebie szczególnie dobrze.”\n\n„Gdyby Wieża Syzyfa wciąż stała, zastanawiam się, jaką formę przyjęłaby Twoja wersja systemu?”

15. [AI · name] 도상구축
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].name
   limit: do 40 znaków
   EN: Schemacraft
   PL: Konstrukcja Schematów

16. [AI · desc] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n이번 전투에서 흑운회 제3조장 미네에게 다음 효과 적용\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬과 합 진행 시, 합 위력 -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬로 받는 피해량 +(150/코인 수)%</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].desc
   limit: do 440 znaków
   EN: Apply the [PanicChangeLock] effect\n\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nIn this Encounter, apply the following effects on Mine, Patriarch of the Kurokumo Clan's Third Family:\n- <color=#ff6000><mark=#ff000040><b><u>In a Clash against Slash E.G.O Skills, Clash Power -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Take +(150 / # of Coins)% damage from Slash E.G.O Skills</u></b></mark></color>
   PL: stosuje efekt [PanicChangeLock]\nPoczytalność nie spada poniżej -15\nprzy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Posępności\n\nw tej walce stosuje następujące efekty na Mine, Patriarchę Trzeciej Rodziny Klanu Kurokumo:\n- <color=#ff6000><mark=#ff000040><b><u>w Starciu przeciwko Umiejętnościom E.G.O atrybutu Cięcia, Moc Starcia -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +(150 / liczba monet)% obrażeń od Umiejętności E.G.O atrybutu Cięcia</u></b></mark></color>

17. [AI · desc] 자신보다 속도가 느린 대상을 우선으로 지정\n스킬 사용 시 대상보다 속도가 빠르면, 대상과 자신의 속도 차이만큼 공격 레벨 증가\n턴 시작 시 자신의 [ChargeRouge] 위력이 2 이상, [ChargeRouge] 횟수가 10 이상이면, 강력한 스킬을 사용
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].desc
   limit: do 320 znaków
   EN: Prioritize targets with slower Speed than self\n\nOn Skill Use, if this unit's Speed is faster than the target's, gain Offense Level equal to the Speed difference\n\nTurn Start: At 2+ [ChargeRouge] Potency and 10+ [ChargeRouge] Count, use a powerful Skill
   PL: priorytet: cele o Szybkości niższej niż własna\nprzy użyciu Umiejętności, jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, zyskuje Poziom Ataku równy różnicy Szybkości\nPoczątek tury: przy 2+ Siły [ChargeRouge] i 10+ Licznika [ChargeRouge] używa potężnej Umiejętności

18. [AI · flavor] 맥동하는 포식자는 느린 목을 노리고, 그 차이만큼 치명적인 피해를 가한다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].flavor
   limit: do 180 znaków
   EN: Pulsating predators pursue the slow prey, seeking to sink their fangs into the neck. Their fatality is determined by the speed differential.
   PL: Pulsujący drapieżcy polują na powolne karki, a ich śmiertelność zależy od różnicy prędkości.

19. [AI · name] 느린 목을 노리는 낫
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].name
   limit: do 40 znaków
   EN: The Sickle Seeks the Slow
   PL: Sierp szuka powolnych szyj

20. [AI · desc] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 -15 미만으로 내려가지 않음\n- 정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   limit: do 550 znaków
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below -15\n- At -15 SP, take Gloom damage from [Sinking] instead of losing SP\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies
   PL: w tej walce stosuje następujące efekty na Ricarda:\n- Maks. HP +25%, usunięcie jednego Progu Przełamania (25%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Uderzenia (od Umiejętności E.G.O zamiast tego +100%)</u></b></mark></color>\n- Poczytalność nie spada poniżej -15\n- przy -15 Poczytalności zamiast tracić Poczytalność od [Sinking] otrzymuje obrażenia Posępności\n- Minimalna i Maksymalna Szybkość Ricarda +1 za każdym razem, gdy ginie sojusznik z frakcji Środkowego Palca (każda maks. 3)\n- po użyciu „Wszyscy na zbiórkę” przywołuje 2 dodatkowych sojuszników
