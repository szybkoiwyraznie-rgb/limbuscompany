# Samouczki (Tutorials), wskazówki na ekranie ładowania i podpowiedzi po porażce — Limbus Company

Instrukcje mechanik walki i Lochu Lustra oraz wskazówki taktyczne wyświetlane graczowi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Samouczek i wskazówki: TutorialMainUIText
- plik gry: `TutorialMainUIText.json`

1. [Samouczek i wskazówki [TutoBossraid_P7_D2] — tekst] 편성 하나당 각 전투에 정해진 턴 수 만큼 전투를 진행할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoBossraid_P7_D2].content
   limit: do 120 znaków
   EN: Turn limits are applied to each Team Loadout.
   PL: Jeden skład może w każdej walce walczyć przez ustaloną liczbę tur.
2. [Samouczek i wskazówki [TutoBossraid_P8_D2] — tekst] 전투 진행 중 정해진 턴 수가 넘거나 전투 종료를 선택하면 보스의 페이즈와 체력 상태, 남은 E.G.O 자원이 저장되고 다음 편성으로 이어서 진행할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoBossraid_P8_D2].content
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Exceeding the turn limit or opting to end the battle on your current loadout will save the state of battle progression (Boss Unit's Combat Phase, Boss Unit's HP, and E.G.O Resources owned).\n\nYou may continue progressing through the battle with the next loadout.
   PL: Po przekroczeniu ustalonej liczby tur lub wybraniu zakończenia walki zapisywane są faza i stan HP bossa oraz pozostałe zasoby E.G.O, a walkę można kontynuować kolejnym składem.
