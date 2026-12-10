# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `CultivationEvent` · elementów: 6

1. [AI · content] 9장을 클리어하면 하드 수업을 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_hard_open_hint].content
   limit: do 120 znaków
   EN: Clear Canto IX to take classes in the Hard difficulty.
   PL: Po ukończeniu Pieśni IX możesz brać udział w zajęciach na poziomie trudnym.


2. [AI · content] 아직 수업 전입니다.\n하드 스테이지 8.5-3을 클리어하면 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_lock_hard].content
   limit: do 120 znaków
   EN: The classes haven't started yet.\nClear Stage 8.5-3 in Hard difficulty to proceed.
   PL: Zajęcia jeszcze się nie zaczęły.\nUkończ etap 8.5-3 na poziomie trudnym, aby kontynuować.


3. [AI · content] 아직 수업 전입니다.\n스테이지 8.5-3을 클리어하면 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_lock_normal].content
   limit: do 120 znaków
   EN: The classes haven't started yet.\nClear Stage 8.5-3 to proceed.
   PL: Zajęcia jeszcze się nie zaczęły.\nUkończ etap 8.5-3, aby kontynuować.


4. [AI · content] 진행 중인 수업이 없습니다.\n하드 스테이지 8.5-4에서 수업을 시작해 주세요.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_no_lesson_hard].content
   limit: do 120 znaków
   EN: No class in progress.\nPlease begin a class from Stage 8.5-4 in Hard difficulty.
   PL: Brak trwających zajęć.\nRozpocznij zajęcia w etapie 8.5-4 na poziomie trudnym.


5. [AI · content] 진행 중인 수업이 없습니다.\n스테이지 8.5-4에서 수업을 시작해 주세요.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_no_lesson_normal].content
   limit: do 120 znaków
   EN: No class in progress.\nPlease begin a class from Stage 8.5-4.
   PL: Brak trwających zajęć.\nRozpocznij zajęcia w etapie 8.5-4.


6. [AI · content] 수업이 종료되었습니다.\n다시 수업을 진행하려면 하드 스테이지 8.5-4로 입장해주시기 바랍니다.
   źródło: CultivationEvent.json :: dataList[id=not_playing_xichun_class_node_retry_hard].content
   limit: do 150 znaków
   EN: The Classes are over.\nPlease enter Stage 8.5-4 in Hard difficulty if you would like to take those Classes again.
   PL: Zajęcia dobiegły końca.\nAby powtórzyć zajęcia, wejdź do etapu 8.5-4 na poziomie trudnym.
