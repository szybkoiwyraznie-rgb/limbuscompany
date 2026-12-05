# Zwrotka AI K02 — etykiety odporności wg gry (Fatal → Zabójcza)

Korekta (E-089): angielskie etykiety odporności w tekstach AI zastąpione etykietami z gry (`ResistText`: Fatal → Zabójcza, Weak → Słaba; `paczki_ai/SLOWNIK_TERMINOW.md`). Pozostała treść bez zmian. Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `Passives` · elementów: 3

1. [AI · desc] 턴 시작 시 아군 약지 야수파 스튜던트에게\n각 대상이 생존한 턴 수(현재 턴 포함)만큼\n[AttackUp], [DefenseUp]를 무작위로 섞어 부여 (최대 5)\n\n흐트러진 아군 스튜던트가 있으면, <color=#ff6000><mark=#ff000040><b><u>턴 종료 시 대상의 흐트러짐을 해제</u></b></mark></color>\n- 이 효과로 흐트러짐이 해제된 스튜던트는 다음 턴에 한하여 모든 공격 내성과 속성 내성이 취약으로 변경됨\n\n패닉 상태인 스튜던트가 있으면, 턴 종료 시 대상의 정신력을 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=142202].desc ; dataList[id=500603].desc
   EN: Turn Start: Randomly apply [AttackUp] and [DefenseUp] to allied Fauvist Students of the Ring equal to the number of turns (including the current turn) each unit has survived, respectively (max 5)\n\nTurn End: If an allied Student is Staggered, <color=#ff6000><mark=#ff000040><b><u>recover them from Stagger</u></b></mark></color>\n- All Attack Type and Affinity Resistance for the Students who recovered from Stagger due to this effect becomes "Fatal" for the next turn\n\nTurn End: If a Student is in Panic, heal their SP up to 45
   PL: na początku tury nakłada sojusznikom Fauvist Student of the Ring losowo [AttackUp] i [DefenseUp] w liczbie równej liczbie tur (włącznie z bieżącą), które każdy z nich przeżył (maks. 5)\n\nna koniec tury, jeżeli sojusznik Student jest Oszołamiony, <color=#ff6000><mark=#ff000040><b><u>przywraca go z Oszołamienia</u></b></mark></color>\n- wszystkie odporności na Typy Ataku i Atrybuty Studentów, którzy doszli do siebie z Oszołamienia tym efektem, zmieniają się w następnej turze na „Zabójcza"\n\nna koniec tury, jeżeli Student jest w Panice, przywraca jego Poczytalność do 45

2. [AI · desc] [HelplessTear]이 있는 검이 체력이 0이 되면, 절망의 기사에게 꽂히고, 다음 턴에 임의의 검 1개에게 자신의 물리 내성 중 취약인 내성을 똑같이 취약으로 바꿈
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122405].desc
   EN: If a sword with [HelplessTear] reaches 0 HP, it stabs the Knight of Despair[TabExplain]; then, transfers its Fatal Resistance value to 1 other random Sword next turn
   PL: jeżeli miecz z [HelplessTear] osiągnie 0 HP, wbija się w Rycerza Rozpaczy[TabExplain], po czym w następnej turze przenosi swoją odporność „Zabójcza" na 1 inny losowy Miecz

3. [AI · desc] 대상의 약점,  취약 속성(내성 1 초과)으로 공격 적중 시, 다음 턴에 [Binding] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136602].desc
   EN: On Attack Hit against a target with a damage type the target is "Weak" or "Fatal" (Resistance > 1) to, inflict 1 [Binding] next turn (once per Skill)
   PL: przy trafieniu atakiem w Typ obrażeń, wobec którego cel jest „Słaba" lub „Zabójcza" (Odporność > 1), nakłada 1 [Binding] w następnej turze (1 raz na Umiejętność)
