# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialPopUpDesc` · elementów: 2

1. [AI · content] 행동 슬롯은 최대 12개로 매 턴마다 전투에 참여한 인격의 <흐트러짐>, <패닉>, <에고 침식>상태에 관계 없이 전투 편성 순서에 따라 스킬 슬롯이 추가됩니다.\n이전 턴에 증가한 인원이 있다면, 제외하고 다른 인격의 슬롯이 무작위로 증가합니다.\n모든 인격이 한 번씩 증가했다면, 처음과 같이 무작위로 슬롯이 증가합니다.\n전투가 진행됨에 따라 적 슬롯도 증가합니다.
   źródło: TutorialPopUpDesc.json :: dataList[id=tutorial_adding_slot_1].content
   EN: On the Dashboard, a new column is added for one Sinner at a time each turn in the order they were deployed, up to a total of 12.\nSinners that have gained one will not receive another until all of their allies gain one of their own.\nOnce every Sinner has an additional column, they are all once again eligible.\nEnemies also gain additional slots as the battle goes on.
   PL: Liczba slotów akcji wynosi maksymalnie 12; w każdej turze uczestnicy otrzymują dodatkowy slot zgodnie z kolejnością rozstawienia — niezależnie od „Przełamania”, „Paniki” czy „Korozji E.G.O”.\nPomijani są ci, którzy zyskali już slot w poprzednich turach, dopóki każdy uczestnik nie otrzyma po jednym.\nGdy wszyscy zyskają po slocie, cykl naliczania zaczyna się od nowa.\nW miarę trwania walki rośnie również liczba slotów wrogów.

2. [AI · content] 메피스토펠레스에는 추출이라는 기능이 있습니다.\n추출을 통해 다양한 인격과 E.G.O를 수집할 수 있죠.
   źródło: TutorialPopUpDesc.json :: dataList[id=ui_tutorial_4_1].content
   EN: One of Mephistopheles' various functions is 'Extraction'.\nYou can collect various Identities and E.G.O from here.
   PL: Mephistopheles dysponuje funkcją zwaną Ekstrakcją.\nDzięki Ekstrakcji możesz zdobywać rozmaite Tożsamości oraz E.G.O.
