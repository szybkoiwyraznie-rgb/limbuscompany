# Tożsamości, umiejętności i pasywki — wpisy wspólne oraz wydarzeniowe — Limbus Company

Pozostałe karty, umiejętności przemian, pasywki oraz kwestie głosowe nieprzypisane bezpośrednio do pojedynczej karty w StaticData.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tożsamości i pasywki (wspólne / dodatkowe): Passives-BossRaid
- plik gry: `Passives-BossRaid.json`

1. [Tożsamości i pasywki (wspólne / dodatkowe) [501206] — opis] 동일한 대상과의 합 횟수가 10을 초과하면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Laceration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n\n[Combustion], [Vibration]은 위력이 <color=#ff6000><mark color=#ff000040><b><u>최대 50까지 누적되고 횟수는 최대 30까지</color></mark></b></u> 누적됨
   źródło: Passives-BossRaid.json :: dataList[id=501206].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Laceration], [Burst], [Sinking], [Combustion], [Vibration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Laceration], [Burst], and [Sinking]: 30\nMax Count cap for [Laceration], [Burst], and [Sinking]: 10\n\n<color=#ff6000><mark color=#ff000040><b><u>Max Potency cap for [Combustion] and [Vibration]: 50\nMax Count cap for [Combustion] and [Vibration]: 30</color></mark></b></u>
   PL: Gdy liczba starć z tym samym celem przekroczy 10, siła starcia losowo rośnie lub maleje o (liczba starć/10) (z zaokrągleniem w dół)\n\n[Laceration], [Burst], [Sinking]: moc kumuluje się do 30, a licznik do 10\n\n[Combustion], [Vibration]: <color=#ff6000><mark color=#ff000040><b><u>moc kumuluje się do 50, a licznik do 30</color></mark></b></u>
2. [Tożsamości i pasywki (wspólne / dodatkowe) [501911] — opis] 동일한 대상과의 합 횟수가 10을 초과하면,\n합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (최대 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고\n횟수는 최대 10까지 누적됨\n\n첫 번째 편성으로 입장할 때 스테이지 시작 시,\n- 자신과 전장에 있는 모든 수감자의 정신력을 30으로 변경\n(빼기 코인 인격이면, -30으로 적용)\n- 모든 속성 E.G.O 자원 +3\n\n패시브 천퇴성 효과 발동 시,\n턴이 종료되고 다음 턴에 2페이즈로 변경됨\n- 보유 효과가 페이즈 전환으로 인해 초기화되지 않음\n\n두 번째, 세 번째 편성으로 입장할 때 스테이지 시작 시,\n현재 체력 비율에 따라 아래의 패시브가 순서대로 이미 발동했던 것으로 취급함\n- 85% 초과 : <noparse>호표탄</noparse> 장전\n- 85% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡\n- 66% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성\n- 50% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성, 소지 천퇴성 뇌횡
   źródło: Passives-BossRaid.json :: dataList[id=501911].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [TabExplain]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (max 10)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for the above effects: 10\n\nTeam 1 Encounter Start:\n- This unit and all Sinners on the field: Change SP to 30 (for Minus Coin Identities, -30)\n- Gain +3 E.G.O Resource for all Affinities\n\nUpon activating the Passive effects of "Tiantui Star",\nEnd the turn and enter Phase 2 next turn\n- Entering the new phase does not reset effects on this unit\n\nTeam 2 & 3 Encounter Start:\nBased on this unit's current HP percentage, the Passive effects below are considered to have activated in the order listed\n- More than 85% HP: Tigermark Round[TabExplain] Reload[TabExplain]\n- 85% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng\n- 66% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star\n- 50% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star; Lei Heng, The Pinky's Tiantui Star
   PL: Gdy liczba starć z tym samym celem przekroczy 10,\nsiła starcia losowo rośnie lub maleje o (liczba starć/10) (maks. 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]: moc kumuluje się do 30,\na licznik do 10\n\nPrzy wejściu jako pierwsza pozycja składu, na początku etapu\n- Poczytalność tej jednostki i wszystkich Grzeszników na polu walki zmienia się na 30\n(u Tożsamości z monetami ujemnymi na -30)\n- Zasoby E.G.O wszystkich typów +3\n\nGdy aktywuje się efekt pasywki Gwiazda Odwrotu Niebios,\ntura się kończy, a w następnej rozpoczyna się 2. faza\n- Posiadane efekty nie resetują się przy zmianie fazy\n\nPrzy wejściu jako druga lub trzecia pozycja składu, na początku etapu\nzależnie od obecnego odsetka HP poniższe pasywki uznaje się za już kolejno aktywowane\n- powyżej 85%: <noparse>Ładowanie tygrysiego pocisku</noparse>\n- 85% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng\n- 66% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng, Gwiazda Odwrotu Niebios\n- 50% lub mniej: <noparse>Ładowanie tygrysiego pocisku</noparse>, Lei Heng, Gwiazda Odwrotu Niebios, Lei Heng, Gwiazda Odwrotu Niebios Małego Palca

## Tożsamości i pasywki (wspólne / dodatkowe): Personality_Get_Condition
- plik gry: `Personality_Get_Condition.json`

3. [Tożsamości i pasywki (wspólne / dodatkowe) [10516_getCondition_normal] — tekst] 흑수 - 사 필두 뫼르소 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=10516_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Heishou Pack - Si Branch Adept Meursault
   PL: Pozyskaj: Meursault (Wataha Heishou - Przodownik Gałęzi Si)
4. [Tożsamości i pasywki (wspólne / dodatkowe) [10516_getCondition_gacksung] — tekst] 흑수 - 사 필두 뫼르소 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=10516_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Heishou Pack - Si Branch Adept Meursault to Tier 3
   PL: Synchronizacja 3. stopnia: Meursault (Wataha Heishou - Przodownik Gałęzi Si)
5. [Tożsamości i pasywki (wspólne / dodatkowe) [11018_getCondition_normal] — tekst] 취수야객 싱클레어 획득 시
   źródło: Personality_Get_Condition.json :: dataList[id=11018_getCondition_normal].content
   limit: do 120 znaków
   EN: Acquire Night Drifter of the Drunken Palm Sinclair
   PL: Pozyskaj: Sinclair (Nocny Wędrowiec Pijanej Dłoni)
6. [Tożsamości i pasywki (wspólne / dodatkowe) [11018_getCondition_gacksung] — tekst] 취수야객 싱클레어 동기화 3단계 달성
   źródło: Personality_Get_Condition.json :: dataList[id=11018_getCondition_gacksung].content
   limit: do 120 znaków
   EN: Uptie Night Drifter of the Drunken Palm Sinclair to Tier 3
   PL: Synchronizacja 3. stopnia: Sinclair (Nocny Wędrowiec Pijanej Dłoni)
