# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `DanteAbility` · elementów: 1

1. [AI · desc] - 적용 효과\n • 기본 공격 스킬과 반격 스킬의 코인이 파괴 불가 코인으로 변경되고, 스킬 피해량 증가 및 위력 증가\n • 피격 시 흐트러짐 상태가 되지 않고, 최소 체력이 10으로 고정됨\n • 기본 스킬로 가한 피해량의 일정 수치만큼 체력 회복\n- 이미 사망하였거나 조작 불가, 행동 불가인 캐릭터는 선택할 수 없습니다.
   źródło: DanteAbility-a1c9p3.json :: dataList[id=60101].desc
   EN: - Applied Effects:\n • Base Attack Skill Coins and Counter Skill Coins deal more Skill damage, gain Power, and are converted into Unbreakable Coins\n • When hit, does not become Staggered. Minimum HP is fixed to 10\n • Heal HP by a certain percentage of damage dealt with Base Skills\n- Units that are killed, cannot be controlled, or immobilized cannot be selected.
   PL: - Nakładane efekty:\n • Monety umiejętności ataku podstawowego oraz kontrataku zmieniają się w Monety Niezniszczalne oraz zyskują premię do Mocy i obrażeń\n • Jednostka nie wpada w Przełamanie przy trafieniu, a jej minimalne PŻ zostają ustalone na 10\n • Leczy PŻ o część obrażeń zadanych umiejętnościami podstawowymi\n- Nie można wybrać jednostek poległych, niekontrolowalnych ani niezdolnych do działania.
