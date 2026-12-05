# Zwrotka AI K02 — etykiety odporności wg gry (Fatal → Zabójcza)

Korekta (E-089): angielskie etykiety odporności w tekstach AI zastąpione etykietami z gry (`ResistText`: Fatal → Zabójcza, Weak → Słaba; `paczki_ai/SLOWNIK_TERMINOW.md`). Pozostała treść bez zmian. Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `TutorialPopUpDesc` · elementów: 1

1. [AI · content] 환상체 부위는 체력이 0이 되면  <부위파괴>가 됩니다.\n부위 파괴가 되면 해당 부위가 가지고 있는 모든 물리 내성이 취약 상태가 됩니다.\n부위에 따라 파괴 시 스킬을 사용하지 못하거나, 패시브가 사라지는 경우도 있습니다.\n부위 파괴 시 환상체에 따라 흉폭해지거나 파괴된 부위가 재생할 수 있습니다.
   źródło: TutorialPopUpDesc.json :: dataList[id=tutorial_dungeon_ab_destroypart_1].content
   EN: When the HP of a body part is reduced to 0, it is <Broken>.\nA broken part becomes vulnerable to all physical attack types.\nSome parts may lose certain skills or passives after breaking.\nDo note that some Abnormalities have regenerative parts, as well as that breaking certain ones may instead enrage an Abnormality.
   PL: Gdy PŻ części Anomalii spadną do 0, następuje „Zniszczenie części”.\nWszystkie odporności fizyczne zniszczonej części zmieniają się na „Zabójczą”.\nZależnie od części jej zniszczenie może zablokować niektóre umiejętności lub usunąć pasywki.\nNiektóre Anomalie po utracie części wpadają w szał albo regenerują zniszczoną część.
