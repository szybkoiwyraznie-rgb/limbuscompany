# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EventLCBCheckupText` · elementów: 3

1. [AI · content] 이벤트 스테이지와 주요 이야기 최초 클리어, 거울 던전 클리어를 통해 <color=#ac1605>[정보서류]</color>를 획득할 수 있습니다.\n\n<color=#ac1605>[보상 교환]</color>창에서 <color=#ac1605>[정보서류]</color>를 지불하여 다양한 보상을 얻을 수 있습니다.
   źródło: EventLCBCheckupText.json :: dataList[id=lcb_checkup_reward_popup_desc].content
   EN: Earn <color=#ac1605>[Amassed Data]</color> via the following methods:\nFirst-time Event Stage & Dungeon clears and Mirror Dungeon clears.\n\nIn the <color=#ac1605>[Reward Exchange]</color> window, you can purchase various rewards\nby spending <color=#ac1605>[Amassed Data]</color> you have collected.
   PL: Zdobywaj <color=#ac1605>[Zgromadzone Dane]</color> przez:\npierwsze ukończenia etapów i lochów wydarzenia oraz Lochy Lustra.\n\nW oknie <color=#ac1605>[Wymiany nagród]</color> możesz kupić różne nagrody\nza zebrane <color=#ac1605>[Zgromadzone Dane]</color>.

2. [AI · content] 이벤트 스테이지와 주요 이야기 최초 클리어,\n거울 던전 클리어를 통해 <color=#ac1605>[정보서류]</color>를 획득할 수 있으며,\n낮은 확률로 <color=#ac1605>[기밀서류]</color>를 추가로 획득할 수 있습니다.\n\n<color=#ac1605>[기밀서류]</color>는 획득 즉시, <color=#ac1605>[정보서류]</color> 20개로 전환됩니다.
   źródło: EventLCBCheckupText.json :: dataList[id=lcb_checkup_rewardpage_desc].content
   EN: You can obtain <color=#ac1605>[Amassed Data]</color> from first-time Event/Main Story Stages completions, or by clearing the Mirror Dungeon.\nYou also have a small chance to obtain <color=#ac1605>[Classified Data]</color> in the process.\n\n<color=#ac1605>[Classified Data]</color> is immediately converted to 20 <color=#ac1605>[Amassed Data]</color> upon acquisition.
   PL: Zdobywaj <color=#ac1605>[Zgromadzone Dane]</color> za pierwsze ukończenia etapów wydarzenia i Głównej Fabuły oraz Lochy Lustra.\nDodatkowo z pewnym prawdopodobieństwem zdobędziesz <color=#ac1605>[Poufne Dane]</color>.\n\n<color=#ac1605>[Poufne Dane]</color> od razu zamieniają się na 20 <color=#ac1605>[Zgromadzonych Danych]</color>.

3. [AI · content] !!! 이거 사용하는 곳 없는지 확인하고 없으면 제거 !!! 이벤트와 주요 이야기의 스테이지 또는 거울 던전을 클리어하면 낮은 확률로<color=#ff99e6>[기밀서류]</color>를 획득할 수 있습니다.\n\n<color=#ff99e6>[기밀서류]</color>는 획득 즉시, <color=#ff99e6>[정보서류]</color> 20개로 전환됩니다.
   źródło: EventLCBCheckupText.json :: dataList[id=lcb_checkup_scrap_guide_desc].content
   EN: !!! 이거 사용하는 곳 없는지 확인하고 없으면 제거 !!! Rarely, you may obtain <color=#ff99e6>[Classified Data]</color> from clearing Event Stages, Main Story Stages, or Mirror Dungeons.\n\n<color=#ff99e6>[Classified Data]</color> is converted to 20 <color=#ff99e6>[Amassed Data] immediately upon acquisition</color>.
   PL: !!! Sprawdź, czy to jest gdziekolwiek używane — jeśli nie, usuń !!! Ukończywszy etapy wydarzenia lub Głównej Fabuły albo Lochy Lustra, z pewnym prawdopodobieństwem zdobędziesz <color=#ff99e6>[Poufne Dane]</color>.\n\n<color=#ff99e6>[Poufne Dane]</color> od razu zamieniają się na 20 <color=#ff99e6>[Zgromadzonych Danych]</color>.
