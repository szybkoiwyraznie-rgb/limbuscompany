# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleAnnouncerDlg` · elementów: 3

1. [AI · dlg] 일찍 끝나겠구나. …이런 걸 보면 단축의 예술은, 끝을 알 수 없던 엄마가 선택한 최선의 방법이었을지도 모르겠어.\n거미집에서의 생활도, 내가 겪어야 했을 기다림도, 모두 짧게 끊어내고 싶었을 테니.
   źródło: BattleAnnouncerDlg/Announcer_PinkyChibi_41.json :: dataList[id=announcer_ally_adv_41_2].dlg
   EN: This will end soon. ... Perhaps the art of shortening was the best my mother could've come up with, as she did not know this journey's end. She must have wanted to truncate it all... her life at the House of Spiders, the waiting I was to endure... She must've wanted to cut it all short.
   PL: To skończy się wkrótce. ... Chyba sztuka skracania była najlepszym, na co mamusia mogła wpaść, skoro nie znała końca tej podróży. Chciała przeciąć wszystko krótko... swoje życie w Domu Pająków, czekanie, które miało mnie czekać... Chyba chciała ucinać to wszystko.

2. [AI · dlg] …고작 여기서 죽으려고, 거미집을 나간 거 아니잖아.
   źródło: BattleAnnouncerDlg/Announcer_PinkyChibi_41.json :: dataList[id=announcer_specialcheer_41_1].dlg
   EN: ... I know you didn't leave the House of Spiders just to die in a place like this.
   PL: ... Wiem, że nie opuściliście Domu Pająków po to, by umrzeć w miejscu takim jak to.

3. [AI · dlg] 나선. 족쇄. 거미집에서 풀어내야만 했던 숙제들.\n그것들보단 낫군. 그렇다고 불쾌하지 않은 건 아니지만.
   źródło: BattleAnnouncerDlg/Announcer_Ryoshu_42.json :: dataList[id=announcer_ally_specialdebuff_42_1].dlg
   EN: Spirals. Fetters. Loose ends I was meant to tie up in the House of Spiders. This has got nothing on that... But still leaves an unpleasant aftertaste.
   PL: Spirale. Okowy. Luźne końce, które miałam zawiązać w Domu Pająków. To nie ma się nijak do tamtego... Ale nadal zostawia nieprzyjemny posmak.
