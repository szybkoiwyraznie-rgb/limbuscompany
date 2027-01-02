# Komentatorzy bitwy (Battle Announcers) — nazwy i kwestie głosowe (część a) — Limbus Company

Typy komunikatów oraz pełne zestawy wypowiedzi poszczególnych komentatorów bitwy.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## System komentatorów: AnnouncerTicketUIPopup
- plik gry: `AnnouncerTicketUIPopup.json`

1. [System komentatorów [select_announcer_popup_title] — tekst] 아나운서 선택
   źródło: AnnouncerTicketUIPopup.json :: dataList[id=select_announcer_popup_title].content
   limit: do 120 znaków
   EN: Select Announcer
   PL: Wybór komentatora
2. [System komentatorów [select_announcer_popup_confirm_desc] — tekst] <color=#f8c200>{0}</color> 아나운서를 선택하시겠습니까?
   źródło: AnnouncerTicketUIPopup.json :: dataList[id=select_announcer_popup_confirm_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}
   EN: Select <color=#f8c200>{0}</color> Announcer?
   PL: Wybrać komentatora <color=#f8c200>{0}</color>?
3. [System komentatorów [select_announcer_popup_exchange_confirm_desc] — tekst] 보유 중인 아나운서 선택 시 {0}로 교환됩니다.
   źródło: AnnouncerTicketUIPopup.json :: dataList[id=select_announcer_popup_exchange_confirm_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Selecting an Announcer you already own will yield {0}.
   PL: Wybranie posiadanego już komentatora zostanie wymienione na: {0}.

## System komentatorów: AnnouncerVoiceType
- plik gry: `AnnouncerVoiceType.json`

4. [System komentatorów [Danger] — tekst] 긴박한 상황
   źródło: AnnouncerVoiceType.json :: dataList[id=Danger].content
   limit: do 120 znaków
   EN: Danger
   PL: Sytuacja krytyczna
5. [System komentatorów [SpecialSkill] — tekst] 강력한 스킬 경고
   źródło: AnnouncerVoiceType.json :: dataList[id=SpecialSkill].content
   limit: do 120 znaków
   EN: Powerful Enemy Skill Warning
   PL: Ostrzeżenie o silnej umiejętności
6. [System komentatorów [SpecialGimmick] — tekst] 특수 기믹 알림
   źródło: AnnouncerVoiceType.json :: dataList[id=SpecialGimmick].content
   limit: do 120 znaków
   EN: Enemy Gimmick Warning
   PL: Informacja o specjalnej mechanice
7. [System komentatorów [AllyDebuff] — tekst] 아군에게 특수한 디버프
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyDebuff].content
   limit: do 120 znaków
   EN: Debuffed Allies
   PL: Specjalne osłabienie sojuszników
8. [System komentatorów [AllyBuff] — tekst] 아군에게 특수한 버프
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyBuff].content
   limit: do 120 znaków
   EN: Buffed Allies
   PL: Specjalne wzmocnienie sojuszników
9. [System komentatorów [SpecialCheer] — tekst] 상황별 응원
   źródło: AnnouncerVoiceType.json :: dataList[id=SpecialCheer].content
   limit: do 120 znaków
   EN: Situational Rally
   PL: Doping w zależności od sytuacji
10. [System komentatorów [EnemyAdv] — tekst] 적 우세
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyAdv].content
   limit: do 120 znaków
   EN: Enemy Advantage
   PL: Przewaga wroga
11. [System komentatorów [AllyDead] — tekst] 아군 사망 시
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyDead].content
   limit: do 120 znaków
   EN: Ally Death
   PL: Śmierć sojusznika
12. [System komentatorów [AllyBigDamage_Round] — tekst] 큰 피해 입은 후 다음 턴 시작
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyBigDamage_Round].content
   limit: do 120 znaków
   EN: Starting Turn after taking Devastating Damage
   PL: Nowa tura po ciężkich obrażeniach
13. [System komentatorów [AllyAdvEx] — tekst] 아군 역전
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyAdvEx].content
   limit: do 120 znaków
   EN: Ally Turnabout
   PL: Odwrócenie losów na korzyść sojuszników
14. [System komentatorów [AllyAdv] — tekst] 아군 우세
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyAdv].content
   limit: do 120 znaków
   EN: Ally Advantage
   PL: Przewaga sojuszników
15. [System komentatorów [AllyBreak] — tekst] 아군 흐트러짐
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyBreak].content
   limit: do 120 znaków
   EN: Ally Staggered
   PL: Przełamanie sojusznika
16. [System komentatorów [KillEnemy] — tekst] 적 처치 시
   źródło: AnnouncerVoiceType.json :: dataList[id=KillEnemy].content
   limit: do 120 znaków
   EN: Enemy Kill
   PL: Zabicie wroga
17. [System komentatorów [EnemyDestroy_RoundStart] — tekst] 적 부위 파괴 후 다음 턴 시작
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyDestroy_RoundStart].content
   limit: do 120 znaków
   EN: Starting Turn after Breaking Enemy Part
   PL: Nowa tura po zniszczeniu części wroga
18. [System komentatorów [EnemyBigDamage_Round] — tekst] 큰 피해 입힌 후 다음 턴 시작
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyBigDamage_Round].content
   limit: do 120 znaków
   EN: Starting Turn after dealing Devastating Damage
   PL: Nowa tura po zadaniu ciężkich obrażeń
19. [System komentatorów [EnemyBreak] — tekst] 적 흐트러짐
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyBreak].content
   limit: do 120 znaków
   EN: Enemy Staggered
   PL: Przełamanie wroga
20. [System komentatorów [Cheer] — tekst] 응원
   źródło: AnnouncerVoiceType.json :: dataList[id=Cheer].content
   limit: do 120 znaków
   EN: Rally
   PL: Doping
21. [System komentatorów [AllyBigDamage] — tekst] 큰 피해 입을 시
   źródło: AnnouncerVoiceType.json :: dataList[id=AllyBigDamage].content
   limit: do 120 znaków
   EN: Taking Devastating Damage
   PL: Przy otrzymaniu ciężkich obrażeń
22. [System komentatorów [EnemyBigDamage] — tekst] 큰 피해 입힐 시
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyBigDamage].content
   limit: do 120 znaków
   EN: Dealing Devastating Damage
   PL: Przy zadaniu ciężkich obrażeń
23. [System komentatorów [EnemyDestroy_Battle] — tekst] 적 부위 파괴
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyDestroy_Battle].content
   limit: do 120 znaków
   EN: Breaking Enemy Part
   PL: Zniszczenie części wroga
24. [System komentatorów [MultiKillEnemy] — tekst] 아군이 적 다수 처치 시
   źródło: AnnouncerVoiceType.json :: dataList[id=MultiKillEnemy].content
   limit: do 120 znaków
   EN: Ally Multikill
   PL: Sojusznik zabija wielu wrogów
25. [System komentatorów [Equip] — tekst] 배틀 아나운서 장착
   źródło: AnnouncerVoiceType.json :: dataList[id=Equip].content
   limit: do 120 znaków
   EN: Equipping Announcer
   PL: Ustawienie komentatora bitwy
26. [System komentatorów [PhysicalAdv] — tekst] 적합한 물리 피해
   źródło: AnnouncerVoiceType.json :: dataList[id=PhysicalAdv].content
   limit: do 120 znaków
   EN: Advantageous Attack Type
   PL: Korzystny typ obrażeń fizycznych
27. [System komentatorów [AttrAdv] — tekst] 적합한 속성 피해
   źródło: AnnouncerVoiceType.json :: dataList[id=AttrAdv].content
   limit: do 120 znaków
   EN: Advantageous Affinity Type
   PL: Korzystny typ grzechu
28. [System komentatorów [PhysicalDisadv] — tekst] 부적합한 물리 피해
   źródło: AnnouncerVoiceType.json :: dataList[id=PhysicalDisadv].content
   limit: do 120 znaków
   EN: Disadvantageous Attack Type
   PL: Niekorzystny typ obrażeń fizycznych
29. [System komentatorów [AttrDisadv] — tekst] 부적합한 속성 피해
   źródło: AnnouncerVoiceType.json :: dataList[id=AttrDisadv].content
   limit: do 120 znaków
   EN: Disadvantageous Affinity Type
   PL: Niekorzystny typ grzechu
30. [System komentatorów [EnemyBuff] — tekst] 적에게 특수한 버프
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyBuff].content
   limit: do 120 znaków
   EN: Buffed Enemies
   PL: Specjalne wzmocnienie wrogów
31. [System komentatorów [EnemyDebuff] — tekst] 적에게 특수한 디버프
   źródło: AnnouncerVoiceType.json :: dataList[id=EnemyDebuff].content
   limit: do 120 znaków
   EN: Debuffed Enemies
   PL: Specjalne osłabienie wrogów
32. [System komentatorów [Neglect] — tekst] 아무 조작 없을 시
   źródło: AnnouncerVoiceType.json :: dataList[id=Neglect].content
   limit: do 120 znaków
   EN: No Input for an Extended Period of Time
   PL: Brak działań gracza
33. [System komentatorów [MultiKillAlly] — tekst] 아군 다수가 사망시
   źródło: AnnouncerVoiceType.json :: dataList[id=MultiKillAlly].content
   limit: do 120 znaków
   EN: Multiple Ally Deaths
   PL: Śmierć wielu sojuszników
34. [System komentatorów [Win] — tekst] 전투 승리
   źródło: AnnouncerVoiceType.json :: dataList[id=Win].content
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
35. [System komentatorów [Defeat] — tekst] 전투 패배
   źródło: AnnouncerVoiceType.json :: dataList[id=Defeat].content
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka

## Komentator bitwy [1]: Dante (단테)
- ID komentatora: `1` · pliki kwestii: BattleAnnouncerDlg/Announcer_Dante_1.json

36. [Komentator [1] — nazwa] 단테
   źródło: Announcer.json :: dataList[id=1].name
   limit: do 40 znaków
   EN: Dante
   PL: Dante
37. [Kwestia komentatora (Dante) [announcer_cheer_1_1]] 너무 시계만 믿지 말고 살살 싸워줘… 알았지?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_cheer_1_1].dlg
   limit: do 120 znaków
   EN: My clock isn’t a magic cure-all for your problems… Don’t just charge in willy-nilly, okay?
   PL: Tylko nie ufajcie za bardzo mojemu zegarowi, walczcie ostrożnie… dobra?
38. [Kwestia komentatora (Dante) [announcer_cheer_1_2]] 몸 너무 함부로 다루지 마. 아, 아니… 너무 걱정되니까 그러는 거지.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_cheer_1_2].dlg
   limit: do 130 znaków
   EN: Try to be a bit more careful with your health. No, I—I mean… I’m just worried for you is all.
   PL: Nie obchodźcie się tak ze sobą. Znaczy, nie… Po prostu za bardzo się martwię.
39. [Kwestia komentatora (Dante) [announcer_specialcheer_1_1]] 어… 너희 많이 다친거 아니야? 나 슬슬 마음의 준비 한다?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_specialcheer_1_1].dlg
   limit: do 120 znaków
   EN: Uhh… Aren’t you injured pretty bad? Should I start preparing myself?
   PL: Ee… Nie jesteście czasem mocno poturbowani? Mam się już przygotować psychicznie?
40. [Kwestia komentatora (Dante) [announcer_specialcheer_1_2]] 혹시 다들 내 능력만 믿고 막나가는 거 아니야? 좀 추스리면서 싸워줘.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_specialcheer_1_2].dlg
   limit: do 140 znaków
   EN: You aren’t just charging face-first into danger since I can fix you up, right? Don’t get too reckless.
   PL: Chyba nie szarżujecie na oślep tylko dlatego, że liczycie na moją moc? Walczcie trochę rozważniej.
41. [Kwestia komentatora (Dante) [announcer_enemy_break_1_1]] 적들이 흐트러졌어. 안심하고 공격해.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_break_1_1].dlg
   limit: do 120 znaków
   EN: The enemy is staggered. It’s safe to attack.
   PL: Wrogowie się zachwiali. Możecie spokojnie atakować.
42. [Kwestia komentatora (Dante) [announcer_ally_break_1_1]] 너희 이제 얻어맞을 준비 해야 될 것 같은데…
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_ally_break_1_1].dlg
   limit: do 120 znaków
   EN: Oh no, you’re in for a nasty beating…
   PL: Chyba zaraz porządnie oberwiecie…
43. [Kwestia komentatora (Dante) [announcer_killenemy_1_1]] 좋아. 수감자가 적을 처치했어. 이 기세로 가보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_killenemy_1_1].dlg
   limit: do 120 znaków
   EN: Good, a Sinner has taken down a foe. Let’s keep this up.
   PL: Dobrze. Grzesznik pokonał wroga. Tak trzymać.
44. [Kwestia komentatora (Dante) [announcer_ally_dead_1_1]] 수감자가 죽었어. 물론 내가 살릴 순 있지만…
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_ally_dead_1_1].dlg
   limit: do 120 znaków
   EN: A Sinner just died. I can bring them back later, at least…
   PL: Grzesznik zginął. Oczywiście mogę go wskrzesić, ale…
45. [Kwestia komentatora (Dante) [announcer_enemy_adv_1_1]] 아마 이대로 가면 적들이 승리할 걸. 그럼 난 또 시계를 돌려야 겠지.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_adv_1_1].dlg
   limit: do 120 znaków
   EN: The enemy will win at this rate. When that happens, I’ll have to turn my clock again.
   PL: Jak tak dalej pójdzie, wrogowie wygrają. A wtedy znowu będę musiał kręcić zegarem.
46. [Kwestia komentatora (Dante) [announcer_ally_adv_1_1]] 우리가 유리해보이는데? 이대로만 가보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_ally_adv_1_1].dlg
   limit: do 120 znaków
   EN: Looks like things are in our favor? Let’s keep it going.
   PL: Chyba mamy przewagę? Trzymajmy tak dalej.
47. [Kwestia komentatora (Dante) [announcer_danger_1_1]] 지금 매우 중요한 상황 같은데? 올바른 판단을 해줄 거라 믿어.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_danger_1_1].dlg
   limit: do 120 znaków
   EN: This looks like a critical moment, doesn’t it? I’m counting on you to make the right move.
   PL: To chyba bardzo ważny moment? Liczę, że podejmiecie dobrą decyzję.
48. [Kwestia komentatora (Dante) [announcer_enemy_specialskill_1_1]] 내 생각에 앞으로 적들이 안 좋은 일을 벌일 것 같거든? 다들 대비해 줄거지?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_specialskill_1_1].dlg
   limit: do 130 znaków
   EN: I have the feeling our enemies are about to do something real bad. Brace yourselves, alright?
   PL: Mam wrażenie, że wrogowie zaraz zrobią coś paskudnego. Przygotujecie się, prawda?
49. [Kwestia komentatora (Dante) [announcer_enemy_specialgimmick_1_1]] 곧 심상치 않은 일이 벌어질 것 같은데… 나만 불길한 거야?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_specialgimmick_1_1].dlg
   limit: do 120 znaków
   EN: Is it just me, or… is something sinister approaching?
   PL: Zaraz chyba stanie się coś niedobrego… Tylko ja mam złe przeczucia?
50. [Kwestia komentatora (Dante) [announcer_advatk_physical_1_1]] 방금 좋았어. 우리 쪽 공격이 진짜 잘 들어간 것 같았거든.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_advatk_physical_1_1].dlg
   limit: do 120 znaków
   EN: Good work there. I could tell you dealt a hard blow.
   PL: To było dobre. Nasz atak naprawdę porządnie wszedł.
51. [Kwestia komentatora (Dante) [announcer_disadvatk_physical_1_1]] 아깝네. 우리 공격이 완전히 먹히진 않은 것 같아.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_disadvatk_physical_1_1].dlg
   limit: do 120 znaków
   EN: That’s a shame. Our attack didn’t seem to land that well.
   PL: Szkoda. Nasz atak chyba nie do końca zadziałał.
52. [Kwestia komentatora (Dante) [announcer_advatk_attr_1_1]] 적들에게 죄가 잘 파고들어간 것 같아. 이대로만 하자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_advatk_attr_1_1].dlg
   limit: do 120 znaków
   EN: Looks like that Sin was rather effective. We’ve got this.
   PL: Grzech chyba dobrze się w nich wgryzł. Róbmy tak dalej.
53. [Kwestia komentatora (Dante) [announcer_disadvatk_attr_1_1]] 어… 방금은 죄가 잘 먹히지 않은 것 같았어. 다음을 잘 노려보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_disadvatk_attr_1_1].dlg
   limit: do 120 znaków
   EN: Oh… That Sin wasn’t very effective. We’ll do better next time.
   PL: Ee… Tym razem grzech chyba nie zadziałał. Następnym razem celujmy lepiej.
54. [Kwestia komentatora (Dante) [announcer_enemy_specialbuff_1_1]] 적들이 뭔가 유리한 술수를 쓰는 것 같은데? 주의해야 할 것 같아.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_specialbuff_1_1].dlg
   limit: do 120 znaków
   EN: I think they’re up to some trickery, maybe? You should watch out.
   PL: Wrogowie chyba stosują jakąś sztuczkę na swoją korzyść? Trzeba uważać.
55. [Kwestia komentatora (Dante) [announcer_enemy_specialdebuff_1_1]] 적들이 안 좋은 영향을 받고 있는 것 같아. 잘 이용해 보자고.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_specialdebuff_1_1].dlg
   limit: do 120 znaków
   EN: Our enemies seem to be under the weather. We should take advantage of this.
   PL: Wrogowie chyba są pod jakimś złym wpływem. Wykorzystajmy to.
56. [Kwestia komentatora (Dante) [announcer_ally_specialbuff_1_1]] 너희들 다 좋은 영향을 받고 있는 중이네. 이대로 열심히 싸워보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_ally_specialbuff_1_1].dlg
   limit: do 120 znaków
   EN: I see you’re feeling better than usual. Let’s ride this momentum.
   PL: Wszyscy jesteście pod dobrym wpływem. Walczmy tak dalej z całych sił.
57. [Kwestia komentatora (Dante) [announcer_ally_specialdebuff_1_1]] 살짝 문제가 생긴 것 같은데, 다들 괜찮은 거야? 사실 괜찮지 않아도 해줄 방법은 없지만...
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_ally_specialdebuff_1_1].dlg
   limit: do 130 znaków
   EN: Looks like there’s been a bit of trouble. Are you alright? Well, not like I can do much to help…
   PL: Chyba coś poszło nie tak, wszystko w porządku? Właściwie nawet jeśli nie, to i tak nic nie poradzę…
58. [Kwestia komentatora (Dante) [announcer_enemy_destroy_1_1]] 좋았어, 적 부위 하나가 파괴되었어. 나머지 부위도 계속 노려보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_destroy_1_1].dlg
   limit: do 120 znaków
   EN: Well done, we got one of the parts. Let’s deal with the rest like this.
   PL: Dobrze, zniszczyliśmy jedną część wroga. Celujmy dalej w pozostałe.
59. [Kwestia komentatora (Dante) [announcer_enemy_destroy_1_2]] 적 부위가 파괴되었네. 조금만 더 힘내보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_enemy_destroy_1_2].dlg
   limit: do 120 znaków
   EN: You broke one of the enemy’s parts. We can do this.
   PL: Część wroga zniszczona. Jeszcze trochę wysiłku.
60. [Kwestia komentatora (Dante) [announcer_round_takebigdmg_1_1]] 누군가 심각한 피해를 입은 것 같은데?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_round_takebigdmg_1_1].dlg
   limit: do 120 znaków
   EN: Someone got seriously hurt, didn’t they?
   PL: Ktoś chyba ciężko oberwał?
61. [Kwestia komentatora (Dante) [announcer_round_takebigdmg_1_2]] 누군가의 인격이 심각하게 손상되었어.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_round_takebigdmg_1_2].dlg
   limit: do 120 znaków
   EN: An Identity has sustained severe damage.
   PL: Czyjaś Tożsamość została poważnie uszkodzona.
62. [Kwestia komentatora (Dante) [announcer_round_givebigdmg_1_1]] 방금 일격 진짜 좋았어. 계속 이렇게만 해주면 안되나?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_round_givebigdmg_1_1].dlg
   limit: do 120 znaków
   EN: That was great work you did there. Keep it rolling, will you?
   PL: To uderzenie było naprawdę świetne. Nie dałoby się tak cały czas?
63. [Kwestia komentatora (Dante) [announcer_round_givebigdmg_1_2]] 아까처럼만 해줘. 강력한 일격 할 수 있지?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_round_givebigdmg_1_2].dlg
   limit: do 120 znaków
   EN: Do again what you just did. You’ve another crushing blow in you, right?
   PL: Zróbcie to jeszcze raz. Dacie radę z takim potężnym ciosem, nie?
64. [Kwestia komentatora (Dante) [announcer_multikillenemy_1_1]] 수감자 중 하나가 적들을 여러 명 죽였어. 돌아오면 내가 칭찬해줄게.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_multikillenemy_1_1].dlg
   limit: do 120 znaków
   EN: A Sinner just took down multiple foes at once. I owe you some praise.
   PL: Jeden z Grzeszników załatwił kilku wrogów naraz. Jak wróci, pochwalę go.
65. [Kwestia komentatora (Dante) [announcer_equip_1_1]] 맨날 봐서 질리는 얼굴이겠지만… 내가 왔어.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_equip_1_1].dlg
   limit: do 120 znaków
   EN: I know it’s the same tired old face for you… but here I am.
   PL: Pewnie macie już dość tej twarzy, którą oglądacie codziennie, ale… jestem.
66. [Kwestia komentatora (Dante) [announcer_a1c5p3_ish_special_1_1]] 이스마엘… 다른 누구의 소리도 아닌 네가 원하는 것에 귀를 기울여.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_a1c5p3_ish_special_1_1].dlg
   limit: do 120 znaków
   EN: Ishmael… Don't listen to anyone else. Listen to what your heart tells you.
   PL: Ishmael… Słuchaj tego, czego ty chcesz, a nie głosu kogokolwiek innego.
67. [Kwestia komentatora (Dante) [announcer_a1c7p3_don_special_1_1]] 온다, 일단 막아!
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_a1c7p3_don_special_1_1].dlg
   limit: do 120 znaków
   EN: INCOMING! DEFEND YOURSELVES!
   PL: Nadchodzi, najpierw blok!
68. [Kwestia komentatora (Dante) [announcer_special9999_1_1]] 상황이 좋진 않지만… 우리가 포기했던 적은 없었어. 집중해서 싸워보자.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_special9999_1_1].dlg
   limit: do 150 znaków
   EN: I'm not gonna lie, things aren't looking so good. But we've never given up before—let's focus and keep trying.
   PL: Nie jest dobrze… ale nigdy się nie poddawaliśmy. Skupmy się i walczmy.
69. [Kwestia komentatora (Dante) [announcer_special9999_1_2]] 죽… 더라도 내가 시계를 계속 돌릴 거야. 계속해서 버텨줘.
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_special9999_1_2].dlg
   limit: do 120 znaków
   EN: Even... even if they kill you, I'll never stop turning the clock. Please hang on.
   PL: Nawet jeśli… zginiecie, będę kręcić zegarem dalej. Wytrzymajcie.
70. [Kwestia komentatora (Dante) [announcer_special9999_1_3]] 이거… 정말 끝이 있긴 한건가?
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_special9999_1_3].dlg
   limit: do 120 znaków
   EN: Is... is there even an end to them?
   PL: Czy to… w ogóle ma jakiś koniec?
71. [Kwestia komentatora (Dante) [announcer_special9999_1_4]] 저게 또… 나온다고? 대체…
   źródło: BattleAnnouncerDlg/Announcer_Dante_1.json :: dataList[id=announcer_special9999_1_4].dlg
   limit: do 120 znaków
   EN: More... of them? Just what...
   PL: To znowu… wyłazi? Co to, do…

## Komentator bitwy [2]: Gregor (그레고르)
- ID komentatora: `2` · pliki kwestii: BattleAnnouncerDlg/Announcer_Gregor_2.json

72. [Komentator [2] — nazwa] 그레고르
   źródło: Announcer.json :: dataList[id=2].name
   limit: do 40 znaków
   EN: Gregor
   PL: Gregor
73. [Kwestia komentatora (Gregor) [announcer_cheer_2_1]] 최선을 다해 보지. …방금 벌레 말은 듣지 않는다는 사람, 누구야?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_cheer_2_1].dlg
   limit: do 120 znaków
   EN: I’ll do my best. …Who just said they won’t listen to a bug?
   PL: Postaram się. …Kto to powiedział, że nie będzie słuchać robaka?
74. [Kwestia komentatora (Gregor) [announcer_cheer_2_2]] 내가 응원하는 게 도움이 되긴 하려나… 힘내긴 해보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_cheer_2_2].dlg
   limit: do 120 znaków
   EN: Dunno how helpful my cheerleading will be, but… might as well do what I can.
   PL: Nie wiem, na ile pomoże wam mój doping… ale spróbujmy.
75. [Kwestia komentatora (Gregor) [announcer_specialcheer_2_1]] 지금 다들 체력이 거덜난 것 같은데, 다른 대책은 없어?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_specialcheer_2_1].dlg
   limit: do 120 znaków
   EN: Our guys are looking pretty spent. Got a way out of this?
   PL: Wszyscy chyba ledwo zipią. Jest jakiś inny plan?
76. [Kwestia komentatora (Gregor) [announcer_specialcheer_2_2]] 너희, 죄다 아픈 것 같은데 괜찮아?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_specialcheer_2_2].dlg
   limit: do 120 znaków
   EN: Y’all look roughed up bad. Sure you’re alright?
   PL: Wszyscy wyglądacie na mocno poobijanych. Na pewno w porządku?
77. [Kwestia komentatora (Gregor) [announcer_enemy_break_2_1]] 한 방 먹였네. 이 기세를 모아서 뚫어보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_break_2_1].dlg
   limit: do 120 znaków
   EN: Got ‘em good there. Let’s push ahead and break their ranks.
   PL: Ładnie im przyłożyliśmy. Zbierzmy rozpęd i przebijmy się.
78. [Kwestia komentatora (Gregor) [announcer_ally_break_2_1]] 이런, 아군 대열이 무너졌다. 재정비를 해보는게 좋아.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_ally_break_2_1].dlg
   limit: do 120 znaków
   EN: No good, our formation’s broken. We ought to reorganize.
   PL: Niedobrze, nasz szyk się rozsypał. Lepiej się przegrupować.
79. [Kwestia komentatora (Gregor) [announcer_killenemy_2_1]] 탱고 다운… 아, 옛날 버릇이… 적 사살. 좋아.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_killenemy_2_1].dlg
   limit: do 120 znaków
   EN: Tango down—oops, old habits die hard… Enemy defeated. Good.
   PL: Tango down… Ach, stare nawyki… Wróg zlikwidowany. Dobrze.
80. [Kwestia komentatora (Gregor) [announcer_ally_dead_2_1]] 아군이 열외됐다. 윽… 보기만 해도 아프네… 관리자 양반!
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_ally_dead_2_1].dlg
   limit: do 120 znaków
   EN: Man down. Ugh… That hurts to watch… Manager Bud!
   PL: Jeden z naszych wypadł z gry. Uch… aż boli od patrzenia… Szefie!
81. [Kwestia komentatora (Gregor) [announcer_enemy_adv_2_1]] …이 기세로 가면 우리가 질 거라는 거, 알고 있지?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_adv_2_1].dlg
   limit: do 120 znaków
   EN: …You know we’re gonna taste dirt if this keeps up, right?
   PL: …Wiesz, że jak tak dalej pójdzie, to przegramy, nie?
82. [Kwestia komentatora (Gregor) [announcer_ally_adv_2_1]] 우리가 우세해. 서둘러 끝내 보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_ally_adv_2_1].dlg
   limit: do 120 znaków
   EN: Things’re going our way. Let’s end this quick.
   PL: Mamy przewagę. Kończmy to szybko.
83. [Kwestia komentatora (Gregor) [announcer_danger_2_1]] …촉이 안 좋아. 이번 판단이 되게 중요할 것 같은데.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_danger_2_1].dlg
   limit: do 120 znaków
   EN: …I’ve got a bad feeling. The decisions you make here might matter a lot.
   PL: …Złe przeczucie. Ta decyzja może być bardzo ważna.
84. [Kwestia komentatora (Gregor) [announcer_enemy_specialskill_2_1]] 저것들, 행동거지가 심상치 않은데? 넋 놓고 있다가는 호되게 당할지도 몰라.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_specialskill_2_1].dlg
   limit: do 120 znaków
   EN: Looks like they might be up to something? We’d better get ready ‘less we want trouble.
   PL: Coś te typy dziwnie się zachowują. Jak będziemy się gapić, to nieźle oberwiemy.
85. [Kwestia komentatora (Gregor) [announcer_enemy_specialgimmick_2_1]] 적군이 신통방통한 전술을 쓰려고 하고 있군. 뭐가 나올지 보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_specialgimmick_2_1].dlg
   limit: do 120 znaków
   EN: Seems our enemies are brewing curious tactics. Let’s let them cook.
   PL: Wróg szykuje jakąś cudaczną taktykę. Zobaczmy, co z tego wyjdzie.
86. [Kwestia komentatora (Gregor) [announcer_advatk_physical_2_1]] 유효타. 좋아, 계속 집중하지.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_advatk_physical_2_1].dlg
   limit: do 120 znaków
   EN: That strike was effective. Good, stay focused.
   PL: Celne trafienie. Dobrze, skupienie.
87. [Kwestia komentatora (Gregor) [announcer_disadvatk_physical_2_1]] 어… 방금은 좋지 않았어. 뭐, 그럴 수도 있지. 포기하지만 말자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_disadvatk_physical_2_1].dlg
   limit: do 130 znaków
   EN: Whoop… That wasn’t so good. Well, dumm gelaufen. We’ll pull through, long as we don’t give up.
   PL: Ee… to nie było dobre. No cóż, zdarza się. Byle się nie poddawać.
88. [Kwestia komentatora (Gregor) [announcer_advatk_attr_2_1]] 좋아, 방금은 전략의 승리야. 계속 밀어붙이자.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_advatk_attr_2_1].dlg
   limit: do 120 znaków
   EN: Sehr gut, that was sound strategy. Keep advancing.
   PL: Dobrze, to było zwycięstwo strategii. Naciskajmy dalej.
89. [Kwestia komentatora (Gregor) [announcer_disadvatk_attr_2_1]] 좋은 판단은 아니었어. 뭐… 머리 좀 식히고 다시 가보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_disadvatk_attr_2_1].dlg
   limit: do 120 znaków
   EN: Not the best option we could’ve picked. Welp… Let’s keep cool heads and try again.
   PL: Niezbyt trafna decyzja. No… ochłońmy trochę i spróbujmy jeszcze raz.
90. [Kwestia komentatora (Gregor) [announcer_enemy_specialbuff_2_1]] 자극제라도 맞았나…? 적군이 더 강해진 것 같아.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_specialbuff_2_1].dlg
   limit: do 120 znaków
   EN: Did they get stimulants or something…? Our enemies seem to have gotten stronger.
   PL: Dostali jakiś stymulant…? Wróg chyba zrobił się silniejszy.
91. [Kwestia komentatora (Gregor) [announcer_enemy_specialdebuff_2_1]] 사기가 꺾였군. 이 기회에 마음껏 공격해보자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_specialdebuff_2_1].dlg
   limit: do 120 znaków
   EN: Their morale is down. Now’s our chance to knock ‘em senseless.
   PL: Morale im siadło. Korzystajmy i walmy, ile wlezie.
92. [Kwestia komentatora (Gregor) [announcer_ally_specialbuff_2_1]] 기세가 올랐어. 적군들에게 본 때를 보여줘도 될 것 같은데?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_ally_specialbuff_2_1].dlg
   limit: do 120 znaków
   EN: We’re in good spirits. Wanna show ‘em what we’re really made of?
   PL: Mamy rozpęd. Chyba można pokazać wrogom, gdzie raki zimują?
93. [Kwestia komentatora (Gregor) [announcer_ally_specialdebuff_2_1]] 다들 상태가 별로야. 아니, 아군의 상태를 잘 살피는 것도 관리자의 일 아냐?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_ally_specialdebuff_2_1].dlg
   limit: do 120 znaków
   EN: Our pals are looking tossed-up. Hey, isn’t it your job to keep them in good condition?
   PL: Wszyscy są w kiepskim stanie. No, a pilnowanie stanu swoich to nie robota Kierownika?
94. [Kwestia komentatora (Gregor) [announcer_enemy_destroy_2_2]] 부위 하나가 박살났군. 근사한 한 방이었어.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_destroy_2_2].dlg
   limit: do 120 znaków
   EN: One of its parts broke. That was a smooth hit.
   PL: Jedna część rozwalona w drobny mak. Piękny cios.
95. [Kwestia komentatora (Gregor) [announcer_enemy_destroy_2_1]] 좋아, 부위 파괴에 성공했어. 계속 몰아붙이자고.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_enemy_destroy_2_1].dlg
   limit: do 120 znaków
   EN: Great, we got one of its parts. Don’t give it an inch to recover.
   PL: Dobrze, część zniszczona. Dociskajmy.
96. [Kwestia komentatora (Gregor) [announcer_round_takebigdmg_2_2]] 큭… 이봐, 괜찮나?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_round_takebigdmg_2_2].dlg
   limit: do 120 znaków
   EN: Verdammt… Hey, you alright?
   PL: Kh… Hej, w porządku?
97. [Kwestia komentatora (Gregor) [announcer_round_takebigdmg_2_1]] 적의 일격에 우리 아군이 심하게 다친 모양이야. 버틸 수 있겠어?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_round_takebigdmg_2_1].dlg
   limit: do 120 znaków
   EN: One of our men looks badly hurt by the attack. Think they can hold out?
   PL: Ktoś z naszych ciężko oberwał. Wytrzymasz?
98. [Kwestia komentatora (Gregor) [announcer_round_givebigdmg_2_2]] 후, 방금 건 제대로 한 건 했어. 돌아가면 맥주라도 사야겠는걸.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_round_givebigdmg_2_2].dlg
   limit: do 120 znaków
   EN: Whew, that there was mean piece of work. I might have to buy ‘em a beer or two.
   PL: Uff, to była robota jak się patrzy. Po powrocie trzeba będzie postawić piwo.
99. [Kwestia komentatora (Gregor) [announcer_round_givebigdmg_2_1]] 아까처럼만 해. 그럼 이번 전투도 쉽게 쉽게 갈 수 있을거야.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_round_givebigdmg_2_1].dlg
   limit: do 120 znaków
   EN: Just remember this flow. You’ve got this one in the bag.
   PL: Róbcie tak jak przed chwilą. To i ta walka pójdzie gładko.
100. [Kwestia komentatora (Gregor) [announcer_multikillenemy_2_1]] 밀어붙이려면 지금이야. 승리가 눈 앞에 있거든. 아, 훈장은 사양이다.
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_multikillenemy_2_1].dlg
   limit: do 130 znaków
   EN: No time like now to charge forward. Victory’s just within reach. Don’t want any medals, though.
   PL: Teraz albo nigdy. Zwycięstwo mamy na wyciągnięcie ręki. Ach, tylko orderów proszę nie dawać.
101. [Kwestia komentatora (Gregor) [announcer_equip_2_1]] 음… 그레고르다. 아… 아… 목 좀 풀고 시작해도 되겠지?
   źródło: BattleAnnouncerDlg/Announcer_Gregor_2.json :: dataList[id=announcer_equip_2_1].dlg
   limit: do 120 znaków
   EN: Ahem… Gregor here. Ahh… Ahhh… Cool to clear my throat before I start?
   PL: Ehm… Tu Gregor. Ee… Eee… Mogę najpierw odchrząknąć?

## Komentator bitwy [3]: Charon (카론)
- ID komentatora: `3` · pliki kwestii: BattleAnnouncerDlg/Announcer_Charon_3.json

102. [Komentator [3] — nazwa] 카론
   źródło: Announcer.json :: dataList[id=3].name
   limit: do 40 znaków
   EN: Charon
   PL: Charon
103. [Kwestia komentatora (Charon) [announcer_cheer_3_1]] 카론, 기다리는거 못해. 100초만 기다려 줄게.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_cheer_3_1].dlg
   limit: do 120 znaków
   EN: Charon’s not good at waiting. You get 100 seconds.
   PL: Charon nie umie czekać. Poczeka tylko sto sekund.
104. [Kwestia komentatora (Charon) [announcer_cheer_3_2]] 늦으면 메피랑 먼저 갈 거야.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_cheer_3_2].dlg
   limit: do 120 znaków
   EN: Leaving with Mephi if you’re late.
   PL: Jak się spóźnicie, Charon odjedzie z Mefim.
105. [Kwestia komentatora (Charon) [announcer_specialcheer_3_1]] 아야하는 승객들 있어. 울면 안돼.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_specialcheer_3_1].dlg
   limit: do 120 znaków
   EN: Passengers are hurt. Don’t cry.
   PL: Pasażerowie mają auć. Nie płakać.
106. [Kwestia komentatora (Charon) [announcer_specialcheer_3_2]] 왜 메피 먹이들이 된 거야? 카론 슬퍼.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_specialcheer_3_2].dlg
   limit: do 120 znaków
   EN: Why did they turn into Mephi treats? Charon’s sad now.
   PL: Czemu zostali jedzonkiem dla Mefiego? Charon smutna.
107. [Kwestia komentatora (Charon) [announcer_enemy_break_3_1]] 적들이 흔들흔들. 기회, 아냐?
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_break_3_1].dlg
   limit: do 120 znaków
   EN: Foes are all shimmy-shaky. A chance, isn’t it?
   PL: Wrogowie się chwieją. Chwiej-chwiej. Okazja, nie?
108. [Kwestia komentatora (Charon) [announcer_ally_break_3_1]] 그래서 카론이 안전벨트 잘 하라고 했잖아.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_ally_break_3_1].dlg
   limit: do 120 znaków
   EN: Charon did tell you to fasten your seatbelts.
   PL: Mówiła Charon: zapiąć pasy.
109. [Kwestia komentatora (Charon) [announcer_killenemy_3_1]] 메피가 배고파했어. 잘됐다. 그치?
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_killenemy_3_1].dlg
   limit: do 120 znaków
   EN: Mephi had been peckish. Well done, right?
   PL: Mefi był głodny. Dobrze się stało. No nie?
110. [Kwestia komentatora (Charon) [announcer_ally_dead_3_1]] 승객이 조용해졌어. 조금 있다 째깍 째깍 해줘야 돼.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_ally_dead_3_1].dlg
   limit: do 120 znaków
   EN: A passenger went all hush. Don’t forget to tick your tock later.
   PL: Pasażer ucichł. Zaraz trzeba będzie zrobić tik-tak.
111. [Kwestia komentatora (Charon) [announcer_enemy_adv_3_1]] 적들이 이기고 있어. 카론, 먼저 가버릴 거야.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_adv_3_1].dlg
   limit: do 120 znaków
   EN: The bad guys are winning. Charon might just up and leave.
   PL: Wrogowie wygrywają. Charon odjedzie pierwsza.
112. [Kwestia komentatora (Charon) [announcer_ally_adv_3_1]] 야호. 이기는 편. 우리 편.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_ally_adv_3_1].dlg
   limit: do 120 znaków
   EN: Woohoo. This side—the winners’ side.
   PL: Jupi. Wygrywająca drużyna. Nasza drużyna.
113. [Kwestia komentatora (Charon) [announcer_danger_3_1]] …일촉즉발? 이거 배웠어.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_danger_3_1].dlg
   limit: do 120 znaków
   EN: …Mortal peril? Been taught this phrase.
   PL: …Wisi na włosku? Tego się nauczyłam.
114. [Kwestia komentatora (Charon) [announcer_enemy_specialskill_3_1]] 땅이 떨리고 있어. 카론도 흔들흔들.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_specialskill_3_1].dlg
   limit: do 120 znaków
   EN: The ground is shaking. Charon’s rumbly-tumbly too.
   PL: Ziemia się trzęsie. Charon też trzęsie-trzęsie.
115. [Kwestia komentatora (Charon) [announcer_enemy_specialgimmick_3_1]] 알쏭달쏭해. 뭐가 나올지 모르겠어.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_specialgimmick_3_1].dlg
   limit: do 120 znaków
   EN: A mystery. No telling what will pop up.
   PL: Zagadka. Nie wiadomo, co wyskoczy.
116. [Kwestia komentatora (Charon) [announcer_advatk_physical_3_1]] 승객이 딱콩 한 방 먹였어.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_advatk_physical_3_1].dlg
   limit: do 120 znaków
   EN: A passenger gave them a boink.
   PL: Pasażer dał im bęc.
117. [Kwestia komentatora (Charon) [announcer_disadvatk_physical_3_1]] 방금 건 아무 쓸모도 없었어. 바보.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_disadvatk_physical_3_1].dlg
   limit: do 120 znaków
   EN: That one did nothing. Dummy.
   PL: To przed chwilą nic nie dało. Głuptas.
118. [Kwestia komentatora (Charon) [announcer_advatk_attr_3_1]] 무얼 잘못했는지 아는 것 부터가 시작이랬어.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_advatk_attr_3_1].dlg
   limit: do 120 znaków
   EN: They said knowing what you did wrong is the first step.
   PL: Mówili, że najpierw trzeba wiedzieć, co się zrobiło źle.
119. [Kwestia komentatora (Charon) [announcer_disadvatk_attr_3_1]] 지금 뭘 잘못했는지는 알기나 해? …드라마에서 봤어.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_disadvatk_attr_3_1].dlg
   limit: do 120 znaków
   EN: Do you even have any idea what you did wrong? …Learnt that from a drama.
   PL: Ty w ogóle wiesz, co zrobiłeś źle? …Widziałam w serialu.
120. [Kwestia komentatora (Charon) [announcer_enemy_specialbuff_3_1]] 적들이 뭔가 기분이 좋아 보이는 것 같아. 카론, 기분 나빠.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_specialbuff_3_1].dlg
   limit: do 120 znaków
   EN: Those foes look like they’re in a good mood. It upsets Charon.
   PL: Wrogowie mają chyba dobry humor. Charon ma przez to zły.
121. [Kwestia komentatora (Charon) [announcer_enemy_specialdebuff_3_1]] 쟤네 좀 봐. 속이 메스꺼워 보여.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_specialdebuff_3_1].dlg
   limit: do 120 znaków
   EN: Look at them. They wanna toss cookies.
   PL: Popatrz na nich. Wyglądają, jakby ich mdliło.
122. [Kwestia komentatora (Charon) [announcer_ally_specialbuff_3_1]] 승객들, 뭔가 기분 좋은 일이라도 있었던 거야?
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_ally_specialbuff_3_1].dlg
   limit: do 120 znaków
   EN: Did something good happen to the passengers?
   PL: Pasażerowie, stało się coś miłego?
123. [Kwestia komentatora (Charon) [announcer_ally_specialdebuff_3_1]] …멀미 봉투는 좌석 밑에 있어. 메피한테 토하지 마.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_ally_specialdebuff_3_1].dlg
   limit: do 120 znaków
   EN: …There’s a doggy bag below your seats. No throwing up on Mephi.
   PL: …Torebki na chorobę lokomocyjną są pod siedzeniami. Nie wymiotować na Mefiego.
124. [Kwestia komentatora (Charon) [announcer_enemy_destroy_3_1]] 쨍그랑. 부위가 조각났어. 계속 해도 돼.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_destroy_3_1].dlg
   limit: do 120 znaków
   EN: Kachlank. A spot broke. Keep forward.
   PL: Brzdęk. Część pękła. Można dalej.
125. [Kwestia komentatora (Charon) [announcer_enemy_destroy_3_2]] 승객들, 저거 깨뜨렸어. 변상할 필요는 없으니까, 계속 해도 돼.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_enemy_destroy_3_2].dlg
   limit: do 120 znaków
   EN: Passengers just broke that. No one will tell us to pay for the damage, so go on.
   PL: Pasażerowie to stłukli. Nie trzeba odkupować, więc można dalej.
126. [Kwestia komentatora (Charon) [announcer_round_takebigdmg_3_1]] 카론, 빙글빙글.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_round_takebigdmg_3_1].dlg
   limit: do 120 znaków
   EN: Charon’s all spinny.
   PL: Charon kręci się w głowie. Kręć-kręć.
127. [Kwestia komentatora (Charon) [announcer_round_takebigdmg_3_2]] 으, 아파보여.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_round_takebigdmg_3_2].dlg
   limit: do 120 znaków
   EN: Eep, that looked hurty.
   PL: Uu, to wygląda na auć.
128. [Kwestia komentatora (Charon) [announcer_round_givebigdmg_3_1]] 대성공이야. 카론, 신나. 노래부를까?
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_round_givebigdmg_3_1].dlg
   limit: do 120 znaków
   EN: A huge success. Charon’s excited. Permission to sing?
   PL: Wielki sukces. Charon wesoła. Zaśpiewać?
129. [Kwestia komentatora (Charon) [announcer_round_givebigdmg_3_2]] 우와! 카론도 깜짝.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_round_givebigdmg_3_2].dlg
   limit: do 120 znaków
   EN: Whoa! Charon’s shocked too.
   PL: Ojej! Charon też w szoku.
130. [Kwestia komentatora (Charon) [announcer_multikillenemy_3_1]] 일타이피, 맞지? 카론, 쓰담해 줄게.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_multikillenemy_3_1].dlg
   limit: do 120 znaków
   EN: “Two rats with one stone”, right? Charon will reward you with pats.
   PL: Dwie pieczenie na jednym ogniu, tak? Charon pogłaszcze.
131. [Kwestia komentatora (Charon) [announcer_equip_3_1]] 카론 등장. 다들 기뻐해.
   źródło: BattleAnnouncerDlg/Announcer_Charon_3.json :: dataList[id=announcer_equip_3_1].dlg
   limit: do 120 znaków
   EN: Charon appears. All rejoice.
   PL: Charon przybyła. Wszyscy się cieszą.

## Komentator bitwy [4]: Sinclair (싱클레어)
- ID komentatora: `4` · pliki kwestii: BattleAnnouncerDlg/Announcer_Sinclair_4.json

132. [Komentator [4] — nazwa] 싱클레어
   źródło: Announcer.json :: dataList[id=4].name
   limit: do 40 znaków
   EN: Sinclair
   PL: Sinclair
133. [Kwestia komentatora (Sinclair) [announcer_cheer_4_1]] 여러분에게 도움이 되었으면 좋겠네요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_cheer_4_1].dlg
   limit: do 120 znaków
   EN: I hope I can be helpful somehow…
   PL: Mam nadzieję, że się państwu do czegoś przydam…
134. [Kwestia komentatora (Sinclair) [announcer_cheer_4_2]] 가능하면… 다치시지 않게 싸우셨으면 좋겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_cheer_4_2].dlg
   limit: do 120 znaków
   EN: If possible… I think it’d be best if you could avoid getting hurt.
   PL: Jeśli się da… proszę walczyć tak, żeby nikt nie został ranny.
135. [Kwestia komentatora (Sinclair) [announcer_specialcheer_4_1]] 어, 어… 후퇴 후 재정비가 낫지 않을까요, 관리자 님?
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_specialcheer_4_1].dlg
   limit: do 120 znaków
   EN: Oh, umm… Do you think maybe we should retreat and regroup, Manager?
   PL: E-ee… Może lepiej się wycofać i przegrupować, Kierowniku?
136. [Kwestia komentatora (Sinclair) [announcer_specialcheer_4_2]] 언제… 다들 이렇게 다치신 거죠?  뭔가 방법이 없을까요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_specialcheer_4_2].dlg
   limit: do 120 znaków
   EN: Oh no… When did everyone get hurt so badly? What can we do…
   PL: Kiedy… wszyscy zdążyli tak oberwać? Czy nie ma jakiegoś sposobu…
137. [Kwestia komentatora (Sinclair) [announcer_enemy_break_4_1]] 저 사람들, 좀 지친 것 같아요…!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_break_4_1].dlg
   limit: do 120 znaków
   EN: Looking at them, they seem a little tired…!
   PL: Oni chyba trochę opadli z sił…!
138. [Kwestia komentatora (Sinclair) [announcer_ally_break_4_1]] 아… 이번에는 공격하시기 힘들 것 같아요.\n최대한 눈에 안띄게 해야… 할 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_ally_break_4_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh… This might not be a good time to attack.\nWe should try to avoid their attention… I think.
   PL: Ach… Teraz raczej trudno będzie zaatakować.\nChyba trzeba się… jak najmniej rzucać w oczy.
139. [Kwestia komentatora (Sinclair) [announcer_killenemy_4_1]] 후… 조금씩, 끝이 보이네요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_killenemy_4_1].dlg
   limit: do 120 znaków
   EN: Whew… I’m starting to see the end of it.
   PL: Uff… Powoli widać już koniec.
140. [Kwestia komentatora (Sinclair) [announcer_ally_dead_4_1]] 아앗…! 과, 관리자 님…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_ally_dead_4_1].dlg
   limit: do 120 znaków
   EN: Oh no…! M—Manager…
   PL: Ach…! K-Kierowniku…
141. [Kwestia komentatora (Sinclair) [announcer_enemy_adv_4_1]] 이 상황을 헤쳐나갈 방법이 정말 있을까요…?
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_adv_4_1].dlg
   limit: do 120 znaków
   EN: Do we have a way to get out of this situation…?
   PL: Czy naprawdę jest jakiś sposób, żeby się z tego wyrwać…?
142. [Kwestia komentatora (Sinclair) [announcer_ally_adv_4_1]] 저희가 이길 것 같아요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_ally_adv_4_1].dlg
   limit: do 120 znaków
   EN: I think we just might win!
   PL: Chyba wygramy!
143. [Kwestia komentatora (Sinclair) [announcer_danger_4_1]] …마지막 기회예요. 지금을 놓치면… 안 될거라는 감이 느껴져요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_danger_4_1].dlg
   limit: do 120 znaków
   EN: …This has to be our last chance. I get the feeling… that we shouldn’t miss what’s next.
   PL: …To ostatnia szansa. Mam przeczucie, że… nie wolno jej przegapić.
144. [Kwestia komentatora (Sinclair) [announcer_enemy_specialskill_4_1]] 공기가 무거워요… 저들이 곧 달려 들 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_specialskill_4_1].dlg
   limit: do 120 znaków
   EN: The air feels heavy… They might come at us soon.
   PL: Powietrze zgęstniało… Zaraz się na nas rzucą.
145. [Kwestia komentatora (Sinclair) [announcer_enemy_specialgimmick_4_1]] 이, 이런 건 한 번도 본 적 없어요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_specialgimmick_4_1].dlg
   limit: do 120 znaków
   EN: I—I’ve never seen anything like that!
   PL: N-nigdy czegoś takiego nie widziałem!
146. [Kwestia komentatora (Sinclair) [announcer_advatk_physical_4_1]] 이 공격은 꽤 먹혀든 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_advatk_physical_4_1].dlg
   limit: do 120 znaków
   EN: This attack seemed to work well.
   PL: Ten atak chyba nieźle zadziałał.
147. [Kwestia komentatora (Sinclair) [announcer_disadvatk_physical_4_1]] 아, 으… 저들의 화만 돋군 것 같은데요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_disadvatk_physical_4_1].dlg
   limit: do 120 znaków
   EN: Oh, err… That might have only made them upset…
   PL: Ach, ee… Chyba tylko ich rozzłościliśmy…
148. [Kwestia komentatora (Sinclair) [announcer_advatk_attr_4_1]] 관리자 님…! 역시, 저는 생각하지 못하는 방법을 떠올리시는군요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_advatk_attr_4_1].dlg
   limit: do 120 znaków
   EN: Amazing, Manager…! It’s astounding how you come up with these solutions!
   PL: Kierowniku…! Jak zawsze wpada pan na sposoby, o których ja bym nawet nie pomyślał!
149. [Kwestia komentatora (Sinclair) [announcer_disadvatk_attr_4_1]] 관리자… 님…? 그게… 맞나요?
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_disadvatk_attr_4_1].dlg
   limit: do 120 znaków
   EN: Uh… Manager…? Are you… sure that’s right?
   PL: Kierow… niku…? Czy to… na pewno dobrze?
150. [Kwestia komentatora (Sinclair) [announcer_enemy_specialbuff_4_1]] 저들이 이상한 기운을 두르고 있어요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_specialbuff_4_1].dlg
   limit: do 120 znaków
   EN: They’ve got a weird aura about them!
   PL: Otacza ich jakaś dziwna aura!
151. [Kwestia komentatora (Sinclair) [announcer_enemy_specialdebuff_4_1]] 뭔가… 불안해보이네요… 지금 공격하면, 대처하지 못할 지도 모르겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_specialdebuff_4_1].dlg
   limit: do 120 znaków
   EN: They look… somewhat uneasy… If we strike now, they might not be able to fight back.
   PL: Wyglądają… na zaniepokojonych… Jeśli zaatakujemy teraz, mogą sobie nie poradzić.
152. [Kwestia komentatora (Sinclair) [announcer_ally_specialbuff_4_1]] 아… 다들 기세등등하네요. 지금 공격해보는 건 어떨까요, 관리자 님?
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_ally_specialbuff_4_1].dlg
   limit: do 120 znaków
   EN: Oh… Our allies all seem psyched. Why don’t we take advantage of this, Manager?
   PL: Ach… Wszyscy są w świetnej formie. Może zaatakujemy teraz, Kierowniku?
153. [Kwestia komentatora (Sinclair) [announcer_ally_specialdebuff_4_1]] 윽… 다들 기분이 안 좋나봐요. 말 걸면 안되나…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_ally_specialdebuff_4_1].dlg
   limit: do 120 znaków
   EN: Mgh… Everyone looks miffed. Might not want to talk right now…
   PL: Ugh… Wszyscy chyba są w złym humorze. Lepiej się nie odzywać…
154. [Kwestia komentatora (Sinclair) [announcer_enemy_destroy_4_1]] 부위가 날아갔어요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_destroy_4_1].dlg
   limit: do 120 znaków
   EN: That part’s been struck down!
   PL: Część odpadła!
155. [Kwestia komentatora (Sinclair) [announcer_enemy_destroy_4_2]] 깔끔하게 잘려나갔네요… 이제 저걸로 허튼 수작을 부리지는 못하겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_enemy_destroy_4_2].dlg
   limit: do 120 znaków
   EN: That was a clean cut… It won’t try to pull anything with that anymore.
   PL: Czysto odcięta… Teraz już tym nie wywinie żadnego numeru.
156. [Kwestia komentatora (Sinclair) [announcer_round_takebigdmg_4_1]] 으윽?! 저, 저까지 아프네요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_round_takebigdmg_4_1].dlg
   limit: do 120 znaków
   EN: Hngh?! E—Even I felt that one…
   PL: Ugh?! A-aż mnie zabolało…
157. [Kwestia komentatora (Sinclair) [announcer_round_takebigdmg_4_2]] 방금은 위험했어요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_round_takebigdmg_4_2].dlg
   limit: do 120 znaków
   EN: Das war knapp…
   PL: Mało brakowało…
158. [Kwestia komentatora (Sinclair) [announcer_round_givebigdmg_4_1]] 굉장… 해요!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_round_givebigdmg_4_1].dlg
   limit: do 120 znaków
   EN: That was… awesome!
   PL: Niesamo… wite!
159. [Kwestia komentatora (Sinclair) [announcer_round_givebigdmg_4_2]] 엄청난 공격이었어요… 어떻게 저렇게 강하실 수 있죠?
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_round_givebigdmg_4_2].dlg
   limit: do 120 znaków
   EN: Was ein mächtiger Angriff… How can you be so strong?
   PL: Co za potężny atak… Jak można być tak silnym?
160. [Kwestia komentatora (Sinclair) [announcer_multikillenemy_4_1]] 혼자서 적을 전부 쓸어버리시다니…!
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_multikillenemy_4_1].dlg
   limit: do 120 znaków
   EN: They got all those foes in one fell swoop…!
   PL: Wymieść wszystkich wrogów w pojedynkę…!
161. [Kwestia komentatora (Sinclair) [announcer_equip_4_1]] 아… 음성 안내를 맡은 싱클레어 입니다. 잘부탁드려요…
   źródło: BattleAnnouncerDlg/Announcer_Sinclair_4.json :: dataList[id=announcer_equip_4_1].dlg
   limit: do 120 znaków
   EN: Ah… This is Sinclair providing audio commentary. Hope it’s not a nuisance…
   PL: Ach… Komentarz prowadzi Sinclair. Bardzo proszę o wyrozumiałość…

## Komentator bitwy [5]: Rodion (로쟈)
- ID komentatora: `5` · pliki kwestii: BattleAnnouncerDlg/Announcer_Rodion_5.json

162. [Komentator [5] — nazwa] 로쟈
   źródło: Announcer.json :: dataList[id=5].name
   limit: do 40 znaków
   EN: Rodion
   PL: Rodion
163. [Kwestia komentatora (Rodion) [announcer_cheer_5_1]] 좋아~ 얼른 끝내고 밥먹으러 가자구~?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_cheer_5_1].dlg
   limit: do 120 znaków
   EN: Aight~ Let's get this done quickly and get some grub, 'kay~?
   PL: Dobra~ Kończymy szybko i idziemy coś zjeść, co~?
164. [Kwestia komentatora (Rodion) [announcer_cheer_5_2]] 먼저 끝내고 돌아오는 친구는 맛있는 거 사줄게! 물론~ 회사 카드로!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_cheer_5_2].dlg
   limit: do 120 znaków
   EN: First one to finish gets some tasty food! Of course~ the tab's on the company!
   PL: Kto pierwszy skończy i wróci, temu postawię coś pysznego! Oczywiście~ z firmowej karty!
165. [Kwestia komentatora (Rodion) [announcer_specialcheer_5_1]] 이대로면 죄다 고깃조각이 되어버리겠는걸… 더 좋은 수가 없나?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_specialcheer_5_1].dlg
   limit: do 120 znaków
   EN: They'll all be minced meat by the end of it... Is there a better way?
   PL: Jak tak dalej pójdzie, wszyscy skończą jako mielonka… Nie ma lepszego sposobu?
166. [Kwestia komentatora (Rodion) [announcer_specialcheer_5_2]] 어우… 너희 괜찮은 거야? 피가 줄줄 흐르는데?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_specialcheer_5_2].dlg
   limit: do 120 znaków
   EN: Yeesh... You guys alright? You're losing a lot of blood.
   PL: Ojej… Nic wam nie jest? Krew się z was leje!
167. [Kwestia komentatora (Rodion) [announcer_enemy_break_5_1]] 저거 봐! 쟤, 휘청거리고 있다!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_break_5_1].dlg
   limit: do 120 znaków
   EN: Over there! That one's stumbling!
   PL: Patrz! Ten tam się chwieje!
168. [Kwestia komentatora (Rodion) [announcer_ally_break_5_1]] 으익… 그러니까 거기서 이렇게! 피했으면 됐잖아?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_ally_break_5_1].dlg
   limit: do 120 znaków
   EN: Eegh... You could've tried dodging it like, this!
   PL: Ech… No przecież wystarczyło tak! Zrobić unik, nie?
169. [Kwestia komentatora (Rodion) [announcer_killenemy_5_1]] 나이스! 하나 재꼈다!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_killenemy_5_1].dlg
   limit: do 120 znaków
   EN: Nice! That's one down!
   PL: Nice! Jeden z głowy!
170. [Kwestia komentatora (Rodion) [announcer_ally_dead_5_1]] 어우… 단테… 고생해…?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_ally_dead_5_1].dlg
   limit: do 120 znaków
   EN: Oh boy... Dante... Guess you got work to do, huh...?
   PL: Ojej… Dante… powodzenia…?
171. [Kwestia komentatora (Rodion) [announcer_enemy_adv_5_1]] 후우, 까딱하면 지겠는걸… 단테, 좀 좋은 생각 없어?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_adv_5_1].dlg
   limit: do 120 znaków
   EN: Huuh, we might lose if we don't watch out... Dante, you got any good ideas?
   PL: Uff, jeszcze chwila i przegramy… Dante, masz jakiś dobry pomysł?
172. [Kwestia komentatora (Rodion) [announcer_ally_adv_5_1]] 음~ 금방 끝내고 버스로 돌아갈 수 있겠다, 그치?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_ally_adv_5_1].dlg
   limit: do 120 znaków
   EN: Mmm~ We can deal with this and get back on the bus in no time, yeah?
   PL: Hmm~ Zaraz skończymy i wrócimy do autobusu, co nie?
173. [Kwestia komentatora (Rodion) [announcer_danger_5_1]] 뭔가 싸한데… 하아, 이게 이번 몸으로 들이 쉬는 마지막 숨이 될지도…
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_danger_5_1].dlg
   limit: do 120 znaków
   EN: I'm getting a bad feeling... Haah, this might be my last breath for this life...
   PL: Coś tu śmierdzi… Haa, to chyba ostatni oddech, jaki weźmie to ciało…
174. [Kwestia komentatora (Rodion) [announcer_enemy_specialskill_5_1]] 크, 큰 거 온다… 단테! 얼른 얘들한테도 알려줘!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_specialskill_5_1].dlg
   limit: do 120 znaków
   EN: H-Here comes a big one... Dante! You gotta tell the others!
   PL: C-coś dużego nadchodzi… Dante! Szybko, ostrzeż ich!
175. [Kwestia komentatora (Rodion) [announcer_enemy_specialgimmick_5_1]] 저거… 뭐 하려는 거지?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_specialgimmick_5_1].dlg
   limit: do 120 znaków
   EN: Hey, that's... up to something, isn't it?
   PL: Co to… chce zrobić?
176. [Kwestia komentatora (Rodion) [announcer_advatk_physical_5_1]] 완벽한 한 방! 시원한 걸~
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_advatk_physical_5_1].dlg
   limit: do 120 znaków
   EN: A perfect hit! That felt good to watch~
   PL: Idealny cios! Aż miło~
177. [Kwestia komentatora (Rodion) [announcer_disadvatk_physical_5_1]] 그거 그렇게 하는거 맞아…? 거의 솜 방망이인데?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_disadvatk_physical_5_1].dlg
   limit: do 120 znaków
   EN: You sure that's how it's done...? It didn't look like it hurt at all?
   PL: Tak się to robi…? Jak z waty cios.
178. [Kwestia komentatora (Rodion) [announcer_advatk_attr_5_1]] 오~ 머리 좋다, 단테! 방금 완전 좋았어!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_advatk_attr_5_1].dlg
   limit: do 120 znaków
   EN: Oh~ That was clever, Dante! It was real nice!
   PL: Oo~ Bystrzak z ciebie, Dante! To było super!
179. [Kwestia komentatora (Rodion) [announcer_disadvatk_attr_5_1]] 음… 나도 그렇게는 안했을 거 같은데… 단테, 많이 피곤해?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_disadvatk_attr_5_1].dlg
   limit: do 120 znaków
   EN: Mmh... I don't think even I would've done that... You tired, Dante?
   PL: Hmm… Nawet ja bym tak nie zrobiła… Dante, bardzo jesteś zmęczony?
180. [Kwestia komentatora (Rodion) [announcer_enemy_specialbuff_5_1]] 읏… 쟤네, 고기라도 먹은 것 처럼 기운이 솟잖아…?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_specialbuff_5_1].dlg
   limit: do 120 znaków
   EN: Ngh... They're getting all pumped up, did they have some meat...?
   PL: Ech… Rozpiera ich, jakby się mięsa najedli…?
181. [Kwestia komentatora (Rodion) [announcer_enemy_specialdebuff_5_1]] 흐응, 쟤네 정신을 못차리는 걸? 체라도 했나?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_specialdebuff_5_1].dlg
   limit: do 120 znaków
   EN: Look at 'em, all weary and flustered. Stomach turned over?
   PL: Hehe, coś nie mogą się pozbierać. Zaszkodziło im coś?
182. [Kwestia komentatora (Rodion) [announcer_ally_specialbuff_5_1]] 오오… 기운이 솟는다! 단테! 가서 빨리 때려눕히자고!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_ally_specialbuff_5_1].dlg
   limit: do 120 znaków
   EN: Ohh... I'm full of energy! Dante! Let's go and kick 'em down!
   PL: Ooo… Siły mnie rozpierają! Dante! Chodźmy ich szybko powalić!
183. [Kwestia komentatora (Rodion) [announcer_ally_specialdebuff_5_1]] 음… 얘들 상태가 너무 안좋은 걸…
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_ally_specialdebuff_5_1].dlg
   limit: do 120 znaków
   EN: Mm... My pals aren't doing so well...
   PL: Hmm… Z nimi jest naprawdę kiepsko…
184. [Kwestia komentatora (Rodion) [announcer_enemy_destroy_5_1]] 좋아! 부위 하나를 박살냈어!
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_destroy_5_1].dlg
   limit: do 120 znaków
   EN: Yeah! Broke a part down!
   PL: Jest! Rozwaliłam jedną część!
185. [Kwestia komentatora (Rodion) [announcer_enemy_destroy_5_2]] 후훗, 저거 너덜거리는 것 좀 봐! 완전 제대로 먹혀들었다. 그치?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_enemy_destroy_5_2].dlg
   limit: do 120 znaków
   EN: Fuhu, look at it, all tattered! That did a good number on it, yeah?
   PL: Hehe, patrz, jak to się rozłazi! Porządnie weszło, nie?
186. [Kwestia komentatora (Rodion) [announcer_round_takebigdmg_5_1]] 어머! 너무 아프게 맞았는데…?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_round_takebigdmg_5_1].dlg
   limit: do 120 znaków
   EN: Oh gosh! Didn't that hurt...?
   PL: Ojej! Ale mocno oberwał…?
187. [Kwestia komentatora (Rodion) [announcer_round_takebigdmg_5_2]] 쟤, 금방이라도 고깃 조각이 될 거 같은데… 괜찮을까?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_round_takebigdmg_5_2].dlg
   limit: do 120 znaków
   EN: That buddy over there looks like they have one foot in the grave... Will they be alright?
   PL: Ten tam zaraz zostanie mielonką… Da radę?
188. [Kwestia komentatora (Rodion) [announcer_round_givebigdmg_5_1]] 우와~ 엄청난 공격이었어. 기념할만 한걸~?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_round_givebigdmg_5_1].dlg
   limit: do 120 znaków
   EN: Wow~ That was one heck of an attack. Worth celebrating, don't you think~?
   PL: Łał~ To był niesamowity atak. Trzeba by to uczcić, co~?
189. [Kwestia komentatora (Rodion) [announcer_round_givebigdmg_5_2]] 방금 전에는 굉장했다고~ 베르길 그 인간도 이건 인정할 걸?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_round_givebigdmg_5_2].dlg
   limit: do 120 znaków
   EN: You were awesome just now~ I bet even that grumpy guy Vergil will have to give you credit.
   PL: Przed chwilą było super~ Nawet ten zrzęda Werg by to przyznał, no nie?
190. [Kwestia komentatora (Rodion) [announcer_multikillenemy_5_1]] 한 번 휘두른 걸로 이렇게나~! 완전 멋있는걸?
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_multikillenemy_5_1].dlg
   limit: do 120 znaków
   EN: All that with just one swing~! That was pretty cool, huh?
   PL: Tyle jednym zamachem~! Ale czad, co?
191. [Kwestia komentatora (Rodion) [announcer_equip_5_1]] 아. 아, 여기다 대고 말하면 돼? 안녕~ 로쟈야~
   źródło: BattleAnnouncerDlg/Announcer_Rodion_5.json :: dataList[id=announcer_equip_5_1].dlg
   limit: do 120 znaków
   EN: Ah, ah. Do I speak into this thing? Hi~ I'm Rodya~
   PL: Ee. Halo, do tego się mówi? Cześć~ tu Rodia~

## Komentator bitwy [6]: Yi Sang (이상)
- ID komentatora: `6` · pliki kwestii: BattleAnnouncerDlg/Announcer_Yisang_6.json

192. [Komentator [6] — nazwa] 이상
   źródło: Announcer.json :: dataList[id=6].name
   limit: do 40 znaków
   EN: Yi Sang
   PL: Yi Sang
193. [Kwestia komentatora (Yi Sang) [announcer_cheer_6_1]] 유감 없는 싸움을 기대하겠소.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_cheer_6_1].dlg
   limit: do 120 znaków
   EN: I shall expect a battle with no regret.
   PL: Oczekuję walki, po której nie zostanie żal.
194. [Kwestia komentatora (Yi Sang) [announcer_cheer_6_2]] 걱정마시오. 최후의 혈구 하나만 남아있다면, 생명은 어떻게라도 보존될테니.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_cheer_6_2].dlg
   limit: do 120 znaków
   EN: Worry not. As long as the last corpuscle remains, life will be preserved somehow.
   PL: Proszę się nie lękać. Póki zostanie choć jedna ostatnia krwinka, życie jakoś się ostoi.
195. [Kwestia komentatora (Yi Sang) [announcer_specialcheer_6_1]] 피는 근사하지 않소… 벗들의 혈이 낭자하는 모습이, 좋지는 않구료.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_specialcheer_6_1].dlg
   limit: do 120 znaków
   EN: Blood is not a fascinating thing... It does not please me to see my companions bleed.
   PL: Krew nie jest piękna… Widok przyjaciół spływających krwią nie raduje mnie.
196. [Kwestia komentatora (Yi Sang) [announcer_specialcheer_6_2]] 동료들이 침침해 보이오. 이대로 묵묵히 나아가는 것은 바람직 하지 않겠소만.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_specialcheer_6_2].dlg
   limit: do 120 znaków
   EN: My colleagues appear listless. It would not be desirable to continue the advance.
   PL: Towarzysze zdają się przygaśli. Brnąć tak dalej w milczeniu - to chyba niewskazane.
197. [Kwestia komentatora (Yi Sang) [announcer_enemy_break_6_1]] 저들이 추풍과 같이 흔들리오. 보다 유리하지 않겠소?
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_break_6_1].dlg
   limit: do 120 znaków
   EN: They shake like the autumn wind. The situation is in our favor, wouldn't you say?
   PL: Chwieją się niczym liście na jesiennym wietrze. Czyż to nie nasza przewaga?
198. [Kwestia komentatora (Yi Sang) [announcer_ally_break_6_1]] 어떤 사람들은 상처를 통해 성장한다고 하오. 나의 벗들도 그러리라 믿소.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_ally_break_6_1].dlg
   limit: do 120 znaków
   EN: Some say wounds spur growth. I trust my companions to be capable of it.
   PL: Powiadają, że niektórzy rosną przez rany. Wierzę, że i moi przyjaciele.
199. [Kwestia komentatora (Yi Sang) [announcer_killenemy_6_1]] 금방의 싸움은 우수했소.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_killenemy_6_1].dlg
   limit: do 120 znaków
   EN: They showed superior performance in the conflict just now.
   PL: Ta walka przed chwilą była przednia.
200. [Kwestia komentatora (Yi Sang) [announcer_ally_dead_6_1]] 또 다시 돌아오겠구료. 그 잠시나마… 휴식하시오.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_ally_dead_6_1].dlg
   limit: do 120 znaków
   EN: They will return in time. In the short while... take the rest you need.
   PL: Znów powrócisz. Choć przez tę krótką chwilę… odpocznij.
201. [Kwestia komentatora (Yi Sang) [announcer_enemy_adv_6_1]] 첩첩산중이로군… 뿔뿔이 흩어지는 것 보다는, 돌아가 새로운 길을 모색하는 것이 낫지 않겠는가, 관리자.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_adv_6_1].dlg
   limit: do 170 znaków
   EN: It's a winding road of hardships... Rather than being scattered, it may be a wise idea to turn back and seek new paths, manager.
   PL: Góra za górą… Zamiast rozpierzchnąć się na wszystkie strony, czyż nie lepiej zawrócić i szukać nowej drogi, Kierowniku?
202. [Kwestia komentatora (Yi Sang) [announcer_ally_adv_6_1]] 다소 유리하구료.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_ally_adv_6_1].dlg
   limit: do 120 znaków
   EN: We're in slight advantage.
   PL: Przewaga nieco po naszej stronie.
203. [Kwestia komentatora (Yi Sang) [announcer_danger_6_1]] 상황은 일촉즉발이오. 언제까지고 이어질 리 없으니, 강단을 보이는게 좋겠소만.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_danger_6_1].dlg
   limit: do 140 znaków
   EN: The situation is a tinderbox. It will not last indefinitely, so you may have to make a determined decision.
   PL: Wszystko wisi na włosku. Nie potrwa to wiecznie, toteż warto okazać hart ducha.
204. [Kwestia komentatora (Yi Sang) [announcer_enemy_specialskill_6_1]] 허파에 무거운 것이 가득 찰 것만 같은 기분이오…
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_specialskill_6_1].dlg
   limit: do 120 znaków
   EN: I have the feeling that my lungs will soon be filled with heavy things...
   PL: Zda się, że płuca wypełni mi coś ciężkiego…
205. [Kwestia komentatora (Yi Sang) [announcer_enemy_specialgimmick_6_1]] 이상한 귀기가 내 골수에 침입하여 들어오는가 싶소.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_specialgimmick_6_1].dlg
   limit: do 120 znaków
   EN: It feels as though a ghastly force is entering my marrow.
   PL: Dziwna, upiorna aura wnika, zda się, w szpik moich kości.
206. [Kwestia komentatora (Yi Sang) [announcer_advatk_physical_6_1]] 적확한 한 합이었소.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_advatk_physical_6_1].dlg
   limit: do 120 znaków
   EN: A precise move.
   PL: Celne to było starcie.
207. [Kwestia komentatora (Yi Sang) [announcer_disadvatk_physical_6_1]] 일반적인 상황에선 선택하지 않을 방식이겠지만… 이유가 있었으리라 생각하오.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_disadvatk_physical_6_1].dlg
   limit: do 160 znaków
   EN: Although this is not a choice that would have been made under ordinary circumstances... I believe you had your reasons.
   PL: W zwykłych okolicznościach nie wybrałoby się tej drogi… lecz sądzę, że był ku temu powód.
208. [Kwestia komentatora (Yi Sang) [announcer_advatk_attr_6_1]] 오. 현명한 판단이오.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_advatk_attr_6_1].dlg
   limit: do 120 znaków
   EN: Oh. A wise decision.
   PL: Och. Mądra decyzja.
209. [Kwestia komentatora (Yi Sang) [announcer_disadvatk_attr_6_1]] 아… 상당히… 놀랍군… 그래, 이유가 있겠지.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_disadvatk_attr_6_1].dlg
   limit: do 120 znaków
   EN: Ah... That was rather... surprising... Indeed, I am sure you have your reasons.
   PL: Ach… zaiste… zdumiewające… Cóż, musiał być jakiś powód.
210. [Kwestia komentatora (Yi Sang) [announcer_enemy_specialbuff_6_1]] 음, 스페샬한 기운이 느껴지오. 면밀히 짚어보고 나아가는게 어떤가 하오만.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_specialbuff_6_1].dlg
   limit: do 130 znaków
   EN: Mm, a special energy is felt. Perhaps it would be advisable to carefully examine the ongoings.
   PL: Hm, wyczuwam aurę, rzekłbym, special. Może warto zbadać ją dokładnie, nim ruszymy dalej.
211. [Kwestia komentatora (Yi Sang) [announcer_enemy_specialdebuff_6_1]] 저들에게서는… 묘혈의 향이 나오.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_specialdebuff_6_1].dlg
   limit: do 120 znaków
   EN: From them... I am picking up the scent of graves.
   PL: Od nich… bije woń mogilnego dołu.
212. [Kwestia komentatora (Yi Sang) [announcer_ally_specialbuff_6_1]] 그대들의 면면이 밝고 생기롭군.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_ally_specialbuff_6_1].dlg
   limit: do 120 znaków
   EN: Your faces seem to be bright and animated.
   PL: Wasze oblicza są jasne i pełne życia.
213. [Kwestia komentatora (Yi Sang) [announcer_ally_specialdebuff_6_1]] 이상한 귀기가 느껴지오…
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_ally_specialdebuff_6_1].dlg
   limit: do 120 znaków
   EN: I sense a ghastly presence...
   PL: Wyczuwam dziwną, upiorną aurę…
214. [Kwestia komentatora (Yi Sang) [announcer_enemy_destroy_6_1]] 가지 하나가 맥없이 꺾이는 구료.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_destroy_6_1].dlg
   limit: do 120 znaków
   EN: So a branch is snapped.
   PL: Gałąź jedna łamie się bezwładnie.
215. [Kwestia komentatora (Yi Sang) [announcer_enemy_destroy_6_2]] 기어코 나뭇가지는 부러지고 말았소. 저런 것으로는 나비 하나의 체중도 견디지 못했겠지.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_enemy_destroy_6_2].dlg
   limit: do 140 znaków
   EN: The branch has broken in the end. It will not be able to withstand the weight of a butterfly in that state.
   PL: Gałąź w końcu pękła. Taka nie udźwignęłaby nawet ciężaru motyla.
216. [Kwestia komentatora (Yi Sang) [announcer_round_takebigdmg_6_1]] 꽤 강한 충격이었소. 나의 벗들은 괜찮은가?
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_round_takebigdmg_6_1].dlg
   limit: do 120 znaków
   EN: That was a rather strong impact. Are my companions sound?
   PL: Cios był nader silny. Czy moim przyjaciołom nic nie jest?
217. [Kwestia komentatora (Yi Sang) [announcer_round_takebigdmg_6_2]] 이번 한 합은 치명적이었소… 두 번의 기회는 없을 것이오, 관리자.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_round_takebigdmg_6_2].dlg
   limit: do 120 znaków
   EN: This exchange was fatal... I fear there will not be a second chance, manager.
   PL: To starcie było zabójcze… Drugiej szansy nie będzie, Kierowniku.
218. [Kwestia komentatora (Yi Sang) [announcer_round_givebigdmg_6_1]] 훌륭하오. 이외 특별히 첨언할 이유도 없군.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_round_givebigdmg_6_1].dlg
   limit: do 120 znaków
   EN: Excellent. I have no reason to add any more words.
   PL: Wspaniale. Nie widzę powodu, by cokolwiek dodawać.
219. [Kwestia komentatora (Yi Sang) [announcer_round_givebigdmg_6_2]] 최고의 선택이었소, 관리자.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_round_givebigdmg_6_2].dlg
   limit: do 120 znaków
   EN: That was a choice most ideal, manager.
   PL: Najlepszy możliwy wybór, Kierowniku.
220. [Kwestia komentatora (Yi Sang) [announcer_multikillenemy_6_1]] 그저, 한 번 휘둘러 모두 쓸어버렸구료.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_multikillenemy_6_1].dlg
   limit: do 120 znaków
   EN: With ease, you have swept all opposition off with a single swing.
   PL: Ot, jednym zamachem zmiótł wszystkich.
221. [Kwestia komentatora (Yi Sang) [announcer_equip_6_1]] …이상이오.
   źródło: BattleAnnouncerDlg/Announcer_Yisang_6.json :: dataList[id=announcer_equip_6_1].dlg
   limit: do 120 znaków
   EN: ...It is I, Yi Sang.
   PL: …To cały Yi Sang.

## Komentator bitwy [7]: Effie/Saude (에피/소드)
- ID komentatora: `7` · pliki kwestii: BattleAnnouncerDlg/Announcer_EpiSode_7.json

222. [Komentator [7] — nazwa] 에피/소드
   źródło: Announcer.json :: dataList[id=7].name
   limit: do 40 znaków
   EN: Effie/Saude
   PL: Effie/Saude
223. [Kwestia komentatora (Effie/Saude) [announcer_cheer_7_1]] 오케이, 작전 지역 진입 확인했어. 네, 입감 양호합니다.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_cheer_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Okay, they're in the operation zone.\n- Transmission acknowledged.
   PL: - Dobra, potwierdzam wejście w strefę operacji.\n- Tak, odbiór czysty.
224. [Kwestia komentatora (Effie/Saude) [announcer_cheer_7_2]] 부상 없이 나오는게 최고야, 알지? 아, 당신들은 상관없을지도요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_cheer_7_2].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Let's make this operation an injury-free one, okay?\n- Oh, that might be a foregone conclusion for them.
   PL: - Najlepiej wyjść bez obrażeń, wiecie?\n- Ach, państwu to chyba bez różnicy.
225. [Kwestia komentatora (Effie/Saude) [announcer_specialcheer_7_1]] 손실이 너무 컸어요. 부상자 치료라도 해야 할텐데요. 저기… 설마 다 죽으려고 싸우는 건 아니지?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_specialcheer_7_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Your losses are too great. You should consider applying first aid to your injured.\n- They're... not fighting to their deaths, right?
   PL: - Straty są zbyt duże. Należałoby przynajmniej opatrzyć rannych.\n- Słuchajcie… chyba nie walczycie po to, żeby wszyscy zginęli?
226. [Kwestia komentatora (Effie/Saude) [announcer_specialcheer_7_2]] 아, 들려? 너희 부상 인원이 너무 많은 것 같은데… 그러게요, 작전 수행 능력을 유지 할 수 있을 지 의문이네요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_specialcheer_7_2].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ah, please acknowledge. Too many of your team are injured...\n- Yeah. They won't maintain their full operational capability if they keep going like this.
   PL: - Ej, słyszycie? Chyba macie za dużo rannych…\n- No właśnie. Wątpliwe, czy państwo utrzymają zdolność bojową.
227. [Kwestia komentatora (Effie/Saude) [announcer_enemy_break_7_1]] 적 중에 정신 못 차리는 녀석이 있네~ 처리해볼까요? 인도적인 조치는… 필요 없을 거예요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_break_7_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Look, a staggered enemy over there~ \n- Let's take 'em out. No humanitarian methods... necessary.
   PL: - Jeden wróg tam się słania~\n- Zajmiemy się nim? Środki humanitarne… raczej zbędne.
228. [Kwestia komentatora (Effie/Saude) [announcer_ally_break_7_1]] 너희 중에 부상 인원이 생긴 것 같은데? 공세에서 벗어날 수 있게 적의 주의를 분산시켜보죠.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_ally_break_7_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - You've got a wounded ally.\n- Let's try to distract the enemies and divert their attention elsewhere.
   PL: - Macie chyba rannego?\n- Spróbujmy rozproszyć uwagę wroga, żeby mógł wyjść spod ostrzału.
229. [Kwestia komentatora (Effie/Saude) [announcer_killenemy_7_1]] 타겟 무력화 확인. 공적을 인사과에 보고해두겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_killenemy_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Target neutralized.\n- We will report this performance to the HR department.
   PL: - Cel zneutralizowany.\n- Zasługi zgłosimy do działu kadr.
230. [Kwestia komentatora (Effie/Saude) [announcer_ally_dead_7_1]] 아군 사상자가 누적되는 건 좋지 않은 징조네요… 다시 살아난다고 너무 해이해지지 말라니까.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_ally_dead_7_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Too many allied casualties. That's not good...\n- Quit dying just because you can come back from it, okay?
   PL: - Rosnące straty własne to zły znak…\n- Mówiłem, nie rozleniwiajcie się tylko dlatego, że wracacie do życia.
231. [Kwestia komentatora (Effie/Saude) [announcer_enemy_adv_7_1]] 지금 쓸모 없이 힘만 빼는 걸 수도 있어… 적 위협 평가를 다시 실시해야겠네요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_adv_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Maybe you're just wasting your time against them...\n- They'll require a new threat eval.
   PL: - Może tylko na darmo tracicie siły…\n- Trzeba będzie ponownie ocenić zagrożenie ze strony wroga.
232. [Kwestia komentatora (Effie/Saude) [announcer_ally_advex_7_1]] 지금은 기세를 다시 잡았군요. 뭐… 위기에 강하다, 그런 거야?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_ally_advex_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - We're on the offensive again.\n- I guess urgency really is a good motivator.
   PL: - Znów przejęliście inicjatywę.\n- No… Najlepiej wam idzie pod ścianą, co?
233. [Kwestia komentatora (Effie/Saude) [announcer_danger_7_1]] 이번 공격이 최대의 기회이자 최후의 한 수가 될 거예요. 집중해. 항상 마지막에 방심해서 죽는 놈들 많이 봤어.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_danger_7_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This offensive will be our greatest and final chance.\n- Focus. I've seen too many people bite it because they relaxed too soon.
   PL: - Ten atak to największa szansa i zarazem ostatni ruch.\n- Skupcie się. Widziałem wielu, co zginęli, bo na koniec się rozluźnili.
234. [Kwestia komentatora (Effie/Saude) [announcer_enemy_specialskill_7_1]] 위협 경보, 위협 경보! 소드, 기억나? 저격수한테 머리통이 조준당하고 있을 때 딱 이랬는데.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_specialskill_7_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Incoming threat! I repeat, incoming threat!\n- Remember, Saude? This brings me back to the time when a sniper had their sights right on my forehead.
   PL: - Alarm, alarm! Zagrożenie!\n- Saude, pamiętasz? Dokładnie tak było, kiedy snajper brał mnie na muszkę.
235. [Kwestia komentatora (Effie/Saude) [announcer_enemy_specialgimmick_7_1]] 뭐야… 레이더에 뭐가 잡히는데? 네, 분위기가 이상하네요. 현장 쪽에서 주의깊게 관찰해주세요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_specialgimmick_7_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wait... We got something on the radar.\n- Yeah, it's a bit odd... Ground units, pay close attention to the evolving situation.
   PL: - Co jest… Coś mamy na radarze?\n- Tak, atmosfera jest dziwna. Proszę uważnie obserwować sytuację na miejscu.
236. [Kwestia komentatora (Effie/Saude) [announcer_advatk_physical_7_1]] 공격 능력 평가… 양호! 어우~ 제대로 꽂혔는데?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_advatk_physical_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Attack effectiveness evaluation... Positive!\n- Hot damn, right on target!
   PL: - Ocena skuteczności ataku… pozytywna!\n- No, no~ Ale weszło!
237. [Kwestia komentatora (Effie/Saude) [announcer_disadvatk_physical_7_1]] 공격 능력 평가… 관불… 흠… 그 놈한테는 다른 공격 방법을 연구해야할 것 같은데.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_disadvatk_physical_7_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Attack effectiveness evaluation... Negative.\n- Hm, we're going to have to work out a different strategy for this one.
   PL: - Ocena skuteczności ataku… niezadowal… hm…\n- Na tego trzeba będzie wymyślić inny sposób.
238. [Kwestia komentatora (Effie/Saude) [announcer_advatk_attr_7_1]] 전술의 승리네요. 오? 대단한 지휘인데? 관리자가 아니라 지휘관이었던 거 아냐?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_advatk_attr_7_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - A victory in tactics.\n- Oh, that was a pretty good maneuver. What are you, a Manager or a Commander?
   PL: - Zwycięstwo taktyki.\n- Oho? Niezłe dowodzenie. Ty jesteś Kierownik czy dowódca?
239. [Kwestia komentatora (Effie/Saude) [announcer_disadvatk_attr_7_1]] 전술적으로 불리한 판단일텐데요… 뭐… 항상 정답일 수는 없잖아? 완벽한 우리랑은 다르니까.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_disadvatk_attr_7_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That seems... strategically disadvantageous.\n- Well, they can't always get everything right. Unlike we do, that is.
   PL: - To chyba taktycznie niekorzystna decyzja…\n- No… nie da się mieć zawsze racji, nie? Nie każdy jest doskonały jak my.
240. [Kwestia komentatora (Effie/Saude) [announcer_enemy_specialbuff_7_1]] 갑자기 저 놈들 힘이 솟는데… 뭔가 사기를 진작시키는 행동을 한 것 같네요. 파악 후 공격이 필요하답니다.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_specialbuff_7_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wait, they're powering up...\n- It appears that something has raised their morale. Evaluate their capabilities before going in.
   PL: - Nagle tamci nabrali sił…\n- Wygląda na to, że coś podniosło im morale. Najpierw rozpoznanie, potem atak, o tak.
241. [Kwestia komentatora (Effie/Saude) [announcer_enemy_specialdebuff_7_1]] 뭐가 뜻대로 안됐나봐. 기만 전술이 잘 먹혀든 모양이네요. 이제 각개격파만 남았군요?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_specialdebuff_7_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Something didn't work out for them.\n- Looks like our deception worked. Time to divide and conquer.
   PL: - Coś im nie wyszło.\n- Podstęp chyba zadziałał. Zostaje tylko rozbić ich po kolei, prawda?
242. [Kwestia komentatora (Effie/Saude) [announcer_ally_specialbuff_7_1]] 오호, 너네 분위기 완전 좋다. 무전기 너머로도 느껴져. 네, 이번 공격은 꽤 효과적일 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_ally_specialbuff_7_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oho, you guys are on a roll. I can feel the heat through the microphone.\n- Yes. This attack will be effective, should it connect.
   PL: - Oho, ale macie świetną atmosferę. Czuć ją nawet przez radio.\n- Tak, ten atak powinien być całkiem skuteczny.
243. [Kwestia komentatora (Effie/Saude) [announcer_ally_specialdebuff_7_1]] 적이 저희를 향해서 무언가를 했군요. 음… 관리자, 분위기라도 띄워야 하지 않겠어?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_ally_specialdebuff_7_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They did... <i>something</i> against our allies.\n- Hm... Manager, you better do something to alleviate that.
   PL: - Wróg coś nam zrobił.\n- Hm… Kierowniku, może byś podniósł ich na duchu?
244. [Kwestia komentatora (Effie/Saude) [announcer_enemy_destroy_7_1]] 와, 아주 박살이 났는걸? 일개 부위가 떨어져 나갔네요! 굿 힛.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_destroy_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh wow, you absolutely destroyed it!\n- A part of it has been broken off. Nice shot.
   PL: - Ło, ale to rozwalone! Cała część odpadła!\n- Good hit.
245. [Kwestia komentatora (Effie/Saude) [announcer_enemy_destroy_7_2]] 사후 보고. 부위 하나의 결손이 관측되네요. 그것도 아주 제대로 말이야.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_enemy_destroy_7_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Postmortem report. A broken part observed.\n- Completely broken, I might add.
   PL: - Raport po fakcie. Odnotowuje się brak jednej części.\n- I to porządnie odpadła.
246. [Kwestia komentatora (Effie/Saude) [announcer_round_takebigdmg_7_1]] 어우, 폭격이라도 있었던 거야? 전방위적인 피해입니다! 우선 엄폐를!
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_round_takebigdmg_7_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Woah, did someone carpet-bomb the area?\n- Our allies suffered a crushing blow! Take cover, now!
   PL: - Uu, był nalot czy co?\n- Straty na całej linii! Najpierw do ukrycia!
247. [Kwestia komentatora (Effie/Saude) [announcer_round_takebigdmg_7_2]] 방금 습격으로 피해가 이만저만이 아니네요… 전력을 다시 정비해보는 게 좋겠는데.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_round_takebigdmg_7_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That attack did a number on us...\n- Let's fall back and regroup for now.
   PL: - Ten atak narobił nam niemałych strat…\n- Lepiej przegrupować siły.
248. [Kwestia komentatora (Effie/Saude) [announcer_round_givebigdmg_7_1]] 치명적인 한 방이였어! 거의 진압되겠는걸요? 맞아, 여기까지 다 울리지 않았어?
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_round_givebigdmg_7_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Direct hit!\n- This battle's almost ours, right?\n- Yeah, we could hear the strike from all the way here.
   PL: - Zabójczy cios!\n- Wróg prawie stłumiony, prawda?\n- No, nawet tu było słychać!
249. [Kwestia komentatora (Effie/Saude) [announcer_round_givebigdmg_7_2]] 휴~ 내가 있는 곳까지 흔들리던데? 네, 완벽한 돌입이었어요.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_round_givebigdmg_7_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Whew~ I can feel the ground rumble from all the way over here.\n- Yeah, perfect entry.
   PL: - Uff~ Aż u mnie zatrzęsło!\n- Tak, idealne wejście.
250. [Kwestia komentatora (Effie/Saude) [announcer_multikillenemy_7_1]] 적, 다수 사상 확인. 융단 폭격 같았어~
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_multikillenemy_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Several hostile casualties identified.\n- That really was a total obliteration~
   PL: - Liczne straty wroga potwierdzone.\n- Jak dywanowy nalot~
251. [Kwestia komentatora (Effie/Saude) [announcer_equip_7_1]] 아아~ 여기는, 소드, 그리고 에피. 이번 작전의 상황전파는 저희가 맡는답니다.
   źródło: BattleAnnouncerDlg/Announcer_EpiSode_7.json :: dataList[id=announcer_equip_7_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ah, acknowledge. This is Saude. \n- And Effie.\n- We'll be in charge of mission command.
   PL: - Halo, halo~ tu Saude,\n- i Effie.\n- Meldunki z tej operacji przekazujemy my, o tak.

## Komentator bitwy [8]: Ishmael (이스마엘)
- ID komentatora: `8` · pliki kwestii: BattleAnnouncerDlg/Announcer_Ishmael_8.json

252. [Komentator [8] — nazwa] 이스마엘
   źródło: Announcer.json :: dataList[id=8].name
   limit: do 40 znaków
   EN: Ishmael
   PL: Ishmael
253. [Kwestia komentatora (Ishmael) [announcer_cheer_8_1]] 자, 맞서보죠. 우리들에게 이깟 파도, 별 것도 아니잖아요?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_cheer_8_1].dlg
   limit: do 120 znaków
   EN: Right, let's face it head-on. We can handle this little ripple!
   PL: No dobrze, zmierzmy się z tym. Taka fala to dla nas nic, prawda?
254. [Kwestia komentatora (Ishmael) [announcer_cheer_8_2]] 이만하면 순항이죠. 바람도 딱 좋네.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_cheer_8_2].dlg
   limit: do 120 znaków
   EN: I'd say we're smooth-sailing. Gentle winds, too.
   PL: Płyniemy jak po maśle. I wiatr w sam raz.
255. [Kwestia komentatora (Ishmael) [announcer_specialcheer_8_1]] 와, 이러다가 죄다 박살나겠어요. 이거 계속 가는 게 맞나요?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_specialcheer_8_1].dlg
   limit: do 120 znaków
   EN: Woah, we're getting destroyed. Are you sure that this is a good plan?
   PL: Ojej, przecież zaraz wszystkich rozniesie w drzazgi. Na pewno płyniemy dalej?
256. [Kwestia komentatora (Ishmael) [announcer_specialcheer_8_2]] 음… 뭐, 제가 결정할 일은 아니지만, 배를 돌리는 편이 나아 보이는데요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_specialcheer_8_2].dlg
   limit: do 120 znaków
   EN: Um... I know it's not my place to speak, but I think we better turn the ship around.
   PL: Hm… Cóż, to nie moja decyzja, ale chyba lepiej zawrócić statek.
257. [Kwestia komentatora (Ishmael) [announcer_enemy_break_8_1]] 저 부표처럼 흔들리는 놈이 제1 사냥감이겠네요. 가서 끝장내죠?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_break_8_1].dlg
   limit: do 140 znaków
   EN: That one right there, swaying like a buoy in a storm. That's our number-one target.... Let's finish it.
   PL: Ten, co się kiwa jak boja, będzie pierwszą zdobyczą. Dobijemy go?
258. [Kwestia komentatora (Ishmael) [announcer_ally_break_8_1]] 이런… 동료들 상태에 신경 좀 쓰셔야할 것 같은데요, 관리자 님.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_ally_break_8_1].dlg
   limit: do 120 znaków
   EN: Oh... Some of our allies need attention, manager.
   PL: No pięknie… Powinien pan trochę bardziej pilnować stanu załogi, Kierowniku.
259. [Kwestia komentatora (Ishmael) [announcer_killenemy_8_1]] 사냥이 성공적이었네요. 이 흐름대로 사냥을 끝내러 가보죠.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_killenemy_8_1].dlg
   limit: do 120 znaków
   EN: That was a successful hunt. Let's press the offensive and finish this hunt.
   PL: Udane polowanie. Idźmy za ciosem i kończmy łowy.
260. [Kwestia komentatora (Ishmael) [announcer_ally_dead_8_1]] 하아… 시계, 돌리셔야겠어요. 관리자 님.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_ally_dead_8_1].dlg
   limit: do 120 znaków
   EN: Haah... Manager, it's time to turn the clock.
   PL: Haa… Musi pan nakręcić zegar, Kierowniku.
261. [Kwestia komentatora (Ishmael) [announcer_enemy_adv_8_1]] 이대로 가면 난파예요. 알아들어요?!
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_adv_8_1].dlg
   limit: do 120 znaków
   EN: We'll all keel over if we keep going like this! Do you understand?
   PL: Jak tak dalej pójdzie, rozbijemy się. Rozumie pan?!
262. [Kwestia komentatora (Ishmael) [announcer_ally_advex_8_1]] 하, 참. 이런 상황인데도 어떻게 어떻게 끝이 보이네요… 조금만 더 해보죠.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_ally_advex_8_1].dlg
   limit: do 120 znaków
   EN: Hah. Wow. Looks like we're going to make it, somehow... Let's keep pushing.
   PL: Ha, no proszę. Nawet w takiej sytuacji jakoś widać koniec… Jeszcze trochę.
263. [Kwestia komentatora (Ishmael) [announcer_danger_8_1]] 마지막 기회예요. 생각 잘 하세요… 후회하지 않게.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_danger_8_1].dlg
   limit: do 120 znaków
   EN: Last chance. Think carefully... Don't do something you'll regret.
   PL: To ostatnia szansa. Proszę się dobrze zastanowić… żeby potem nie żałować.
264. [Kwestia komentatora (Ishmael) [announcer_enemy_specialskill_8_1]] 지면이 흔들거려요… 마치 파도가 치기 직전에 힘이 뭉치는 것 처럼…
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_specialskill_8_1].dlg
   limit: do 120 znaków
   EN: The earth is shaking... Like Waves gathering strength before crashing...
   PL: Grunt się kołysze… jak woda, kiedy fala zbiera siłę przed uderzeniem…
265. [Kwestia komentatora (Ishmael) [announcer_enemy_specialgimmick_8_1]] 파도가 밀려올 것만 같은… 그런 냄새가 나요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_specialgimmick_8_1].dlg
   limit: do 120 znaków
   EN: This smells just like... before the Waves hit.
   PL: Pachnie… jakby miała nadejść fala.
266. [Kwestia komentatora (Ishmael) [announcer_advatk_physical_8_1]] 효과적이네요. 이 방식을 기억하는게 좋겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_advatk_physical_8_1].dlg
   limit: do 120 znaków
   EN: That was effective. Let's try to remember what worked.
   PL: Skuteczne. Warto zapamiętać ten sposób.
267. [Kwestia komentatora (Ishmael) [announcer_disadvatk_physical_8_1]] …아니, 그… 음. 말을 아끼죠…
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_disadvatk_physical_8_1].dlg
   limit: do 120 znaków
   EN: ... Look, that was... Um. Nevermind...
   PL: …No, to… hm. Przemilczę…
268. [Kwestia komentatora (Ishmael) [announcer_advatk_attr_8_1]] 놀라운 명령이네요…! 적을 완벽히 파악하고 있으신 거군요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_advatk_attr_8_1].dlg
   limit: do 120 znaków
   EN: A perfect command...! You're reading your enemy like an open book.
   PL: Zdumiewający rozkaz…! Widać, że ma pan wroga w małym palcu.
269. [Kwestia komentatora (Ishmael) [announcer_disadvatk_attr_8_1]] 음… 이렇게 하신 이유가 있으셨겠지만, 당장에 납득이 가지는 않네요…
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_disadvatk_attr_8_1].dlg
   limit: do 120 znaków
   EN: Um... I'm sure you have your reasons, but I'm not sure what they could possibly be...
   PL: Hm… Na pewno miał pan powód, ale na razie trudno mi to pojąć…
270. [Kwestia komentatora (Ishmael) [announcer_enemy_specialbuff_8_1]] 저것들… 상당히 즐거워 보이는데요. 뭔가 기운을 내게 하는 걸 먹었을 지도 몰라요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_specialbuff_8_1].dlg
   limit: do 120 znaków
   EN: They look... pretty lively. Maybe they had something to reinvigorate them.
   PL: Tamci… coś bardzo się cieszą. Może zjedli coś, co dodaje sił.
271. [Kwestia komentatora (Ishmael) [announcer_enemy_specialdebuff_8_1]] …훗. 저것들 좀 보세요. 고약한 먹물이라도 뒤집어 쓴 것 같은 얼굴이네요. 잘 먹혔나봐요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_specialdebuff_8_1].dlg
   limit: do 120 znaków
   EN: ... Heh, look at their faces. It's like something showered them in putrid ink. Good work.
   PL: …Hm. Proszę na nich spojrzeć. Mają miny, jakby oblano ich cuchnącym atramentem. Chyba podziałało.
272. [Kwestia komentatora (Ishmael) [announcer_ally_specialbuff_8_1]] 다들 힘이 솟는 것 같네요. 지금 달려들면 딱 좋겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_ally_specialbuff_8_1].dlg
   limit: do 120 znaków
   EN: Everyone looks energized. Let's go get 'em now.
   PL: Wszyscy nabrali sił. To idealny moment, żeby ruszyć.
273. [Kwestia komentatora (Ishmael) [announcer_ally_specialdebuff_8_1]] 음… 저것들이 뭔가 한 것 같네요. 다들 얼굴이 썩은 동태마냥… 흠, 이번엔 방어적으로 가시죠.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_ally_specialdebuff_8_1].dlg
   limit: do 160 znaków
   EN: Hm... I don't know what they've done, but everyone's got a rotten look on their... hm. Let's play it defensively for a bit.
   PL: Hm… Tamci chyba coś zrobili. Wszyscy mają miny jak śnięte ryby… Tym razem grajmy defensywnie.
274. [Kwestia komentatora (Ishmael) [announcer_enemy_destroy_8_1]] 부위 파괴! 돛대를 부러트리는 것 만큼 중요한 한 방이었어요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_destroy_8_1].dlg
   limit: do 120 znaków
   EN: Part broken! Good work. That was like breaking the mast of a ship.
   PL: Zniszczenie części! Cios równie ważny jak złamanie masztu.
275. [Kwestia komentatora (Ishmael) [announcer_enemy_destroy_8_2]] 아까 작살내놓은 부위 덕분에 한층 더 수월해질 것 같네요, 관리자 님.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_enemy_destroy_8_2].dlg
   limit: do 120 znaków
   EN: Things will get slightly easier, now that you've broken a part.
   PL: Dzięki tej rozbitej części pójdzie nam dużo łatwiej, Kierowniku.
276. [Kwestia komentatora (Ishmael) [announcer_round_takebigdmg_8_1]] 으…! 생각보다 너무 거센데요?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_round_takebigdmg_8_1].dlg
   limit: do 120 znaków
   EN: Agh...! That was rougher than I expected.
   PL: Ugh…! Mocniejsze, niż myślałam!
277. [Kwestia komentatora (Ishmael) [announcer_round_takebigdmg_8_2]] 방금 파도가 너무 거칠었던 탓에 치명상을 입은 동료가 생긴 것 같아요. 확인해 보시는게 좋겠는데…
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_round_takebigdmg_8_2].dlg
   limit: do 130 znaków
   EN: The Waves just now left one of our allies critically injured. You should do something about that...
   PL: Ta fala była zbyt gwałtowna, ktoś z załogi chyba odniósł śmiertelne rany. Lepiej to sprawdzić…
278. [Kwestia komentatora (Ishmael) [announcer_round_givebigdmg_8_1]] 오…!  아, 이런… 으흠. 아무튼 놀라운 한 방이네요.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_round_givebigdmg_8_1].dlg
   limit: do 120 znaków
   EN: Ooh...! Oh, um... Ahem. Wonderful strike.
   PL: Och…! Ach, to znaczy… ehem. W każdym razie zdumiewający cios.
279. [Kwestia komentatora (Ishmael) [announcer_round_givebigdmg_8_2]] 방금 전투는 좀 인상 깊었어요. 어떤 고래도 거뜬히 잡을 것 같은 투지였는데요?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_round_givebigdmg_8_2].dlg
   limit: do 120 znaków
   EN: That was some impressive battle prowess. At this rate, no Whale would be out of our reach.
   PL: Ta walka zrobiła na mnie wrażenie. Z takim zapałem złowiłoby się każdego wieloryba.
280. [Kwestia komentatora (Ishmael) [announcer_multikillenemy_8_1]] 일격에… 저렇게나…?
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_multikillenemy_8_1].dlg
   limit: do 120 znaków
   EN: All that... from a single strike...?
   PL: Jednym ciosem… aż tylu…?
281. [Kwestia komentatora (Ishmael) [announcer_equip_8_1]] 일 끝난지 얼마나 됐다고 이런 걸 시켜요…? 뭐, 모험의 항해사가 싫은 건 아니지만.
   źródło: BattleAnnouncerDlg/Announcer_Ishmael_8.json :: dataList[id=announcer_equip_8_1].dlg
   limit: do 140 znaków
   EN: Really, now? So soon after work...? Well, it's not like I hate being the navigator of an adventure, though.
   PL: Ledwo skończyłam pracę, a już mi każą robić takie rzeczy…? Cóż, nie mam nic przeciwko byciu nawigatorką przygody.

## Komentator bitwy [9]: Yuri (유리)
- ID komentatora: `9` · pliki kwestii: BattleAnnouncerDlg/Announcer_Yuri_9.json

282. [Komentator [9] — nazwa] 유리
   źródło: Announcer.json :: dataList[id=9].name
   limit: do 40 znaków
   EN: Yuri
   PL: Yuri
283. [Kwestia komentatora (Yuri) [announcer_cheer_9_1]] 여기다가 말하면 녹음되는 건가요…? 아, 힘내세요!
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_cheer_9_1].dlg
   limit: do 120 znaków
   EN: Is the recorder on? Do I speak through here...? Oh, good luck!
   PL: Jak się tu mówi, to się nagrywa…? Ach, powodzenia!
284. [Kwestia komentatora (Yuri) [announcer_cheer_9_2]] 제가 도움이 될지는 모르겠지만… 노력해보겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_cheer_9_2].dlg
   limit: do 120 znaków
   EN: I don't know how much help I will be... but I'll try my best.
   PL: Nie wiem, czy się do czegoś przydam… ale postaram się.
285. [Kwestia komentatora (Yuri) [announcer_specialcheer_9_1]] 괜찮으세요…? 그 공격에 많이들 다치신 것 같은데요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_specialcheer_9_1].dlg
   limit: do 120 znaków
   EN: Are you guys okay...? That attack seemed painful...
   PL: Wszystko w porządku…? Chyba wielu z państwa mocno ucierpiało od tego ataku…
286. [Kwestia komentatora (Yuri) [announcer_specialcheer_9_2]] 으… 여러분들, 많이 다치신 것 같아요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_specialcheer_9_2].dlg
   limit: do 120 znaków
   EN: Oh no... You guys look pretty hurt...
   PL: Uch… Chyba bardzo państwo ucierpieli…
287. [Kwestia komentatora (Yuri) [announcer_enemy_break_9_1]] 저기, 저 개체부터 처리하면 편할 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_break_9_1].dlg
   limit: do 120 znaków
   EN: That entity over there, let's take that one out first.
   PL: Tam, ten obiekt. Najlepiej zająć się nim najpierw.
288. [Kwestia komentatora (Yuri) [announcer_ally_break_9_1]] 조심하셔야 해요… 정신이나 몸이 다친 동료들은 어떻게 바뀔지 모르니까요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_ally_break_9_1].dlg
   limit: do 140 znaków
   EN: Be careful... People with damaged minds or bodies, even if they're your friends, are unpredictable...
   PL: Trzeba uważać… Nie wiadomo, co się stanie z kimś, kto ucierpiał na ciele albo na umyśle…
289. [Kwestia komentatora (Yuri) [announcer_killenemy_9_1]] 조금씩 나아가고 있네요. 계속 힘내주세요…!
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_killenemy_9_1].dlg
   limit: do 120 znaków
   EN: You're doing it. Don't give up...!
   PL: Powoli idziemy do przodu. Proszę się nie poddawać…!
290. [Kwestia komentatora (Yuri) [announcer_ally_dead_9_1]] 다, 단테 님… 정말 살려내실 수 있는 거죠…?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_ally_dead_9_1].dlg
   limit: do 120 znaków
   EN: D-Dante, you can bring them back... right?
   PL: P-panie Dante… naprawdę może pan go wskrzesić…?
291. [Kwestia komentatora (Yuri) [announcer_enemy_adv_9_1]] 총체적 난국이예요… 머릿 속에서… 또 경보가 울리는 것 같아…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_adv_9_1].dlg
   limit: do 120 znaków
   EN: This is a mess... It's like I can... almost hear the sirens again...
   PL: Kompletna katastrofa… W głowie… znowu słyszę alarm…
292. [Kwestia komentatora (Yuri) [announcer_ally_advex_9_1]] 상황이 좋다고 할 수는 없지만… 여러분은 하실 수 있을 거예요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_ally_advex_9_1].dlg
   limit: do 120 znaków
   EN: The situation isn't ideal... But I know you guys can do it!
   PL: Sytuacja nie jest dobra… ale państwo na pewno dadzą radę.
293. [Kwestia komentatora (Yuri) [announcer_danger_9_1]] 지금이 집중할 때예요. 마지막까지, 직면해주세요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_danger_9_1].dlg
   limit: do 120 znaków
   EN: You have to focus now. Face it, to the end.
   PL: Teraz trzeba się skupić. Proszę stawić temu czoło, do samego końca.
294. [Kwestia komentatora (Yuri) [announcer_enemy_specialskill_9_1]] 곧 위험한 공격이 찾아올 거예요…! 대처하실 수 있죠?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_specialskill_9_1].dlg
   limit: do 120 znaków
   EN: A powerful attack incoming...! You guys got this, right?
   PL: Zaraz nadejdzie groźny atak…! Poradzą sobie państwo, prawda?
295. [Kwestia komentatora (Yuri) [announcer_enemy_specialgimmick_9_1]] 입에서 갑자기 쓴 맛이… 위험한 일이 있을 때마다 이랬는데…?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_specialgimmick_9_1].dlg
   limit: do 120 znaków
   EN: A bitter taste in my mouth... It always happens right before imminent danger...?!
   PL: Nagle gorzko mi w ustach… Tak było zawsze, kiedy zbliżało się niebezpieczeństwo…?
296. [Kwestia komentatora (Yuri) [announcer_advatk_physical_9_1]] 칼날이 잘 드네요… 아마 그 공격이 약점이었겠죠?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_advatk_physical_9_1].dlg
   limit: do 120 znaków
   EN: That's a sharp blade. I'm guessing that's their weakness, huh?
   PL: Ostrze dobrze tnie… Ten atak to chyba był jego słaby punkt?
297. [Kwestia komentatora (Yuri) [announcer_disadvatk_physical_9_1]] 아… 그 공격은 적합하진 않아보이네요. 관리법에 적어둬야…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_disadvatk_physical_9_1].dlg
   limit: do 120 znaków
   EN: Oh... That didn't work so well. I'll have to write it down in the management logs...
   PL: Ach… Ten atak raczej się nie sprawdza. Trzeba to wpisać do protokołu…
298. [Kwestia komentatora (Yuri) [announcer_advatk_attr_9_1]] 적합한 관리법이었어요. 다행이예요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_advatk_attr_9_1].dlg
   limit: do 120 znaków
   EN: Good management work. What a relief.
   PL: Właściwy sposób postępowania. Co za ulga.
299. [Kwestia komentatora (Yuri) [announcer_disadvatk_attr_9_1]] 그 개체는 다른 방법이 적절하지 않았을까요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_disadvatk_attr_9_1].dlg
   limit: do 120 znaków
   EN: Maybe a different method would've worked better against that entity...
   PL: Na ten obiekt lepszy byłby chyba inny sposób…
300. [Kwestia komentatora (Yuri) [announcer_enemy_specialbuff_9_1]] 적 개체가 기세등등해보여요. 조금 주의하면서 해보는게 좋을 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_specialbuff_9_1].dlg
   limit: do 120 znaków
   EN: The hostile entity is getting revved up. Let's try to approach this carefully.
   PL: Obiekt wrogi wygląda na pewny siebie. Lepiej działać trochę ostrożniej.
301. [Kwestia komentatora (Yuri) [announcer_enemy_specialdebuff_9_1]] 앗, 저것들이 뭔가 기운이 없어요! 기회가 온 걸까요?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_specialdebuff_9_1].dlg
   limit: do 120 znaków
   EN: Huh?! Looks like they're weakened...! Is this our chance?
   PL: Och, coś opadli z sił! Czy to nasza szansa?
302. [Kwestia komentatora (Yuri) [announcer_ally_specialbuff_9_1]] 여러분들, 기분이 좋아보이시네요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_ally_specialbuff_9_1].dlg
   limit: do 120 znaków
   EN: Hey, you guys are in high spirits.
   PL: Wszyscy wyglądają na zadowolonych.
303. [Kwestia komentatora (Yuri) [announcer_ally_specialdebuff_9_1]] 단테 님… 수감자 분들에게 잠시 휴식을 권유해 보는 건 어떨까요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_ally_specialdebuff_9_1].dlg
   limit: do 120 znaków
   EN: Dante... How about a quick break for the Sinners...?
   PL: Panie Dante… Może zaproponować Grzesznikom chwilę odpoczynku…
304. [Kwestia komentatora (Yuri) [announcer_enemy_destroy_9_1]] 부위 하나가 끊어졌네요! 이제 좀 수월해지겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_destroy_9_1].dlg
   limit: do 120 znaków
   EN: You guys broke off a part! Hopefully things will ease up a little now.
   PL: Jedna część odcięta! Teraz pójdzie łatwiej.
305. [Kwestia komentatora (Yuri) [announcer_enemy_destroy_9_2]] 결손 부위에 따른 관리법도 적어둬야 할텐데…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_enemy_destroy_9_2].dlg
   limit: do 120 znaków
   EN: I should record how to manage entities with missing parts...
   PL: Trzeba będzie też spisać postępowanie z obiektami bez części…
306. [Kwestia komentatora (Yuri) [announcer_round_takebigdmg_9_1]] 세상에…! 여러분들, 괜찮으세요?
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_round_takebigdmg_9_1].dlg
   limit: do 120 znaków
   EN: Oh no...! Are you okay, everyone?
   PL: Mój Boże…! Wszystko w porządku?
307. [Kwestia komentatora (Yuri) [announcer_round_takebigdmg_9_2]] 너무 강한 공격이었어요… 문제 없었으면 좋겠는데요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_round_takebigdmg_9_2].dlg
   limit: do 120 znaków
   EN: That was a really powerful attack... I hope everyone's okay...
   PL: To był bardzo silny atak… Oby nic się nie stało…
308. [Kwestia komentatora (Yuri) [announcer_round_givebigdmg_9_1]] 와! 방금 어떻게 하신 거죠? 깜짝 놀랐어요…!
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_round_givebigdmg_9_1].dlg
   limit: do 120 znaków
   EN: Woah! How did you do that? That totally caught me off guard...!
   PL: Ojej! Jak państwo to zrobili? Aż się przestraszyłam…!
309. [Kwestia komentatora (Yuri) [announcer_round_givebigdmg_9_2]] 아까 했던 공격 덕에 한결 수월해진 것 같아요… 좋네요!
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_round_givebigdmg_9_2].dlg
   limit: do 120 znaków
   EN: I think your earlier attack made things a bit easier... Nice!
   PL: Dzięki tamtemu atakowi chyba jest dużo łatwiej… Świetnie!
310. [Kwestia komentatora (Yuri) [announcer_multikillenemy_9_1]] 한 번에 이렇게나… 마치 마탄같네요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_multikillenemy_9_1].dlg
   limit: do 120 znaków
   EN: So many at once... Just like Der Freischütz...
   PL: Tylu naraz… Zupełnie jak Zaczarowana Kula…
311. [Kwestia komentatora (Yuri) [announcer_equip_9_1]] 유리… 예요. 갑자기 이런걸 시키시니 당황스럽네요…
   źródło: BattleAnnouncerDlg/Announcer_Yuri_9.json :: dataList[id=announcer_equip_9_1].dlg
   limit: do 120 znaków
   EN: Yuri... here. I didn't think they'd be asking me to do something like this...
   PL: Tu… Yuri. Trochę mnie zaskoczyło, że nagle każą mi coś takiego robić…

## Komentator bitwy [10]: Malkuth (말쿠트)
- ID komentatora: `10` · pliki kwestii: BattleAnnouncerDlg/Announcer_Malkuth_10.json

312. [Komentator [10] — nazwa] 말쿠트
   źródło: Announcer.json :: dataList[id=10].name
   limit: do 40 znaków
   EN: Malkuth
   PL: Malkuth
313. [Kwestia komentatora (Malkuth) [announcer_cheer_10_1]] 오늘도 즐거운 하루의 시작이네, 그렇지? …잠시만, 볼륨 좀 확인해볼게. 대답 소리가 잘 들리지 않아서.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_cheer_10_1].dlg
   limit: do 140 znaków
   EN: Another start to a joyful day, huh? ... Uh, gimme a sec to check the volume. I can't hear your response.
   PL: Kolejny radosny dzień się zaczyna, prawda? …Chwileczkę, sprawdzę głośność. Nie słyszę dobrze waszej odpowiedzi.
314. [Kwestia komentatora (Malkuth) [announcer_cheer_10_2]] 나만 믿고 다들 집중해줘! 도움이 될 수 있을 거야!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_cheer_10_2].dlg
   limit: do 120 znaków
   EN: Just focus on my voice, everyone! I'm here to help!
   PL: Zaufajcie mi i skupcie się! Na pewno się przydam!
315. [Kwestia komentatora (Malkuth) [announcer_specialcheer_10_1]] 상황이 좋지 않네. 다친 사람들이 많이 보여. 하지만 괜찮아. 지휘팀이라면 이 정도 쯤은 통제할 수 있잖아. 그렇지?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_specialcheer_10_1].dlg
   limit: do 190 znaków
   EN: It's not good... I'm seeing a lot of wounded people. But that's okay! Control Team is more than capable of handling something like this, right?
   PL: Niedobrze. Widzę wielu rannych. Ale spokojnie. Zespół Kontroli opanuje coś takiego, prawda?
316. [Kwestia komentatora (Malkuth) [announcer_specialcheer_10_2]] 아마 다들 힘들어 하고 있을 거야, 하지만 모든 직원은 목숨을 바쳐서라도 최선을 다하고 있을 거라고 믿어.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_specialcheer_10_2].dlg
   limit: do 190 znaków
   EN: I'm sure everyone's struggling. But I firmly believe that every employee here is willing to give their best, ready to give their lives for this!
   PL: Pewnie wszystkim jest ciężko, ale wierzę, że każdy pracownik daje z siebie wszystko, nawet za cenę życia.
317. [Kwestia komentatora (Malkuth) [announcer_enemy_break_10_1]] 제압개체가 비틀거리는 게 보이네. 아, 이대로 영영 움직이지 못하게 만들어보자!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_break_10_1].dlg
   limit: do 140 znaków
   EN: The suppression target is staggered. This is our opportunity to make sure it'll never move a finger again!
   PL: Widzę, że obiekt do stłumienia się chwieje. Och, zróbmy tak, żeby już nigdy się nie ruszył!
318. [Kwestia komentatora (Malkuth) [announcer_enemy_break_10_2]] 개체의 상태가 좋지 않아 보여. 이 틈을 파고들어서 완벽하게 제압시켜보자.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_break_10_2].dlg
   limit: do 120 znaków
   EN: The entity is struggling. Let's take this chance to suppress it completely!
   PL: Obiekt jest w kiepskim stanie. Wykorzystajmy tę lukę i stłumijmy go całkowicie.
319. [Kwestia komentatora (Malkuth) [announcer_ally_break_10_1]] 실수하는 건 괜찮아. 나도 자주 덜렁대서 수첩에 모든 걸 적어놓으며 다녔거든. 마음만 약해지지만 않으면 되는 거야.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_break_10_1].dlg
   limit: do 200 znaków
   EN: That's okay, mistakes happen all the time. I know I'm slower than others, so I used to write everything down on my notepad. Just don't lose your will.
   PL: Błędy to nic złego. Ja też często byłam roztrzepana, więc wszystko zapisywałam w notesie. Byle tylko nie upaść na duchu.
320. [Kwestia komentatora (Malkuth) [announcer_ally_break_10_2]] 혹시, 할 수 없다고 생각하는 직원이 보인다면… 나한테 말해줄래?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_break_10_2].dlg
   limit: do 120 znaków
   EN: If you see any employees saying that they can't take it anymore... Lemme know, okay?
   PL: Jeśli zobaczycie pracownika, który myśli, że nie da rady… powiecie mi?
321. [Kwestia komentatora (Malkuth) [announcer_killenemy_10_1]] 와, 성공했어! 보여? 개체가 더 이상 움직이지 않네. 이대로 남은 대상들도 전부 움직일 수 없게 만들어 보자.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_killenemy_10_1].dlg
   limit: do 140 znaków
   EN: Woah, we did it! Look, the entity's stopped moving. Let's permanently immobilize the other ones, too.
   PL: Och, udało się! Widzicie? Obiekt już się nie rusza. Unieruchommy tak samo wszystkie pozostałe cele.
322. [Kwestia komentatora (Malkuth) [announcer_ally_dead_10_1]] 직원 하나가 더 이상 움직이지 않아. 응? 다들 왜 그런 표정이야? 마음이 벌써 약해진 거야? 고작 이런 걸로?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_dead_10_1].dlg
   limit: do 200 znaków
   EN: One of the employees has stopped moving. Huh? What's with that look on everybody? Are we getting weak-willed employees already? Just because of this?
   PL: Jeden pracownik już się nie rusza. Hm? Czemu wszyscy macie takie miny? Już upadacie na duchu? Przez coś takiego?
323. [Kwestia komentatora (Malkuth) [announcer_enemy_adv_10_1]] 적들이 우세해. 며칠동안 합동 훈련을 계획해봐야겠네! 훈련을 하고 나면 다들… 많이 달라지더라고!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_adv_10_1].dlg
   limit: do 210 znaków
   EN: The enemies have the upper hand. Maybe we should have a co-department training session for a few days? Everyone uh... changes a lot after going through training!
   PL: Wróg ma przewagę. Trzeba będzie zaplanować kilkudniowe wspólne szkolenie! Po szkoleniu wszyscy… bardzo się zmieniają!
324. [Kwestia komentatora (Malkuth) [announcer_ally_adv_10_1]] 우리가 우세를 점하고 있어. 하지만 여기서 방심하면 안돼. 지휘팀이라면 완벽하고, 빈틈없이 모든 걸 끝마쳐야 하지 않겠어?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_adv_10_1].dlg
   limit: do 170 znaków
   EN: We have the upper hand. But let's not rest easy just yet. Control Team has to be perfect from start to finish, don't you agree?
   PL: Mamy przewagę. Ale nie wolno teraz osiadać na laurach. Zespół Kontroli musi wszystko zakończyć perfekcyjnie i bez luk, prawda?
325. [Kwestia komentatora (Malkuth) [announcer_danger_10_1]] 괜찮아, 여기 내 수첩에 모든 상황에 대해 어떻게 대처하면 좋을지 다 쓰여져 있어. 어쩌면 불가피한 희생이 나와야 할지도 모르겠다!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_danger_10_1].dlg
   limit: do 180 znaków
   EN: That's okay. My notebook here has instructions on what to do for all situations. Looks like we might have to make some necessary sacrifices!
   PL: Spokojnie, w moim notesie jest zapisane, jak postąpić w każdej sytuacji. Może trzeba będzie ponieść nieuniknione ofiary!
326. [Kwestia komentatora (Malkuth) [announcer_enemy_specialskill_10_1]] 앞으로 강력한 공격이 다가올 것 같아. 미리 말을 해줬으니까 못 피하는 직원은 없을 거라고 생각해!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_specialskill_10_1].dlg
   limit: do 160 znaków
   EN: A powerful attack's coming. Now that I've warned you, I better not see any employees failing to get out of its way in time!
   PL: Chyba nadciąga potężny atak. Uprzedziłam was, więc chyba żaden pracownik nie da się trafić!
327. [Kwestia komentatora (Malkuth) [announcer_enemy_specialgimmick_10_1]] 대상이 특수한 공격을 하려나 봐. 이 정도는 대비할 수 있지?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_specialgimmick_10_1].dlg
   limit: do 120 znaków
   EN: Looks like they're preparing for a special attack. We can be ready for that, right?
   PL: Cel szykuje chyba specjalny atak. Na coś takiego potraficie się przygotować, prawda?
328. [Kwestia komentatora (Malkuth) [announcer_advatk_physical_10_1]] 방금 공격은 좋았어. 이대로만 계속 해보면 좋을텐데!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_advatk_physical_10_1].dlg
   limit: do 120 znaków
   EN: That attack was effective. You should try that again!
   PL: Ten atak był dobry. Oby tak dalej!
329. [Kwestia komentatora (Malkuth) [announcer_disadvatk_physical_10_1]] 방금 건 제대로 된 공격이 아니었는데. 혹시, 너희들 중에 메뉴얼을 제대로 안 읽고 온 사람들이 있는 걸까?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_disadvatk_physical_10_1].dlg
   limit: do 120 znaków
   EN: That wasn't very effective. Did any of you not read the manuals beforehand, by any chance?
   PL: To nie był porządny atak. Czy ktoś z was przypadkiem nie przeczytał dokładnie instrukcji?
330. [Kwestia komentatora (Malkuth) [announcer_advatk_attr_10_1]] 방금 했던 공격은 매우 효과적이었어. 하지만 아직 부족해, 다음 공격은 더 잘 할 수 있도록!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_advatk_attr_10_1].dlg
   limit: do 120 znaków
   EN: That was an effective attack. But not nearly enough. Let's make our next strike even better!
   PL: Ten atak był bardzo skuteczny. Ale to jeszcze za mało, następny ma być lepszy!
331. [Kwestia komentatora (Malkuth) [announcer_disadvatk_attr_10_1]] 모두 봤지? 방금 그 방법은 적절한 공격이 아니었어. 실수였을까, 아니면… 노력이 부족했을까?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_disadvatk_attr_10_1].dlg
   limit: do 130 znaków
   EN: See, everyone? That was not an appropriate attack. Was it the lack of care... or the lack of effort?
   PL: Wszyscy widzieli? Ten sposób nie był właściwy. Pomyłka czy może… za mało starań?
332. [Kwestia komentatora (Malkuth) [announcer_enemy_specialbuff_10_1]] 개체가 조금 유리한 환경에 놓이게 된 것 같아. 하지만 우리가 걱정할 건 하나도 없어. 최선을 다할 거잖아!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_specialbuff_10_1].dlg
   limit: do 130 znaków
   EN: Looks like the entities have a slight advantage. But not to worry. We'll still try our best, right?
   PL: Obiekt chyba znalazł się w nieco korzystniejszym położeniu. Ale nie mamy się czym martwić. Przecież damy z siebie wszystko!
333. [Kwestia komentatora (Malkuth) [announcer_enemy_specialdebuff_10_1]] 대상의 상태가 안 좋은 것 같아. 이걸 잘 이용하면 좋은 결과로 이어질 수 있을 거야.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_specialdebuff_10_1].dlg
   limit: do 120 znaków
   EN: They're at a slight disadvantage. We can use that to tip this battle in our favor.
   PL: Cel chyba jest w złym stanie. Jeśli dobrze to wykorzystamy, wyjdzie z tego coś dobrego.
334. [Kwestia komentatora (Malkuth) [announcer_ally_specialbuff_10_1]] 우리 쪽에 유리한 환경이 되었네. 잘 됐다!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_specialbuff_10_1].dlg
   limit: do 120 znaków
   EN: We gained an advantage. Nice!
   PL: Sytuacja obróciła się na naszą korzyść. Świetnie!
335. [Kwestia komentatora (Malkuth) [announcer_ally_specialdebuff_10_1]] 직원이 안 좋은 상태에 놓인 것 같아. 고작 이런 걸로 나약해지지 않도록 모두가 잘 지켜봐 줘야겠지?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_ally_specialdebuff_10_1].dlg
   limit: do 210 znaków
   EN: Looks like an employee is suffering from something. Don't let something so trivial as this weaken your teammates' will, okay? Let's all take care of each other!
   PL: Pracownik chyba jest w złym stanie. Musimy wszyscy pilnować, żeby nie osłabł przez taki drobiazg, prawda?
336. [Kwestia komentatora (Malkuth) [announcer_enemy_destroy_10_1]] 부위 하나가 파괴되었어. 이대로 똑같이만 한다면 모든 부위를 파괴시킬 수 있겠지.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_destroy_10_1].dlg
   limit: do 120 znaków
   EN: A part's been broken off. At this pace, we'll break every single one of its parts.
   PL: Jedna część zniszczona. Jeśli będziemy tak dalej robić, zniszczymy wszystkie części.
337. [Kwestia komentatora (Malkuth) [announcer_enemy_destroy_10_2]] 보여? 개체의 부위가 파괴됐어. 이대로 차례차례 모든 부위를 부수고 뜯어내고 찢어낸다면, 제압할 수 있을 거야.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_destroy_10_2].dlg
   limit: do 170 znaków
   EN: See? A part's been broken off. Let's keep breaking and tearing its parts away, and we should be able to suppress it in no time.
   PL: Widzicie? Część obiektu zniszczona. Jeśli tak po kolei połamiemy, wyrwiemy i rozedrzemy wszystkie części, zdołamy go stłumić.
338. [Kwestia komentatora (Malkuth) [announcer_enemy_destroy_10_3]] 개체의 부위가 파괴된 상태야. 더 고통스럽게 만든 다음에 도태를 시켜버리는 건 어때?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_enemy_destroy_10_3].dlg
   limit: do 130 znaków
   EN: You broke the entity's part. Let's make sure its demise is a slow and painful one, how's that?
   PL: Część obiektu jest zniszczona. Może zadamy mu jeszcze więcej bólu, a potem go wyeliminujemy?
339. [Kwestia komentatora (Malkuth) [announcer_round_takebigdmg_10_1]] 와, 방금 건 엄청 고통스러웠겠다. 그 고통과 미움을 똑같이 적에게 돌려줘볼까?
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_round_takebigdmg_10_1].dlg
   limit: do 140 znaków
   EN: Woah, that must've been extremely painful. Let's return that very same pain and hatred against our enemies.
   PL: Och, to musiało strasznie boleć. Może oddamy wrogowi ten sam ból i tę samą nienawiść?
340. [Kwestia komentatora (Malkuth) [announcer_round_takebigdmg_10_2]] 피해를 입은 직원들이 많이 보이네, 걱정하지 마. 내가 지휘를 맡고 있는 팀에 실패는 있을 수 없거든. …있어서는 안 되지.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_round_takebigdmg_10_2].dlg
   limit: do 200 znaków
   EN: I see a lot of our employees in pain. Don't worry, though. As long as I'm the one leading the Control Team, we won't fail. ... Failure is unacceptable.
   PL: Widzę wielu rannych pracowników, ale bez obaw. W zespole, którym dowodzę, porażka jest niemożliwa. …Nie może jej być.
341. [Kwestia komentatora (Malkuth) [announcer_round_givebigdmg_10_1]] 개체들의 체력이 많이 깎여 나갔어. 괴로워하는 게 느껴지지 않아? 이 기세로 계속 나아가 보자.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_round_givebigdmg_10_1].dlg
   limit: do 130 znaków
   EN: The entities are suffering from critical damage. Can't you feel their pain? Good, let's keep going.
   PL: Obiekty straciły dużo zdrowia. Nie czujecie, jak cierpią? Idźmy dalej za ciosem.
342. [Kwestia komentatora (Malkuth) [announcer_round_givebigdmg_10_2]] 아까의 공격으로 인해서 대상에게 많은 피해를 입혔어. 적들이 충분히 나약해졌다는 거지. 끝을 내도 될 것 같아!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_round_givebigdmg_10_2].dlg
   limit: do 150 znaków
   EN: That was a devastating strike against the target. The enemies are now weakened enough for us to deal a final blow!
   PL: Tamten atak zadał celowi ciężkie obrażenia. Wróg jest już dostatecznie osłabiony. Można kończyć!
343. [Kwestia komentatora (Malkuth) [announcer_multikillenemy_10_1]] 와, 방금 너무 근사한 일격이었는데? 관리자님에게 우수한 평가를 받을 수 있겠어.
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_multikillenemy_10_1].dlg
   limit: do 120 znaków
   EN: Wow, that was an impressive attack! The manager will give us a positive review.
   PL: Och, to było wspaniałe uderzenie! Kierownik na pewno wystawi nam znakomitą ocenę.
344. [Kwestia komentatora (Malkuth) [announcer_equip_10_1]] 반가워, 로보토미 본사에서 지휘팀을 통솔하는 말쿠트라고 해! 내가 하라는 대로만 한다면 모든 건 완벽하게 성공할 수 있어!
   źródło: BattleAnnouncerDlg/Announcer_Malkuth_10.json :: dataList[id=announcer_equip_10_1].dlg
   limit: do 210 znaków
   EN: Nice to meet you! My name is Malkuth! I'm in charge of the Control Team at Lobotomy Corp. Headquarters! Just do exactly as I say, and I'm sure you will succeed!
   PL: Miło mi, jestem Malkuth i dowodzę Zespołem Kontroli w centrali Lobotomy! Róbcie dokładnie to, co mówię, a wszystko zakończy się perfekcyjnym sukcesem!

## Komentator bitwy [11]: Pierre/Jack (피에르/잭)
- ID komentatora: `11` · pliki kwestii: BattleAnnouncerDlg/Announcer_JackPierre_11.json

345. [Komentator [11] — nazwa] 피에르/잭
   źródło: Announcer.json :: dataList[id=11].name
   limit: do 40 znaków
   EN: Pierre/Jack
   PL: Pierre/Jack
346. [Kwestia komentatora (Pierre/Jack) [announcer_cheer_11_1]] 잭~ 칼은 다 갈아놨지? 응. 준비 완료.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_cheer_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Jack~ Are the knives sharpened?\n- Mhm. Ready.
   PL: - Jack~ Noże naostrzone?\n- Mhm. Gotowe.
347. [Kwestia komentatora (Pierre/Jack) [announcer_cheer_11_2]] 와, 저기 봐! 재료들이 걸어다니고 있네? 쟤들이 다 해치우면, 편하게 들고 올 수 있겠어.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_cheer_11_2].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wow, look over there! Walking ingredients!\n- We'll just need to gather the meat once they kill 'em all.
   PL: - Och, patrz tam! Składniki chodzą na własnych nogach!\n- Jak oni je wszystkie wykończą, wygodnie je sobie zabierzemy.
348. [Kwestia komentatora (Pierre/Jack) [announcer_specialcheer_11_1]] 비실비실하네. 다 죽어가고 있어. 잭, 저러다 죽으면 쟤네들을 재료로 쓰는게 어때?
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_specialcheer_11_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They're looking sleepy.... They're dying.\n- If they do bite it, we can use them as ingredients. How's that, Jack?
   PL: - Ledwo się trzymają. Zaraz umrą.\n- Jack, a jak umrą, to może użyjemy ich na składniki?
349. [Kwestia komentatora (Pierre/Jack) [announcer_specialcheer_11_2]] 너희 그러다가 다짐 고기 된다? 신경 쓰지 마, 피에르. 저러다 다져지면 우리만 편하지.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_specialcheer_11_2].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Watch out unless you want to become ground meat, hm? \n- Don't worry about it, Pierre. It only means that we'll get pre-tenderized meat.
   PL: - Uważajcie, bo skończycie jako mielone!\n- Nie przejmuj się, Pierre. Jak ich posiekają, będziemy mieli mniej roboty.
350. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_break_11_1]] 오. 납치하기 딱 좋은 상태가 됐네. 잭도 저런 식으로 작업해온 거야?
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_break_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh. I like bringing in some fresh ones.\n- Is that how you do your groceries, Jack?
   PL: - Och. Akurat w stanie idealnym do porwania.\n- Jack, ty też tak pracowałeś?
351. [Kwestia komentatora (Pierre/Jack) [announcer_ally_break_11_1]] 어이쿠? 방심했나봐? 저러다 죽을텐데.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_ally_break_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh, did you let your guards down?\n- They'll get themselves killed out there.
   PL: - Ojej? Chyba się zagapili?\n- Tak to zginą.
352. [Kwestia komentatora (Pierre/Jack) [announcer_killenemy_11_1]] 재료 완성. 그런데 좀 난잡하네. 그러게~ 저렇게 뼈째로 썰어버리면 파이 만들기 힘든데.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_killenemy_11_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ingredients trimmed. A bit messy, though.\n- Right~? Chopping the ingredients down to the bone isn't the best way to prepare meat for pies.
   PL: - Składnik gotowy. Tylko trochę niechlujnie.\n- No właśnie~ Jak się tak siecze razem z kośćmi, trudno potem zrobić pasztecik.
353. [Kwestia komentatora (Pierre/Jack) [announcer_ally_dead_11_1]] 재료를 만들러 갔다가 재료가 된다니… 완전 초짜네. 그치, 피에르?
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_ally_dead_11_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Getting turned into ingredients while out to get ingredients...? \n- Real amateurs. Right, Pierre?
   PL: - Poszli przygotować składniki i sami zostali składnikami…\n- Kompletne żółtodzioby. Nie, Pierre?
354. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_adv_11_1]] 에휴, 텄다 텄어! 다짐 고기가 되기 전에 도망가는 게 좋을걸.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_adv_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Aw, this is a lost cause!\n- Better run before you get turned into ground meat.
   PL: - Ech, przepadło, przepadło!\n- Lepiej uciekajcie, zanim was zmielą.
355. [Kwestia komentatora (Pierre/Jack) [announcer_ally_advex_11_1]] 어떻게 이길 것 같긴 한데… 이쪽이든 저쪽이든 고기가 너무 상해서… 쩝. 상품가치가 없네.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_ally_advex_11_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I guess they'll win eventually... but the meat's all spoiled on both sides.\n- Tsk. We can't sell that.
   PL: - Chyba jakoś wygrają… ale mięso po obu stronach tak poharatane…\n- Tsk. Do niczego się nie nada na sprzedaż.
356. [Kwestia komentatora (Pierre/Jack) [announcer_danger_11_1]] 이렇게까지 해서 재료를 얻어야 하나 싶은데. 잭, 이런 상황일 땐 도망가야 해? 응?
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_danger_11_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Do you really have to go to this far for ingredients?\n- Jack, you better run away if you ever find yourself in a situation like this, okay?
   PL: - Czy naprawdę warto aż tak się męczyć dla składników?\n- Jack, w takiej sytuacji trzeba uciekać, tak? Co?
357. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_specialskill_11_1]] 재료들이 뭔가 발악하는 것 같아. 팔딱팔딱 움직여야 육질이 좋아지니까, 잘 됐네!
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_specialskill_11_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The ingredients are thrashing around.\n- The more they thrash, the more tenderized their meats will be. Nice!
   PL: - Składniki chyba się szamoczą.\n- Jak się mocno rzucają, mięso jest lepsze, więc świetnie!
358. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_specialgimmick_11_1]] 뭐야? 뭔가 아리송한 걸 준비하나 본데… 이럴 땐 몸을 좀 숨겨야 돼.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_specialgimmick_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Huh? What are they getting ready for...?\n- Let's hide.
   PL: - Co jest? Szykują coś dziwnego…\n- W takiej chwili trzeba się schować.
359. [Kwestia komentatora (Pierre/Jack) [announcer_advatk_physical_11_1]] 잘 썰렸다. 깔끔한 절단육인걸!
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_advatk_physical_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clean cut.\n- Now that's a perfect cut of meat right there!
   PL: - Ładnie pokrojone.\n- Czysty kawałek mięsa!
360. [Kwestia komentatora (Pierre/Jack) [announcer_disadvatk_physical_11_1]] 어유, 저걸, 저렇게… 맛이 질겨지겠어.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_disadvatk_physical_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh, is that seriously what you're going to do...?\n- You'll toughen the meat.
   PL: - Ojej, to tak, w ten sposób…\n- Mięso będzie łykowate.
361. [Kwestia komentatora (Pierre/Jack) [announcer_advatk_attr_11_1]] 살코기 바를 땐 칼을, 뼈를 자를 땐 톱이지! 동감이야, 피에르.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_advatk_attr_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Knife for flesh, saw for bone!\n- Agreed, Pierre.
   PL: - Na chude mięso nóż, na kości piła!\n- Zgadzam się, Pierre.
362. [Kwestia komentatora (Pierre/Jack) [announcer_disadvatk_attr_11_1]] 도구 선정이 이상한데. 어휴, 저러다 칼날만 나갈텐데.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_disadvatk_attr_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That's a weird choice of tools.\n- Phew... All they're doing is dulling their weapons.
   PL: - Dziwny dobór narzędzi.\n- Ech, tak to tylko ostrze stępią.
363. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_specialbuff_11_1]] 재료들이 기분이 좋나 본데? 약품 처리라도 했나 봐.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_specialbuff_11_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The ingredients are looking particularly lively today.\n- Looks like they did something to the meat.
   PL: - Składniki mają chyba dobry humor?\n- Pewnie ktoś je czymś zaprawił.
364. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_specialdebuff_11_1]] 기운이 빠졌네. 이럴 때 재료 손질을 해야 안 질겨지는데~
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_specialdebuff_11_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They're looking tired.\n- This is exactly when you need to beat'em so the meat doesn't get tough~
   PL: - Opadli z sił.\n- Wtedy właśnie trzeba je oprawić, żeby nie były łykowate~
365. [Kwestia komentatora (Pierre/Jack) [announcer_ally_specialbuff_11_1]] 너희들, 기운차 보인다? 찰떡손파이라도 해줬던 거야, 피에르? 그거 먹으면 힘이 나니까.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_ally_specialbuff_11_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - You sure do look energetic.\n- Did you make them the pasty hand pies or something, Pierre? That's hearty.
   PL: - Ale macie werwę?\n- Pierre, upiekłaś im te paszteciki z ciągnącym ciastem? Po nich człowiek nabiera sił.
366. [Kwestia komentatora (Pierre/Jack) [announcer_ally_specialdebuff_11_1]] 상한 걸 집어먹었나봐. 그러게… 기분 완전 안 좋아 보여.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_ally_specialdebuff_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They must've eaten tainted meat.\n- Right...? They really don't look happy.
   PL: - Chyba zjedli coś zepsutego.\n- No właśnie… Bardzo marnie wyglądają.
367. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_destroy_11_1]] 와~ 신선한 부위 하나가 똑 떨어져 나왔네? 응, 엄청 고급 부위 같은데.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_destroy_11_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wooow~ They chopped a whole piece of the ingredient off!\n- Mhm. Looks like a gourmet cut to me.
   PL: - Och~ Świeży kawałek odpadł jak nic!\n- Mhm, wygląda na bardzo szlachetny kawałek.
368. [Kwestia komentatora (Pierre/Jack) [announcer_enemy_destroy_11_2]] 아까 절단해놓은 부위, 내가 갖고 오면 안 되나. 안될 이유가 있나? 부탁해, 잭~
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_enemy_destroy_11_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The part they pulled off earlier. Can I go pick it up?\n- Why not? At your leisure, Jack~
   PL: - Ten odcięty kawałek, mogę go sobie zabrać?\n- A czemu nie? Proszę bardzo, Jack~
369. [Kwestia komentatora (Pierre/Jack) [announcer_round_takebigdmg_11_1]] 어우, 어우… 아프겠다, 저건. 재료가 반항하지 못하게 했어야지.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_round_takebigdmg_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ow, ow... That looks painful.\n- Should've tied the ingredients down first.
   PL: - Oj, oj… To musiało boleć.\n- Trzeba było przytrzymać składnik, żeby się nie wyrywał.
370. [Kwestia komentatora (Pierre/Jack) [announcer_round_takebigdmg_11_2]] 너네… 진짜 재료를 갖고 올 수 있는 거 맞아? 공급 계약은, 검토해야겠어. 피에르.
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_round_takebigdmg_11_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Are you guys even equipped for this job?\n- Gotta review the supplier contract, Pierre.
   PL: - Wy… na pewno umiecie dostarczyć składniki?\n- Trzeba przejrzeć umowę na dostawy, Pierre.
371. [Kwestia komentatora (Pierre/Jack) [announcer_round_givebigdmg_11_1]] 너무 과했는데? 맞아! 살살해~ 그러다 뼈라도 부서지면 파이 속에서 뼈가 씹힐 거라고!
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_round_givebigdmg_11_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wasn't that a bit too much?\n- Yeah! Go easy on them~ Be careful not to shatter any bones, otherwise we'll be serving pies with bone shards in them!
   PL: - Trochę przesadzili?\n- No właśnie! Ostrożnie~ Jak połamiecie kości, będzie się je chrupać w pasztecikach!
372. [Kwestia komentatora (Pierre/Jack) [announcer_round_givebigdmg_11_2]] 너희가 부숴놓은 저 살덩이들, 알아서 손질해서 넘겨줘야 해? 먹을 부위가 얼마 안 남은 것 같은데…
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_round_givebigdmg_11_2].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The pieces of meat you tore off just now? You better trim 'em before sending them over.\n- I don't think they had much meat on their bones anyway...
   PL: - Te kawałki mięsa, które rozwaliliście, mamy sami oprawić?\n- Chyba niewiele z nich zostało do jedzenia…
373. [Kwestia komentatora (Pierre/Jack) [announcer_multikillenemy_11_1]] 한 번에 몇 개를 손질한 거지… 재, 잭! 너도 저것 좀 배워와 봐!
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_multikillenemy_11_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That was a very efficient trimming...\n- J-jack! You should try learning something like that, too!
   PL: - Ile oni oprawili za jednym razem…\n- J-Jack! Też byś się tego nauczył!
374. [Kwestia komentatora (Pierre/Jack) [announcer_equip_11_1]] 피에르야~  잭이다. 오늘은 어떤 요리를 해볼까?
   źródło: BattleAnnouncerDlg/Announcer_JackPierre_11.json :: dataList[id=announcer_equip_11_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Pierre here~ \n- This is Jack.\n- What should we cook up today?
   PL: - Tu Pierre~\n- Tu Jack.\n- Co dziś ugotujemy?

## Komentator bitwy [12]: Angela <size=90%>(Lobotomy Corporation AI)</size> (앤젤라 <size=90%>(로보토미 코퍼레이션 AI)</size>)
- ID komentatora: `12` · pliki kwestii: BattleAnnouncerDlg/Announcer_Angela_12.json

375. [Komentator [12] — nazwa] 앤젤라\n<size=90%>(로보토미 코퍼레이션 AI)</size>
   źródło: Announcer.json :: dataList[id=12].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: <size=90%>, </size>, \n
   EN: Angela\n<size=90%>(Lobotomy Corporation AI)</size>
   PL: Angela\n<size=90%>(SI Lobotomy Corporation)</size>
376. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_cheer_12_1]] 대부분 분야에서 저는 최고의 성능을 내는 AI지만, 응원은 조금 더 준비 시간이 필요합니다. 공감의 영역은 잘 쓰지 않았던 기능이라 일단 먼지를 털어내야 하거든요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_cheer_12_1].dlg
   limit: do 250 znaków
   EN: I am the best in a majority of work fields, but 'cheering' requires a longer boot sequence than the others. The region of 'Empathy' needs some dusting to load up due to low usage frequency.
   PL: W większości dziedzin jestem AI o najwyższej wydajności, ale doping wymaga nieco dłuższego przygotowania. Z modułu empatii rzadko korzystałam, więc najpierw muszę go odkurzyć.
377. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_cheer_12_2]] 사실 이런 보모 구실은 제가 아니라 세피라들의 역할이긴 하죠. 관리자님도 알다시피 저는 언제나 수십 명의 몫을 해내고 있으니까요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_cheer_12_2].dlg
   limit: do 160 znaków
   EN: The Sephirot used to take care of such babysitting work, but... an advanced AI such as I am quite efficient in multitasking.
   PL: Właściwie taka rola niańki należy do Sephirot, nie do mnie. Jak pan wie, Kierowniku, ja zawsze wykonuję pracę za kilkadziesiąt osób.
378. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_cheer_12_3]] 어떤 시간과 공간에 계시는 관리자님이 들을진 몰라도, 그때를 위해서 미리 응원을 녹음해야 한다는 거군요. 아, 이런. 이것도 녹음되고 있는지는 미처 몰랐네요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_cheer_12_3].dlg
   limit: do 200 znaków
   EN: I see. I must pre-record these encouraging lines for a manager of an unknown spacetime. Oh my. I was not aware that the recording had already started.
   PL: Rozumiem więc, że mam zawczasu nagrać doping na wypadek, gdyby słuchał go Kierownik z jakiegoś czasu i miejsca. Och. Nie wiedziałam, że to także się nagrywa.
379. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_specialcheer_12_1]] 직원들의 체력이 얼마 남지 않았네요. 제 말만 주의깊게 들어야 할 때라는 거죠. 관리자님이 제일 신뢰하고 유능하다고 생각해야 하는 건 저이니까요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_specialcheer_12_1].dlg
   limit: do 220 znaków
   EN: Your employees' health is at a critical level. A manager must listen to and abide by my advice; you should consider me your most trusted and capable companion, after all.
   PL: Pracownikom zostało niewiele zdrowia. To chwila, by słuchać uważnie tylko mnie. W końcu to mnie powinien pan uważać za najbardziej godną zaufania i najbardziej kompetentną.
380. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_specialcheer_12_2]] 직원들의 남은 목숨이 얼마 없습니다. 그러고 보니… 관리자님께선 특별한 기능을 사용할 수 있지 않나요? 때에 따라선 다시 초기화를 하는 편이 효율적이기도 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_specialcheer_12_2].dlg
   limit: do 250 znaków
   EN: Your employees are on the verge of death. That reminds me... manager, I recall that you had access to a special function, no? Sometimes, a full reset is the most efficient solution to a disaster.
   PL: Pracownikom zostało niewiele żyć. Skoro o tym mowa… czy nie dysponuje pan specjalną funkcją, Kierowniku? Czasem ponowna inicjalizacja jest po prostu wydajniejsza.
381. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_break_12_1]] 보시다시피, 앞에 무방비해진 개체가 보이네요. 부디 그래선 안 되겠지만, 이 틈을 놓친다면 관리자님의 역량에 대한 계산을 재검토해야 할지도 모르겠군요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_break_12_1].dlg
   limit: do 250 znaków
   EN: An entity before you is obviously and completely unguarded. Though I would hate to do so, I may have to recalculate my estimations of your capabilities should you fail to exploit this opportunity.
   PL: Jak pan widzi, przed nami obiekt pozbawiony osłony. Oby do tego nie doszło, ale jeśli pan przegapi tę okazję, być może będę musiała ponownie przeliczyć pańskie kompetencje.
382. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_break_12_2]] 비틀거리고 있는 개체가 보입니다. 이전까지 있었던 대부분의 관리자들은 이 타이밍에서 결정적인 일격을 지시하곤 했죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_break_12_2].dlg
   limit: do 150 znaków
   EN: I have identified a flat-footed enemy. Many of your predecessors have used such openings to order a killing blow.
   PL: Widzę chwiejący się obiekt. Większość poprzednich Kierowników w tym momencie wydawała rozkaz decydującego ciosu.
383. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_break_12_1]] 상태가 좋지 않은 직원이 보입니다. 높은 확률로 곧 치명상을 입을 수도 있겠군요. 관리자님의 냉철한 판단력이 필요할 때입니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_break_12_1].dlg
   limit: do 200 znaków
   EN: An employee is wounded. There is a high probability that an enemy may deal a fatal blow against them. This requires a decisive judgment from the manager.
   PL: Widzę pracownika w złym stanie. Z wysokim prawdopodobieństwem wkrótce odniesie śmiertelne rany. To chwila na pańską chłodną ocenę sytuacji, Kierowniku.
384. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_break_12_2]] 직원의 상태가 나빠 보이는군요. 흔히 이걸 '나사 빠진 상태'라고 표현하던가요? …방금 건 실 없는 농담이 아닌 긴장 완화를 위한 조력이었습니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_break_12_2].dlg
   limit: do 310 znaków
   EN: I have identified an injured employee. People colloquially describe this state as 'having a screw loose', am I correct? ... Do note that this was not a pointless witticism but a strategic interjection for the purpose of relaxing your nerves.
   PL: Pracownik wygląda na w złym stanie. Zdaje się, że potocznie mówi się o tym “mieć nie po kolei w głowie”? …To nie był pusty żart, lecz wsparcie mające rozładować napięcie.
385. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_killenemy_12_1]] 생체 반응이 끊어진 개체의 기록이 감지됩니다. 만약 제가 인간이었고 조금 더 쾌활한 성격이었다면 당신과 하이파이브 같은 걸 시도해 보았을지도 모르겠네요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_killenemy_12_1].dlg
   limit: do 200 znaków
   EN: An entity's life signal has ceased. If I was a human with a more enthusiastic personality, I might have submitted a request for a high-five with you.
   PL: Odnotowano obiekt, którego funkcje życiowe ustały. Gdybym była człowiekiem o nieco pogodniejszym usposobieniu, może spróbowałabym przybić z panem piątkę.
386. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_dead_12_1]] 직원 중 하나의 생체 반응이 사라졌습니다. 앞으로 관리자님이 겪게 될 사소한 것 중 하나에 불과하며, 그들 역시 입사했을 때부터 각오하던 일이죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_dead_12_1].dlg
   limit: do 250 znaków
   EN: I have identified a deceased employee. It is but one of many minor inconveniences in your way, manager. They were all aware that such an outcome may await them when they joined our company.
   PL: Funkcje życiowe jednego z pracowników zanikły. To tylko jedna z drobnostek, które czekają pana w przyszłości, Kierowniku, a oni sami byli na to przygotowani od dnia zatrudnienia.
387. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_adv_12_1]] 개체들이 더 유리한 상황에 놓여있습니다. 그리고 저는 당신에게 역대 최고의 관리자를 기대하고 있죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_adv_12_1].dlg
   limit: do 130 znaków
   EN: The enemies have the upper hand. And I expect that you will be the finest manager there ever was.
   PL: Obiekty są w korzystniejszym położeniu. A ja oczekuję od pana, że będzie najlepszym Kierownikiem w historii.
388. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_adv_12_1]] 직원들이 우세한 환경에 있습니다. 관리자님이 제 말을 집중해서 듣고 있었다는 결과겠죠. 이런 과정들을 통들어 신뢰라고 부른다고 하더군요. 긍정적인 변화네요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_adv_12_1].dlg
   limit: do 260 znaków
   EN: Your employees have the upper hand. This is clear evidence that you have been taking my advice seriously. This process is often called 'trust', or so they say. I consider this a positive development.
   PL: Pracownicy mają przewagę. To zapewne efekt tego, że uważnie słuchał pan moich słów. Podobno całość takich procesów nazywa się zaufaniem. Pozytywna zmiana.
389. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_danger_12_1]] 직원 중 앞으로 남은 시간이 얼마 없어 보이는 자가 있습니다. 저희로선 기다리는 것 외엔 할 수 있는 일이 없군요. 굴레를 스스로 끊어지거나, 끊어내거나 둘 중 하나일 테니.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_danger_12_1].dlg
   limit: do 210 znaków
   EN: An employee does not have much time left. We have little choice but to wait. The employee must either break free from the yoke, or wait until it breaks itself.
   PL: Jednemu z pracowników zostało chyba niewiele czasu. Nie pozostaje nam nic poza czekaniem. Albo jarzmo pęknie samo, albo on je zerwie.
390. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_specialskill_12_1]] 머지않아 개체로부터 강한 공격이 예상됩니다. 공포에 직면해야만 하는 시간이라는 거죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_specialskill_12_1].dlg
   limit: do 120 znaków
   EN: I expect that the enemy will commence a powerful attack soon. It is time to face the fear.
   PL: Wkrótce należy się spodziewać silnego ataku ze strony obiektu. Nadszedł czas, by stanąć twarzą w twarz z lękiem.
391. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_specialgimmick_12_1]] 개체로부터 기이한 태세가 보이는군요. 아마 예상 가능하고도 뻔한 수십 가지의 범위 중 하나겠지만 대비를 해놓으시는 편이 좋을 듯하네요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_specialgimmick_12_1].dlg
   limit: do 240 znaków
   EN: An odd behavior has been detected among the entities. I don't expect that its actions will diverge from the usual predictions, but you would do well to prepare yourself nonetheless.
   PL: Obiekt przyjmuje osobliwą postawę. Zapewne to jedna z kilkudziesięciu przewidywalnych i oczywistych możliwości, ale lepiej się przygotować.
392. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_advatk_physical_12_1]] 효율적인 대처로 개체를 꿰뚫었습니다. 참고로, 기계는 입에 발린 말 따위 쉽게 하지 않아요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_advatk_physical_12_1].dlg
   limit: do 170 znaków
   EN: You have broken your enemy with an effective attack. I must also inform you that a machine does not make light use of flattery.
   PL: Skuteczna reakcja przebiła obiekt. Dla porządku: maszyna nie rzuca pochlebstw na wiatr.
393. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_disadvatk_physical_12_1]] 방금의 물리적인 공격은 적절하지 못했습니다. 개체의 정보까지 일일이 읽어드리는 기능을 바라시는지는 미처 몰랐군요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_disadvatk_physical_12_1].dlg
   limit: do 240 znaków
   EN: That physical attack was profoundly ineffective. I was unaware that remembering and reminding you of the strengths and weaknesses of each and every enemy was a part of my responsibilities.
   PL: Ten fizyczny atak był nieodpowiedni. Nie wiedziałam, że życzy pan sobie funkcji odczytywania danych każdego obiektu po kolei.
394. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_advatk_attr_12_1]] 개체의 유효한 속성을 정확하게 간파했습니다. 제 예상만큼 관리자님의 능력이 우수하다는 것이 증명되는 것 같아 다행이군요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_advatk_attr_12_1].dlg
   limit: do 150 znaków
   EN: That was a precise reading of your enemies' weaknesses. I am glad that your capabilities meet my expectations.
   PL: Trafnie rozpoznano typ skuteczny przeciw obiektowi. Cieszę się, że potwierdza to pańskie zdolności, zgodnie z moimi przewidywaniami.
395. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_disadvatk_attr_12_1]] 개체의 정보와는 상반되는 공격으로 인해 제압 소요 시간이 증가하였습니다. 정보를 통째로 외운다는 행위가 관리자님에게는 다소 어려운 작업인가 보군요. 데이터를 갱신하죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_disadvatk_attr_12_1].dlg
   limit: do 300 znaków
   EN: Your decision to attack the enemy with an ineffective attack has extended the estimated time of suppression. I see now that it is difficult for the manager to remember every little bit of information. I will update my data accordingly.
   PL: Atak sprzeczny z danymi obiektu wydłużył czas tłumienia. Widać zapamiętanie całości danych to dla pana dość trudne zadanie, Kierowniku. Aktualizuję dane.
396. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_specialbuff_12_1]] 개체가 유리한 조건을 이용하고자 하는 징조가 보입니다만, 관리자님의 전술력과 제 지시만 있다면 그다지 위협적이진 않을 것 같군요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_specialbuff_12_1].dlg
   limit: do 210 znaków
   EN: The enemies are preparing to press their advantage. They won't be much of a threat as long as our allies can stick to your strategies and follow my directions.
   PL: Obiekt zdradza zamiar wykorzystania korzystnych warunków, ale przy pańskim zmyśle taktycznym i moich wskazówkach nie powinien stanowić większego zagrożenia.
397. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_specialdebuff_12_1]] 개체가 다소 불리한 조건에 놓여있습니다. 이 기회를 효과적으로 노려보죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_specialdebuff_12_1].dlg
   limit: do 120 znaków
   EN: The entity is at a disadvantage. Let us exploit this opportunity.
   PL: Obiekt znalazł się w nieco niekorzystnym położeniu. Wykorzystajmy tę okazję skutecznie.
398. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_specialbuff_12_1]] 직원들이 긍정적인 환경에 놓여있게 되었어요. 관리자님이 이 기회를 잘 활용하길 기다리겠습니다. 기계는 언제나 기다리는 운명이니까요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_specialbuff_12_1].dlg
   limit: do 180 znaków
   EN: The employees are at an advantage. I await your effective exploitation of this opportunity. A machine is always destined to wait, after all.
   PL: Pracownicy znaleźli się w korzystnych warunkach. Poczekam, aż dobrze pan to wykorzysta, Kierowniku. Przeznaczeniem maszyny jest zawsze czekać.
399. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_ally_specialdebuff_12_1]] 직원들이 불리한 조건에 놓여있군요. 하지만 제일 우수한 AI가 저라는 사실엔 여전히 변함이 없네요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_ally_specialdebuff_12_1].dlg
   limit: do 150 znaków
   EN: The employees are at a disadvantage. This does not change the fact that I am an AI of unparalleled competence.
   PL: Pracownicy znaleźli się w niekorzystnym położeniu. Nie zmienia to jednak faktu, że to ja jestem najlepszą AI.
400. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_destroy_12_1]] 개체를 구성하고 있는 부위 중 하나가 파괴되었습니다. 이 틈을 파고들어도 좋을 것 같군요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_destroy_12_1].dlg
   limit: do 140 znaków
   EN: One of the critical enemy parts has been destroyed. Perhaps this is an opportunity for a focused attack.
   PL: Jedna z części tworzących obiekt została zniszczona. Można by wykorzystać tę lukę.
401. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_destroy_12_2]] 부위 손상을 입은 개체가 있습니다. 이번 전투를 효과적으로 마치시려면, 해당 개체를 집중적으로 노리는 편이 좋을 듯합니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_destroy_12_2].dlg
   limit: do 190 znaków
   EN: One of the entities' parts has been destroyed. I suggest focusing on attacking that enemy in order to finish this battle with maximum efficiency.
   PL: Jeden obiekt ma uszkodzone części. Aby skutecznie zakończyć tę walkę, warto skupić się na nim.
402. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_enemy_destroy_12_3]] 개체가 부분적으로 피해를 입은 상태입니다만… 제게서 칭찬을 바라신다면, 저것의 제압이 완전히 성공한 후에 해드리도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_enemy_destroy_12_3].dlg
   limit: do 150 znaków
   EN: The entity has suffered heavy, localized damage... But I will save the compliments until the entity is defeated.
   PL: Obiekt jest częściowo uszkodzony, ale… jeśli liczy pan na pochwałę ode mnie, udzielę jej dopiero po całkowitym stłumieniu.
403. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_round_takebigdmg_12_1]] 직원 중 하나가 큰 피해를 입었군요. 그러나 아시다시피, 우리는 앞으로 나아가기만 할 뿐 돌이킬 수 없어진 것엔 눈길을 주지 않아도 된답니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_round_takebigdmg_12_1].dlg
   limit: do 250 znaków
   EN: They have dealt a critical blow to one of your employees. However, as you well know, we will move forward and only forward. There is no need to cast your gaze upon those that cannot be recovered.
   PL: Jeden z pracowników poniósł ciężkie obrażenia. Jak jednak pan wie, my tylko idziemy naprzód i nie musimy oglądać się na to, czego nie da się już cofnąć.
404. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_round_takebigdmg_12_2]] 치명상을 당한 직원이 있긴 합니다만, 마음 아파할 필요는 없습니다. 죽음이 많을수록 회사는 더 발전해 가고 있으니까요. 때론 잊혀지는 것들이 더 아름다워지기도 한다고, 당신도 그러셨잖아요.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_round_takebigdmg_12_2].dlg
   limit: do 290 znaków
   EN: One or more of your employees are critically wounded, but do not lose your heart over it. With every death, our company grows. After all, you once told me that... sometimes, those that are forgotten can be the more beautiful.
   PL: Jeden z pracowników odniósł śmiertelne rany, ale nie ma powodu do smutku. Im więcej śmierci, tym bardziej firma się rozwija. Sam pan przecież mówił, że czasem to, co zapomniane, staje się piękniejsze.
405. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_round_givebigdmg_12_1]] 적에게 치명상을 입혔군요. 관리자님은 당신이 생각하는 것보다 대단한 능력을 갖추고 있다고 제가 늘 말씀드렸죠. 저는 언제나 옳은 말만 한답니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_round_givebigdmg_12_1].dlg
   limit: do 220 znaków
   EN: You have dealt a fatal blow to your enemies. I have always told you that you are much more capable than you originally perceived yourself to be. And I am never wrong.
   PL: Zadał pan wrogowi śmiertelne rany. Zawsze mówiłam, że ma pan większe zdolności, niż pan sądzi, Kierowniku. A ja zawsze mówię wyłącznie prawdę.
406. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_round_givebigdmg_12_2]] 개체에게 일격을 가하는데 성공했습니다. 샴페인을 가져오기엔 너무 이른 타이밍이긴 하겠지만, 이 전투가 성공적으로 끝나면 모두의 희생을 기리며 축배를 드는 것도 나쁘지 않겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_round_givebigdmg_12_2].dlg
   limit: do 200 znaków
   EN: A successful strike. It is too early to pop the champagne, but it may be a good idea to cheer for the deceased in memoriam of their noble sacrifices.
   PL: Udało się zadać obiektowi cios. Na szampana jeszcze za wcześnie, ale gdy ta walka zakończy się sukcesem, można by wznieść toast ku czci poświęcenia wszystkich.
407. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_multikillenemy_12_1]] 훌륭한 제압 성과를 낸 직원이 있군요. 효율적인 결과를 위해서 이쯤에서 관리자님이 칭찬의 말을 건네줘도 좋을 것 같네요. 물론 진심까지 담길 필요는 없습니다.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_multikillenemy_12_1].dlg
   limit: do 240 znaków
   EN: An employee has made a rather notable contribution to this suppression. Perhaps you could compliment them for the sake of improving efficiency. It does not need to be heartfelt, of course.
   PL: Jeden z pracowników osiągnął znakomity wynik w tłumieniu. Dla wydajności dobrze by było, gdyby pan go teraz pochwalił, Kierowniku. Oczywiście nie musi to być szczere.
408. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_equip_12_1]] 진심으로 환영합니다, 관리자님. 저는 당신이 좀 더 편하게 이곳에서 적응할 수 있도록 도와줄 AI, 앤젤라입니다. 예쁜 이름이지 않나요?
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_equip_12_1].dlg
   limit: do 210 znaków
   EN: I am Angela, your advisor and secretary. My role as an AI is to assist you in adjusting to your new workplace. It’s a pretty name for an AI, wouldn’t you say so?
   PL: Witam serdecznie, Kierowniku. Jestem Angela, AI, która pomoże panu łatwiej się tu zaaklimatyzować. Ładne imię, prawda?
409. [Kwestia komentatora (Angela <size=90%>(Lobotomy Corporation AI)</size>) [announcer_neglect_12_1]] 아무 의미 없는 정적을 감지했습니다. 이런 썰렁한 분위기를 해소하기 위해 제가 알고 있는 농담 중 가장 약한 걸 하나 선보이죠. 새우가 출현하는 사극은? …대하사극.
   źródło: BattleAnnouncerDlg/Announcer_Angela_12.json :: dataList[id=announcer_neglect_12_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This awkward silence must be alleviated. Here is the weakest witticism from my humor repository. Because it is the weakest witticism, I will keep it shrimple.\n... That was the joke.
   PL: Wykryto zupełnie bezcelową ciszę. Aby rozładować tę chłodną atmosferę, przedstawię najsłabszy znany mi żart. Ulubiona przekąska wampira?\n…Krewetki.

## Komentator bitwy [13]: Nelly (넬리)
- ID komentatora: `13` · pliki kwestii: BattleAnnouncerDlg/Announcer_Nellie_13.json

410. [Komentator [13] — nazwa] 넬리
   źródło: Announcer.json :: dataList[id=13].name
   limit: do 40 znaków
   EN: Nelly
   PL: Nelly
411. [Kwestia komentatora (Nelly) [announcer_cheer_13_1]] 자자, 대열 정비하고 식기들은 윤이 날 정도로 잘 갈렸는지 다시 확인하고, 복장은 구김 없는지 체크하고. 이제 대청소를 시작해 볼까?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_cheer_13_1].dlg
   limit: do 220 znaków
   EN: Right, then. Let's get into formations! Make sure that your utensils are all well-polished, check for creases in your outfits... Ready? Then let the house cleaning begin!
   PL: No już, ustawić się w szyku, sprawdzić, czy sztućce wypolerowane do połysku, czy na liberii ani jednego zagniecenia. To co, zaczynamy wielkie sprzątanie?
412. [Kwestia komentatora (Nelly) [announcer_cheer_13_2]] 주인님이 도착하기 전까지 끝내보자. 벽난로에 불도 지피고, 음식도 준비하고, 맞이할 준비를 해야 하니까.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_cheer_13_2].dlg
   limit: do 220 znaków
   EN: Let us finish this task before Master gets here. There is so much to be done! We must light the fireplace, prepare food, and make sure that the house feels welcoming, yes?
   PL: Skończmy, zanim przyjedzie pan domu. Trzeba napalić w kominku, przygotować jedzenie i wszystko do powitania.
413. [Kwestia komentatora (Nelly) [announcer_specialcheer_13_1]] 알지? 버틀러들은 힘들어도 그 티가 나선 안 돼. 언제나 고개 펴고, 위풍당당하게 서 있는 거야.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_specialcheer_13_1].dlg
   limit: do 150 znaków
   EN: Remember! Butlers must never show signs of weakness or fatigue! Keep your chins up, backs straight, and walk tall!
   PL: Wiecie przecież: Butler może być zmęczony, ale nie wolno tego po nim poznać. Zawsze głowa w górze i postawa pełna godności.
414. [Kwestia komentatora (Nelly) [announcer_specialcheer_13_2]] 다들 지친 상태구나. 이따 오후 만찬 준비해야 하는 건 잊지 않았겠지? 기억해, 체력을 아껴놔야 한다는 걸.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_specialcheer_13_2].dlg
   limit: do 180 znaków
   EN: Everyone's a bit knackered today, aren't we? Remember, we have the afternoon meal to prepare later. Make sure to save your strengths, okay?
   PL: Wszyscy już opadli z sił. Nie zapomnieliście chyba, że potem trzeba przygotować popołudniowy obiad? Pamiętajcie, oszczędzajcie siły.
415. [Kwestia komentatora (Nelly) [announcer_enemy_break_13_1]] 지금이야말로 꿈.밤을 보여줄 시간이네. 지난번처럼 제대로 잠들지 못하게 하면 안 돼. 숙면을 취할 수 있게 해주자고.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_break_13_1].dlg
   limit: do 210 znaków
   EN: This really is the time for some sleepy smacks, isn't it! Let's give them the best and last sleep they shall ever have. We must do better than we did last time.
   PL: Teraz pora pokazać im senny kuksaniec. Nie może być jak ostatnio, żeby nie mogli porządnie zasnąć. Niech śpią głęboko.
416. [Kwestia komentatora (Nelly) [announcer_ally_break_13_1]] 아니, 아직은 너희가 잘 시간이 되진 않았어. 주인님이 잠에 들지도 않으셨는데 우리가 먼저 눈을 감아선 안 되잖아.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_ally_break_13_1].dlg
   limit: do 140 znaków
   EN: No, you can't go to sleep just yet. It is only right that we remain awake until Master goes to sleep, yes?
   PL: Nie, to jeszcze nie wasza pora na sen. Pan domu jeszcze nie zasnął, nie możemy zamknąć oczu przed nim.
417. [Kwestia komentatora (Nelly) [announcer_killenemy_13_1]] 좋아. 영영 깨어나시지 못하게 잘 재워드렸지? 편안해 보이는 얼굴이네.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_killenemy_13_1].dlg
   limit: do 120 znaków
   EN: Good. Did you put them to a nice eternal slumber? Good job. They're all sleeping like lambs.
   PL: Dobrze. Ułożyliście ich do snu, z którego się nie zbudzą? Jaką mają spokojną twarz.
418. [Kwestia komentatora (Nelly) [announcer_ally_dead_13_1]] 계약이 끝나버린 버틀러가 보이네. 그동안 수고 많았어… 비록 주인님은 모르시겠지만… 나는 네 희생을 기억할게.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_ally_dead_13_1].dlg
   limit: do 170 znaków
   EN: One of the Butlers' contract has been terminated. You worked hard. Master won't know of your sacrifice... but I will remember you.
   PL: Widzę Butlera, któremu skończył się kontrakt. Dziękuję za twój trud… Choć pan domu się nie dowie… ja zapamiętam twoje poświęcenie.
419. [Kwestia komentatora (Nelly) [announcer_enemy_adv_13_1]] 적들이 조금 기세등등해진 것 같은데, 이럴 때는 기죽지 말고 같이 노려봐야 해. 위엄있고 당당하게.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_adv_13_1].dlg
   limit: do 180 znaków
   EN: The enemies have gotten somewhat confident... don't let them see your weakness; look them right in the eyes. Gracefully yet with conviction.
   PL: Wrogowie chyba nabrali pewności siebie, a wtedy nie wolno się kulić, tylko patrzeć im prosto w oczy. Z godnością i dumą.
420. [Kwestia komentatora (Nelly) [announcer_ally_adv_13_1]] 우리가 우세한 상황이야. 어, 그렇다고 비스킷을 꺼내 먹으면서 싸우라는 얘기는 아니었는데…
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_ally_adv_13_1].dlg
   limit: do 170 znaków
   EN: We are on the winning side. Uh, I did not mean to say that you're allowed to munch on biscuits in the middle of the fight, however!
   PL: Mamy przewagę. Ojej, ale to nie znaczy, że wolno walczyć, chrupiąc herbatniki…
421. [Kwestia komentatora (Nelly) [announcer_danger_13_1]] 비틀거리고 있는 버틀러가 있구나. 누가 잠깐 정신 좀 차리도록 어깨라도 주물러줄래?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_danger_13_1].dlg
   limit: do 160 znaków
   EN: One of the Butlers are looking quite off-balance. Won't someone go and give them a nice shoulder massage to wake them up?
   PL: Jeden Butler się zatacza. Niech ktoś rozmasuje mu ramiona, żeby się ocknął.
422. [Kwestia komentatora (Nelly) [announcer_enemy_specialskill_13_1]] 적이 범상치 않은 공격을 해오려는 모양인데, 다들 차원가방 열 준비하고, 대비해.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_specialskill_13_1].dlg
   limit: do 130 znaków
   EN: Get ready to open your dimensional attache cases, everyone. Our foes are gearing up for something.
   PL: Wróg szykuje jakiś niezwykły atak, więc wszyscy przygotować teczki wymiarowe i w gotowości.
423. [Kwestia komentatora (Nelly) [announcer_enemy_specialgimmick_13_1]] 적이 희한한 공격을 준비하는 것 같은데, 볼꼴 못 볼 꼴 다 본 우리들한텐 다 거기서 거기 아니겠어?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_specialgimmick_13_1].dlg
   limit: do 140 znaków
   EN: The enemies are attempting something odd over there... But we've been through it all, yeah? We'll be ready.
   PL: Wróg szykuje chyba dziwaczny atak, ale dla nas, co już wszystko widzieli, to chyba jedno i to samo, prawda?
424. [Kwestia komentatora (Nelly) [announcer_advatk_physical_13_1]] 좋아, 알맞게 먼짓덩어리를 털어냈네. 그러니까 이젠 광을 내볼 차례겠지?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_advatk_physical_13_1].dlg
   limit: do 120 znaków
   EN: Good, we've dusted them all properly. Let's make sure to shine them next.
   PL: Dobrze, kurz porządnie wytrzepany. Teraz pora na polerowanie, prawda?
425. [Kwestia komentatora (Nelly) [announcer_disadvatk_physical_13_1]] 아이고, 엉뚱한 곳을 청소했나 보네. 정신 똑바로 차리고 다시 가보자.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_disadvatk_physical_13_1].dlg
   limit: do 120 znaków
   EN: Heavens, we must've cleaned the wrong room. Pay proper attention, and let's try this again.
   PL: Ojej, chyba posprzątaliśmy nie ten pokój. Skupcie się i spróbujmy jeszcze raz.
426. [Kwestia komentatora (Nelly) [announcer_advatk_attr_13_1]] 좋아, 적들이 싫어하는 음식이 뭐였는지 정확히 간파했네.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_advatk_attr_13_1].dlg
   limit: do 120 znaków
   EN: Very good! Now we know what kind of food our foes really hate.
   PL: Dobrze, trafnie rozpoznaliście, jakiego jedzenia wrogowie nie znoszą.
427. [Kwestia komentatora (Nelly) [announcer_disadvatk_attr_13_1]] 방금 공격은 별로 효과적이지 못했던 것 같아. 버틀러들은 언제나 상대를 주의깊게 관찰해야 한다고 내가 누누이 말했잖아.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_disadvatk_attr_13_1].dlg
   limit: do 160 znaków
   EN: That did not seem very effective, did it? Remember what I said: Butlers must always take care to closely observe their foes.
   PL: Ten atak chyba nie był zbyt skuteczny. Ileż razy mówiłam, że Butler zawsze musi uważnie obserwować przeciwnika.
428. [Kwestia komentatora (Nelly) [announcer_enemy_specialbuff_13_1]] 응? 적들의 기력이 갑자기 강해진 것 같은데? 우리 몰래 그럴싸한 차라도 우려내서 마신건가?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_specialbuff_13_1].dlg
   limit: do 120 znaków
   EN: Hm? They look oddly reinvigorated. Did they get themselves a cuppa while we weren't looking?
   PL: Hm? Wrogowie nagle nabrali sił? Czyżby zaparzyli sobie za naszymi plecami jakąś porządną herbatkę?
429. [Kwestia komentatora (Nelly) [announcer_enemy_specialdebuff_13_1]] 흠, 적들이 이상한 먼지를 잔뜩 뒤집어썼네. 탈탈 털어버리자고.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_specialdebuff_13_1].dlg
   limit: do 120 znaków
   EN: Hm. They're all covered in some strange dust... Let's put them all in the bin then, hmm?
   PL: Hm, wrogowie obsypali się jakimś dziwnym kurzem. Wytrzepmy ich porządnie.
430. [Kwestia komentatora (Nelly) [announcer_ally_specialbuff_13_1]] 와, 이거 잘 활용하면 우리한테 유리하게 될 수도 있겠는데?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_ally_specialbuff_13_1].dlg
   limit: do 120 znaków
   EN: Oh my! We could make good use of this effect, don't you think?
   PL: Och, jeśli dobrze to wykorzystamy, może wyjść nam na korzyść.
431. [Kwestia komentatora (Nelly) [announcer_ally_specialdebuff_13_1]] 이 정도야, 워더링하이츠의 폭풍까지 견딘 우리들한텐 아무것도 아닐 거야.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_ally_specialdebuff_13_1].dlg
   limit: do 120 znaków
   EN: We weathered the tempest of Wuthering Heights, haven't we? We can absolutely handle this.
   PL: Coś takiego to dla nas, którzy przetrwali burze Wuthering Heights, nic takiego.
432. [Kwestia komentatora (Nelly) [announcer_enemy_destroy_13_1]] 좋아, 부위 하나가 말끔하게 도려졌네. 마저 빗자루질을 해볼까?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_destroy_13_1].dlg
   limit: do 120 znaków
   EN: Very good! That was a clean cut of a part. Let's sweep the rest of them away, shall we?
   PL: Dobrze, jedna część gładko odcięta. Dokończymy zamiatanie?
433. [Kwestia komentatora (Nelly) [announcer_enemy_destroy_13_2]] 적의 부위가 파괴된 상태야. 개운하게 모조리 정리 정돈해 버리자?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_enemy_destroy_13_2].dlg
   limit: do 130 znaków
   EN: The enemy has a broken part. Let's clean up the rest of them, yes? It'll feel good, I promise.
   PL: Część wroga zniszczona. Uprzątnijmy wszystko do czysta, dobrze?
434. [Kwestia komentatora (Nelly) [announcer_round_takebigdmg_13_1]] 치명상을 입은 버틀러가 있네. 오늘 만찬 준비에는 제외시켜 줄 테니까 조금만 버텨줄래?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_round_takebigdmg_13_1].dlg
   limit: do 170 znaków
   EN: There is a badly wounded Butler there. Hold on just a little longer, and I will exempt you from the dinner preparation later!
   PL: Jeden Butler odniósł śmiertelne rany. Zwolnię cię dziś z przygotowań do kolacji, tylko wytrzymaj jeszcze chwilę, dobrze?
435. [Kwestia komentatora (Nelly) [announcer_round_takebigdmg_13_2]] 다들 그렇게 허약해서야 어떻게 버틀러라고 내세우고 다닐 수 있겠니? 이번 전투가 끝나면 내가 시범을 몇 가지 더 보여줘야겠네.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_round_takebigdmg_13_2].dlg
   limit: do 160 znaków
   EN: So weak! And you call yourselves Butlers? I suppose I shall have to give you a few more demonstrations after the battle.
   PL: Tacy słabi, a śmiecie nazywać się Butlerami? Po tej walce będę musiała pokazać wam jeszcze parę rzeczy.
436. [Kwestia komentatora (Nelly) [announcer_round_givebigdmg_13_1]] 적들이 저녁 만찬 냄새를 맡아버린 손님들처럼 비틀거리고 있네. 한 접시 근사하게 먹여줄까?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_round_givebigdmg_13_1].dlg
   limit: do 130 znaków
   EN: They're all stumbling about like hungry guests ready for dinner. Why don't we feed them a dish?
   PL: Wrogowie zataczają się jak goście, którzy poczuli zapach kolacji. Może podamy im porządne danie?
437. [Kwestia komentatora (Nelly) [announcer_round_givebigdmg_13_2]] 적들이 치명상을 입은 상태네. 자, 다들 팔 걷어붙이고! 저들이 편하게 잠들 수 있도록 침대보를 깔아주자고.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_round_givebigdmg_13_2].dlg
   limit: do 140 znaków
   EN: Some enemies are quite hurt. Right, all! Pull up your sleeves and prepare the bedsheets for them to rest on!
   PL: Wrogowie mają śmiertelne rany. No już, rękawy w górę! Rozścielmy im pościel, żeby wygodnie zasnęli.
438. [Kwestia komentatora (Nelly) [announcer_multikillenemy_13_1]] 훌륭한 버틀러의 자세야. 한 번에 여러 가지의 임무를 동시에 끝내면서 그다음 티타임까지 계획해 놓는 거지.
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_multikillenemy_13_1].dlg
   limit: do 140 znaków
   EN: What a flawless Butler you are. Effective multitasking and preparing for the upcoming tea time? Perfection.
   PL: Oto postawa wzorowego Butlera. Kończyć kilka zadań jednocześnie i od razu planować następną herbatkę.
439. [Kwestia komentatora (Nelly) [announcer_equip_13_1]] 다들 알다시피 워더링하이츠의 치프 버틀러, 넬리야. 자, 다들 기지개 한 번씩 펴주고… 이제 가볼까?
   źródło: BattleAnnouncerDlg/Announcer_Nellie_13.json :: dataList[id=announcer_equip_13_1].dlg
   limit: do 180 znaków
   EN: As you all know, I am Nelly, Chief Butler of Wuthering Heights. Everyone, give your limbs a nice big stretch... shall we get a move on?
   PL: Jak wszyscy wiecie, jestem Nelly, Chief Butler Wuthering Heights. No, każdy się przeciągnie… i ruszamy?

## Komentator bitwy [14]: Heathcliff (히스클리프)
- ID komentatora: `14` · pliki kwestii: BattleAnnouncerDlg/Announcer_Heathcliff_14.json

440. [Komentator [14] — nazwa] 히스클리프
   źródło: Announcer.json :: dataList[id=14].name
   limit: do 40 znaków
   EN: Heathcliff
   PL: Heathcliff
441. [Kwestia komentatora (Heathcliff) [announcer_cheer_14_1]] 어… 뭐야. 그… 크흠, 화이팅이다.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_cheer_14_1].dlg
   limit: do 120 znaków
   EN: Uh... I mean. Uh, Ahem. Good luck, mate.
   PL: Ee… no co. To… khm, do boju.
442. [Kwestia komentatora (Heathcliff) [announcer_cheer_14_2]] 가서 할 수 있는 건 다 해보고 오라고! 저거 다 한 주먹거리도 안 되는 놈들이니까!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_cheer_14_2].dlg
   limit: do 120 znaków
   EN: Do whatever you want out there! I'm sure you'll knock 'em all down with a single strike!
   PL: Idźcie i dajcie z siebie wszystko! Te gnojki nie są warte nawet jednej pięści!
443. [Kwestia komentatora (Heathcliff) [announcer_specialcheer_14_1]] 하… 옛날에도 이럴 때가 자주 있었지. 죄다 피떡이 되어가지고 죽을랑 말랑. …그래도 도망가는 건 모양 빠지잖냐?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_specialcheer_14_1].dlg
   limit: do 220 znaków
   EN: Haah... This ain't the first time I've seen this sorry sight. Bloodied, teetering on the brink of death... But we don't want to run away and look like cowards, yeah?
   PL: Ech… Dawniej też często tak bywało. Wszyscy krwawa miazga, ledwo zipią. …Ale uciekać to obciach, nie?
444. [Kwestia komentatora (Heathcliff) [announcer_specialcheer_14_2]] 이러다 다 죽겠네… 뭐, 시계 대가리도 있으니까 겁먹지 말고 일단 밀어붙여보지?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_specialcheer_14_2].dlg
   limit: do 170 znaków
   EN: You'll all get killed at this rate... Well, Clockhead's here to bring you back, so don't let that stop you! Keep pushing, yeah?
   PL: Zaraz wszyscy pozdychacie… Ale jest Zegarowy Łeb, więc bez pietra, napierajcie, co?
445. [Kwestia komentatora (Heathcliff) [announcer_enemy_break_14_1]] 저것들 너덜너덜하잖아! 일단 정신 못 차리는 놈 대가리부터 뭉개!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_break_14_1].dlg
   limit: do 140 znaków
   EN: Look at 'em, they're in tatters! That one's looking particularly knackered... smash that one's head in!
   PL: Te gnoje są cali poszarpani! Najpierw rozgniećcie łeb temu, co się słania!
446. [Kwestia komentatora (Heathcliff) [announcer_ally_break_14_1]] 아, 씨… 좀 피하면서 하라니까. 야, 저거 정신 차릴 때까지 앞에서 시선 좀 끌어줘야겠어.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_ally_break_14_1].dlg
   limit: do 170 znaków
   EN: Bloody hell... I told you to get out of the way, didn't I? Oi, someone! Draw the enemy's attention 'till that one gets back up.
   PL: Ach, szlag… Mówiłem, żeby robić uniki. Ej, trzeba odciągnąć ich uwagę, aż tamten się pozbiera.
447. [Kwestia komentatora (Heathcliff) [announcer_killenemy_14_1]] 하나 눕혔네. 이렇게 눕혀가다 보면 어느새 끝나는 게 싸움인 법이지.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_killenemy_14_1].dlg
   limit: do 150 znaków
   EN: One down. Keep knocking 'em down, and we'll be the only ones standing in the end. Now that's a proper fight, innit?
   PL: Jeden leży. Kładziesz ich po kolei i nim się obejrzysz, po bitce.
448. [Kwestia komentatora (Heathcliff) [announcer_ally_dead_14_1]] 시계 돌리느라 고생 좀 하겠다, 야. 뭐… 잘만 싸워보면 좀 덜 아프게 되살릴 수도 있지 않겠냐.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_ally_dead_14_1].dlg
   limit: do 200 znaków
   EN: Good luck turning the clock on that one... looks like it'll hurt. Oi, maybe there's a way to die in ways that are less painful for Clockhead to go through?
   PL: Ale się namęczysz z tym zegarem, co? No… jak się dobrze powalczy, może da się ich wskrzesić mniej boleśnie.
449. [Kwestia komentatora (Heathcliff) [announcer_enemy_adv_14_1]] 하, 이거 완전 조졌는데. 계속 해봐야 시계 돌릴 때 더 아프기만 하고 좋을 게 없을 것 같은데?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_adv_14_1].dlg
   limit: do 150 znaków
   EN: Hah, what a mess... You can keep going, but it'll just hurt more when you inevitably have to turn the clock later.
   PL: Ha, no to klapa na całej linii. Jak będziemy dalej się szarpać, to przy kręceniu zegarem tylko bardziej zaboli i tyle.
450. [Kwestia komentatora (Heathcliff) [announcer_ally_advex_14_1]] 그래. 결국 마지막까지 서 있는 놈이 이기는 거라니까? 잘 들어. 아픈 거 생각하지 말고 저 새끼 죽은 다음만 생각해. 그럼 공격이 더 매서워지거든?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_ally_advex_14_1].dlg
   limit: do 250 znaków
   EN: Right. What'd I say? The winner's always the last one standin'. Listen. Don't think about how much it'll hurt... think about what you'll do after that bloke's dead. It'll give you strength.
   PL: No. Mówiłem, że wygrywa ten, kto stoi do końca? Słuchaj. Nie myśl o bólu, myśl tylko, co będzie, jak ten sukinsyn zdechnie. Wtedy bijesz mocniej, kapujesz?
451. [Kwestia komentatora (Heathcliff) [announcer_danger_14_1]] 한 번 삐끗하면 그대로 나가리야. 생각 잘 해.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_danger_14_1].dlg
   limit: do 120 znaków
   EN: One little mistake and you'll be a goner! Think hard on it before makin' a move.
   PL: Jedna wpadka i po ptakach. Dobrze się zastanów.
452. [Kwestia komentatora (Heathcliff) [announcer_enemy_specialskill_14_1]] 야! 저 새끼 좀 봐! 뭐 또 이상한 짓 하려고 하잖아… 일단 피해!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_specialskill_14_1].dlg
   limit: do 120 znaków
   EN: Oi! Look at that twit over there! Something's goin' on... C'mon, hide!
   PL: Ej! Patrzcie na tego gnoja! Znowu coś dziwnego kombinuje… Na razie w nogi!
453. [Kwestia komentatora (Heathcliff) [announcer_enemy_specialgimmick_14_1]] 내가 이상한 기류는 기가 막히게 느끼거든? 저게 뭔가를 할 거 같기는 한데, 어떻게 해야 할지는 모르겠으니까 머리 좀 굴려봐.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_specialgimmick_14_1].dlg
   limit: do 190 znaków
   EN: I'm good at sussing things out, yeah? They're obviously about to do something, but I haven't a clue as to what. Think about it, why don't you?
   PL: Ja to dziwną atmosferę wyczuwam na kilometr, nie? To coś zaraz coś odwali, ale nie wiem, co robić, więc pogłówkuj trochę.
454. [Kwestia komentatora (Heathcliff) [announcer_advatk_physical_14_1]] 이런 건 몽둥이가 약이지! 그대로 두드려 패!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_advatk_physical_14_1].dlg
   limit: do 120 znaków
   EN: Violence really is the best solution, innit? Beat its arse!
   PL: Na takich tylko pała pomoże! Tłuc go!
455. [Kwestia komentatora (Heathcliff) [announcer_disadvatk_physical_14_1]] 그, 뭐냐… 거의 칼로 물 베기 아니냐. 아니, 베어지지 않는 정도는 아니긴 한데… 그래, 뭐. 두드리다 보면 깨지겠지.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_disadvatk_physical_14_1].dlg
   limit: do 180 znaków
   EN: That's uh... that ain't very effective, yeah? I mean, I suppose it wasn't completely useless, but... well, you'll get there eventually.
   PL: To, no… prawie jak cięcie wody nożem, co? Znaczy, coś tam się przecina… No dobra. Jak się dłużej potłucze, to pęknie.
456. [Kwestia komentatora (Heathcliff) [announcer_advatk_attr_14_1]] 오! 방금 좀 똑똑했다? 옛날에 조직에서 싸울 때도 두뇌파로 적을 다 밀어버리는 놈이 있었지.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_advatk_attr_14_1].dlg
   limit: do 130 znaków
   EN: Ooh! That was a smart move, yeah? Reminds me of the brainy sort I met back in my Syndicate days.
   PL: O! Ale to było sprytne, co? Dawniej w Syndykacie też był taki jeden mózgowiec, co rozwalał wrogów głową.
457. [Kwestia komentatora (Heathcliff) [announcer_disadvatk_attr_14_1]] 거… 흠. 내 입에서 멍청하냐는 소리는 안 나오게 해라.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_disadvatk_attr_14_1].dlg
   limit: do 120 znaków
   EN: That was... Hm. Don't make me call you stupid, now.
   PL: To… hm. Nie zmuszaj mnie, żebym cię nazwał debilem.
458. [Kwestia komentatora (Heathcliff) [announcer_enemy_specialbuff_14_1]] 단체로 왜 저렇게 떠들썩한 거야? 뭔가 싸한데…
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_specialbuff_14_1].dlg
   limit: do 120 znaków
   EN: What are all them sods all excited about? I've got a bad feeling about this...
   PL: Czego oni tak całą bandą hałasują? Coś mi tu śmierdzi…
459. [Kwestia komentatora (Heathcliff) [announcer_enemy_specialdebuff_14_1]] 야, 쟤네 완전 술에 꼴은 놈들처럼 흐느적거리는데?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_specialdebuff_14_1].dlg
   limit: do 120 znaków
   EN: Oi, they all look bloody pissed on liquor!
   PL: Ej, tamci się chwieją jak zalani w trupa!
460. [Kwestia komentatora (Heathcliff) [announcer_ally_specialbuff_14_1]] 오, 니네들 기분이 좋아 보인다? 뭐 재밌는 거라도 봤어?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_ally_specialbuff_14_1].dlg
   limit: do 120 znaków
   EN: Ooh, you're all full of beans! See anything funny?
   PL: O, a wy co tacy weseli? Widzieliście coś śmiesznego?
461. [Kwestia komentatora (Heathcliff) [announcer_ally_specialdebuff_14_1]] 왜 다 죽상인데? 인상 펴! 어디 초상이라도 났나…
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_ally_specialdebuff_14_1].dlg
   limit: do 120 znaków
   EN: What's up with the grimace? C'mon, smile! What, did someone die or something?
   PL: Czemu wszyscy z takimi grobowymi minami? Rozchmurzcie się! Pogrzeb jakiś czy co…
462. [Kwestia komentatora (Heathcliff) [announcer_enemy_destroy_14_1]] 캬~ 다리 한 쪽이 작살났네. 저러면 이제 매타작을 피할 방법이 없지!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_destroy_14_1].dlg
   limit: do 120 znaków
   EN: Niiiice~ You broke the sod's leg. It ain't running from this fight any time soon!
   PL: Ha~ jedna noga w drzazgach. Teraz już nie ucieknie przed laniem!
463. [Kwestia komentatora (Heathcliff) [announcer_enemy_destroy_14_2]] 아까부터 거슬리던 부위를 터트려버렸으니 어려울 것도 없네. 야, 조져!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_enemy_destroy_14_2].dlg
   limit: do 130 znaków
   EN: You destroyed the part that's been getting on my nerves. This is our chance! Lads, lasses! Get 'em!
   PL: Rozwaliliśmy tę część, co od początku mnie wkurzała, to już z górki. Ej, rozwalić go!
464. [Kwestia komentatora (Heathcliff) [announcer_round_takebigdmg_14_1]] 우왁! 아… 저건 진짜 아프겠는데. 야, 괜찮냐?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_round_takebigdmg_14_1].dlg
   limit: do 120 znaków
   EN: Woah! Ah... that looked like it hurt. You all right, mate?
   PL: Łoo! Ach… to musiało boleć. Ej, żyjesz?
465. [Kwestia komentatora (Heathcliff) [announcer_round_takebigdmg_14_2]] 방금 당한 건 좀 살펴보고 가야겠는데. 내가 아무리 덮어놓고 달려드는 놈이라도 이건 좀 아니야…
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_round_takebigdmg_14_2].dlg
   limit: do 190 znaków
   EN: Might want to get that looked at before we go rushing in again. I know I've a temper, but that looked bad even in my eyes. Take a moment to recover.
   PL: To, co nam przed chwilą przywalili, trzeba najpierw obejrzeć. Nawet ja, co walę na oślep, wiem, że to przegięcie…
466. [Kwestia komentatora (Heathcliff) [announcer_round_givebigdmg_14_1]] 예사롭지가 않은데…? 아주 작살을 내놨어!
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_round_givebigdmg_14_1].dlg
   limit: do 120 znaków
   EN: Blimey, that was some strike! You left 'em in shambles!
   PL: Niezłe…? Rozwaliliście go w drobny mak!
467. [Kwestia komentatora (Heathcliff) [announcer_round_givebigdmg_14_2]] 헹. 저 새끼, 팔 다리 다 털렸는데 이제 뭐 어쩔건데? 야! 아까는 좋았다?
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_round_givebigdmg_14_2].dlg
   limit: do 130 znaków
   EN: Heh, that cost 'em an arm and a leg... what now? Oi, that was a bloody amazing strike, by the way!
   PL: Heh. Ten sukinsyn ma połamane ręce i nogi, to co teraz zrobi? Ej! Przed chwilą było nieźle, co?
468. [Kwestia komentatora (Heathcliff) [announcer_multikillenemy_14_1]] 혼자서… 뭘 어떻게 한 거야? 야, 좀… 그런 건 배우자. 나도.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_multikillenemy_14_1].dlg
   limit: do 120 znaków
   EN: You did that... all on your own? Teach me how to do that, too.
   PL: Sam… jak ty to zrobiłeś? Ej… takich rzeczy to się nauczę. Też.
469. [Kwestia komentatora (Heathcliff) [announcer_equip_14_1]] 캐시를 만나면 무슨 말을 해야 되지…  아, 녹음 들어갔다고. 흠, 마이크 잡고 이러는 거 익숙하진 않은데. 뭐, 해보지.
   źródło: BattleAnnouncerDlg/Announcer_Heathcliff_14.json :: dataList[id=announcer_equip_14_1].dlg
   limit: do 200 znaków
   EN: What should I tell Cathy when I finally see her...? Oh, the recording's started already? Ahem. I ain't too used to this mic business... but let's go.
   PL: Co ja powiem Cathy, jak ją spotkam… Ach, już nagrywa? Hm, nie przywykłem do gadania do mikrofonu. No, spróbujmy.

## Komentator bitwy [15]: Samjo (삼조)
- ID komentatora: `15` · pliki kwestii: BattleAnnouncerDlg/Announcer_Samjo_15.json

470. [Komentator [15] — nazwa] 삼조
   źródło: Announcer.json :: dataList[id=15].name
   limit: do 40 znaków
   EN: Samjo
   PL: Samjo
471. [Kwestia komentatora (Samjo) [announcer_cheer_15_1]] 알다시피 전 감성적인 말을 하는 것에 능숙한 편은 아닙니다. 입에 발린 공감보다는 신속한 해결이 우선 아니겠습니까.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_cheer_15_1].dlg
   limit: do 220 znaków
   EN: As you are well aware, I am not very skilled at providing emotional support. A quick solution is always preferable to sweet but empty words of commiseration, isn't it?
   PL: Jak państwo wiedzą, nie jestem biegły w mówieniu rzeczy uczuciowych. Czy szybkie rozwiązanie nie jest ważniejsze od gładkich słów współczucia?
472. [Kwestia komentatora (Samjo) [announcer_cheer_15_2]] 동랑님 지시로 응원용 파이를 사 오긴 했지만, 여건상 드시기 힘드시기에 제가 대신해서 먹어드리겠습니다. (우물우물)
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_cheer_15_2].dlg
   limit: do 250 znaków
   EN: I have purchased some pies of encouragement on the way as per Chief Dongrang's orders, but I don't suppose you are in any state to consume them. Please enjoy it vicariously through me. (nom)
   PL: Na polecenie dyrektora Dongranga kupiłem paszteciki na pokrzepienie, ale skoro państwo nie są w stanie ich zjeść, zjem je w państwa imieniu. (mlask, mlask)
473. [Kwestia komentatora (Samjo) [announcer_specialcheer_15_1]] 질문 드립니다. 직원들의 체력이 얼마 남지 않았습니다만, 재생 앰플이라도 주입시킬 예정이신가요?
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_specialcheer_15_1].dlg
   limit: do 150 znaków
   EN: Question. I see that your employees are in a critical state. Do you plan to inject them with regeneration ampules?
   PL: Pytanie. Pracownikom zostało niewiele zdrowia. Czy planują państwo wstrzyknąć im ampułki regeneracyjne?
474. [Kwestia komentatora (Samjo) [announcer_specialcheer_15_2]] 직원들을 살펴봐야 할 때인 것 같습니다. 다들 비실비실한 표정이 되지 않았습니까.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_specialcheer_15_2].dlg
   limit: do 130 znaków
   EN: It is time to take a closer look at your own employees. They all look a bit dazed, don't they?
   PL: Chyba czas przyjrzeć się pracownikom. Czyż nie mają wszyscy wyjątkowo wątłych min?
475. [Kwestia komentatora (Samjo) [announcer_enemy_break_15_1]] 앞에 휘청거리는 적이 있군요. 저 정도면 꿀밤 한 대만 이렇게… 딱! 때리면, 쉽게 처리할 수 있겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_break_15_1].dlg
   limit: do 130 znaków
   EN: There's an off-balance enemy. You could easily knock them down with a quick tap to their forehead.
   PL: Przed nami chwiejący się wróg. Takiego wystarczy jeden pstryczek w czoło… o tak, pstryk! I po sprawie.
476. [Kwestia komentatora (Samjo) [announcer_ally_break_15_1]] 주의하십시요. 직원 중에 비실거리는 자가 있습니다. 아, 원하신다면 30% 할인된 가격으로 재생 앰플을 제공할 수도 있습니다만.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_ally_break_15_1].dlg
   limit: do 210 znaków
   EN: Warning. Some employees are looking rather disheveled. Oh, I am quite willing to provide you a 30% discount on our collection of regeneration ampules, by the way.
   PL: Uwaga. Jeden z pracowników ledwo się trzyma. Ach, jeśli państwo sobie życzą, mogę zaoferować ampułki regeneracyjne z rabatem 30%.
477. [Kwestia komentatora (Samjo) [announcer_killenemy_15_1]] 적의 숨이 끊겼습니다. 동랑님이 보고 계셨다면 좋았을텐데요. 평소에 제게 싸움엔 어떤 재능도 없을거라고 놀리셨거든요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_killenemy_15_1].dlg
   limit: do 180 znaków
   EN: The enemy is neutralized. Chief Dongrang should have seen that... He always teased me for having no talent when it comes to fighting.
   PL: Wróg wyzionął ducha. Szkoda, że dyrektor Dongrang tego nie widział. Zawsze drwił, że nie mam za grosz talentu do walki.
478. [Kwestia komentatora (Samjo) [announcer_ally_dead_15_1]] 저런, 직원의 목숨이 완전히 끊어졌군요. 저희 회사는 사망한 직원이 있으면 두 시간 동안 애도의 시간을 가져야 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_ally_dead_15_1].dlg
   limit: do 170 znaków
   EN: Gracious. An employee is completely dead. As per our company policy, we will hold a two-hour moment of silence for the deceased.
   PL: Ojej, życie pracownika zgasło całkowicie. W naszej firmie po śmierci pracownika obowiązują dwie godziny żałoby.
479. [Kwestia komentatora (Samjo) [announcer_enemy_adv_15_1]] 적들이 우세하고 있는 상황입니다만, 괜찮습니다. 제가 어떻게 이달의 최우수부서상을 쟁취할 수 있었는지 보여드리죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_adv_15_1].dlg
   limit: do 180 znaków
   EN: The enemy has the upper hand... but there is no need to worry. I will show you how I managed to claim us the Department of the Month award.
   PL: Wrogowie mają przewagę, ale nic nie szkodzi. Pokażę państwu, jak zdobyłem nagrodę dla najlepszego działu miesiąca.
480. [Kwestia komentatora (Samjo) [announcer_ally_adv_15_1]] 직원들이 유리한 조건에 있습니다. 아, 동랑님이 말씀하시길, 이번 전투가 성공적으로 끝난다면 근사한 회식에 데려가주신다 하더군요. S사 투뿔 소고기로.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_ally_adv_15_1].dlg
   limit: do 250 znaków
   EN: The employees are at an advantage. Oh, Chief Dongrang just told us that he will take us all to a fancy team dinner if we ace this battle. There will be prime beef imported straight from S Corp.
   PL: Pracownicy są w korzystnym położeniu. Ach, dyrektor Dongrang mówi, że jeśli ta walka zakończy się sukcesem, zabierze nas na wystawną kolację firmową. Wołowina 1++ z S Corp.
481. [Kwestia komentatora (Samjo) [announcer_danger_15_1]] 네, 아군 하나가 (우물우물) 목숨이 얼마 남지 않았습니다. (우물우물). 음… 역시, 후추고추상추카레맛 파이가 단연코 1순위군요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_danger_15_1].dlg
   limit: do 220 znaków
   EN: Yes, one of your allies (chewing noises) is nearly dead. (more chewing noises). Mm... The pepper chili lettuce curry-flavored pie certainly has the best flavor profile.
   PL: Tak, jeden z sojuszników (mlask, mlask) ma przed sobą niewiele życia. (mlask, mlask). Hm… Jednak pieprzowo-paprykowo-sałatowo-curry to zdecydowanie numer jeden wśród pasztecików.
482. [Kwestia komentatora (Samjo) [announcer_enemy_specialskill_15_1]] 적이 곧 강력한 한방을 보여줄 것 같은데요, 이렇게 된 거, 그대로 받아쳐서 홈런을 시켜보는 건 어떨까요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_specialskill_15_1].dlg
   limit: do 150 znaków
   EN: The enemy is gearing up to throw us a curveball. Why not prepare the employees so they can turn it into a home-run?
   PL: Wróg zaraz wyprowadzi potężny cios. Skoro tak, to może odbić go i zrobić z tego home run?
483. [Kwestia komentatora (Samjo) [announcer_enemy_specialgimmick_15_1]] 적이 희한한 공격을 사용하려고 하는군요. 개인적으로 전 야비한 방법을 사용하는 건 좋아하지 않습니다. 모름지기 전투는 정정당당해야지 않겠습니까.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_specialgimmick_15_1].dlg
   limit: do 180 znaków
   EN: The enemies are attempting an odd tactic. I personally detest such duplicitous methods. A fight has to be fair and square, don't you agree?
   PL: Wróg zamierza użyć dziwacznego ataku. Osobiście nie lubię podłych metod. Walka powinna być przecież uczciwa.
484. [Kwestia komentatora (Samjo) [announcer_advatk_physical_15_1]] 방금의 일격은 매우 좋았습니다. 제가 만약 도시에서 야구선수가 되어 홈런을 날렸더라면 이런 기분이지 않았을까 싶군요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_advatk_physical_15_1].dlg
   limit: do 140 znaków
   EN: Impressive strike. I suppose this is what a home-run would feel like, had I been a big-City baseball player.
   PL: To uderzenie było bardzo dobre. Gdybym był baseballistą w Mieście i wybił home run, pewnie czułbym się podobnie.
485. [Kwestia komentatora (Samjo) [announcer_disadvatk_physical_15_1]] 상성이 나쁜 공격이었습니다. 비유하자면, 깊이도 모를 웅덩이에 다이빙을 하는 꼴이랄까요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_disadvatk_physical_15_1].dlg
   limit: do 230 znaków
   EN: That attack did not match the type of attack the enemy is weak to. If I had to make a comparison, I would compare your strategy to diving headfirst into an unfathomably deep pool.
   PL: Atak o złej zgodności typów. Porównałbym to do skoku na główkę do sadzawki o nieznanej głębokości.
486. [Kwestia komentatora (Samjo) [announcer_advatk_attr_15_1]] 꽤 잘 먹혀들어가는 공격이었습니다. 제 지시를 정확하게 이해하셨군요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_advatk_attr_15_1].dlg
   limit: do 120 znaków
   EN: Quite an effective attack. I see that my orders were perfectly executed.
   PL: Atak wszedł całkiem dobrze. Państwo dokładnie zrozumieli moje polecenia.
487. [Kwestia komentatora (Samjo) [announcer_disadvatk_attr_15_1]] 반박합니다. 방금의 공격은 전혀 효율적이지 못했습니다. 제가 잠시라도 한눈을 팔면 이렇게 되는군요…
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_disadvatk_attr_15_1].dlg
   limit: do 170 znaków
   EN: Allow me to retort. Your attack was completely ineffective. Clearly, this is what happens when I look away even for a second...
   PL: Sprzeciw. Ten atak był zupełnie nieefektywny. Wystarczy, że na chwilę odwrócę wzrok, i proszę…
488. [Kwestia komentatora (Samjo) [announcer_enemy_specialbuff_15_1]] 적이 유리한 효과를 지니고 있습니다. 하지만 명심하세요, 위기는 곧 기회라는 말이 있습니다. 전 이 말로 43개의 회사의 서류를 통과했죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_specialbuff_15_1].dlg
   limit: do 250 znaków
   EN: There is something powering up the enemy. But do remember: in every peril is an opportunity waiting to be found. That's the quote I used to get through 43 different companies' document screenings.
   PL: Wróg korzysta z korzystnego efektu. Ale proszę pamiętać: kryzys to szansa. Tym hasłem przeszedłem selekcję dokumentów w 43 firmach.
489. [Kwestia komentatora (Samjo) [announcer_enemy_specialdebuff_15_1]] 적이 불리한 상황에 놓인 것 같군요. 네. 바로 이때, 뒤통수를 치는 겁니다.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_specialdebuff_15_1].dlg
   limit: do 120 znaków
   EN: The enemy is at a disadvantage. This is the perfect time to stab them in the back.
   PL: Wróg chyba znalazł się w niekorzystnym położeniu. Tak. Właśnie teraz wbijamy mu nóż w plecy.
490. [Kwestia komentatora (Samjo) [announcer_ally_specialbuff_15_1]] 여러분들에게 유리한 효과가 적용되었습니다. 뭐, 제가 제공한 것은 아니긴 하지만, 마음 놓고 공격하십시오.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_ally_specialbuff_15_1].dlg
   limit: do 160 znaków
   EN: You are now all under the influence of a positive effect. Well, not that it's my doing, but... please do enjoy anyway.
   PL: Państwo są pod wpływem korzystnego efektu. Wprawdzie nie ja go zapewniłem, ale proszę śmiało atakować.
491. [Kwestia komentatora (Samjo) [announcer_ally_specialdebuff_15_1]] 여러분들에게 불리한 효과가 적용되었군요. 방심이라도 하다간 바로 몰살당할 수도 있을테니 침착하게 준비해야겠군요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_ally_specialdebuff_15_1].dlg
   limit: do 150 znaków
   EN: You are now all under the influence of a negative effect. Keep your guard up, or be prepared to get wiped out.
   PL: Państwo są pod wpływem niekorzystnego efektu. Jedna chwila nieuwagi i może dojść do wybicia całego zespołu, więc należy spokojnie się przygotować.
492. [Kwestia komentatora (Samjo) [announcer_enemy_destroy_15_1]] 적들의 부위가 파괴되었습니다. 치킨으로 말하자면 통닭에서 닭다리 하나가 뜯어내진 꼴이랄까요. 볼품 없어졌다는 뜻이죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_destroy_15_1].dlg
   limit: do 170 znaków
   EN: You've destroyed a part. I'd say the enemy is now like fried chicken without the drumsticks. Can't get much worse than that, can it?
   PL: Część wroga została zniszczona. Mówiąc językiem kurczaka: to jak pieczony kurczak bez jednego udka. Czyli stracił cały urok.
493. [Kwestia komentatora (Samjo) [announcer_enemy_destroy_15_2]] 부위가 파괴된 적이 있습니다. 그 부분을 집중적으로 노리면서 파고들어보죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_enemy_destroy_15_2].dlg
   limit: do 120 znaków
   EN: One of your enemies has a broken part. Focus your attacks there.
   PL: Jeden z wrogów ma zniszczoną część. Celujmy właśnie tam i wbijajmy się głębiej.
494. [Kwestia komentatora (Samjo) [announcer_round_takebigdmg_15_1]] 직원들이 상당히 많은 피해를 입은 상태입니다. 이번 전투가 끝나면 각자 자리에 영양제 하나씩 놔두는 것이 어떻겠습니까.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_round_takebigdmg_15_1].dlg
   limit: do 150 znaków
   EN: Several of the employees are hurt. Why don't you hand out some nutrient supplements for them after this battle?
   PL: Pracownicy ponieśli spore obrażenia. Może po walce postawić każdemu na biurku buteleczkę suplementu?
495. [Kwestia komentatora (Samjo) [announcer_round_takebigdmg_15_2]] 직원의 상태가 영… 그닥이군요. 이럴 때 사기를 북돋을 수 있는 방법을 알고 있습니다. 이번 전투만 끝나면 휴가를 보내준다고 하는 겁니다. 성공률은 100%죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_round_takebigdmg_15_2].dlg
   limit: do 240 znaków
   EN: An employee is... under quite the stress. Here's a quick way to raise their morale: tell them that you'll reward them with free-to-use PTO as soon as this fight's over. Works every time.
   PL: Stan pracownika jest… taki sobie. Znam sposób na podniesienie morale w takich chwilach. Obiecać urlop po zakończeniu tej walki. Skuteczność 100%.
496. [Kwestia komentatora (Samjo) [announcer_round_givebigdmg_15_1]] 적이 치명적인 피해를 입었군요. 역시 유능한 자가 마이크를 잡으니 전투도 손쉽게 이뤄지네요. 아, 감사의 인사는 괜찮습니다.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_round_givebigdmg_15_1].dlg
   limit: do 200 znaków
   EN: The enemy is critically wounded. It's clear that having someone competent on the mic is helping with your team's performance. Oh, no need to thank me.
   PL: Wróg odniósł śmiertelne obrażenia. Jak widać, gdy mikrofon trzyma ktoś kompetentny, walka idzie gładko. Ach, podziękowania zbędne.
497. [Kwestia komentatora (Samjo) [announcer_round_givebigdmg_15_2]] 자, 이대로만 가면 될 것 같습니다. 최우수부서상이 곧 머지않았습니다. 높은 분들이 저를 지켜봐 주시겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_round_givebigdmg_15_2].dlg
   limit: do 160 znaków
   EN: Good. Let's keep going at this pace. The Department of the Year trophy is almost ours; the higher-ups will be watching me.
   PL: No proszę, wystarczy tak dalej. Nagroda dla najlepszego działu jest tuż-tuż. Ważne osobistości na pewno mnie obserwują.
498. [Kwestia komentatora (Samjo) [announcer_multikillenemy_15_1]] 방금 직원이 큰 성과를 냈습니다. 아마 85% 정도는 저의 덕일 테지만. 생색이 아니라 사실에 기초한 통계입니다.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_multikillenemy_15_1].dlg
   limit: do 250 znaków
   EN: One of the employees has displayed a superb performance. 85% of that performance could be attributed to my assistance, however. This is not a boast; it is a fact-based statistical conclusion.
   PL: Pracownik właśnie osiągnął znakomity wynik. Choć zapewne w 85% to moja zasługa. To nie przechwałki, tylko statystyka oparta na faktach.
499. [Kwestia komentatora (Samjo) [announcer_equip_15_1]] 반갑습니다. K사 식량자원개량부 연구소 소속 삼조입니다. K사의 적출 업무를 돕기 위해 파견되었습니다. 이 시청각 자료가 도움이 되면 좋겠군요.
   źródło: BattleAnnouncerDlg/Announcer_Samjo_15.json :: dataList[id=announcer_equip_15_1].dlg
   limit: do 260 znaków
   EN: Pleasure. Samjo from the Food Resource Development Department's Research Center. I've been dispatched to help with a K Corp. excision mission. Hopefully my audiovisual assistance may be of help to you.
   PL: Miło mi. Samjo z laboratorium Działu Ulepszania Zasobów Żywności K Corp. Oddelegowano mnie do pomocy przy zadaniu ekscyzji K Corp. Mam nadzieję, że ten materiał audiowizualny się przyda.

## Komentator bitwy [16]: Yesod (예소드)
- ID komentatora: `16` · pliki kwestii: BattleAnnouncerDlg/Announcer_Yesod_16.json

500. [Komentator [16] — nazwa] 예소드
   źródło: Announcer.json :: dataList[id=16].name
   limit: do 40 znaków
   EN: Yesod
   PL: Yesod
501. [Kwestia komentatora (Yesod) [announcer_cheer_16_1]] 직원들 복장 점검은 다 마치셨습니까. 특히 저번처럼 소매 단추를 달랑거리는 채로 제압하는 직원이 보여서는…
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_cheer_16_1].dlg
   limit: do 210 znaków
   EN: Have you completed your employees' uniform inspections? Should I see any other employee engaging in Suppression with their sleeves unbuttoned like last time...
   PL: Czy zakończył pan kontrolę umundurowania pracowników? Zwłaszcza gdybym znów, jak ostatnio, zobaczył pracownika, który tłumi obiekt z dyndającym guzikiem przy mankiecie…
502. [Kwestia komentatora (Yesod) [announcer_cheer_16_2]] 응원도 결국은 나약한 자들이나 듣고 싶어하는 위안일 뿐입니다. 정보팀은 좀 더 가치있는 걸 추구하는 부서 아니겠습니까.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_cheer_16_2].dlg
   limit: do 190 znaków
   EN: 'Cheers' are nothing more than placation sought by those weak of will. The Information Team endeavors for something more... worthwhile, don't we?
   PL: Doping to tylko pociecha, której pragną słabi. Czyż Zespół Informacji nie dąży do czegoś bardziej wartościowego?
503. [Kwestia komentatora (Yesod) [announcer_specialcheer_16_1]] 대부분의 상태가 좋지 않다는 건 알고 있습니다. 신속하게 전투를 마쳐보죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_specialcheer_16_1].dlg
   limit: do 150 znaków
   EN: I understand that most employees are currently under a lot of stress. Let us quickly see this battle to the end.
   PL: Wiem, że większość jest w złym stanie. Zakończmy walkę szybko.
504. [Kwestia komentatora (Yesod) [announcer_specialcheer_16_2]] 전 힘내자는 말 따위는 하지 않습니다. 이곳에서 그만큼 의미 없고 비효율적인 인사는 없을 테니까요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_specialcheer_16_2].dlg
   limit: do 140 znaków
   EN: No other expression is as meaningless and inefficient as that "cheer up". That is why I refuse to say it.
   PL: Nie mówię żadnego “głowa do góry”. Trudno tu o bardziej bezsensowne i nieefektywne słowa.
505. [Kwestia komentatora (Yesod) [announcer_enemy_break_16_1]] 제압 개체의 상태가 좋지 않습니다. 제대로 된 일격만 가한다면, 효율적인 효과를 이끌어낼 수 있겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_break_16_1].dlg
   limit: do 130 znaków
   EN: The Suppression target is cornered. You could yield a very effective result with a proper strike.
   PL: Obiekt do stłumienia jest w złym stanie. Jeden porządny cios przyniesie efektywny skutek.
506. [Kwestia komentatora (Yesod) [announcer_enemy_break_16_2]] 개체가 우리의 마지막 일격만을 기다리고 있는 상태입니다. 효율적으로 처리해보죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_break_16_2].dlg
   limit: do 120 znaków
   EN: The entity is waiting for us to strike it down. Let's take care of this efficiently.
   PL: Obiekt czeka już tylko na nasz ostatni cios. Załatwmy to efektywnie.
507. [Kwestia komentatora (Yesod) [announcer_ally_break_16_1]] 상태가 좋지 않은 직원이 있다는 건 알고 있습니다. 애매한 동정심은 버려주시겠습니까.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_break_16_1].dlg
   limit: do 140 znaków
   EN: Yes, I am aware that there are wounded employees. Please, discard your half-hearted sense of empathy.
   PL: Wiem, że jest pracownik w złym stanie. Proszę porzucić to połowiczne współczucie.
508. [Kwestia komentatora (Yesod) [announcer_ally_break_16_2]] 평정심을 잃은 직원이 있습니다. 적에게 간파되지 않게 주의하도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_break_16_2].dlg
   limit: do 130 znaków
   EN: One of the employees has lost their cool. Be careful not to let the enemy know of this weakness.
   PL: Jeden z pracowników stracił równowagę ducha. Uważajmy, by wróg tego nie przejrzał.
509. [Kwestia komentatora (Yesod) [announcer_killenemy_16_1]] 제압 개체 하나를 처리했습니다. 남은 개체들도 같은 기세로 처리해보죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_killenemy_16_1].dlg
   limit: do 120 znaków
   EN: Suppression target defeated. Let us deal with the remaining entities with the same efficacy.
   PL: Jeden obiekt do stłumienia zneutralizowany. Pozostałymi zajmijmy się w tym samym tempie.
510. [Kwestia komentatora (Yesod) [announcer_ally_dead_16_1]] 인력에 손실이 발생했습니다. 실책을 따지기엔 상황이 좋지 않으니, 서둘러 가보죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_dead_16_1].dlg
   limit: do 140 znaków
   EN: We have suffered some losses in personnel. This urgency takes precedence to pointing fingers. Let us hurry.
   PL: Ponieśliśmy straty w personelu. Sytuacja nie pozwala na rozliczanie błędów, więc pośpieszmy się.
511. [Kwestia komentatora (Yesod) [announcer_enemy_adv_16_1]] 개체들이 더 월등한 환경에 놓여있습니다. 이 정도로 저들이 우세를 점할 줄은 몰랐는데, 정보의 부족이군요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_adv_16_1].dlg
   limit: do 190 znaków
   EN: The entities have an edge over us at the moment. I did not expect this much disparity in capabilities; we lacked enough information to predict this.
   PL: Obiekty są w znacznie lepszym położeniu. Nie sądziłem, że aż tak zyskają przewagę. Brak informacji.
512. [Kwestia komentatora (Yesod) [announcer_ally_adv_16_1]] 저희가 우세한 상황입니다. 이미 매뉴얼을 대여섯 번은 어긴 직원들도 보이는데, 이 책임은 다음에 묻도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_adv_16_1].dlg
   limit: do 220 znaków
   EN: We have an edge over them. I am already seeing several employees who have broken the rules as written in the manual... but I will press upon this matter at a later time.
   PL: Mamy przewagę. Widzę już pracowników, którzy złamali instrukcję po pięć, sześć razy, ale z tego rozliczę ich później.
513. [Kwestia komentatora (Yesod) [announcer_danger_16_1]] 사망 위험에 노출되어 있는 직원이 있습니다. 집중을 부탁드리겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_danger_16_1].dlg
   limit: do 120 znaków
   EN: An employee is at risk of death. Please focus.
   PL: Jeden z pracowników jest zagrożony śmiercią. Proszę o skupienie.
514. [Kwestia komentatora (Yesod) [announcer_enemy_specialskill_16_1]] 개체들이 강력한 공격을 가했군요. 저희 쪽에서 적지 않는 피해가 예상됩니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_specialskill_16_1].dlg
   limit: do 140 znaków
   EN: The entities have struck a powerful blow against our employees. I expect that we will suffer heavy damage.
   PL: Obiekty zadały potężny cios. Należy się spodziewać niemałych strat po naszej stronie.
515. [Kwestia komentatora (Yesod) [announcer_enemy_specialgimmick_16_1]] 개체들이 예측하기 힘든 작전을 펼치려는 듯하군요. 주의해서 관찰을 지속해주십시오.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_specialgimmick_16_1].dlg
   limit: do 130 znaków
   EN: It is difficult to read their current strategy. Please focus, and carefully observe their movements.
   PL: Obiekty zamierzają chyba przeprowadzić trudną do przewidzenia operację. Proszę dalej uważnie obserwować.
516. [Kwestia komentatora (Yesod) [announcer_advatk_physical_16_1]] 올바른 방법으로 개체에게 일격을 가했군요. 이것이 바로 정보의 힘입니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_advatk_physical_16_1].dlg
   limit: do 120 znaków
   EN: That was the correct way to strike that entity. This is the power of intelligence.
   PL: Właściwy sposób uderzenia w obiekt. Oto potęga informacji.
517. [Kwestia komentatora (Yesod) [announcer_disadvatk_physical_16_1]] 비효율적인 공격이었습니다. 보아하니 개체에 관한 기록을 제대로 펼쳐보지도 않은 직원이 있는 듯하군요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_disadvatk_physical_16_1].dlg
   limit: do 160 znaków
   EN: That was an inefficient strike. I see that some employees have clearly neglected to even skim over the enemy records.
   PL: Nieefektywny atak. Jak widać, któryś pracownik nawet nie zajrzał do dokumentacji obiektu.
518. [Kwestia komentatora (Yesod) [announcer_advatk_attr_16_1]] 개체의 약점을 정확히 꿰뚫었습니다. 준비를 철저히 했나 보군요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_advatk_attr_16_1].dlg
   limit: do 120 znaków
   EN: A precise strike against their weakness. I see that you have come here prepared.
   PL: Trafnie przejrzano słaby punkt obiektu. Widać przygotowania były gruntowne.
519. [Kwestia komentatora (Yesod) [announcer_disadvatk_attr_16_1]] 개체의 정보와는 상반된 속성의 공격이었습니다. 명색이 정보팀인데, 정보에 대한 활용도가 낮으면 곤란합니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_disadvatk_attr_16_1].dlg
   limit: do 150 znaków
   EN: That was not an effective type of attack against this entity. Please, we are the 'Information' Team. Make use of it.
   PL: Atak typu sprzecznego z danymi obiektu. Jesteśmy Zespołem Informacji, niewykorzystywanie informacji jest niedopuszczalne.
520. [Kwestia komentatora (Yesod) [announcer_enemy_specialbuff_16_1]] 개체가 유리한 조건에 놓여 있는 것 같은데, 더 꼼꼼히 관찰해보도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_specialbuff_16_1].dlg
   limit: do 120 znaków
   EN: It appears that the entity has a certain advantage. Let's keep our eyes on that one.
   PL: Obiekt chyba znalazł się w korzystnym położeniu. Obserwujmy go dokładniej.
521. [Kwestia komentatora (Yesod) [announcer_enemy_specialdebuff_16_1]] 개체가 불리한 조건에 놓여 있습니다. 저희에게 어떤 식으로 활용하면 좋을지 파악하며 임하도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_specialdebuff_16_1].dlg
   limit: do 150 znaków
   EN: The entity is at a certain disadvantage. Now, let's think about how we can exploit this opportunity to our benefit.
   PL: Obiekt jest w niekorzystnym położeniu. Działajmy, ustalając, jak najlepiej to wykorzystać.
522. [Kwestia komentatora (Yesod) [announcer_ally_specialbuff_16_1]] 저희에게 유리한 상황입니다. 이대로 승리까지 이끌어가 보도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_specialbuff_16_1].dlg
   limit: do 120 znaków
   EN: We have the upper hand. Victory may not be so far if we were to push on.
   PL: Sytuacja jest dla nas korzystna. Doprowadźmy ją tak do zwycięstwa.
523. [Kwestia komentatora (Yesod) [announcer_ally_specialdebuff_16_1]] 개체가 술수를 쓴 것 같습니다. 예측한 것보다 더 시간이 걸릴 수도 있겠군요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_ally_specialdebuff_16_1].dlg
   limit: do 120 znaków
   EN: The entity has done... something. This battle may take longer than I had anticipated.
   PL: Obiekt chyba zastosował jakiś podstęp. Może to potrwać dłużej, niż przewidywałem.
524. [Kwestia komentatora (Yesod) [announcer_enemy_destroy_16_1]] 개체의 부위가 파괴되었습니다. 대응 매뉴얼을 어느정도 숙지하셨나 보군요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_destroy_16_1].dlg
   limit: do 120 znaków
   EN: An entity's part is broken. I see that you have at least read the manual.
   PL: Część obiektu zniszczona. Widać instrukcja postępowania została w jakimś stopniu przyswojona.
525. [Kwestia komentatora (Yesod) [announcer_enemy_destroy_16_2]] 부위가 손상된 개체가 있습니다. 다른 부위도 빠르게 파괴해버리도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_destroy_16_2].dlg
   limit: do 120 znaków
   EN: There is an entity with a broken part. Quickly destroy its other parts as well.
   PL: Jeden obiekt ma uszkodzoną część. Zniszczmy szybko także pozostałe.
526. [Kwestia komentatora (Yesod) [announcer_enemy_destroy_16_3]] 개체는 현재 부위가 손상되어 있는 상태입니다. 저희에겐 더할 나위 없이 유리한 상태죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_enemy_destroy_16_3].dlg
   limit: do 120 znaków
   EN: The entity has a broken part. The circumstances could not be more ideal for us.
   PL: Obiekt ma obecnie uszkodzoną część. To dla nas sytuacja korzystna jak żadna inna.
527. [Kwestia komentatora (Yesod) [announcer_round_takebigdmg_16_1]] 치명상을 입은 직원이 있군요. 매일 말하는 거지만, 모든 죽음은 의미가 없습니다. 손실을 극복할 수 있는 방법을 모색해주세요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_round_takebigdmg_16_1].dlg
   limit: do 210 znaków
   EN: One of the employees is fatally wounded. All deaths are meaningless, as I always like to repeat myself. Now, you best come up with a way to mitigate these losses.
   PL: Jeden z pracowników odniósł śmiertelne rany. Powtarzam to codziennie: każda śmierć jest bez znaczenia. Proszę znaleźć sposób na pokonanie strat.
528. [Kwestia komentatora (Yesod) [announcer_round_takebigdmg_16_2]] 응급상황에 처한 직원이 있습니다. 더 큰 손실로 이어지지 않도록 개체의 빠른 제압이 필요합니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_round_takebigdmg_16_2].dlg
   limit: do 130 znaków
   EN: One of the employees is in a critical state. Suppress the entity before you suffer greater losses.
   PL: Jeden z pracowników jest w stanie zagrożenia. Aby uniknąć większych strat, trzeba szybko stłumić obiekt.
529. [Kwestia komentatora (Yesod) [announcer_round_givebigdmg_16_1]] 개체에게 치명적인 손상을 입히는 데 성공했습니다. 앞으로의 전투도 이대로만 부탁드리겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_round_givebigdmg_16_1].dlg
   limit: do 180 znaków
   EN: You have dealt a successful, fatal strike against the entity. I hope you can continue to display such shrewd tactics in the battles to come.
   PL: Udało się zadać obiektowi śmiertelne obrażenia. Proszę tak samo w kolejnych walkach.
530. [Kwestia komentatora (Yesod) [announcer_round_givebigdmg_16_2]] 직전의 공격처럼 개체에게 치명적인 일격을 가해봅시다.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_round_givebigdmg_16_2].dlg
   limit: do 120 znaków
   EN: Attempt the same fatal strike against the entity.
   PL: Zadajmy obiektowi śmiertelny cios, tak jak przed chwilą.
531. [Kwestia komentatora (Yesod) [announcer_multikillenemy_16_1]] 여기 오랜만에 모범을 보여주는 직원이 있군요. 효율적으로 개체들을 처리했습니다. 정보팀만이 가능한 업적이었겠지요.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_multikillenemy_16_1].dlg
   limit: do 290 znaków
   EN: Ah, as I live and breathe, there is an employee who may be a shining example to all. That was a very efficient way to deal with the entities, an accomplishment befitting the excellent capabilities of the Information Team.
   PL: Po długim czasie mamy pracownika, który daje przykład. Efektywnie zneutralizował obiekty. Takie osiągnięcie jest możliwe tylko w Zespole Informacji.
532. [Kwestia komentatora (Yesod) [announcer_equip_16_1]] 정보팀을 관할하고 있는 예소드입니다. 효율적인 정보를 활용하여 신속하게 제압을 해나가도록 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Yesod_16.json :: dataList[id=announcer_equip_16_1].dlg
   limit: do 160 znaków
   EN: I am Yesod of the Information Team. Let us make use of the most efficient intelligence to quickly Suppress our enemies.
   PL: Jestem Yesod i nadzoruję Zespół Informacji. Wykorzystajmy efektywne informacje i szybko tłumimy.

## Komentator bitwy [17]: Molar Office (어금니 사무소)
- ID komentatora: `17` · pliki kwestii: BattleAnnouncerDlg/Announcer_Molar_17.json

533. [Komentator [17] — nazwa] 어금니 사무소
   źródło: Announcer.json :: dataList[id=17].name
   limit: do 40 znaków
   EN: Molar Office
   PL: Biuro Trzonowiec
534. [Kwestia komentatora (Molar Office) [announcer_cheer_17_1]] 자, 출발해볼까요. 어우, 여기는 답답한데~ 나도 나가서 싸우면 안되나? 계약대로 하자구요, 누님…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_cheer_17_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Okay! Let's do this, shall we?\n- Ugh, it's so cramped in 'ere! Can't I just join 'em in the field?\n- Can we please stick to the contract, Big Sis...?
   PL: - No to ruszamy.\n- Uch, ale tu ciasno~ Nie mogę wyjść i też się pobić?\n- Trzymajmy się umowy, szefowo…
535. [Kwestia komentatora (Molar Office) [announcer_cheer_17_2]] 저런건 그냥 쓱싹쓱싹 하면 끝이라고~ 편하게 해! 자기 일 아니라고 그렇게 말하시면 어떡해요…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_cheer_17_2].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take it easy! Those buggers ain't a big deal, 'kay? Wipe the floor with 'em~!\n- Aren't you doing this too lightheartedly...? I mean, it's not like you're on the field yourself, but still...
   PL: - Takich to szur-szur i po krzyku~ Na luzie!\n- Jak można tak mówić tylko dlatego, że to nie pani robota…
536. [Kwestia komentatora (Molar Office) [announcer_specialcheer_17_1]] 어우, 저런… 방금 그 공격이 치명적이었던 것 같네요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_specialcheer_17_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ouch, that looked...\n- Yeah, that looked pretty fatal.
   PL: - Uu, ojej…\n- Ten atak przed chwilą chyba był śmiertelny.
537. [Kwestia komentatora (Molar Office) [announcer_specialcheer_17_2]] 다들 체력에 여유가 없는 것 같네요… 일단 후퇴하는게 좋지 않을까요? …망했는데? 말 좀 가려서…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_specialcheer_17_2].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Everyone looks quite hurt... maybe consider a retreat?\n- ... It's all gone to shite, hasn't it?\n- Big Sis, please...
   PL: - Wszystkim chyba brakuje już sił… Może lepiej na razie się wycofać?\n- …No to po ptakach?\n- Szefowo, trochę ostrożniej ze słowami…
538. [Kwestia komentatora (Molar Office) [announcer_enemy_break_17_1]] 호~ 저것들도 취한 것처럼 흐느적대는데? 그래서 저러는 건 아니겠지만요… 기회를 잡으시는 게 좋겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_break_17_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ooh~ They all look drunk as hell! Look at 'em, swayin' from side to side...\n- ... I doubt they're *actually* drunk, but... this is a good opportunity.
   PL: - Oho~ Tamci też się słaniają jak po kielichu!\n- Raczej nie z tego powodu, ale… warto wykorzystać okazję.
539. [Kwestia komentatora (Molar Office) [announcer_ally_break_17_1]] 상태가 안 좋은 아군이 있어. 저분을 신경 쓰면서 싸우는 게 좋을 것 같아요. 기다려 봐, 치료하기에 적당한 제품이 어디 있을 텐데…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_ally_break_17_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - One of your allies isn't doing so hot.\n- Keep your eyes on them, just in case.\n- Gimme a sec, lads. I've got exactly what you need somewhere... in here...
   PL: - Jeden z waszych jest w kiepskim stanie.\n- Lepiej walczyć, mając go na oku.\n- Czekaj, gdzieś tu miałam odpowiedni produkt do leczenia…
540. [Kwestia komentatora (Molar Office) [announcer_killenemy_17_1]] 뭐든지 하나씩 줄여가면서 시작하는 거지~ 누님도 술병을 하나씩만 비우면 참 좋을 텐데 말이죠…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_killenemy_17_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - One thing at a time, yeah? And before you even know it, it'll all be over~\n- Wouldn't it be nice if you chugged only one bottle at a time...
   PL: - Wszystko się zaczyna od odhaczania po jednym~\n- Gdyby szefowa też opróżniała butelki po jednej, byłoby cudownie…
541. [Kwestia komentatora (Molar Office) [announcer_ally_dead_17_1]] 음… 희생이 없을 수는 없죠.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_ally_dead_17_1].dlg
   limit: do 120 znaków
   EN: Mm... I suppose some losses are unavoidable.
   PL: Hm… Bez ofiar się nie obejdzie.
542. [Kwestia komentatora (Molar Office) [announcer_enemy_adv_17_1]] 그래~ 다 조질 수도 있지! 뭐, 와르르 무너져도 또 솟아날 구멍은 있다고. 누님, 제발… 의뢰자가 뭐라고 생각하겠어요? 아이고…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_adv_17_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Well, it's all gone to shite, hasn't it? That's okay! You can still claw yer way back!\n- Big Sis, please... What'll our clients think when they hear this?\n- Oh boy...
   PL: - No~ Można wszystko spaprać! Ale jak się zawali, to zawsze jest jakieś wyjście.\n- Szefowo, błagam… Co sobie pomyśli zleceniodawca?\n- Ojej…
543. [Kwestia komentatora (Molar Office) [announcer_ally_advex_17_1]] 한눈에 봤을 때는 불리해 보이긴 하지만… 응, 결국에는 유리한 구도를 만들어 낸 것 같은데.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_ally_advex_17_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Didn't have much hope for them at first, but...\n- Yeah, they really turned this battle around.
   PL: - Na pierwszy rzut oka to wyglądało kiepsko, ale…\n- Mhm, w końcu chyba wypracowali sobie przewagę.
544. [Kwestia komentatora (Molar Office) [announcer_danger_17_1]] 자, 잠깐 잔 좀 내려놓고… 지금이 제일 재밌을 순간이잖아? 무슨 경기 관람하듯이 말씀하지 마시죠… 저분들도 절벽 끝에 서 있는 거라고요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_danger_17_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Woah, lemme put the cup down for a sec. This is some intense stuff!\n- Seriously...? Their lives are on the line! Stop acting like you're here to watch a game.
   PL: - No, odstawię na chwilę kieliszek… Teraz jest najlepsza zabawa, nie?\n- Proszę nie mówić, jakby pani oglądała mecz… Oni stoją nad przepaścią.
545. [Kwestia komentatora (Molar Office) [announcer_enemy_specialskill_17_1]] 오, 위험 알람이 울리고 있어… 뭔가 커다란 게 올 것 같은데? 응… 분위기가 바뀌었어. 그러게, 좀 가라앉은 게… 비라도 올 것 같은데~
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_specialskill_17_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh, I'm hearing alarm bells. Something big is coming.\n- Yeah... I can sense that something's different about them.\n- Right? It's eerily quiet... Like it's about to rain, or something.
   PL: - Och, alarm wyje… Coś dużego nadchodzi?\n- Mhm… Atmosfera się zmieniła.\n- No, tak jakoś ciężko… Jakby miało padać~
546. [Kwestia komentatora (Molar Office) [announcer_enemy_specialgimmick_17_1]] 미카. 저것들… 뭔가 복잡한 걸 준비하는 것 같지 않아? 응. 지금까지 알게된 정보들을 분석해서 대비해야 탈이 없을 것 같은데…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_specialgimmick_17_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Mika. Is it just me, or does it look like they're getting ready to pull off a complicated move?\n- Yeah. They better review what information they gathered during the fight and figure out what the enemy's planning.
   PL: - Mika. Tamci chyba szykują coś skomplikowanego, nie?\n- Mhm. Lepiej przeanalizować wszystko, co już wiadomo, i się przygotować…
547. [Kwestia komentatora (Molar Office) [announcer_advatk_physical_17_1]] 크~ 시원하네! 술맛을 돋구어주는 좋은 공격이었어! 약점을 잘 찌른 것 같네요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_advatk_physical_17_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Kaaah~ Now that's what I like to see! Cheers to that, lads!\n- Nice, you hit them right where it hurts.
   PL: - Ha~ Aż miło! Taki atak to dopiero zakąska do kieliszka!\n- Chyba dobrze trafili w słaby punkt.
548. [Kwestia komentatora (Molar Office) [announcer_disadvatk_physical_17_1]] 음… 효과는 미비하지만, 모든 행동이 고효율일 수는 없는 거니까요. 에잉… 누님… 그 다음 말은 속에서 삼키세요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_disadvatk_physical_17_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Mm... that was pretty ineffective, but I guess you can't always be 100% efficient.\n- Ain't that—\n- Big Sis... please put a sock in it.
   PL: - Hm… Efekt mizerny, ale nie każde działanie może być wysoce wydajne.\n- E tam…\n- Szefowo… resztę proszę przełknąć.
549. [Kwestia komentatora (Molar Office) [announcer_advatk_attr_17_1]] 오호, 이럴 때는 이런 식의 공격으로 대응하는군요? 기억해둬야지… 뭘 그렇게 끄적이는 거야, 미카? 실전에서는 다 기세라니까~
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_advatk_attr_17_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oho, so that's how you deal with that kinda thing. I'll take note of that...\n- What are ya scribblin' down there, Mika? Forget about all that, 'cuz it's all about the attitude, lass~
   PL: - Oho, w takiej sytuacji odpowiada się takim atakiem? Muszę zapamiętać…\n- Co ty tam tak bazgrzesz, Mika? W praktyce liczy się werwa~
550. [Kwestia komentatora (Molar Office) [announcer_disadvatk_attr_17_1]] 제일 적합한 선택이었을까요, 이게… 레인, 큰 그림을 그리기 위해서는 다소 밑그림이 필요할 때도 있다니까?
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_disadvatk_attr_17_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Was that really the best move you could think of...?\n- Can't make an omelet without breaking a few eggs, Rain. Think about the big picture.
   PL: - Czy to był najlepszy wybór…\n- Rain, żeby namalować wielki obraz, czasem najpierw trzeba trochę szkicu, wiesz?
551. [Kwestia komentatora (Molar Office) [announcer_enemy_specialbuff_17_1]] 쟤네 분위기 되게 좋다~ 가서 껴볼까? 누님, 그쪽은 적입니다…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_specialbuff_17_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ooh, I like their energy~ Think they'll let me join the party?\n- Big Sis. They're our enemies.
   PL: - Ale tam fajna atmosfera~ Może się przyłączę?\n- Szefowo, to są wrogowie…
552. [Kwestia komentatora (Molar Office) [announcer_enemy_specialdebuff_17_1]] 우울해 보이는데… 지금이 기회겠어요. 그러게, 완전 초상집이다~
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_specialdebuff_17_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They're all looking pretty down... This is your chance.\n- Yeah, it's like someone died over there!
   PL: - Wyglądają na przygnębionych… To chyba okazja.\n- No, istna stypa~
553. [Kwestia komentatora (Molar Office) [announcer_ally_specialbuff_17_1]] 장치에 긍정적인 알림이 들어왔어요. 그런 기계, 안 들여다봐도 딱 보이네! 너희 완전 기세등등이다?
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_ally_specialbuff_17_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hey, I think this thing on the device is indicating that things are going well.\n- Don't need that machine thingamajig to tell me! You're on a roll, lads!
   PL: - Urządzenie pokazuje pozytywny sygnał.\n- Bez maszynki też widać! Ale was rozpiera, co?
554. [Kwestia komentatora (Molar Office) [announcer_ally_specialdebuff_17_1]] 무슨… 안 좋은 일이 있었나요… 일하다 보면 동료들이랑 싸우기도 하는 거지 뭐… 난 이해해!
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_ally_specialdebuff_17_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Did, uh... something bad happen?\n- Workplace squabbles happen all the time, yeah? Well... I completely understand!
   PL: - Czy… coś złego się stało…\n- W pracy człowiek czasem pokłóci się z kolegami… Rozumiem!
555. [Kwestia komentatora (Molar Office) [announcer_enemy_destroy_17_1]] 한쪽 부위가 완전히 결손되었네요! 크~ 시원하게 박살 나는구먼~
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_destroy_17_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They absolutely destroyed that part!\n- Kaah~ Now that hit the spot~!
   PL: - Jedna część całkiem odpadła!\n- Ha~ Aż miło, jak się rozsypało~
556. [Kwestia komentatora (Molar Office) [announcer_enemy_destroy_17_2]] 방금 부숴버린 부위 덕에 싸움을 풀어나가기 좀 쉬워졌겠네. 응. 저곳에서 생길 수 있는 위험한 상황도 이젠 무시할 수 있겠어.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_enemy_destroy_17_2].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Looks like breaking that part did the trick. They should be able to breathe easy now.\n- Yep. No need to worry about whatever danger posed by that broken part.
   PL: - Dzięki tej rozbitej części walka pójdzie łatwiej.\n- Mhm. Niebezpieczeństwa z tamtej strony można już olać.
557. [Kwestia komentatora (Molar Office) [announcer_round_takebigdmg_17_1]] 어우, 뭐 땅이 무너지는 소리가 났는데… 출력감지계가 순간적으로 과부하가 걸렸네요… 괜찮으시려나요?
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_round_takebigdmg_17_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Whewie, I think I heard the ground crack or somethin'...\n- The output sensor got overloaded for a second... Are they going to be ok?
   PL: - Uu, jakby się ziemia zapadła…\n- Czujnik mocy na moment się przeciążył… Czy wszystko będzie dobrze?
558. [Kwestia komentatora (Molar Office) [announcer_round_takebigdmg_17_2]] 방금 있었던 공격이 너무 컸던 것 같은데… 피해를 복구할 만한 장비가 있으실지 모르겠네요. 그런 건 그냥 침 바르면~ 누님, 쉿…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_round_takebigdmg_17_2].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That was a pretty devastating hit...\n- I wonder if they even have the tools to restore all that damage.\n- Welp, nothing a bit of spit and a bit of elbow grease can't—\n- Big Sis, shh...
   PL: - Ten atak był chyba za mocny…\n- Nie wiem, czy mają sprzęt, żeby naprawić takie szkody.\n- Na to wystarczy splunąć i rozetrzeć~\n- Szefowo, ciii…
559. [Kwestia komentatora (Molar Office) [announcer_round_givebigdmg_17_1]] 아~ 완전 과감한 판단이었어요~! 중계하듯이 말하지 좀 마시라니까… 아, 그래도 완전 좋은 판단이었던 건 사실이네요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_round_givebigdmg_17_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Now that's a 'daring decision' if I've ever seen one, ladies and gents!\n- What are you, a sports commentator...?\n- Okay, but it *was* a good decision.
   PL: - Och~ Co za odważna decyzja, proszę państwa~!\n- Proszę nie mówić jak sprawozdawca sportowy…\n- Ale fakt, decyzja była świetna.
560. [Kwestia komentatora (Molar Office) [announcer_round_givebigdmg_17_2]] 아까는 좋았어~ 크… 나도 심장이 불끈불끈하는데? 이런 수를 계속 거듭해 나가면, 이기는 건 정해진 결과겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_round_givebigdmg_17_2].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That was great! I'm all pumped up meself.\n- More clashes like that, and it's a matter of time before they snag the win.
   PL: - Przed chwilą było super~ Ha… Aż mi serce wali!\n- Jak dalej będą tak grać, zwycięstwo mają w kieszeni.
561. [Kwestia komentatora (Molar Office) [announcer_multikillenemy_17_1]] 햐… 이런 기술이 있으면 좀 배우고 싶은데? 하루에 의뢰를 몇 건은 더 수행할 수 있게 되겠네요. 그 비율 그대로 술값 지출은 더 늘겠지만…
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_multikillenemy_17_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hyah, now that's some neat tech, huh?\n- If we had access to that tech... we could take on so many more contracts per day.\n- And she'd clear out just as many more wine bottles...
   PL: - Ha… Taką technikę to bym chciała umieć!\n- Moglibyśmy wtedy wykonywać kilka zleceń więcej dziennie.\n- I w tej samej proporcji rosłyby wydatki na alkohol…
562. [Kwestia komentatora (Molar Office) [announcer_equip_17_1]] 어… 그러니까, 이번 의뢰는 말이죠. 미카, 이미 녹음 시작한 거 같은데? 엥?! 아, 아니 저 양반 아직 술 마시고 있는데… 이런 건 기세로 하는 거야~ 가보자!
   źródło: BattleAnnouncerDlg/Announcer_Molar_17.json :: dataList[id=announcer_equip_17_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Uh... so, to explain this contract...\n- Mika, I think the recorder's already rolling.\n- Huh?! N-no, she's still piss drunk—\n- It's all about the attitude, lads! Let's crack on!
   PL: - Ee… Więc to zlecenie polega na tym, że…\n- Mika, to chyba już się nagrywa?\n- Co?! A-ale ona jeszcze pije…\n- Takie rzeczy robi się z werwą~ Jazda!

## Komentator bitwy [18]: Hod (호드)
- ID komentatora: `18` · pliki kwestii: BattleAnnouncerDlg/Announcer_Hod_18.json

563. [Komentator [18] — nazwa] 호드
   źródło: Announcer.json :: dataList[id=18].name
   limit: do 40 znaków
   EN: Hod
   PL: Hod
564. [Kwestia komentatora (Hod) [announcer_cheer_18_1]] 너희도 이번 역경을 헤쳐나가기만 하면, 능력을 기를 수 있을 거야. 비록 그 과정에서 희생이 나올 수 있겠지만… 내가 세피라로서 너희가 죽지 않도록 도와줄게.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_cheer_18_1].dlg
   limit: do 220 znaków
   EN: You'll all be able to grow once you survive this hardship. We may have a few sacrifices along the way, but... as your Sephirah, I'm committed to helping you survive this.
   PL: Jeśli przetrwacie tę próbę, rozwiniecie swoje umiejętności. Może po drodze nie obejdzie się bez ofiar… ale jako Sephirah pomogę wam przeżyć.
565. [Kwestia komentatora (Hod) [announcer_cheer_18_2]] 요즘 고민거리는 없어? 혹시라도 일하는데 힘든 점이 있다면 언제든지 나와 상담해줘.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_cheer_18_2].dlg
   limit: do 180 znaków
   EN: Is there anything you'd like to talk to me about? You know I'm always willing to listen to your difficulties in a counseling session.
   PL: Macie ostatnio jakieś zmartwienia? Jeśli coś wam w pracy ciąży, zawsze możecie przyjść do mnie na rozmowę.
566. [Kwestia komentatora (Hod) [announcer_specialcheer_18_1]] 이, 이것 봐 티파니, 내 말을 안 들으니까 제대로 굴러가지 않잖아… 아… 아무것도 아니야. 미안해. 자꾸 이상한 소리가 들려서…
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_specialcheer_18_1].dlg
   limit: do 200 znaków
   EN: S-see, Tiffany? Do you see how messed up things can get when you don't listen to me...?Oh... It's... nothing. Sorry, I keep hearing some weird noise...
   PL: W-widzisz, Tiffany, nie słuchasz mnie, to nic nie wychodzi… Ach… to nic. Przepraszam. Ciągle słyszę dziwne głosy…
567. [Kwestia komentatora (Hod) [announcer_specialcheer_18_2]] 말도 안 돼… 직원들이 거의 다 쓰러져가고 있어… 그렇게나 열심히 했는데… 결국 나는 도움이 되지 못했다는 거야…?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_specialcheer_18_2].dlg
   limit: do 150 znaków
   EN: No... Most employees are down... But... but I tried so hard. ... Was I really not that helpful in the end...?
   PL: To niemożliwe… Prawie wszyscy pracownicy padają… Tak się starałam… a jednak na nic się nie przydałam…?
568. [Kwestia komentatora (Hod) [announcer_enemy_break_18_1]] 제압 개체가 흔들리고 있어. 다들 조금만 더 힘내자!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_break_18_1].dlg
   limit: do 120 znaków
   EN: The suppression target is shaken. Let's keep pushing, everyone!
   PL: Obiekt do stłumienia się chwieje. Jeszcze trochę wysiłku, wszyscy!
569. [Kwestia komentatora (Hod) [announcer_ally_break_18_1]] 직원 한 명이 많이 위태로워 보여요, 어서 회복이 된다면 좋을 텐데…
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_ally_break_18_1].dlg
   limit: do 120 znaków
   EN: An employee is looking pretty shaken. I hope someone'll help them soon...
   PL: Jeden pracownik wygląda na w ciężkim stanie. Oby szybko doszedł do siebie…
570. [Kwestia komentatora (Hod) [announcer_killenemy_18_1]] 직원들이 개체를 제압하는 데 성공했어요. 이걸로 많은 피해를 예방할 수 있을 거예요!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_killenemy_18_1].dlg
   limit: do 120 znaków
   EN: The employees suppressed an entity. This'll prevent a lot of future harm, I'm sure!
   PL: Pracownikom udało się stłumić obiekt. Dzięki temu unikniemy wielu szkód!
571. [Kwestia komentatora (Hod) [announcer_ally_dead_18_1]] 저는 봤어요, 관리자님. 죽어가는 직원의 간절한 표정을요… 제 교육이 부족했던 걸까요…?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_ally_dead_18_1].dlg
   limit: do 150 znaków
   EN: I saw their face, manager. I saw the desperate look on the dying employee. Do you think my training was lacking...?
   PL: Widziałam to, Kierowniku. Błagalny wyraz twarzy umierającego pracownika… Czy moje szkolenie było niewystarczające…?
572. [Kwestia komentatora (Hod) [announcer_enemy_adv_18_1]] 이 모든 상황이 제 탓이라고는 말씀하시지 않았으면 좋겠어요, 관리자님… 그러면 안 돼요. 저는 좋은 세피라잖아요?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_adv_18_1].dlg
   limit: do 160 znaków
   EN: Please don't say that this is all my fault, manager... You can't do that to me. I'm a good Sephirah after all, aren't I?
   PL: Proszę nie mówić, że to wszystko moja wina, Kierowniku… Nie wolno panu. Przecież jestem dobrą Sephirah, prawda?
573. [Kwestia komentatora (Hod) [announcer_ally_adv_18_1]] 보세요, 관리자님! 다들 역경을 이겨내고 유능한 직원이 되었어요! 저… 이번엔 도움이 됐을까요?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_ally_adv_18_1].dlg
   limit: do 180 znaków
   EN: Look, manager! Everyone overcame the difficulty and became accomplished employees as a result! Do you think I was... helpful, this time?
   PL: Proszę spojrzeć, Kierowniku! Wszyscy pokonali przeciwności i zostali kompetentnymi pracownikami! Czy tym razem… się przydałam?
574. [Kwestia komentatora (Hod) [announcer_danger_18_1]] 상황이 나빠졌지만 나도 최선을 다했어… 너희들은 왜 나의 노력을… 다정함을… 몰라주는 거야? 너희들은 내가 아니었으면 진작에 벌레만도 못하게 죽어버렸어!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_danger_18_1].dlg
   limit: do 250 znaków
   EN: I know things are worse, but... I tried my best... Why can't you understand how hard I'm trying— How kind I am? All of you would have been killed like insects by now if I hadn't helped you!
   PL: Jest źle, ale ja też dałam z siebie wszystko… Czemu nie doceniacie moich starań… mojej dobroci? Gdyby nie ja, dawno zdechlibyście jak robaki!
575. [Kwestia komentatora (Hod) [announcer_enemy_specialskill_18_1]] 관리자님! 어서 적대 개체를 자세히 파악해 주세요! 안 그러면 많은 직원들이 다칠 거예요!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_specialskill_18_1].dlg
   limit: do 140 znaków
   EN: Manager, please identify the hostile entity's specifications! More employees will get hurt if you don't!
   PL: Kierowniku! Proszę szybko dokładnie rozpoznać wrogi obiekt! Inaczej wielu pracowników zostanie rannych!
576. [Kwestia komentatora (Hod) [announcer_enemy_specialgimmick_18_1]] 모두 집중해주길 바랄게. 이번에 제압할 개체는 이전과는 조금 다른 대응방식이 필요하거든.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_specialgimmick_18_1].dlg
   limit: do 150 znaków
   EN: Please focus, everyone. The entity we’ll suppress today needs to be handled a bit differently than the others.
   PL: Proszę wszystkich o skupienie. Obiekt, który teraz tłumimy, wymaga trochę innego postępowania niż poprzednie.
577. [Kwestia komentatora (Hod) [announcer_advatk_physical_18_1]] 방금 공격, 다음에 다른 개체에게도 다시 해 봐줄래? 영상으로 남기면 다른 직원에게도 도움이 될지도 몰라.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_advatk_physical_18_1].dlg
   limit: do 210 znaków
   EN: Why don't you try that same attack against that entity, too? Maybe we could record a video of it, and it'll be a nice positive example to help the other employees!
   PL: Ten atak, powtórzysz go następnym razem na innym obiekcie? Gdybyśmy go nagrali, może przydałby się innym pracownikom.
578. [Kwestia komentatora (Hod) [announcer_disadvatk_physical_18_1]] 좋은 대응은 아니지만, 안 하는 것보다는 훨씬 나았을 거야. 다음엔 좀 더 신경 써보자.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_disadvatk_physical_18_1].dlg
   limit: do 140 znaków
   EN: That wasn't the best countermeasure, but it was much better than nothing. Let's focus next time, okay?
   PL: To nie była dobra reakcja, ale i tak dużo lepsza niż nic. Następnym razem bardziej się postarajmy.
579. [Kwestia komentatora (Hod) [announcer_advatk_attr_18_1]] 상담에서 알려준 대로 잘했어! 역시… 상담 프로그램을 진행한 건 잘한 일이야.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_advatk_attr_18_1].dlg
   limit: do 160 znaków
   EN: Perfect, you did just as I told you during our counseling session! I knew it... my counseling campaign was a great idea.
   PL: Świetnie, tak jak mówiłam na rozmowie! Jednak… dobrze, że wprowadziłam program konsultacji.
580. [Kwestia komentatora (Hod) [announcer_disadvatk_attr_18_1]] 분명 상담 프로그램을 진행한 직원일 텐데… 왜 저런 공격을 했지…?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_disadvatk_attr_18_1].dlg
   limit: do 140 znaków
   EN: Didn't I already have a counseling session with that employee? Why did they attack the entity like that...?
   PL: Ten pracownik na pewno był na konsultacji… Czemu tak zaatakował…?
581. [Kwestia komentatora (Hod) [announcer_enemy_specialbuff_18_1]] 정보팀에서 준 자료와는 차이가 있지만, 당황하지 말고 침착하게 대응하면 괜찮을 거예요, 관리자님.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_specialbuff_18_1].dlg
   limit: do 200 znaków
   EN: This doesn't match the data we received from the Information Team, but... don't panic, manager! It'll all be okay as long as we maintain our composure.
   PL: To nie zgadza się z danymi od Zespołu Informacji, ale bez paniki, jeśli zachowamy spokój, wszystko będzie dobrze, Kierowniku.
582. [Kwestia komentatora (Hod) [announcer_enemy_specialdebuff_18_1]] 제압 개체의 상태가 나빠졌어요! 다행이에요, 게부라를 통해 토끼팀을 불러야 할 지도 모른다고 생각하고 있었는데…
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_specialdebuff_18_1].dlg
   limit: do 170 znaków
   EN: The suppression target is in pretty rough shape! Phew, I was worried that we might have to ask Gebura to call in the Rabbit Team.
   PL: Obiekt do stłumienia jest w gorszym stanie! Co za ulga, już myślałam, że trzeba będzie przez Geburę wzywać Zespół Królików…
583. [Kwestia komentatora (Hod) [announcer_ally_specialbuff_18_1]] 이건… 직원들에게 유리한 상황 같아요. 이 상황을 개체를 제압하는 데 이용할 수 있을지도…
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_ally_specialbuff_18_1].dlg
   limit: do 130 znaków
   EN: It seems like... the employees are at an advantage. Maybe we can use this to suppress the entity...
   PL: To… wygląda na korzystną sytuację dla pracowników. Może uda się ją wykorzystać do stłumienia obiektu…
584. [Kwestia komentatora (Hod) [announcer_ally_specialdebuff_18_1]] 직원 상태가 이상해요… 역시, 이것 봐요. 제가 미리 상담했어야 제대로 굴러가는 건데.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_ally_specialdebuff_18_1].dlg
   limit: do 140 znaków
   EN: Something's off about that employee... I told you, they can't work properly without my counseling sessions.
   PL: Z pracownikiem dzieje się coś dziwnego… No proszę, widzi pan? Gdybym wcześniej z nim porozmawiała, wszystko by działało.
585. [Kwestia komentatora (Hod) [announcer_enemy_destroy_18_1]] 저희 직원들이 개체의 부위를 파괴했어요! 역시 미리 훈련하길 잘했죠?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_destroy_18_1].dlg
   limit: do 150 znaków
   EN: Our employees broke off a part of that entity! I told you that advance training would come in handy, didn't I?
   PL: Nasi pracownicy zniszczyli część obiektu! Dobrze, że wcześniej trenowaliśmy, prawda?
586. [Kwestia komentatora (Hod) [announcer_enemy_destroy_18_2]] 개체의 부위가 파괴되어 있어요. 이 틈에 빠르게 제압하면, 직원들의 피해를 줄일 수 있을 거예요, 관리자님!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_enemy_destroy_18_2].dlg
   limit: do 170 znaków
   EN: The entity's part is broken. Let's use this chance to quickly suppress the entity so less of our employees will be hurt, manager!
   PL: Część obiektu jest zniszczona. Jeśli szybko go teraz stłumimy, pracownicy mniej ucierpią, Kierowniku!
587. [Kwestia komentatora (Hod) [announcer_round_takebigdmg_18_1]] 제대로 해! 그러다 죽어버리면 나를 탓할 거잖아! 나를… 나를 나쁜 세피라로 만들려는 거야?
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_round_takebigdmg_18_1].dlg
   limit: do 180 znaków
   EN: You! Get it together! You're going to blame me if you get yourself killed, aren't you?! Are... are you trying to make me a bad Sephirah?
   PL: Weź się w garść! Jak zginiesz, zwalicie winę na mnie! Chcecie… chcecie zrobić ze mnie złą Sephirah?
588. [Kwestia komentatora (Hod) [announcer_round_takebigdmg_18_2]] 내 말을 들어! 세피라 중에 내가 그나마 너희의 안위를 걱정하는데… 왜 가르쳐준 대로 안 하고 쓸데없이…
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_round_takebigdmg_18_2].dlg
   limit: do 160 znaków
   EN: Listen to me! I'm the only one of the Sephirot who even cares about your safety... So why won't you do as I taught you...?
   PL: Słuchajcie mnie! Spośród Sephirot chyba tylko ja w ogóle martwię się o wasze bezpieczeństwo… Czemu nie robicie, jak uczyłam, tylko bez sensu…
589. [Kwestia komentatora (Hod) [announcer_round_givebigdmg_18_1]] 제압 개체에게 큰 피해를 준 것 같아! 교육팀의 직원다운 완벽한 공격이었어.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_round_givebigdmg_18_1].dlg
   limit: do 170 znaków
   EN: You dealt a pretty big blow against the suppression target! A perfect attack I'd expect from an employee of the Training Team.
   PL: Chyba zadaliście obiektowi do stłumienia ciężkie obrażenia! Perfekcyjny atak, godny pracownika Zespołu Szkoleniowego.
590. [Kwestia komentatora (Hod) [announcer_round_givebigdmg_18_2]] 조금만 더 힘내자! 이제 정말 개체의 제압까지 얼마 남지 않았어!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_round_givebigdmg_18_2].dlg
   limit: do 120 znaków
   EN: Let's keep pushing just a little more! We're so close to suppressing this entity!
   PL: Jeszcze trochę wysiłku! Do stłumienia obiektu naprawdę zostało już niewiele!
591. [Kwestia komentatora (Hod) [announcer_multikillenemy_18_1]] 방금의 공격은 다른 팀에게도 보여줘야겠어요! 분명 배울 점이 많을 거예요.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_multikillenemy_18_1].dlg
   limit: do 140 znaków
   EN: Woah, we should show off that attack to the other Teams, too! I'm sure they can learn plenty from that move.
   PL: Ten atak trzeba pokazać innym zespołom! Na pewno mogą się wiele z niego nauczyć.
592. [Kwestia komentatora (Hod) [announcer_add_18_1]] 관리자님. 클리포트 폭주 게이지가 증가하고 있어요. 이대로면 곧 시련이 올 거예요!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_add_18_1].dlg
   limit: do 130 znaków
   EN: Manager, the Qliphoth Meltdown gauge is rising. At this rate, the Ordeal will be here at any minute!
   PL: Kierowniku, wskaźnik Przeciążenia Qliphoth rośnie. Jak tak dalej pójdzie, zaraz nadejdzie Próba!
593. [Kwestia komentatora (Hod) [announcer_add_18_2]] 관리자님. 클리포트 폭주 게이지가 한 칸 남았어요! 곧 자색 정오의 시련이 올 거예요!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_add_18_2].dlg
   limit: do 130 znaków
   EN: Manager, there's only one bar left of the Qliphoth Meltdown gauge! Prepare for the Noon of Violet!
   PL: Kierowniku, na wskaźniku Przeciążenia Qliphoth została jedna kreska! Zaraz nadejdzie Próba Fioletowego Południa!
594. [Kwestia komentatora (Hod) [announcer_add_18_3]] 물리 간섭 보호장이 직원들을 보호해주었어요. 재생로가 복구되어서 정말 다행이네요.
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_add_18_3].dlg
   limit: do 160 znaków
   EN: The Physical Intervention Shield protected the employees. I'm so relieved that we managed to restore the Regenerator.
   PL: Osłona przed Ingerencją Fizyczną ochroniła pracowników. Jaka ulga, że regenerator już naprawiono.
595. [Kwestia komentatora (Hod) [announcer_equip_18_1]] 자, 직원 여러분 모두 웃으며 여길 봐주세요~ 오늘은 교육팀의 세피라인 저와 함께 적대 개체 제압 훈련 비디오를 찍을 거예요!
   źródło: BattleAnnouncerDlg/Announcer_Hod_18.json :: dataList[id=announcer_equip_18_1].dlg
   limit: do 230 znaków
   EN: Hello, everyone! Please give the camera a bright smile~ As the Sephirah of the Training Team, I'll be joining you today to film a training video for hostile entity suppression!
   PL: Proszę, wszyscy pracownicy uśmiechamy się i patrzymy tutaj~ Dziś razem ze mną, Sephirah Zespołu Szkoleniowego, nagramy film szkoleniowy o tłumieniu wrogich obiektów!

## Komentator bitwy [19]: Dawn Office (새벽 사무소)
- ID komentatora: `19` · pliki kwestii: BattleAnnouncerDlg/Announcer_Dawn_19.json

596. [Komentator [19] — nazwa] 새벽 사무소
   źródło: Announcer.json :: dataList[id=19].name
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
597. [Kwestia komentatora (Dawn Office) [announcer_cheer_19_1]] 어우, 쌍화차 냄새… 여기까지 가져왔어요? 창문… 바로 열어두겠습니다, 선배… 늙은이의 낙이니 유나 양이 이해 좀 해주게나.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_cheer_19_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Eugh, this ssanghwa-cha smell... did you seriously bring that all the way out here?\n- I'll... uh, open the window right away, seonbae.\n- It's one of the few remaining joys of this old man, Yuna. Please understand.
   PL: - Uch, ten zapach ziołowej herbaty… Przyniósł pan ją aż tutaj?\n- Zaraz… otworzę okno, mistrzu.\n- To jedna z ostatnich radości starego człowieka, panno Yuna, wyrozumiałości.
598. [Kwestia komentatora (Dawn Office) [announcer_cheer_19_2]] 이번 의뢰가 끝나면 선배에게 찻집을 같이 가자고 해보려고요… 음… 그건 월세가 해결되면 생각해볼게. 서, 선배님 언제 오셨어요!?
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_cheer_19_2].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I think I'll ask seonbae out to a teahouse once we're done with this contract...\n- Mm... I'll think about it after we deal with the rent.\n- S-seonbae! When'd you get here?!
   PL: - Jak skończymy to zlecenie, spróbuję zaprosić Philipa do herbaciarni…\n- Hm… Pomyślę o tym, jak opłacimy czynsz.\n- P-Philip, od kiedy tu stoisz?!
599. [Kwestia komentatora (Dawn Office) [announcer_specialcheer_19_1]] 아… 허허, 필립 군. 저것 보게나. 자네와 똑같은 실수를 하는 사람도 있군.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_specialcheer_19_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ah...\n- Hoho, Philip. Look over there; it seems that they've made the same mistake you often do.
   PL: - Ach…\n- He, he, młody Philipie. Spójrz no. Ktoś popełnia ten sam błąd co ty.
600. [Kwestia komentatora (Dawn Office) [announcer_specialcheer_19_2]] 어, 어떡하죠? 상황이 너무 안 좋아요. 멀리 안 가겠다네. 아직 의뢰 안 끝났어요, 영감님.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_specialcheer_19_2].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - W-what do we do? It's getting real hairy out there.\n- We will stick close to them.\n- The contract's still going, gramps.
   PL: - C-co robimy? Sytuacja jest bardzo zła.\n- Daleko nie zajdą, ano.\n- Zlecenie się jeszcze nie skończyło, dziadku.
601. [Kwestia komentatora (Dawn Office) [announcer_enemy_break_19_1]] 이럴 땐 망설임 없이 공격하는 것이 정답이겠죠, 스승님? 정확하다네. 지금이 바로 기회지.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_break_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Striking without hesitation is the answer in situations like this. Right, master?\n- Correct. This is an excellent opportunity.
   PL: - W takiej chwili właściwą odpowiedzią jest atak bez wahania, prawda, mistrzu?\n- Słusznie. Oto właśnie okazja.
602. [Kwestia komentatora (Dawn Office) [announcer_ally_break_19_1]] 나 때 저 정도는 기합으로 견뎠는데… 요즘 친구들은 허약하군. 또 옛날 이야기네요.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_ally_break_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Back in my day, we used to just tough out hits like that... The youth these days have such frail bodies.\n- Old stories again, huh.
   PL: - Za moich czasów takie coś wytrzymywało się samym hartem… Dzisiejsza młodzież jest wątła.\n- Znowu stare historie.
603. [Kwestia komentatora (Dawn Office) [announcer_killenemy_19_1]] 죽이겠다고 마음 먹었다면 저렇게 손속에 자비가 없어야 한다네. 명심하겠습니다, 스승님.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_killenemy_19_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - You must abandon all mercy once you've set your mind to killing someone. Just like them.\n- I'll be sure to bear that in mind, master.
   PL: - Kto postanowił zabić, nie może mieć w dłoni litości. O, tak jak oni.\n- Zapamiętam, mistrzu.
604. [Kwestia komentatora (Dawn Office) [announcer_ally_dead_19_1]] 동료의 죽음을… 그저 보고만 있어야 하는건가요…? 필립… 그래야 할 때도 있는 법이야.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_ally_dead_19_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Is our only choice... to sit here and watch as our colleagues die...?\n- Philip... we don't always get to choose.
   PL: - Mamy tylko patrzeć… jak giną towarzysze…?\n- Philipie… czasem tak trzeba.
605. [Kwestia komentatora (Dawn Office) [announcer_enemy_adv_19_1]] 불리한 상황이라도 끝까지 저항해야해. 선배님 말이 맞아요. 포기하면… 안 되는 거예요…
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_adv_19_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fight 'till the end, even if the tide is against you.\n- Seonbae's right. You should... fight 'till the end...
   PL: - Nawet w złej sytuacji trzeba się opierać do końca.\n- Philip ma rację. Nie wolno… się poddawać…
606. [Kwestia komentatora (Dawn Office) [announcer_ally_advex_19_1]] …괜찮은 걸까요? 상황이 안 좋아 보여요. 이런… 필립 군, 잘 보게나. 적의 상황이 더 나쁘지 않은가?
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_ally_advex_19_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Are you sure they're okay...? They seem to be in danger.\n- My... Observe closer, Philip. The enemies don't seem to be much better off, do they?
   PL: - …Czy z nimi wszystko w porządku? Sytuacja wygląda źle.\n- Ojej… Przyjrzyj się dobrze, młody Philipie. Czy wróg nie jest w gorszym położeniu?
607. [Kwestia komentatora (Dawn Office) [announcer_danger_19_1]] 이 긴장감… 연기전쟁 때가 생각나는군. 이런 상황을 이겨내야, 진짜 실력 있는 해결사가 될 수 있죠.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_danger_19_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Such intensity... This reminds me of the Smoke War days.\n- Can't call yourself a real Fixer without overcoming stressful situations like that.
   PL: - To napięcie… przypomina mi czasy Wojny Dymnej.\n- Tylko kto przetrwa coś takiego, zostaje naprawdę dobrym Fikserem.
608. [Kwestia komentatora (Dawn Office) [announcer_enemy_specialskill_19_1]] 적의 움직임을 보면 다음 수가 보이지 않겠나. 확실히 전후를 내다보는 것이 승패를 좌우하기도 하죠.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_specialskill_19_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - One can predict their opponent's next play by observing their movements.\n- True. Forecasting what happens after can make or break the battle.
   PL: - Patrząc na ruchy wroga, czyż nie widać jego następnego posunięcia?\n- Fakt, przewidywanie tego, co przed i po, nieraz rozstrzyga o wyniku.
609. [Kwestia komentatora (Dawn Office) [announcer_enemy_specialgimmick_19_1]] 선배, 이 기척은… 그래, 심상치 않은 게 온다. 주의해.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_specialgimmick_19_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Seonbae, this is...!\n- Yeah. Something is brewing over there... watch out.
   PL: - Philip, to wrażenie…\n- Tak, nadchodzi coś niezwykłego. Uważaj.
610. [Kwestia komentatora (Dawn Office) [announcer_advatk_physical_19_1]] 꽤 나쁘지 않은 공격 방식이었어. 선배는 그걸 한 눈에 알아보시는 거군요… 뭐, 기본이지.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_advatk_physical_19_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That was a pretty good plan of attack.\n- You could tell just from looking at them, seonbae...?\n- Well, it's just a basic observation.
   PL: - Całkiem niezły sposób ataku.\n- Od razu to widzisz, Philip…\n- Cóż, to podstawy.
611. [Kwestia komentatora (Dawn Office) [announcer_disadvatk_physical_19_1]] 허허, 이번 건 얕았군 그래. 영감님도 눈치채셨나보네요. 늙은 몸엔 그만큼 경험이 쌓여있는 법이지.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_disadvatk_physical_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hoho, that was quite ineffective.\n- You noticed that too, gramps?\n- An old man's body holds as much experience as it has aged.
   PL: - He, he, ten był płytki, ano.\n- Dziadek też zauważył?\n- Stare ciało nosi w sobie tyleż doświadczenia, ile lat.
612. [Kwestia komentatora (Dawn Office) [announcer_advatk_attr_19_1]] 생각이 단편적이지 않아서 좋군. 방금의 공격이 정답이었다네. 방금의 감각은 기억해두라고.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_advatk_attr_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I like your multifaceted way of thinking. That was the correct way to attack it.\n- Try to remember what you just did, okay?
   PL: - Dobrze, że nie myślisz jednostronnie. Ten atak był właściwą odpowiedzią.\n- Zapamiętaj to wyczucie, dobra?
613. [Kwestia komentatora (Dawn Office) [announcer_disadvatk_attr_19_1]] 이런 공격이… 도대체 무슨 의미가… 아니, 그래도 피해가 없던 건 아니야.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_disadvatk_attr_19_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That... attack... seemed like a completely pointless—\n- I mean, it's not like they completely whiffed, right?
   PL: - Taki atak… po co w ogóle…\n- No, ale jakieś obrażenia jednak zadał.
614. [Kwestia komentatora (Dawn Office) [announcer_enemy_specialbuff_19_1]] 솔직히 믿기 싫지만… 적이 더 강해진 모양이에요. 음, 그래도 해낼 수 있을 걸세.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_specialbuff_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I don't want to believe this, but... I think the enemies are powered up.\n- Mm. I still believe that victory is still within reach.
   PL: - Szczerze, nie chcę w to wierzyć… ale wróg chyba się wzmocnił.\n- Hm, a jednak dadzą radę.
615. [Kwestia komentatora (Dawn Office) [announcer_enemy_specialdebuff_19_1]] 적의 상태가 이상해요. 무언가 준비하는 걸까요? 아니, 이건… 기회로군. 절호의 기회.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_specialdebuff_19_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Something's off about the enemies. Maybe they're gearing up for something?\n- No, this is...\n- ... An opportunity. An opportunity that doesn't come easy.
   PL: - Z wrogiem dzieje się coś dziwnego. Szykuje coś?\n- Nie, to jest…\n- …okazja. Wyborna okazja.
616. [Kwestia komentatora (Dawn Office) [announcer_ally_specialbuff_19_1]] 여유가 생기겠어. 그런 의미에서 필립 군, 쌍화차 한 잔 부탁하지. 그, 금방 타드리겠습니다! 어휴…
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_ally_specialbuff_19_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - It seems that we'll have some time to relax. Philip? Brew me a cup of ssanghwa-cha, if you don't mind?\n- R-right away, master!\n- Ugh...
   PL: - Będzie chwila oddechu. A skoro tak, młody Philipie, poproszę filiżankę ziołowej herbaty.\n- J-już parzę!\n- Ech…
617. [Kwestia komentatora (Dawn Office) [announcer_ally_specialdebuff_19_1]] 그런 상태로… 싸울 생각이에요? 무리입니다. 무리일지 아닐지는 현장에 있는 사람들이 정할 문제야, 필립.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_ally_specialdebuff_19_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Considering the states you guys are in... continuing to fight seems a bit foolhardy.\n- It's not up to us to decide whether it's foolhardy or not, Philip. It's up to those on the field.
   PL: - W takim stanie… chcecie walczyć? To niemożliwe.\n- Czy to niemożliwe, czy nie, rozstrzygają ci na miejscu, Philipie.
618. [Kwestia komentatora (Dawn Office) [announcer_enemy_destroy_19_1]] 저분들이 적의 일부를 파괴했어요! 전략이 그럴싸한데?
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_destroy_19_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They broke off a part!\n- Hey, not a bad strategy.
   PL: - Zniszczyli część wroga!\n- Niezła strategia.
619. [Kwestia komentatora (Dawn Office) [announcer_enemy_destroy_19_2]] 한쪽을 먼저 박살 내는 전략은 언제나 유효하네요. 움직임이 단조로워질 수밖에 없으니 당연한 일이지.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_enemy_destroy_19_2].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Focusing on destroying a single part first always seems to be an effective strategy.\n- Quite. It limits their options, making their attacks more predictable.
   PL: - Strategia rozbicia najpierw jednej części zawsze działa.\n- Rzecz jasna. Ruchy wroga siłą rzeczy stają się monotonne.
620. [Kwestia komentatora (Dawn Office) [announcer_round_takebigdmg_19_1]] 이건 위험한데. 공격을 제대로 맞았어. 하지만 공세가 끝나면 자네들에게도 기회가 오는 법 아니겠나.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_round_takebigdmg_19_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This isn't good. The enemies hit them right where it hurts.\n- They will have their chance once the enemies' offense is spent, no?
   PL: - To niebezpieczne. Porządnie oberwali.\n- Ale gdy natarcie się skończy, czyż nie przyjdzie i wasza kolej?
621. [Kwestia komentatora (Dawn Office) [announcer_round_takebigdmg_19_2]] 괜찮은 걸까요, 스승님? 지금이라도 후퇴해야… 항상 도망칠 수는 없는 법이라네. 저들에겐 지금이 그렇겠군.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_round_takebigdmg_19_2].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Are you sure they're okay, master? Maybe this is the time to retreat...\n- Retreat isn't always an option, Philip. Now is one such situation.
   PL: - Czy na pewno wszystko w porządku, mistrzu? Może jeszcze się wycofać…\n- Nie zawsze można uciec. Dla nich chwila jest właśnie taka.
622. [Kwestia komentatora (Dawn Office) [announcer_round_givebigdmg_19_1]] 제법 좋은 일격이군. 저런 실력 있는 해결사가 도시에 많아져야 할 텐데 말이야. 저도… 더 노력해야겠네요.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_round_givebigdmg_19_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Quite the singular strike. The City could use more Fixers like them.\n- I'll... try harder, too.
   PL: - Całkiem dobry cios. Przydałoby się Miastu więcej takich zdolnych Fikserów.\n- Ja też… muszę się bardziej starać.
623. [Kwestia komentatora (Dawn Office) [announcer_round_givebigdmg_19_2]] 저도 이렇게 할 수 있을까요? 물론이지. 필립 군은 재능이 있다네. 그걸 아는 사람이 매일 쌍화차 심부름이나 시켜요?
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_round_givebigdmg_19_2].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Do you think I'll be able to pull off something like that in the future?\n- Of course, Philip. I see great potential within you.\n- Oh, sure. Is that why you give him the ssanghwa-cha brewing duty all the time?
   PL: - Czy ja też tak kiedyś potrafię?\n- Oczywiście. Młody Philip ma talent.\n- To czemu codziennie każe mu pan biegać po ziołową herbatę?
624. [Kwestia komentatora (Dawn Office) [announcer_multikillenemy_19_1]] 허허… 젊을 적을 보는 것 같군. 스승님은 젊을 적에도 굉장하셨다 들었어요… 필립. 영감님 자꾸 띄워주면 버릇 나빠져.
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_multikillenemy_19_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hoho, this is like watching my younger self fight.\n- I heard you really were something back in the day, master.\n- Stop buttering gramps up, Philip. Or he'll start expecting it in every other sentence.
   PL: - Ho, ho… Jakbym patrzył na siebie za młodu.\n- Słyszałem, że za młodu był pan niesamowity, mistrzu…\n- Philip. Nie podlizuj się dziadkowi, bo mu się w głowie poprzewraca.
625. [Kwestia komentatora (Dawn Office) [announcer_equip_19_1]] 이번 의뢰는 다른 해결사의 전투에 참관해서… 흠, 이미 읽어봤으니 설명은 됐다네. 나도 내용은 이미 숙지했으니까, 브리핑 해줄 필요 없어. 넵…
   źródło: BattleAnnouncerDlg/Announcer_Dawn_19.json :: dataList[id=announcer_equip_19_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In this contract, we are tasked with observing another Fixer's—\n- Hm, no need to read it word for word. I have already perused it.\n- Same here, I know all the necessary info. No need for a briefing.\n- Okay...
   PL: - W tym zleceniu mamy obserwować walkę innego Fiksera-\n- Hm, już to przeczytałem, objaśniać nie trzeba, ano.\n- Ja też znam treść, nie musisz nam robić odprawy.\n- Dobra…

## Komentator bitwy [20]: Sancho (산초)
- ID komentatora: `20` · pliki kwestii: BattleAnnouncerDlg/Announcer_Sancho_20.json

626. [Komentator [20] — nazwa] 산초
   źródło: Announcer.json :: dataList[id=20].name
   limit: do 40 znaków
   EN: Sancho
   PL: Sancho
627. [Kwestia komentatora (Sancho) [announcer_cheer_20_1]] 두려움을 모르는 건 나쁘지 않습니다만… 또 무식하게 돌격하실 거라면 전 빠지겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_cheer_20_1].dlg
   limit: do 210 znaków
   EN: It is not your bravery from which I find fault. Yet I would like to excuse myself if you are planning to charge them head-on with not so much as a plan... again.
   PL: Nieustraszoność to nic złego… ale jeśli Ojciec znowu zamierza szarżować na ślepo, to ja się wypisuję.
628. [Kwestia komentatora (Sancho) [announcer_cheer_20_2]] 어떤 상황이 닥쳐와도… 포기하…! 아… 이건 못하겠습니다. 너무 유치하잖아요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_cheer_20_2].dlg
   limit: do 180 znaków
   EN: No matter what trial... may strike us... we shan't ever...! No, I give up. I refuse to do this, this line is too ridiculously juvenile.
   PL: Cokolwiek nas spotka… nie poddawajmy si…! Nie… Tego nie dam rady. To zbyt dziecinne.
629. [Kwestia komentatora (Sancho) [announcer_specialcheer_20_1]] 설마 이런 상황이면 제가 응원이라도 해줄 거라 생각하신겁니까? 으으… 윽… 히, 힘내십시오.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_specialcheer_20_1].dlg
   limit: do 160 znaków
   EN: What, are you expecting me to 'cheer you on from the sidelines' or something? ... Nngh... ugh... Y-yay, y-you can do this.
   PL: Czyżby Ojciec liczył, że w takiej chwili będę mu kibicować? Mmm… Ugh… P-powodzenia.
630. [Kwestia komentatora (Sancho) [announcer_specialcheer_20_2]] 가족들이 이걸 봤으면… 다들 걱정했을 겁니다. 돌시네아는 질색했을지도 모르지만요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_specialcheer_20_2].dlg
   limit: do 170 znaków
   EN: If our Family saw us doing this, they'd all be very, very concerned. Perhaps Dulcinea would have simply found this ridiculous.
   PL: Gdyby Rodzina to widziała… wszyscy by się martwili. Choć Dulcynea pewnie tylko by się skrzywiła.
631. [Kwestia komentatora (Sancho) [announcer_enemy_break_20_1]] 저대로 돌려보낼 생각은 아니시죠? 확실히 처리해야 합니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_break_20_1].dlg
   limit: do 120 znaków
   EN: You don't plan on leaving them like that, do you? Finish them off for good.
   PL: Chyba nie zamierza ich Ojciec tak zostawić? Trzeba to porządnie dokończyć.
632. [Kwestia komentatora (Sancho) [announcer_ally_break_20_1]] 또 방심하다가 당하셨네요… 하지만 아직 더 할 수 있으신 거 알고 있습니다. 조금 더 해보시죠.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_ally_break_20_1].dlg
   limit: do 150 znaków
   EN: You should stop letting your guard down... But I know that you have more in you. Let us give it another attempt.
   PL: Znowu Ojciec się zagapił i oberwał… Ale wiem, że stać Ojca na więcej. Spróbujmy jeszcze raz.
633. [Kwestia komentatora (Sancho) [announcer_killenemy_20_1]] 지긋지긋한 전투가 드디어 하나 끝났네요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_killenemy_20_1].dlg
   limit: do 120 znaków
   EN: One dreary battle comes to an end.
   PL: Jedna z tych nieznośnych bitew wreszcie dobiegła końca.
634. [Kwestia komentatora (Sancho) [announcer_ally_dead_20_1]] …어디 잘 옮겨둘테니까, 빨리 재생하고 돌아오십시오. 이대로 모험을 끝낼 순 없잖습니까.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_ally_dead_20_1].dlg
   limit: do 200 znaków
   EN: ... I'll put you out of people's sight, so regenerate swiftly and return to the field of battle. You're not planning on ending this adventure here, are you?
   PL: …Odniosę Ojca w jakieś bezpieczne miejsce, a Ojciec niech się szybko zregeneruje i wraca. Przecież nie skończymy tej przygody w takim miejscu.
635. [Kwestia komentatora (Sancho) [announcer_enemy_adv_20_1]] 뭡니까, 이 바보 같은 전투는… 뻔하죠. 또 책에서 이상한 이야기를 읽고 따라 하시다가 이렇게 된 거 아닙니까? 제가 진짜 어버이 때문에 제 명에 못살겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_adv_20_1].dlg
   limit: do 260 znaków
   EN: What is this unwise battle strategy...? No, why am I even asking? You are trying to reenact one of those ridiculous tales from the books, aren't you? You are knocking centuries off my lifespan, Father.
   PL: Co to za głupia walka… Nie, wiadomo. Znowu Ojciec wyczytał w książce jakąś dziwną historię i chciał ją odegrać, prawda? Przez Ojca naprawdę nie dożyję swoich lat.
636. [Kwestia komentatora (Sancho) [announcer_ally_adv_20_1]] 걱정은 하지 않겠습니다. 어차피 이미 이길거라고 확신하고 있으실 테니까.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_ally_adv_20_1].dlg
   limit: do 120 znaków
   EN: I will not worry, for you must already be certain of your victory.
   PL: Nie będę się martwić. Ojciec i tak jest już pewien zwycięstwa.
637. [Kwestia komentatora (Sancho) [announcer_danger_20_1]] 이번에 받으신 의뢰가 기한이 꽤 촉박합니다. 여기서 한시라도 지체했다간… 늦을 겁니다.\n…그러게 제가 다른 의뢰를 받자고 했지 않습니까.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_danger_20_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We do not have much time to complete this contract. We will likely not meet the deadline should we dally here any longer than necessary.\n... I did warn you that we should take on a different contract.
   PL: To zlecenie ma bardzo napięty termin. Jeśli zmitrężymy tu choć chwilę… nie zdążymy.\n…A mówiłam, żebyśmy wzięli inne zlecenie.
638. [Kwestia komentatora (Sancho) [announcer_enemy_specialskill_20_1]] 평범한 적은 아닌가 보네요. 방심하지 말고 제대로 막으셔야 합니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_specialskill_20_1].dlg
   limit: do 140 znaków
   EN: This is no common foe... Do not let your guard down this time, and pay close attention to their patterns.
   PL: To chyba nie jest zwykły wróg. Proszę uważać i porządnie się zasłonić.
639. [Kwestia komentatora (Sancho) [announcer_enemy_specialgimmick_20_1]] 그 거인들과 싸울 때가 떠오르네요. 또 날아가기 싫으시면, 제대로 보고 대처하셔야 합니다. 이번엔 안 받아드릴 테니까요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_specialgimmick_20_1].dlg
   limit: do 210 znaków
   EN: This is reminiscent of our battle against the giants. Focus, unless you wish them to thrash and send you flying again. I won't be there to catch you this time.
   PL: Przypominają mi się te olbrzymy, z którymi walczyliśmy. Jeśli Ojciec nie chce znowu polecieć w powietrze, niech patrzy uważnie. Tym razem nie będę łapać.
640. [Kwestia komentatora (Sancho) [announcer_advatk_physical_20_1]] 괜찮은 공격이네요. 앞으로도 그렇게만 해주세요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_advatk_physical_20_1].dlg
   limit: do 120 znaków
   EN: An effective strike. Perhaps you should try this angle of attack again.
   PL: Niezły cios. Proszę tak dalej.
641. [Kwestia komentatora (Sancho) [announcer_disadvatk_physical_20_1]] 그걸 그 무기로 때리시면… 하아…
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_disadvatk_physical_20_1].dlg
   limit: do 120 znaków
   EN: Father, that weapon is ineffective against this foe... haah...
   PL: Akurat tą bronią w to walić… Haa…
642. [Kwestia komentatora (Sancho) [announcer_advatk_attr_20_1]] 약점을 잘 노리셨습니다. 이제 해결사의 전투법도 익숙해지셨네요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_advatk_attr_20_1].dlg
   limit: do 150 znaków
   EN: A well-aimed strike against their weakness. I see that you have fast grown accustomed to the Fixers' techniques.
   PL: Celnie w słaby punkt. Widzę, że Ojciec przywykł już do stylu walki Fikserów.
643. [Kwestia komentatora (Sancho) [announcer_disadvatk_attr_20_1]] …앞으로 그런 어설픈 공격은 하지 마십시오. 적어도 제 앞에서는 체통을 지켜주시죠…
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_disadvatk_attr_20_1].dlg
   limit: do 160 znaków
   EN: ... Please do not attempt such clumsy attacks again. You have a reputation to maintain... at least while I am watching.
   PL: …Proszę więcej nie wyprowadzać takich niezdarnych ciosów. Przynajmniej przy mnie niech Ojciec zachowa twarz…
644. [Kwestia komentatora (Sancho) [announcer_enemy_specialbuff_20_1]] 너무 약올리신 것 같은데요… 적의 기세가 확연히 달라졌어요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_specialbuff_20_1].dlg
   limit: do 120 znaków
   EN: You may have been taunting them too roguishly... They look serious.
   PL: Chyba Ojciec za bardzo ich podrażnił… Wróg ma teraz zupełnie inny zapał.
645. [Kwestia komentatora (Sancho) [announcer_enemy_specialdebuff_20_1]] …어버이의 그 유치한 말투도 도움이 될 때가 있네요.\n화가 나서 제대로 된 판단이 안 서는 모양입니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_specialdebuff_20_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... It seems that your ridiculous way of speaking has its merits, Father.\nThe foe appears infuriated to the point of losing their senses.
   PL: …Ta dziecinna maniera Ojca czasem jednak się przydaje.\nWróg tak się wściekł, że nie myśli trzeźwo.
646. [Kwestia komentatora (Sancho) [announcer_ally_specialbuff_20_1]] …어쩐 일로 진짜 도움되는 걸 걸치고 오셨네요? 이대로 몰아넣으시죠.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_ally_specialbuff_20_1].dlg
   limit: do 150 znaków
   EN: ... Where did you find that? I can't believe you actually found something of use. Let us take advantage of it now.
   PL: …Proszę, tym razem Ojciec przyszedł w czymś naprawdę przydatnym? Przyciśnijmy ich.
647. [Kwestia komentatora (Sancho) [announcer_ally_specialdebuff_20_1]] 왜 자꾸 이상한 걸 달고 오시는 건지… 유물 사기라도 당하신 겁니까? 또?
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_ally_specialdebuff_20_1].dlg
   limit: do 120 znaków
   EN: What's this now...? Did they swindle you into purchasing a fake Relic? Again?
   PL: Czemu Ojciec ciągle przynosi na sobie jakieś dziwactwa… Znowu ktoś wcisnął Ojcu fałszywy relikt? Znowu?
648. [Kwestia komentatora (Sancho) [announcer_enemy_destroy_20_1]] 깔끔하게 잘랐습니다. 이제 니콜리나와 솜씨가 비슷해지셨는데요?
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_destroy_20_1].dlg
   limit: do 120 znaków
   EN: Well cut. Your skills with the blade are now as nearly adept as Nicolina's.
   PL: Czyste cięcie. Ojciec tnie już prawie jak Nicolina.
649. [Kwestia komentatora (Sancho) [announcer_enemy_destroy_20_2]] 본래의 힘을 쓴다면 3초면 충분하겠지만… 이렇게 하나하나 파괴해나가는 싸움도 나쁘지 않네요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_enemy_destroy_20_2].dlg
   limit: do 210 znaków
   EN: We should be able to obliterate them in three seconds, should we unleash our true strength, but I find facing them head-on one-by-one oddly... enjoyable as well.
   PL: Gdybyśmy użyli prawdziwej siły, wystarczyłyby trzy sekundy… ale i taka walka, kawałek po kawałku, ma swój urok.
650. [Kwestia komentatora (Sancho) [announcer_round_takebigdmg_20_1]] 제가 누누이 조심하라고 말씀드렸지 않습니까…
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_round_takebigdmg_20_1].dlg
   limit: do 120 znaków
   EN: Haven't I warned you time and again to not let your guards down...?
   PL: Ile razy prosiłam, żeby Ojciec uważał…
651. [Kwestia komentatora (Sancho) [announcer_round_takebigdmg_20_2]] 위기를 극복하고 시련을 헤쳐 나가는 해결사에 대한 로망은… 납득했습니다. 그렇지만 고의로 이런 상황을 만드는 건 제발 그만두시면 안 됩니까?
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_round_takebigdmg_20_2].dlg
   limit: do 250 znaków
   EN: I... can accept your fantasies of becoming a Fixer who must face and overcome such trials and tribulations. But can you please stop deliberately putting ourselves in those such tribulations?
   PL: Te marzenia o Fikserze, który pokonuje kryzysy i przechodzi próby… rozumiem. Ale czy Ojciec mógłby w końcu przestać specjalnie pakować nas w takie sytuacje?
652. [Kwestia komentatora (Sancho) [announcer_round_givebigdmg_20_1]] 이제야 실력을 좀 내시네요. 평소에도 이러면 얼마나 좋습니까.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_round_givebigdmg_20_1].dlg
   limit: do 120 znaków
   EN: Now, that's slightly closer to your true power. Can't we just do this every day?
   PL: Nareszcie Ojciec pokazuje, co potrafi. Gdyby tak na co dzień…
653. [Kwestia komentatora (Sancho) [announcer_round_givebigdmg_20_2]] 여관에 가면 또 한참을 떠드시겠네… 음, 바리에게 해줄 이야기가 또 늘었군요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_round_givebigdmg_20_2].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I suppose he'll be talking the taverngoers' ears off with his tales of heroics again...\nMm. This may have been another tale worth sharing with Bari.
   PL: W gospodzie znowu będzie o tym opowiadał godzinami…\nMm, Bari usłyszy kolejną historię.
654. [Kwestia komentatora (Sancho) [announcer_multikillenemy_20_1]] …이번 모험은 꽤 멋있는 마무리가 될 것 같네요. 흠흠, 아무것도 아닙니다.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_multikillenemy_20_1].dlg
   limit: do 150 znaków
   EN: ... It seems that this adventure of ours will meet a rather fine conclusion this time. ... Ahem, hm. It's nothing.
   PL: …Ta przygoda chyba będzie miała całkiem piękny finał. Ehem. Nic, nic.
655. [Kwestia komentatora (Sancho) [announcer_equip_20_1]] 저번 라만차랜드 내레이션으로는 부족했던 겁니까? 이번에는 또 무슨 이상한 걸 시키시려고… 하아… 안 하겠다는 건 아니지만요.
   źródło: BattleAnnouncerDlg/Announcer_Sancho_20.json :: dataList[id=announcer_equip_20_1].dlg
   limit: do 190 znaków
   EN: You are asking more of me after what I did for the La Manchaland narration? What kind of ridiculous— Haah... I will do it. This was not a refusal.
   PL: Nie dość było narracji w La Manchalandzie? Jakie dziwactwo każe mi Ojciec robić tym razem… Haa… Nie mówię, że odmawiam.

## Komentator bitwy [21]: Don Quixote (돈키호테)
- ID komentatora: `21` · pliki kwestii: BattleAnnouncerDlg/Announcer_DonQuixote_21.json

656. [Komentator [21] — nazwa] 돈키호테
   źródło: Announcer.json :: dataList[id=21].name
   limit: do 40 znaków
   EN: Don Quixote
   PL: Don Quixote
657. [Kwestia komentatora (Don Quixote) [announcer_cheer_21_1]] 자, 동료들이여! 자세를 갖추고 저들을 맞이하세! 우리를 가로막는 저 시련을 해치우고, 끝나지 않는 모험을 향하여!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_cheer_21_1].dlg
   limit: do 190 znaków
   EN: Hark, dear compatriots! Let us face them in open challenge! We shall triumph over this ordeal and continue our pursuit of the endless adventure!
   PL: Hej, druhowie! Stańmy w szyku i przyjmijmy ich jak należy! Rozgromimy tę próbę, co drogę nam zastępuje, i naprzód, ku przygodzie bez końca!
658. [Kwestia komentatora (Don Quixote) [announcer_cheer_21_2]] 어떤 상황이 닥쳐와도 포기하지 마세나! 저들의 공격은 우리의 투지를 꿰뚫을 수 없을테니!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_cheer_21_2].dlg
   limit: do 120 znaków
   EN: We shan't ever give up, no matter the peril! Their assault pales before our burning passion!
   PL: Cokolwiek nas spotka, nie poddawajmy się! Ich ciosy nie przebiją naszego ducha!
659. [Kwestia komentatora (Don Quixote) [announcer_specialcheer_21_1]] 이 따위 협잡질을… 크흠! 저들의 술수는 잠깐일 뿐이네! 결국 우리에게 꺾여버릴 것이 자명하니!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_specialcheer_21_1].dlg
   limit: do 150 znaków
   EN: You insolent— Ahm! Their vile trickery is but a passing misery! In the end, we shall prevail and break their spears!
   PL: Cóż za szalbierstwo… Ehem! Ich sztuczki to rzecz chwilowa! Wszak jasne, że w końcu przed nami ulegną!
660. [Kwestia komentatora (Don Quixote) [announcer_specialcheer_21_2]] 그 어떤 모험에도 위기가 없던 적은 없었네! 그러나 이야기의 끝에는 언제나 승리 뿐이었지.\n그렇네! 바로 우리들의 이야기지!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_specialcheer_21_2].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Not once have we embarked on an adventure sans danger! Yet, at the end of each tale, 'twas us who have always seized victory!\nForsooth, 'tis a recounting of our very tale!
   PL: Nie było jeszcze przygody bez niebezpieczeństw! Lecz na końcu opowieści zawsze czekało jeno zwycięstwo.\nTak jest! Mowa o naszej opowieści!
661. [Kwestia komentatora (Don Quixote) [announcer_enemy_break_21_1]] 기회를 잡았네! 휘청이는 저자를 꺾어 넘긴다면, 저들의 사기가 떨어질 것이 뻔하지. 돌격하세!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_break_21_1].dlg
   limit: do 140 znaków
   EN: Winds of victory are at our backs! Topple that staggered foe, and their morale shall be broken! CHARGE!
   PL: Oto sposobność! Powalcie tego, co się chwieje, a ich duch upadnie, to pewne. Do szarży!
662. [Kwestia komentatora (Don Quixote) [announcer_ally_break_21_1]] 잠시 무릎 꿇는 것을 두려워 하지 마시게! 침 바르면 낫는다네!\n…음, 이건 좀 과했나…
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_ally_break_21_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thou mustn't fear having to take a knee from time to time! A bit of my slobber upon thy wound, and it shall be healed posthaste, forsooth!\n... Um. Perhaps that was too much...
   PL: Nie lękajcie się klęknąć na chwilę! Splunąć na ranę i przejdzie!\n…Hm, czy aby nie przesadziłam…
663. [Kwestia komentatora (Don Quixote) [announcer_killenemy_21_1]] 적의는 땅에 떨어졌네! 이제 우리를 누가 막겠는가!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_killenemy_21_1].dlg
   limit: do 120 znaków
   EN: We have smote the morale of our foes to the dirt! None shall stand in our way!
   PL: Wrogi zapał legł w prochu! Któż nas teraz zatrzyma!
664. [Kwestia komentatora (Don Quixote) [announcer_ally_dead_21_1]] …내가 그대를 기억하겠네. 나리께서도 그대를 기억할 것이네.\n용맹하게 싸운 그대여, 곧 되돌아 올 것을 고대하겠네.
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_ally_dead_21_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... I shall remember thee; as shall Manager Esquire.\nThou hast fought valorously. I await thy return with anticipation.
   PL: …Zapamiętam cię. I Mości Kierownik cię zapamięta.\nWalczyłeś mężnie, wyczekuję twego rychłego powrotu.
665. [Kwestia komentatora (Don Quixote) [announcer_enemy_adv_21_1]] 어버이시여. 당신은 이러한 난관에서 어떤 선택을 했을까요.\n…하하, 이런 걸 겪었던 분이 아니시지. 자! 아직 끝을 모르는 법이네!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_adv_21_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What would you have done in such a situation, Father?\n... Haha. I don't suppose he was ever in such a situation. Hark! 'Tis not the end, my compatriots!
   PL: Ojcze. Co ty byś uczynił w takiej opresji?\n…Ha, ha, wszak on nigdy czegoś takiego nie przeżył. Hej! Końca jeszcze nie znamy!
666. [Kwestia komentatora (Don Quixote) [announcer_ally_advex_21_1]] 그대들은… 낙마하지 않을 것이네. 피를 흘리고, 숨이 가빠져와도 결국 우위를 점했기 때문이지.
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_ally_advex_21_1].dlg
   limit: do 220 znaków
   EN: Thou shalt remain steadfast upon thy steeds, my compatriots. No matter how much we bled, no matter how labored our breathing became, victory was always within our grasp.
   PL: Wy… nie spadniecie z koni. Choćby krew płynęła i tchu brakowało, przewagę wszak zdobyliście.
667. [Kwestia komentatora (Don Quixote) [announcer_danger_21_1]] 이 마지막 돌격에 성패가 달렸네! 열세에 부딪혔으나, 결국 승리의 서사가 우리의 손에 의해 쓰일 것이니!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_danger_21_1].dlg
   limit: do 200 znaków
   EN: This final change shall change the tides of battle! Cornered we may be at this moment, yet the epic tale of today's victory shall be written by our hands!
   PL: Od tej ostatniej szarży wszystko zależy! Choć los nam nie sprzyja, to naszymi rękami zostanie spisana epopeja zwycięstwa!
668. [Kwestia komentatora (Don Quixote) [announcer_enemy_specialskill_21_1]] 돌시네아도 퍼레이드의 마지막이면 저런 화려한 장면을 준비하곤 했었지…\n나는 이미 알고 있어서 아무렇지도 않았고. 그러니 우리도 아무런 위협 없이 대처할 수 있을 것일세!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_specialskill_21_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just like Dulcinea's elaborate preparations for her Parade's finale...\nBut I already knew it was coming, so it didn't affect me much. ...Thus! We shan't be troubled by such craftiness! Prithee, prepare thyself accordingly!
   PL: Dulcynea też na koniec parady szykowała takie olśniewające widowiska…\nJam to już znała, więc nic mi nie było. Przeto i my odeprzemy to bez żadnej trwogi!
669. [Kwestia komentatora (Don Quixote) [announcer_enemy_specialgimmick_21_1]] 그대들, 기억하고 있지 않은가! 이발사의 깜짝 어트랙션을!\n눈을 동그랗게 뜨고 집중하면, 저런 기교는 그다지 어려울 것도 없지 않겠는가!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_specialgimmick_21_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dost thou recall the Barber's attraction with its ample surprises?!\nBehold carefully with thine eyes wide open, and let not such deceit befuddle thee!
   PL: Pamiętacie, druhowie! Niespodziankową atrakcję Balwierza!\nWytrzeszczcie oczy i skupcie się, a takie sztuczki okażą się wcale nie straszne!
670. [Kwestia komentatora (Don Quixote) [announcer_advatk_physical_21_1]] 완-다풀한 선택이었소, 나리! 저들의 약점이 뻔히 보이는 게로군!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_advatk_physical_21_1].dlg
   limit: do 120 znaków
   EN: A perfectly WANDA-FUL choice, Manager Esquire! Forsooth, thine eyes see true!
   PL: Won-derful wybór, Mości Kierowniku! Ich słabość jak na dłoni!
671. [Kwestia komentatora (Don Quixote) [announcer_disadvatk_physical_21_1]] 어험… 크흠. 나리의 속 깊은 뜻을 본인이 헤아리기엔 쉽지 않나보네…
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_disadvatk_physical_21_1].dlg
   limit: do 120 znaków
   EN: Ahem... Ahem. Truly, the profundity of thy wisdom is... quite... ineffable...
   PL: Ehem… Ehem. Głębokich zamysłów Mości Kierownika chyba nie jest mi łatwo pojąć…
672. [Kwestia komentatora (Don Quixote) [announcer_advatk_attr_21_1]] 나리의 혜안은 정말이지… 크흑, 감동적이지 않을 수 없네!\n해결사 영웅기에 이런 구절이 있었지, 어디보자…
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_advatk_attr_21_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thy far-seeing—metaphorical—eyes truly are... ah, it brings a tear to mine very own eyes!\nI have espied a perfect quote for one such situation in one of my books of Fixer heroics. Hmm...
   PL: Bystrość Mości Kierownika jest zaiste… Chlip, nie sposób się nie wzruszyć!\nW pewnej kronice bohaterów-Fikserów był ustęp akurat na tę okazję, zaraz, zaraz…
673. [Kwestia komentatora (Don Quixote) [announcer_disadvatk_attr_21_1]] 오잉? 그건 저들이 거리낄 것 같지 않네만… 아아, 한 수 접어 주신 겐가!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_disadvatk_attr_21_1].dlg
   limit: do 190 znaków
   EN: Hoh? Yet our foes appear quite sturdy against one such strike... Aah, thou art giving them a chance for a fair duel, then! Forsooth, carry thee on!
   PL: Ojej? Toż ich to wcale nie rusza… Ach, Mości Kierownik daje im fory!
674. [Kwestia komentatora (Don Quixote) [announcer_enemy_specialbuff_21_1]] 혈액팩이라도 먹었나… 아, 아니지. 저들이 기세등등하니, 잠시 경계하세!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_specialbuff_21_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Did they feed them blood packs or something...? N-no.\nOur foes stand over yonder, brimming with morale! Prithee, watch thyself!
   PL: Batonik z krwi zjedli czy co… N-nie, nic.\nWróg pełen animuszu, miejcie się na baczności!
675. [Kwestia komentatora (Don Quixote) [announcer_enemy_specialdebuff_21_1]] 저들도 내가 물을 싫어하듯 극도로 기피하는 것이 있었군!\n으윽… 입 밖으로 꺼내는 것도 조금 메스껍네.
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_specialdebuff_21_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Tis clear that thy strike against them was much like splashing water against myself!\nUgh... I threw up a little merely by mentioning it.
   PL: Oni też mają coś, czego nie znoszą tak jak ja wody!\nUgh… Aż mnie mdli, gdy o tym mówię.
676. [Kwestia komentatora (Don Quixote) [announcer_ally_specialbuff_21_1]] …음, 다들 기운이 넘치는군! 역시 본인이 직접 선별한 용기를 북돋는 영웅담 TOP 5가 도움이 되었는가?
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_ally_specialbuff_21_1].dlg
   limit: do 200 znaków
   EN: ... Mm! I espy a powerful aura amongst thee! How didst thou enjoy the TOP 5 tales of heroics to inspire courage, chosen by none other than thine truly?!
   PL: …Hm, cóż za wigor! Azaliż pomogło TOP 5 krzepiących opowieści o bohaterach, które sama wybrałam?
677. [Kwestia komentatora (Don Quixote) [announcer_ally_specialdebuff_21_1]] 본인에게는 그 신부… 만큼의 말솜씨는 없지만, 그대들의 수심을 최대한 위로해보겠네…\n…왜 더욱 인상을 찌푸리는겐가?
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_ally_specialdebuff_21_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though I may not be blessed with the gift of loquaciousness as the Priest was, I... shall try mine utmost to lift troubles from thy heart.\n... Wherefore art thou making such displeased wrinkles in thy face?
   PL: Nie mam takiego daru wymowy jak… Proboszcz, lecz postaram się ukoić wasze troski…\n…Czemuż marszczycie się jeszcze bardziej?
678. [Kwestia komentatora (Don Quixote) [announcer_enemy_destroy_21_1]] 부위 한쪽이 떨어져 나갔군! 과거 본인의 모험에서도… 크흠.
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_destroy_21_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah, thou hast chipped off a part! This brings to mind an adventure of mine when—\nMm.
   PL: Odpadła mu część ciała! W jednej z mych dawnych przygód też…\nEhem.
679. [Kwestia komentatora (Don Quixote) [announcer_enemy_destroy_21_2]] 중요한 조각이 떨어져 나갔으니, 균형을 잃고 무너질 결말만이 남았겠군! 가세나!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_enemy_destroy_21_2].dlg
   limit: do 170 znaków
   EN: A significant part of our foe hath been hewn off their body! Only a deadly conclusion awaits them; thus ride, ride to their demise!
   PL: Odpadł ważny kawałek, zatem pozostał im jeno finał, w którym tracą równowagę i padają! Naprzód!
680. [Kwestia komentatora (Don Quixote) [announcer_round_takebigdmg_21_1]] 이, 이건… 큭… 어버이셨다면 저런 것쯤은…
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_round_takebigdmg_21_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: F-fie...\nAgh... Father could have obliterated that fool in an instant...
   PL: C-cóż to…\nUgh… Gdyby to był Ojciec, z czymś takim…
681. [Kwestia komentatora (Don Quixote) [announcer_round_takebigdmg_21_2]] 저들의 저항이 생각보다 거셌네… 하지만, 마음이 꺾이지 않으면 이 위기도 극복할 수 있을 것일세!\n해보지 않으면 모르는 것 아닌가!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_round_takebigdmg_21_2].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Their assault was rather unforgiving... Yet, let not thy heart falter, and we shall live to see another day!\nVerily, how doth one know the outcome of a battle without nary an attempt?!
   PL: Opór wroga był cięższy, niż sądziłam… Ale póki serce się nie łamie, przetrwamy i ten kryzys!\nWszak nie spróbujesz, nie wiesz!
682. [Kwestia komentatora (Don Quixote) [announcer_round_givebigdmg_21_1]] 보, 본인이 방금 무얼 본 것인가?! 어엄청나게 강한 일격을…!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_round_givebigdmg_21_1].dlg
   limit: do 120 znaków
   EN: Wh-whatever was that strike?! 'Twas a smiting of proportions most grand...!
   PL: C-cóż jam przed chwilą ujrzała?! Cios niesłychanej mocy…!
683. [Kwestia komentatora (Don Quixote) [announcer_round_givebigdmg_21_2]] 방금 전의 위대한 일격을 기록하는 중이라네. 이따가 버스에서 회고해야 하지 않겠는가!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_round_givebigdmg_21_2].dlg
   limit: do 160 znaków
   EN: Aha, I am documenting this most impressive strike, for such momentous assault must later be recounted amongst our peers!
   PL: Spisuję właśnie ten wielki cios. Trzeba go będzie później wspominać w autobusie!
684. [Kwestia komentatora (Don Quixote) [announcer_multikillenemy_21_1]] 우오오오! 입이 다물어지지 않을 정도의 일격이었네!!!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_multikillenemy_21_1].dlg
   limit: do 120 znaków
   EN: UOOOOH! A singular strike, the awe from which hath dislocated my jaw!!!
   PL: Uooooo! Od takiego ciosu szczęka opada!!!
685. [Kwestia komentatora (Don Quixote) [announcer_equip_21_1]] 흠흠! 본인도 이 녹음을 정말 해보고 싶었는데 잘됐군! 새로운 마음가짐으로 임무에 임하겠네!
   źródło: BattleAnnouncerDlg/Announcer_DonQuixote_21.json :: dataList[id=announcer_equip_21_1].dlg
   limit: do 160 znaków
   EN: Hmhm! Much did I wish to partake in one such recording activity myself! Prepared I am to take on such responsibilities!
   PL: Hm, hm! Też bardzo chciałam nagrać takie coś, cóż za radość! Przystępuję do zadania z nowym duchem!

## Komentator bitwy [22]: Bloodfiends of La Mancha (라만차의 혈귀)
- ID komentatora: `22` · pliki kwestii: BattleAnnouncerDlg/Announcer_LaMancha_22.json

686. [Komentator [22] — nazwa] 라만차의 혈귀
   źródło: Announcer.json :: dataList[id=22].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Bloodfiends\nof La Mancha
   PL: Krwiopijcy z La Manczy
687. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_cheer_22_1]] 저희도 가서 도와줄까요, 돌시네아님? 아니, 내가 방망이나 맞는 역할에 들어갈 순 없어. 오오… 타당한 의견이십니다.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_cheer_22_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Shall we join them down there and help, Lady Dulcinea?\n- No, I won't suffer the indignity of letting them strike me with those bats.\n- Ooh... truly, a stance most sensible.
   PL: - Może też tam pójdziemy pomóc, pani Dulcyneo?\n- Nie. Nie będę grała tej, którą okłada się pałkami.\n- Ooo… Słuszne zdanie.
688. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_cheer_22_2]] …해결사가 혈귀를 때려잡는 어트랙션이 있어도 되는 거야? 어버이의 자비와 포용력을 상징하는 것 아니겠습니까. 어버이의 은혜로운 해결사 타임으로 이름을 바꿀까요? …한심해.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_cheer_22_2].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... Tad peculiar to have a Bloodfiend-hunting attraction here.\n- It is but a show of Father's mercy and capacity for tolerance.\n- Shall we change its name to 'Father's Merciful Demonstration of His Capacity for Tolerance'?\n- ... How fatuous.
   PL: - …Wolno w ogóle mieć atrakcję, w której Fikserzy tłuką Krwiopijców?\n- Wszak to symbol miłosierdzia i wyrozumiałości Ojca.\n- Może zmienimy nazwę na Łaskawa Godzina Fiksera od Ojca?\n- …Żałosne.
689. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_specialcheer_22_1]] 자! 아직 어트랙션은 돌아가고 있습니다! 벌써 지친 건 아니겠죠? 혹 정신적으로 지쳤다면 제게 찾아와주십시오.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_specialcheer_22_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Well, well! The timer's still tickin'! Don't tell me you guys are tuckered out already!\n- If you are mentally fatigued, do not hesitate to pay me a visit.
   PL: - No dalej! Atrakcja wciąż trwa! Chyba już nie jesteście zmęczeni?\n- Jeśli zmęczyliście się psychicznie, proszę przyjść do mnie.
690. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_specialcheer_22_2]] 다들 휘청휘청하네. 볼썽사납게. 저 또한 즐기는 방법 중 하나… 하나하나 설명할 필요 없어. 저렇게 뛰어다니는 게 뭐가 재밌다고.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_specialcheer_22_2].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Look at them, swaying from side to side so ungracefully.\n- I suppose that could be another way of enjoying this—\n- Don't make excuses for them. I fail to see how any of this could be even remotely entertaining.
   PL: - Wszyscy się zataczają. Co za brak gracji.\n- To także jeden ze sposobów zabawy-\n- Nie musisz mi tego tłumaczyć. Co niby jest zabawnego w takim bieganiu.
691. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_break_22_1]] 이번 타임 특별 이벤트! 저쪽에 기절한 혈귀들을 때리면 추가 점수를 증정합니다! 이발사여… 규칙을 사사로이 자주 바꾸는 것은 좋지 않습니다. 이쪽이 더 재밌으니까 괜찮아!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_break_22_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - FEVER TIME! Smack those unconscious Bloodfiends there to earn EXTRA points!\n- O Barber... such flippant bending of the of rules cannot be healthy for the longevity of the game.\n- It's more fun this way, don'tcha worry about it!
   PL: - Specjalna akcja w tej rundzie! Kto przyłoży ogłuszonym Krwiopijcom, dostaje dodatkowe punkty!\n- Balwierzu… zmienianie zasad na własną rękę nie jest dobre.\n- Tak jest zabawniej, więc luz!
692. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_ally_break_22_1]] 아니! 저기 위험에 빠진 동료가! 훌륭한 해결사는 동료를 버리지 않는다. 어버이께서 귀가 닳도록 하던 말씀이지요.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_ally_break_22_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh no! Your friend's at risk, over there!\n- A Fixer worth their name doth not so lightly abandon their compatriot. Father has taught us that lesson many, many times.
   PL: - O nie! Tam kolega w niebezpieczeństwie!\n- Dobry Fikser nie porzuca towarzysza. Ojciec powtarzał nam to do znudzenia.
693. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_killenemy_22_1]] 자, 거기! 죽었으면 빨리 나와! 다쳤으면 의무실에 가시거나, 혈액바를 받아가십시오. 그럼 다음 혈귀들 왼쪽에서 습격!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_killenemy_22_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hey, you there! Get off the stage if you're dead!\n- If you are wounded, please visit the infirmary or pick up a hemobar.\n- Right, then! Next wave of Bloodfiends, enter from stage left!
   PL: - Hej, ty tam! Jak nie żyjesz, to schodź ze sceny!\n- Rannych prosimy do punktu medycznego albo po batonik z krwi.\n- To teraz następni Krwiopijcy atakują z lewej!
694. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_ally_dead_22_1]] …손님이 쓰러졌습니다. 어서 의무실로 이송해 주시길. 아… 내가 너희 힘조절하라고 했지!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_ally_dead_22_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... A guest has taken a fall. Please transport them to the infirmary.\n- Oh come on... Boys, girls! I told you to go easy on them!
   PL: - …Gość upadł. Proszę go szybko przenieść do punktu medycznego.\n- Ach… Mówiłam wam, żebyście nie bili na całego!
695. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_adv_22_1]] 이거. 이미 끝났네. 어린이 친구들도 있는데 그런 말을 하면 어떡해요, 돌시네아님!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_adv_22_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Well. That's game over, then.\n- My, Lady Dulcinea! Children are listening! You can't just say that, your grace!
   PL: - No. Już po wszystkim.\n- Pani Dulcyneo, tu są dzieci, nie można tak mówić!
696. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_ally_adv_22_1]] 역시 이런 힘든 어트랙션보단 내 퍼레이드가 더 재밌지 않아? 인간도 혈귀도, 가끔은 이리 직접 몸을 움직여 뛰놀고 싶어하더군요.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_ally_adv_22_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Isn't my Parade much more preferable to this physically taxing attraction?\n- I noticed that humans and Bloodfiends both enjoy frolicking and moving their bodies.
   PL: - Moja parada jest chyba zabawniejsza niż te męczące atrakcje, co?\n- I ludzie, i Krwiopijcy czasem lubią się tak poruszać i wyszaleć.
697. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_danger_22_1]] 째깍째깍. 이제 타임 리미트까지 시간이 얼마 남지 않았습니다! 모두 좀 더 힘내볼까요? 그래도 너무 조급해하지 않았으면 좋겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_danger_22_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Tick-tock! Time's running out, everyone! Let's keep pushing!\n- Yet I must advise you not to hasten too much.
   PL: - Tik-tak. Do limitu czasu zostało już niewiele! Damy z siebie jeszcze trochę?\n- Mimo to wolałbym, żeby się państwo zbytnio nie spieszyli.
698. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_specialskill_22_1]] 혈귀가 무시무시한 공격을 준비하기 시작했군요. 큰일이네요! 이걸 막으려면 여러분이 힘내주셔야겠죠?
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_specialskill_22_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Bloodfiends are preparing to launch a terrifying assault.\n- Oh no! Who but our dearest guests to prevent this big, scary attack?
   PL: - Krwiopijcy zaczęli szykować straszliwy atak.\n- Ojej, niedobrze! Żeby go odeprzeć, musicie się postarać, prawda?
699. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_specialgimmick_22_1]] …문제 난이도가 너무 높은 거 아냐? 어른도 즐길 수 있어야 한다고 어버이께서 난이도를 높이셨습니다. 하아…
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_specialgimmick_22_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... Isn't that question a bit too difficult?\n- Father raised the difficulty of the questions to make this attraction more enjoyable for adults as well.\n- Haaah...
   PL: - …Te zagadki nie są za trudne?\n- Ojciec podniósł poziom trudności, by i dorośli mogli się dobrze bawić.\n- Haaa…
700. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_advatk_physical_22_1]] 깨달음을 얻으셨군요. 퍼펙트! 모자를 쓰고 있는 혈귀에겐 방망이 대신 풍선칼이 정답이에요!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_advatk_physical_22_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I see that you have attained an understanding.\n- Perfect! Bloodfiends with hats are weak to foam swords!
   PL: - Widzę, że doznali państwo olśnienia.\n- Perfect! Na Krwiopijców w kapeluszach zamiast pałki najlepszy jest dmuchany miecz!
701. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_disadvatk_physical_22_1]] 저런! 아쉽게 방망이가 빗맞아버렸네요. 입구에 비치된 다른 무기로 공략해보는 건 어떻습니까?
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_disadvatk_physical_22_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Oh my! That swing completely whiffed!\n- Why not try a different weapon that may fit the occasion better? By the entrance.
   PL: - Ojej! Szkoda, pałka chybiła!\n- A może spróbują państwo innej broni? Leży przy wejściu.
702. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_advatk_attr_22_1]] 어? 저거 물병 아냐? 어, 어린이 친구! 물병은 어트랙션 내 반입 금지… 으아아악!!!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_advatk_attr_22_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Huh? Is that a water bottle?\n- H-hey, k-kiddo! Water bottles aren't allowed inside our rides— WAHHHH!!!
   PL: - Hę? To nie jest butelka wody?\n- H-hej, dzieciaczku! Wnoszenie wody na atrakcje jest zabronio… Aaaaaa!!!
703. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_disadvatk_attr_22_1]] 마늘로 다가오는 혈귀들을 물리칠 시간입니다. 어이없어. 마늘을 누가 무서워한다고.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_disadvatk_attr_22_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - It is time to ward away the encroaching Bloodfiends with garlic.\n- Ridiculous. Are any of us actually afraid of garlic?
   PL: - Pora odpędzić nadciągających Krwiopijców czosnkiem.\n- Absurd. Kto by się bał czosnku.
704. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_specialbuff_22_1]] 아아… 혈액바를 맛있게 먹었나 보군요. 투지가 서려 있는 모습이 흡족합니다. 저건 화가 난 거야. 네? 그게 정말입니까…? 뭐, 혈액바는 맛 없으니까.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_specialbuff_22_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ah... they must've enjoyed the hemobars. They play the role of angry Bloodfiends well.\n- They're actually angry.\n- Hm? Is that so...?\n- Well, hemobars are disgusting.
   PL: - Ach… Chyba posmakowały im batoniki z krwi. Miło widzieć, jak bije z nich zapał.\n- Oni są wściekli.\n- Słucham? Czy to prawda…?\n- No cóż, batoniki z krwi są niesmaczne.
705. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_specialdebuff_22_1]] 세상에, 저거 봤어? 무… 물을 끼얹은 것 같은데? …둘 다 어디 갔지? 저, 저도 데리고 도망가세요, 돌시네아님!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_specialdebuff_22_1].dlg
   limit: do 180 znaków
   EN: - By the— did you see that? I-I think they doused themselves with water! ... Where'd everyone go? L-Lady Dulcinea, don't leave meee!!!
   PL: - Rety, widzieliście? Chyba… chyba się oblali wodą? …Gdzie oni oboje poszli? P-pani Dulcyneo, proszę mnie zabrać ze sobą!
706. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_ally_specialbuff_22_1]] 짜잔! 여기 깜짝 선물을 준비했어요! 아아… 직접 만든 옷입니까. 제가 만든 멋장이 옷을 입고 어트랙션을 즐겨보세요!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_ally_specialbuff_22_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ta-da! Here's a surprise gift for all of you!\n- Aha... an outfit of your own design.\n- Wear my fashionista outfits to the rides and attractions!
   PL: - Ta-dam! Mamy dla was niespodziankę!\n- Ach… Strój własnej roboty?\n- Włóżcie moje szykowne ciuszki i bawcie się na atrakcjach!
707. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_ally_specialdebuff_22_1]] 아아… 곧 손님들께 가혹한 시련이 찾아오겠군요… 신부… 이건 시련이 아니라, 벌칙 이벤트! 물총을 맞거나 머리 위에서 공이 떨어지는 거야.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_ally_specialdebuff_22_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ah, a terrible ordeal shall visit our dear guests soon.\n- Hey, Priest... this isn't an 'ordeal'. It's penalty time! Avoid the squirt guns to the best of your abilities, or get hit by falling balls from the ceiling!
   PL: - Ach… Wkrótce gości czeka okrutna próba…\n- Proboszczu… to nie próba, tylko runda karna! Albo pistolety na wodę, albo piłki spadające na głowę.
708. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_destroy_22_1]] 팔의 스티커를 맞췄으니 보너스 스코어야. 어트랙션이 끝나면 꼭 출구에서 상품을 받아가셔야 합니다.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_destroy_22_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Bonus points for hitting the sticker on the arm.\n- Please, I ask you to remember to pick up your special reward by the exit.
   PL: - Trafienie w naklejkę na ramieniu, to punkty bonusowe.\n- Po zakończeniu atrakcji proszę koniecznie odebrać nagrodę przy wyjściu.
709. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_enemy_destroy_22_2]] 상품은 바로 헌티드 블러디 메리 무료 이용권입니다. 혈액팩 없이도 으스스한 공포 체험이 가능한 헌티드 블러디 메리! 꼭 가서 즐겨보세요!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_enemy_destroy_22_2].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The special reward is... a free entry to Haunted: Bloody Mary.\n- Now you can enjoy the spoooooky Haunted: Bloody Mary without having to pay with a blood pack! Please enjoy your time there!
   PL: - A nagrodą jest darmowy bilet do Haunted Bloody Mary.\n- Haunted Bloody Mary, gdzie można przeżyć dreszczyk grozy nawet bez woreczka krwi! Koniecznie wpadnijcie!
710. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_round_takebigdmg_22_1]] 피곤하면 어트랙션을 계속하지 않아도 돼. 나가는 길은 옆에 있는 친절한 혈귀에게 물어보세요!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_round_takebigdmg_22_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Feel free to go take a rest if you're feeling tired.\n- Please ask one of the kind Bloodfiends for a way out~
   PL: - Jak jesteście zmęczeni, nie musicie dalej grać.\n- O drogę do wyjścia pytajcie miłych Krwiopijców obok!
711. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_round_takebigdmg_22_2]] 나가는 길은 왼쪽에 뒤쪽! 돌아가는 길도 왼쪽에 뒤쪽! 그, 그건 입구 쪽 안내 멘트 아닙니까. 여기서는 오른쪽에 앞쪽입니다…
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_round_takebigdmg_22_2].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Leave through the back left! And return through the back left!\n- T-that's the narration for the entrance. From here, it's "leave through the front right"...
   PL: - Wyjście z tyłu po lewej! Powrót też z tyłu po lewej!\n- T-to przecież komunikat dla wejścia. Stąd jest z przodu po prawej…
712. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_round_givebigdmg_22_1]] 너, 너무 세게 맞은 것 아닙… 시원한 스윙! 어디서 스트레스가 저 멀리 날아가는 소리 안 들리나요?
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_round_givebigdmg_22_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - T-that may have been too forcefu—\n- What a swing! Can ya hear your stress and tension flying away?!
   PL: - Czy to nie był za mocny cio…\n- Ale zamach! Słyszycie, jak stres odlatuje gdzieś daleko?
713. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_round_givebigdmg_22_2]] …아까 방망이 맞고 의무실로 간 혈귀는 괜찮을까요, 돌시네아님? 머리에 멍이 좀 들었다더라. 그런데 너… 설마 저거 진짜 쇠 방망이야? …그럴 리가! 솜방망이에요!
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_round_givebigdmg_22_2].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lady Dulcinea, do you suppose that Bloodfiend who had to go to the infirmary earlier is doing okay?\n- Got a little bruise, but he's okay. ... Is that a metal bat?\n- ... Of course not, m'lady! It's a foam bat!
   PL: - Pani Dulcyneo, czy ten Krwiopijca, który dostał pałką i poszedł do punktu medycznego, ma się dobrze?\n- Podobno nabił sobie guza. Ale ty… to chyba nie jest prawdziwa żelazna pałka?\n- …Skądże! To pałka z waty!
714. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_multikillenemy_22_1]] 굉장한 활약이네요! 뭐야. 신부, 쟤들 왜 이렇게 픽픽 쓰러져? 여기 또 한 명의 멋있는 해결사가 나왔군요! …아무래도 무언가 사고 아닐지. …저렇게 볼품없이 쓰러질 거면, 잠이나 자라고 해.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_multikillenemy_22_1].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - What a performance! Psst, Priest. How come they're all going down in like two hits?\n- Another dashing Fixer! ... I think there might've been an accident on stage.\n- ... If they're going to fall so unceremoniously, they should go take a nap instead.
   PL: - Wspaniały popis!\n- Co jest. Proboszczu, czemu oni tak padają jak muchy?\n- Oto kolejny dzielny Fikser! …Chyba doszło do jakiegoś wypadku.\n- …Skoro mają tak żałośnie padać, niech lepiej idą spać.
715. [Kwestia komentatora (Bloodfiends of La Mancha) [announcer_equip_22_1]] 어린이 친구들이 기다리고 기다리던~ …내가 바로 이 구역의 해결사 타임. 지금부터 입장 시작하겠습니다. 모두 질서를 지켜 입장해 주시길.
   źródło: BattleAnnouncerDlg/Announcer_LaMancha_22.json :: dataList[id=announcer_equip_22_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I know the kiddos have been waiting for this moment~!\n- ... "Today, I'm This Area's Fixer" time.\n- The attraction is about to begin. Please enter in an orderly fashion.
   PL: - Dzieciaczki czekały i czekały, i wreszcie~\n- …“To ja jestem Fikserem tej okolicy”.\n- Zaczynamy wpuszczać. Proszę wchodzić po kolei, z zachowaniem porządku.

## Komentator bitwy [23]: Gnome Tri-ome! (노움 삼총사라움!)
- ID komentatora: `23` · pliki kwestii: BattleAnnouncerDlg/Announcer_Gnome_23.json

716. [Komentator [23] — nazwa] 노움 삼총사라움!
   źródło: Announcer.json :: dataList[id=23].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gnome\nTri-ome!
   PL: Gnomia Trójca-um!
717. [Kwestia komentatora (Gnome Tri-ome!) [announcer_cheer_23_1]] 움!!! 재료가 잔뜩 있움! 어디움? 어디있움!? 저쪽에 있움! 도구 챙겼으면 달리라움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_cheer_23_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome!!! A whole pile of material-omes!\n- Where-ome? Where-ome!?\n- Over there-ome! Get a move on-ome!
   PL: - Um!!! Kupa materiału-um!\n- Gdzie-um? Gdzie jest-um?!\n- Tam jest-um! Kto ma narzędzia, biegiem-um!
718. [Kwestia komentatora (Gnome Tri-ome!) [announcer_cheer_23_2]] 우움! 선물을 잔뜩 만들 수 있을 것 같움! 움움! 기쁘고 신나는 날이움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_cheer_23_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Omme! We can make loads of gifts from these-ome!\n- Ome, ome! What joy, what joy-ome!
   PL: - Uum! Narobimy kupę prezentów-um!\n- Um, um! Radosny i wesoły dzień-um!
719. [Kwestia komentatora (Gnome Tri-ome!) [announcer_specialcheer_23_1]] 다들 상태가 왜 이러움! 슬슬 쉴 시간이긴 한 것 같움…
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_specialcheer_23_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Why's everyone lookin' so down-ome?!\n- Well, we've been going for a while without a break-ome...
   PL: - Czemu wszyscy tak marnie wyglądają-um!\n- Chyba pora na przerwę-um…
720. [Kwestia komentatora (Gnome Tri-ome!) [announcer_specialcheer_23_2]] 허리 아프다고 농땡이 부리지 말라움! 쉬는 것도 끝나고 쉬는 게 맞움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_specialcheer_23_2].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Work through that back pain-ome! No dillying or dallying-ome!\n- Break comes after work-ome!
   PL: - Nie obijać się, że niby krzyż boli-um!\n- Odpoczynek jest po robocie-um!
721. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_break_23_1]] 여기 걸어다니는 노다지가 헤롱헤롱하고 있움! 움! 당장 손질하라움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_break_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Raw material there, lookin' woozy-ome!\n- Ome! Get trimmin', stat-ome!
   PL: - Tu chodząca żyła złota się słania-um!\n- Um! Natychmiast obrobić-um!
722. [Kwestia komentatora (Gnome Tri-ome!) [announcer_ally_break_23_1]] 왜 농땡이를 피우고 있는 것이움? 정신 차리시움! 도도루 실장이 보면 큰일나움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_ally_break_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Quit lollygaggin'-ome!\n- Get it together-ome! Don't let manager Dodoru see this-ome!
   PL: - Czemu się obijacie-um?\n- Weźcie się w garść-um! Jak brygadzista Dodoru zobaczy, będzie draka-um!
723. [Kwestia komentatora (Gnome Tri-ome!) [announcer_killenemy_23_1]] 이제 끌고 가도 될 거 같움! 빨리 빨리 옮기시움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_killenemy_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Let's drag'em away-ome!\n- Hustle, hustle-ome! Let's roll-ome!
   PL: - Chyba już można ciągnąć-um!\n- Szybko, szybko przenosić-um!
724. [Kwestia komentatora (Gnome Tri-ome!) [announcer_ally_dead_23_1]] 움!!! 이건 아군이었던 것 같지 않움? 움움! 시체만 남은 것 같움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_ally_dead_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - OME!!! Ain't this one a friend-ome?\n- Ome, ome! Just a dead body now-ome!
   PL: - Um!!! To chyba był ktoś od nas-um?\n- Um, um! Zostały same zwłoki-um!
725. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_adv_23_1]] 얼레? 왜 이 꼬라지가 된 것이움? 이럴 땐 농땡이 치다가 상황 보고 돌아오는 거움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_adv_23_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - G'olly! What's goin' on here-ome?\n- Let's all take a quick break and come back when it all blows over-ome!
   PL: - Ojej? Czemu to tak wygląda-um?\n- W takiej sytuacji trzeba się poobijać i wrócić, jak się uspokoi-um!
726. [Kwestia komentatora (Gnome Tri-ome!) [announcer_ally_advex_23_1]] 조금만 더 힘내라움! 맞움! 선물 받을 친구들을 떠올리시움! 고통은 금방이지만 기쁨은 오래갈 것이움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_ally_advex_23_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Just a little more-ome!\n- Oh yeah-ome! Just think about how happy our friends will be when they open the present-omes!\n- May joy outlast the pain-ome!
   PL: - Jeszcze trochę wysiłku-um!\n- Właśnie-um! Pomyślcie o przyjaciołach, co dostaną prezenty-um!\n- Ból szybko mija, a radość zostaje na długo-um!
727. [Kwestia komentatora (Gnome Tri-ome!) [announcer_danger_23_1]] 비상이움! 비상이움! 재료가 곧 상할 거라움! 선물도 못 만드움! 비상… 시끄러움! 그만 소리치고 빨리 도우라움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_danger_23_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - G'emergency! G'emergency!\n- Raw material's 'bout to go bad-ome! Can't make gifts with 'em-ome!\n- Shut up-ome! Quit yappin' and come give us a hand-ome!
   PL: - Alarm-um! Alarm-um!\n- Materiał zaraz się zepsuje-um! Prezentów nie zrobimy-um!\n- Ala… Cicho-um! Przestań wrzeszczeć i pomagaj-um!
728. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_specialskill_23_1]] 움? 어디서 이상한 소리 안 나움? 우움!? 저거 보시움! 뭔가 큰일 날 거 같지 않움?
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_specialskill_23_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome? Did anyone else hear that-ome?\n- Oome! Look g'over there-ome!\n- Something bad's a-comin'-ome!
   PL: - Um? Nie słychać jakiegoś dziwnego dźwięku-um?\n- Uum?! Patrzcie tam-um!\n- Chyba szykuje się coś złego-um?
729. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_specialgimmick_23_1]] 분위기가 이상하다움! 공장장이 화났을 때도 이런 분위기 아니었움? 그럼 도망쳐야 하는 거잖움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_specialgimmick_23_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Something's lookin' mighty funny-ome!\n- Reminds me of when the factory director gets pissed-ome...\n- Then we gotta skedaddle-ome!!!
   PL: - Jakaś dziwna atmosfera-um!\n- Tak samo było, jak dyrektor fabryki się wściekł-um…\n- To trzeba uciekać-um!!!
730. [Kwestia komentatora (Gnome Tri-ome!) [announcer_advatk_physical_23_1]] 연장 솜씨가 현란하지움! 선물 만들고 도구 연습만 하는 것이움?
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_advatk_physical_23_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ya got some g'knack for the g'knick-g'knackery-ome!\n- Do ya spend your off-hours just practicing arts and crafts or something-ome?
   PL: - Ale macie wprawę z narzędziami-um!\n- W wolnym czasie tylko robicie prezenty i ćwiczycie z narzędziami-um?
731. [Kwestia komentatora (Gnome Tri-ome!) [announcer_disadvatk_physical_23_1]] 아…! 도구 잘못 챙겨갔잖움! 우움! 다른 거 챙겨가시움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_disadvatk_physical_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - G'osh darnit-ome! Wrong tool-ome!\n- Ome! Try something else-ome!
   PL: - Ach…! Wzięliście złe narzędzie-um!\n- Uum! Weźcie inne-um!
732. [Kwestia komentatora (Gnome Tri-ome!) [announcer_advatk_attr_23_1]] 방금 움찔했움! 저기가 약점인 거 같움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_advatk_attr_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - It just twitched-ome!\n- Hit 'em right where it hurts-ome!
   PL: - Właśnie się wzdrygnął-um!\n- Tam chyba ma słaby punkt-um!
733. [Kwestia komentatora (Gnome Tri-ome!) [announcer_disadvatk_attr_23_1]] 선물 포장을 그렇게 하면 어떡하움! 이건 도도루 실장에게 말해둘 것이움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_disadvatk_attr_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This is some shoddy packaging work-ome!\n- We're telling manager Dodoru-ome!
   PL: - Kto tak pakuje prezenty-um!\n- Powiemy brygadziście Dodoru-um!
734. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_specialbuff_23_1]] 원래 저렇게 악을 쓰는 놈들로 만들어야 좋은 선물이 나움! 맞는 말이움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_specialbuff_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Rowdy raw materials make for good gifts-ome!\n- Darn tootin'-ome!
   PL: - Najlepsze prezenty wychodzą z takich, co się wściekle rzucają-um!\n- Święta prawda-um!
735. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_specialdebuff_23_1]] 움! 잠가루가 솔솔 잘 들었움! 선물로 만들기 편할 것이움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_specialdebuff_23_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome! Sleepy powder's doin' g'work-ome!\n- Easy breezy body squeezy right into a toy mold-ome!
   PL: - Um! Proszek nasenny ładnie zadziałał-um!\n- Łatwo będzie zrobić z nich prezent-um!
736. [Kwestia komentatora (Gnome Tri-ome!) [announcer_ally_specialbuff_23_1]] 다들 재료 손질이 빨라지지 않았움? 좋은 재료 덕에 신이 난 것 아니겠움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_ally_specialbuff_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Is it just me, or is everyone working faster-ome?\n- Working with good materials helps-ome!
   PL: - Wszyscy jakby szybciej obrabiali materiał-um?\n- Pewnie się cieszą, bo materiał dobry-um!
737. [Kwestia komentatora (Gnome Tri-ome!) [announcer_ally_specialdebuff_23_1]] 움? 다들 상태가 왜 이러움? 그러게 말이움. 방독면 안 쓰고 잠가루 뿌렸움?
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_ally_specialdebuff_23_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome? What the heck happened-ome?\n- Beats me-ome. Forgot your gas masks when sprinkling 'em with them sleepy powder-omes?
   PL: - Um? Co się wszystkim stało-um?\n- No właśnie-um. Sypaliście proszek nasenny bez masek gazowych-um?
738. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_destroy_23_1]] 손질 끝낸 것 같움! 그럼 다음 손질로 바로 가시움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_destroy_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Trimming work donez-ome!\n- Let's keep goin'-ome!
   PL: - Obróbka chyba skończona-um!\n- To od razu do następnej-um!
739. [Kwestia komentatora (Gnome Tri-ome!) [announcer_enemy_destroy_23_2]] 움움! 손질이 잘됐움! 기가 막히게 갈무리했지 뭐움?
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_enemy_destroy_23_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome, ome! G'ood work-ome!\n- Now that's some fine work-ome!
   PL: - Um, um! Ładnie obrobione-um!\n- Wypatroszone jak się patrzy, co-um?
740. [Kwestia komentatora (Gnome Tri-ome!) [announcer_round_takebigdmg_23_1]] 움? 움? 움?
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_round_takebigdmg_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome?\n- Ome?\n- Ome?
   PL: - Um?\n- Um?\n- Um?
741. [Kwestia komentatora (Gnome Tri-ome!) [announcer_round_takebigdmg_23_2]] 도대체 뭐하는 것이움! 똑바로 하시움! 이러다가 재료한테 잡아먹히겠숨!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_round_takebigdmg_23_2].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - What the heck are ya doin'-ome! Get it together-ome!\n- Don't let the raw materials eat you-ome!
   PL: - Co wy wyprawiacie-um! Weźcie się do roboty-um!\n- Jeszcze was materiał zje-um!
742. [Kwestia komentatora (Gnome Tri-ome!) [announcer_round_givebigdmg_23_1]] 움!? 우움!? 우우우우움!!!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_round_givebigdmg_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome!\n- Oooome?!\n- Oooooooome!!!
   PL: - Um?!\n- Uum?!\n- Uuuuum!!!
743. [Kwestia komentatora (Gnome Tri-ome!) [announcer_round_givebigdmg_23_2]] 와움! 벌써 재료를 저기까지 손질해둔 것이움? 오늘 공장 일찍 문 닫을 수 있을 것 같지움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_round_givebigdmg_23_2].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - G'wow! Ahead of schedule on ingredient trimming-ome!\n- Maybe we can punch outta work early today-ome!
   PL: - Łał-um! Już tyle materiału obrobione-um?\n- Dziś fabrykę chyba zamkniemy wcześniej-um!
744. [Kwestia komentatora (Gnome Tri-ome!) [announcer_multikillenemy_23_1]] 한 놈, 두 놈, 세 놈, 우우움!! 세상에 완전 대박이잖움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_multikillenemy_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - One kill-ome, two kill-omes, three kill-omes, oooome!\n- Holy shit-ome!
   PL: - Jeden, dwa, trzy, uuuum!!\n- O kurczę, ale czad-um!
745. [Kwestia komentatora (Gnome Tri-ome!) [announcer_equip_23_1]] 움! 우움! 우우움!
   źródło: BattleAnnouncerDlg/Announcer_Gnome_23.json :: dataList[id=announcer_equip_23_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ome!\n- Oome!\n- Oooome!
   PL: - Um!\n- Uum!\n- Uuuum!

## Komentator bitwy [24]: Netzach (네짜흐)
- ID komentatora: `24` · pliki kwestii: BattleAnnouncerDlg/Announcer_Netzach_24.json

746. [Komentator [24] — nazwa] 네짜흐
   źródło: Announcer.json :: dataList[id=24].name
   limit: do 40 znaków
   EN: Netzach
   PL: Netzach
747. [Kwestia komentatora (Netzach) [announcer_cheer_24_1]] 으음… 딱히 할 말은 없네요. 할 수 있다. 힘을 냈으면 한다. 뭐. 제게 그런 말을 바라시진 않을 거잖아요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_cheer_24_1].dlg
   limit: do 220 znaków
   EN: Umm... I don't exactly know what to say here. "We got this", "Keep up the good work" and whatever aren't the kind of encouragements you're looking for from me anyway.
   PL: Hm… W sumie nie mam nic do powiedzenia. Dacie radę. Głowa do góry. No. Przecież nie po to mnie pan tu chciał.
748. [Kwestia komentatora (Netzach) [announcer_cheer_24_2]] 이 자리에 서 있게 해달라고 바란 적은 없었어요. 단 한 번도.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_cheer_24_2].dlg
   limit: do 120 znaków
   EN: I never wanted to be in this position. Not even once.
   PL: Nigdy nie prosiłem, żeby mnie tu postawiono. Ani razu.
749. [Kwestia komentatora (Netzach) [announcer_specialcheer_24_1]] 관리자님도 이제 아시겠죠. 이 공간에서 안전이라는 것이 얼마나 부질없는지.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_specialcheer_24_1].dlg
   limit: do 120 znaków
   EN: You must know by now how meaningless the concept of 'safety' is at a place like this.
   PL: Teraz już pan chyba wie, Kierowniku. Jak bardzo puste jest w tym miejscu słowo “bezpieczeństwo”.
750. [Kwestia komentatora (Netzach) [announcer_specialcheer_24_2]] 당장 대피시키지 않으면 직원들이 죽을 수도 있어요. 여기서 죽어봤자, 아무도 기억해주지 않을텐데… 계속 싸울 생각이에요?
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_specialcheer_24_2].dlg
   limit: do 190 znaków
   EN: It's evacuation or death for them. No one's gonna remember even if they were to go down swinging, anyway... You sure you wanna keep fighting?
   PL: Jeśli zaraz ich pan nie ewakuuje, pracownicy mogą zginąć. Choć nawet jak tu zginą, nikt ich nie zapamięta… Dalej chce pan walczyć?
751. [Kwestia komentatora (Netzach) [announcer_enemy_break_24_1]] 적을 제압할 기회네요. 어차피 또 탈출하겠지만.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_break_24_1].dlg
   limit: do 120 znaków
   EN: Looks like an opportunity to suppress the enemy. Only for them to escape again later.
   PL: Okazja, żeby stłumić wroga. I tak znowu ucieknie.
752. [Kwestia komentatora (Netzach) [announcer_ally_break_24_1]] 무사히 연명하던 목숨도 오늘로 끝나겠군요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_ally_break_24_1].dlg
   limit: do 120 znaków
   EN: Thus snaps another tenuous hold to life.
   PL: Na dziś koniec z tym ledwo ciągniętym życiem.
753. [Kwestia komentatora (Netzach) [announcer_killenemy_24_1]] 그 누구도 이곳에선 안전할 수 없어요. 저 개체도 마찬가지겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_killenemy_24_1].dlg
   limit: do 120 znaków
   EN: No one's safe in here. That entity is no exception.
   PL: Nikt tu nie jest bezpieczny. Ten obiekt też nie.
754. [Kwestia komentatora (Netzach) [announcer_ally_dead_24_1]] 모두들, 죄책감은 버려. 어차피 구하지 못할 동료였어.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_ally_dead_24_1].dlg
   limit: do 120 znaków
   EN: Don't let yourselves feel guilty over this. You could never have saved them anyway.
   PL: Wszyscy, zostawcie wyrzuty sumienia. I tak nie dało się go uratować.
755. [Kwestia komentatora (Netzach) [announcer_enemy_adv_24_1]] 관두죠. 희망 없는 전투를 연장시켜봤자 그 끝에 뭐가 남겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_adv_24_1].dlg
   limit: do 120 znaków
   EN: Give up. What's the point of prolonging a hopeless fight?
   PL: Dajmy spokój. Co zostanie na końcu, jak będziemy przeciągać beznadziejną walkę?
756. [Kwestia komentatora (Netzach) [announcer_ally_advex_24_1]] 많은 사람들이 죽어가는 것을 막기 위해서는, 애초에 투입하는 직원이 적으면 되는 게 아닐까요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_ally_advex_24_1].dlg
   limit: do 140 znaków
   EN: To lower the casualty numbers... Maybe you could just not send as many of them in there to begin with.
   PL: Żeby nie ginęło tylu ludzi… może wystarczy od początku wysyłać mniej pracowników?
757. [Kwestia komentatora (Netzach) [announcer_danger_24_1]] 끝이 얼마 남지 않았네요, 관리자님. 이곳은 언제나 끔찍하니까, 마지막만큼은 황홀했으면 좋겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_danger_24_1].dlg
   limit: do 130 znaków
   EN: The end is so, so near. Here's hoping it's a wonderful end, manager. It's always so awful in here.
   PL: Zostało niewiele do końca, Kierowniku. Tu zawsze jest okropnie, więc chociaż koniec mógłby być piękny.
758. [Kwestia komentatora (Netzach) [announcer_enemy_specialskill_24_1]] 곧 위험한 공격이 오겠지만… 내버려두세요. 당신이 제일 잘하는 일이잖아요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_specialskill_24_1].dlg
   limit: do 120 znaków
   EN: Dangerous attack incoming... whatever. Just let it happen. It's what you do best, isn't it?
   PL: Zaraz nadejdzie groźny atak… ale niech pan to zostawi. Przecież w tym jest pan najlepszy.
759. [Kwestia komentatora (Netzach) [announcer_enemy_specialgimmick_24_1]] 적 개체가 무언가 준비하고 있어요. 무엇인지는 모르겠지만, 이대로 모든 게 사라져도 좋겠네요. 눈을 감았다 뜨면 아무것도 남지 않게…
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_specialgimmick_24_1].dlg
   limit: do 230 znaków
   EN: A hostile entity's doing something, I guess... I dunno. I think it'll be nice for that enemy to wipe everything out so there won't be anything left when I open my eyes again.
   PL: Wrogi obiekt coś szykuje. Nie wiem co, ale niech już wszystko zniknie. Żeby po otwarciu oczu nic nie zostało…
760. [Kwestia komentatora (Netzach) [announcer_advatk_physical_24_1]] …네. 잘 들어갔네요. 크게 의미 있는 성과는 아니지만요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_advatk_physical_24_1].dlg
   limit: do 120 znaków
   EN: ... Yeah, nice hit. Not that it means anything.
   PL: …No. Weszło. Choć wielkiego znaczenia to nie ma.
761. [Kwestia komentatora (Netzach) [announcer_disadvatk_physical_24_1]] 끔찍한 공격이네요… 할 말이라도 있으시다면 들어드릴게요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_disadvatk_physical_24_1].dlg
   limit: do 140 znaków
   EN: That was just... straight-up awful, huh... If you've got something to say, I'll lend you an ear, I guess.
   PL: Okropny cios… Jeśli ma pan coś do powiedzenia, wysłucham.
762. [Kwestia komentatora (Netzach) [announcer_advatk_attr_24_1]] 그대로만 해주신다면, 오늘은 제압이 빠르겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_advatk_attr_24_1].dlg
   limit: do 120 znaków
   EN: Keep doing that, and we just might wrap up today's suppression early.
   PL: Jeśli tak pan zostanie, dzisiejsze tłumienie pójdzie szybko.
763. [Kwestia komentatora (Netzach) [announcer_disadvatk_attr_24_1]] 왜 그런 명령을… 아니, 됐어요. 마음대로 하세요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_disadvatk_attr_24_1].dlg
   limit: do 120 znaków
   EN: Why on earth did you— Actually, nevermind. Do whatever you wanna do.
   PL: Czemu taki rozkaz… Nie, nieważne. Niech pan robi, jak chce.
764. [Kwestia komentatora (Netzach) [announcer_enemy_specialbuff_24_1]] 적 개체에게 이상 현상이 보이네요. 귀찮더라도 무시하면 안 될 거예요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_specialbuff_24_1].dlg
   limit: do 160 znaków
   EN: Something's going on with that hostile entity over there. It's a bother, but you might want to do something about that.
   PL: Z wrogim obiektem dzieje się coś dziwnego. Nawet jeśli to męczące, lepiej tego nie ignorować.
765. [Kwestia komentatora (Netzach) [announcer_enemy_specialdebuff_24_1]] 적 개체의 상태가 좋지 않네요. 사소하지만 상황은 좋아지겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_specialdebuff_24_1].dlg
   limit: do 160 znaków
   EN: The hostile entity's doing pretty bad over there. It's not that big of a deal, but I guess things'll get slightly better.
   PL: Wrogi obiekt jest w kiepskim stanie. Drobiazg, ale sytuacja się poprawi.
766. [Kwestia komentatora (Netzach) [announcer_ally_specialbuff_24_1]] 상황이 유리해졌네요. 이렇게 할 수 있으면서 지금까지 그러지 않았던 건, 주어진 일이 아니었기 때문인가요?
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_ally_specialbuff_24_1].dlg
   limit: do 190 znaków
   EN: We've got an advantage for once. So you could've done this all along, and just... didn't? What, was it because it wasn't your job to be good at it?
   PL: Mamy przewagę. Skoro dało się tak od początku, a pan tego nie robił, to dlatego, że nikt panu tego nie zlecił?
767. [Kwestia komentatora (Netzach) [announcer_ally_specialdebuff_24_1]] 직원들의 상태가 이상하네요. 약간 맛이 가버린 것 같은데, 확인 좀 해주실래요?
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_ally_specialdebuff_24_1].dlg
   limit: do 130 znaków
   EN: Something's up with the employees. They all look a bit... off today. Mind checking on them for me?
   PL: Coś jest nie tak z pracownikami. Chyba trochę im odbiło. Sprawdzi pan?
768. [Kwestia komentatora (Netzach) [announcer_enemy_destroy_24_1]] 음. 땅이 심하게 흔들리는데. 개체의 부위도 잘 안 보이고…
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_destroy_24_1].dlg
   limit: do 130 znaków
   EN: Man, why's the ground shaking like this? I can't even get a good look at the entity's parts...
   PL: Hm. Ziemia strasznie się trzęsie. Części obiektu też słabo widać…
769. [Kwestia komentatora (Netzach) [announcer_enemy_destroy_24_2]] 아. 관리자님이 그 뭐냐. 아무튼 뭘 부쉈다면서요. 대단하네요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_enemy_destroy_24_2].dlg
   limit: do 120 znaków
   EN: Oh. Heard ya smashed something to smithereens or something, manager. Way to go.
   PL: Ach. Podobno pan, no… W każdym razie coś pan rozwalił. Gratuluję.
770. [Kwestia komentatora (Netzach) [announcer_round_takebigdmg_24_1]] 항상 보는 장면이지만… 볼 때마다 무기력해지는군요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_round_takebigdmg_24_1].dlg
   limit: do 140 znaków
   EN: It's a familiar sight... Doesn't mean that I'll ever get used to this overwhelming feeling of powerlessness.
   PL: Widzę to na co dzień… a i tak za każdym razem czuję się bezsilny.
771. [Kwestia komentatora (Netzach) [announcer_round_takebigdmg_24_2]] 역시 이곳은 결코 안전해질 수 없나봐요. 살아남은 직원은 잘 돌봐주세요. 어차피 금방 다시 나빠지겠지만…
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_round_takebigdmg_24_2].dlg
   limit: do 190 znaków
   EN: I guess this place could never really be safe. Take care of the surviving employees. It's all going to come crashing down again later anyway.
   PL: Jednak to miejsce nigdy nie będzie bezpieczne. Proszę zadbać o tych, co przeżyli. Choć i tak zaraz znowu będzie gorzej…
772. [Kwestia komentatora (Netzach) [announcer_round_givebigdmg_24_1]] 으음… 죄송해요. 잠시 어지러워서 못봤어요. 뭐, 또 대단한 일이라도 하신 거겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_round_givebigdmg_24_1].dlg
   limit: do 180 znaków
   EN: Nngh... my bad, I got all woozy and missed what happened. Well, I'll hazard a guess and say that you probably did something great again.
   PL: Hm… Przepraszam. Zakręciło mi się w głowie i nie widziałem. Pewnie znowu zrobił pan coś wielkiego.
773. [Kwestia komentatora (Netzach) [announcer_round_givebigdmg_24_2]] 사실은 그렇게 대단한 일도 아니예요. 아. 혹시 칭찬을 바랐다면 앤젤라 님이나 말쿠트를 부르는 편이 나았을 거예요. 제가 아니라요.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_round_givebigdmg_24_2].dlg
   limit: do 250 znaków
   EN: I'll be honest, that right there wasn't anything all that "great". Oh, were you looking to be showered with compliments? Why don't you call Miss Angela or Malkuth for that and leave me alone?
   PL: Prawdę mówiąc, to nic wielkiego. Ach. Jeśli liczył pan na pochwały, lepiej było zawołać panią Angelę albo Malkuth. Nie mnie.
774. [Kwestia komentatora (Netzach) [announcer_multikillenemy_24_1]] 직원이 좋은 성과를 냈네요. 맥주 자판기라도 하나 설치해주는 게 어떤가요?
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_multikillenemy_24_1].dlg
   limit: do 140 znaków
   EN: Oh hey, an employee's showing some promise. Install them a beer vending machine or something, why don't you?
   PL: Pracownik się wykazał. Może postawi mu pan automat z piwem?
775. [Kwestia komentatora (Netzach) [announcer_equip_24_1]] 음… 제 이름은 알죠? …네짜흐예요. 안전하지 않은 안전팀의 세피라죠.
   źródło: BattleAnnouncerDlg/Announcer_Netzach_24.json :: dataList[id=announcer_equip_24_1].dlg
   limit: do 130 znaków
   EN: Uh, you already know my name, right? ... It's Netzach. Sephirah of the very unsafe Safety team.
   PL: Hm… Zna pan moje imię? …Netzach. Sephirah Zespołu Bezpieczeństwa, który wcale nie jest bezpieczny.

## Komentator bitwy [25]: Full-Stop Office (마침표 사무소)
- ID komentatora: `25` · pliki kwestii: BattleAnnouncerDlg/Announcer_FullStop_25.json

776. [Komentator [25] — nazwa] 마침표 사무소
   źródło: Announcer.json :: dataList[id=25].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full-Stop\nOffice
   PL: Biuro Kropka
777. [Kwestia komentatora (Full-Stop Office) [announcer_cheer_25_1]] 음, 나라면 인원들을 좀 더 후방에 배치하겠어. …아니, 뭔 전략 분석을 하고 있어? 응원하라고 쓰여있는데?
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_cheer_25_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hm. I'd pull them back somewhat if I were you.\n- Hey, it says here that we only have to cheer them on, not give them tactical advice.
   PL: - Hm, ludzi trzeba by ustawić trochę bardziej z tyłu.\n- Ej, co ty, analizę taktyczną robisz? Tu jest napisane, że mamy kibicować.
778. [Kwestia komentatora (Full-Stop Office) [announcer_cheer_25_2]] 임무 시작. 패턴을 파악하는 게 중요해. 집중 잃지 말라고. 그리고 일단 시작하면… 끝나기 전까지 갈기는 거지.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_cheer_25_2].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Mission start.\n- Read the patterns and stay focused, okay?\n- And once it starts, never stop pulling the trigger until it's over.
   PL: - Początek misji.\n- Najważniejsze to rozpoznać schemat. Nie trać skupienia.\n- A jak już zaczniesz… walisz, dopóki się nie skończy.
779. [Kwestia komentatora (Full-Stop Office) [announcer_specialcheer_25_1]] 우선 퇴각 후에 재정비를… 후방엔 적이 없어. 빠질 거면 빠르게 하는 게 좋겠네. 아냐, 가능해. 여기서 의외의 공격이 나와주면…
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_specialcheer_25_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Retreating and regrouping might be in order.\n- No enemies in the rear. If you're gonna retreat, now's the time.\n- I think they still have this. As long as they have something up their sleeves...
   PL: - Najpierw odwrót, potem przegrupowanie…\n- Z tyłu wrogów nie ma. Jak się wycofywać, to szybko.\n- Nie, dadzą radę. Jeśli teraz zaskoczą ich jakimś atakiem…
780. [Kwestia komentatora (Full-Stop Office) [announcer_specialcheer_25_2]] 음… 힘이 빠졌군. 저러다 뒤지는 거지, 뭐. 의뢰 위약 수수료도 덤터기 쓰고 말이야.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_specialcheer_25_2].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hm... Looking a bit exhausted.\n- And so it goes.\n- Not to mention the breach of contract charges.
   PL: - Hm… Opadli z sił.\n- No i tak się zdycha.\n- I jeszcze płaci karę za zerwanie zlecenia.
781. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_break_25_1]] 틈이 벌어졌네, 지금 쏘면… 한 발이면 충분해. …우리 의뢰가 아니잖아.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_break_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - You've got an opening. A clear shot...\n- It only takes one shot.\n- ... Guys, this isn't our contract.
   PL: - Zrobiła się luka. Jak teraz strzelić…\n- Wystarczy jeden strzał.\n- …To nie nasze zlecenie.
782. [Kwestia komentatora (Full-Stop Office) [announcer_ally_break_25_1]] 저러다 다 죽겠어. 지금보다 좁게 구성하면 좀 더 버틸 수 있을 테지.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_ally_break_25_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They're all gonna die at this rate.\n- A tighter formation might help withstand the next few waves.
   PL: - Tak to wszyscy zginą.\n- W ciaśniejszym szyku wytrzymaliby trochę dłużej.
783. [Kwestia komentatora (Full-Stop Office) [announcer_killenemy_25_1]] 타겟 제거 확인. 긍정적인 신호다. 마음은 놓지 말고.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_killenemy_25_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Target elimination confirmed.\n- Now that's a positive sign. Don't lose focus now, though.
   PL: - Eliminacja celu potwierdzona.\n- Dobry znak. Ale nie rozluźniaj się.
784. [Kwestia komentatora (Full-Stop Office) [announcer_ally_dead_25_1]] 전력이 줄었군… 뭐, 준비 안 된 새끼부터 가는 거지. 도시에선.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_ally_dead_25_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - You're losing your ranks...\n- Well, that's the City for you. Stay on your toes, or you'll be the first in line to the slaughterhouse.
   PL: - Ubywa im ludzi…\n- No cóż, w Mieście pierwszy idzie do piachu ten, kto nie jest gotowy.
785. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_adv_25_1]] 아직도 철수를 안 했다고? 빨리 무기부터 버리고… 아니, 무기는 아껴야지! 함부로 버리는 거 아냐.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_adv_25_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They're still fighting? They should just drop their weapons and—\n- What the hell are you talking about?!\n- You don't just throw away your weapons.
   PL: - Jeszcze się nie wycofali? Niech najpierw rzucą broń i…\n- Co ty gadasz?!\n- Broń trzeba szanować. Nie wyrzuca się jej byle jak.
786. [Kwestia komentatora (Full-Stop Office) [announcer_ally_advex_25_1]] 역전이라는 단어는 좋아하는 편이지. 역전 같은 소리, 다 뒤질 뻔하다가 겨우 살아 나갔는데 항상. 마지막에 이겼으면 된 거야.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_ally_advex_25_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I like a good turnabout.\n- Turnabout my ass, we always barely escape from the missions with our lives.\n- We've always won in the end. That's what matters.
   PL: - Lubię słowo “zwrot akcji”.\n- Zwrot akcji, akurat. Zawsze ledwo uchodzimy z życiem.\n- Liczy się, że na końcu wygrywamy.
787. [Kwestia komentatora (Full-Stop Office) [announcer_danger_25_1]] 그때 생각 안 나? 탄창에 딱 한 발 남았었고… 남은 머릿수는 셋일 때였나. 타마키가 한 번에 끝냈던. 지금도 비슷하게 끝낼 수 있을 것 같네.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_danger_25_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Remember that one time? When we had just one bullet left between us.\n- And three remaining enemies. Tamaki finished them with a single shot, though.\n- Maybe they'll pull off something similar.
   PL: - Pamiętasz tamten raz? W magazynku jeden nabój…\n- …a wrogów trzech, nie? Tamaki skończył to jednym strzałem.\n- Teraz chyba też da się to tak skończyć.
788. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_specialskill_25_1]] 분위기가 수상한데… 저자가 뭐라도 일으킬 것 같은 모양새를 취하고 있군.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_specialskill_25_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Something's going on over there...\n- That one. It's getting ready for something, that's for sure.
   PL: - Coś tu śmierdzi…\n- Ten tam. Wygląda, jakby coś szykował.
789. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_specialgimmick_25_1]] 무슨 공방에서 만든 거지? 저런 듣도 보도 못한 공격을… 아니, 특이점 중의 하나일지도 몰라.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_specialgimmick_25_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Which Workshop is that from? I've never seen anything like—\n- It might not be from a Workshop at all. What if it's a Singularity-based weapon?
   PL: - Z jakiego Warsztatu to wyszło? Pierwszy raz widzę taki atak…\n- Nie, to może być coś z Osobliwości.
790. [Kwestia komentatora (Full-Stop Office) [announcer_advatk_physical_25_1]] 효력사. 좋아. 응, 계속하면 되겠네.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_advatk_physical_25_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fire for effect. Very good.\n- Yep. Keep up the pace.
   PL: - Ogień skuteczny. Dobrze.\n- No, tak trzymać.
791. [Kwestia komentatora (Full-Stop Office) [announcer_disadvatk_physical_25_1]] 총알값만 낭비하겠네… 어차피 뚫지도 못하는데, 몇 발이나 쏟아부으려는 거야?
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_disadvatk_physical_25_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - What a waste of ammunition...\n- Just how many are they throwing away by shooting at something they can't even penetrate?
   PL: - Tylko marnują naboje…\n- Skoro i tak nie przebiją, to ile jeszcze chcą w to wpakować?
792. [Kwestia komentatora (Full-Stop Office) [announcer_advatk_attr_25_1]] 오, 적합한 판단이었어. 덮어놓고 공격하는 것보단 적을 잘 관찰하는 게 중요하지.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_advatk_attr_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ooh, that was a good call. \n- It's important to observe your enemies closely rather than firing blindly.
   PL: - O, trafna decyzja.\n- Lepiej dobrze obserwować wroga, niż walić na oślep.
793. [Kwestia komentatora (Full-Stop Office) [announcer_disadvatk_attr_25_1]] 사격도 적재적소에 알맞은 탄을 써야 하는 법이지. 뭐… 사격에만 해당하는 얘기는 아닐 거야. 아마.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_disadvatk_attr_25_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gotta use the right bullet for the right target.\n- Well... I'm sure that's a piece of advice that applies to more than just the bullets. Probably.
   PL: - Do każdego celu trzeba dobrać właściwą amunicję.\n- No… Pewnie to nie dotyczy tylko strzelania. Chyba.
794. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_specialbuff_25_1]] 분위기가 좋네… 뭐 좋은 거라도 먹었나. 응, 지금 공격하는 건 좋은 타이밍은 아냐.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_specialbuff_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They look pretty fired up... Maybe they took something.\n- Yeah, no. This is not a good time for an attack.
   PL: - Ale mają animusz… Najedli się czegoś dobrego czy co.\n- No, teraz to nie jest dobry moment na atak.
795. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_specialdebuff_25_1]] 여기, 확대해 봐. 음… 상태가 안 좋군. 지금 공격에 들어가는 게 유효하겠어.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_specialdebuff_25_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Zoom in over here.\n- Hm... They're not doing so good. Time to press the attack.
   PL: - Tu, przybliż.\n- Hm… Kiepsko z nimi. Teraz atak ma sens.
796. [Kwestia komentatora (Full-Stop Office) [announcer_ally_specialbuff_25_1]] 분위기 좋은데. 지금이라면 한 단계 높은 의뢰도 성공시킬 수 있겠군.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_ally_specialbuff_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Looking good.\n- At this rate, they might even be able to challenge contracts of a higher difficulty.
   PL: - Dobra atmosfera.\n- W takiej formie daliby radę i zleceniu o stopień trudniejszemu.
797. [Kwestia komentatora (Full-Stop Office) [announcer_ally_specialdebuff_25_1]] 미치겠네… 지금 우르르 들어가서 공격해야 할 때 아냐? 사기가 떨어졌나. 잠깐 숨을 돌리게 하는 게 좋을지도.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_ally_specialdebuff_25_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I'm going nuts over here... What are they waiting for?\n- Low morale, maybe. Might be a good idea to briefly regroup for now.
   PL: - Szlag mnie trafi… Przecież teraz trzeba wpaść całą gromadą i atakować!\n- Morale im siadło? Może lepiej dać im chwilę złapać oddech.
798. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_destroy_25_1]] 타겟 일부가 터져버렸어. 잘 됐어. 이제 신경 쓰이던 공격은 해소되겠군.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_destroy_25_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Target parts are blown off.\n- Good. That's one hole plugged.
   PL: - Część celu rozerwana.\n- Dobrze. Ten upierdliwy atak mamy z głowy.
799. [Kwestia komentatora (Full-Stop Office) [announcer_enemy_destroy_25_2]] 됐네! 지금 쏴버려! 이럴 때일수록 천천히… 천천히는 개뿔. 그냥 부서진 데다가 다 박으면 안 돼?
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_enemy_destroy_25_2].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Yes! Open fire!\n- Right. Let's not get too excited and take it slow—\n- Take it slow my ass! Can't they just focus fire at the broken part?
   PL: - Jest! Teraz strzelaj!\n- Właśnie w takiej chwili spokojnie…\n- Spokojnie, akurat! Nie można po prostu wpakować wszystkiego w to rozwalone miejsce?
800. [Kwestia komentatora (Full-Stop Office) [announcer_round_takebigdmg_25_1]] 이건 어떻게 해볼 수 있는 상대가 아닌 것 같군. 힘의 차이가 너무 심한데… 조졌네.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_round_takebigdmg_25_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I don't know what else they can do against those enemies.\n- Yeah, I don't see a way to close that gap. Looks like they're shit outta luck.
   PL: - Z takim przeciwnikiem nic się chyba nie da zrobić.\n- Za duża różnica sił… Są w dupie.
801. [Kwestia komentatora (Full-Stop Office) [announcer_round_takebigdmg_25_2]] 문득 궁금한 건데, 내가 만약에 저렇게 강한 걸 맞고 너덜너덜해지면 어쩔 거야? 두고 가야지, 별수 없다. …예상한 대로긴 한데.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_round_takebigdmg_25_2].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Just outta curiosity. What'll you do if I get blasted to near-death by an attack like that?\n- Leave you behind. Not much I can do.\n- ... Okay, I did expect that answer. But still.
   PL: - Tak z ciekawości: co zrobisz, jak dostanę czymś takim i będę w strzępach?\n- Zostawię cię. Nie ma rady.\n- …No, można się było spodziewać.
802. [Kwestia komentatora (Full-Stop Office) [announcer_round_givebigdmg_25_1]] 저런 사람을 영입해야 하는 건데… 사무실 직원을 더 늘릴 재정 여유는 없군.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_round_givebigdmg_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - We really gotta get someone like that on board...\n- We're not at financial liberty to hire more people.
   PL: - Takiego kogoś trzeba by zwerbować…\n- Nie stać nas na więcej ludzi w biurze.
803. [Kwestia komentatora (Full-Stop Office) [announcer_round_givebigdmg_25_2]] 아까는 대단했어. 한 사람이 낼 수 있는 일격으로써는 감탄할 수준이었지.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_round_givebigdmg_25_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That was impressive.\n- A lot of damage coming from one person. That was something else.
   PL: - Robi wrażenie.\n- Jak na cios jednej osoby, to było coś.
804. [Kwestia komentatora (Full-Stop Office) [announcer_multikillenemy_25_1]] 이런 건 구경하기도 어려운데~ 대단한걸? 나중에 분석해 볼만한 가치가 있겠어. 응, 기억해 둘게.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_multikillenemy_25_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wow, now that's a rare sight~ Damn!\n- This'll be worth looking into later.\n- Mhm. I'll remember this.
   PL: - Takie coś rzadko się widuje~ Nieźle!\n- Warto to potem przeanalizować.\n- No, zapamiętam.
805. [Kwestia komentatora (Full-Stop Office) [announcer_special_25_1]] 교단 놈들이 곧 몰려들 거야… 정신머리 똑바로 차리고, 무기부터 확인해!
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_special_25_1].dlg
   limit: do 130 znaków
   EN: The Church guys'll be swarming you soon... Stay sharp and check if your weapons are in good shape!
   PL: Ci z Kościoła zaraz się tu zlecą… Głowa na karku, najpierw sprawdźcie broń!
806. [Kwestia komentatora (Full-Stop Office) [announcer_special_25_2]] 끝도 없이 몰려드네… 대가리엔 이상한 톱니바퀴나 박고… 총알 안 떨어지게 잘 관리하라고.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_special_25_2].dlg
   limit: do 160 znaków
   EN: There's no end to them, these weirdos with gears crammed into their heads... Keep your eyes on your ammo count, okay?
   PL: Walą bez końca… Do łbów powbijali sobie jakieś zębatki… Pilnujcie, żeby nie zabrakło nabojów.
807. [Kwestia komentatora (Full-Stop Office) [announcer_special_25_3]] 저 녀석이 마지막인 것 같은데… 심상치 않은 분위기야. 조심해가면서 싸워.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_special_25_3].dlg
   limit: do 120 znaków
   EN: That's the last one... But something tells me they're dangerous. Don't get complacent.
   PL: To chyba ostatni… Ale coś tu nie gra. Walczcie ostrożnie.
808. [Kwestia komentatora (Full-Stop Office) [announcer_equip_25_1]] 이번 의뢰는 간단해, 그냥 녹화된 영상을 보면서 멘트만 치는 것 같군. 뭐, 좋네~ 총알값도 아끼고. 그래, 가끔은 온건한 일도 해야지.
   źródło: BattleAnnouncerDlg/Announcer_FullStop_25.json :: dataList[id=announcer_equip_25_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - It's a simple contract this time. We just sit here, watch a video, and make some commentary.\n- Nice~ Looks like we'll get to save on some bullet expenses.\n- I appreciate opportunities to do some nonviolent work.
   PL: - Tym razem proste zlecenie, oglądamy nagranie i rzucamy komentarze.\n- No, fajnie~ Zaoszczędzimy na nabojach.\n- Tak, czasem trzeba wziąć też coś spokojnego.

## Komentator bitwy [26]: Aeng-du (앵두)
- ID komentatora: `26` · pliki kwestii: BattleAnnouncerDlg/Announcer_Aengdu_26.json

809. [Komentator [26] — nazwa] 앵두
   źródło: Announcer.json :: dataList[id=26].name
   limit: do 40 znaków
   EN: Aeng-du
   PL: Aeng-du
810. [Kwestia komentatora (Aeng-du) [announcer_cheer_26_1]] 흠… 귀하들의 전투에 낭보가 있기를 기원하네.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_cheer_26_1].dlg
   limit: do 120 znaków
   EN: I wish fair tidings to your battle.
   PL: Hm… Oby waszmościom w tej walce sprzyjały dobre wieści.
811. [Kwestia komentatora (Aeng-du) [announcer_cheer_26_2]] 뒤로 무를 수단은 이제 남지 않았네. 그저 발검하여 앞으로 맞설 뿐. 무뢰배들에 차가운 검격을!
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_cheer_26_2].dlg
   limit: do 220 znaków
   EN: Retreat is an option no longer. The only path forward shall be paved by your draw of the sword. Let the scoundrel foes feel your cold steel cleave them down to their bones!
   PL: Nie ma już dokąd się cofnąć. Pozostaje dobyć miecza i stawić czoła. Niechaj łotrzy poczują zimną stal!
812. [Kwestia komentatora (Aeng-du) [announcer_specialcheer_26_1]] 잠시 무르는 게 어떤가. 우두께선 이런 상황에서 반드시 친우들의 상처를 가다듬고 나아갔으니.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_specialcheer_26_1].dlg
   limit: do 170 znaków
   EN: Perhaps a brief retreat may help. The Mentor would always take a moment to tend to our fellows' wounds before forging onward.
   PL: Może cofnąć się na chwilę? Przywódca w takich chwilach zawsze najpierw opatrywał rany druhów, nim ruszył dalej.
813. [Kwestia komentatora (Aeng-du) [announcer_specialcheer_26_2]] 수세에 몰리는 것은 살수의 일상일 뿐. 귀하들이 좀 더 마음을 가다듬는다면 올라서지 못할 벽도 아니지.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_specialcheer_26_2].dlg
   limit: do 280 znaków
   EN: To be disadvantaged in battle is simply expected in the life of a Salsu; thus, this situation is far from insurmountable. Calm your hearts and read your enemies, and you will find this struggle long past yourself.
   PL: Spychanie do obrony to dla zabójcy chleb powszedni. Jeśli waszmościowie nieco ukoją umysły, nie jest to mur nie do przebycia.
814. [Kwestia komentatora (Aeng-du) [announcer_enemy_break_26_1]] 낙화분분. 본래 꽃이라는 것은 떨어져 흩날릴 때 가장 아름다운 법.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_break_26_1].dlg
   limit: do 150 znaków
   EN: Falling flowers bestrew the air. It is said that a flower is most beautiful in the moment of its scattered descent.
   PL: Kwiaty opadają i wirują. Kwiat najpiękniejszy jest wszak wtedy, gdy spada i się rozsypuje.
815. [Kwestia komentatora (Aeng-du) [announcer_ally_break_26_1]] 잠들기에는 아직 밤이 오지 않았건만…
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_ally_break_26_1].dlg
   limit: do 120 znaków
   EN: It is not yet time for slumber, for the night is still afar...
   PL: A przecież noc jeszcze nie nadeszła, by zasypiać…
816. [Kwestia komentatora (Aeng-du) [announcer_killenemy_26_1]] 무뢰배들도 하나씩 흩어져 가고 있네. 이대로 전부 조각낼 수도 있겠지. 귀하들의 검법이 우수했군.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_killenemy_26_1].dlg
   limit: do 150 znaków
   EN: You are routing the scoundrels. They will all be sliced into sections at this rate. A fine display of swordsmanship.
   PL: Łotrzy pierzchają jeden po drugim. Tak można ich wszystkich pokroić. Waszmościów szermierka była przednia.
817. [Kwestia komentatora (Aeng-du) [announcer_ally_dead_26_1]] 친우를 잃는 것에 일희일비하는 것은 살수답지 않지만… 사람의 마음을 온전히 버리지 못해 쓰라림은 다소… 있군.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_ally_dead_26_1].dlg
   limit: do 200 znaków
   EN: It is not like a Salsu to fret so much upon the loss of a fellow, yet... therein lies the heart of a human still within me. It is somewhat... painful.
   PL: Rozpaczać i cieszyć się z każdej straty druha zabójcy nie przystoi… lecz że nie wyzbyłam się do końca ludzkiego serca, nieco… piecze.
818. [Kwestia komentatora (Aeng-du) [announcer_enemy_adv_26_1]] 귀하들의 면면을 둘러보고 몸을 보함이 어떨지… 혹은 후일을 기약하고 도망함이…
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_adv_26_1].dlg
   limit: do 210 znaków
   EN: Perhaps one might reassess their circumstances and choose to protect themselves... or, perhaps, one could also flee with the promise to return at a later time...
   PL: Może waszmościowie rozejrzą się po swych szeregach i zadbają o własną skórę… albo umkną, przyrzekając powrót innym razem…
819. [Kwestia komentatora (Aeng-du) [announcer_ally_advex_26_1]] 친우들이 흘린 피의 무게는 결코 가볍지 않지. 남은 살수들이 그 무게를 알고 있으니, 이 역경 또한 응당 이겨내지 않겠는가?
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_ally_advex_26_1].dlg
   limit: do 210 znaków
   EN: The burden of blood spilled by one's fellows cannot be understated. The remaining Salsu are aware of that weight; thus shall this adversity be duly overcome.
   PL: Ciężar krwi przelanej przez druhów nigdy nie jest lekki. Pozostali zabójcy znają ten ciężar, więc i tę niedolę bez wątpienia przezwyciężą, nieprawdaż?
820. [Kwestia komentatora (Aeng-du) [announcer_danger_26_1]] 경각에 달하였네. 이 한 합이 귀하들의 처우를 결정할지도 모르지. 신중히, 그러나 대담히. 우두께서 줄곧 그리 가르치셨지.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_danger_26_1].dlg
   limit: do 190 znaków
   EN: Thus arrives the moment of exigency; a single clash may as well be the decider of your fate. Be cautious yet bold; the Mentor has taught us so.
   PL: Chwila rozstrzygnięcia. Ta jedna wymiana ciosów może przesądzić o waszym losie. Rozważnie, lecz śmiało. Tego zawsze uczył Przywódca.
821. [Kwestia komentatora (Aeng-du) [announcer_enemy_specialskill_26_1]] …절명에 달하는 형세를 취했군. 상응하는 대응책이 있어야 할 것이네. 그렇지 않으면… 하아.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_specialskill_26_1].dlg
   limit: do 130 znaków
   EN: ... They take the form of imminent execution. Prepare an appropriate countermeasure, or... haah.
   PL: …Przyjęli postawę zabójczą. Trzeba będzie odpowiedniej odpowiedzi. Inaczej… haa.
822. [Kwestia komentatora (Aeng-du) [announcer_enemy_specialgimmick_26_1]] 기묘한 수를 두는군… 간혹 계의 안에서 바둑을 두면 이런 신묘함을 보곤 했는데…
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_specialgimmick_26_1].dlg
   limit: do 150 znaków
   EN: What a bizarre strategy they employ... I have observed such eccentricity among the Lineage in games of baduk.
   PL: Dziwny ruch… W Rodzie, przy partii go, widywałam czasem podobne cudactwa…
823. [Kwestia komentatora (Aeng-du) [announcer_advatk_physical_26_1]] 절묘한 한 합이었군.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_advatk_physical_26_1].dlg
   limit: do 120 znaków
   EN: An exquisite angle of strike.
   PL: Wyborna wymiana ciosów.
824. [Kwestia komentatora (Aeng-du) [announcer_disadvatk_physical_26_1]] 그건, 무슨… 손이 미끄러진 것인가?
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_disadvatk_physical_26_1].dlg
   limit: do 120 znaków
   EN: Wha— Tha... You must have slipped there, I presume?
   PL: Cóż to, czyżby… ręka się omsknęła?
825. [Kwestia komentatora (Aeng-du) [announcer_advatk_attr_26_1]] 과연, 저자에게는 그런 형세가 적절했겠군. 좋은 수였다고 보네.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_advatk_attr_26_1].dlg
   limit: do 120 znaków
   EN: Of course... That was a most fitting form of attack against that foe. Well done.
   PL: Ano, przeciw temu tam taka postawa była właściwa. Dobry ruch, sądzę.
826. [Kwestia komentatora (Aeng-du) [announcer_disadvatk_attr_26_1]] 뭐, 합을 맞댈 때 항상 정해진 답이 있는 것은 아니니까… 크흠, 그래도 좀 더 옳은 형세가 있지 않았나…
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_disadvatk_attr_26_1].dlg
   limit: do 200 znaków
   EN: Well, some say that there is never a singular answer in discourse of strategy. ... Ahm. Still, I am of the belief that there exists a scale of correctness.
   PL: Ano, w starciu nie zawsze jest jedna słuszna odpowiedź… Ehem, choć postawa mogła być nieco trafniejsza…
827. [Kwestia komentatora (Aeng-du) [announcer_enemy_specialbuff_26_1]] 무뢰배들이 자못 유쾌해 보이는군… 청주라도 걸친 건가.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_specialbuff_26_1].dlg
   limit: do 130 znaków
   EN: The scoundrels appear rather upbeat. ... Perhaps they shared a bottle of cheongju wine together?
   PL: Łotrzy wyglądają na dziwnie rozochoconych… Czyżby wychylili czystego ryżowego wina.
828. [Kwestia komentatora (Aeng-du) [announcer_enemy_specialdebuff_26_1]] 귀하들의 위력에 겁이라도 먹은 게지. 마음이 꺾인 모양이야.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_specialdebuff_26_1].dlg
   limit: do 120 znaków
   EN: Fear must have taken ahold of them; you have broken their wills.
   PL: Wystraszyli się waszmościów potęgi. Złamano im ducha.
829. [Kwestia komentatora (Aeng-du) [announcer_ally_specialbuff_26_1]] 기세가 좋군. 밝은 달 아래에 맑은 바람이라도 쐬는 표정이야. 귀하들.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_ally_specialbuff_26_1].dlg
   limit: do 170 znaków
   EN: I see that the morale among your forces is rallying. Like enjoying a crisp breeze under a bright moon among one's compatriots.
   PL: Animusz dopisuje. Wyglądacie, jakby owiewał was rześki wiatr pod jasnym księżycem, waszmościowie.
830. [Kwestia komentatora (Aeng-du) [announcer_ally_specialdebuff_26_1]] 피로한 것인가? 으음… 면면이 탁하군…
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_ally_specialdebuff_26_1].dlg
   limit: do 120 znaków
   EN: Is it fatigue that ails you? Mm... your countenance appears quite sallow.
   PL: Zmęczenie? Hm… Mętne macie oblicza…
831. [Kwestia komentatora (Aeng-du) [announcer_enemy_destroy_26_1]] 깔끔히 잘라냈군. 처음부터 서로 다른 조각이었던 것처럼 말이지.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_destroy_26_1].dlg
   limit: do 120 znaków
   EN: A clean cut. I can hardly tell that they were a single part to begin with.
   PL: Czyste cięcie. Jakby od początku były to osobne kawałki.
832. [Kwestia komentatora (Aeng-du) [announcer_enemy_destroy_26_2]] 거슬렸던 부위를 도륙 냈으니, 전투를 이어가기 제법 수월하겠어.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_enemy_destroy_26_2].dlg
   limit: do 120 znaków
   EN: You have hewn off a troublesome part; the battle henceforth shall be quite easier to handle.
   PL: Uciążliwa część posiekana, dalsza walka pójdzie znacznie łatwiej.
833. [Kwestia komentatora (Aeng-du) [announcer_round_takebigdmg_26_1]] 예상하지 못한 피해였네…! 우선 검을 물리는 것이!
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_round_takebigdmg_26_1].dlg
   limit: do 120 znaków
   EN: An unforeseen harm...! Retreat your blade with haste!
   PL: Niespodziewana rana…! Najpierw cofnąć miecz!
834. [Kwestia komentatora (Aeng-du) [announcer_round_takebigdmg_26_2]] 보통은… 자리를 피하겠지만, 귀하들은 그럴 여유가 없어 뵈이는군. 흠… 친우들을 지켜가며 싸워나가야 하지 않겠는가.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_round_takebigdmg_26_2].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Normally, this is where retreating may be a wise option, yet it appears that you are not availed of such luxury.\nHm... Protect your fellows and battle on.
   PL: Zwykle… należałoby się wycofać, lecz waszmościowie nie mają chyba takiego luksusu.\nHm… Trzeba walczyć dalej, osłaniając druhów.
835. [Kwestia komentatora (Aeng-du) [announcer_round_givebigdmg_26_1]] 달빛조차 잘려 나갈 올곧은 한 합… 훌륭하군. 한 수 배웠네.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_round_givebigdmg_26_1].dlg
   limit: do 150 znaków
   EN: A cut so true that it could bisect even the light of the moon... excellent. I have learned aught from you today.
   PL: Cięcie tak proste, że przecięłoby i światło księżyca… Wspaniałe. Nauczyłam się czegoś.
836. [Kwestia komentatora (Aeng-du) [announcer_round_givebigdmg_26_2]] 조금 전의 귀하들의 전투는 뭇 살수들의 본보기가 될 정도였네. 과히 좋군.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_round_givebigdmg_26_2].dlg
   limit: do 120 znaków
   EN: Many Salsu could make a lesson out of this battle. You have done well.
   PL: Ta walka sprzed chwili mogłaby posłużyć za wzór wielu zabójcom. Bardzo dobrze.
837. [Kwestia komentatora (Aeng-du) [announcer_multikillenemy_26_1]] 지킬 것을 지키고, 죽일 것을 죽였다. 그 말에 참으로 부합하는 모습이었네. 어찌 들릴지 모르겠으나… 과히 검귀 같았어.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_multikillenemy_26_1].dlg
   limit: do 230 znaków
   EN: Protected what needed protecting, killed what needed killing. That is what you have done. I worry that this comment may sound odd, but... that was very much like a blade fiend.
   PL: Bronić tego, czego trzeba bronić, i zabijać to, co trzeba zabić. Tak właśnie było. Nie wiem, jak to zabrzmi… ale było w tym coś z demona miecza.
838. [Kwestia komentatora (Aeng-du) [announcer_equip_26_1]] 이건… 특이한 임무로군. 목소리를 녹취하여 무엇에… 으음, 뭐. 일을 고를 형편은 아니기에.\n…이름은 앵두, 검을 다루는 계의 살수일세.
   źródło: BattleAnnouncerDlg/Announcer_Aengdu_26.json :: dataList[id=announcer_equip_26_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What a... peculiar mission this is. What purpose is there in recording my— Mm. I suppose I am not at liberty to choose, given the circumstances.\nCall me Aeng-du. I am a Salsu from the Lineage that deals in Blades.
   PL: To… osobliwe zadanie. Nagrywać głos, ale po cóż… Hm, cóż. Nie mogę wybrzydzać.\n…Na imię mi Aeng-du, jestem zabójczynią z Rodu Ostrza.

## Komentator bitwy [27]: Jun (쥰)
- ID komentatora: `27` · pliki kwestii: BattleAnnouncerDlg/Announcer_Jun_27.json

839. [Komentator [27] — nazwa] 쥰
   źródło: Announcer.json :: dataList[id=27].name
   limit: do 40 znaków
   EN: Jun
   PL: Jun
840. [Kwestia komentatora (Jun) [announcer_cheer_27_1]] 너는 저기로 가고, 넌 앞에 서고… 아, 내가 건드릴 필요가 없나…? 그래, 뭐… 덜 다치고 오라고.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_cheer_27_1].dlg
   limit: do 190 znaków
   EN: You, take point there. You, take the vanguard. And... oh, I suppose I don't need to order 'em around. Yeah, well... stay safe out there, boys.
   PL: Ty tam, ty na przód… A, nie muszę się wtrącać…? No, to… wracajcie w miarę cali.
841. [Kwestia komentatora (Jun) [announcer_cheer_27_2]] 싸움 앞에서 힘내라 같은 건 쓸모 없다고. 어차피 내가 다칠 생각으로 나서지 않으면 도리어 뒈져버리니까. 정신만 똑바로 차려.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_cheer_27_2].dlg
   limit: do 210 znaków
   EN: Cheering someone in a fight don't count for shit. You won't survive a fight if you're not goin' in ready to lose some blood yourself. Just remember to stay sharp.
   PL: W walce “głowa do góry” na nic się nie zda. Jak nie idziesz z myślą, że oberwiesz, to prędzej zdechniesz. Po prostu trzymaj łeb na karku.
842. [Kwestia komentatora (Jun) [announcer_specialcheer_27_1]] …애들 꼴이 말이 아니네… 하, 그래도 죽기 살기지. 뭐 어쩔 수 있겠나.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_specialcheer_27_1].dlg
   limit: do 120 znaków
   EN: The boys aren't lookin' so good... Hah, it's all or nothing. No two ways about it.
   PL: …Chłopaki wyglądają fatalnie… Ha, ale to na śmierć i życie. Co poradzić.
843. [Kwestia komentatora (Jun) [announcer_specialcheer_27_2]] 개판이구만… 이봐, 기회가 더 있으면 애들을 물렸다가 다시 오는 게 현명할 거라고.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_specialcheer_27_2].dlg
   limit: do 120 znaków
   EN: What a shitshow... Hey, if I were you, I'd pull 'em back to live and fight another day.
   PL: Burdel… Słuchaj, jak jest jeszcze szansa, mądrzej będzie wycofać chłopaków i wrócić potem.
844. [Kwestia komentatora (Jun) [announcer_enemy_break_27_1]] 빈틈 투성이네. 금방 잡아 족치고 지나갈 수 있겠는걸?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_break_27_1].dlg
   limit: do 120 znaków
   EN: So many holes in their defenses. Whack 'em quick and move on.
   PL: Pełno luk. Szybko ich spierzemy i pójdziemy dalej, co?
845. [Kwestia komentatora (Jun) [announcer_ally_break_27_1]] 긴장 풀린 채로 싸우니까 그 꼴이 나잖냐. 애들 시켜서 저 녀석 좀 지켜줘.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_ally_break_27_1].dlg
   limit: do 130 znaków
   EN: That's what happens when you let down your guard. Might wanna tell the boys to cover that one.
   PL: Tak to jest, jak się walczy rozlazłym. Powiedz chłopakom, żeby osłonili tamtego.
846. [Kwestia komentatora (Jun) [announcer_killenemy_27_1]] 하나둘 줄어드는구만. 흐름이 좋아. 나는… 흐암. 한숨 자도 되겠는걸?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_killenemy_27_1].dlg
   limit: do 130 znaków
   EN: Takin' em out one by one, eh? Very nice. Well, then I'll... <i>yawn</i>. Maybe I'll go take a little nap.
   PL: Ubywa ich po jednym. Dobrze idzie. To ja… ziew. Mogę się chyba zdrzemnąć, nie?
847. [Kwestia komentatora (Jun) [announcer_ally_dead_27_1]] 흠… 뭐, 하나하나 슬퍼할 순 없잖아. 이따가 송별주라도 올려주라고.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_ally_dead_27_1].dlg
   limit: do 130 znaków
   EN: Hm... Can't fret over every death. Don't forget to raise a drink to their names later, though.
   PL: Hm… No, nie będziesz płakał po każdym. Potem wypijcie za niego na pożegnanie.
848. [Kwestia komentatora (Jun) [announcer_enemy_adv_27_1]] 끝장에 가깝네… 그래도 조직원이라면, 끝까지 부딪혀봐야지.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_adv_27_1].dlg
   limit: do 150 znaków
   EN: Shit's lookin' pretty hopeless, huh... But hey, if you're in a Syndicate, you don't get to choose when to quit.
   PL: Prawie po herbacie… Ale jak jesteś z Syndykatu, to bijesz się do końca.
849. [Kwestia komentatora (Jun) [announcer_ally_advex_27_1]] 항쟁의 끝은 대부분 이렇지… 저쪽이나 우리나 애들도 많이 잃고. 그래도, 끝에 가서는 우리만 남았었다.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_ally_advex_27_1].dlg
   limit: do 180 znaków
   EN: That's how strifes usually go... They always end with heavy losses on both sides. But we were always the one left standing in the end.
   PL: Wojny gangów zwykle tak się kończą… I tamci, i my tracimy masę chłopaków. Ale na końcu zawsze zostawaliśmy tylko my.
850. [Kwestia komentatora (Jun) [announcer_danger_27_1]] 신중히 해. 위에서 내려온 명령대로라면, 이제 이게 마지막 기회거든.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_danger_27_1].dlg
   limit: do 150 znaków
   EN: Stay on your toes. This might be your last chance, at least according to the order we received from the higher-ups.
   PL: Ostrożnie. Jak wierzyć rozkazom z góry, to teraz ostatnia szansa.
851. [Kwestia komentatora (Jun) [announcer_enemy_specialskill_27_1]] 저건… 뭐냐? 소름이 싹 돋는 게, 평범한 건 아닌데…?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_specialskill_27_1].dlg
   limit: do 120 znaków
   EN: What the... what the hell is that? It ain't something you see every day, that's for sure...!
   PL: Co to… jest? Aż ciarki przechodzą, to nie jest byle co…?
852. [Kwestia komentatora (Jun) [announcer_enemy_specialgimmick_27_1]] 대가리 굴리는 소리가 여기까지 들리네… 머리 쓸 생각하지 말고 저런 건 감으로 막아, 감으로.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_specialgimmick_27_1].dlg
   limit: do 190 znaków
   EN: I can hear you wrackin' your brain all the way from here... Don't try to think through this problem, got that? Feel your way through it instead.
   PL: Słyszę stąd, jak ci się trybiki w głowie kręcą… Nie kombinuj, takie coś blokuje się na czuja, na czuja.
853. [Kwestia komentatora (Jun) [announcer_advatk_physical_27_1]] 물렁물렁한 곤약 같은 놈일세. 갖다 대기만 해도 썰려 나가는 걸 보니.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_advatk_physical_27_1].dlg
   limit: do 120 znaków
   EN: You're cuttin' through 'em like soft konnyaku. All it takes is a little slice.
   PL: Miękki jak galareta. Wystarczy przyłożyć, a już się kroi.
854. [Kwestia komentatora (Jun) [announcer_disadvatk_physical_27_1]] 너는 왜… 하… 나무 기둥을 검으로 벨 생각을 하는 거냐… 맞는 연장을 쓰란 말이야.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_disadvatk_physical_27_1].dlg
   limit: do 180 znaków
   EN: The hell are you… haah… doing...? You don't use a sword to chop down a tree trunk, do ya? Use the right tools for the job, ya knuckleheads.
   PL: Czemu ty… ech… chcesz ciąć drewniany słup mieczem… Używaj właściwych narzędzi, mówię.
855. [Kwestia komentatora (Jun) [announcer_advatk_attr_27_1]] 기술에서 좀 앞서는데? 쟤는 어디 출신이냐. 나도 좀 마음에 드는데…
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_advatk_attr_27_1].dlg
   limit: do 120 znaków
   EN: Where'd that one come from? Nice skills. I like it...
   PL: Technicznie lepszy, co? Skąd ten się wziął? Też mi się podoba…
856. [Kwestia komentatora (Jun) [announcer_disadvatk_attr_27_1]] 이거 진짜 짜증 나네… 애들 교육을 어떻게 한 거야?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_disadvatk_attr_27_1].dlg
   limit: do 120 znaków
   EN: This is really getting on my nerves... Don't tell me you half-assed their training?
   PL: Ale to wkurza… Jak wy uczyliście tych chłopaków?
857. [Kwestia komentatora (Jun) [announcer_enemy_specialbuff_27_1]] 저놈들… 흐름이 바뀌었어. 저쪽 조장이 한마디 했나 본데.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_specialbuff_27_1].dlg
   limit: do 120 znaków
   EN: They look... motivated. Their boss must've lit fire under their asses.
   PL: Ci tam… zmienili tempo. Ich szef chyba coś im powiedział.
858. [Kwestia komentatora (Jun) [announcer_enemy_specialdebuff_27_1]] 죄다 벌레 씹은 표정이네. 사기가 저렇게 떨어져 있으니, 싸울 맛도 안 나겠어…
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_specialdebuff_27_1].dlg
   limit: do 120 znaków
   EN: They look like shit. Where's the fun in beating up a bunch of sad sacks like 'em?
   PL: Same skwaszone gęby. Jak im tak siadło morale, to nawet bić się nie chce…
859. [Kwestia komentatora (Jun) [announcer_ally_specialbuff_27_1]] 그래, 끝나면 맛있는 술이 기다릴 테니까~ 하, 표정 좋아진 것 봐라. 아, 내가 사는 건 아니다?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_ally_specialbuff_27_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ohh, yeah. Once we get through this shit, it's gonna be a drinkin' night! Ha, look at your faces, you're all practically beaming.\n... Oh, I ain't buying, though.
   PL: No, po robocie czeka dobra wódka~ Ha, zobacz, jak im się gęby rozpromieniły.\nA, ja nie stawiam, jakby co?
860. [Kwestia komentatora (Jun) [announcer_ally_specialdebuff_27_1]] 흠… 짜증 나게 하는구만, 이것들…! 기합 안 넣어?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_ally_specialdebuff_27_1].dlg
   limit: do 120 znaków
   EN: Hmm... You're all getting on my nerves...! C'mon, get your shits together!
   PL: Hm… Ale mnie wkurzacie…! Ruszcie się, do cholery!
861. [Kwestia komentatora (Jun) [announcer_enemy_destroy_27_1]] 하! 잘려 나간 꼬라지를 보라지. 이제 뭘로 공격할래?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_destroy_27_1].dlg
   limit: do 120 znaków
   EN: Hah! Nice chop. What are ya gonna hit us with now, asshole?
   PL: Ha! Patrz, jak go odrąbali. Czym teraz zaatakujesz?
862. [Kwestia komentatora (Jun) [announcer_enemy_destroy_27_2]] 애들이 그래도 똑똑하네. 우다다 달려드는 것보단 저렇게 팔다리부터 썰어야지.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_enemy_destroy_27_2].dlg
   limit: do 210 znaków
   EN: Your boys know what they're doing. They know this enemy ain't one to be beaten by rushing in blindly; cutting its arms and legs off will make things much easier.
   PL: Chłopaki jednak są bystrzy. Zamiast pchać się całą kupą, najpierw trzeba odciąć ręce i nogi.
863. [Kwestia komentatora (Jun) [announcer_round_takebigdmg_27_1]] 큭… 이런 걸 어떻게 예상하라는 거야. 일단 물러!
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_round_takebigdmg_27_1].dlg
   limit: do 120 znaków
   EN: Dammit... How was I supposed to read that? Fall back!
   PL: Kuźwa… Jak niby to przewidzieć. Na razie się cofnąć!
864. [Kwestia komentatora (Jun) [announcer_round_takebigdmg_27_2]] 저기에 힘 좀 쓴다는 놈이 붙어있는 것 같으니까… 일단 숨 좀 돌리고 있어. 하아… 머리 좀 써야겠네.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_round_takebigdmg_27_2].dlg
   limit: do 190 znaków
   EN: Looks like they've got some heavy hitters of their own... Alright, focus on recovery for now. Haah... We're gonna have to think this through...
   PL: Tam chyba siedzi ktoś, kto umie przywalić… Na razie złapcie oddech. Haa… Trzeba będzie pomyśleć.
865. [Kwestia komentatora (Jun) [announcer_round_givebigdmg_27_1]] 엉? 뭐냐? 햐… 너는 좀 자질이 있는데? 나중에 따로 술 좀 할래?
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_round_givebigdmg_27_1].dlg
   limit: do 120 znaków
   EN: Oh? Hey, not bad. Whew... you've got some potential. Wanna go grab a drink with me later?
   PL: Hę? Co to było? Hoho… Ty masz zadatki. Pójdziesz potem ze mną na wódkę?
866. [Kwestia komentatora (Jun) [announcer_round_givebigdmg_27_2]] 아까 그놈… 아, 그래. 저 녀석 손이 날래더라고. 괜찮은 녀석이야.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_round_givebigdmg_27_2].dlg
   limit: do 120 znaków
   EN: Ah, nice one... Yeah, that one knows what they're doin'. Not bad, not bad at all.
   PL: Ten wcześniej… a, no. Szybkie ręce ma. Porządny gość.
867. [Kwestia komentatora (Jun) [announcer_multikillenemy_27_1]] 귀신같구만… 저런 건… 흥, 동부에 있는 조장님 생각이 다 나는구만.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_multikillenemy_27_1].dlg
   limit: do 120 znaków
   EN: Goddamn... That... hmph, that reminds me of our Patriarch who's gone East.
   PL: Jak demon… Takie coś… hm, aż mi się przypomina nasz dowódca, ten, co jest na wschodzie.
868. [Kwestia komentatora (Jun) [announcer_equip_27_1]] 흐아암… 이런 건 아래 애들 시키라니까… 쯧, 뒷골목의 규칙을 좀 알려주고 오지.
   źródło: BattleAnnouncerDlg/Announcer_Jun_27.json :: dataList[id=announcer_equip_27_1].dlg
   limit: do 270 znaków
   EN: Yaaawn... Didya really have to come to me for this shit when I've got plenty of subordinates lyin' around doing nothing? ... Tsk, fine. I'll go and teach 'em a thing or two about the rules of the Backstreets.
   PL: Ziew… Mówiłem, żeby takie rzeczy zlecać młodym… Cz. Dobra, pójdę ich nauczyć zasad Zaułków.

## Komentator bitwy [28]: Vergilius (베르길리우스)
- ID komentatora: `28` · pliki kwestii: BattleAnnouncerDlg/Announcer_Vergilius_28.json

869. [Komentator [28] — nazwa] 베르길리우스
   źródło: Announcer.json :: dataList[id=28].name
   limit: do 40 znaków
   EN: Vergilius
   PL: Vergilius
870. [Kwestia komentatora (Vergilius) [announcer_cheer_28_1]] 이 기회에 평소 지휘 실력을 확인해 보죠, 단테. 하던 대로 해보십시오.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_cheer_28_1].dlg
   limit: do 150 znaków
   EN: This seems like an opportunity to see your command capabilities with my own eyes, Dante. Proceed as you will.
   PL: Przy okazji sprawdzimy, jak pan zwykle dowodzi, Dante. Proszę robić to co zawsze.
871. [Kwestia komentatora (Vergilius) [announcer_cheer_28_2]] 위에서 당신을 관리자로 정한 데에는 합당한 이유가 있겠지… 기대하고 있겠습니다, 단테.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_cheer_28_2].dlg
   limit: do 170 znaków
   EN: The higher-ups must have a reason for choosing you as the manager... I look forward to witnessing your exploits, Manager Dante.
   PL: Skoro góra uczyniła pana Kierownikiem, musi mieć ku temu słuszny powód… Czekam z zainteresowaniem, Dante.
872. [Kwestia komentatora (Vergilius) [announcer_specialcheer_28_1]] 아무래도… 상황이 많이 불리해 보이는군. 시계를 돌리지 않고 타개할 수 있을지.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_specialcheer_28_1].dlg
   limit: do 140 znaków
   EN: The situation... does not appear to be in their favor. Can they win this without turning the Clock, I worry.
   PL: Sytuacja wygląda na mocno niekorzystną. Ciekawe, czy da się to wyprostować bez cofania czasu.
873. [Kwestia komentatora (Vergilius) [announcer_specialcheer_28_2]] 흠, 걸레짝이 되어버렸나… 나머지들만으로 해결해 볼 수 있겠습니까?
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_specialcheer_28_2].dlg
   limit: do 130 znaków
   EN: Hm, reduced to tatters... Are you certain you can handle this with only the remaining Sinners?
   PL: Hm, zostały z nich strzępy… Da pan radę z samymi pozostałymi?
874. [Kwestia komentatora (Vergilius) [announcer_enemy_break_28_1]] 호오. 간당간당 목숨줄만 붙어있군… 곧 끝장낼 수 있을 것 같은데, 수감자들로 효율적인 마무리를 명령하시겠지요, 단테.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_break_28_1].dlg
   limit: do 180 znaków
   EN: Oh. They're barely alive... you should have no trouble finishing them off now. Proceed, Manager Dante. Let the Sinners do what they do best.
   PL: Oho. Ledwo trzymają się życia… Wkrótce można ich dobić. Wyda pan zapewne rozkaz, by Grzesznicy skończyli to sprawnie, Dante.
875. [Kwestia komentatora (Vergilius) [announcer_ally_break_28_1]] 밖에서 맞고 있는 꼴을 보니 그다지 유쾌하진 않군… 관리자, 수감자를 무방비하게 만들지 마십시오.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_ally_break_28_1].dlg
   limit: do 140 znaków
   EN: I take no pleasure in seeing them put in harm's way… Focus, manager. Don’t leave the Sinners out to dry.
   PL: Patrzeć z boku, jak obrywają, to żadna przyjemność… Kierowniku, proszę nie zostawiać Grzeszników bez osłony.
876. [Kwestia komentatora (Vergilius) [announcer_killenemy_28_1]] 골치 아픈 것들이 고기 조각이 되었군요, 단테. 나쁘지 않은 성과입니다.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_killenemy_28_1].dlg
   limit: do 120 znaków
   EN: Not bad, Dante. You've reduced your troubles to a pile of red meat.
   PL: Uciążliwe paskudztwa zamieniły się w kawałki mięsa, Dante. Niezły wynik.
877. [Kwestia komentatora (Vergilius) [announcer_ally_dead_28_1]] 수감자를 고기 조각으로 만들어봐야 당신만 괴로울 텐데… 시계를 돌리는 일에 너무 익숙해진 것 아닙니까?
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_ally_dead_28_1].dlg
   limit: do 160 znaków
   EN: Letting the Sinners die will only make you suffer... Don't tell me you've gotten too used to turning that clock of yours.
   PL: Zamienianie Grzeszników w kawałki mięsa zaszkodzi tylko panu… Czy aby nie przywykł pan za bardzo do cofania czasu?
878. [Kwestia komentatora (Vergilius) [announcer_enemy_adv_28_1]] 가망이 없군… 알고 계시겠지만, 제 도움은 없을 겁니다. 이건 녹음된 목소리일 뿐일 테니까요. 일단 후퇴하고 머리를 굴리든… 스스로 생각하십쇼.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_adv_28_1].dlg
   limit: do 280 znaków
   EN: This won't do... As you know, I will not be there to provide any assistance. What you are listening to is simply a voice recording, after all. Retreat now and formulate a better strategy... or not. The choice is yours.
   PL: Beznadzieja… Jak pan wie, mojej pomocy nie będzie. To tylko nagrany głos. Albo się pan wycofa i pomyśli… albo nie. Niech pan sam zdecyduje.
879. [Kwestia komentatora (Vergilius) [announcer_ally_advex_28_1]] 흠… 뭐, 길이 보이지 않을 정도는 아니군. 절망적이라고 생각되겠지만, 분명 방법은 있을 겁니다. 관리자 단테.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_ally_advex_28_1].dlg
   limit: do 200 znaków
   EN: Hm... there's still a chance. The situation may seem hopeless, but there is a way out of this, Manager Dante. You need only find the right road to take.
   PL: Hm… Cóż, nie jest tak, że drogi nie widać. Może się wydawać, że to rozpacz, ale wyjście na pewno istnieje. Kierowniku Dante.
880. [Kwestia komentatora (Vergilius) [announcer_danger_28_1]] 시간이 무한하진 않죠, 단테. 이제 끝장을 내야 할 겁니다. 무한한 것도 대가가 없는 것도 그 어디에도 없을 테니… 하.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_danger_28_1].dlg
   limit: do 160 znaków
   EN: Time is a limited resource, Dante. Finish this. Remember these two truths—nothing is infinite, nothing is free... hah.
   PL: Czas nie jest nieskończony, Dante. Trzeba to zakończyć. Nic nie jest nieskończone i nic nie jest za darmo… Ha.
881. [Kwestia komentatora (Vergilius) [announcer_enemy_specialskill_28_1]] 시선을 떼지 말아야 할 겁니다. 가장 먼저 처리해야 할 것이 가장 흉포한 송곳니를 드러내고 있으니까.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_specialskill_28_1].dlg
   limit: do 130 znaków
   EN: You mustn't avert your eyes. Stare straight into the beast's fanged maw, and face it head on.
   PL: Proszę nie odwracać wzroku. To, czym trzeba zająć się najpierw, właśnie szczerzy najdziksze kły.
882. [Kwestia komentatora (Vergilius) [announcer_enemy_specialgimmick_28_1]] 저런 광대놀음은 압도적인 힘 앞에선 그저 농지거리일 뿐입니다만… 당신에겐 커다란 벽이겠군.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_specialgimmick_28_1].dlg
   limit: do 180 znaków
   EN: An overwhelming feat of might should be able to quash this clown show they're putting up. Though I don't suppose that is an option for you.
   PL: Wobec przytłaczającej siły takie błazeństwa to zwykłe żarty… ale dla pana to pewnie wysoki mur.
883. [Kwestia komentatora (Vergilius) [announcer_advatk_physical_28_1]] 그간의 전투 경험이 쓸모가 없진 않았군요, 단테. 적합한 조치였습니다.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_advatk_physical_28_1].dlg
   limit: do 120 znaków
   EN: So all that combat experience wasn't for naught, I see. That was a good call, Dante.
   PL: Doświadczenie bojowe jednak nie poszło na marne, Dante. Trafna decyzja.
884. [Kwestia komentatora (Vergilius) [announcer_disadvatk_physical_28_1]] …창의적인 발상이군. 그래도 가급적 전투 중에 떠올리진 않았으면 좋겠는데.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_disadvatk_physical_28_1].dlg
   limit: do 140 znaków
   EN: What... a <i>creative</i> decision. I would prefer it if you could save these strange experiments for later.
   PL: …Twórczy pomysł. Wolałbym jednak, żeby nie przychodził panu do głowy w trakcie walki.
885. [Kwestia komentatora (Vergilius) [announcer_advatk_attr_28_1]] 나라도 그렇게 했을 테지. 이만하면 훌륭하군요.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_advatk_attr_28_1].dlg
   limit: do 120 znaków
   EN: I would have done the same in your shoes. Well done.
   PL: Sam zrobiłbym tak samo. Całkiem nieźle.
886. [Kwestia komentatora (Vergilius) [announcer_disadvatk_attr_28_1]] 직접 싸워보질 않아서 그게 효과적일 것이라고 생각했나. 흠… 관리자의 전투 교육도 위에 제시해야 할 수 있겠어.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_disadvatk_attr_28_1].dlg
   limit: do 250 znaków
   EN: Perhaps the manager's lack of any real combat experience is the cause of their ineffective command. Hm... I might suggest that the manager be assigned some combat training sessions as well.
   PL: Sam nie walczy, więc sądził, że to zadziała. Hm… Może trzeba będzie zaproponować górze szkolenie bojowe dla Kierownika.
887. [Kwestia komentatora (Vergilius) [announcer_enemy_specialbuff_28_1]] 얼간이들이 흥겨워하는군. 대체로 저럴 때는 이유가 있는 법입니다. 이유를 잡아 족쳐보시죠.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_specialbuff_28_1].dlg
   limit: do 170 znaków
   EN: Look at those idiots enjoying themselves. Though, it is most likely for a good reason. Now, identify and eliminate that reason.
   PL: Durnie się weselą. Zwykle jest ku temu powód. Proszę go wyłapać i zdusić.
888. [Kwestia komentatora (Vergilius) [announcer_enemy_specialdebuff_28_1]] 의심암귀, 불안과 공포. 그런 것들이 들끓을 때가 가장 취약하죠. 알아듣겠습니까. 지금이 적기라는 것입니다.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_specialdebuff_28_1].dlg
   limit: do 140 znaków
   EN: Paranoia, fear, and anxiety... this is their moment of weakness. Do you understand? Press the offensive now.
   PL: Podejrzliwość, niepokój i strach. Kiedy to w nich wrze, są najsłabsi. Rozumie pan? Teraz jest właściwa chwila.
889. [Kwestia komentatora (Vergilius) [announcer_ally_specialbuff_28_1]] 제가 괜히 먹을 것들을 사들고 오는 것이 아닙니다. 단테. 이런 부수적인 효과를 기대했었죠.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_ally_specialbuff_28_1].dlg
   limit: do 130 znaków
   EN: I buy Sinners snacks for a reason, Dante. I hoped they would have positive effects like this.
   PL: Nie bez powodu kupuję im coś do jedzenia, Dante. Liczyłem właśnie na taki efekt uboczny.
890. [Kwestia komentatora (Vergilius) [announcer_ally_specialdebuff_28_1]] 왜 죄다 죽상이지. 뭐 못 볼 꼴이라도 보았나. 흠…
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_ally_specialdebuff_28_1].dlg
   limit: do 120 znaków
   EN: What's with the long face? See something you don't like? Hm...
   PL: Czemu wszyscy mają grobowe miny. Zobaczyliście coś paskudnego? Hm…
891. [Kwestia komentatora (Vergilius) [announcer_enemy_destroy_28_1]] 귀찮은 부위가 분질러진 모양이죠, 관리자. 우선순위를 잘 분별해서 잘라냈길 기대하겠습니다.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_destroy_28_1].dlg
   limit: do 180 znaków
   EN: It seems to me that the Sinners have crushed a part that would've given them trouble, manager. Hopefully it was a high-priority target.
   PL: Uciążliwa część chyba została złamana, Kierowniku. Mam nadzieję, że dobrze ustalił pan priorytety, zanim ją odciął.
892. [Kwestia komentatora (Vergilius) [announcer_enemy_destroy_28_2]] 흐음. 그걸 깨부숴 놓으니 저런 얼빠진 모양이 되는 건가… 제법 재밌는 구경거리군요, 단테.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_enemy_destroy_28_2].dlg
   limit: do 170 znaków
   EN: Hm, interesting. So that's what happens when you break that part off this enemy. You're putting on quite the show for me, Dante.
   PL: Hm. Kiedy to rozbić, robi się taki ogłupiały… Całkiem zabawne widowisko, Dante.
893. [Kwestia komentatora (Vergilius) [announcer_round_takebigdmg_28_1]] …뭐. 상정 외의 공격이었으니, 이것까지 당신 탓을 할 순 없겠군요. 설마 알고 맞게 하진 않았을 테니.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_round_takebigdmg_28_1].dlg
   limit: do 270 znaków
   EN: ... Well. I won't blame you for this blunder, given that their attack seemed to have come out of left field. You can't possibly have knowingly allowed the Sinners to take the full brunt of that attack, hm?
   PL: …Cóż. Atak był nie do przewidzenia, więc nie mogę i tego zrzucić na pana. Chyba nie pozwolił pan im oberwać świadomie.
894. [Kwestia komentatora (Vergilius) [announcer_round_takebigdmg_28_2]] 지금 시계를 돌리기엔 촉박할 테니, 다른 수를 생각해야 할 겁니다. 관리자. 쓸모없어진 놈은 후퇴시키는 것도 좋겠죠.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_round_takebigdmg_28_2].dlg
   limit: do 170 znaków
   EN: There isn't enough time to turn the clock, manager. Think fast. Consider retreating those who have outlived their usefulness.
   PL: Na cofanie czasu jest już za mało czasu, trzeba wymyślić coś innego. Kierowniku. Tych, którzy są już bezużyteczni, można wycofać.
895. [Kwestia komentatora (Vergilius) [announcer_round_givebigdmg_28_1]] 그래. 그렇게 시원하게 처리하니 보는 맛이 나는군. 일 처리는 빠르게 하는 편이 덜 답답한 법이지.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_round_givebigdmg_28_1].dlg
   limit: do 160 znaków
   EN: Very good. Now this is something worth a watch. I very much prefer to preside over those who know what they're doing.
   PL: Właśnie. Tak gładko załatwione, aż miło popatrzeć. Pracę lepiej robić szybko, mniej to męczy.
896. [Kwestia komentatora (Vergilius) [announcer_round_givebigdmg_28_2]] 강력한 공격은 단순히 적을 제거하는 이점만 있는 것이 아니죠. 이제 저들은 자신도 그렇게 될 거라는 불안에 휩싸일 테니…
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_round_givebigdmg_28_2].dlg
   limit: do 240 znaków
   EN: A powerful attack does more than simply obliterate the enemy it targets. It immobilizes the surviving foes, paralyzing them with the fear that the same attack might target them next...
   PL: Potężny atak nie tylko usuwa wroga. Teraz pozostali będą się bać, że czeka ich to samo…
897. [Kwestia komentatora (Vergilius) [announcer_multikillenemy_28_1]] 저 수감자는 기억해두겠습니다, 단테. 면담에서 치하할 만한 일이 생겼을 때 언급하라는 것도 상부의 지시인지라.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_multikillenemy_28_1].dlg
   limit: do 180 znaków
   EN: I will remember that Sinner's exploits, Dante. The higher-ups have given orders to give compliments where they're due during consultations.
   PL: Zapamiętam tego Grzesznika, Dante. Góra kazała wspominać na rozmowach okresowych o tym, co zasługuje na pochwałę.
898. [Kwestia komentatora (Vergilius) [announcer_wait_28_1]] …뭐야 이거, 멈췄나. 설마 아무런 지휘도 안 하고 가만히 있는 겁니까, 단테?
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_wait_28_1].dlg
   limit: do 130 znaków
   EN: ... Hm. Is this thing broken? Don't tell me you're zoning out in the middle of a battle, Dantehhh...
   PL: …Co jest, zawiesiło się? Chyba nie stoi pan bezczynnie, bez żadnych rozkazów, Dante?
899. [Kwestia komentatora (Vergilius) [announcer_equip_28_1]] 이 쓰잘데기 없는 일거리를 나마저 해야 하는가… 귀찮은 일만 바가지로 들어오는군… 하아.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_equip_28_1].dlg
   limit: do 120 znaków
   EN: Must they really make me do something so inane...? Drudgery after drudgery... haah.
   PL: Nawet ja muszę robić tę bezsensowną robotę… Same uciążliwe zadania, całymi wiadrami… Ech.
900. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_1]] 훌륭한 성과군, 1번 수감자. 인격, E.G.O 사용 적성이 특히 놀랍군.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_1].dlg
   limit: do 130 znaków
   EN: Impressive, Sinner #1. You seem to have a surprisingly high aptitude for Identity and E.G.O usage.
   PL: Wspaniały wynik, Grzeszniku nr 1. Zdolności do używania Tożsamości i E.G.O są wyjątkowo zdumiewające.
901. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_2]] 그 부위가 제일 거치적거릴 것이라는 걸 알고 나섰나… 파우스트 씨.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_2].dlg
   limit: do 120 znaków
   EN: Ms. Faust... You knew that enemy part would eventually cause trouble, didn't you?
   PL: Wiedziała pani, że ta część będzie najbardziej zawadzać… pani Faust.
902. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_3]] …또 3번 수감자가 헛짓이라도 했나 보군. 하아…
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_3].dlg
   limit: do 120 znaków
   EN: ... What did Sinner #3 do this time? Haah...
   PL: …Grzesznica nr 3 znów pewnie coś wywinęła. Ech…
903. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_4]] 흠, 전투 감각 하나만큼은 수감자가 되어도 훌륭하긴 하군. 이제 그 도통 알아들을 수 없는 말투만 고치면 딱 좋겠어, 4번 수감자.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_4].dlg
   limit: do 200 znaków
   EN: Hm, your battle sense is just as excellent, even as a Sinner. Now, is there something you can do about your incomprehensible speech quirk, Sinner #4?
   PL: Hm, wyczucie bitwy masz świetne, nawet jako Grzesznica. Gdyby jeszcze poprawić ten zupełnie niezrozumiały sposób mówienia, Grzesznico nr 4.
904. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_5]] 확실히 훌륭하군, 5번 수감자. 덕분에 위험한 순간도 넘어간 적이 많다지.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_5].dlg
   limit: do 120 znaków
   EN: Excellent, Sinner #5. I hear that your quick actions have prevented many a disaster.
   PL: Bez wątpienia wspaniale, Grzeszniku nr 5. Dzięki tobie podobno nieraz udało się przetrwać groźne chwile.
905. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_6]] …씨알도 안 먹히는 방식으로 싸워놓고 헤실거리면 상황이 다 좋게 좋게 넘어가나. 6번 수감자.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_6].dlg
   limit: do 140 znaków
   EN: ... Don't think you can smooth over your terribly ineffective attack with an innocent smile, Sinner #6.
   PL: …Myślisz, że jak walczysz w sposób, który nic nie daje, a potem się uśmiechasz, to wszystko się jakoś ułoży? Grzeszniku nr 6.
906. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_7]] 조금이라도 머리통을 굴리게 되어서 돌아온 줄 알았다만… 요즘 면담을 쉬긴 했지, 7번 수감자.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_7].dlg
   limit: do 180 znaków
   EN: Sinner #7. I thought you'd finally learned how to use that head of yours... It has been a while since our last consultation, hasn't it?
   PL: Myślałem, że wróciłeś, bo choć trochę zacząłeś myśleć tą głową… Dawno nie było rozmowy okresowej, Grzeszniku nr 7.
907. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_8]] 관리자를 도와 반장 노릇을 하게 되었다지, 8번 수감자. 지금이 키를 잡고 나설 타이밍인 것 같군.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_8].dlg
   limit: do 130 znaków
   EN: So I hear that you're the class president now, Sinner #8? Then it's time you took to the helm.
   PL: Podobno pomagasz Kierownikowi jako starosta klasy, Grzesznico nr 8. To chyba dobra chwila, żeby chwycić za ster.
908. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_9]] 단순해서 좋군, 9번 수감자. 물론, 좋은 성과를 갖고 돌아온다면 달고 짭짤한 걸 준비해두지.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_9].dlg
   limit: do 170 znaków
   EN: I do appreciate how easy you are to please, Sinner #9. You may expect sweets should you perform well in this battle, of course.
   PL: Lubię, że jesteś prosta, Grzesznico nr 9. Oczywiście, jeśli wrócisz z dobrym wynikiem, przygotuję coś słodkiego i słonego.
909. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_10]] 또 얼굴에 피칠갑을 했군, 11번. …흠, 이전 같으면 질질 짜거나 주저앉았을 텐데, 최근엔 성장하긴 한 모양이군.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_10].dlg
   limit: do 190 znaków
   EN: You've got blood on you again, #11. ... Hm, I suppose you have indeed grown somewhat as of late. I thought you'd be bawling on your knees by now.
   PL: Znowu cała twarz we krwi, numerze 11. …Hm, kiedyś byś beczał albo się załamał, a ostatnio chyba jednak dorastasz.
910. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_11]] 이게 어떻게 되신 일인가, 부관 선생. 온몸이 저며져서 땅바닥에 흩뿌려지고 말이야. 존경하는 관리자님 고생은 본인이 다 시키는군.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_11].dlg
   limit: do 210 znaków
   EN: What's this, miss lieutenant? How come you've let yourself be sliced to pieces like this? You're going to be the biggest burden to your Executive Manager dearest.
   PL: Cóż się stało, pani adiutant? Całe ciało w plasterkach, porozrzucane po ziemi. Sama przysparzasz kłopotów swojemu szanownemu panu Kierownikowi.
911. [Kwestia komentatora (Vergilius) [announcer_special_sinner_28_12]] 패잔병같이 무릎을 꿇고 있을 때인가, 13번 수감자. 평소처럼 넉살 좋게 같이 상황을 개선해 보시지.
   źródło: BattleAnnouncerDlg/Announcer_Vergilius_28.json :: dataList[id=announcer_special_sinner_28_12].dlg
   limit: do 170 znaków
   EN: This is no time for your defeatist attitude, Sinner #13. Get on your feet and soldier on. Where's your usual disposition, hm?
   PL: To nie pora klęczeć jak niedobitek, Grzeszniku nr 13. Popraw sytuację razem z innymi, z tym swoim zwykłym tupetem.

## Komentator bitwy [29]: Ricardo (리카르도)
- ID komentatora: `29` · pliki kwestii: BattleAnnouncerDlg/Announcer_Ricardo_29.json

912. [Komentator [29] — nazwa] 리카르도
   źródło: Announcer.json :: dataList[id=29].name
   limit: do 40 znaków
   EN: Ricardo
   PL: Ricardo
913. [Kwestia komentatora (Ricardo) [announcer_cheer_29_1]] 이 안정감 있고 부드럽게 잡히는 푹신… 최상이군. 이런 푹-신한 날엔 안 풀리는 일이 없지.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_cheer_29_1].dlg
   limit: do 180 znaków
   EN: Oh, so luscious, so soft... Man, it's a peak hair day for me. Nothing ever goes wrong when I wake up on the luscious side of the bed.
   PL: Ta stabilność, ta miękkość w dłoni, ta puszys… Pierwsza klasa. W taki pu-szy-sty dzień nic nie może pójść źle.
914. [Kwestia komentatora (Ricardo) [announcer_cheer_29_2]] 장부에 적힌 놈들은 볼 때마다 기가 막히는군. 우리 중지가 엄지처럼 엄격한 것도, 검지처럼 이해할 수 없는 걸 요구하는 것도 아닌데 말이지.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_cheer_29_2].dlg
   limit: do 290 znaków
   EN: I just can't understand how anyone can get themselves written up in the Book of Vengeance. The Middle's not the one with a thumb up our ass like... well, the Thumb. And we're not cryptic like the Index... So what's up with that?
   PL: Ci zapisani w księdze zawsze mnie zdumiewają. Przecież nasz Środkowy nie jest surowy jak Kciuk ani nie żąda niepojętych rzeczy jak Wskaziciel.
915. [Kwestia komentatora (Ricardo) [announcer_specialcheer_29_1]] 너희 괜찮은 거냐? 반송장이 다 됐군.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_specialcheer_29_1].dlg
   limit: do 120 znaków
   EN: You all right over there? You look like somebody shat all over your breakfast.
   PL: Wszystko gra? Wyglądacie jak trupy.
916. [Kwestia komentatora (Ricardo) [announcer_specialcheer_29_2]] 정 안 되겠으면, 고집부리지 말고 물러나. 나머지는 내가 처리하거나, 다른 누님과 형님들이 해결해 줄 테니까.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_specialcheer_29_2].dlg
   limit: do 180 znaków
   EN: Look, if you don't got it, you don't got it. Quit being stubborn and fall back so either I or other seniors can step in to handle this.
   PL: Jak naprawdę nie dajecie rady, nie upierajcie się i się wycofajcie. Resztą zajmę się ja albo inne siostry i bracia.
917. [Kwestia komentatora (Ricardo) [announcer_enemy_break_29_1]] 쓰러졌다고 죄의 대가를 치르지 않을 거라 생각했다면 오산이라 말해주고 싶군.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_break_29_1].dlg
   limit: do 120 znaków
   EN: Getting knocked to the ground wasn't the punishment, in case you were feeling lucky.
   PL: Jeśli ktoś myślał, że jak padnie, to nie zapłaci za winy, to grubo się myli.
918. [Kwestia komentatora (Ricardo) [announcer_ally_break_29_1]] 이런… 그새 정신을 잃었나. 형제의 원한이다. 장부에 추가해 두고… 조만간, 갚아주지.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_break_29_1].dlg
   limit: do 140 znaków
   EN: Damn, passed out already, huh. Now that grudge is going into the Book of Vengeance... I'll avenge you soon.
   PL: Cholera… Już odpłynął. Uraza brata. Dopiszę do księgi… a niedługo się odpłacę.
919. [Kwestia komentatora (Ricardo) [announcer_killenemy_29_1]] 한놈의 죽음으로 끝내기엔 죄가 너무 크군… 저기 벌벌 떨고 있는 나머지 녀석들도 처형한다!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_killenemy_29_1].dlg
   limit: do 210 znaków
   EN: Their sin is too grave to be paid with a single life... That's it, we're executing everyone in here! Including those guys, cowering in the corner over there!
   PL: Na śmierć jednego to za wielka wina… Tamci, co się trzęsą w kącie, też idą na egzekucję!
920. [Kwestia komentatora (Ricardo) [announcer_ally_dead_29_1]] 감히 중지를 건드려? 전부 새기고 기억한 뒤 척결한다.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_dead_29_1].dlg
   limit: do 130 znaków
   EN: You don't mess with the Middle! Write 'em all down, carve 'em into your memories, and execute 'em.
   PL: Jak śmiecie tknąć Środkowego? Wszystkich wyryć w pamięci, a potem wytępić.
921. [Kwestia komentatora (Ricardo) [announcer_enemy_adv_29_1]] 중지는 늘 기억하지. 지금 저놈들이 우리 식구들에게 한 이 모든 짓거리들… 반드시 되갚아준다!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_adv_29_1].dlg
   limit: do 190 znaków
   EN: The Middle remembers, always. I'll remember every little terrible thing they've done to my family here today... and make sure they pay for it!
   PL: Środkowy zawsze pamięta. Wszystkie te świństwa, które tamci zrobili dziś naszej rodzinie… odpłacimy z nawiązką!
922. [Kwestia komentatora (Ricardo) [announcer_ally_adv_29_1]] …하품이 다 나는군. 슬슬 지루하니까 빨리 끝내버리는 게 좋겠어.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_adv_29_1].dlg
   limit: do 120 znaków
   EN: ... I can't do this anymore. I'm about to be bored outta my mind—finish 'em off quick.
   PL: …Aż się ziewać chce. Robi się nudno, lepiej szybko to skończyć.
923. [Kwestia komentatora (Ricardo) [announcer_ally_advex_29_1]] 중지는 잊지 않아… 도시에 살 거라면, 그 말 만큼은 귀담아들었어야지. 설마 빈말이라고 생각했나?
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_advex_29_1].dlg
   limit: do 230 znaków
   EN: The Middle never forgets... Come on, you live in the City, don't you? You really should've paid more attention where you live. Unless you thought we were bluffing... did you?
   PL: Środkowy nie zapomina… Jak się chce żyć w Mieście, to akurat tego trzeba było słuchać uważnie. Myślałeś, że to puste słowa?
924. [Kwestia komentatora (Ricardo) [announcer_danger_29_1]] 대신 해결해 줄 수야 있지만… 자리를 지키라는 큰 누님의 요청을 어길 순 없지. 대신… 너희가 죽는다면 원한은… 확실히 갚아주마.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_danger_29_1].dlg
   limit: do 260 znaków
   EN: I could deal with this problem for you, but... I can't disobey the Great Sister's request that I don't get involved. But... if you were to fall in this battle... I will make them pay. You have my word.
   PL: Mógłbym to załatwić za was… ale nie mogę złamać prośby Wielkiej Siostry, żebym nie ruszał się z miejsca. Za to… jeśli zginiecie, uraza… zostanie spłacona, słowo.
925. [Kwestia komentatora (Ricardo) [announcer_enemy_specialskill_29_1]] 메인 이벤트 한번 요란하군… 쯧. 전부 집합해서 저것부터 처리해!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_specialskill_29_1].dlg
   limit: do 120 znaków
   EN: They sure know how to hype up the main event, huh... tch. Boys, jump that asshole first!
   PL: Ale głośny ten main event… Cz. Wszyscy razem, najpierw to!
926. [Kwestia komentatora (Ricardo) [announcer_enemy_specialgimmick_29_1]] 저건 또 뭐야? 못 보던 기술인데… 아직도 별의별 걸 다 보게 되는군.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_specialgimmick_29_1].dlg
   limit: do 130 znaków
   EN: What the hell was that? I've never seen anything like it... The City sure is full of weird shit.
   PL: A to co znowu? Nie znam tej techniki… Ciągle się człowiek napatrzy na najdziwniejsze rzeczy.
927. [Kwestia komentatora (Ricardo) [announcer_advatk_physical_29_1]] 좋아, 이번에는 제대로 들어갔군!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_advatk_physical_29_1].dlg
   limit: do 120 znaków
   EN: Hell yeah! Now that's more like it!
   PL: Dobra, tym razem weszło porządnie!
928. [Kwestia komentatora (Ricardo) [announcer_disadvatk_physical_29_1]] 나 참… 주먹질만 한다고 능사가 아니야. 발길질도 섞어야지.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_disadvatk_physical_29_1].dlg
   limit: do 150 znaków
   EN: Kid... punching isn't the end all be all in a fight. You've got legs, remember? Don't forget to do some kickin'.
   PL: No nie… Same pięści to nie wszystko. Trzeba mieszać z kopniakami.
929. [Kwestia komentatora (Ricardo) [announcer_advatk_attr_29_1]] 방금의 공격. 푹-신. 그 자체였다.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_advatk_attr_29_1].dlg
   limit: do 120 znaków
   EN: That attack just now? Absolute lusciousness.
   PL: Ten atak przed chwilą. Pu-szy-sty. W samej istocie.
930. [Kwestia komentatora (Ricardo) [announcer_disadvatk_attr_29_1]] 무게감도 없고, 멋도 없는 그 주먹질… 퍼석하군.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_disadvatk_attr_29_1].dlg
   limit: do 120 znaków
   EN: Weightless, charmless... what a bristly punch.
   PL: Bez ciężaru, bez stylu, ta pięść… Szorstka.
931. [Kwestia komentatora (Ricardo) [announcer_enemy_specialbuff_29_1]] 72조 3항 D행 4열. 미확인된 강화 시술로 중지를 위협했으니, 죽을 때까지 처맞아야 할 거다.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_specialbuff_29_1].dlg
   limit: do 230 znaków
   EN: Title 72, Section 3, Row D, Line 4. Threatening a member of the Middle using means provided by the usage of unrecognized enhancement procedures. Punishment: beaten until dead.
   PL: Artykuł 72, ustęp 3, wiersz D, kolumna 4. Zagrożenie Środkowemu za pomocą niezidentyfikowanego zabiegu wzmacniającego. Bicie aż do śmierci.
932. [Kwestia komentatora (Ricardo) [announcer_enemy_specialdebuff_29_1]] 중지의 앙갚음이 그저 무력행사뿐이라고 생각했나? 원한을 풀 수 있다면, 수단을 가릴 이유는 없지.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_specialdebuff_29_1].dlg
   limit: do 170 znaków
   EN: What, did you think the Middle's vengeance policy was just a threat? We'll do anything if it means that we can get our revenge.
   PL: Myślałeś, że zemsta Środkowego to tylko przemoc? Jeśli da się spłacić urazę, nie ma powodu przebierać w środkach.
933. [Kwestia komentatora (Ricardo) [announcer_ally_specialbuff_29_1]] 하… 웃기는 자식들. 끝나고 나서 고래구이 파티를 열어주겠다고 하니 의욕이 좀 났나?
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_specialbuff_29_1].dlg
   limit: do 180 znaków
   EN: Haah... you guys really are something, ya know that? What was it that motivated you so much? The promise of a Whale barbecue after this?
   PL: Ha… Śmieszne z was dranie. Obiecałem imprezę z wielorybem z grilla po robocie, to wam się zachciało?
934. [Kwestia komentatora (Ricardo) [announcer_ally_specialdebuff_29_1]] 넌 왜… 갑자기 이상한 걸 달고 온 거지? 그런 건 미리미리 털어내고 다니라니까.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_ally_specialdebuff_29_1].dlg
   limit: do 160 znaków
   EN: What... what's that weird thing on you? Get it off. I told you guys to stop picking up weird shit from the ground, didn't I?
   PL: Ty… czemu nagle przyłazisz z czymś dziwnym? Mówiłem, żeby takie rzeczy otrzepywać zawczasu.
935. [Kwestia komentatora (Ricardo) [announcer_enemy_destroy_29_1]] 좋아! 그렇게 박살 내버리는 거다!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_destroy_29_1].dlg
   limit: do 120 znaków
   EN: Yeahhh! Beat the shit out of them!
   PL: Dobra! Tak się to rozwala!
936. [Kwestia komentatora (Ricardo) [announcer_enemy_destroy_29_2]] 이제는 알겠지. 중지에게 걸리면, 반드시 당한다.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_enemy_destroy_29_2].dlg
   limit: do 120 znaków
   EN: Now you see what happens to those who piss off the Middle. Total obliteration.
   PL: Teraz już wiecie. Kto podpadnie Środkowemu, ten oberwie. Na pewno.
937. [Kwestia komentatora (Ricardo) [announcer_round_takebigdmg_29_1]] 하핫! 한 방 제대로 먹었군! 너희, 꽤 재밌는 상대를 만났어.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_round_takebigdmg_29_1].dlg
   limit: do 120 znaków
   EN: Haha! That was pretty darn good! You boys found yourselves a fun opponent.
   PL: Ha, ha! Ale porządnie dostaliście! Trafiliście na całkiem zabawnego przeciwnika.
938. [Kwestia komentatora (Ricardo) [announcer_round_takebigdmg_29_2]] 고작 이 정도로 쓰러지는 녀석은 없겠지. 중지를 공격한다는 게 어떤 뜻인지 보여줘야 하지 않겠냐!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_round_takebigdmg_29_2].dlg
   limit: do 140 znaków
   EN: I hope you're all still standing after that. We gotta show them what it means to mess with the Middle!
   PL: Chyba nikt nie padnie od czegoś takiego. Musimy pokazać, co znaczy atakować Środkowego!
939. [Kwestia komentatora (Ricardo) [announcer_round_givebigdmg_29_1]] 그래! 딱 반쯤 죽여버렸군! 13조 2항에 맞추려면 그게 제격이지. 훗.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_round_givebigdmg_29_1].dlg
   limit: do 140 znaków
   EN: Ohh yeah! Very clever way to fit the punishment's bounds within the clauses of Title 13, Section 2. Heh.
   PL: Tak! Akurat na wpół zatłuczony! Idealnie, żeby się zmieścić w artykule 13, ustępie 2. Heh.
940. [Kwestia komentatora (Ricardo) [announcer_round_givebigdmg_29_2]] 잘했다! 마무리까지 끝나면 너희 앙갚음 장부에 특별히 한정판 고양이 스티커를 붙여주지!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_round_givebigdmg_29_2].dlg
   limit: do 160 znaków
   EN: Amazing work out there! Now wrap it up good and I'll bestow a limited-edition kitty sticker upon your Books of Vengeance!
   PL: Dobra robota! Jak to dokończycie, przykleję wam do ksiąg zemsty specjalną limitowaną naklejkę z kotkiem!
941. [Kwestia komentatora (Ricardo) [announcer_multikillenemy_29_1]] 하하! 그래. 이 정도 이벤트는 보여줘야지!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_multikillenemy_29_1].dlg
   limit: do 120 znaków
   EN: Ha ha! Oh, yeah. This shit's awesome!
   PL: Ha, ha! Tak jest. Takie widowisko to rozumiem!
942. [Kwestia komentatora (Ricardo) [announcer_equip_29_1]] 명령만 내리는 건 취향이 아니다만… 큰 누님의 부탁을 받고 내가 왔다. 이 리카르도가!
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_equip_29_1].dlg
   limit: do 160 znaków
   EN: I very much prefer to be in the fray myself, but... I, Ricardo, now assume this role under the Great Sister's request!
   PL: Samo wydawanie rozkazów to nie w moim guście… ale Wielka Siostra poprosiła, więc przyszedłem. Ja, Ricardo!
943. [Kwestia komentatora (Ricardo) [announcer_wait_29_1]] 언제 한 번 너희를 데리고 동부 형님들을 찾아가야겠군. 그분들의 신묘한 싸움법을 다시 보고 싶기도 하고, 오랜만에 너희 실력 평가도 받아야 하니까.
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_wait_29_1].dlg
   limit: do 170 znaków
   EN: I should take you boys to see my seniors in the east. I'd love to see their unique techniques again and put you through some evals.
   PL: Kiedyś trzeba będzie zabrać was do starszych braci na wschodzie. Chętnie znów zobaczę ich niesamowity styl walki, a i wam przyda się ocena po długiej przerwie.
944. [Kwestia komentatora (Ricardo) [announcer_multikillally_29_1]] 젠장… 그 자식이 떠오르는군. 예전에 어떤 미친개 하나 때문에 남부의 형님 누님들이 영문도 모른 채 쓸려나간 적이 있었지. 동서남북의 중지는 그 일을 잊지 않고, 늘 이를 갈며 새기고 있다. 그 원한은 반드시…
   źródło: BattleAnnouncerDlg/Announcer_Ricardo_29.json :: dataList[id=announcer_multikillally_29_1].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dammit… this reminds me of that bastard. Some time ago, this rabid dog of a guy burst into our southern branch outta nowhere and started butchering our seniors left and right.\nThe Middle of all four cardinal directions still remembers that day—and we will have our vengeance... no matter what...
   PL: Cholera… Przypomina mi się ten drań. Kiedyś przez jednego wściekłego psa starsi bracia i siostry z południa zostali wybici, zanim zrozumieli, co się dzieje.\nŚrodkowy ze wschodu, zachodu, północy i południa nie zapomina tamtego dnia i ciągle zgrzyta zębami. Ta uraza na pewno…

## Komentator bitwy [30]: Zilu/Zigong (자로/자공)
- ID komentatora: `30` · pliki kwestii: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json

945. [Komentator [30] — nazwa] 자로/자공
   źródło: Announcer.json :: dataList[id=30].name
   limit: do 40 znaków
   EN: Zilu/Zigong
   PL: Zilu/Zigong
946. [Kwestia komentatora (Zilu/Zigong) [announcer_cheer_30_1]] 뛰어난 병사라도 적재적소에 쓰지 않으면 무위무능한 법. 우선 전황부터 살피지. 형국 정도는 읽었다. 나머지는… 칼을 휘두를 일 아닌가.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_cheer_30_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Even the most effective soldier is useless in the hands of a doltish commander. Let us first observe the field of battle.\n- Already done. The rest... is nothing that a sword cannot solve.
   PL: - Nawet najlepszy żołnierz jest bezużyteczny, jeśli nie postawi się go na właściwym miejscu. Najpierw przyjrzyjmy się polu bitwy.\n- Układ sił już odczytałam. Reszta… to robota dla miecza.
947. [Kwestia komentatora (Zilu/Zigong) [announcer_cheer_30_2]] 주군께서 너희에게 거는 기대가 크더군. 최선을 다해라. 훗. 주군께서는 사소한 실수로 책 잡지 아니하시니 너무 긴장하지 말고 임하게.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_cheer_30_2].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - My lord sees much in you. Give it your all.\n- Heh. Do not pressure yourselves too much for perfection; our lord does not reprimand for insignificant causes.
   PL: - Nasz pan wiele po was oczekuje. Dajcie z siebie wszystko.\n- Heh. Nasz pan nie gani za drobne potknięcia, więc nie bądźcie zbyt spięci.
948. [Kwestia komentatora (Zilu/Zigong) [announcer_specialcheer_30_1]] 상황이 좋지 않구나. 이대로 뚫어내면 문제 될 건 없다. …진심인가?
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_specialcheer_30_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The situation is... indeed, quite unfavorable.\n- Destroy all that stands in your way, and that should solve the problem.\n- ... Are you serious?
   PL: - Położenie nie jest dobre.\n- Przebijcie się, a problemu nie będzie.\n- …Mówisz poważnie?
949. [Kwestia komentatora (Zilu/Zigong) [announcer_specialcheer_30_2]] 음. 앞날에 그림자가 드리웠으니, 빛줄기를 찾아야 할 터. 위기라는 말을 굳이 그렇게 해야 하나? …흠, 그대에게는 다소 어려운 비유였는지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_specialcheer_30_2].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Mm. There lies a dark shadow before your path; a ray of light must first be found to progress forth.\n- Must your metaphors be so obnoxious?\n- ... Hm, perhaps it was too difficult for you to understand.
   PL: - Hm. Na przyszłość padł cień, trzeba więc szukać promienia światła.\n- Musisz tak mówić o kryzysie?\n- …Hm, dla ciebie ta przenośnia była chyba nieco za trudna.
950. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_break_30_1]] 적이 술에 취한 한량처럼 허둥거리니, 승기를 세운다면 지금이겠구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_break_30_1].dlg
   limit: do 170 znaków
   EN: The enemy is swaying like a drunk fool under attack. Now would be the most opportune time to establish your dominance in battle.
   PL: Wróg miota się jak pijany próżniak, jeśli zatem chcecie przechylić szalę, to teraz.
951. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_break_30_1]] 틈이 생겼군. 메울 건가? 이용하는 것이 상책이겠지만… 주군이라면 메웠을 거다. …그래. 부상자를 챙기지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_break_30_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - A hole in your defenses. Will you help them?\n- It would be wise to exploit it, however...\n- Our lord would have helped them.\n- ... Fine. Help the wounded.
   PL: - Powstała luka. Załatasz ją?\n- Wykorzystanie jej byłoby najlepszym wyjściem, jednak…\n- Nasz pan by ją załatał.\n- …Niech będzie. Zajmijcie się rannymi.
952. [Kwestia komentatora (Zilu/Zigong) [announcer_killenemy_30_1]] 큰 흐름을 뒤집은 건 아니나… 좋은 움직임이로구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_killenemy_30_1].dlg
   limit: do 120 znaków
   EN: While you could not reverse the great flow... it was a good move nevertheless.
   PL: Nie odwróciło to wielkiego nurtu… lecz był to dobry ruch.
953. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_dead_30_1]] …이건 불찰이구나. 간이 보존 붕대로 감아두지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_dead_30_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... That was certainly a mistake.\n- Wrap them with stasis wraps.
   PL: - …To niedopatrzenie.\n- Owińcie go prowizorycznym bandażem konserwującym.
954. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_adv_30_1]] 내가… 수싸움에서 밀렸단 말인가? 드넓은 홍원에 인재만 수천이다. 계책의 방비 또한 그와 같을 터. …맞는 말을 어찌 그리 얄밉게 하는지. 너만 하겠나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_adv_30_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I... I was outplayed?\n- Hongyuan alone is brimming with thousands of prodigies, and so are ways to outwit your tactics.\n- You could afford to be a tad more diplomatic with your words.\n- Says you.
   PL: - Ja… przegrałam w kalkulacji?\n- W rozległym Hongyuan są tysiące talentów. Obrona przed fortelami jest tak samo liczna.\n- …Czemu musisz mówić słuszne rzeczy tak złośliwie?\n- I kto to mówi.
955. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_adv_30_1]] 판도는 유리하나, 교만하면 뒤집어지는 법. …그래서 어쩌라는 거지? 경계… 그걸 꼭 말로 해야 아나?
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_adv_30_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - While you have the upper hand, overconfidence is sure to claim defeat from the jaws of victory.\n- ... So what?\n- I mean to say that they must stay alert for— Must I really spell it out for you?
   PL: - Przewaga jest, lecz pycha obraca wszystko w klęskę.\n- …I co z tego?\n- Czujność… Czy naprawdę trzeba to mówić wprost?
956. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_advex_30_1]] …눈의 심지가 죽지 않았군. 진정 그것을 행하는가. 그렇다면 이 전장에서 이기는 것은 하늘이 아닌 너희의 뜻이겠구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_advex_30_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The fire still burns in their eyes.\n- Are you truly committed to that course of action? Then it shan't be the heavens' will that wins this battle; it will be your own.
   PL: - …W ich oczach wciąż tli się ogień.\n- Naprawdę to uczynisz? Zatem to nie niebiosa, lecz wasza wola zwycięży na tym polu.
957. [Kwestia komentatora (Zilu/Zigong) [announcer_danger_30_1]] 천 길 낭떠러지 위나 다름없다. 허나, 도착까지도 몇 걸음. 채워내어야 후회가 남지 않겠지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_danger_30_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Standing at the edge of a three-thousand meter fall.\n- Yet, they stand still but a few footsteps short of the destination. They must walk the last stretch to leave no regrets.
   PL: - Stoją niemal na skraju przepaści.\n- Jednak do celu zostało ledwie kilka kroków. Muszą je przejść, by nie zostać z żalem.
958. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_specialskill_30_1]] 위세는 좋으나, 의도가 뻔히 보이는구나. 하책이다. 방심은 금물이다, 자공.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_specialskill_30_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Their form is certainly powerful, yet we need only read their intent. A shallow strategy.\n- Don't let your guard down, Zigong.
   PL: - Groźna postawa, lecz zamiar widać jak na dłoni. Lichy fortel.\n- Nie lekceważ go, Zigong.
959. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_specialgimmick_30_1]] 신묘하군. 하지만 파훼법 또한 있을 터. 허나 그를 깨우치지 못하면 풍전등화와 다를 바 없겠지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_specialgimmick_30_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Quite the mysterious strategy. But there must be a solution to break it apart.\n- Without the solution, however, our allies are in a precarious position like an uncovered candle before a powerful gust.
   PL: - Przemyślne. Lecz i na to musi być sposób.\n- Jeśli go jednak nie odgadną, będą jak płomień świecy na wichrze.
960. [Kwestia komentatora (Zilu/Zigong) [announcer_advatk_physical_30_1]] …옳다.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_advatk_physical_30_1].dlg
   limit: do 120 znaków
   EN: - ... Correct.
   PL: - …Słusznie.
961. [Kwestia komentatora (Zilu/Zigong) [announcer_disadvatk_physical_30_1]] …병력을 새로이 구성해야 하나. 불가피하다면 술책을 세우는 것이 차선이다.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_disadvatk_physical_30_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... Perhaps we must first analyze the makeup of our troops.\n- If that appears to be unfeasible, then you must first establish a strategy.
   PL: - …Trzeba na nowo ułożyć siły?\n- Jeśli to niemożliwe, następną w kolejności drogą jest fortel.
962. [Kwestia komentatora (Zilu/Zigong) [announcer_advatk_attr_30_1]] …유효하군.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_advatk_attr_30_1].dlg
   limit: do 120 znaków
   EN: ... Effective strike.
   PL: …Skuteczne.
963. [Kwestia komentatora (Zilu/Zigong) [announcer_disadvatk_attr_30_1]] 무용하군. 자로여, 보면 아는 것을 상기시키는 연유가 무엇인가? …하.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_disadvatk_attr_30_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Futile strike.\n- Zilu. Why unnecessarily narrate them of what they can naturally tell for themselves?\n- ... Ugh.
   PL: - Daremne.\n- Zilu, po cóż przypominasz to, co widać gołym okiem?\n- …Ha.
964. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_specialbuff_30_1]] 숨겨둔 수를 드러낸 모양이구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_specialbuff_30_1].dlg
   limit: do 120 znaków
   EN: - Now, their strategy is revealed.
   PL: - Wróg odsłonił ukrytą zagrywkę.
965. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_specialdebuff_30_1]] 자가당착이로다. 흔치 않은 기회니, 이 틈에 승기를 굳히자꾸나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_specialdebuff_30_1].dlg
   limit: do 180 znaków
   EN: - Their actions contradict their own. This is a rare opportunity; let us leverage it to solidify the victorious winds for our war flags.
   PL: - Sami sobie przeczą. Rzadka sposobność, umocnijmy w tej luce zwycięstwo.
966. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_specialbuff_30_1]] 실수일지 의도일지. 저의를 헤아릴 수 없다면, 그 용도를 고민하는 것이 상책이지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_specialbuff_30_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Mistake, or an intended effect?\n- If the purpose cannot be divulged, then we must first contemplate its use.
   PL: - Pomyłka czy zamysł?\n- Skoro nie da się zgłębić intencji, najlepiej rozważyć, do czego to się przyda.
967. [Kwestia komentatora (Zilu/Zigong) [announcer_ally_specialdebuff_30_1]] 손을 써뒀나. 주의 깊게 살펴라. 아무래도 쉽사리 떨칠 마수는 아닌 모양이다.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_ally_specialdebuff_30_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They've employed tricks.\n- Observe them closely. This may be a difficult move to outmaneuver.
   PL: - Coś im zrobili.\n- Przyjrzyjcie się uważnie. Tych diabelskich szponów najwyraźniej nie da się łatwo strząsnąć.
968. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_destroy_30_1]] 흠. 적의 날개를 꺾었구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_destroy_30_1].dlg
   limit: do 120 znaków
   EN: - Hm. You have broken their wings.
   PL: - Hm. Złamaliście wrogowi skrzydła.
969. [Kwestia komentatora (Zilu/Zigong) [announcer_enemy_destroy_30_2]] 유의미한 격차로군. 물론이네. 비탈길에서 구른 눈덩이처럼 아군의 이점이 늘어날 것이니.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_enemy_destroy_30_2].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - There is a meaningful gap of strength.\n- Like a ball of snow rolling downhill, our allies' advantages will grow with exponentiality.
   PL: - Znacząca różnica.\n- Oczywiście. Przewaga naszych będzie rosła jak śnieżna kula toczona ze zbocza.
970. [Kwestia komentatora (Zilu/Zigong) [announcer_round_takebigdmg_30_1]] 큭. 적군의 함정인가? 물려라. 내가… …아니, 아직 수는 남았다.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_round_takebigdmg_30_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Ngh. Have we walked right into our foes' ambush?\n- Withdraw the men. I will—\n- ... No, I can maneuver us out of this quandary.
   PL: - Ngh. Zasadzka wroga?\n- Wycofaj ludzi. Ja…\n- …Nie, mam jeszcze ruchy w zanadrzu.
971. [Kwestia komentatora (Zilu/Zigong) [announcer_round_takebigdmg_30_2]] 너무 주눅 들지 말거라. 부딪혀봐야 아는 것도 있으니. 목숨을 부딪칠 필요까지 있었나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_round_takebigdmg_30_2].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Be not so crestfallen. Certain things cannot be learned without facing them head-on.\n- Did they have to face it head-on with their lives, however?
   PL: - Nie zrażajcie się tak. Niektórych rzeczy dowiesz się dopiero w starciu.\n- Czy trzeba było się starć aż życiem?
972. [Kwestia komentatora (Zilu/Zigong) [announcer_round_givebigdmg_30_1]] 차포잡이라. 예상한 것보다 움직임이 더 좋구나.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_round_givebigdmg_30_1].dlg
   limit: do 120 znaków
   EN: - This move claims both their cannons and chariots. Your maneuver exceeds my expectations.
   PL: - Zdobyty rydwan i armata naraz. Ruchy lepsze, niż się spodziewałam.
973. [Kwestia komentatora (Zilu/Zigong) [announcer_round_givebigdmg_30_2]] 적의 팔다리를 끊었군. 이제 전력으로 쳐라.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_round_givebigdmg_30_2].dlg
   limit: do 120 znaków
   EN: - You've cut off their limbs. Now, go for the throat.
   PL: - Odcięliście wrogowi ręce i nogi. Teraz uderzcie z całej siły.
974. [Kwestia komentatora (Zilu/Zigong) [announcer_multikillenemy_30_1]] 흠. 검을 휘두를 줄 아는 자는 많다. 그 검에 길이 있는지가 중요할 뿐. 마음에 들면 들었다 솔직히 말해라, 자로여. 보기 드문 용장에게 칭찬을 아낄 이유가 무어 있는지.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_multikillenemy_30_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hmph, there are many who know how to wield a blade. What matters is if their blade follows a path.\n- Simply compliment them if you enjoyed that display, Zilu. I cannot fathom why you would stay your praise for a commendable feat.
   PL: - Hm. Wielu umie wywijać mieczem. Ważne tylko, czy w tym mieczu jest droga.\n- Jeśli ci się podobało, powiedz to szczerze, Zilu. Po cóż skąpić pochwał rzadkiemu dzielnemu wojownikowi.
975. [Kwestia komentatora (Zilu/Zigong) [announcer_equip_30_1]] 주군의 책사이자 오른팔인 자공이니라. 주군의 명에 따라 너희 부대를 지휘하게 되었지. …자로다.
   źródło: BattleAnnouncerDlg/Announcer_ZigongZilu_30.json :: dataList[id=announcer_equip_30_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I am Zigong, the strategist and the right-hand officer of my lord. Upon his orders, I will be taking command of your unit.\n- ... I'm Zilu.
   PL: - Jam jest Zigong, strateg i prawa ręka mego pana. Z jego rozkazu obejmuję dowództwo nad waszym oddziałem.\n- …Zilu.

## Komentator bitwy [31]: Hong Lu (홍루)
- ID komentatora: `31` · pliki kwestii: BattleAnnouncerDlg/Announcer_Honglu_31.json

976. [Komentator [31] — nazwa] 홍루
   źródło: Announcer.json :: dataList[id=31].name
   limit: do 40 znaków
   EN: Hong Lu
   PL: Hong Lu
977. [Kwestia komentatora (Hong Lu) [announcer_cheer_31_1]] 비록 함께 전장에 나서는 건 아니지만… 저희를 이끌어주는 건 단테 님만이 할 수 있는 일이에요.\n이번에도 분명 원하시는 길로 저희를 잘 이끌어주시겠죠?
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_cheer_31_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I know you're not actively fighting in the field, but... you're the only one who can lead us, Dante.\nYou'll lead us well to the paths everyone seeks, right?
   PL: Choć nie walczy pan z nami na polu bitwy… prowadzić nas może tylko pan, panie Dante.\nTym razem też poprowadzi nas pan tam, dokąd pan chce, prawda?
978. [Kwestia komentatora (Hong Lu) [announcer_cheer_31_2]] 즐거움. 언제나 순탄치 않았고, 때로는 어설펐지만… 여러분과 함께하는 여행은 늘 제 마음을 설레게 만들었답니다.\n그렇기에, 여기서 멈추고 싶지 않아요, 단테 님.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_cheer_31_2].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Joy. It was never easy, and we were usually pretty awkward about it, but... I was always excited to be with everyone on these journeys.\nThat's why I don't want to stop here, Dante.
   PL: Radość. Nigdy nie było łatwo, czasem wychodziło niezdarnie… ale podróż z wami zawsze sprawiała, że serce mi drżało.\nDlatego nie chcę się tu zatrzymywać, panie Dante.
979. [Kwestia komentatora (Hong Lu) [announcer_specialcheer_31_1]] 익숙한 위기네요. 이런 것도 경험이라 여겼지만… 이제는 더 고민해 봐야 할 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_specialcheer_31_1].dlg
   limit: do 180 znaków
   EN: We've been in this situation before. I used to think these were just experiences, but... I'll have to think more about it going forward.
   PL: Znajomy kryzys. Kiedyś uważałem i to za doświadczenie… ale teraz chyba trzeba to bardziej przemyśleć.
980. [Kwestia komentatora (Hong Lu) [announcer_specialcheer_31_2]] 처음 만났던 날. 되감는 고통에 움츠렸던 단테 님이 떠오른 탓인지, 이제 이런 경험은 멀리하는 게 좋을 것 같네요. 무던해진들, 아픔은 하나둘 쌓이고 있을 테니.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_specialcheer_31_2].dlg
   limit: do 290 znaków
   EN: I remember how, when we all first met, Dante shrunk with pain when they had to rewind the dead. So... I think we should try to minimize these as much as we can. They can get used to the suffering, but pain can accumulate.
   PL: Pierwszego dnia, kiedy się poznaliśmy. Może dlatego, że przypomina mi się pan skulony z bólu przy cofaniu czasu… lepiej chyba odtąd unikać takich doświadczeń. Choćby się przywykło, ból i tak powoli się zbiera.
981. [Kwestia komentatora (Hong Lu) [announcer_enemy_break_31_1]] 어라? 저쪽에 비틀거리시는 분이 보이네요. 음. 이만 편히 눕혀드릴까요?
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_break_31_1].dlg
   limit: do 130 znaków
   EN: Huh? Look, there's someone who looks like they're about to fall. Let's put them to rest, shall we?
   PL: Ojej? Tam ktoś się zatacza. Hm. Może go wygodnie położymy?
982. [Kwestia komentatora (Hong Lu) [announcer_ally_break_31_1]] 저기요~! 움직임이 멈췄는데~! 괜찮으신가요~! 음. 단테 님 아무래도 의식을 잃으신 것 같아요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_break_31_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hellooo~! I-noticed-that-you're-not-moving~! Are-you-okay~?!\nUm. Dante, I think they passed out.
   PL: Halo~! Nie ruszasz się~! Wszystko w porządku~!\nHm. Panie Dante, chyba nie ma z nim kontaktu.
983. [Kwestia komentatora (Hong Lu) [announcer_killenemy_31_1]] 이 풍진 세상에서 힘껏 살아가느라 수고 많으셨어요. 이제 모든 짐 놓으셨으니, 그 끝에 고요한 휴식이 있기를.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_killenemy_31_1].dlg
   limit: do 200 znaków
   EN: It must've been hard, existing and living in this troubled world. I hope there is a tranquil rest awaiting you, now that you have let go of everything.
   PL: Dziękuję za trud życia w tym niespokojnym świecie. Skoro wszystkie brzemiona już złożone, niech na końcu czeka cichy odpoczynek.
984. [Kwestia komentatora (Hong Lu) [announcer_ally_dead_31_1]] …슬픔. 누군가의 죽음을 마주하며 제가 느껴야 했던, 그럼에도 애써 무던해지려 했던 감정.\n하하, 큰일이네요. 이제 여러분의 죽음이 너무도… 가슴 아프게 다가와요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_dead_31_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Sorrow. Something I'm well acquainted with, but... tried to grow numb to it nevertheless.\nHa ha, this isn't good. I can feel your deaths so... excruciatingly.
   PL: …Smutek. Uczucie, które musiałem czuć wobec czyjejś śmierci, a które mimo to starałem się w sobie stępić.\nHa, ha, niedobrze. Wasza śmierć zaczyna mnie teraz… tak bardzo boleć.
985. [Kwestia komentatora (Hong Lu) [announcer_enemy_adv_31_1]] 이런 무력한 상황에서… 저는 항상 눈을 돌리고 무상히 미소 지었어요. 하지만… 이젠 그러지 않아도 되는 거니까요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_adv_31_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Whenever something like this would happen, I would turn away and smile so thoughtlessly.\nBut... I don't have to do that anymore.
   PL: W takich bezsilnych chwilach… zawsze odwracałem wzrok i uśmiechałem się obojętnie.\nAle… teraz już nie muszę.
986. [Kwestia komentatora (Hong Lu) [announcer_ally_adv_31_1]] 기쁨이란 건, 이런 사소한 일에도 슬며시 따라오나 봐요.\n후후… 모두가 노력한 덕분에 업무가 일찍 끝날 것 같은 지금처럼 말이에요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_adv_31_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Happiness can come from small things too, I guess.\nFuhu... we're about to head home early, thanks to everyone's hard work.
   PL: Radość chyba przychodzi po cichu nawet za takimi drobiazgami.\nHi, hi… Tak jak teraz, kiedy dzięki wysiłkom wszystkich praca skończy się wcześniej.
987. [Kwestia komentatora (Hong Lu) [announcer_ally_advex_31_1]] 이토록 어려운 순간에도 단테 님은 늘 그다음을 이야기하시네요… 아. 싫은 게 아니에요. 오히려 그 따스한 말 한마디가… 저는 너무나 기쁘답니다.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_advex_31_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dante keeps talking about what comes next, even in dire situations like these...\nOh, I don't dislike it. I... I'm always happy to hear the warmth in your every word.
   PL: Nawet w tak trudnej chwili zawsze mówi pan o tym, co będzie potem, panie Dante…\nAch. Nie, to mi nie przeszkadza. Przeciwnie, każde ciepłe słowo… bardzo mnie cieszy.
988. [Kwestia komentatora (Hong Lu) [announcer_danger_31_1]] 천천히 생각하셔도 괜찮아요. 긴박한 상황처럼 보여도, 침착하게 상황을 읽어내면… 분명 답이 나올 테니까요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_danger_31_1].dlg
   limit: do 160 znaków
   EN: It's okay to think about this slowly. It might look urgent, but... the answer will come once we consider this carefully.
   PL: Może pan spokojnie pomyśleć. Choć sytuacja wydaje się nagląca, jeśli odczyta się ją na spokojnie… odpowiedź na pewno się znajdzie.
989. [Kwestia komentatora (Hong Lu) [announcer_enemy_specialskill_31_1]] 준비되셨나요, 단테 님? 곧 무시무시한 공격이 저희에게 쏟아질 거예요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_specialskill_31_1].dlg
   limit: do 120 znaków
   EN: Are you ready, Dante? A terrible strike will hit us soon.
   PL: Gotów, panie Dante? Zaraz spadnie na nas straszliwy atak.
990. [Kwestia komentatora (Hong Lu) [announcer_enemy_specialgimmick_31_1]] 우와~ 저건 어떻게 하는 걸까요? 역시 홍원 바깥은… 신기한 것들로 가득 차 있네요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_specialgimmick_31_1].dlg
   limit: do 140 znaków
   EN: Wowzers~ I wonder how they're doing that? There are so many interesting things out here... outside Hongyuan.
   PL: Ojej~ Jak oni to robią? Jednak poza Hongyuan… świat jest pełen niezwykłości.
991. [Kwestia komentatora (Hong Lu) [announcer_advatk_physical_31_1]] 아하! 여기선 이런 공격이 잘 먹히는군요?
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_advatk_physical_31_1].dlg
   limit: do 120 znaków
   EN: Aha! So this kind of attack works well here, huh?
   PL: Aha! Tutaj taki atak dobrze działa?
992. [Kwestia komentatora (Hong Lu) [announcer_disadvatk_physical_31_1]] 괜찮아요, 단테 님. 이럴 때도 있는 법이죠.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_disadvatk_physical_31_1].dlg
   limit: do 120 znaków
   EN: That's okay, Dante. We can't always win.
   PL: Nic nie szkodzi, panie Dante. Tak też bywa.
993. [Kwestia komentatora (Hong Lu) [announcer_advatk_attr_31_1]] 단테 님은 매번 기발한 발상을 떠올리시네요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_advatk_attr_31_1].dlg
   limit: do 120 znaków
   EN: You always come up with such novel ideas, Dante.
   PL: Zawsze wpada pan na takie pomysłowe rozwiązania, panie Dante.
994. [Kwestia komentatora (Hong Lu) [announcer_disadvatk_attr_31_1]] 앗! 방금은 실수였던 거죠?
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_disadvatk_attr_31_1].dlg
   limit: do 120 znaków
   EN: Oops! That was a mistake, right?
   PL: Ojej! To była pomyłka, prawda?
995. [Kwestia komentatora (Hong Lu) [announcer_enemy_specialbuff_31_1]] 재갈을 처음 쥔 형, 누나들이랑 비슷한 느낌이네요.\n그러니까… 어디가 비슷하냐면… 아! 힘을 얻은 분들 특유의 분위기가 똑 닮았답니다.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_specialbuff_31_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They're kinda like my older siblings who held the leashes for the first time.\nWhat I mean to say is that... ah! They're acting like people who know they just gained power.
   PL: Przypominają moich starszych braci i siostry, gdy pierwszy raz chwycili za cugle.\nTo znaczy… w czym podobni… Ach! Mają tę samą aurę ludzi, którzy właśnie dostali władzę.
996. [Kwestia komentatora (Hong Lu) [announcer_enemy_specialdebuff_31_1]] 음. 저분은 어디 아프신 걸까요? 아까랑 다르게 기운이 없어 보여요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_specialdebuff_31_1].dlg
   limit: do 130 znaków
   EN: Hm. I wonder if they're sick? They look kind of out of sorts, compared to how they were earlier.
   PL: Hm. Czy tamten jest chory? W przeciwieństwie do wcześniej wygląda na osłabionego.
997. [Kwestia komentatora (Hong Lu) [announcer_ally_specialbuff_31_1]] 저희에게도 이런 힘을 베풀어주다니… 마음씨가 넓은 분이실까요?\n하하, 실수로 주셨더라도 상관없어요. 한 번 베푼 이상, 낙장불입이랍니다~
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_specialbuff_31_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Giving us all this power... I wonder if they're just that generous?\nHa ha, it doesn't matter if it was a mistake. Can't take a tile back once it's been discarded~
   PL: Że też użyczyli i nam takiej mocy… Czyżby mieli tak szczodre serce?\nHa, ha, nawet jeśli to z pomyłki, nic nie szkodzi. Raz wyłożonej karty się nie cofa~
998. [Kwestia komentatora (Hong Lu) [announcer_ally_specialdebuff_31_1]] 와~ 다들 몸에 신기한 걸 두르셨네요~
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_ally_specialdebuff_31_1].dlg
   limit: do 120 znaków
   EN: Wow~ You're all shimmering with an interesting power~!
   PL: Ojej~ Wszyscy macie na sobie coś niezwykłego~
999. [Kwestia komentatora (Hong Lu) [announcer_enemy_destroy_31_1]] 단테 님. 저분이 방금 굉장히 중요한 걸 잃으셨어요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_destroy_31_1].dlg
   limit: do 120 znaków
   EN: Dante, they just lost something very, very important.
   PL: Panie Dante. Tamten właśnie stracił coś bardzo ważnego.
1000. [Kwestia komentatora (Hong Lu) [announcer_enemy_destroy_31_2]] 간혹 큰 충격을 받으면 환으로 인해 돋아난 부위가 떨어지는 걸 본 적 있어요.\n저분도 한쪽이 무너져 내린 이상… 그 전만큼의 힘을 쓰긴 어려울 테죠.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_enemy_destroy_31_2].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sometimes, with strong enough shocks, even parts regrown using the Boluses can fall off.\nThey won't be operating at full power... with that part torn off.
   PL: Widziałem czasem, jak przy mocnym wstrząsie odpadają części wyrosłe dzięki pigułkom.\nSkoro i jemu jedna strona się zawaliła… trudno mu będzie używać takiej siły jak przedtem.
1001. [Kwestia komentatora (Hong Lu) [announcer_round_takebigdmg_31_1]] 이건… 치명상이네요. 전투가 끝난 뒤 시계를 돌려주시지 않으면, 치료가 어렵겠어요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_round_takebigdmg_31_1].dlg
   limit: do 120 znaków
   EN: This is... fatal. They won't recover fully without you turning the clock once combat ends.
   PL: To… śmiertelna rana. Jeśli po walce nie cofnie pan czasu, trudno będzie to wyleczyć.
1002. [Kwestia komentatora (Hong Lu) [announcer_round_takebigdmg_31_2]] 그렇네요. 분노라는 건… 이런 감정이었죠. 마음 깊은 곳에서 타올라, 불길처럼 번져나가는…\n아직 드러내는 건 서툴지만, 놓아버려선 안 되겠죠. 언젠가 맞서야 할 때 물러서지 않으려면요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_round_takebigdmg_31_2].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I see. This is... what <i>wrath </i>feels like. Burning from the pit of your stomach, spreading like wildfire...\nI'm still getting used to expressing this feeling but I'm not going to let it extinguish. So that I won't surrender when the time comes for me to take a stand.
   PL: No tak. Gniew… to właśnie takie uczucie. Rozpala się głęboko w sercu i rozprzestrzenia jak płomień…\nJeszcze nie umiem go okazywać, ale nie wolno mi go puścić. Żebym nie ustąpił, kiedy przyjdzie chwila, by się postawić.
1003. [Kwestia komentatora (Hong Lu) [announcer_round_givebigdmg_31_1]] 다들… 첫 여정을 시작했을 때보다 정말 강해지셨네요.\n매일 보아왔는데도 지금은… 감회가 새로워요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_round_givebigdmg_31_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Everyone's grown... so much stronger since we started our adventure together.\nThough I've met them many times in the past, it still feels so... new.
   PL: Wszyscy… naprawdę stali się o wiele silniejsi od początku naszej pierwszej podróży.\nWidzę ich co dzień, a i tak teraz… wzrusza mnie to na nowo.
1004. [Kwestia komentatora (Hong Lu) [announcer_round_givebigdmg_31_2]] 그만둘 생각이 없어 보이네요. …저분이 포기하지 않는 건 악에 받친 고집 때문일까요? 아니면 차마 내려놓을 수 없는 자신만의 이유 때문일까요?
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_round_givebigdmg_31_2].dlg
   limit: do 180 znaków
   EN: They're not going to give up. ... I wonder if it's simple doggedness or... if it's because there's something they're refusing to let go?
   PL: Chyba nie zamierza przestać. …Czy nie poddaje się z zaciętego uporu? A może ma swój powód, którego nie potrafi porzucić?
1005. [Kwestia komentatora (Hong Lu) [announcer_multikillenemy_31_1]] 와~ 봤어요, 단테 님? 돌아오면 칭찬을 잔뜩 해주셔야겠는걸요~
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_multikillenemy_31_1].dlg
   limit: do 120 znaków
   EN: Wooow~ Did you see that, Dante? You should compliment them when they come back~
   PL: Ojej~ Widział pan, panie Dante? Jak wrócą, trzeba ich będzie mocno pochwalić~
1006. [Kwestia komentatora (Hong Lu) [announcer_equip_31_1]] 여러분이 하나둘 모아온 꽃잎처럼, 시간도 차곡차곡 쌓여가더니… 후후. 이 즐거운 기회가 제게도 찾아왔네요.
   źródło: BattleAnnouncerDlg/Announcer_Honglu_31.json :: dataList[id=announcer_equip_31_1].dlg
   limit: do 150 znaków
   EN: As time went by, like the petals you have all gathered... Hehe, this wonderful opportunity has come for me as well.
   PL: Jak płatki, które zbieraliście jeden po drugim, czas też się powoli nawarstwiał… Hi, hi. I mnie trafiła się ta radosna okazja.

## Komentator bitwy [32]: Magical Girl (The Queen of Hatred) (마법소녀 (증오의 여왕))
- ID komentatora: `32` · pliki kwestii: BattleAnnouncerDlg/Announcer_Magical_32.json

1007. [Komentator [32] — nazwa] 마법소녀 (증오의 여왕)
   źródło: Announcer.json :: dataList[id=32].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Magical Girl\n(The Queen of Hatred)
   PL: Magiczna Dziewczyna (Królowa Nienawiści)
1008. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_cheer_32_1]] 오늘도 정의로운 날이 될 수 있도록 힘내자! 다 함께~ 아르카나… 비트!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_cheer_32_1].dlg
   limit: do 120 znaków
   EN: Let's make this another day of carrying out justice! All together now~ <i>Arcana... Beats!</i>
   PL: Niech dziś też będzie dzień sprawiedliwości, do dzieła! Wszyscy razem~ Arcana… Beat!
1009. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_cheer_32_2]] 메이저… 음, 아냐. 마이너 아르카나 정도겠지? 조심해, 마이너라고 해도 생각보다 강할 수 있으니까. 내가 응원해 줄게!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_cheer_32_2].dlg
   limit: do 200 znaków
   EN: Major... hm, no. They're about as strong as Minor Arcana, I think? Still, watch out. Even Minor Arcana can be stronger than expected. I'll cheer you on!
   PL: Major… hm, nie. To chyba najwyżej Minor Arcana? Uważajcie, nawet Minor bywają silniejsze, niż się wydaje. Będę wam kibicować!
1010. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_specialcheer_32_1]] 잠깐만! 이대로 가면 아르카나들이 너희를 침식하게 될 거야… 우선 도망쳐! 내가… 아, 아니… 으, 이럴 때 내가 할 수 있는 게 없단 말이야…?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_specialcheer_32_1].dlg
   limit: do 190 znaków
   EN: Wait! You'll all be corroded by Arcana at this rate... That's it, get out of here! I'll— I-I mean... Nngh, is there really nothing I can do here...?
   PL: Czekajcie! Jak tak dalej pójdzie, Arcana was skorodują… Najpierw uciekajcie! Ja… a, nie… Ugh, naprawdę nic nie mogę w takiej chwili zrobić…?
1011. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_specialcheer_32_2]] 으… 상황이 좋지 않은 건 사실이야. 하지만, 포기하지만 않으면 결국 악은 정의에게 지기 마련이니까…!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_specialcheer_32_2].dlg
   limit: do 170 znaków
   EN: Ngh... I won't lie, this isn't looking good. But justice will triumph over evil no matter what, so long as you don't give up...!
   PL: Ugh… To prawda, że sytuacja nie jest dobra. Ale jeśli tylko się nie poddacie, zło w końcu zawsze przegrywa ze sprawiedliwością…!
1012. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_break_32_1]] 역시, 이 정도쯤이야! 이런 악당들은 쉽게 물리칠 수 있다구!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_break_32_1].dlg
   limit: do 120 znaków
   EN: I knew you had it in you! Defeating these villains'll be easy-peasy!
   PL: No pewnie, to dla was pestka! Takich złoczyńców łatwo pokonać!
1013. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_break_32_1]] 으… 저대로 두면 아르카나들에게 당할 거야… 동료라면 어서 저 친구를 보살펴 줘!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_break_32_1].dlg
   limit: do 120 znaków
   EN: No... The Arcana'll get them at this rate... As their friend, you have to protect them!
   PL: Ugh… Jak go tak zostawicie, Arcana go dopadną… Jesteście przyjaciółmi, więc szybko się nim zajmijcie!
1014. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_killenemy_32_1]] 정말 잘했어! 응? 악당들을 죽여야지만 정의가 존재할 수 있는 법인데, 불쌍하게 느낄 필요는 없지 않아?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_killenemy_32_1].dlg
   limit: do 170 znaków
   EN: Awesome work! Huh? What do you mean? You can't serve justice without killing villains, right? There's no need to mope over them.
   PL: Super robota! Hę? Sprawiedliwość może istnieć tylko wtedy, gdy zabija się złoczyńców, więc nie ma co się nad nimi litować, nie?
1015. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_dead_32_1]] 또, 또 먹혀버렸어… 이렇게 노력하고 있는데… 왜 항상 이렇게 되어버리는 거야?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_dead_32_1].dlg
   limit: do 120 znaków
   EN: C-consumed again... but I've been trying so hard... Why does this keep happening?
   PL: Z-znowu kogoś pożarło… A tak się staram… Czemu zawsze tak się kończy?
1016. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_adv_32_1]] 도망치지 않으면… 분명히 정의는 승리하는 것 아니었어? 나도… 결국 다른 사람들이랑 똑같았던 거야? 이러면… 내가… 무슨 쓸모… 야?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_adv_32_1].dlg
   limit: do 220 znaków
   EN: But... I thought justice was supposed to prevail as long as we never ran away...? I'm... just like anyone else in the end, is that it? Then... just what use... am I...?
   PL: Jeśli się nie ucieka… to sprawiedliwość na pewno zwycięża, prawda? Czy ja… jednak jestem taka sama jak inni? To w takim razie… na co ja… się przydam?
1017. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_adv_32_1]] 후훗, 분명하네! 압도적인 사랑의 힘으로 아르카나들은 전부 정화될 거야! 역시, 내가 엄~청 도움이 됐지?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_adv_32_1].dlg
   limit: do 200 znaków
   EN: Heh heh, it's now clear as day that the Arcana will all be purified with the overwhelming power of love! C'mon, I've been a huge help to you, haven't I?
   PL: Hi, hi, jasna sprawa! Przytłaczająca moc miłości oczyści wszystkie Arcana! Strasznie wam pomogłam, co?
1018. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_advex_32_1]] 후우우… 정말 위험했어. 결국 해내지 못하면 어떡하나 싶었는데… 그래도, 모두가 힘을 모아줘서 여기까지 올 수 있었던 거야. 모두들, 너무 고마워!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_advex_32_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Phewie... that was close. For a second, I was worried we might not make it...\nBut we powered through it, all together as one! Thanks a bunch, everyone!
   PL: Fiuuu… Było naprawdę groźnie. Bałam się, że w końcu nam się nie uda…\nAle dotarliśmy aż tutaj, bo wszyscy połączyli siły. Wszystkim wielkie dzięki!
1019. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_danger_32_1]] 이제, 저 아르카나들의 마지막 스프레드만이 남았어. 지금까진 버텨왔지만 꼭 운명은 마지막에 장난을 치는 법이니까. 끝까지 힘내자구!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_danger_32_1].dlg
   limit: do 220 znaków
   EN: The Arcana are down to their final Spread. We've managed okay so far, but destiny likes to be fickle at the last minute... Let's stay on top of our game 'til the end!
   PL: Teraz został już tylko ostatni Spread tych Arcana. Do tej pory się trzymaliśmy, ale los zawsze płata figle na samym końcu. Walczmy do ostatka!
1020. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_specialskill_32_1]] 등급이 오르고 있어… 설마, 메이저 아르카나였던 거야? 내 감이 알려주고 있어, 저 공격은 위험해…!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_specialskill_32_1].dlg
   limit: do 170 znaków
   EN: The levels are rising... No way, were they Major Arcana all along? I can feel it, that next attack's going to be devastating...!
   PL: Poziom rośnie… Czyżby to były Major Arcana? Czuję to, ten atak jest groźny…!
1021. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_specialgimmick_32_1]] 으읏… 나는 다른 선배들처럼 복잡한 생각은 잘 못하니까, 이럴 때 도움은 안 되지만… 저럴 때 선배였다면, 지금까지 싸우면서 얻은 힌트로 해결 방법을 찾아냈을 거야. 너희도 천천히 되짚어 보면 어떨까?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_specialgimmick_32_1].dlg
   limit: do 320 znaków
   EN: Nngh... I'm not good at complicated stuff like my senpais, so I can't really offer you much help here, but... I know that they would've tried to figure out a solution by reviewing the hints they found. Maybe that's what you guys should be doing?
   PL: Ugh… Nie umiem tak skomplikowanie myśleć jak starsze koleżanki, więc w takiej chwili się nie przydam… ale one na waszym miejscu znalazłyby rozwiązanie po wskazówkach zebranych w walce. Może spokojnie wszystko przemyślicie?
1022. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_advatk_physical_32_1]] 해냈구나? 흐흥~ 나라도 그랬을 거야!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_advatk_physical_32_1].dlg
   limit: do 120 znaków
   EN: You did it! Hehe~ I would've done the same!
   PL: Udało się? Hi, hi~ Ja też bym tak zrobiła!
1023. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_disadvatk_physical_32_1]] 음… 별로 효과적이지 않은 것 같은데… 사랑의 힘이 부족한 걸지도?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_disadvatk_physical_32_1].dlg
   limit: do 120 znaków
   EN: Mm... I don't think that works... Maybe you just need more power of love?
   PL: Hm… To chyba nie bardzo działa… Może brakuje wam mocy miłości?
1024. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_advatk_attr_32_1]] 운명의 기운이 공명하는 것 같아! 그 공격을 선택한 건 좋았던 것 같네!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_advatk_attr_32_1].dlg
   limit: do 120 znaków
   EN: I can feel destiny calling! You chose the right kind of attack for sure!
   PL: Energia losu chyba rezonuje! Dobrze wybraliście atak!
1025. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_disadvatk_attr_32_1]] 어라… 라? 아무 반응이 없는 것 같은데… 으, 선배가 있었다면 물어봤을 텐데. 이, 일단 잘 모르겠으니까 좀 더 힘 줘서 해볼까?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_disadvatk_attr_32_1].dlg
   limit: do 220 znaków
   EN: Eh...? I... dunno if that did anything...? Ugh, if only my senpais were here to help us out! I-I don't know what went wrong there, but... maybe try hitting it harder?
   PL: Hę… hę? Chyba nie ma żadnej reakcji… Ugh, gdyby były tu starsze koleżanki, zapytałabym. N-na razie nie wiem, więc może spróbujecie mocniej?
1026. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_specialbuff_32_1]] 저건… 아르카나의 스프레드에 분명 강한 암시가 걸린 걸 거야. 조심해야 해!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_specialbuff_32_1].dlg
   limit: do 120 znaków
   EN: That Arcana Spread must be enchanted by a powerful suggestion. Watch out!
   PL: To… na Spread tych Arcana na pewno rzucono silną sugestię. Trzeba uważać!
1027. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_specialdebuff_32_1]] 역방향…? 그래, 분명해. 악당들도 생각지 못한 상황일 거야. 기회는 지금!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_specialdebuff_32_1].dlg
   limit: do 140 znaków
   EN: Reversed...? That must be it. I doubt the villains expected this situation, either. Now's your chance!
   PL: Odwrócona…? Tak, na pewno. Złoczyńcy też się tego nie spodziewali. Teraz jest okazja!
1028. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_specialbuff_32_1]] 느껴졌어? 내가 너희를 위해서 주문을 외웠는데… 응! 잘 걸린 것 같아. 자, 지금 싸워보는 거야!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_specialbuff_32_1].dlg
   limit: do 160 znaków
   EN: Do you feel that? I just chanted a magic spell to help everyone out... Ah! Looks like it's working. Let's get fighting!
   PL: Czujecie? Rzuciłam dla was zaklęcie… Tak! Chyba zadziałało. No, do walki!
1029. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_ally_specialdebuff_32_1]] 무슨… 일이야? 너희 표정이 어두운데… 설마, 싸우고… 그런 건 아니지? 안 돼, 친구끼리 싸우면…
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_ally_specialdebuff_32_1].dlg
   limit: do 200 znaków
   EN: What's... happening? You're all looking kinda down... Don't tell me you're fighting amongst each other or something...? No, friends shouldn't fight...
   PL: Co… się dzieje? Macie takie ponure miny… Chyba się nie… pokłóciliście? Nie wolno, przyjaciele się nie kłócą…
1030. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_destroy_32_1]] 핵심적인 스프레드에 있던 아르카나를 부쉈어! 이제 서서히 힘을 잃어갈 거야… 좋았어!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_destroy_32_1].dlg
   limit: do 120 znaków
   EN: You destroyed the Arcanum central to the Spread! It'll start growing weaker now... nice!
   PL: Zniszczyliście Arcanum ze środka Spreadu! Teraz będzie powoli tracić moc… Super!
1031. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_enemy_destroy_32_2]] 너희가 아까 망가뜨린 덕분에 악당들이 힘을 잃었어! 이제 총공세야! 자, 사랑과 정의의 이름으로…!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_enemy_destroy_32_2].dlg
   limit: do 180 znaków
   EN: You've put the villains on their back foot by breaking that part! Time for an all-out attack! Let's go, in the name of love and justice...!
   PL: Dzięki temu, co przed chwilą rozbiliście, złoczyńcy stracili siły! Teraz pełna ofensywa! No to, w imię miłości i sprawiedliwości…!
1032. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_round_takebigdmg_32_1]] 으윽… 괜… 찮아? 방금 공간이 뒤흔들리고… 그 공격을… 맞았구나? 하… 아, 아니야! 다시 힘내서 가보자!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_round_takebigdmg_32_1].dlg
   limit: do 190 znaków
   EN: Nngh... Are... you okay? That attack seemed to shake the very space— It hit you? Haah... I-it's nothing! Let's keep our heads high and push on!
   PL: Ugh… Wszystko… w porządku? Przestrzeń przed chwilą się zatrzęsła… i ten atak… was trafił? Ha… N-nie, nic! Głowa do góry, dalej!
1033. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_round_takebigdmg_32_2]] 생각했던 것보다 아르카나들의 저항이 거세지만… 강한 악당을 처치하는 게 우리 마법소녀들의 숙명이니까! 기운 내!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_round_takebigdmg_32_2].dlg
   limit: do 180 znaków
   EN: The Arcana are much fiercer than I expected, but... it's the Magical Girls' destiny to struggle against overwhelming villains! Cheer up!
   PL: Arcana stawiają większy opór, niż myślałam… ale pokonywanie silnych złoczyńców to przeznaczenie nas, magicznych dziewczyn! Głowa do góry!
1034. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_round_givebigdmg_32_1]] 방금 멋졌어! 너희들의 사랑의 힘이, 빛의 힘이! 저 어둡고 악한 아르카나들을 뒤흔들었어! 이대로면 승리도 시간 문제겠지!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_round_givebigdmg_32_1].dlg
   limit: do 180 znaków
   EN: That was fantastic! Your power of love and light triumphed over the evil Arcana of darkness! Victory's only just a matter of time, now!
   PL: Ale było super! Wasza moc miłości, moc światła! Wstrząsnęła tymi mrocznymi, złymi Arcana! Tak dalej, a zwycięstwo to kwestia czasu!
1035. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_round_givebigdmg_32_2]] 있잖아? 사실, 마법소녀들은 항상 인력난에 시달리거든… 너희, 만 괜찮다면 혹시 우리를 도와서… 아, 아냐. 그건 '선택'의 순간이 필요하니까. 내가 정할 순 없겠네… 음, 아쉽다, 그치!
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_round_givebigdmg_32_2].dlg
   limit: do 290 znaków
   EN: You know, we Magical Girls are always hurting for more people, so... if it's alright with you, can you help us... Ah, never mind. That can't happen without 'the choosing', so it's not up to me... Um, that's too bad, right?
   PL: Wiecie co? Magicznym dziewczynom zawsze brakuje rąk do pracy… Jeśli tylko wy chcecie, to może pomoglibyście nam… A, nie. Do tego trzeba chwili “wybrania”. Ja o tym nie decyduję… Hm, szkoda, nie?
1036. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_multikillenemy_32_1]] 후훗, 내 아르카나 슬레이브 정도의 수준인걸? 한번에 악당들을 휩쓰는 공격은 역시 필살기에 걸맞지? 멋졌어! 나도 저럴 땐 멋져 보이려나?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_multikillenemy_32_1].dlg
   limit: do 270 znaków
   EN: Hehe, that was almost as strong as my Arcana Slave! A super strong attack destroying multiple villains at once... now that's an ultimate move right there, awesome! I wonder if I look just as cool when I do that?
   PL: Hi, hi, to prawie poziom mojego Arcana Slave! Atak, który zmiata złoczyńców za jednym zamachem, pasuje na cios specjalny, co? Super! Czy ja też tak fajnie wtedy wyglądam?
1037. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_battle_win_32_1]] 자~ 악당 퇴치~ 성공! 오늘도 정말 멋진 활약이었어! 내일도 꼭 불러주기야? 후후, 세상이 평화로워지는 건 기쁜 거야. 음~ 근데, 내일도 지금처럼 조용하려나?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_battle_win_32_1].dlg
   limit: do 320 znaków
   EN: Another villain~ Vanquished! Another day of impressive showings, everyone! Promise to call me tomorrow too, okay? Fuhu, it's such a nice feeling to see the world become a more peaceful place. Hmm~ I wonder if it'll be quiet like this tomorrow, too?
   PL: No to~ złoczyńcy~ pokonani! Dziś też był wspaniały popis! Jutro też mnie zawołacie, obiecujecie? Hi, hi, to miłe, kiedy na świecie robi się spokojnie. Hm~ Ale czy jutro też będzie tak cicho?
1038. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_battle_defeat_32_1]] 아르카나를 처리하지 못한 나는 쓸모없는 존재야… 아니, 어쩌면… 내가… 선택 받은 내가 아니었어서…? 내가 나섰더라면…
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_battle_defeat_32_1].dlg
   limit: do 240 znaków
   EN: I'm so useless, I can't even take care of these Arcana... No, maybe... maybe it's because it wasn't— Maybe it's because I, the chosen one, wasn't there...? If only I'd been there...
   PL: Nie poradziłam sobie z Arcana, jestem do niczego… Nie, może… to dlatego, że to nie ja… nie ja, ta wybrana…? Gdybym to ja tam była…
1039. [Kwestia komentatora (Magical Girl (The Queen of Hatred)) [announcer_equip_32_1]] 사랑과 정의의 이름으로~ 지금 이곳에 등장! 아르카나들을 처리하는 거라면, 나도 도울게! 정의로운 힘은 합칠수록 강해지는 거니까! 잘 부탁해?
   źródło: BattleAnnouncerDlg/Announcer_Magical_32.json :: dataList[id=announcer_equip_32_1].dlg
   limit: do 260 znaków
   EN: In the name of Love and Justice~ Here comes Magical Girl! If you need help taking care of Arcana, I'm right here! The power of Justice can only grow stronger the more we work together! Let's do this!
   PL: W imię Miłości i Sprawiedliwości~ Oto jestem! Jeśli chodzi o rozprawienie się z Arcana, też pomogę! Bo moc sprawiedliwości rośnie, im więcej się jej łączy! Liczę na was!

## Komentator bitwy [33]: Tiphereth (티페리트)
- ID komentatora: `33` · pliki kwestii: BattleAnnouncerDlg/Announcer_Tiphereth_33.json

1040. [Komentator [33] — nazwa] 티페리트
   źródło: Announcer.json :: dataList[id=33].name
   limit: do 40 znaków
   EN: Tiphereth
   PL: Tiphereth
1041. [Kwestia komentatora (Tiphereth) [announcer_cheer_33_1]] 중앙 본부에서 전파할게. 지금부터 제압 임무를 시작할 거야. 언제나 하는 일이지만, 항상 꼼꼼하게 하라고. 최선을 다할 거라고 믿어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_cheer_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Central Command speaking.\n- Commencing suppression now. I know we do this all the time, but don't forget to stay on your toes.\n- I know you'll all do your best.
   PL: - Tu Centrala, przekazuję.\n- Zaczynamy tłumienie. Robimy to co dzień, ale macie się przykładać, jasne?\n- Wierzę, że dacie z siebie wszystko.
1042. [Kwestia komentatora (Tiphereth) [announcer_cheer_33_2]] 너희는 잘 해낼 거야. 언제나 그랬듯이. 실패할 수도 있겠지. 언제나 그랬듯이.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_cheer_33_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I know you'll all do fine. You always do.\n- And you could fail too. Like you always do.
   PL: - Poradzicie sobie. Jak zawsze.\n- Możecie też zawalić. Jak zawsze.
1043. [Kwestia komentatora (Tiphereth) [announcer_specialcheer_33_1]] 지금 제정신이야? 직원들 상태가 저 꼴이 될 때까지 뭘 명령한 거야? 지속적인 위협에 직원들을 계속 노출시키는 건 좋은 생각이 아닌 것 같아.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_specialcheer_33_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Are you insane? Look at your employees, just what kind of orders have you been giving them?\n- I think it's a bad idea to repeatedly expose your employees to constant danger.
   PL: - Odbiło ci? Coś ty rozkazał, że pracownicy są w takim stanie?\n- Ciągłe wystawianie pracowników na zagrożenie to chyba nie jest dobry pomysł.
1044. [Kwestia komentatora (Tiphereth) [announcer_specialcheer_33_2]] 하… 어쩌겠어? 당장 직원들을 물릴 수도 없는데. 피해를 최소화하면서 제압을 끝낼 방법을 찾아보자.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_specialcheer_33_2].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Sigh... what can you do? It's not like you can order them to retreat now.\n- Let's try to find a way to minimize damage before we finish the suppression.
   PL: - Ech… Co zrobisz? Nie da się teraz wycofać pracowników.\n- Poszukajmy sposobu, żeby skończyć tłumienie przy jak najmniejszych stratach.
1045. [Kwestia komentatora (Tiphereth) [announcer_enemy_break_33_1]] 잘됐네. 이제 제압 작업을 하기 더 수월해지겠어. 기회를 놓치는 바보 같은 짓은 하지 않겠지?
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_break_33_1].dlg
   limit: do 170 znaków
   EN: Nice. That'll make it easier to suppress this entity. You wouldn't do something stupid like throwing this opportunity away, right?
   PL: Dobrze. Teraz tłumienie pójdzie łatwiej. Chyba nie zrobisz czegoś tak głupiego jak przegapienie okazji?
1046. [Kwestia komentatora (Tiphereth) [announcer_ally_break_33_1]] 직원 하나의 상태가 그다지 좋지 않아 보여, 얼른 신경 써준다면 다시 좋아질 수 있을 거야.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_break_33_1].dlg
   limit: do 130 znaków
   EN: An employee seems to be unwell. You still have time to salvage them if you pay attention right now.
   PL: Jeden pracownik nie wygląda najlepiej. Jeśli szybko się nim zajmiesz, jeszcze dojdzie do siebie.
1047. [Kwestia komentatora (Tiphereth) [announcer_killenemy_33_1]] 한고비를 넘긴 것 같아. 믿었던 대로 너흰 잘해주고 있어. 방금 칭찬 들었지? 두 번은 필요 없다고 생각해. 아직 끝난 것도 아니니까.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_killenemy_33_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That's one hurdle cleared. You're doing well, just like I thought you would.\n- You heard that, right? That's your daily dose of compliments. Besides, the fight's not over.
   PL: - Najgorsze chyba minęło. Spisujecie się tak, jak się spodziewałem.\n- Słyszeliście pochwałę? Drugiej nie będzie. Jeszcze się nie skończyło.
1048. [Kwestia komentatora (Tiphereth) [announcer_ally_dead_33_1]] 상층보다도 구제불능이네… 좀 더 신경 썼더라면 이런 일은 벌어지지 않았을 거야. 이런 장면을 볼 때마다 너무 안타까워.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_dead_33_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I didn't expect you to be worse than the Upper Sephirot... You could've saved them if you paid more attention.\n- Seeing such incidents makes me so sad.
   PL: - Jesteś beznadziejniejszy niż góra… Gdybyś bardziej uważał, nic takiego by się nie stało.\n- Za każdym razem, gdy to widzę, jest mi strasznie przykro.
1049. [Kwestia komentatora (Tiphereth) [announcer_enemy_adv_33_1]] …이럴 줄 알았어. 내가 한눈판 사이에 게으름이라도 피운 거지? 곧 세 번째 경보가 울릴지도 모르겠어. 돌이키긴… 어렵겠네. 널 믿은 내가 멍청한 거지… 티페리트의 말은 신경 쓰지 마. 지하로 도망쳐. 응, 그래야 해.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_adv_33_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... Had a feeling. You've been slacking off while I looked away, right?\n- The Third Warning'll go off soon. Turning this around might be a bit... difficult.\n- I was stupid for trusting you...\n- Don't listen to Tiphereth. Flee underground. Mhm, you have to.
   PL: - …Tak myślałam. Obijałeś się, jak tylko odwróciłam wzrok, co?\n- Zaraz może zawyć trzeci alarm. Odkręcić tego… już się nie da.\n- Byłam głupia, że ci zaufałam…\n- Nie przejmuj się tym, co mówi Tiphereth. Uciekaj do podziemi. Tak, musisz.
1050. [Kwestia komentatora (Tiphereth) [announcer_ally_adv_33_1]] 제압이 잘 진행되고 있어. 이대로면 큰 손실이 일어나기 전에 모든 게 안정화될 거야. 걱정할 필요가 없는 건 좋네. 잘했어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_adv_33_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Suppression's going well. You should be able to get everything back under control before suffering a big loss.\n- Glad we don't have to worry about that now. Good work.
   PL: - Tłumienie idzie dobrze. Tak dalej, a wszystko się ustabilizuje, zanim poniesiemy duże straty.\n- Dobrze, że nie trzeba się martwić. Dobra robota.
1051. [Kwestia komentatora (Tiphereth) [announcer_ally_advex_33_1]] …어떻게? 이번에도 분명히 끝장날 거라고 생각했는데… 잘 해낼 수 있을 거라고 했잖아. 믿은 만큼 해낸 거야. 아니, 나는… 저들은 포기하지 않고 최선을 다했어. 이게, 그 결과지 않겠어?
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_advex_33_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - ... How? I thought it was going to be another utter failure...\n- I said they'd do it. They're just repaying our faith with success.\n- No, I—\n- They kept trying and never gave up. And this is the result of that, right?
   PL: - …Jak? Byłam pewna, że tym razem to koniec…\n- Mówiłem, że dadzą radę. Spisali się tak, jak w nich wierzyliśmy.\n- Nie, ja…\n- Nie poddali się i dali z siebie wszystko. To chyba właśnie tego wynik?
1052. [Kwestia komentatora (Tiphereth) [announcer_danger_33_1]] 클리포트 카운터가 1만 남기고 있을 때의 기분이야. 그것도 격리실 세 개 이상… 너무 걱정할 필요는 없을 거야, 티페리트. 여기까지 끌고 온 만큼, 분명 마지막도 올바른 선택을 할 테니까.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_danger_33_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This is almost like having just one bar left on the Qliphoth Counter... for three separate containment units all at once...\n- Don't worry too much, Tiphereth. They've managed to lead us this far, so I'm sure they'll make the right decision at the end.
   PL: - Czuję się, jakby licznik Qliphoth stał na jedynce. I to w co najmniej trzech izolatkach naraz…\n- Nie martw się tak, Tiphereth. Skoro doprowadził nas aż tutaj, na koniec też na pewno dobrze wybierze.
1053. [Kwestia komentatora (Tiphereth) [announcer_enemy_specialskill_33_1]] 티페리트야. 전파할게. 이제 곧 어마어마한 공격이 덮칠 거야. 제압 개체에 대한 것만 잘 파악하고 있다면, 피해는 최소화할 수 있을 거야.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_specialskill_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Tiphereth here. Something extremely powerful is about to hit you.\n- You should be able to minimize the damage as long as you've read up on the suppression target.
   PL: - Tu Tiphereth, przekazuję. Zaraz uderzy potężny atak.\n- Jeśli dobrze znacie obiekt do stłumienia, straty będą minimalne.
1054. [Kwestia komentatora (Tiphereth) [announcer_enemy_specialgimmick_33_1]] 아… 저건 좀 복잡하네. 솔직하게 말할게. 나한테는 좀 어려워. 이건 너희가 해결 못해도 이해할게.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_specialgimmick_33_1].dlg
   limit: do 180 znaków
   EN: Ah... that actually looks kinda complicated. I'll be honest, this is kind of hard for me, too. I'll understand if you can't handle it.
   PL: Ach… To jest trochę skomplikowane. Powiem szczerze. Dla mnie to trudne. Zrozumiem, jeśli sobie nie poradzicie.
1055. [Kwestia komentatora (Tiphereth) [announcer_advatk_physical_33_1]] 응. 제압 개체에게 맞는 정상적인 공격이야. 잘했어. 티페리트? 당연한 걸 한 것 가지고 굳이 칭찬할 필요 없어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_advatk_physical_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Good. It was an appropriate attack for the suppression target at hand. Good work.\n- Tiphereth? You don't need to compliment them for doing the bare minimum.
   PL: - Tak. Prawidłowy atak na ten obiekt do stłumienia. Dobra robota.\n- Tiphereth? Nie trzeba ich chwalić za coś oczywistego.
1056. [Kwestia komentatora (Tiphereth) [announcer_disadvatk_physical_33_1]] 그런… 방식은, 적합하진 않을 것 같은데. 아냐, 티페리트. 생각해 봐. 어쩌면 의도적으로 내성인 부분을 건드렸을지도 몰라. 어느 멍청이가 모르고 저러겠어?
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_disadvatk_physical_33_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - That... doesn't seem like the appropriate approach.\n- No, Tiphereth. Think about it. Maybe they're attacking a part that's resistant to it on purpose. I mean, what kind of dumbass would do something like that?
   PL: - Taki… sposób chyba nie jest właściwy.\n- Nie, Tiphereth. Pomyśl. Może celowo uderzają w odporną część. Który głupek zrobiłby to niechcący?
1057. [Kwestia komentatora (Tiphereth) [announcer_advatk_attr_33_1]] 봐, 어렵지 않지? 이미 관찰 기록에 있는 유형대로만 공격하면 되잖아. 관찰 기록을 잘 읽은 것 같네. 훌륭했어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_advatk_attr_33_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - See? It's easy. Check the Observation Log, see what they're weak to, and attack them with it.\n- It seems that you've read the Observation Log. Good work.
   PL: - Widzisz, to nietrudne. Wystarczy atakować zgodnie z typem z dziennika obserwacji.\n- Chyba dobrze przeczytaliście dziennik obserwacji. Świetnie.
1058. [Kwestia komentatora (Tiphereth) [announcer_disadvatk_attr_33_1]] 눈은 똑바로 뜨고 있는 거 맞지? 상층병이 옮기라도 한 거 아냐? 괜찮아. 이제 그 유형은 다른 공격 방식을 취해야 한다는 걸 깨달았잖아. …하아. 다음에도 똑같이 해보기만 해.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_disadvatk_attr_33_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Do you even keep your eyes open? Did you catch the "Upper Layer Syndrome" or something?\n- It's okay. Now you know that a different kind of attack is needed for that type.\n- ... Haah. You better not make the same mistake again.
   PL: - Masz w ogóle otwarte oczy? Nie złapałeś czasem syndromu Górnej Warstwy?\n- Nic się nie stało. Teraz już wiecie, że na ten typ trzeba innego ataku.\n- …Haa. Spróbuj tylko zrobić to samo następnym razem.
1059. [Kwestia komentatora (Tiphereth) [announcer_enemy_specialbuff_33_1]] 뭐야…? 환상체라도 풀려났어? 갑자기 제압 개체가 더 강해졌잖아. 당장 우리한텐 그런 정보가 없어. 다른 세피라들에게도 물어볼게.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_specialbuff_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wha...? Did an Abnormality get freed or something? The suppression target got stronger.\n- We don't have access to that information. Let me ask the other Sephirot.
   PL: - Co jest…? Uciekła jakaś Anomalia? Obiekt do stłumienia nagle się wzmocnił.\n- Nie mamy teraz takich informacji. Zapytam innych Sephirot.
1060. [Kwestia komentatora (Tiphereth) [announcer_enemy_specialdebuff_33_1]] 응…? 탄환이라도 쐈나? 요전에 징계팀에서 클리포트 간섭 역장이라는 걸 연구했다고 했어. 그게 저런 효과던가… 아무튼, 확실히 제압하긴 편해졌네.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_specialdebuff_33_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hm...? Did they fire a bullet?\n- The Disciplinary Team recently studied the Qliphoth Intervention Field technology.\n- Is that what that does...? Well, whatever it was, it did the job.
   PL: - Hm…? Wystrzelili jakiś pocisk?\n- Niedawno Zespół Dyscyplinarny badał coś, co nazywa się polem interferencji Qliphoth.\n- Czy to tak działało… W każdym razie tłumienie na pewno jest łatwiejsze.
1061. [Kwestia komentatora (Tiphereth) [announcer_ally_specialbuff_33_1]] 다들 평소보다 의욕적이야. 이런 분위기는 흔치 않아서 설레이네. 쓸데없이 흥분 한 걸 수도 있지. 뭐, 나쁜 건 아니기도 하고.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_specialbuff_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Everyone's so much more motivated than usual. This is a rare mood here, so it's inspiring.\n- Maybe they're just excited over nothing. Not that it's a bad thing.
   PL: - Wszyscy są bardziej zmotywowani niż zwykle. Taki nastrój to rzadkość, aż się serce rwie.\n- Może się po prostu bez powodu podekscytowali. No, to też nic złego.
1062. [Kwestia komentatora (Tiphereth) [announcer_ally_specialdebuff_33_1]] 직원들 표정이 좋지 않네. 무슨 일 있었어, 티페리트? …난들 알겠어? 직원들 분위기가 안 좋은 건 뭐, 너무 흔한 일이잖아. 음… 그것도 그렇긴 하겠네.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_ally_specialdebuff_33_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The employees don't look too happy. Did something happen, Tiphereth?\n- ... How should I know? "Employees not looking too happy" is pretty much the average workday here.\n- Mm... that's true.
   PL: - Pracownicy nie mają dobrych min. Coś się stało, Tiphereth?\n- …A skąd mam wiedzieć? Zły nastrój wśród pracowników to przecież nic nowego.\n- Hm… W sumie racja.
1063. [Kwestia komentatora (Tiphereth) [announcer_enemy_destroy_33_1]] 완전히 두 조각 났네. 이제 제대로 움직이진 못할 거야. 우리도 두 조각이지만, 잘 움직이지 않아? 맞아, 그러네. 우리는 특이 케이스라고 해두자.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_destroy_33_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - They've chopped it into two pieces. It shouldn't be able to move around so easily anymore.\n- We're two pieces too, but we don't have any problem moving around. Right?\n- Right. Let's just say that we're the outliers.
   PL: - Rozpadł się na dwie części. Teraz nie będzie mógł się normalnie ruszać.\n- My też jesteśmy w dwóch częściach, a ruszamy się dobrze, nie?\n- No tak. Powiedzmy, że jesteśmy wyjątkiem.
1064. [Kwestia komentatora (Tiphereth) [announcer_enemy_destroy_33_2]] 너희들이 부숴놓은 제압 개체가 아직 복구되지 않고 있네. 왜 나쁜 짓이라도 한 것처럼 말하는 거니, 티페리트? 아니, 드러난 사실만 말했을 뿐이었어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_enemy_destroy_33_2].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The suppression target you destroyed still hasn't recovered.\n- Why are you saying that like it's a bad thing, Tiphereth?\n- I'm not. I'm just telling them what's happening.
   PL: - Obiekt do stłumienia, który rozbiliście, wciąż się nie odbudował.\n- Czemu mówisz to tak, jakby zrobili coś złego, Tiphereth?\n- Nie, mówię tylko, jak jest.
1065. [Kwestia komentatora (Tiphereth) [announcer_round_takebigdmg_33_1]] 정신 안 차릴 거야? 직원이 거의 반죽음 상태가 됐다고! …더 큰 사태로 번지기 전에 얼른 수습하는 게 좋겠어.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_round_takebigdmg_33_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wake up! One of the employees is almost dead!\n- Let's clean this up before it gets out of hand.
   PL: - Ocknij się wreszcie! Pracownik jest już ledwo żywy!\n- …Lepiej szybko to opanować, zanim zrobi się gorzej.
1066. [Kwestia komentatora (Tiphereth) [announcer_round_takebigdmg_33_2]] 네, 알겠어요. …티페리트, 재생로를 작동시켜 주신대. 그래, 알겠어. 자. 빨리 그 직원을 재생로가 있는 로비로 데려가. 빨리!
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_round_takebigdmg_33_2].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Okay, understood. ... Tiphereth, Regenerator usage has been approved.\n- Yeah, gotcha. Alright, take that employee to the lobby where the Regenerator is. Hurry!
   PL: - Tak, rozumiem. …Tiphereth, włączą regenerator.\n- Dobra, jasne. No już. Szybko zanieście tego pracownika do holu z regeneratorem. Szybko!
1067. [Kwestia komentatora (Tiphereth) [announcer_round_givebigdmg_33_1]] 제압 효과가 굉장히 좋았어. 기록적인 피해량인 것 같아.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_round_givebigdmg_33_1].dlg
   limit: do 120 znaków
   EN: Impressive Suppression effectiveness. I think that might have set a record.
   PL: Tłumienie poszło świetnie. To chyba rekordowe obrażenia.
1068. [Kwestia komentatora (Tiphereth) [announcer_round_givebigdmg_33_2]] 뭐야, 이 수치는… 아까 어떤 직원이 제압 개체에 한 번에 입힌 피해량이야. 잠깐… 진짜? 왜 부서 팀장을 안 달아 줬지?
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_round_givebigdmg_33_2].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - What are these numbers...?\n- The amount of damage one of the employees did to the suppression target with a single hit.\n- Wait, really? Why didn't they make that employee a Captain?
   PL: - Co to za liczby…\n- Tyle obrażeń jeden pracownik zadał obiektowi do stłumienia jednym ciosem.\n- Zaraz… serio? Czemu nie zrobili go kapitanem działu?
1069. [Kwestia komentatora (Tiphereth) [announcer_multikillenemy_33_1]] 제압 개체를 다수 처리했네. 오… 아무리 그래도 이런 건 칭찬을 할 수밖에 없겠어. 순조로워 보여서 무엇보다 다행이야. 이 넓은 중앙본부를 통제하려면, 이 정도 일솜씨는 당연한 거긴 하지만.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_multikillenemy_33_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Multiple suppression targets have been taken down.\n- Ooh... I must say, that was a job well done.\n- Looks like it's going well. What a relief.\n- Although that's the bare minimum for someone who wants to command the vast Central Command Team.
   PL: - Stłumiono kilka obiektów naraz.\n- Ooo… Nawet ja muszę za to pochwalić.\n- Najważniejsze, że idzie gładko.\n- Choć żeby zarządzać tak wielką Centralą, taka sprawność to przecież podstawa.
1070. [Kwestia komentatora (Tiphereth) [announcer_battle_win_33_1]] 이제야 회사가 정상으로 돌아갔네. 이번 제압은 끝이야. 너희들도 고생 많았어. 티페리트, 너도. 후… 언젠가 우리도 모든 게 끝날 때가 오면 좋겠네. 그때가 되면, 휴식을 기다리며 고향의 노래를 부르고 있겠지.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_battle_win_33_1].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Suppression complete. Things are finally back to normal here.\n- Good work, everyone. You too, Tiphereth.\n- Phew... I hope everything'll be over for us one day, too.\n- Then we'll be waiting for the respite to come, singing the song of our hometown.
   PL: - Firma wreszcie wróciła do normy. To tłumienie skończone.\n- Wszyscy się namęczyliście. Ty też, Tiphereth.\n- Uff… Oby i dla nas kiedyś wszystko się skończyło.\n- Wtedy będziemy czekać na odpoczynek i śpiewać piosenkę z rodzinnych stron.
1071. [Kwestia komentatora (Tiphereth) [announcer_battle_defeat_33_1]] 차라리 내가 직원들을 지휘해야 했어… 모두 전멸했잖아… 슬퍼하지 마. 다음에는 좋은 일이 생길 거야.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_battle_defeat_33_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - I should have commanded them… The Central Department... is no more...\n- Don't be sad. Something good will happen next time.
   PL: - Powinnam była sama dowodzić pracownikami… Wszyscy zginęli…\n- Nie smuć się. Następnym razem będzie lepiej.
1072. [Kwestia komentatora (Tiphereth) [announcer_equip_33_1]] 안녕, 나는 티페리트야! 반가워, 나도 티페리트야. 게으름 피우지 말고, 착실하게 제압에 임해. 물론, 잘하겠지만.
   źródło: BattleAnnouncerDlg/Announcer_Tiphereth_33.json :: dataList[id=announcer_equip_33_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heya. I’m Tiphereth!\n- Nice to meet you. I’m Tiphereth, too.\n- Don't even think about slacking off and focus on the suppression.\n- You'll do fine, of course.
   PL: - Cześć, jestem Tiphereth!\n- Miło mi, ja też jestem Tiphereth.\n- Nie obijać się, tłumić porządnie.\n- Choć pewnie i tak dobrze wam pójdzie.

## Komentator bitwy [34]: Herbert (허버트)
- ID komentatora: `34` · pliki kwestii: BattleAnnouncerDlg/Announcer_Hubert_34.json

1073. [Komentator [34] — nazwa] 허버트
   źródło: Announcer.json :: dataList[id=34].name
   limit: do 40 znaków
   EN: Herbert
   PL: Herbert
1074. [Kwestia komentatora (Herbert) [announcer_cheer_34_1]] 어, 그러니까 지금부터 너희들이 싸운다는 거지? 아아, 잠깐만. 이거 잘 송출은 되고 있는 거야? 마이크 어디 제품… 아, 이거면 걱정은 없겠네. 좋아, 시작할까?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_cheer_34_1].dlg
   limit: do 330 znaków
   EN: Righty-ho, then. You'll all be out there in the scuffle and the kerfuffle, right? Ah, hang on a minute. Is this thing transmitting properly? Ooh, where'd you get this microphone? Which brand— Ah, this'll do just fine. Jolly good. Let's get crackin' then, yeah?
   PL: No to tak, teraz będziecie walczyć, tak? Ach, chwileczkę. To się w ogóle dobrze nadaje? Mikrofon jakiej firmy… A, z tym nie ma obaw. Dobra, zaczynamy?
1075. [Kwestia komentatora (Herbert) [announcer_cheer_34_2]] 아무래도 책상에서 이것저것 발명만 하던 나는 너희 같은 현장 일은 잘 모르긴 해. 흠, 그래도 관심이 있어서 종종… 아니, 많이 찾아봤으니까 어떻게든 도움은 될 거야.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_cheer_34_2].dlg
   limit: do 320 znaków
   EN: Unlike the rest of you, I'm a tad divorced from fieldwork; I'm mostly a tinkering desk jockey, you know? Hm, but I was always interested enough to sometimes... well, oftentimes look into these things, so I don't suppose I'll be entirely useless.
   PL: Ja głównie wynajduję różne rzeczy przy biurku, więc o robocie w terenie, takiej jak wasza, wiem niewiele. Hm, ale interesowało mnie to, więc czasem… no dobra, często o tym czytałem, to jakoś się przydam.
1076. [Kwestia komentatora (Herbert) [announcer_specialcheer_34_1]] 아, 있잖아? 지금 내 발명 시제품 32호가 엄청 경고를 울리고 있어. 이게 무슨 뜻이냐면… 너희가 곧 다 죽기 일보 직전이라는 거야! 알람이 울린다는 건 빨리 너희 전략을 재고해보던가… 아님 도망가라는 뜻이겠지?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_specialcheer_34_1].dlg
   limit: do 390 znaków
   EN: Ah, hello there? As you can plainly hear, my invention prototype V32 is making quite the noise. Let me take some time to explain what this means. Essentially, this alarm indicates that... you're all about to bite the dust! So, do devise a new strategy, or... distance yourselves from the present threat, hm?
   PL: A, słuchajcie! Mój wynalazek, prototyp nr 32, strasznie piszczy. A to znaczy… że jesteście o krok od tego, żeby wszyscy zginąć! Alarm oznacza, że trzeba szybko przemyśleć strategię… albo uciekać, nie?
1077. [Kwestia komentatora (Herbert) [announcer_specialcheer_34_2]] 이미 경고를 다 받았을 거라고 생각하는데, 혹시 너희가 바빠서 아니면 좀 자주 깜빡깜빡할 수도 있으니까 한번 더 말해줄게. 이대로 가면 너희는 이기기 힘들어. 이유도 필요 하겠지? 너희가 전투를 유지할 힘이 안 남아 있거든. 아, 만약 너희가 우리 회사 직원이었으면 시간을 좀 가속해서 다른 수를 써보기라도 했을텐데 말이야.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_specialcheer_34_2].dlg
   limit: do 390 znaków
   EN: You've all had enough warning, I hope? Unless they slip your mind when things really get going... so, let me be the reminder-er, just in case. You need to try something new. As for the 'why'—well, you've clearly lost all steam. Oh, if only you worked for us... time acceleration would've been an option.
   PL: Pewnie dostaliście już wszystkie ostrzeżenia, ale może jesteście zajęci albo trochę wam się zapomina, więc powtórzę. Jak tak dalej pójdzie, trudno wam będzie wygrać. Powód też by się przydał, nie? Nie zostało wam sił, żeby ciągnąć walkę. Ach, gdybyście byli pracownikami mojej firmy, można by trochę przyspieszyć czas i spróbować czegoś innego.
1078. [Kwestia komentatora (Herbert) [announcer_enemy_break_34_1]] 오, 저것 봐. 저건 탈진 상태인 것 같아. 기절일 수도 있고? 시간이 가난한 사람들 같이 보이기도 하네… 흠, 역시 최저 4시간을 보장하는 제도는 잘 만든 것 같아. 너희도 그렇게 생각해?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_break_34_1].dlg
   limit: do 290 znaków
   EN: Ooh, wouldn't you look at that. Fatigued or unconscious? They certainly don't seem flush with time... Hm, the four-hour daily minimum time guarantee seems to have been a good policy, if I do say so myself. What do you think?
   PL: O, patrzcie. To chyba wyczerpanie. A może omdlenie? Wyglądają trochę jak ludzie ubodzy w czas… Hm, jednak system gwarantowanych minimum czterech godzin był dobrze pomyślany. Też tak uważacie?
1079. [Kwestia komentatora (Herbert) [announcer_ally_break_34_1]] 잠깐, 잠깐. 너희 지금 멈춰버린 친구가 있어. 시간을 도둑질당하기라도 한 거야? 흠… 뭐, 일시적인 걸테니까. 잠깐만 옆에서 보조하면서 지켜주면 금방 돌아올 거야.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_break_34_1].dlg
   limit: do 260 znaków
   EN: Hang on, you've got a friend who's stopped moving. Got their time thieved, did they? Hm... oh, well. The effects should be only temporary; keep close, keep them safe, and they'll be fine in a jiffy.
   PL: Chwila, chwila. Macie tam przyjaciela, który stanął w miejscu. Ukradli mu czas czy co? Hm… No, to chwilowe. Jak trochę mu pomożecie i popilnujecie, zaraz wróci.
1080. [Kwestia komentatora (Herbert) [announcer_killenemy_34_1]] 어이쿠, 너희가 결국 저 녀석을 완전히 정지시켜 버렸어! 뭐, 나라면 너희보다는 좀 더 고차원적인 방법을 써서 정지시킬 수도 있었겠지만… 가끔은 이런 날것의 물리법칙을 보는 것도 즐거움이야.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_killenemy_34_1].dlg
   limit: do 310 znaków
   EN: Heavens, you've put that poor thing out of commission for good! Well, I would have employed a much less crude approach to the task, but... I must admit, it is quite entertaining to be a witness to these very wild, raw physics interactions.
   PL: O rety, w końcu całkiem go zatrzymaliście! No, ja bym go zatrzymał jakąś bardziej wyrafinowaną metodą… ale czasem miło popatrzeć na takie surowe prawa fizyki.
1081. [Kwestia komentatora (Herbert) [announcer_ally_dead_34_1]] 흠… 죽은 거야? 뭐, 너희 참가상이 시간을 돌려주면 금방 다시 돌아올 테니까 슬플 것도 없긴 하겠다. 아직도 신기하단 말이야. 대체 어떤 원리일까?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_dead_34_1].dlg
   limit: do 230 znaków
   EN: Hmm... dead, right? Well, I don't suppose it's any cause for concern, with the participation trophy being here and all. It's still so fascinating to me—just how does it work?
   PL: Hm… Nie żyje? No, wasz Dyplom za Udział cofnie mu czas i zaraz wróci, więc nie ma się co smucić. Nadal mnie to fascynuje. Na jakiej to właściwie działa zasadzie?
1082. [Kwestia komentatora (Herbert) [announcer_enemy_adv_34_1]] 가끔 발명가들 사이에서는 그런 말이 돌아. 수천 번의 실패를 하고 있다 하더라도, 그건 실패가 아니라 아직 성공하지 않은 것 뿐이라고. 그런데 난 조금 다르게 생각하거든? 어느 정도의 실패가 있었다면 거기서 정말 안 되는 것도 있다는 걸 깨달아야 한다는 거지. 지금이 딱 그래. 생각 잘 해봐.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_adv_34_1].dlg
   limit: do 400 znaków
   EN: There's an inventor saying—"A thousandth failure is not a failure at all, but merely the thousandth stepping stone toward success." I don't quite agree, though. If you trip and fall a thousand times, maybe you're just walking silly. Sometimes—like your present situation—things just don't work. Think about that.
   PL: Wśród wynalazców krąży czasem takie powiedzenie. Choćbyś poniósł tysiąc porażek, to nie porażki, tylko jeszcze niezakończone sukcesy. Tylko że ja myślę trochę inaczej, wiecie? Jak już było sporo porażek, trzeba zrozumieć, że niektóre rzeczy naprawdę nie wyjdą. Tak jak teraz. Przemyślcie to dobrze.
1083. [Kwestia komentatora (Herbert) [announcer_ally_adv_34_1]] 뭐, 순탄하네. 근데 순탄할 때가 가장 무서운 거야. 뭘 실험하고 있을 때도 꼭 눈을 떼는 순간 온갖 난장판이 벌어지거든. 근데 그게 원래 실패할 거였는지 내가 못 본 순간에 뭐가 있었는지를 알 수가 없어지는 게 문제란거지… 무슨 말인지 알겠지? 덮어놓고 간단한 지시만 내리면 갑자기 당할 수도 있다고.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_adv_34_1].dlg
   limit: do 370 znaków
   EN: Everything working as planned—the horror! Even smooth-sailing experiments seem to go sideways the moment I look away. The problem is with determining causality—was it bound to fail, or did something happen? See? Uninspired, routine commands will make you miss potential signs of failure.
   PL: No, idzie gładko. Ale właśnie wtedy jest najstraszniej. Przy eksperymentach też zawsze, jak tylko odwrócę wzrok, robi się kompletny bałagan. A problem w tym, że potem nie wiadomo, czy to od początku miało się nie udać, czy coś się stało, kiedy nie patrzyłem… Rozumiecie? Jak będziecie wydawać same proste polecenia bez zastanowienia, możecie nagle oberwać.
1084. [Kwestia komentatora (Herbert) [announcer_ally_advex_34_1]] 흠… 이건 신기하네. 그래, 가끔 이런 일이 벌어지지. 모든 계기 바늘은 예측값과 다른 숫자를 가리키고 있는데, 제발 좀 됐으면 좋겠다… 하니까 갑자기 짠! 성공하는 거. 사실 뭐… 똑같이 재현할 수 없다면 의미 없는 거긴 하지만, 그래도 좀 기쁘긴 하지. 너희도 역경 속에서 기회가 보이니까 좀 즐겁겠어. 그렇지?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_advex_34_1].dlg
   limit: do 390 znaków
   EN: Hm... fascinating. Despite failing in every single metric... sometimes, a desperate wish can save it from the brink—snap! Just like that. Well, of course... reproducibility matters, but I won't deny that it brings me a little chip of joy. Isn't that small ray of opportunity amongst the muck a delight?
   PL: Hm… To ciekawe. Tak, czasem tak bywa. Wszystkie wskazówki pokazują coś innego niż przewidywania, myślisz sobie “niech się wreszcie uda…” i nagle, ta-dam! Sukces. Właściwie… jak się nie da tego powtórzyć, to nie ma znaczenia, ale i tak trochę cieszy. Wy też pewnie się cieszycie, że w trudnej sytuacji widać szansę, co?
1085. [Kwestia komentatora (Herbert) [announcer_danger_34_1]] 그치, 이럴 땐 아무리 설렁설렁 지내는 나라도 집중하기 마련이야. 다 잘해왔는데 톱니바퀴 하나 삐끗하면 다 망가지는 경우가 있거든. 말 많이 안할게. 세 번은 생각해 봐.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_danger_34_1].dlg
   limit: do 380 znaków
   EN: Yes, focus. Even I, with my endless lack of commitment and enthusiasm, would try to pick up the slack in one such situation. Sometimes, a tiny cog in the machine breaks the entire system. I'll keep this short, but do have the care to think it through. Think it through three times. At the very least.
   PL: No, w takiej chwili nawet ja, choć zwykle wszystko robię na luzie, się skupiam. Bywa, że wszystko szło dobrze, a jedna zębatka się omsknie i wszystko się sypie. Nie będę się rozgadywał. Przemyślcie to trzy razy.
1086. [Kwestia komentatora (Herbert) [announcer_enemy_specialskill_34_1]] 와, 너희 이거 들려? 마이크에 잘 들어 가나? 내가 공간 에너지를 계측할 수 있는 장비를 세 개 들고 있거든? 그런데 지금 세 개 다 미친듯이 울리고있어! 잘못하면… 이 녹음도 여기까지만 하게 되겠는걸?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_specialskill_34_1].dlg
   limit: do 340 znaków
   EN: Wow, are you all hearing this? Hello, is the microphone in proper working order? You see, I've got three of those spatial energy variance detectors here, and the trio of them are all going positively nuts! Oh dear, we might have to cut the recording session short!
   PL: Łał, słyszycie to? Dobrze się nagrywa na mikrofon? Mam przy sobie trzy urządzenia do pomiaru energii przestrzennej, wiecie? A teraz wszystkie trzy wyją jak oszalałe! Jak coś pójdzie nie tak… to nagranie może się tu skończyć!
1087. [Kwestia komentatora (Herbert) [announcer_enemy_specialgimmick_34_1]] 오우… 저건 딱 봐도 복잡한 설계를 심어놨네. 가끔 머리 식힐 때는 저런 문제를 찾아서 풀곤 했는데, 흠… 어렵진 않네. 아, 맞아. 전에 이러고 답을 냅다 말해버리니까 주변에서 엄청 싫어했었지… 이번엔 가만히 있어볼게. 한 번 잘 봐봐.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_specialgimmick_34_1].dlg
   limit: do 410 znaków
   EN: Oof... that one's clearly not going to be very straightforward, is it? I'd go out of my way to find puzzles like that to cool my head. Hmm... right, doesn't seem too difficult, this one. First—oh, right. Everyone hates it when I just lay out the answers for them... Alright, I'll shut up now. Please, do take your time.
   PL: Ooo… Od razu widać, że wbudowali tu skomplikowany mechanizm. Czasem dla odprężenia szukałem takich łamigłówek i je rozwiązywałem, hm… Nietrudne. A, no tak. Kiedyś tak z marszu wypaliłem odpowiedź i wszyscy wokół strasznie się złościli… Tym razem posiedzę cicho. Przyjrzyjcie się dobrze.
1088. [Kwestia komentatora (Herbert) [announcer_advatk_physical_34_1]] 응, 정상값이네. 사실 그 상황에선 그런 공격밖에 고를게 없었지. 그치?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_advatk_physical_34_1].dlg
   limit: do 130 znaków
   EN: Mhm, that's well within parameters. That was your only option though, yes? Given the circumstances.
   PL: No, wartość w normie. Właściwie w tej sytuacji nie było innego ataku do wyboru, nie?
1089. [Kwestia komentatora (Herbert) [announcer_disadvatk_physical_34_1]] 흠… 혹시 고행이 취미인가? 좀 스트레스 받아야 아이디어가 나오는 타입? 뭐… 그런 사람들도 있긴하니까. 값 자체는 오류지만, 계속 해봐.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_disadvatk_physical_34_1].dlg
   limit: do 330 znaków
   EN: Hmm... Are you, by any chance, enticed by the notion of inviting suffering unto yourself? Can't find the inspiration unless you're stressed to all hell? Well... I suppose some people are just like that. The values on that attack were way off, but do continue.
   PL: Hm… Lubicie się umartwiać? Pomysły przychodzą wam dopiero pod presją? No… są tacy ludzie. Sama wartość jest błędna, ale próbujcie dalej.
1090. [Kwestia komentatora (Herbert) [announcer_advatk_attr_34_1]] 올바른 물질끼리 맞붙을 때 느껴지는 카타르시스는 아마 대체할 수 있는 것도 많이 없을 거야. 너희도 딱 지금 그걸 느꼈을 것 같다. 그치?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_advatk_attr_34_1].dlg
   limit: do 210 znaków
   EN: The catharsis when you finally find the elements that just click! There aren't many sensations that can replace that out there. You felt that too, didn't you?
   PL: Katharsis, kiedy zetkną się właściwe substancje, chyba niewiele może zastąpić. Wy też to chyba poczuliście, co?
1091. [Kwestia komentatora (Herbert) [announcer_disadvatk_attr_34_1]] 어… 그렇게 계속하면 좀 오래 걸릴걸. 그렇게 갖다 붙이면 불협화음이 생기잖아. 바위는 가위를 이기고 가위는 보를 이기고… 그런게 정해져 있는덴 이유가 있으니까. 아, 뭐… 바위를 자르는 가위를 만들고 싶은 거라면 발명가로서 응원해주고 싶기는 해!
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_disadvatk_attr_34_1].dlg
   limit: do 400 znaków
   EN: Uh... Can't say I recommend putting two conflicting elements together. Let's explore this in simpler metaphor—rock beats scissors beats paper, and this is a rule that exists for a reason. Ah, of course, you'll have this fellow inventor's full support if you're looking to invent scissors that chops through rock!
   PL: Eee… Jak tak dalej, to trochę potrwa. Jak się to tak dokleja, wychodzi dysonans. Kamień wygrywa z nożycami, nożyce z papierem… to jest tak ustalone nie bez powodu. A, no… jeśli chcecie zrobić nożyce, które tną kamień, to jako wynalazca chętnie bym wam kibicował!
1092. [Kwestia komentatora (Herbert) [announcer_enemy_specialbuff_34_1]] 아… 이건 적한테 시간이 단축될 만한 능력이 있을 때 울리는 기계야. 그러니까… 적들이 기세등등해졌다는 거지. 너희를 빨리 초토화시킬 방법을 찾았다는 거니까.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_specialbuff_34_1].dlg
   limit: do 300 znaków
   EN: Ah... this device makes a noise whenever your enemies are about to do something to significantly shorten the battle in their favour. In other words... they are about to gain an upper hand significant enough to cut the battle short.
   PL: Ach… Ta maszyna piszczy, kiedy wróg ma zdolność, która może skrócić mu czas. Czyli… wróg nabrał animuszu. Znalazł sposób, żeby szybko was zrównać z ziemią.
1093. [Kwestia komentatora (Herbert) [announcer_enemy_specialdebuff_34_1]] 오, 너희 뭔가 작동시킨 거야? 적들 시간이 늘어지는 것 같은데? 이러다가 시간이 무한에 가깝게 늘어지면… 적들이 엄청 불리해졌다는 뜻이 되겠지?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_specialdebuff_34_1].dlg
   limit: do 230 znaków
   EN: Ooh, what was that? Did you activate something? Your enemies' victory ETA is getting longer and longer... and once it reaches infinity, well... that could only mean one thing, yes?
   PL: O, uruchomiliście coś? Czas wroga chyba się wydłuża. Jeśli tak wydłuży się prawie do nieskończoności… to znaczy, że wróg ma kiepsko, nie?
1094. [Kwestia komentatora (Herbert) [announcer_ally_specialbuff_34_1]] 음… 내가 모르는 장치가 있었나? 아니면 참가상이 뭐라도 했나? 너희가 이기기까지 걸리는 시간이 단축되고 있네.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_specialbuff_34_1].dlg
   limit: do 170 znaków
   EN: Hmm... am I missing something? Or did participation trophy do something? ETA for your victory's gotten much closer all of a sudden.
   PL: Hm… Było tu jakieś urządzenie, o którym nie wiem? Czy może Dyplom za Udział coś zrobił? Czas do waszego zwycięstwa się skraca.
1095. [Kwestia komentatora (Herbert) [announcer_ally_specialdebuff_34_1]] 우와? 이것 봐. 이렇게 갑자기 시간이 늘어지기도 하는구나? 기계에 의하면… 너희가 이기려면 145시간이 더 걸린대! 어? 644시간? 점점 늘어나네… 너희, 뭔가 잘못 작동된 거가 없는지 빨리 살펴 봐. 이러다가 진다니까?
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_ally_specialdebuff_34_1].dlg
   limit: do 390 znaków
   EN: Whoa, look! Your victory ETA is elongating out of control! Let's check my device... it's approximately one-hundred-and-forty-five more hours to your victory! Oh? Six-hundred-forty-four now, and it's not stopping...! See if you're doing something wrong. I fear you might not come out on top at this rate!
   PL: Łał? Patrzcie. Czas może się tak nagle wydłużyć? Według maszyny… do zwycięstwa potrzebujecie jeszcze 145 godzin! Co? 644 godziny? Coraz więcej… Sprawdźcie szybko, czy coś wam źle nie działa. Bo tak to przegracie!
1096. [Kwestia komentatora (Herbert) [announcer_enemy_destroy_34_1]] 어우… 나는 저렇게 뭘 망가뜨리는 걸 쳐다보고 있는게 마음이 아프더라. 뭐, 폭주하는 기계를 멈추려면 제일 먼저 발전기를 부숴야하겠지만… 그래도 만든 노력이 있을텐데…
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_destroy_34_1].dlg
   limit: do 290 znaków
   EN: Ouch... It always pains me to behold such wanton destruction. Though, I suppose striking the generator is the only surefire way to put down an out-of-control machine. Thinking of all the effort that went into making it, still...
   PL: Ojej… Mnie zawsze serce boli, jak patrzę, jak się coś tak niszczy. No, żeby zatrzymać rozszalałą maszynę, najpierw trzeba rozbić generator… ale przecież ktoś się napracował, żeby ją zrobić…
1097. [Kwestia komentatora (Herbert) [announcer_enemy_destroy_34_2]] 그래, 확실히 너희가 저걸 제대로 부숴놓긴 한 것 같아. 한동안은 의도대로 동작하지 못할 걸… 내가 가서 고치고 싶긴 한데… 안 되겠지? 그래, 비서가 그러더라. 온갖 곳에 참견하는 건 오지랖이래. 좀 줄이라더라.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_enemy_destroy_34_2].dlg
   limit: do 390 znaków
   EN: Yes, you've certainly smashed it to bits. It'll take a while for it to reassemble back to working order... I'd love to repair it... but I don't suppose that can be arranged? Yes, yes, my secretary has already lectured me about it. I should probably do away with sticking my nose where it doesn't belong.
   PL: Tak, rzeczywiście porządnie to rozbiliście. Przez jakiś czas nie będzie działać jak powinno… Chętnie bym poszedł to naprawić… ale nie da rady, co? Tak, sekretarz mówił. Że wtykanie nosa we wszystko to wścibstwo. Że mam trochę przystopować.
1098. [Kwestia komentatora (Herbert) [announcer_round_takebigdmg_34_1]] 빨간 경보는 진짜 오랜만에 보는데? 이건 예전에 유로지비 사람들이 우리 회사 입구에 폭탄을 던지고 갔을 때 이후론 처음인데! 그때 경비들이 엄청 다쳤거든… 너희도 엄청 다쳤겠다.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_round_takebigdmg_34_1].dlg
   limit: do 270 znaków
   EN: Been a minute since we saw a red alert, hasn't it? Today's the first time since the Yurodiviye folks bombed our company lobby! Injured plenty of our security... I'm sure you're in quite a bit of pain as well.
   PL: Czerwony alarm, dawno go nie widziałem! Pierwszy raz od czasu, kiedy Jurodiwi rzucili bombę przy wejściu do naszej firmy! Ochrona wtedy strasznie oberwała… Wy pewnie też strasznie oberwaliście.
1099. [Kwestia komentatora (Herbert) [announcer_round_takebigdmg_34_2]] 경보가 꺼지지 않는다는 건 너희가 피해를 아직 복구하지 못했다는 거야. 뭐… 하긴 너희가 기계도 아니고, 방금 그렇게 아프게 당했는데 금방 복구되지도 않겠지. 아, 참가상이 시계를 돌려주긴 힘든가 봐? 역시, 그런 능력이니만큼 뭔가 제한이 걸려있는 거겠지.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_round_takebigdmg_34_2].dlg
   limit: do 380 znaków
   EN: The red alert's still going... you're yet to recover from the damages, hm? Well, you're not machines. That pain has to get to you eventually, especially when it comes to recovery. Oh, is the participation trophy out of rewinds? Hm, yes. Impressive abilities like that usually come with limitations.
   PL: Jeśli alarm nie gaśnie, to znaczy, że jeszcze nie naprawiliście szkód. No… w sumie nie jesteście maszynami, a tak boleśnie oberwaliście, to szybko się nie naprawicie. A, Dyplomowi za Udział trudno teraz cofnąć czas? No tak, taka zdolność musi mieć jakieś ograniczenia.
1100. [Kwestia komentatora (Herbert) [announcer_round_givebigdmg_34_1]] 바늘이 갑자기 확 돌아갔네?! 솔직하게 말해서, 한번에 이렇게 강한 공격을 할 줄은 모르고 아주 옛날에 만든 기계를 가지고 왔거든. 뭐, 정확한 수치는 몰라도 아무튼 대단한 공격을 성공한 거네. 자부심을 가져도 좋겠어.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_round_givebigdmg_34_1].dlg
   limit: do 390 znaków
   EN: That shot the gauge needle all the way to the other end! Honestly, this is way beyond what I expected from you. I thought this old thing would do the job, but apparently you've gone above and beyond its cap. Whatever the exact values are, you've just dealt quite the impressive strike. Be proud of it.
   PL: Wskazówka nagle skoczyła?! Szczerze mówiąc, nie wiedziałem, że zadacie naraz tak silny atak, i przyniosłem maszynę zrobioną bardzo dawno temu. No, dokładnej wartości nie znam, ale w każdym razie udał wam się wspaniały atak. Możecie być z siebie dumni.
1101. [Kwestia komentatora (Herbert) [announcer_round_givebigdmg_34_2]] 너희가 아까 센 공격을 한 바람에 바늘이 저 끝까지 들어가서 안 돌아와. 나, 이거 잠깐 수리 좀 해야 할 것 같은데… 아, 이 옷에는 드라이버를 안 가지고 다녔나? 음… 잠깐 집중해야하니까 말 그만할게. 아, 너희 잘했어.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_round_givebigdmg_34_2].dlg
   limit: do 400 znaków
   EN: Your powerful attack from earlier has shot the gauge needle all the way to the end, and it's showing no signs of ever coming back. Hm, I might have to crack this thing open... ah, do I not carry screwdrivers in this outfit? Hm... I'm going to stop talking now—I've got to focus. Oh, right. Good work, by the way.
   PL: Przez ten wasz mocny atak wskazówka weszła na sam koniec skali i nie wraca. Chyba muszę to na chwilę naprawić… Ach, w tym ubraniu nie nosiłem śrubokrętu? Hm… Muszę się skupić, więc przestanę mówić. A, dobra robota.
1102. [Kwestia komentatora (Herbert) [announcer_multikillenemy_34_1]] 시간을 제일 효율적으로 쓰는 방법이 뭔지 알아? 한 번에 여러가지 일을 하는 거야. 멀티태스킹이라고 하지? 너희가 방금 그걸 했어. 아마 그 공격을 위해 쓰였던 시간이 감정을 가지고 있었다면 만족스럽게 쓰였다고 생각했을 거 같아.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_multikillenemy_34_1].dlg
   limit: do 290 znaków
   EN: You know how one makes efficient use of their time? Do multiple things at once. People call it 'multi-tasking', right? That's what you just did. If time had feelings, the time you just spent must've gone out with satisfaction.
   PL: Wiecie, jak najwydajniej wykorzystać czas? Robić kilka rzeczy naraz. Mówi się na to wielozadaniowość, nie? Właśnie to zrobiliście. Gdyby czas zużyty na ten atak miał uczucia, pewnie uznałby, że został dobrze wykorzystany.
1103. [Kwestia komentatora (Herbert) [announcer_battle_win_34_1]] 휴~ 이제 끝났네. 너희들이 원한대로 된 거 맞지? 아, 여기저기 부서진 것 같은데 저건 우리 직원들 시켜서 고쳐야겠다. 수리 대금도 받고, 시민들도 금방 편해질테고. 오? 나도 뭔가 원하는 대로 된 것 같은데? 상부상조네!
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_battle_win_34_1].dlg
   limit: do 380 znaków
   EN: Phew~ finally. It ended favourably, yes? Oh, what a mess... I'm going to have to assign my employees to that. Of course, I'll be charging for the repairs. We get paid, citizens can enjoy clean streets... oh? Looks like it ended favourably for me, too. Is this what people call a win-win situation?
   PL: Uff~ Koniec. Wyszło tak, jak chcieliście, prawda? A, tu i tam chyba coś zniszczone, trzeba będzie kazać naszym pracownikom to naprawić. I za naprawę się zapłaci, i mieszkańcom szybko zrobi się wygodnie. O? Mnie chyba też wyszło tak, jak chciałem? Ręka rękę myje!
1104. [Kwestia komentatora (Herbert) [announcer_battle_defeat_34_1]] 뭐, 너무 마음에 두지는 마. 너희가 필사적으로 노력했던 건 내가 직접 지켜봤으니까. 물론, 그런다고 실패라는 결과가 바뀌는 건 아니지만… 어쩌겠어? 또 해봐야지. 응원은 계속 할게, 난 응원하는 거 좋아하거든.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_battle_defeat_34_1].dlg
   limit: do 380 znaków
   EN: Well, don't let this bring you down. I watched the entire thing, and you certainly gave it your all. Of course, that doesn't suddenly make success out of a failure, but... what can you do other than give it another go? Now, I'll keep cheering you on if you don't mind. I love cheering people on.
   PL: No, nie bierzcie tego sobie za bardzo do serca. Sam widziałem, jak rozpaczliwie się staraliście. Oczywiście, to nie zmienia faktu, że skończyło się porażką… Ale co zrobić? Trzeba próbować dalej. Dalej będę wam kibicował, lubię kibicować.
1105. [Kwestia komentatora (Herbert) [announcer_equip_34_1]] 이런 것도 필요해? 너희… 진짜 재밌게 사는구나? 그래, 못해줄 것도 없지. 조수라고 부를래? 아니면 허버트? 대표라곤 하지마, 그건 별로 재밌지가 않아. 아 참, 너무 많은 시간은 할애 하기 어려워서 너희가 듣기엔 좀 빠를 수는 있겠다. 이해해줘.
   źródło: BattleAnnouncerDlg/Announcer_Hubert_34.json :: dataList[id=announcer_equip_34_1].dlg
   limit: do 520 znaków
   EN: You need me for this? Heavens, you all live rather... interesting lives, don't you? Well, I don't see why not. Would you like to call me 'Assistant'? Or 'Herbert', perhaps? Please, anything but 'Chief Executive Director'. That one's just terribly boring, don't you think? Oh, please do understand that I might speak with a bit of rush here and there; can't invest too much time for this effort, you understand.
   PL: Takie rzeczy też są wam potrzebne? Ale wy… macie ciekawe życie, co? Dobra, czemu nie. Będziecie mówić do mnie “asystencie”? Czy “Herbert”? Tylko nie “prezesie”, to nie jest zbyt zabawne. A, właśnie, nie mogę poświęcić na to za dużo czasu, więc może mówię trochę za szybko. Wybaczcie.
