# Sezony, Przepustka Limbus (Battle Pass), Noc Walpurgii i wydarzenia specjalne — Limbus Company

Teksty wydarzeń sezonowych, misji Nocy Walpurgii, wydarzeń Intervallo, trybów specjalnych oraz nagród logowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenia i Przepustka: LimtochessUI
- plik gry: `LimtochessUI.json`

1. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10817] — tekst] 글로스 미디엄이 없고 스킬 1이나 스킬 2를 사용할 차례일 때, 또는 공격받을 때 땀수조절장치 가속이 12 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10817].content
   limit: do 230 znaków
   EN: Use a Defense Skill if this unit does not have Gloss Medium and is about to use Skill 1 or Skill 2; or if this unit has 12+ Stitch Count Regulator Acceleration when attacked
   PL: Używa obrony, gdy nie ma Medium Nabłyszczającego i przychodzi kolej na Umiejętność 1 lub 2 albo, atakowana, ma Przyspieszenie Regulatora Gęstości Ściegu co najmniej 12
2. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005016] — tekst] 도상구축 1회 플레이에서 팩 새로고침을 한 번도 하지 않고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005016].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter without Reshuffling Packs even once
   PL: Ukończ walkę z bossem schematu 5, ani razu nie odświeżając pakietów w jednej rozgrywce
3. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005021] — tekst] 유혹 1회 이상 받은 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005021].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 1+ Temptation(s)
   PL: Ukończ walkę z bossem schematu 5 po co najmniej 1 pokusie
4. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005022] — tekst] 유혹 2회 이상 받은 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005022].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 2+ Temptation(s)
   PL: Ukończ walkę z bossem schematu 5 po co najmniej 2 pokusach
5. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005023] — tekst] 보스방 교체 선택지를 제외한 일반 선택지를 2회 이상 방문한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005023].content
   limit: do 140 znaków
   EN: Clear Schema 5 Boss Encounter after having visited 2+ Choice Events (excluding Boss-changing Choice Events)
   PL: Ukończ walkę z bossem schematu 5, odwiedzając co najmniej 2 zwykłe opcje wyboru (bez opcji zmiany komnaty bossa)
6. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006005] — tekst] 제 5도상에서 도상 왜곡 2회 이상 적용된 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006005].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter while with 2+ Schema Deformation(s)
   PL: Ukończ walkę z bossem schematu 5, mając co najmniej 2 wypaczenia schematu w schemacie 5
7. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006006] — tekst] 도상 왜곡을 한 번도 받지 않고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006006].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter without any Schema Deformations
   PL: Ukończ walkę z bossem schematu 5 bez ani jednego wypaczenia schematu
8. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007001] — tekst] 한 전투에서 인격 1명이 적 5명 이상 처치
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007001].content
   limit: do 120 znaków
   EN: Defeat at least 5 enemies with the same Identity in a single Encounter
   PL: W jednej walce pokonaj co najmniej 5 wrogów 1 Tożsamością
9. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007006] — tekst] 아군 사망 없이 도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007006].content
   limit: do 120 znaków
   EN: Clear Schema Boss Encounter without any ally deaths
   PL: Ukończ walkę z bossem schematu bez śmierci sojuszników
10. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007007] — tekst] 도상구축 1회 플레이에서 아군 사망 총합 2명 이하로 제 5도상 보스 전투까지 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007007].content
   limit: do 120 znaków
   EN: Clear up to Schema 5 Boss Encounter with 2 or fewer ally deaths in a single run
   PL: W jednej rozgrywce ukończ wszystko do walki z bossem schematu 5 z łącznie najwyżej 2 śmierciami sojuszników
11. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007008] — tekst] 흑운회 제3조장 미네의 '발도 자세'를 2회 이상 취소시키고 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007008].content
   limit: do 170 znaków
   EN: Clear Boss Encounter after canceling Mine, Patriarch of the Kurokumo Clan's Third Family's "Battō Shisei" Skill at least twice
   PL: Co najmniej 2 razy przerwij ‘Postawę dobycia’ Mine, dowódcy 3. Oddziału Klanu Kurokumo, i ukończ walkę z bossem
