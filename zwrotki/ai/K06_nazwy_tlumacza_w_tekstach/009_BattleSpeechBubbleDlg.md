# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleSpeechBubbleDlg` · elementów: 2

1. [AI · dlg] 딸, 너만 남아 있으면 돼. 그러면, 거미집은 사라지지 않아.
   źródło: BattleSpeechBubbleDlg-a1c9p3.json :: dataList[id=9SV-BAT17-26-5].dlg
   EN: Sweetie, all would be well if you'd just stay. The House of Spiders doesn't have to disappear.
   PL: Skarbie, wszystko będzie dobrze, jeśli zostaniesz. Dom Pająków nie musi zniknąć.

2. [AI · dlg] 당신은… 누구지? 거미집에 당신 같은 자는 없었을 텐데.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_eE_10415_2].dlg
   EN: Who... are you? There wasn't anyone like you at the House of Spiders.
   PL: Kim... jesteś? W Domu Pająków nie było nikogo takiego jak ty.
