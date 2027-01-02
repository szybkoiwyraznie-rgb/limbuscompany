# Loch Lustra (Mirror Dungeon), Kolej Refrakcji (Refraction Railway) i pozostałe tryby — Limbus Company

Motywy pięter, wzmocnienia startowe, stacje Kolei Refrakcji, interfejs Lochu Lustra, Ekstrakcji Nici i ekspedycji.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tryby lochów i Kolei Refrakcji: BossRaidUI-5
- plik gry: `BossRaidUI-5.json`

1. [Tryby lochów i Kolei Refrakcji [boss_raid_10005_banner_title] — tekst] 절차탁춘
   źródło: BossRaidUI-5.json :: dataList[id=boss_raid_10005_banner_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Spring\nCultivation
   PL: Wiosenne szlify
2. [Tryby lochów i Kolei Refrakcji [boss_raid_10005_boss_title] — tekst] 취수야객
   źródło: BossRaidUI-5.json :: dataList[id=boss_raid_10005_boss_title].content
   limit: do 120 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
3. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_desc_10005] — tekst] - ‘사영전투][투전영사’는 <color=#ff0000>고난이도 콘텐츠</color>로,\n인격과 E.G.O를 권장 사양에 맞추어 <color=#ff0000>충분히 성장시킨 후 도전</color>하는 것을 권장드립니다.\n(※ 지원 인격은 사용할 수 없습니다.)\n\n- 보스 전투마다 특별한 효과가 반영됩니다.\n사영 효과는 모든 난이도, <color=#f8c200>고난은 Hard 난이도</color>에서만 적용됩니다.\n\n- 전투에서는 최대 <color=#f8c200>3개의 편성</color>을 순차적으로 사용할 수 있습니다.\n단, 이전 편성에 포함된 인격은 이후 편성에서 다시 사용할 수 없습니다.\n\n- 편성 하나당 최대 <color=#f8c200>99턴</color> 동안 전투를 진행할 수 있습니다.\n전투 진행 중 99턴이 넘거나 전투 종료를 선택하면\n보스의 페이즈와 체력, 정신력, 남은 E.G.O 자원이 저장되고\n다음 편성으로 이어서 진행할 수 있습니다.\n(※ 보스의 패턴, 보스 이외 적들의 체력과 정신력, 적들이 보유한 일부 효과는 저장되지 않습니다.)\n\n- 두 번째 편성부터는 입장할 때 누적 턴수에 비례하여\n<color=#f8c200>시작 정신력이 증가</color>합니다 (※ 턴당 5).\n\n빼기 코인을 사용하는 인격의 경우에는 시작 정신력이 음수 값으로 적용됩니다 (※ 턴당 -5, 최소 -25).
   źródło: BossRaidUI-5.json :: dataList[id=boss_raid_rule_popup_desc_10005].content
   limit: do 1530 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, <color=#f8c200>, \n
   EN: - "Reflectrial][lairtcelfeR" is a <color=#ff0000>high-difficulty challenge</color>.\nLevel up and Uptie/Threadspin your Identities and E.G.O to <color=#ff0000>meet the recommended specs</color> before entering the battle.\n(※ Support Identities cannot be used.)\n\n- Each boss battle features unique effects.\n"Shade of Reflection" effects apply on all difficulties.\n<color=#f8c200>"Tribulation" effects apply on Hard Difficulty only.</color>\n\n- Reflectrial][lairtcelfeR battles <color=#f8c200>allow a maximum of 3 Team Loadouts</color> to be used in order.\nHowever, Identities assigned to a previous loadout cannot be reused in subsequent Loadouts.\n\n- <color=#f8c200>A 99-turn limit</color> is applied to each Team Loadout.\nExceeding 99 turns or opting to end the battle on your current loadout will save the state of battle progression (Boss Unit's Combat Phase, HP, and SP; as well as E.G.O Resources owned). You may continue progressing through the battle with the next loadout.'\n(※ The Boss unit's pattern, the non-Boss enemies' HP and SP, and certain status effects on enemies are not saved)\n\n- Starting from the second Loadout, <color=#f8c200>the starting SP of your team increases</color> upon entering the battle, based on the cumulative Turn count (※ 5 per turn).\n\nMinus Coin Identities start with negative SP numbers instead (※ -5 per turn, min -25).
   PL: - “Bój odbić][ićbdo jóB” to <color=#ff0000>treść o wysokim poziomie trudności</color>:\nzalecamy <color=#ff0000>najpierw dostatecznie rozwinąć</color> Tożsamości i E.G.O do zalecanych parametrów.\n(※ Nie można używać Tożsamości wsparcia.)\n\n- Każda walka z bossem ma własne efekty.\nEfekty Odbicia działają na wszystkich poziomach trudności, a <color=#f8c200>Trudy tylko na poziomie Hard</color>.\n\n- W walce można użyć po kolei maks. <color=#f8c200>3 składów</color>.\nTożsamości z wcześniejszego składu nie można użyć w kolejnych.\n\n- Każdy skład może walczyć maks. przez <color=#f8c200>99 tur</color>.\nPo przekroczeniu 99 tur lub wybraniu zakończenia walki\nzapisywane są faza, HP i Poczytalność bossa oraz pozostałe zasoby E.G.O,\na walkę można kontynuować kolejnym składem.\n(※ Wzorce bossa, HP i Poczytalność pozostałych wrogów oraz część efektów wrogów nie są zapisywane.)\n\n- Od drugiego składu <color=#f8c200>początkowa Poczytalność rośnie</color> przy wejściu\nproporcjonalnie do łącznej liczby tur (※ 5 na turę).\n\nDla Tożsamości z Monetami Ujemnymi początkowa Poczytalność jest ujemna (※ -5 na turę, min. -25).

## Tryby lochów i Kolei Refrakcji: MirrorDungeonRentalName
- plik gry: `MirrorDungeonRentalName.json`

4. [Tryby lochów i Kolei Refrakcji [41] — tekst] 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=41].content
   limit: do 120 znaków
   EN: Rupture
   PL: Rozerwanie
