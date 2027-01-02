# Sezony, Przepustka Limbus (Battle Pass), Noc Walpurgii i wydarzenia specjalne — Limbus Company

Teksty wydarzeń sezonowych, misji Nocy Walpurgii, wydarzeń Intervallo, trybów specjalnych oraz nagród logowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenia i Przepustka: LimtochessUI
- plik gry: `LimtochessUI.json`

1. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_choice_desc] — tekst] {0}의 E.G.O를 교체하시겠습니까?\n· 교체하기 : {1} '{2}' · '{3}' → E.G.O 범용 조각 {4}개\n· 조각으로 받기 : {1} '{3}' · '{2}' → E.G.O 범용 조각 {4}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_choice_desc].content
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, \n
   EN: Replace {0}'s E.G.O?\n · Replacing: {1} "{2}", convert "{3}" into {4} Universal E.G.O Sliver(s)\n · Receiving: {1} "{3}", convert "{2}" into {4} Universal E.G.O Sliver(s)
   PL: Wymienić E.G.O: {0}?\n· Wymiana: {1} ‘{2}’ · ‘{3}’ → odłamki E.G.O: {4}\n· Odłamki: {1} ‘{3}’ · ‘{2}’ → odłamki E.G.O: {4}
2. [Wydarzenia i Przepustka [limtochess_final_ego_generic_shards] — tekst] E.G.O 범용 조각 개수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_ego_generic_shards].content
   limit: do 120 znaków
   EN: Universal E.G.O Sliver
   PL: Liczba uniwersalnych odłamków E.G.O
3. [Wydarzenia i Przepustka [limtochess_egogrowth_notice_max] — tekst] 모든 E.G.O가 이미 최고 단계입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_notice_max].content
   limit: do 120 znaków
   EN: All E.G.O already at max Threadspin.
   PL: Wszystkie E.G.O są już na najwyższym etapie.
4. [Wydarzenia i Przepustka [limtochess_notice_ego_tier_up] — tekst] {0} E.G.O의 환상 해석 단계가 {1}단계에서 {2}단계로 상승했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_ego_tier_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} E.G.O Threadspun: Threadspin Tier {1} → Tier {2}
   PL: E.G.O {0}: etap interpretacji wzrósł z {1} do {2}.
