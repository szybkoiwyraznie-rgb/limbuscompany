# Zwrotka AI K02 — etykiety odporności wg gry (Fatal → Zabójcza)

Korekta (E-089): angielskie etykiety odporności w tekstach AI zastąpione etykietami z gry (`ResistText`: Fatal → Zabójcza, Weak → Słaba; `paczki_ai/SLOWNIK_TERMINOW.md`). Pozostała treść bez zmian. Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `Skills` · elementów: 1

1. [AI · desc] 메인 타겟이 아군이면, 아래 효과가 적용됨\n- 이 공격에 한해 관통 속성 내성을 취약으로 변경함
   źródło: Skills_personality-01.json :: dataList[id=1011303].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1011303].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: If the main target is an ally, activate the following effects:\n- The main target's Pierce Resistance becomes Fatal against this attack
   PL: Jeżeli głównym celem jest sojusznik, aktywują się następujące efekty:\n- Odporność głównego celu na Kłucie staje się Zabójcza dla tego ataku
