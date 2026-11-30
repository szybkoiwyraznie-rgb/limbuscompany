# Zwrotka AI K11 — formy Tłumacza w tekstach AI według K11_zasady_kr_nazwy.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K11_zasady_kr_nazwy.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleAnnouncerDlg` · elementów: 1

1. [AI · dlg] 전투 테스트가 너무 많지 않냐고요? 어… 그건… 전달받은 문서를 통해 분석한 결과, 자네들의 관심사가 '거울 던전'이라는 결론을 내렸기 때문이라네. 전투를 좋아한다고 판단했지. 저희가 야근이라는 말을 달고 산다고, 야근을 좋아하는 건 아니잖아요, 팀장님…
   źródło: BattleAnnouncerDlg/Announcer_LCE_45.json :: dataList[id=announcer_cheer_45_2].dlg
   EN: - Too many battle tests? Well, that's because—\n- The reports suggested a high level of interest in these "Mirror Dungeons," so I designed the tests around similar experiences.\n- That's like saying we like working overtime just because we do it all the time, Boss...
   PL: - Za dużo testów bojowych? No, to dlatego, że...\n- Raporty sugerowały wysoki poziom zainteresowania tymi «Lochami Lustra», więc zaprojektowałem testy na bazie podobnych doświadczeń.\n- To jak mówić, że lubimy pracę po godzinach, tylko dlatego, że ciągle ją wykonujemy, Szefie...
