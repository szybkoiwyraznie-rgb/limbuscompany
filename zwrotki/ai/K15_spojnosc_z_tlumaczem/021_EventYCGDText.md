# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EventYCGDText` · elementów: 2

1. [AI · content] 이벤트 스테이지와 던전을 클리어할 때마다\n<color=#1998fe>[피에 절은 검집]</color>을 획득할 수 있으며, 낮은 확률로\n<color=#7fc6ff>[한 서린 검집]</color>을 추가로 획득할 수 있습니다.\n\n<color=#7fc6ff>[한 서린 검집]</color>은 획득 즉시 <color=#1998fe>[피에 절은 검집]</color> 20개로 전환됩니다.
   źródło: EventYCGDText.json :: dataList[id=ycgd_rewardpage_desc].content
   EN: You can obtain <color=#1998fe>[Bloodied Scabbard]</color> from Event Stages & Dungeon.\nYou also have a small chance to obtain <color=#7fc6ff>[Resentful Scabbard]</color> in the process.\n\n<color=#7fc6ff>[Resentful Scabbard]</color> is immediately converted to 20 <color=#1998fe>[Bloodied Scabbard]</color> upon acquisition.
   PL: Ukończoną każdą etap wydarzenia i loch, zdobywasz\n<color=#1998fe>[Zakrwawione Pochwy]</color>, a z pewnym prawdopodobieństwem\ndodatkowo <color=#7fc6ff>[Przepełnioną Żalem Pochwę]</color>.\n\n<color=#7fc6ff>[Pochwa przesiąknięta żalem]</color> od razu zamienia się na 20 <color=#1998fe>[Zakrwawionych Pochew]</color>.

2. [AI · content] 이벤트와 주요 이야기의 스테이지와 던전 또는 거울 던전을 클리어하면 낮은 확률로 <color=#1998fe>[한 서린 검집]</color>를 획득할 수 있습니다.\n\n<color=#1998fe>[한 서린 검집]</color>은 획득 즉시, <color=#008d0d>[피에 절은 검집]</color> 20개로 전환됩니다.
   źródło: EventYCGDText.json :: dataList[id=ycgd_scrap_guide_desc].content
   EN: Rarely, you may obtain <color=#1998fe>[Resentful Scabbard]</color> from clearing Event Stages, Main Story Stages, or Mirror Dungeons.\n\n<color=#1998fe>[Resentful Scabbard]</color> is converted to 20 <color=#008d0d>[Bloodied Scabbard]</color>.
   PL: Ukończywszy etapy wydarzenia lub Głównej Fabuły albo Lochy Lustra, z pewnym prawdopodobieństwem zdobędziesz <color=#1998fe>[Przepełnioną Żalem Pochwę]</color>.\n\n<color=#1998fe>[Pochwa przesiąknięta żalem]</color> od razu zamienia się na 20 <color=#008d0d>[Zakrwawionych Pochew]</color>.
