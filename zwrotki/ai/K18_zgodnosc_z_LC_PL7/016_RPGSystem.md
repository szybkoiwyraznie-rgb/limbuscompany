# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `RPGSystem` · elementów: 8

1. [AI · text] 한바퀴 감겨 있는 반지… 약지, 그 중에서 스튜던트의 반지군.
   źródło: RPGSystem/rpg-loc-dialogue-floor-3-b.json :: dataList[key=D3501].texts[#5].text ; dataList[key=SO303908_C1].texts[#5].text
   EN: A single-coiled ring... It must've belonged to a Student of the Ring.
   PL: Pierścień o pojedynczym zwoju... Musiał należeć do Studenta Serdecznego Palca.

2. [AI · text] <이곳에도 약지… 가 있는 걸까?>
   źródło: RPGSystem/rpg-loc-dialogue-floor-3-b.json :: dataList[key=D3940].texts[#2].text
   EN: <Do you think the Ring... has any presence here?>
   PL: <Myślisz, że Serdeczny Palec... ma tu jakąś obecność?>

3. [AI · text] 예술 활동을 한다고 해서, 반드시 약지에 소속되어야만 하는 것은 아닙니다.
   źródło: RPGSystem/rpg-loc-dialogue-floor-3-b.json :: dataList[key=D3940].texts[#3].text
   EN: Not all artistic endeavors are associated with the Ring's activities.
   PL: Nie wszystkie przedsięwzięcia artystyczne związane są z działalnością Serdecznego Palca.

4. [AI · text] 그래도 약지 아비의 갤러리에서 비슷한 걸 본 것 같아요…
   źródło: RPGSystem/rpg-loc-dialogue-floor-3-b.json :: dataList[key=D3940].texts[#5].text
   EN: Still, these remind me of the things we saw back at the Ring Nursefather's gallery.
   PL: Mimo to przypominają mi rzeczy, które widzieliśmy kiedyś w galerii Ojca Serdecznego Palca.

5. [AI · text] 약지 아비의 갤러리에서 비슷한 걸 본 것 같아요…
   źródło: RPGSystem/rpg-loc-dialogue-floor-3.json :: dataList[key=D3940].texts[#2].text
   EN: Reminds me of the things we saw back at the Ring Nursefather's gallery.
   PL: Przypomina mi rzeczy, które widzieliśmy kiedyś w galerii Ojca Serdecznego Palca.

6. [AI · text] 파란색 염료다. 소지의 방에서 보았던 빛과 비슷해서인지, 료슈는 마음에 들지 않는 듯 고개를 돌렸다.
   źródło: RPGSystem/rpg-loc-dialogue-floor-b2-b.json :: dataList[key=D20221803].texts[#0].text
   EN: Blue dye. Ryōshū turns her head away, looking displeased. Perhaps the azure hue reminded her of the blue glow of the Pinky Nursefather's Corridor.
   PL: Niebieska farba. Ryōshū odwraca głowę, wyglądając niezadowolona. Może lazurowy odcień przypomniał jej błękitną poświatę Korytarza Ojca Małego Palca.

7. [AI · text] 파란색 염료다. 소지의 방에서 보았던 빛과 비슷해서인지, 료슈는 마음에 들지 않는 듯 고개를 돌렸다.\n아라야는 색이 마음에 드는지, 푸른색 염료 근처에 갈 때마다 달그락 소리를 내고 있다. 파란색을 좋아하는 건가?
   źródło: RPGSystem/rpg-loc-dialogue-floor-b2-b.json :: dataList[key=D20221806].texts[#0].text
   EN: Blue dye. Ryōshū turns her head away, looking displeased. Perhaps the azure hue reminded her of the blue glow of the Pinky Nursefather's Corridor.\nAraya, on the other hand, is rattling happily as we approach the blue dye. Maybe blue is her favorite color.
   PL: Niebieska farba. Ryōshū odwraca głowę, wyglądając niezadowolona. Może lazurowy odcień przypomniał jej błękitną poświatę Korytarza Ojca Małego Palca.\nAraya, z drugiej strony, dudni radośnie, gdy podchodzimy do niebieskiej farby. Może niebieski to jej ulubiony kolor.

8. [AI · text] 파란색 염료다. 소지의 방에서 보았던 빛과 비슷해서인지, 료슈는 마음에 들지 않는 듯 고개를 돌렸다.
   źródło: RPGSystem/rpg-loc-dialogue-floor-b2.json :: dataList[key=D20221803].texts[#0].text
   EN: Blue dye. Ryōshū turns her head away, looking displeased. Perhaps the azure hue reminded her of the blue glow of the Pinky Nursefather's Corridor.
   PL: Niebieska farba. Ryōshū odwraca głowę, wyglądając niezadowolona. Może lazurowy odcień przypomniał jej błękitną poświatę Korytarza Ojca Małego Palca.
