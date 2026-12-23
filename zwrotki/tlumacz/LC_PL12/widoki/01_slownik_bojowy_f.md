# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część f) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Statusy i efekty bojowe — Bufs-a1c10p3
- plik gry: `Bufs-a1c10p3.json`

1. [Status [GoldenHideWarderFirstPhase] — nazwa] 박동
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenHideWarderFirstPhase]`
   limit: do 40 znaków
   EN: Thumping Pulse
   PL: Puls
2. [Status [GoldenHideWarderFirstPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 합 위력 +1, 받는 피해량 -25%\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Clash Power +1, take -25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Siła starcia +1, otrzymywane obrażenia -25%\n- Znika na koniec tury
3. [Status [GoldenHideWarderFirstPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].summary
   limit: do 120 znaków
   EN: Gain Clash Power, take less damage
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia
4. [Status [GoldenHideWarderFirstPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: The domain of life. The will of change and birth.
   PL: Władza życia. Wola przemiany i narodzin.
5. [Status [GoldenFabricWarderFirstPhase] — nazwa] 정지
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenFabricWarderFirstPhase]`
   limit: do 40 znaków
   EN: Stillness
   PL: Zatrzymanie
6. [Status [GoldenFabricWarderFirstPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +1, 가하는 피해량 +15%\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +1, deal +15% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +1, zadawane obrażenia +15%\n- Znika na koniec tury
7. [Status [GoldenFabricWarderFirstPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].summary
   limit: do 120 znaków
   EN: Gain Final Power, deal more damage
   PL: Wzrost mocy końcowej i zadawanych obrażeń
8. [Status [GoldenFabricWarderFirstPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: The domain of death. The urge for conservation and stillness.
   PL: Władza śmierci. Popęd ku zachowaniu i bezruchowi.
9. [Status [MeursaultBuffWarderFirstPhase] — nazwa] 이방인
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].name
   kontekst: identyfikator statusu w tekstach: `[MeursaultBuffWarderFirstPhase]`
   limit: do 40 znaków
   EN: The Stranger
   PL: Obcy
10. [Status [MeursaultBuffWarderFirstPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 간수와 합 진행 시,\n· 합 위력 +1\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 20%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 2개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- When Clashing against the Warden:\n · Clash Power +1\n · Deal +(missing HP percentage on self / 2)% damage (max 20%)\n · On Clash Win, gain 1 E.G.O resource for each of the 2 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- W starciu ze Strażnikiem Więziennym:\n· Siła starcia +1\n· Obrażenia +(odsetek własnego utraconego HP/2)% (maks. 20%)\n· Po wygranym starciu zyskuje łącznie 2 zasoby E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Odwrót niemożliwy
11. [Status [MeursaultBuffWarderFirstPhase] — podsumowanie] 간수와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and deal more damage when Clashing with the Warden\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: W starciu ze Strażnikiem Więziennym wzrost siły starcia i obrażeń\nBez przełamania; nie ginie, dopóki żyje inny sojusznik
12. [Status [MeursaultBuffWarderFirstPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderFirstPhase].flavor
   limit: do 120 znaków
   EN: Was I an alien, a foreign element in both the department store and the City?
   PL: Czy w domu towarowym, tak jak w Mieście, byłem kimś odmiennym, czy ciałem obcym?
13. [Status [UnstableConnection] — nazwa] 불안정한 현현
   źródło: Bufs-a1c10p3.json :: dataList[id=UnstableConnection].name
   kontekst: identyfikator statusu w tekstach: `[UnstableConnection]`
   limit: do 40 znaków
   EN: Precarious Theophany
   PL: Niestabilna Manifestacja
14. [Status [UnstableConnection] — opis] - 최댓값 : 2\n- 턴 시작 시, (수치 x 4)만큼 합 위력 감소, 취약 얻음\n- 턴 종료 시, (45 - 현재 정신력)/2만큼 정신력 회복(소수점 버림)하고 수치 1 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=UnstableConnection].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Turn Start: Gain (Stack x 4) Clash Power Down and Fragile\n- Turn End: Heal ((45 - current SP) / 2) SP (rounded down); then, lose 1 Stack
   PL: - Maks. wartość: 2\n- Na początku tury siła starcia -(wartość x 4), Podatność\n- Na koniec tury odzyskuje (45 - Poczytalność)/2 pkt Poczytalności (w dół), wartość -1
15. [Status [UnstableConnection] — podsumowanie] 턴 시작 시 합 위력 감소, 취약 얻음\n턴 종료 시 정신력 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=UnstableConnection].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power Down and Fragile at Turn Start\nHeal SP at Turn End
   PL: Na początku tury spadek siły starcia i Podatność\nNa koniec tury odzyskanie Poczytalności
16. [Status [UnstableConnection] — tekst klimatyczny] “어휴. 하필 이럴 때 연결이…”
   źródło: Bufs-a1c10p3.json :: dataList[id=UnstableConnection].flavor
   limit: do 120 znaków
   EN: "*sigh* Bad time for connection issues..."
   PL: “Ech. Że też akurat teraz to połączenie…”
17. [Status [Dominion] — nazwa] 시지프 시스템 보존
   źródło: Bufs-a1c10p3.json :: dataList[id=Dominion].name
   kontekst: identyfikator statusu w tekstach: `[Dominion]`
   limit: do 40 znaków
   EN: Sisyphe System Preservation
   PL: Zachowanie Systemu Sisyphe
18. [Status [Dominion] — opis] - 최댓값 : 25\n- 가하는 피해량 +(수치)% (최대 25%)\n- 받는 피해량 -(수치)% (최대 25%)
   źródło: Bufs-a1c10p3.json :: dataList[id=Dominion].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 25\n- Deal +(Stack)% damage (max 25%)\n- Take -(Stack)% damage (max 25%)
   PL: - Maks. wartość: 25\n- Zadawane obrażenia +(wartość)% (maks. 25%)\n- Otrzymywane obrażenia -(wartość)% (maks. 25%)
19. [Status [Dominion] — podsumowanie] 가하는 피해량 증가, 받는 피해량 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=Dominion].summary
   limit: do 120 znaków
   EN: Deal more and take less damage
   PL: Większe zadawane i mniejsze otrzymywane obrażenia
20. [Status [Dominion] — tekst klimatyczny] “다른 구역에서 와서 그런가? 왜 이렇게 몰라주는지 모르겠군. 시지프 탑이 무너지면, 말레우스 말레피카룸이니 뭐니 하는 놈들이… 하아.”\n\n“이방인들이 다 그렇지 뭐. N사 사정이나 세상 돌아가는 거엔 관심도 없고. 어휴… 됐다, 됐어. 어디 끝까지 해보자고.”
   źródło: Bufs-a1c10p3.json :: dataList[id=Dominion].flavor
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Is it because you're from another District or something? How do you people still not get it? If Sisyphe Tower goes down, those Malleus Maleficarum or whatever they're called are going to—*sigh*"\n\n"Same old strangers and outsiders, I suppose. You people don't give two hoots what happens to N Corp. or what the world is coming to. Ugh... never mind. Now let's see just how far you're willing to take this."
   PL: “Może dlatego, że są z innej strefy? Nie pojmuję, czemu tak do nich nie dociera. Jeśli Wieża Sisyphe runie, te typki od Malleus Maleficarum i innych… ech.”\n\n“Obcy już tacy są. Ani sprawy N Corp., ani to, co dzieje się na świecie, ich nie obchodzi. Ech… dość już, dość. Zobaczmy, kto wytrzyma do końca.”
21. [Status [BlackStigmata] — nazwa] 죄악감
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata].name
   kontekst: identyfikator statusu w tekstach: `[BlackStigmata]`
   limit: do 40 znaków
   EN: Compunction
   PL: Poczucie Grzechu
22. [Status [BlackStigmata] — opis] - 정신력이 있는 대상이면, 패닉 유형이 '죄악감'으로 변경됨\n- 정신력이 없는 대상이면, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨\n\n※ 죄악감 패닉 효과\n- 사기 저하 : 속도 최솟값, 최댓값 -1, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 패닉 : 속도 최솟값, 최댓값 -2, 자신보다 속도가 높은 대상에게 받는 피해량 +15%
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: Panic Type changes to "Compunction"\n- Non-SP Units: Take +10% damage from targets with faster Speed than self\n- Turn End: Lose 1 Stack\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value\n- Apply the "Units without SP" conditional to certain enemies that have SP but cannot change their Panic Types\n\n※ Compunction Panic Effect:\n- Low Morale: Min & Max Speed -1; take +10% damage from targets with faster Speed than this unit's\n- Panic: Min & Max Speed -2; take +15% damage from targets with faster Speed than this unit's
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Poczucie Grzechu’\n- U celów bez Poczytalności obrażenia otrzymywane od szybszych od nich +10%\n- Na koniec tury maleje o 1\n- Efekt się nie sumuje, tylko odnawia\n- U części wrogów z Poczytalnością, którym nie można zmienić typu paniki, działa jak u celów bez Poczytalności\n\n※ Efekt paniki Poczucie Grzechu\n- Niskie morale: min. i maks. szybkość -1, obrażenia otrzymywane od szybszych +10%\n- Panika: min. i maks. szybkość -2, obrażenia otrzymywane od szybszych +15%
23. [Status [BlackStigmata] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose Min & Max Speed\nTake more damage from targets with faster Speed than self
   PL: Spadek min. i maks. szybkości\nWiększe obrażenia otrzymywane od szybszych
24. [Status [BlackStigmata] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata].flavor
   limit: do 120 znaków
   EN: "You feel your sins crawling on your back."
   PL: ‘Czujesz, jak grzech wspina ci się po plecach.’
25. [Status [BlackStigmata_Main] — nazwa] 죄악감
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Main].name
   kontekst: identyfikator statusu w tekstach: `[BlackStigmata_Main]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Status [BlackStigmata_Main] — opis] - 정신력이 있는 대상이면, 패닉 유형이 '죄악감'으로 변경됨\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Main].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: Change their Panic Type to "Compunction"\n- Turn End: Lose 1 Stack
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Poczucie Grzechu’\n- Na koniec tury maleje o 1
27. [Status [BlackStigmata_Main] — podsumowanie] 패닉 유형이 '죄악감'으로 변경
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Main].summary
   limit: do 120 znaków
   EN: Change Panic Type to "Compunction"
   PL: Typ paniki zmienia się na ‘Poczucie Grzechu’
28. [Status [BlackStigmata_Main] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Main].flavor
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Status [BlackStigmata_Sub] — nazwa] 죄악감
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Sub].name
   kontekst: identyfikator statusu w tekstach: `[BlackStigmata_Sub]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Status [BlackStigmata_Sub] — opis] - 정신력이 없는 대상이면, 자신보다 속도가 높은 대상에게 받는 피해량 +10%\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Sub].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Non-SP Units: Take +10% damage from targets with faster Speed than self\n- Turn End: Lose 1 Stack
   PL: - U celów bez Poczytalności obrażenia otrzymywane od szybszych od nich +10%\n- Na koniec tury maleje o 1
31. [Status [BlackStigmata_Sub] — podsumowanie] 자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Sub].summary
   limit: do 120 znaków
   EN: Take more damage from targets with faster Speed than self
   PL: Większe obrażenia otrzymywane od szybszych
32. [Status [BlackStigmata_Sub] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Sub].flavor
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Status [BlackStigmata_LowMorale] — nazwa] 죄악감
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BlackStigmata_LowMorale]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Status [BlackStigmata_LowMorale] — opis] - 사기 저하\n- 속도 최솟값, 최댓값 -1, 자신보다 속도가 높은 대상에게 받는 피해량 +10%
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Min & Max Speed -1; take +10% damage from targets with faster Speed than self
   PL: - Niskie morale\n- Min. i maks. szybkość -1, obrażenia otrzymywane od szybszych +10%
35. [Status [BlackStigmata_LowMorale] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].summary
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Status [BlackStigmata_LowMorale] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_LowMorale].flavor
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Status [BlackStigmata_Panic] — nazwa] 죄악감
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BlackStigmata_Panic]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Status [BlackStigmata_Panic] — opis] - 패닉\n- 속도 최솟값, 최댓값 -2, 자신보다 속도가 높은 대상에게 받는 피해량 +15%
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Min & Max Speed -2; take +15% damage from targets with faster Speed than self
   PL: - Panika\n- Min. i maks. szybkość -2, obrażenia otrzymywane od szybszych +15%
39. [Status [BlackStigmata_Panic] — podsumowanie] 속도 최솟값, 최댓값 감소\n자신보다 속도가 높은 대상에게 받는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Panic].summary
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Status [BlackStigmata_Panic] — tekst klimatyczny] ‘당신은 죄악이 등을 타고 오르는 것을 느꼈다.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BlackStigmata_Panic].flavor
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Status [GoldenHideWarderSecondPhase] — nazwa] 박동
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenHideWarderSecondPhase]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Status [GoldenHideWarderSecondPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 이 효과를 보유한 수감자가 간수의 <color=#ff6000><mark=#ff000040><b><u>‘사형 집행’</u></b></mark></color> 스킬과 <color=#ff6000><mark=#ff000040><b><u>합하여 승리</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 250%만큼 보호막</u></b></mark></color> 얻음 (간수의 ‘사형 집행’ 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함)\n- 합 위력 +2, 받는 피해량 -25%\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Turn Start: A random Sinner gains this effect\n- On Clash Win, if the Sinner who has this effect <color=#ff6000><mark=#ff000040><b><u>won the Clash</u></b></mark></color> against the Warden's <color=#ff6000><mark=#ff000040><b><u>"Death Unto the Condemned"</u></b></mark></color> Skill, gain <color=#ff6000><mark=#ff000040><b><u>Shield equal to 250% of the Sinner's max HP</u></b></mark></color> (Shield gained from this effect is removed from the Sinner's total Shield at Attack End of the Warden's "Death Unto the Condemned")\n- Clash Power +2, take -25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Jeśli Grzesznik z tym efektem <color=#ff6000><mark=#ff000040><b><u>wygra starcie</u></b></mark></color> z umiejętnością <color=#ff6000><mark=#ff000040><b><u>‘Wykonanie wyroku’</u></b></mark></color> Strażnika Więziennego, zyskuje <color=#ff6000><mark=#ff000040><b><u>Tarczę równą 250% maks. HP</u></b></mark></color> (po ataku ‘Wykonanie wyroku’ Tarcza z tego efektu jest odejmowana)\n- Siła starcia +2, otrzymywane obrażenia -25%\n- Znika na koniec tury
43. [Status [GoldenHideWarderSecondPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소\n'사형 집행'과 합 승리 시 보호막 얻음
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and take less damage\nOn Clash Win against "Death Unto the Condemned", gain Shield
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia\nTarcza po wygranym starciu z ‘Wykonaniem wyroku’
44. [Status [GoldenHideWarderSecondPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderSecondPhase].flavor
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Status [GoldenFabricWarderSecondPhase] — nazwa] 정지
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenFabricWarderSecondPhase]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Status [GoldenFabricWarderSecondPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +2, 가하는 피해량 +25%\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +2, deal +25% damage\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +2, zadawane obrażenia +25%\n- Znika na koniec tury
47. [Status [GoldenFabricWarderSecondPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].summary
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Status [GoldenFabricWarderSecondPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderSecondPhase].flavor
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Status [MeursaultBuffWarderSecondPhase] — nazwa] 이방인
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[MeursaultBuffWarderSecondPhase]`
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Status [MeursaultBuffWarderSecondPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +1\n- 간수와 합 진행 시,\n· 합 위력 +2\n· 피해량 +(자신의 잃은 체력 비율/2)% (최대 40%)\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 2 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +1\n- When Clashing against the Warden:\n · Clash Power +2\n · Deal +(missing HP percentage on self / 2)% damage (max 40%)\n · On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 2 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i maks. szybkość +1\n- W starciu ze Strażnikiem Więziennym:\n· Siła starcia +2\n· Obrażenia +(odsetek własnego utraconego HP/2)% (maks. 40%)\n· Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 2 (bez limitu na walkę)\n- Odwrót niemożliwy
51. [Status [MeursaultBuffWarderSecondPhase] — podsumowanie] 간수와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].summary
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Status [MeursaultBuffWarderSecondPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderSecondPhase].flavor
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Status [EncompassingVoiceSecondPhase] — nazwa] 검은 신의 목소리
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[EncompassingVoiceSecondPhase]`
   limit: do 40 znaków
   EN: Voice of the Obsidian God
   PL: Głos Czarnego Boga
54. [Status [EncompassingVoiceSecondPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1 얻음 (최대 4)\n- 자신의 스킬 효과로 보존 횟수를 소모하거나 획득하면 그 수치만큼 증가 (턴당 최대 40, 보존 횟수 최대치를 초과하여 얻는 수치 포함)\n- 턴 종료 시, 10 증가\n- 수치가 100이 되면, 다음 턴에 검은 신의 권능으로 변경됨
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up for every 20 Stacks (max 4)\n- Gain Stack equal to Preservation Count this unit consumes or gains due to its Skill effects (max 40 per turn; this effect's Stack is gained regardless of Preservation's max Count)\n- Turn End: Gain 10 Stacks\n- At 100 Stacks, convert this effect into "Divinity of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 4)\n- Rośnie o tyle, ile własne efekty umiejętności zużywają lub dają licznika Zachowania (maks. 40 na turę, wliczając nadwyżkę ponad maks. licznik Zachowania)\n- Na koniec tury rośnie o 10\n- Gdy wartość wynosi 100, w następnej turze zmienia się w Potęgę Czarnego Boga
55. [Status [EncompassingVoiceSecondPhase] — podsumowanie] 수치에 따라 공격 레벨 증가\n수치가 최대가 되면 검은 신의 권능으로 변경
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level based on Stack\nAt max Stack, converted into "Divinity of the Obsidian God"
   PL: Wzrost poziomu ataku zależny od wartości\nPrzy maks. wartości zmienia się w Potęgę Czarnego Boga
56. [Status [EncompassingVoiceSecondPhase] — tekst klimatyczny] 보존의 규율을 설파하는 목소리.\n다시 야만으로 돌아갈 수는 없다.
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceSecondPhase].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A voice preaching the Rule of Conservation.\nThere can be no return to barbarism.
   PL: Głos głoszący dyscyplinę zachowania.\nNie ma już powrotu do dzikości.
57. [Status [EncompassingVoiceThirdPhase] — nazwa] 검은 신의 목소리
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[EncompassingVoiceThirdPhase]`
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Status [EncompassingVoiceThirdPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1 얻음 (최대 4)\n- 자신의 스킬 효과로 보존 횟수를 소모하거나 획득하면 그 수치만큼 증가 (턴당 최대 40, 보존 횟수 최대치를 초과하여 얻는 수치 포함)\n- 턴 종료 시, 10 증가\n- 수치가 100이 되면, 다음 턴에 검은 신의 권능으로 변경됨
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Status [EncompassingVoiceThirdPhase] — podsumowanie] 수치에 따라 공격 레벨 증가\n수치가 최대가 되면 검은 신의 권능으로 변경
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].summary
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Status [EncompassingVoiceThirdPhase] — tekst klimatyczny] 보존의 규율을 설파하는 목소리.\n다시 야만으로 돌아갈 수는 없다.
   źródło: Bufs-a1c10p3.json :: dataList[id=EncompassingVoiceThirdPhase].flavor
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Status [SpreadingVoiceSecondPhase] — nazwa] 검은 신의 권능
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[SpreadingVoiceSecondPhase]`
   limit: do 40 znaków
   EN: Divinity of the Obsidian God
   PL: Potęga Czarnego Boga
62. [Status [SpreadingVoiceSecondPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음 (각각 최대 4)\n- 모든 스킬의 코인이 파괴 불가 코인으로 변경됨\n- 수치가 0이 되면, 다음 턴에 검은 신의 목소리로 변경됨
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 20 Stacks (max 4 respectively)\n- Convert all Skill Coins into Unbreakable Coins\n- At 0 Stacks, convert this effect into "Voice of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (każdy maks. 4)\n- Monety wszystkich umiejętności zmieniają się w Niezniszczalne Monety\n- Gdy wartość wynosi 0, w następnej turze zmienia się w Głos Czarnego Boga
63. [Status [SpreadingVoiceSecondPhase] — podsumowanie] 모든 스킬의 코인이 파괴 불가 코인으로 변경\n수치에 따라 공격 레벨, 방어 레벨 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Convert all Skill Coins into Unbreakable Coins\nGain Offense Level and Defense Level based on Stack
   PL: Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\nWzrost poziomu ataku i obrony zależny od wartości
64. [Status [SpreadingVoiceSecondPhase] — tekst klimatyczny] 검은 신. 시지프 시스템에서 창조와 시간을 관장한다.
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceSecondPhase].flavor
   limit: do 120 znaków
   EN: The Obsidian God—He whose domain is creation and time itself within the Sisyphe System.
   PL: Czarny Bóg. W Systemie Sisyphe włada stworzeniem i czasem.
65. [Status [SpreadingVoiceThirdPhase] — nazwa] 검은 신의 권능
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[SpreadingVoiceThirdPhase]`
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Status [SpreadingVoiceThirdPhase] — opis] - 최댓값 : 100\n- 턴 시작 시 수치 20당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음 (각각 최대 4)\n- 모든 스킬의 코인이 파괴 불가 코인으로 변경됨 (적출 코인 제외)\n- 수치가 0이 되면, 다음 턴에 검은 신의 목소리로 변경됨
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 20 Stacks (max 4 respectively)\n- Convert all Skill Coins into Unbreakable Coins (excluding Excision Coins)\n- At 0 Stacks, convert this effect into "Voice of the Obsidian God" next turn
   PL: - Maks. wartość: 100\n- Na początku tury za każde 20 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 (każdy maks. 4)\n- Monety wszystkich umiejętności zmieniają się w Niezniszczalne Monety (z wyjątkiem monet ekscyzji)\n- Gdy wartość wynosi 0, w następnej turze zmienia się w Głos Czarnego Boga
67. [Status [SpreadingVoiceThirdPhase] — podsumowanie] 모든 스킬의 코인이 파괴 불가 코인으로 변경 (적출 코인 제외)\n수치에 따라 공격 레벨, 방어 레벨 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Convert all Skill Coins into Unbreakable Coins (excluding Excision Coins)\nGain Offense Level and Defense Level based on Stack
   PL: Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami (prócz monet ekscyzji)\nWzrost poziomu ataku i obrony zależny od wartości
68. [Status [SpreadingVoiceThirdPhase] — tekst klimatyczny] 검은 신. 시지프 시스템에서 창조와 시간을 관장한다.
   źródło: Bufs-a1c10p3.json :: dataList[id=SpreadingVoiceThirdPhase].flavor
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Status [LeaderVoiceSecondPhase] — nazwa] 시지프 형벌의 간수
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[LeaderVoiceSecondPhase]`
   limit: do 50 znaków
   EN: Warden of the Sisyphe Penalty
   PL: Strażnik Więzienny Kary Sisyphe
70. [Status [LeaderVoiceSecondPhase] — opis] - 최댓값 : 5\n- 수치 1당 공격 레벨 +1, 방어 레벨 +2\n- 수치가 3 이상이면, 스킬로 부여하는 못[형벌], 못[속죄] 부여량 +1
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Offense Level +1 and Defense Level +2 for every Stack\n- At 3+ Stacks, inflict +1 more "Nail [Punishment]" and "Nail [Penance]" using Skills
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości poziom ataku +1, poziom obrony +2\n- Jeśli wartość wynosi co najmniej 3, ilość nakładanych umiejętnościami Gwoździ [Kara] i Gwoździ [Pokuta] +1
71. [Status [LeaderVoiceSecondPhase] — podsumowanie] 수치에 따라 공격 레벨, 방어 레벨 증가\n수치 3 이상이면 못[형벌], 못[속죄] 부여량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level and Defense Level based on Stack\nAt 3+ Stack, inflict more "Nail [Punishment]" and "Nail [Penance]"
   PL: Wzrost poziomu ataku i obrony zależny od wartości\nPrzy wartości co najmniej 3 więcej nakładanych Gwoździ [Kara] i [Pokuta]
72. [Status [LeaderVoiceSecondPhase] — tekst klimatyczny] 뜻대로 행동하지 않는 자들에게 간수가 나타난다. 이것은 시스템이기 때문이다.
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceSecondPhase].flavor
   limit: do 130 znaków
   EN: The Warden appears before those who refuse to act as intended. For that is how the system works.
   PL: Przed tymi, którzy nie postępują wedle woli, staje strażnik. Albowiem jest to system.
73. [Status [ConfessionSecondPhase] — nazwa] 고해의 증거
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[ConfessionSecondPhase]`
   limit: do 40 znaków
   EN: Proof of Confession
   PL: Dowód Spowiedzi
74. [Status [ConfessionSecondPhase] — opis] - 다음 효과를 아울러 고해의 증거로 지칭함\n· 망치 못[단죄]\n· 망치 못[심판]\n· 못[형벌]\n· 못[속죄]
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionSecondPhase].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The following effects are collectively referred to as "Proof of Confession":\n · Hammernail [Condemnation]\n · Hammernail [Judgment]\n · Nail [Punishment]\n · Nail [Penance]
   PL: - Zbiorcza nazwa następujących efektów\n· Gwóźdź-Młot [Potępienie]\n· Gwóźdź-Młot [Sąd]\n· Gwóźdź [Kara]\n· Gwóźdź [Pokuta]
75. [Status [ConfessionSecondPhase] — podsumowanie] 간수가 부여하는 못과 망치 못을 아울러 지칭
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionSecondPhase].summary
   limit: do 120 znaków
   EN: Collectively refers to "Nails" and "Hammernails" the Warden inflicts
   PL: Zbiorcza nazwa gwoździ i gwoździ-młotów nakładanych przez Strażnika Więziennego
76. [Status [ConfessionSecondPhase] — tekst klimatyczny] 업보만큼 못을 박아, 속죄하였음을 증명하라.
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionSecondPhase].flavor
   limit: do 120 znaków
   EN: Drive in as many nails as thy sins demand, and prove thy repentance.
   PL: Wbij tyle gwoździ, ile waży twoja karma, i dowiedź, że winy są odkupione.
77. [Status [LeaderVoiceThirdPhase] — nazwa] 시지프 형벌의 신부
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[LeaderVoiceThirdPhase]`
   limit: do 50 znaków
   EN: Chaplain of the Sisyphe Penalty
   PL: Kapelan Kary Sisyphe
78. [Status [LeaderVoiceThirdPhase] — opis] - 최댓값 : 5\n- 수치 1당 공격 레벨 +2, 방어 레벨 +3\n- 수치가 3 이상이면, 스킬로 부여하는 못[Console] 부여량 +1
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Offense Level +2 and Defense Level +3 for every Stack\n- At 3+ Stacks, inflict +1 more "Nail [Console]" using Skills
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości poziom ataku +2, poziom obrony +3\n- Jeśli wartość wynosi co najmniej 3, nakładane umiejętnościami Gwoździe [Console] +1
79. [Status [LeaderVoiceThirdPhase] — podsumowanie] 수치에 따라 공격 레벨, 방어 레벨 증가\n수치 3 이상이면 못[Console] 부여량 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Offense Level and Defense Level based on Stack\nAt 3+ Stack, inflict more "Nail [Console]"
   PL: Wzrost poziomu ataku i obrony zależny od wartości\nPrzy wartości co najmniej 3 więcej nakładanych Gwoździ [Console]
80. [Status [LeaderVoiceThirdPhase] — tekst klimatyczny] 뜻대로 행동하지 않는 자들에게 신부가 나타난다. 이것은 시스템이기 때문이다.
   źródło: Bufs-a1c10p3.json :: dataList[id=LeaderVoiceThirdPhase].flavor
   limit: do 130 znaków
   EN: The Chaplain appears before those who refuse to act as intended. For that is how the system works.
   PL: Przed tymi, którzy nie postępują wedle woli, staje kapelan. Albowiem jest to system.
81. [Status [ConfessionThirdPhase] — nazwa] 〜
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[ConfessionThirdPhase]`
   limit: do 40 znaków
   EN: 〜
   PL: ~
82. [Status [ConfessionThirdPhase] — opis] - 다음 효과를 아울러 〜로 지칭함\n· 못[Exception]\n· 못[Breakpoint]\n· 못[Console]
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionThirdPhase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The following effects are collectively referred to as "〜":\n· Nail [Exception]\n· Nail [Breakpoint]\n· Nail [Console]
   PL: - Następujące efekty określa się łącznie jako ~\n· Gwóźdź [Exception]\n· Gwóźdź [Breakpoint]\n· Gwóźdź [Console]
83. [Status [ConfessionThirdPhase] — podsumowanie] 신부가 부여하는 못을 아울러 지칭
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionThirdPhase].summary
   limit: do 120 znaków
   EN: Collectively refers to "Nails" the Chaplain inflicts
   PL: Zbiorcza nazwa gwoździ nakładanych przez kapelana
84. [Status [ConfessionThirdPhase] — tekst klimatyczny] “너희가 이 시스템에 있으면 안 될 이물질이라는 걸 확실히 알겠군. 그러니까… 이제라도 매뉴얼을 봐야겠어. 규율과 규칙에는 없는 게 없거든.”
   źródło: Bufs-a1c10p3.json :: dataList[id=ConfessionThirdPhase].flavor
   limit: do 250 znaków
   EN: "Now I'm sure of it. You're all foreign elements that shouldn't be allowed into this system. I guess it's time I actually checked the manual. There's nothing the laws and rules don't account for."
   PL: “Teraz już mam pewność, że jesteście ciałem obcym, którego nie powinno być w tym systemie. Więc… pora wreszcie zajrzeć do instrukcji. W dyscyplinie i przepisach jest wszystko.”
85. [Status [ExecutionNailSecondPhase] — nazwa] 망치 못[심판]
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[ExecutionNailSecondPhase]`
   limit: do 40 znaków
   EN: Hammernail [Judgment]
   PL: Gwóźdź-Młot [Sąd]
86. [Status [ExecutionNailSecondPhase] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 5)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 5%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe (wartość x 5)% maks. HP</u></b></mark></color> (min. 10)\n· Jeśli na początku walki ma wyposażoną umiejętność obronną, otrzymuje połowę tych obrażeń i nie ginie ani nie ulega przełamaniu od tego efektu
87. [Status [ExecutionNailSecondPhase] — podsumowanie] 발동 시 고정 피해 입음\n수비 스킬 장착 시 피해 절반, 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activated, take fixed damage\nWhen Defense Skill is equipped, halve damage taken and this unit cannot be killed
   PL: Stałe obrażenia przy aktywacji\nZ umiejętnością obronną połowa obrażeń i brak śmierci
88. [Status [ExecutionNailSecondPhase] — tekst klimatyczny] 이는 못이되, 못이 아니요, 심판을 선고하는 망치일지니라.
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailSecondPhase].flavor
   limit: do 120 znaków
   EN: For this is a nail, yet no nail. 'Tis a hammer that pronounceth judgment.
   PL: To gwóźdź, a nie gwóźdź; to młot, który ogłasza wyrok.
89. [Status [RestrainingNailSecondPhase] — nazwa] 망치 못[단죄]
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[RestrainingNailSecondPhase]`
   limit: do 40 znaków
   EN: Hammernail [Condemnation]
   PL: Gwóźdź-Młot [Potępienie]
90. [Status [RestrainingNailSecondPhase] — opis] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 해당 턴 종료 시 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, and this effect expires at Turn End
   PL: - Maks. wartość: 9\n- Jeśli na początku tury ma ten efekt, popada w <color=#ff6000><mark=#ff000040><b><u>przełamanie</u></b></mark></color>\n· Po aktywacji efekt znika na koniec tury\n· Mając Puls, nie ulega przełamaniu od tego efektu, a efekt znika na koniec tej tury
91. [Status [RestrainingNailSecondPhase] — podsumowanie] 턴 시작 시 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered
   PL: Na początku tury stan przełamania\nZ efektem Puls brak przełamania
92. [Status [RestrainingNailSecondPhase] — tekst klimatyczny] 네가 뽑아내지 못한 못마다 네 업보의 증거가 되리니, 심판의 날이 도래하여 뽑히지 아니한 못들이 네 몸과 마음에 더욱 깊숙이 박히리라.
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailSecondPhase].flavor
   limit: do 250 znaków
   EN: Each nail thou hast failed to draw forth shall stand as witness to thy sins; and when the Day of Judgment cometh, every nail left within thee shall be driven deeper still into thy flesh and soul.
   PL: Każdy gwóźdź, którego nie wyrwiesz, stanie się dowodem twojej karmy, a gdy nadejdzie dzień sądu, niewyrwane gwoździe wbiją się jeszcze głębiej w twe ciało i duszę.
93. [Status [CeremonialNail] — nazwa] 못[형벌]
   źródło: Bufs-a1c10p3.json :: dataList[id=CeremonialNail].name
   kontekst: identyfikator statusu w tekstach: `[CeremonialNail]`
   limit: do 40 znaków
   EN: Nail [Punishment]
   PL: Gwóźdź [Kara]
94. [Status [CeremonialNail] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, 수치만큼 침잠 얻음
   źródło: Bufs-a1c10p3.json :: dataList[id=CeremonialNail].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", gain Sinking equal to Stack
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, zyskuje Zatonięcie o wartości efektu
95. [Status [CeremonialNail] — podsumowanie] 발동 시 침잠 얻음
   źródło: Bufs-a1c10p3.json :: dataList[id=CeremonialNail].summary
   limit: do 120 znaków
   EN: When activated, gain Sinking
   PL: Zyskuje Zatonięcie przy aktywacji
96. [Status [CeremonialNail] — tekst klimatyczny] 형벌은 규율과 규범을 어긴 자의 도덕적 가책이라.
   źródło: Bufs-a1c10p3.json :: dataList[id=CeremonialNail].flavor
   limit: do 120 znaków
   EN: For punishment is the pang of conscience borne by those who transgress rule and ordinance.
   PL: Kara to wyrzut sumienia tego, kto złamał dyscyplinę i normy.
97. [Status [MarkingNail] — nazwa] 못[속죄]
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].name
   kontekst: identyfikator statusu w tekstach: `[MarkingNail]`
   limit: do 40 znaków
   EN: Nail [Penance]
   PL: Gwóźdź [Pokuta]
98. [Status [MarkingNail] — opis] - 최댓값 : 9\n- ‘심판…! 선고…! 단죄…!’로 인하여 이 효과가 발동될 때, (수치 x 2)만큼 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Judgment... Sentencing... Condemnation!", raise Stagger Threshold by (Stack x 2)
   PL: - Maks. wartość: 9\n- Gdy ‘Sąd…! Wyrok…! Potępienie…!’ aktywuje ten efekt, otrzymuje obrażenia przełamania równe (wartość x 2)
99. [Status [MarkingNail] — podsumowanie] 발동 시 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].summary
   limit: do 120 znaków
   EN: When activated raise Stagger Threshold
   PL: Obrażenia przełamania przy aktywacji
100. [Status [MarkingNail] — tekst klimatyczny] 속죄하지 않은 자의 가슴에 박히는 못.
   źródło: Bufs-a1c10p3.json :: dataList[id=MarkingNail].flavor
   limit: do 120 znaków
   EN: This is a nail driven into the hearts of the impenitent.
   PL: Gwóźdź wbijany w pierś tego, kto nie odpokutował.
101. [Status [GoldenHideWarderThirdPhase] — nazwa] 박동
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenHideWarderThirdPhase]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Status [GoldenHideWarderThirdPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 이 효과를 보유한 수감자가 신부의 <color=#ff6000><mark=#ff000040><b><u>‘강제 퇴장’</u></b></mark></color> 스킬과 <color=#ff6000><mark=#ff000040><b><u>합하여 승리</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 250%만큼 보호막</u></b></mark></color> 얻음 (신부의 ‘강제 퇴장’ 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함)\n- 합 위력 +3, 받는 피해량 -50%\n- 적중 시, 공격 레벨 감소 1 부여 (최대 9)\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Turn Start: A random Sinner gains this effect\n- On Clash Win, if the Sinner who has this effect <color=#ff6000><mark=#ff000040><b><u>won the Clash</u></b></mark></color> against the Chaplain's <color=#ff6000><mark=#ff000040><b><u>"Systemwide Ban"</u></b></mark></color> Skill, gain <color=#ff6000><mark=#ff000040><b><u>Shield equal to 250% of the Sinner's max HP</u></b></mark></color> (Shield gained from this effect is removed from the Sinner's total Shield at Attack End of the Chaplain's "Systemwide Ban")\n- Clash Power +3, take -50% damage\n- On Hit, inflict 1 Offense Level Down (max 9)\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Jeśli Grzesznik z tym efektem <color=#ff6000><mark=#ff000040><b><u>wygra starcie</u></b></mark></color> z umiejętnością <color=#ff6000><mark=#ff000040><b><u>‘Przymusowe usunięcie’</u></b></mark></color> kapelana, zyskuje <color=#ff6000><mark=#ff000040><b><u>Tarczę równą 250% maks. HP</u></b></mark></color> (po ataku ‘Przymusowe usunięcie’ Tarcza z tego efektu jest odejmowana)\n- Siła starcia +3, otrzymywane obrażenia -50%\n- Po trafieniu nakłada Spadek Poziomu Ataku 1 (maks. 9)\n- Znika na koniec tury
103. [Status [GoldenHideWarderThirdPhase] — podsumowanie] 합 위력 증가, 받는 피해량 감소\n'강제 퇴장'과 합 승리 시 보호막 얻음
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and take less damage\nOn Clash Win against "Systemwide Ban", gain Shield
   PL: Wzrost siły starcia, mniejsze otrzymywane obrażenia\nTarcza po wygranym starciu z ‘Przymusowym usunięciem’
104. [Status [GoldenHideWarderThirdPhase] — tekst klimatyczny] 생의 권능. 변화와 탄생의 의지.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenHideWarderThirdPhase].flavor
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Status [GoldenFabricWarderThirdPhase] — nazwa] 정지
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[GoldenFabricWarderThirdPhase]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Status [GoldenFabricWarderThirdPhase] — opis] - 턴 시작 시, 무작위 수감자가 이 효과 얻음\n- 최종 위력 +2, 가하는 피해량 +25%\n- 적중 시, 방어 레벨 감소 1 부여 (최대 9)\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: A random Sinner gains this effect\n- Final Power +2, deal +25% damage\n- On Hit, inflict 1 Defense Level Down (max 9)\n- Turn End: This effect expires
   PL: - Na początku tury losowy Grzesznik zyskuje ten efekt\n- Moc końcowa +2, zadawane obrażenia +25%\n- Po trafieniu nakłada Spadek Poziomu Obrony 1 (maks. 9)\n- Znika na koniec tury
107. [Status [GoldenFabricWarderThirdPhase] — podsumowanie] 최종 위력, 가하는 피해량 증가\n적중 시 방어 레벨 감소 부여
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Final Power and deal more damage\nOn Hit, inflict Defense Level Down
   PL: Wzrost mocy końcowej i zadawanych obrażeń\nPrzy trafieniu spadek poziomu obrony
108. [Status [GoldenFabricWarderThirdPhase] — tekst klimatyczny] 죽음의 권능. 보존과 정지의 충동.
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenFabricWarderThirdPhase].flavor
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Status [MeursaultBuffWarderThirdPhase] — nazwa] 이방인
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[MeursaultBuffWarderThirdPhase]`
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Status [MeursaultBuffWarderThirdPhase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 뫼르소의 체력이 1 미만으로 내려가지 않음\n- 속도 최솟값, 최댓값 +3\n- 최종 위력 +3, 피해량 +30%\n- 신부와 합 진행 시,\n· 피해량 +(자신의 잃은 체력 비율)% (최대 90%)\n· 합 승리 시, 정신력 8 회복\n· 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 5개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 3 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Meursault's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Min & Max Speed +3\n- Final Power +3 and deal +30% damage\n- When Clashing against the Chaplain:\n · Deal +(missing HP percentage on self)% damage (max 90%)\n · On Clash Win, heal 8 SP\n · On Clash Win, gain 1 E.G.O resource for each of the 5 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 3 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Meursaulta nie spada poniżej 1\n- Min. i maks. szybkość +3\n- Moc końcowa +3, obrażenia +30%\n- W starciu z kapelanem:\n· Obrażenia +(odsetek własnego utraconego HP)% (maks. 90%)\n· Po wygranym starciu odzyskuje 8 pkt Poczytalności\n· Po wygranym starciu zyskuje łącznie 5 zasobów E.G.O: po 1 losowego typu z najsłabiej zgromadzonych\n- Przy obrażeniach, które wywołałyby przełamanie, nie ulega przełamaniu i usuwa ten próg przełamania. Następnie w następnej turze zyskuje Wzrost Mocy Ataku 3 (bez limitu na walkę)\n- Odwrót niemożliwy
111. [Status [MeursaultBuffWarderThirdPhase] — podsumowanie] 신부와 합 진행 시 합 위력, 피해량 증가\n흐트러지지 않고, 다른 아군 생존 시 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power and deal more damage when Clashing with the Chaplain\nCannot be Staggered, cannot be defeated when there are other surviving allies
   PL: W starciu z kapelanem wzrost siły starcia i obrażeń\nBez przełamania; nie ginie, dopóki żyje inny sojusznik
112. [Status [MeursaultBuffWarderThirdPhase] — tekst klimatyczny] 백화점에서도, 도시에서도, 나는 이질적이었으며 이물질이었는가.
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffWarderThirdPhase].flavor
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Status [GoldenNail] — nazwa] 못[Console]
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].name
   kontekst: identyfikator statusu w tekstach: `[GoldenNail]`
   limit: do 40 znaków
   EN: Nail [Console]
   PL: Gwóźdź [Console]
114. [Status [GoldenNail] — opis] - 최댓값 : 9\n- 전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>수치가 9</u></b></mark></color>이면, 이번 턴 동안 이 효과를 보유한 수감자가 신부에게 <color=#ff6000><mark=#ff000040><b><u>공격 적중 시 자신의 최대 체력 2%만큼 고정 체력 피해</u></b></mark></color>를 입음 (이 효과로 흐트러지지 않음)\n- ‘시지프 시스템을 진짜 망가트리려고?’로 인하여 이 효과가 발동될 때, 수치만큼 침잠 얻고 (수치 x 2)만큼 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Combat Start: <color=#ff6000><mark=#ff000040><b><u>At 9 Stacks, On Hit against the Chaplain</u></b></mark></color>, the Sinner who has this effect for this turn <color=#ff6000><mark=#ff000040><b><u>takes fixed damage equal to 2% of max HP</u></b></mark></color> (this effect cannot Stagger this unit)\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", gain Sinking equal to Stack and raise Stagger Threshold by (Stack x 2)
   PL: - Maks. wartość: 9\n- Jeśli na starcie walki <color=#ff6000><mark=#ff000040><b><u>wartość wynosi 9</u></b></mark></color>, w tej turze jednostka z tym efektem po <color=#ff6000><mark=#ff000040><b><u>trafieniu kapelana atakiem otrzymuje stałe obrażenia HP równe 2% maks. HP</u></b></mark></color> (nie przełamuje)\n- Gdy ‘Naprawdę chcesz zepsuć System Sisyphe?’ go aktywuje: zyskuje Zatonięcie o wartości efektu, obrażenia przełamania (wartość x 2)
115. [Status [GoldenNail] — podsumowanie] 발동 시 침잠 얻음, 흐트러짐 손상\n최대 수치면 공격 적중 시 고정 피해 입음
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activated, gain Sinking and raise Stagger Threshold\nAt max Stack, take fixed damage when hit
   PL: Przy aktywacji Zatonięcie i obrażenia przełamania\nPrzy maks. wartości stałe obrażenia po trafieniu atakiem
116. [Status [GoldenNail] — tekst klimatyczny] “어디 보자, 이 못에 대한 매뉴얼이… ‘당신은 죄악이 등을 타고…’ 음, 이건 아니고,”\n\n“여기 이쪽 42번째 서랍에… 있었는데… 아, 여기 있었군! ‘르누아르를 담당하는 시지프 시스템 관리자를 위한 콘솔 매뉴얼’.”
   źródło: Bufs-a1c10p3.json :: dataList[id=GoldenNail].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Let's see, the manual for this nail... 'You feel your sins crawling on your back...' Mm, no, not this one."\n\n"It should be in Drawer 42 over here... I know I put it... ah, there it is! 'Le Noir Administrator's Guide to the Sisyphe System Console Commands'."
   PL: “Zobaczmy, instrukcja do tego gwoździa… ‘Czujesz, jak grzech po plecach…’ hm, to nie to,”\n\n“Tu, w 42. szufladzie… była… o, tutaj! ‘Instrukcja konsoli dla administratora Systemu Sisyphe odpowiedzialnego za Le Noir’.”
117. [Status [VibrationFocusing] — nazwa] 진동 - 보존
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].name
   kontekst: identyfikator statusu w tekstach: `[VibrationFocusing]`
   limit: do 40 znaków
   EN: Tremor - Conservation
   PL: Drżenie - Zachowanie
118. [Status [VibrationFocusing] — opis] - 진동 폭발 시 진동 위력의 (60 + 공격자의 충전 위력 또는 특수 충전 x 8)%만큼\n나태 피해를 입고 횟수 1 감소 (최대 120%)\n· 르누아르 소속 캐릭터의 스킬, 패시브 효과로 진동 폭발 시 이 효과로 횟수가 감소하지 않음\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Sloth Damage equal to (60 + sum of Charge Potency or Unique Charge on the attacker x 8)% of Tremor Potency, and reduce the Count by 1 (max 120%)\n · When "Le Noir" units' Skills and Passives trigger Tremor Burst, the above effect does not reduce the Count\n- When hit by Tremor Burst Skills, raise Stagger Threshold by this effect's Potency\n- Turn End: Lose 1 Count\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Lenistwa równe (60 + moc Ładunku atakującego lub specjalnego Ładunku x 8)% mocy Drżenia i licznik spada o 1 (maks. 120%)\n· Przy Wybuchu Drżenia z umiejętności lub pasywki postaci Le Noir licznik nie spada od tego efektu\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Na koniec tury licznik -1\n(podlega tym samym efektom zwiększającym i zmniejszającym moc i licznik Drżenia)
119. [Status [VibrationFocusing] — podsumowanie] 진동 폭발 시 나태 피해 입음\n진동 폭발 스킬로 피격 시 흐트러짐 손상
   źródło: Bufs-a1c10p3.json :: dataList[id=VibrationFocusing].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Tremor Burst, take Sloth Damage\nWhen hit by Skills that trigger Tremor Burst, raise Stagger Threshold
   PL: Obrażenia od Lenistwa przy Wybuchu Drżenia\nObrażenia przełamania po ciosie umiejętnością z Wybuchem Drżenia
120. [Status [ExecutionNailThirdPhase] — nazwa] 못[Breakpoint]
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[ExecutionNailThirdPhase]`
   limit: do 40 znaków
   EN: Nail [Breakpoint]
   PL: Gwóźdź [Breakpoint]
121. [Status [ExecutionNailThirdPhase] — opis] - 최댓값 : 9\n- '시지프 시스템을 진짜 망가트리려고?'로 인하여 이 효과가 발동될 때, <color=#ff6000><mark=#ff000040><b><u>최대 체력의 (수치 x 10)%만큼 고정 피해</u></b></mark></color>를 입음 (최소 10)\n· 전투 시작 시 수비 스킬을 장착하였다면, 받는 피해가 절반으로 줄어들고 이 효과로 사망하거나 흐트러지지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- If this effect is triggered by "Do you seriously mean to break the Sisyphe System?", <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to (Stack x 10%) of max HP</u></b></mark></color> (min 10)\n · Combat Start: If this unit has equipped a Defense Skill, halve damage taken and this unit cannot be killed or Staggered by this effect
   PL: - Maks. wartość: 9\n- Gdy ‘Naprawdę chcesz zepsuć System Sisyphe?’ aktywuje ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe (wartość x 10)% maks. HP</u></b></mark></color> (min. 10)\n· Jeśli na początku walki ma wyposażoną umiejętność obronną, otrzymuje połowę tych obrażeń i nie ginie ani nie ulega przełamaniu od tego efektu
122. [Status [ExecutionNailThirdPhase] — podsumowanie] 발동 시 고정 피해 입음\n수비 스킬 장착 시 피해 절반, 사망하지 않음
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].summary
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Status [ExecutionNailThirdPhase] — tekst klimatyczny] “관리 매뉴얼에 써 있더라고. 시스템 안에서 이 명령어에 못 박히면, 아무것도 못 한다고.”
   źródło: Bufs-a1c10p3.json :: dataList[id=ExecutionNailThirdPhase].flavor
   limit: do 150 znaków
   EN: "The admin manual says it plain enough. Once this command nails you down inside the system, you can't do a thing."
   PL: “Było w instrukcji obsługi. Kogo w systemie przybije się tą komendą, ten nic już nie zrobi.”
124. [Status [RestrainingNailThirdPhase] — nazwa] 못[Exception]
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].name
   kontekst: identyfikator statusu w tekstach: `[RestrainingNailThirdPhase]`
   limit: do 40 znaków
   EN: Nail [Exception]
   PL: Gwóźdź [Exception]
125. [Status [RestrainingNailThirdPhase] — opis] - 최댓값 : 9\n- 턴 시작 시 이 효과가 있으면, <color=#ff6000><mark=#ff000040><b><u>현재 체력의 50%만큼 고정 피해</u></b></mark></color>를 입고 <color=#ff6000><mark=#ff000040><b><u>흐트러짐</u></b></mark></color> 상태로 변경됨\n· 이 효과가 발동했으면, 턴 종료 시 사라짐\n· 박동을 보유했으면, 이 효과로 흐트러지지 않고 받는 피해가 절반으로 줄어들며, 해당 턴 종료 시 사라짐
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: - Max Stack: 9\n- Turn Start: If this unit has this effect, <color=#ff6000><mark=#ff000040><b><u>take fixed damage equal to 50% current HP</u></b></mark></color> and become <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color>\n · Turn End: This effect expires if triggered this turn\n · If this unit has "Thumping Pulse", it cannot be Staggered via this effect, halve damage taken, and this effect expires at Turn End
   PL: - Maks. wartość: 9\n- Jeśli na początku tury ma ten efekt, otrzymuje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 50% obecnego HP</u></b></mark></color> i popada w <color=#ff6000><mark=#ff000040><b><u>przełamanie</u></b></mark></color>\n· Po aktywacji efekt znika na koniec tury\n· Mając Puls, nie ulega przełamaniu od tego efektu, obrażenia o połowę mniejsze, znika na koniec tury
126. [Status [RestrainingNailThirdPhase] — podsumowanie] 턴 시작 시 고정 피해 입고 흐트러짐 상태로 변경\n박동 보유 시 흐트러지지 않고 피해 절반
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].summary
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Take fixed damage and become Staggered\nIf this unit has "Thumping Pulse", does not become Staggered and take only half damage
   PL: Na początku tury stałe obrażenia i stan przełamania\nZ efektem Puls brak przełamania i połowa obrażeń
127. [Status [RestrainingNailThirdPhase] — tekst klimatyczny] “예외적인 모든 것들도, 이 못에는 걸릴 수밖에 없지.”
   źródło: Bufs-a1c10p3.json :: dataList[id=RestrainingNailThirdPhase].flavor
   limit: do 120 znaków
   EN: "Even the exceptions can't help but get caught on this nail."
   PL: “Ten gwóźdź musi zahaczyć nawet o wszystko, co wyjątkowe.”
128. [Status [ConnectionError_LowMorale] — nazwa] 싱크 오류
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[ConnectionError_LowMorale]`
   limit: do 40 znaków
   EN: Sync Error
   PL: Błąd Synchronizacji
129. [Status [ConnectionError_LowMorale] — opis] - 사기 저하\n- 받는 피해량 +12.5%\n- 속도 최솟값, 최댓값 -1\n- 보존을 소모하는 스킬의 피해량 -15%
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +12.5% damage\n- Min & Max Speed -1\n- Deal -15% damage using Skills that consume Preservation
   PL: - Niskie morale\n- Otrzymywane obrażenia +12,5%\n- Min. i maks. szybkość -1\n- Obrażenia umiejętności zużywających Zachowanie -15%
130. [Status [ConnectionError_LowMorale] — podsumowanie] 속도 최솟값, 최댓값 감소, 받는 피해량 증가\n보존을 소모하는 스킬의 피해량 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_LowMorale].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose Min & Max Speed, take more damage\nSkills that consume Preservation deal less damage
   PL: Spadek min. i maks. szybkości, większe otrzymywane obrażenia\nMniejsze obrażenia umiejętności zużywających Zachowanie
131. [Status [ConnectionError_Panic] — nazwa] 싱크 오류
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_Panic].name
   kontekst: identyfikator statusu w tekstach: `[ConnectionError_Panic]`
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Status [ConnectionError_Panic] — opis] - 패닉\n- 받는 피해량 +20%\n- 속도 최솟값, 최댓값 -2\n- 보존을 소모하는 스킬의 피해량 -25%
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Take +20% damage\n- Min & Max Speed -2\n- Deal -25% damage using Skills that consume Preservation
   PL: - Panika\n- Otrzymywane obrażenia +20%\n- Min. i maks. szybkość -2\n- Obrażenia umiejętności zużywających Zachowanie -25%
133. [Status [ConnectionError_Panic] — podsumowanie] 속도 최솟값, 최댓값 감소, 받는 피해량 증가\n보존을 소모하는 스킬의 피해량 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=ConnectionError_Panic].summary
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Status [JeanneDesign] — nazwa] 못 박힘
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneDesign].name
   kontekst: identyfikator statusu w tekstach: `[JeanneDesign]`
   limit: do 40 znaków
   EN: Nailed
   PL: Przybicie
135. [Status [JeanneDesign] — opis] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>코인 앞면 확률 95% 고정</color></mark></b></u>\n- 2이면, 자신과 합 하는 <color=#ff6000><mark color=#ff000040><b><u>대상의 합 위력 -2</color></mark></b></u>\n- 3이면, 전부 소모하여 다음 턴에 <color=#ff6000><mark color=#ff000040><b><u>앙가즈망(engagement)</color></mark></b></u>을 얻음\n- 턴 종료시 1 감소 (해당 효과를 얻은 턴에는 감소하지 않음)\n- 앙가즈망(engagement)이 있을 경우, 획득할 수 없음
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneDesign].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>This unit has 95% chance to flip Heads</color></mark></b></u>\n- At 2 Stacks, <color=#ff6000><mark color=#ff000040><b><u>Clash Power -2 for targets</color></mark></b></u> Clashing with this unit\n- At 3 Stacks, consume all Stacks and gain <color=#ff6000><mark color=#ff000040><b><u>Engagement</color></mark></b></u> next turn\n- Turn End: Lose 1 Stack (does not lose Stack in the turn this effect is gained)\n- Cannot gain this effect if this unit has Engagement
   PL: - Maks. wartość: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Orzeł: stałe 95%</color></mark></b></u>\n- Przy 2 <color=#ff6000><mark color=#ff000040><b><u>siła starcia celu -2</color></mark></b></u> w starciu z nią\n- Przy 3 zużywa całość, w następnej turze: <color=#ff6000><mark color=#ff000040><b><u>Engagement</color></mark></b></u>\n- Koniec tury -1 (nie w turze zyskania)\n- Niedostępny przy Engagement
136. [Status [JeanneDesign] — tekst klimatyczny] 실존은 본질에 앞선다.
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneDesign].flavor
   limit: do 120 znaków
   EN: Existence precedes essence.
   PL: Egzystencja poprzedza esencję.
137. [Status [JeanneManager] — nazwa] 앙가즈망(engagement)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneManager].name
   kontekst: identyfikator statusu w tekstach: `[JeanneManager]`
   limit: do 40 znaków
   EN: Engagement
   PL: Engagement
138. [Status [JeanneManager] — opis] - <color=#ff6000><mark color=#ff000040><b><u>자신의 코인 앞면 확률 100% 고정</color></mark></b></u>\n- 자신과 합을 진행하거나 자신을 공격하는 <color=#ff6000><mark color=#ff000040><b><u>대상의 스킬 더하기 코인 뒷면 확률 100% 고정</color></mark></b></u>\n· 빼기 코인이면, 앞면 코인 확률 100% 고정\n- 포착 스킬 장착 또는 흐트러짐 시 효과 해제
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneManager].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - <color=#ff6000><mark color=#ff000040><b><u>This unit has 100% chance to flip Heads</color></mark></b></u>\n- Targets Clashing with or attacking this unit have <color=#ff6000><mark color=#ff000040><b><u>100% chance to flip Tails for Plus Coins</color></mark></b></u>\n · The said units' Minus Coins have 100% chance to flip Heads\n- Remove this effect upon equipping the "Focusing" Skill, or if this unit becomes Staggered
   PL: - <color=#ff6000><mark color=#ff000040><b><u>Własna szansa na orła stale 100%</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Szansa na reszkę monet dodatnich celu stale 100%</color></mark></b></u> w starciu z tą jednostką lub ataku na nią\n· Przy monetach ujemnych szansa na orła stale 100%\n- Znika przy umiejętności pochwycenia lub przełamaniu
139. [Status [JeanneManager] — tekst klimatyczny] 나는 백화점을 세웠어. 그리고 지금은 런웨이 위의 모델이자, 무대 위의 배우지.\n\n마 퓌스, 당신은… 시네마겠지?
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneManager].flavor
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I designed the department store. And now, I'm a model on its runway, an actress on its stage.\n\nAnd you, ma puce... you'd be the cinéma itself, wouldn't you?
   PL: Zbudowałam dom towarowy. A teraz jestem modelką na wybiegu i aktorką na scenie.\n\nMa puce, ty jesteś… kinem, prawda?
140. [Status [JeannePartner] — nazwa] 에트르 뿌르 오트뤼(être-pour-autrui)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartner].name
   kontekst: identyfikator statusu w tekstach: `[JeannePartner]`
   limit: do 40 znaków
   EN: Être-pour-autrui
   PL: Être-pour-autrui
141. [Status [JeannePartner] — opis] - 이 효과 획득 시 대상의 모든 부정적인 효과 제거\n- 정신력을 45로 고정\n· 빼기 코인을 사용하는 인격일 경우, 정신력을 -30으로 고정\n- 흐트러짐 상태가 되지 않음\n- 잔느의 페이즈 변경 시 제거
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartner].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Targets that gain this effect lose all negative effects\n- Fix SP to 45\n · For Minus Coin Identities, fix SP to -30\n- Cannot be Staggered\n- Remove this effect when Jeanne enters a new phase
   PL: - Po zyskaniu tego efektu usuwa wszystkie negatywne efekty celu\n- Poczytalność stale wynosi 45\n· U Tożsamości z monetami ujemnymi stale -30\n- Nie ulega przełamaniu\n- Znika przy zmianie fazy Jeanne
142. [Status [JeannePartner] — tekst klimatyczny] 당신은 내게 어떻게 보여지고 있을 것 같아?\n당신이 보는 자기 자신과 내가 보는 당신은 전혀 다를 거야.\n마 퓌스, 당신은 내 안에서 못 박혔어.
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartner].flavor
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: How do you suppose you look to me? The self you see and the you I see must be entirely different.\nMa puce... you've already been nailed into place within me.
   PL: Jak myślisz, jak cię widzę?\nTo, jak widzisz siebie, i to, jak widzę cię ja, to pewnie zupełnie co innego.\nMa puce, we mnie przybito cię gwoździem.
143. [Status [JeannePartnerTwo] — nazwa] 에트르 뿌르 수아(être-pour-soi)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartnerTwo].name
   kontekst: identyfikator statusu w tekstach: `[JeannePartnerTwo]`
   limit: do 40 znaków
   EN: Être-pour-soi
   PL: Être-pour-soi
144. [Status [JeannePartnerTwo] — opis] - 정신력을 45로 고정\n- 피해를 받지 않음\n- 잔느의 페이즈 변경 시 제거
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartnerTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fix SP to 45\n- Does not take damage\n- Remove this effect when Jeanne enters a new phase
   PL: - Poczytalność stale wynosi 45\n- Nie otrzymuje obrażeń\n- Znika przy zmianie fazy Jeanne
145. [Status [JeannePartnerTwo] — tekst klimatyczny] 의식을 가진다는 건 무서운 일이야. 어딘가 구멍이 생겨버릴 수밖에 없거든.\n\n채워줄래, 마 퓌스?
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePartnerTwo].flavor
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Consciousness is a frightening thing, you know. Somewhere within it, a hollow is bound to open.\n\nWill you fill it for me, ma puce?
   PL: Mieć świadomość to straszna rzecz. Gdzieś zawsze musi powstać dziura.\n\nWypełnisz ją, ma puce?
146. [Status [JeannePathos] — nazwa] 파토스 - 데지르 데트르(désir d'être)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePathos].name
   kontekst: identyfikator statusu w tekstach: `[JeannePathos]`
   limit: do 40 znaków
   EN: Pathos - Désir d'être
   PL: Pathos - Désir d’être
147. [Status [JeannePathos] — opis] - 최댓값: 100\n- 합 승리시 3 증가\n- 합 패배시 5 증가\n- 합 횟수만큼 증가\n- 턴 종료시 최댓값이면, 페이즈를 변경함
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePathos].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- On Clash Win, gain 3 Stacks\n- On Clash Lose, gain 5 Stacks\n- Gain Stack equal to Clash count\n- Turn End: At max Stack, enter a new phase
   PL: - Maks. wartość: 100\n- Po wygranym starciu rośnie o 3\n- Po przegranym starciu rośnie o 5\n- Rośnie o liczbę starć\n- Jeśli na koniec tury jest maksymalna, następuje zmiana fazy
148. [Status [JeannePathos] — tekst klimatyczny] 열정과 정열. 붉은 파토스로 난 붉게 피어나고 싶었어.
   źródło: Bufs-a1c10p3.json :: dataList[id=JeannePathos].flavor
   limit: do 140 znaków
   EN: I wanted to bloom red... with all that red passion, all that fervor, all that pathos burning within me.
   PL: Żar i namiętność. Czerwonym patosem chciałam rozkwitnąć na czerwono.
149. [Status [JeanneLogos] — nazwa] 로고스 - 망끄 데트르(manque d'être)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneLogos].name
   kontekst: identyfikator statusu w tekstach: `[JeanneLogos]`
   limit: do 40 znaków
   EN: Logos - Manque d'être
   PL: Logos - Manque d’être
150. [Status [JeanneLogos] — opis] - 최댓값: 100\n- 합 승리시 5 증가\n- 합 횟수만큼 증가\n- 수치 10당 공격 레벨 +1\n- 수치 20당 합 위력 +1
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneLogos].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- On Clash Win, gain 5 Stacks\n- Gain Stack equal to Clash count\n- Offense Level +1 for every 10 Stacks\n- Clash Power +1 for every 20 Stacks
   PL: - Maks. wartość: 100\n- Po wygranym starciu rośnie o 5\n- Rośnie o liczbę starć\n- Za każde 10 punktów wartości poziom ataku +1\n- Za każde 20 punktów wartości siła starcia +1
151. [Status [JeanneLogos] — tekst klimatyczny] 당신에게는 무언가 결여되어 있어. 나도 그렇지. 그러니까 서로 채워줄 수 있어.
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneLogos].flavor
   limit: do 120 znaków
   EN: There's something missing in you—in me, too. We can fill each other.
   PL: Czegoś ci brakuje. Mnie także. Dlatego możemy się nawzajem wypełnić.
152. [Status [JeanneCheat] — nazwa] 데제스푸아르(désespoir)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneCheat].name
   kontekst: identyfikator statusu w tekstach: `[JeanneCheat]`
   limit: do 40 znaków
   EN: Désespoir
   PL: Désespoir
153. [Status [JeanneCheat] — opis] - 코인 뒷면 확률 100%로 고정 (빼기 코인일 경우, 앞면으로 고정)\n- 턴 종료시 1 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneCheat].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This unit has 100% chance to flip Tails (for Minus Coins, Heads)\n- Turn End: Lose 1 Stack
   PL: - Szansa na reszkę stale 100% (przy monetach ujemnych stale orzeł)\n- Na koniec tury maleje o 1
154. [Status [JeanneCheat] — tekst klimatyczny] …마 퓌스, 도피할 거야? 판단으로부터, 이 빛으로부터…
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneCheat].flavor
   limit: do 120 znaków
   EN: ... Ma puce, are you running away? From judgment, from this light...?
   PL: …Ma puce, uciekniesz? Przed osądem, przed tym światłem…
155. [Status [JeanneBlueprint] — nazwa] 델레스망(délaissement)
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneBlueprint].name
   kontekst: identyfikator statusu w tekstach: `[JeanneBlueprint]`
   limit: do 40 znaków
   EN: Délaissement
   PL: Délaissement
156. [Status [JeanneBlueprint] — opis] - 최댓값: 5\n- 수치당 합 위력 +1\n- 수치당 스킬로 받는 피해량 +10%\n- 턴 시작시 4이상이면, 아래 효과 적용\n· 모든 흐트러짐 선 제거\n· 흐트러짐 시 흐트러짐 상태 해제\n· 슬롯 가중치 +1
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneBlueprint].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Clash Power +1 for every Stack\n- Take +10% damage from Skills for every Stack\n- Turn Start: At 4+ Stacks, apply the following effects:\n · Remove all Stagger Thresholds\n · When Staggered, recover from Stagger\n · Slot Weight +1
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości siła starcia +1\n- Za każdy punkt wartości obrażenia otrzymywane od umiejętności +10%\n- Jeśli na początku tury wartość wynosi co najmniej 4:\n· Usuwa wszystkie progi przełamania\n· W stanie przełamania wychodzi z niego\n· Waga slotu +1
157. [Status [JeanneBlueprint] — tekst klimatyczny] 그 무엇도 보장해 주지 않는 절망적 자유 속에서도, 시지프 백화점 안에서만큼은 설계와 시선에 따라 재단되고, 유지되는 축복을 누릴 수 있다.
   źródło: Bufs-a1c10p3.json :: dataList[id=JeanneBlueprint].flavor
   limit: do 250 znaków
   EN: Amid the freedom of despair that promises nothing, Grand Magasin Sisyphe alone offers a blessing: to be cut to measure by design and gaze, and in doing so, be given certainty and continuity.
   PL: Nawet w rozpaczliwej wolności, która niczego nie gwarantuje, w Domu Towarowym Sisyphe można zaznać błogosławieństwa: dać się skroić i utrzymać wedle projektu i spojrzenia.
158. [Status [BoneNail] — nazwa] 라브젝트(l'abject)
   źródło: Bufs-a1c10p3.json :: dataList[id=BoneNail].name
   kontekst: identyfikator statusu w tekstach: `[BoneNail]`
   limit: do 40 znaków
   EN: L'Abject
   PL: L'Abject
159. [Status [BoneNail] — opis] - 최댓값 : 5\n- 수치 1당, 속도 1 감소\n- 수치 1당, 출혈로 받는 피해 +20% (소수점 버림)\n- 기본 공격 스킬 사용 시, 수치만큼 자신의 출혈 횟수 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=BoneNail].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Lose 1 Speed for every Stack\n- Take +20% damage from Bleed for every Stack (rounded down)\n- On Base Attack Skill Use, gain Bleed Count equal to Stack
   PL: - Maks. wartość: 5\n- Za każdy punkt szybkość -1\n- Za każdy punkt obrażenia od Krwawienia +20% (w dół)\n- Podstawowa umiejętność ataku: licznik Krwawienia + wartość
160. [Status [BoneNail] — tekst klimatyczny] 내던져진 부속기관. 뷔페가 밀어내고, 뱉어내고, 쏟아냈다.\n\n자신의 몸에서 나왔으나, 밖으로 나온 이상 자신의 것이 아니다. 그러나 설령 상대에게 박히게 되더라도, 그것은 상대의 것이 아니다.
   źródło: Bufs-a1c10p3.json :: dataList[id=BoneNail].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cast-off appendage. Buffet pushed it out, spat it forth, spilled it from within.\n\nThough it came from one's own body, once cast outside, it ceased to belong to the self. And even should it be inserted into another, it would never belong to that body either.
   PL: Odrzucony wyrostek. Buffet odepchnęła go, wypluła, wylała z siebie.\n\nWyszedł z jej ciała, lecz skoro znalazł się na zewnątrz, już do niej nie należy. A choćby utkwił w przeciwniku, nie będzie też jego.
161. [Status [BuffetDream] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream]`
   limit: do 40 znaków
   EN: Pwie's Memories
   PL: Pamięć Pwie
162. [Status [BuffetDream] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- For every Stack,\n · Base Offense Level -5\n · Base Defense Level -5\n · Clash Power -1\n- Turn Start: Heal (8 x Stack) SP
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości bazowy poziom ataku -5, bazowy poziom obrony -5, siła starcia -1\n- Na początku tury odzyskuje (8 x wartość) pkt Poczytalności
163. [Status [BuffetDream1] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream1].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream1]`
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Status [BuffetDream1] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream1].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Status [BuffetDream1] — tekst klimatyczny] 신발… 기뻤어…
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream1].flavor
   limit: do 120 znaków
   EN: The shoes... made me really happy...
   PL: Buty… co za radość…
166. [Status [BuffetDream2] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream2].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream2]`
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Status [BuffetDream2] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream2].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Status [BuffetDream2] — tekst klimatyczny] 눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream2].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Dziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
169. [Status [BuffetDream3] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream3].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream3]`
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Status [BuffetDream3] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream3].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Status [BuffetDream3] — tekst klimatyczny] 같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream3].flavor
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Wspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
172. [Status [BuffetDream4] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream4].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream4]`
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Status [BuffetDream4] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream4].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [Status [BuffetDream4] — tekst klimatyczny] 배고팠어… 아프게 하고 싶지 않았어… 괴로웠어…\n\n같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream4].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I was hungry... I didn't want to hurt anybody... It hurt so much...\n\nWe went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Ten głód… Bez chęci ranienia… To tak bolało…\n\nWspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
175. [Status [BuffetDream5] — nazwa] 뿌이의 기억
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream5].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDream5]`
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Status [BuffetDream5] — opis] - 최댓값 : 5\n- 수치 1당, 기본 공격 레벨 -5, 기본 방어 레벨 -5, 합 위력 -1\n- 턴 시작 시 정신력 (8 x 수치) 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream5].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Status [BuffetDream5] — tekst klimatyczny] 멈출 수 없었어… 보고 싶었어… 계속 혼자여서… 같이 가고 싶었어…\n\n배고팠어… 아프게 하고 싶지 않았어… 괴로웠어…\n\n같이 모험했어… 재밌었어…\n\n눈 맞춰줘서… 고마웠어…\n\n신발… 기뻤어…
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDream5].flavor
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I couldn't stop... I missed you... I was all alone, so... I wanted to come with you...\n\nI was hungry... I didn't want to hurt anybody... It hurt so much...\n\nWe went on an adventure... It was fun...\n\nThanks... for meeting my eyes...\n\nThe shoes... made me really happy...
   PL: Nie dało się przestać… Ta tęsknota… Wciąż w samotności… Tak chciało się iść razem…\n\nTen głód… Bez chęci ranienia… To tak bolało…\n\nWspólna przygoda… ale było fajnie…\n\nDziękuję… za spojrzenie w oczy…\n\nButy… co za radość…
178. [Status [BuffetDreamEnd] — nazwa] 나는… ‘뿌이’
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDreamEnd].name
   kontekst: identyfikator statusu w tekstach: `[BuffetDreamEnd]`
   limit: do 40 znaków
   EN: I... am "Pwie".
   PL: Jestem… ‘Pwie’
179. [Status [BuffetDreamEnd] — opis] - 기본 공격 레벨 -30\n- 기본 방어 레벨 -30\n- 받는 피해량 +100%
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDreamEnd].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -30\n- Base Defense Level -30\n- Take +100% damage
   PL: - Bazowy poziom ataku -30\n- Bazowy poziom obrony -30\n- Otrzymywane obrażenia +100%
180. [Status [BuffetDreamEnd] — tekst klimatyczny] 날 뿌이라 기억해줘.\n고마워.
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetDreamEnd].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remember me as "Pwie," okay?\nThank you... for everything.
   PL: Pamiętaj mnie jako Pwie.\nDziękuję.
181. [Status [BuffetRevival] — nazwa] 붉은 신의 목소리
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRevival].name
   kontekst: identyfikator statusu w tekstach: `[BuffetRevival]`
   limit: do 40 znaków
   EN: Voice of the Crimson God
   PL: Głos Szkarłatnego Boga
182. [Status [BuffetRevival] — opis] - 최댓값 : 3\n- 사망하지 않음\n- 턴 종료 시 1 감소\n- 이 효과 소멸 시 본래의 모습(르루주 고위 스태프)으로 돌아가며, 붉은 신의 뜯긴 살점 상태에서 남아있던 체력 10당, 정신력 5 회복. 맥동 횟수 2 얻음\n· 얻은 맥동 횟수가 10 이상이면, 맥동 횟수를 모두 소모하고 소모한 수치 5당, 다음 턴에 폭주[르 데지르] 1 얻음
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRevival].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Cannot be defeated\n- Turn End: Lose 1 Stack\n- When this effect expires,\n · Return to "Le Rouge Senior Staff" form\n · Heal 5 SP for every 10 HP that remained while this unit was in "Ripped Flesh of the Crimson God" form; gain +2 Pulsation Count\n · If this unit gained 10+ Pulsation Count, consume all Pulsation Count; then, gain 1 Uncontrollable Rampage [Le Désir] next turn for every 5 Stacks consumed
   PL: - Maks. wartość: 3\n- Nie ginie\n- Na koniec tury maleje o 1\n- Gdy efekt znika, wraca do pierwotnej postaci (starszy rangą personel Le Rouge) i za każde 10 pkt HP pozostałych w stanie Wyrwanego Ciała Szkarłatnego Boga odzyskuje 5 pkt Poczytalności. Zyskuje Pulsowanie (licznik 2)\n· Jeśli zyskany licznik Pulsowania wynosi co najmniej 10, zużywa cały licznik Pulsowania i za każde 5 zużytych zyskuje na następną turę Szał [Le Désir] 1
183. [Status [BuffetRevival] — tekst klimatyczny] 살고 또 살아라.\n\n경험한다는 것은, 산다는 것은.\n\n의식이 현재가 아닌 미래에 가 있는 것.\n기대하기 때문에 경험하고 싶은 것. 경험하고 싶기 때문에 살려는 것.
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRevival].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Live, and live again.\n\nTo experience, to live, is for the mind to dwell not in the present, but already in the future.\n\nBecause one looks forward to what is yet to come, one longs to experience. And because one longs to experience, one chooses to go on living.
   PL: Żyj i żyj dalej.\n\nDoświadczać to żyć.\n\nTo świadomością być nie w teraźniejszości, lecz w przyszłości.\nChce się doświadczać, bo się czegoś oczekuje. Chce się żyć, bo chce się doświadczać.
184. [Status [BuffetRouge] — nazwa] 폭주[르 데지르]
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRouge].name
   kontekst: identyfikator statusu w tekstach: `[BuffetRouge]`
   limit: do 50 znaków
   EN: Uncontrollable Rampage [Le Désir]
   PL: Szał [Le Désir]
185. [Status [BuffetRouge] — opis] - 최댓값 : 3\n- 속도 최솟값 +1, 최댓값 +1\n- 출혈로 받는 피해량 -50%\n- 출혈 피해로 사망하지 않음\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRouge].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Min & Max Speed +1\n- Take -50% damage from Bleed\n- Cannot be defeated by Bleed damage\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Min. szybkość +1, maks. szybkość +1\n- Obrażenia otrzymywane od Krwawienia -50%\n- Nie ginie od obrażeń od Krwawienia\n- Na koniec tury maleje o 1
186. [Status [BuffetRouge] — tekst klimatyczny] 절대 만족할 수 없다. 내 욕망이 아님에도, 내 것이라 착각하고 있기 때문에.\n\n이건 당신으로 인한, 당신으로부터 터져 나오는 욕망.
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetRouge].flavor
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I can never be satisfied.\n\nEven though the desire is not truly mine, I mistake it for something that belongs to me.\n\nThis is a desire born of you—a desire that bursts forth from you, because of you.
   PL: Nigdy nie zaznasz sytości. Bo choć to nie twoje pragnienie, łudzisz się, że jest twoje.\n\nTo pragnienie, które wytryska z ciebie i przez ciebie.
187. [Status [BuffetScruple] — nazwa] 뿌이와의 경험
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetScruple].name
   kontekst: identyfikator statusu w tekstach: `[BuffetScruple]`
   limit: do 40 znaków
   EN: Shared with Pwie
   PL: Przeżycia z Pwie
188. [Status [BuffetScruple] — opis] - 속도 최솟값 +3, 최댓값 +3\n- 턴 시작 시 정신력 15 회복\n- 붉은 신[완숙]에게 받는 최종 피해량 -75%
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetScruple].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Turn Start: Heal 15 SP\n- Take -75% final damage from The Crimson God [Adulthood]
   PL: - Min. i maks. szybkość +3\n- Początek tury: +15 Poczytalności\n- Końc. obr. od Szkarłatnego Boga [Pełna Dojrzałość] -75%
189. [Status [BuffetScruple] — tekst klimatyczny] 분명 우리는 뿌이와 함께했다.\n\n망설임이, 그런 느낌이 떠오른다.
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetScruple].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We shared an experience with Pwie. Together. That much is certain.\n\nHesitation begins to surface.
   PL: Na pewno byliśmy razem z Pwie.\n\nPrzypomina się wahanie i tamto uczucie.
190. [Status [BuffetResolve] — nazwa] 결단
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetResolve].name
   kontekst: identyfikator statusu w tekstach: `[BuffetResolve]`
   limit: do 40 znaków
   EN: Decision
   PL: Decyzja
191. [Status [BuffetResolve] — opis] - 최댓값 : 1\n- 붉은 신[완숙]에게 가하는 피해량 +30%\n- 턴 시작 시 정신력 15 회복
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetResolve].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Deal +30% damage to The Crimson God [Adulthood]\n- Turn Start: Heal 15 SP
   PL: - Maks. wartość: 1\n- Obr. w Szkarłatnego Boga [Pełna Dojrzałość] +30%\n- Początek tury: +15 Poczytalności
192. [Status [BuffetResolve] — tekst klimatyczny] ‘관리자로서 선택해야만 하겠지.’\n‘그렇습니다.’\n‘…….’\n‘…….’\n‘…결정했어.’
   źródło: Bufs-a1c10p3.json :: dataList[id=BuffetResolve].flavor
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "As Manager... I have to choose, don't I?"\n\n"Correct, Manager."\n\n"......."\n\n"......."\n\n"... I've made my decision."
   PL: ‘Jako Kierownik muszę dokonać wyboru.’\n‘Zgadza się.’\n‘…….’\n‘…….’\n‘…Postanowione.’
193. [Status [MeursaultBuffetEnd] — nazwa] 못 박는 자
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffetEnd].name
   kontekst: identyfikator statusu w tekstach: `[MeursaultBuffetEnd]`
   limit: do 40 znaków
   EN: He Who Nails
   PL: Ten, który przybija
194. [Status [MeursaultBuffetEnd] — opis] - 속도 최솟값 +3, 최댓값 +3\n- 최종 위력 +3\n- 이번 전투에서 자신의 스킬 사용 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c10p3.json :: dataList[id=MeursaultBuffetEnd].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Final Power +3\n- On Skill Use, gain 2 additional E.G.O Resource for the said Skill's Affinity (2 times per turn)\n- Cannot Retreat
   PL: - Min. szybkość +3, maks. szybkość +3\n- Moc końcowa +3\n- W tej walce przy użyciu umiejętności zyskuje dodatkowo 2 zasoby E.G.O jej typu (2 razy na turę)\n- Odwrót niemożliwy
195. [Status [GrandBuffet_LowMorale] — nazwa] 르 데지르(le désir)
   źródło: Bufs-a1c10p3.json :: dataList[id=GrandBuffet_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[GrandBuffet_LowMorale]`
   limit: do 40 znaków
   EN: Le Désir
   PL: Le Désir
196. [Status [GrandBuffet_LowMorale] — opis] - 사기 저하\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=GrandBuffet_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Offense Level +3\n- Defense Level +3
   PL: - Niskie morale\n- Poziom ataku +3\n- Poziom obrony +3
197. [Status [GrandBuffet_Panic] — nazwa] 르 데지르(le désir)
   źródło: Bufs-a1c10p3.json :: dataList[id=GrandBuffet_Panic].name
   kontekst: identyfikator statusu w tekstach: `[GrandBuffet_Panic]`
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Status [GrandBuffet_Panic] — opis] - 패닉\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=GrandBuffet_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Offense Level +5\n- Defense Level +5
   PL: - Panika\n- Poziom ataku +5\n- Poziom obrony +5
199. [Status [LaRougeSuperior_LowMorale] — nazwa] 좀 더 가죽 밖으로!
   źródło: Bufs-a1c10p3.json :: dataList[id=LaRougeSuperior_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[LaRougeSuperior_LowMorale]`
   limit: do 40 znaków
   EN: Farther Past the Hide!
   PL: Jeszcze dalej poza skórę!
200. [Status [LaRougeSuperior_LowMorale] — opis] - 사기 저하\n- 방어 레벨 2 감소\n- 공격 레벨 2 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=LaRougeSuperior_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Defense Level -2\n- Offense Level +2
   PL: - Niskie morale\n- Poziom obrony -2\n- Poziom ataku +2
201. [Status [LaRougeSuperior_Panic] — nazwa] 좀 더 가죽 밖으로!
   źródło: Bufs-a1c10p3.json :: dataList[id=LaRougeSuperior_Panic].name
   kontekst: identyfikator statusu w tekstach: `[LaRougeSuperior_Panic]`
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Status [LaRougeSuperior_Panic] — opis] - 패닉\n- 방어 레벨 5 감소\n- 공격 레벨 3 증가
   źródło: Bufs-a1c10p3.json :: dataList[id=LaRougeSuperior_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Defense Level -5\n- Offense Level +3
   PL: - Panika\n- Poziom obrony -5\n- Poziom ataku +3
203. [Status [Jeanne_LowMorale] — nazwa] 라 노제(la nausée)
   źródło: Bufs-a1c10p3.json :: dataList[id=Jeanne_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Jeanne_LowMorale]`
   limit: do 40 znaków
   EN: La Nausée
   PL: La Nausée
204. [Status [Jeanne_LowMorale] — opis] - 사기 저하\n- 가하는 피해량 -10%
   źródło: Bufs-a1c10p3.json :: dataList[id=Jeanne_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -10% damage
   PL: - Niskie morale\n- Zadawane obrażenia -10%
205. [Status [Jeanne_Panic] — nazwa] 라 노제(la nausée)
   źródło: Bufs-a1c10p3.json :: dataList[id=Jeanne_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Jeanne_Panic]`
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Status [Jeanne_Panic] — opis] - 패닉\n- 기본 위력 -1\n가하는 피해량 -10%
   źródło: Bufs-a1c10p3.json :: dataList[id=Jeanne_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Base Power -1\n- Deal -10% damage
   PL: - Panika\n- Moc bazowa -1\nZadawane obrażenia -10%

## Statusy i efekty bojowe — Bufs-a1c5p1
- plik gry: `Bufs-a1c5p1.json`

207. [Status [AaCePaBa] — nazwa] 강박
   źródło: Bufs-a1c5p1.json :: dataList[id=AaCePaBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCePaBa]`
   limit: do 40 znaków
   EN: Compulsion
   PL: Przymus
208. [Status [AaCePaBa] — opis] 정신력 -25상태로 전투 시작. 턴 시작 시 정신력이 0 미만일 때 공격 위력 증가 3을 얻음.
   źródło: Bufs-a1c5p1.json :: dataList[id=AaCePaBa].desc
   limit: do 120 znaków
   EN: Starts encounter with -25 SP. At less than 0 SP at Turn Start, gain 3 Attack Power Up.
   PL: Zaczyna walkę z Poczytalnością -25. Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.
209. [Status [AaCePaBa] — podsumowanie] 정신력이 0 미만일 때 공격 위력 증가 3을 얻음
   źródło: Bufs-a1c5p1.json :: dataList[id=AaCePaBa].summary
   limit: do 120 znaków
   EN: At less than 0 SP, gain 3 Attack Power Up
   PL: Przy Poczytalności poniżej 0 zyskuje Wzrost Mocy Ataku 3

## Statusy i efekty bojowe — Bufs-a1c5p2
- plik gry: `Bufs-a1c5p2.json`

210. [Status [AaCePbBa] — nazwa] 창백한 소음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBa]`
   limit: do 40 znaków
   EN: Pallid Noise
   PL: Blady Szum
211. [Status [AaCePbBa] — opis] 정신력 감소 효율 +2.\n이 버프를 가지고 있을 때, 정신력이 -45이하라면 다음 턴에 소음 공황을 얻는다.\n턴 종료시 1 감소
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBa].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: SP Loss Efficiency +2\nIf at less than or equal to -45 SP and inflicted with this buff, gain Noise Panic next turn.\nTurn End: Reduce this effect by 1
   PL: Skuteczność obniżania Poczytalności +2.\nJeśli z tym efektem Poczytalność wynosi -45 lub mniej, w następnej turze zyskuje Panikę Szumu.\nNa koniec tury maleje o 1
212. [Status [AaCePbBa] — podsumowanie] 정신력 감소 효율 +2
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBa].summary
   limit: do 120 znaków
   EN: SP Loss Efficiency +2
   PL: Skuteczność obniżania Poczytalności +2
213. [Status [AaCePbBb] — nazwa] 소음 공황
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBb].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBb]`
   limit: do 40 znaków
   EN: Noise Panic
   PL: Panika Szumu
214. [Status [AaCePbBb] — opis] 자신이 사용하는 모든 코인이 뒷면이 나옴.\n다음 턴에 사라짐
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBb].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every Coin this unit flips lands on tails.\nExpires next turn
   PL: Na wszystkich monetach używanych przez tę jednostkę wypada reszka.\nZnika w następnej turze
215. [Status [AaCePbBb] — podsumowanie] 모든 코인이 뒷면이 나옴
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBb].summary
   limit: do 120 znaków
   EN: Every Coin lands on tails
   PL: Na wszystkich monetach wypada reszka
216. [Status [AaCePbBc] — nazwa] 불순
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBc].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBc]`
   limit: do 40 znaków
   EN: Impurity
   PL: Nieczystość
217. [Status [AaCePbBc] — opis] - 사기 저하\n- 취약 1을 얻음. 합 패배시 대상의 정신력 -2
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBc].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile. If this unit loses a clash, the target loses 2 SP
   PL: - Niskie morale\n- Zyskuje Podatność 1. Po przegranym starciu Poczytalność celu -2
218. [Status [AaCePbBc] — podsumowanie] 합 패배시 대상의 정신력 -2
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBc].summary
   limit: do 120 znaków
   EN: Target loses 2 SP if this unit loses the clash
   PL: Po przegranym starciu Poczytalność celu -2
219. [Status [AaCePbBd] — nazwa] 불순
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBd].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBd]`
   (powtórzenie elementu 216 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Status [AaCePbBd] — opis] - 패닉\n- 취약 2를 얻음. 합 패배시 대상의 정신력 -5
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBd].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Fragile. If this unit loses a clash, the target loses 5 SP
   PL: - Panika\n- Zyskuje Podatność 2. Po przegranym starciu Poczytalność celu -5
221. [Status [AaCePbBd] — podsumowanie] 합 패배시 대상의 정신력 -5
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBd].summary
   limit: do 120 znaków
   EN: Target loses 5 SP if this unit loses the clash
   PL: Po przegranym starciu Poczytalność celu -5
222. [Status [AaCePbBi] — nazwa] 형님의 시험
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBi].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBi]`
   limit: do 40 znaków
   EN: Test of the Big Brother
   PL: Próba Starszego Brata
223. [Status [AaCePbBi] — opis] 턴 종료 시 1 감소\n이 효과가 있는 동안 스킬 피해, 진동 폭발로 인한 흐트러짐 손상을 3배로 받음.\n이 효과가 사라질 때 흐트러짐 상태가 아닌 경우, 다음 턴 시작 시 피해량 증가 5를 얻음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBi].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Lose 1 Stack\n- While this effect is active, triple the damage taken from Skills and the amount of Stagger Threshold raised from Tremor Burst\n- If this unit is not Staggered when this effect expires, gain 5 Damage Up at the next Turn Start
   PL: Na koniec tury maleje o 1\nDopóki trwa ten efekt, obrażenia przełamania od umiejętności i Wybuchu Drżenia są potrójne.\nJeśli przy zniknięciu efektu jednostka nie jest w stanie przełamania, na początku następnej tury zyskuje Wzrost Obrażeń 5
224. [Status [AaCePbBe] — nazwa] 앙갚음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBe].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBe]`
   limit: do 40 znaków
   EN: Vengeance
   PL: Odwet
225. [Status [AaCePbBe] — opis] - 사기 저하\n- 턴 시작 시 공격 위력 증가 1, 방어 레벨 감소 3을 얻고, 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음. (최대 체력의 3%당 피해량 증가 1을 얻음)
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBe].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Attack Power Up and 3 Defense Level Down. Gain Damage Up based on the amount of damage taken last turn (1 Damage Up for every 3% of Max HP lost)
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3 oraz Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze. (Wzrost Obrażeń 1 za każde 3% maks. HP)
226. [Status [AaCePbBe] — podsumowanie] 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음.
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBe].summary
   limit: do 120 znaków
   EN: Gain Damage Up based on total damage taken last turn.
   PL: Zyskuje Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze.
227. [Status [AaCePbBf] — nazwa] 앙갚음
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBf].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBf]`
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Status [AaCePbBf] — opis] - 패닉\n- 턴 시작 시 공격 위력 증가 2, 방어 레벨 감소 6을 얻고, 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음. (최대 체력의 3%당 피해량 증가 1을 얻음)
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBf].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Attack Power Up and 6 Defense Level Down. Gain Damage Up based on the amount of damage taken last turn\n(1 Damage Up for every 3% of Max HP lost)
   PL: - Panika\n- Na początku tury zyskuje Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6 oraz Wzrost Obrażeń proporcjonalnie do obrażeń otrzymanych łącznie w poprzedniej turze. (Wzrost Obrażeń 1 za każde 3% maks. HP)
229. [Status [AaCePbBf] — podsumowanie] 이전 턴에 받은 누적 피해량에 비례하여 피해량 증가를 얻음.
   źródło: Bufs-a1c5p2.json :: dataList[id=AaCePbBf].summary
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-a1c5p3
- plik gry: `Bufs-a1c5p3.json`

230. [Status [AaCePcBa] — nazwa] 표식
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBa]`
   limit: do 40 znaków
   EN: Marked
   PL: Naznaczenie
231. [Status [AaCePcBa] — opis] 우선 공격 지정 대상이 됨.\n피격시 얻는 모든 화상 위력, 화상 횟수의 2배를 추가로 얻음
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBa].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Will be primarily targeted.\nWhen hit, gain additional Burn Potency and Burn Count equal to 2 times the amount gained.
   PL: Staje się priorytetowym celem ataków.\nPo przyjęciu ciosu zyskuje dodatkowo dwukrotność całej zyskiwanej mocy i licznika Oparzenia
232. [Status [AaCePcBb] — nazwa] 형광등 파편
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBb].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBb]`
   limit: do 40 znaków
   EN: Fluorescence Shard
   PL: Odłamek Świetlówki
233. [Status [AaCePcBb] — opis] 턴 시작 시 호흡 3 얻음, 호흡 횟수 2 증가
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBb].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 3 Poise and +2 Poise Count
   PL: Na początku tury zyskuje Oddech 3, licznik Oddechu +2
234. [Status [AaCePcBc] — nazwa] 맹목
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBc].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBc]`
   limit: do 40 znaków
   EN: Blind Obsession
   PL: Ślepa Obsesja
235. [Status [AaCePcBc] — opis] 수치가 3이 되면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBc].desc
   limit: do 120 znaków
   EN: At 3+ value, this unit becomes staggered.
   PL: Gdy wartość osiągnie 3, popada w przełamanie.
236. [Status [AaCePcBg] — nazwa] 유충
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBg].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBg]`
   limit: do 40 znaków
   EN: Larva
   PL: Larwa
237. [Status [AaCePcBg] — opis] 턴 종료 시 현재 체력이 가장 높은 아군에게 유충이 옮겨감.\n턴 시작 시 수치만큼 정신력 피해를 얻음.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBg].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Move Larva to the ally with the highest HP.\nTurn Start: Lose SP equal to the value of Larva on self.
   PL: Na koniec tury larwa przenosi się na sojusznika z najwyższym obecnym HP.\nNa początku tury zyskuje obrażenia Poczytalności równe wartości efektu.
238. [Status [AaCePcBh] — nazwa] 녹색 점액
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBh].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBh]`
   limit: do 40 znaków
   EN: Green Slime
   PL: Zielony Śluz
239. [Status [AaCePcBh] — opis] 감소할 때마다, 다음 턴에 녹색 점액을 생성함.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBh].desc
   limit: do 120 znaków
   EN: Generates Green Slime next turn every time this value shrinks
   PL: Przy każdym spadku w następnej turze powstaje Zielony Śluz.
240. [Status [AaCePcBi] — nazwa] 거친 호흡
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBi].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBi]`
   limit: do 40 znaków
   EN: Uneven Breathing
   PL: Ciężkie Dyszenie
241. [Status [AaCePcBi] — opis] 턴 종료 시 호흡을 5 잃음.\n가하는 피해량 +50%, 받는 피해량 +50%
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBi].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 5 Poise.\nDeal +50% damage and receive +50% damage
   PL: Na koniec tury traci 5 Oddechu.\nZadawane obrażenia +50%, otrzymywane obrażenia +50%
242. [Status [AaCePcBi] — podsumowanie] 가하는 피해량 +50%, 받는 피해량 +50%
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBi].summary
   limit: do 120 znaków
   EN: Deal +50% damage and receive +50% damage
   PL: Zadawane obrażenia +50%, otrzymywane obrażenia +50%
243. [Status [AaCePcBj] — nazwa] 사냥감의 징표
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBj].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBj]`
   limit: do 40 znaków
   EN: Prey Mark
   PL: Piętno Zwierzyny
244. [Status [AaCePcBj] — opis] 모든 피쿼드 선원의 타겟이 됨\n피쿼드 선원에게 받는 피해 50% 증가
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBj].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All Pequod crew targets this unit\nTake +50% damage from Pequod crew
   PL: Staje się celem wszystkich marynarzy Pequoda\nObrażenia otrzymywane od marynarzy Pequoda +50%
245. [Status [AaCePcBj] — podsumowanie] 피쿼드 선원에게 받는 피해 50% 증가
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBj].summary
   limit: do 120 znaków
   EN: Take +50% damage from Pequod crew
   PL: Obrażenia otrzymywane od marynarzy Pequoda +50%
246. [Status [AaCePcBk] — nazwa] 결박
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBk].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBk]`
   limit: do 40 znaków
   EN: Tangle
   PL: Skrępowanie
247. [Status [AaCePcBk] — opis] 포획 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBk].desc
   limit: do 120 znaków
   EN: If inflicted against a target with Capture, Stagger target
   PL: Jeśli ten sam cel ma efekt Pochwycenie, popada w przełamanie
248. [Status [AaCePcBk] — podsumowanie] 조건 만족 시 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBk].summary
   limit: do 120 znaków
   EN: Stagger target under certain conditions
   PL: Po spełnieniu warunku cel popada w przełamanie
249. [Status [AaCePcBl] — nazwa] 포획
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBl].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBl]`
   limit: do 40 znaków
   EN: Capture
   PL: Pochwycenie
250. [Status [AaCePcBl] — opis] 결박 과 같은 대상에게 부여되면, 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBl].desc
   limit: do 120 znaków
   EN: If inflicted against a target with Tangle, Stagger target
   PL: Jeśli ten sam cel ma efekt Skrępowanie, popada w przełamanie
251. [Status [AaCePcBl] — podsumowanie] 조건 만족 시 대상이 흐트러짐 상태가 됨
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBl].summary
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Status [AaCePcBn] — nazwa] 거역할 수 없는 명령
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBn].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBn]`
   limit: do 40 znaków
   EN: Undefiable Command
   PL: Nieodparty Rozkaz
253. [Status [AaCePcBn] — opis] 스킬 사용 시 체력이 현재 체력의 10%만큼 감소. 스킬 최종 위력 +1,\n적중 시 에이해브의 정신력 8 회복, 자신과 에이해브에게 호흡 2 부여
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBn].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 10% of current HP when using a Skill. Skill Final Power +1\nOn Hit, Ahab heals 8 SP; apply 2 Poise to self and Ahab
   PL: Przy użyciu umiejętności HP spada o 10% obecnego HP. Moc końcowa umiejętności +1,\npo trafieniu Ahab odzyskuje 8 Poczytalności; Oddech 2 dla siebie i Ahaba
254. [Status [AaCePcBn] — podsumowanie] 스킬 사용 시 체력 감소, 최종 위력 +1.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBn].summary
   limit: do 120 znaków
   EN: Lose HP when using a Skill; Final Power +1
   PL: Przy użyciu umiejętności spadek HP, moc końcowa +1.
255. [Status [AaCePcBo] — nazwa] 핍의 자아
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBo].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBo]`
   limit: do 40 znaków
   EN: Pip's Ego
   PL: Jaźń Pipa
256. [Status [AaCePcBo] — opis] 턴 시작 시 수치 1당 정신력 3 회복.\n회피 실패 시, 죄책감의 무게 스킬 사용 시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBo].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Heal 3 SP per value.\nDecreases when using Weight of Guilt after failing Evade.\nTurn End: If at 0, get Staggered.
   PL: Początek tury: +3 Poczytalności za punkt.\nMaleje po nieudanym uniku i przy Ciężarze winy.\nWartość 0 na koniec tury: przełamanie.
257. [Status [AaCePcBo] — podsumowanie] 수치에 비례하여 정신력 회복. 회피 실패 시, 특정 스킬 사용 시 감소.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBo].summary
   limit: do 120 znaków
   EN: Heal SP by value. Reduce value when failing Evade or after using certain Skills.
   PL: Odzyskuje Poczytalność proporcjonalnie do wartości. Maleje po nieudanym uniku i przy użyciu określonej umiejętności.
258. [Status [AaCePcBp] — nazwa] 스타벅의 자아
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBp].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBp]`
   limit: do 40 znaków
   EN: Starbuck's Ego
   PL: Jaźń Starbucka
259. [Status [AaCePcBp] — opis] 턴 시작 시 수치 5당 보호 1 얻음.\n사냥감의 징표 가 있는 대상과의 합 패배 시 합에서 파괴된 코인 수만큼 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBp].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Gain 1 Protection for every 5 value.\nDecreases for every Coin destroyed in Clash against targets with Prey Mark.\nTurn End: If at 0, get Staggered.
   PL: Na początku tury za każde 5 punktów wartości zyskuje Ochronę 1.\nPo przegranym starciu z Piętnem Zwierzyny maleje o liczbę zniszczonych monet.\nWartość 0 na koniec tury: przełamanie.
260. [Status [AaCePcBp] — podsumowanie] 수치에 비례하여 보호 얻음. 특정 대상과의 합 패배 시 감소.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBp].summary
   limit: do 120 znaków
   EN: Gain Protection by value. Reduce value when losing Clash against certain targets.
   PL: Zyskuje Ochronę proporcjonalnie do wartości. Maleje po przegranym starciu z określonym celem.
261. [Status [AaCePcBq] — nazwa] 퀴케그의 자아
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBq].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBq]`
   limit: do 40 znaków
   EN: Queequeg's Ego
   PL: Jaźń Queequeg
262. [Status [AaCePcBq] — opis] 턴 종료 시 보호막이 남아있으면 수치 증가\n턴 종료 시 보호막이 없거나 탈색된 참회 스킬 사용시 감소.\n턴 종료 시 수치가 0이면 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBq].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Gain value if Shielded\nTurn End: Lose value when without Shield or when using Bleached Atonement.\nTurn End: At 0, get Staggered.
   PL: Jeśli na koniec tury zostaje Tarcza, wartość rośnie\nMaleje bez Tarczy na koniec tury lub przy Wyblakłej Skrusze.\nWartość 0 na koniec tury: przełamanie.
263. [Status [AaCePcBq] — podsumowanie] 턴 종료 시 보호막 유무에 따라 수치 증가 또는 감소.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBq].summary
   limit: do 120 znaków
   EN: Turn End: Depending on whether this unit is Shielded or not, lose or gain value.
   PL: Na koniec tury wartość rośnie lub maleje zależnie od tego, czy jest Tarcza.
264. [Status [AaCePcBe] — nazwa] 하얀 공황
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBe].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBe]`
   limit: do 40 znaków
   EN: Pallid Panic
   PL: Biała Panika
265. [Status [AaCePcBe] — opis] 정신력 감소 효율 +2
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBe].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Status [AaCePcBf] — nazwa] 하얀 공황
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBf].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBf]`
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Status [AaCePcBf] — opis] 턴 종료 시 속박 2를 얻음.\n자신이 사용하는 모든 코인이 뒷면이 나옴.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBf].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 2 Bind at Turn End.\nEvery Coin this unit flips lands on tails.
   PL: Na koniec tury zyskuje Spętanie 2.\nNa wszystkich monetach używanych przez tę jednostkę wypada reszka.
268. [Status [AaCePcBr] — nazwa] 원호 방어 보호막
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBr].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBr]`
   limit: do 40 znaków
   EN: Assist Barrier
   PL: Tarcza Osłaniania
269. [Status [AaCePcBr] — opis] 피격 시 피해만큼 수치 감소.\n턴 종료 시 사라지지 않음.\n에이헤브가 1페이즈일 때, 턴 종료 시 수치가 0이 되면 다음 턴에 흐트러짐 상태가 됨.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBr].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduce value by the amount of damage taken.\nDoes not expire at the end of the turn.\nTurn End: If this value becomes 0 during Ahab's 1st phase, get Staggered next turn.
   PL: Po przyjęciu ciosu wartość maleje o otrzymane obrażenia.\nEfekt nie znika na koniec tury.\nJeśli w 1. fazie Ahaba wartość na koniec tury wynosi 0, w następnej turze popada w przełamanie.
270. [Status [AaCePcBs] — nazwa] 원호 방어
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBs].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBs]`
   limit: do 40 znaków
   EN: Assist Defense
   PL: Osłanianie
271. [Status [AaCePcBs] — opis] 에이해브를 공격하는 스킬의 타겟팅이 자신의 슬롯으로 이동됨.\n이 효과를 가진 캐릭터의 슬롯 가중치가 무제한으로 증가함.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBs].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Pull skills targeting Ahab to this unit's slot.\nThe unit with this effect has unlimited Slot Weight.
   PL: Umiejętności atakujące Ahaba zostają przekierowane na slot tej jednostki.\nWaga slotu postaci z tym efektem rośnie bez ograniczeń.
272. [Status [AaCePcBt] — nazwa] 원호 공격
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBt].name
   kontekst: identyfikator statusu w tekstach: `[AaCePcBt]`
   limit: do 40 znaków
   EN: Assist Attack
   PL: Atak Wspierający
273. [Status [AaCePcBt] — opis] 에이해브의 공격 스킬 종료 시 에이해브가 공격한 대상을 1회 일방 공격함.\n이 때 사용하는 스킬은 '명령을 받들어...' 스킬과 동일한 코인 값, 코인 효과, 공격 레벨을 가짐.
   źródło: Bufs-a1c5p3.json :: dataList[id=AaCePcBt].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After Ahab's attack, commence unopposed attack against the same target Ahab attacked.\nThe Skill used in this action has the same Offense Level, Coin values and effects as this unit's 'I Follow Orders...' Skill.
   PL: Po zakończeniu umiejętności ataku Ahaba wykonuje 1 atak jednostronny na zaatakowany przez Ahaba cel.\nUżyta wtedy umiejętność ma te same wartości monet, efekty monet i poziom ataku co umiejętność ‘Wykonuję rozkazy…’.

## Statusy i efekty bojowe — Bufs-a1c6p1
- plik gry: `Bufs-a1c6p1.json`

274. [Status [CleanUp_LowMorale] — nazwa] 정리 강박
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[CleanUp_LowMorale]`
   limit: do 40 znaków
   EN: Organization Compulsion
   PL: Obsesja Porządku
275. [Status [CleanUp_LowMorale] — opis] - 사기 저하\n- 합 패배 시 정신력 5 감소. 피격 시 다음 턴에 신속 1 얻음 (최대 2)
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Lose 5 SP on Clash Lose. Gain 1 Haste next turn when hit (max 2)
   PL: - Niskie morale\n- Po przegranym starciu Poczytalność -5. Po ciosie: na następną turę Przyspieszenie 1 (maks. 2)
276. [Status [CleanUp_LowMorale] — podsumowanie] 합 패배 시 정신력 5 감소. 피격 시 다음 턴에 신속 1 얻음
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_LowMorale].summary
   limit: do 120 znaków
   EN: Lose 5 SP on Clash Lose. Gain 1 Haste next turn when hit
   PL: Po przegranym starciu Poczytalność -5. Po przyjęciu ciosu: na następną turę Przyspieszenie 1
277. [Status [CleanUp_Panic] — nazwa] 정리 강박
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_Panic].name
   kontekst: identyfikator statusu w tekstach: `[CleanUp_Panic]`
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Status [CleanUp_Panic] — opis] - 패닉\n- 취약 2 얻음. 피격 시 다음 턴에 신속 1 얻음 (최대 3)
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Fragile. Gain 1 Haste next turn when hit (max 3)
   PL: - Panika\n- Zyskuje Podatność 2. Po przyjęciu ciosu: na następną turę Przyspieszenie 1 (maks. 3)
279. [Status [CleanUp_Panic] — podsumowanie] 취약 2 얻음. 피격 시 다음 턴에 신속 1 얻음
   źródło: Bufs-a1c6p1.json :: dataList[id=CleanUp_Panic].summary
   limit: do 120 znaków
   EN: Gain 3 Fragile. Gain 1 Haste next turn when hit
   PL: Zyskuje Podatność 2. Po przyjęciu ciosu: na następną turę Przyspieszenie 1
280. [Status [Acclamation_LowMorale] — nazwa] 저택의 메아리
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Acclamation_LowMorale]`
   limit: do 40 znaków
   EN: Echoes of the Manor
   PL: Echo Dworu
281. [Status [Acclamation_LowMorale] — opis] - 사기 저하\n- 자신의 합 위력 -1. 앞면 적중 시 피해량 +10%
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Clash Power -1 on self. Deal +10% damage on Heads Hit
   PL: - Niskie morale\n- Siła starcia -1. Przy trafieniu orłem obrażenia +10%
282. [Status [Acclamation_LowMorale] — podsumowanie] 자신의 합 위력 -1. 앞면 적중 시 피해량 +10%
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_LowMorale].summary
   limit: do 120 znaków
   EN: Clash Power -1 on self. Deal +10% damage on Heads Hit
   PL: Siła starcia -1. Przy trafieniu orłem obrażenia +10%
283. [Status [Acclamation_Panic] — nazwa] 저택의 메아리
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Acclamation_Panic]`
   (powtórzenie elementu 280 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Status [Acclamation_Panic] — opis] - 패닉\n- 자신의 합 위력 -2. 피해량 증가 1 얻음
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Clash Power -2 on self. Gain 1 Damage Up
   PL: - Panika\n- Siła starcia -2. Zyskuje Wzrost Obrażeń 1
285. [Status [Acclamation_Panic] — podsumowanie] 자신의 합 위력 -2. 피해량 증가 1 얻음
   źródło: Bufs-a1c6p1.json :: dataList[id=Acclamation_Panic].summary
   limit: do 120 znaków
   EN: Clash Power -2 on self. Gain 1 Damage Up
   PL: Siła starcia -2. Zyskuje Wzrost Obrażeń 1
286. [Status [Unstable_LowMorale] — nazwa] 분열
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Unstable_LowMorale]`
   limit: do 40 znaków
   EN: Splitting
   PL: Rozszczepienie
287. [Status [Unstable_LowMorale] — opis] - 사기 저하\n- 합 진행 시 매 합마다 자신의 체력 2 피해, 턴 시작 시 공격 레벨 증가 1 얻음.
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Lose 2 HP on self with every Clash. Gain 1 Offense Level Up at Turn Start.
   PL: - Niskie morale\n- Przy każdym starciu 2 pkt obrażeń HP, na początku tury Wzrost Poziomu Ataku 1.
288. [Status [Unstable_LowMorale] — podsumowanie] 합마다 자신의 체력 2 피해
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_LowMorale].summary
   limit: do 120 znaków
   EN: Lose 2 HP on self with every Clash
   PL: Przy każdym starciu 2 pkt obrażeń HP
289. [Status [Unstable_Panic] — nazwa] 분열
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Unstable_Panic]`
   (powtórzenie elementu 286 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Status [Unstable_Panic] — opis] - 패닉\n- 합 진행 시 매 합마다 자신의 체력 3 피해, 턴 시작 시 공격 레벨 증가 2 얻음.
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Lose 3 HP on self with every Clash. Gain 2 Offense Level Up at Turn Start.
   PL: - Panika\n- Przy każdym starciu 3 pkt obrażeń HP, na początku tury Wzrost Poziomu Ataku 2.
291. [Status [Unstable_Panic] — podsumowanie] 합마다 자신의 체력 3 피해
   źródło: Bufs-a1c6p1.json :: dataList[id=Unstable_Panic].summary
   limit: do 120 znaków
   EN: Lose 3 HP on self with every Clash
   PL: Przy każdym starciu 3 pkt obrażeń HP
292. [Status [AaCfPaBa] — nazwa] 상실
   źródło: Bufs-a1c6p1.json :: dataList[id=AaCfPaBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPaBa]`
   limit: do 40 znaków
   EN: Bereavement
   PL: Strata
293. [Status [AaCfPaBa] — opis] 턴 종료 시 정신력이 -15 이상이면, 정신력 10 감소.\n피격 시 정신력 2 감소, 다음 턴에 공격 레벨 증가 1 얻음.(턴 당 3회)\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.
   źródło: Bufs-a1c6p1.json :: dataList[id=AaCfPaBa].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: at -15 or higher SP, lose 10 SP.\nWhen hit, lose 2 SP and gain 1 Offense Level Up next turn. (3 times per turn)\nTurn Start: at less than 0 SP, gain 3 Attack Power Up.
   PL: Koniec tury: przy Poczytalności od -15 traci jej 10 pkt.\nPo ciosie Poczytalność -2, na następną turę Wzrost Poziomu Ataku 1. (3 razy na turę)\nPoczątek tury: przy Poczytalności poniżej 0 Wzrost Mocy Ataku 3.
294. [Status [AaCfPaBa] — podsumowanie] 피격 시 정신력 2 감소, 다음 턴에 공격 레벨 증가 1 얻음.\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.
   źródło: Bufs-a1c6p1.json :: dataList[id=AaCfPaBa].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit, lose SP and gain 1 Offense Level Up next turn.\nTurn Start: at less than 0 SP, gain 3 Attack Power Up.
   PL: Po przyjęciu ciosu Poczytalność -2, na następną turę Wzrost Poziomu Ataku 1.\nPrzy Poczytalności poniżej 0 na początku tury: Wzrost Mocy Ataku 3.

## Statusy i efekty bojowe — Bufs-a1c6p2
- plik gry: `Bufs-a1c6p2.json`

295. [Status [Vengeance_LowMorale] — nazwa] 복수
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Vengeance_LowMorale]`
   limit: do 40 znaków
   EN: Revenge
   PL: Zemsta
296. [Status [Vengeance_LowMorale] — opis] - 사기 저하\n- 방어 레벨 감소 3, 피해량 증가 3 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 3 Defense Level Down and 3 Damage Up
   PL: - Niskie morale\n- Zyskuje Spadek Poziomu Obrony 3 i Wzrost Obrażeń 3
297. [Status [Vengeance_LowMorale] — podsumowanie] 방어 레벨 감소 3, 피해량 증가 3 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_LowMorale].summary
   limit: do 120 znaków
   EN: Gain 3 Defense Level Down and 3 Damage Up
   PL: Zyskuje Spadek Poziomu Obrony 3 i Wzrost Obrażeń 3
298. [Status [Vengeance_Panic] — nazwa] 복수
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Vengeance_Panic]`
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Status [Vengeance_Panic] — opis] - 패닉\n- 방어 레벨 감소 6, 피해량 증가 5 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 6 Defense Level Down and 5 Damage Up
   PL: - Panika\n- Zyskuje Spadek Poziomu Obrony 6 i Wzrost Obrażeń 5
300. [Status [Vengeance_Panic] — podsumowanie] 방어 레벨 감소 6, 피해량 증가 5 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=Vengeance_Panic].summary
   limit: do 120 znaków
   EN: Gain 6 Defense Level Down and 5 Damage Up
   PL: Zyskuje Spadek Poziomu Obrony 6 i Wzrost Obrażeń 5
301. [Status [AaCfPbBe] — nazwa] 사냥감 표시
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBe].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBe]`
   limit: do 40 znaków
   EN: Marked Prey
   PL: Oznaczenie Zwierzyny
302. [Status [AaCfPbBe] — opis] - 이번 턴동안 피해 받지 않고 공격 종료시, 열등감 1 부여 이후 소멸\n- 최대 1
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBe].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit does not take damage during this turn, inflict 1 Inferiority Complex at Attack End then expires\n- Max Stack: 1
   PL: - Jeśli w tej turze zakończy atak bez otrzymania obrażeń, nakłada Kompleks niższości 1 i znika\n- Maks. 1
303. [Status [AaCfPbBf] — nazwa] 열등감
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBf].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBf]`
   limit: do 40 znaków
   EN: Inferiority Complex
   PL: Kompleks Niższości
304. [Status [AaCfPbBf] — opis] - 피격시마다 받는 체력 피해량의 (20% * {0})만큼 피해를 입음.\n- 최대 5
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBf].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Every time this unit is hit, take ((20% of HP damage taken) * {0}) damage\n- Max Value: 5
   PL: - Po każdym przyjęciu ciosu otrzymuje obrażenia równe (20% x {0}) otrzymanych obrażeń HP.\n- Maks. 5
305. [Status [AaCfPbBf] — podsumowanie] 받는 체력 피해량의 (20% * {0})만큼 피해를 입음.
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBf].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Take ((20% of HP damage taken) * {0}) damage
   PL: Otrzymuje obrażenia równe (20% x {0}) otrzymanych obrażeń HP.
306. [Status [AaCfPbBa] — nazwa] 폭발하는 우울
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBa]`
   limit: do 40 znaków
   EN: Explosive Gloom
   PL: Wybuchowe Przygnębienie
307. [Status [AaCfPbBa] — opis] - 우울 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 정신력 피해 3, 자신은 침잠 횟수를 1 얻고, 다음 턴에 공격 레벨 증가 1 얻음 (턴 당 최대 9회 발동)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gloom Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: inflict 3 SP damage on the attacker, gain 1 Sinking Count, and gain 1 Offense Level Up next turn (9 times per turn)
   PL: - Odporność na typ Przygnębienie +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu zadaje celowi 3 pkt obrażeń Poczytalności, zyskuje Zatonięcie (licznik 1) i w następnej turze Wzrost Poziomu Ataku 1 (maks. 9 razy na turę)
308. [Status [AaCfPbBa] — podsumowanie] 우울 속성에만 취약해짐.\n피격 시 정신력 피해 3, 자신은 침잠 횟수를 1 얻고, 다음 턴에 공격 레벨 증가 1 얻음.
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBa].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resistance to Gloom(and only Gloom) becomes Fatal.\nWhen hit: Inflict 3 SP damage on the attacker, gain 1 Sinking Count, and gain 1 Offense Level Up next turn.
   PL: Podatność tylko na typ Przygnębienie.\nPo przyjęciu ciosu zadaje atakującemu 3 pkt obrażeń Poczytalności, zyskuje licznik Zatonięcia 1 i na następną turę Wzrost Poziomu Ataku 1.
309. [Status [AaCfPbBb] — nazwa] 폭발하는 질투
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBb].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBb]`
   limit: do 40 znaków
   EN: Explosive Envy
   PL: Wybuchowa Zazdrość
310. [Status [AaCfPbBb] — opis] - 질투 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 대상에게 공격 레벨 증가 1, 출혈 2, 출혈 횟수 2 부여, 다음 턴에 방어 레벨 감소 1 얻음 (턴 당 최대 9회 발동)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBb].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Envy Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: apply 1 Offense Level Up, inflict 2 Bleed, and 2 Bleed Count on attacker, and gain 1 Defense Level Down next turn (9 times per turn)
   PL: - Odporność na typ Zazdrość +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu nakłada na cel Wzrost Poziomu Ataku 1, Krwawienie 2 (licznik 2) i w następnej turze zyskuje Spadek Poziomu Obrony 1 (maks. 9 razy na turę)
311. [Status [AaCfPbBb] — podsumowanie] 질투 속성에만 취약해짐.\n피격 시 공격 레벨 증가 1, 출혈 2, 출혈 횟수 2 부여, 다음 턴에 방어 레벨 감소 1 얻음.
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBb].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resistance to Envy(and only Envy) becomes Fatal\nWhen hit: apply 1 Offense Level Up, 2 Bleed, and 2 Bleed Count on target, and gain 1 Defense Level Down next turn
   PL: Podatność tylko na typ Zazdrość.\nPo przyjęciu ciosu nakłada Wzrost Poziomu Ataku 1, Krwawienie 2 (licznik 2) i na następną turę zyskuje Spadek Poziomu Obrony 1.
312. [Status [AaCfPbBc] — nazwa] 폭발하는 분노
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBc].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBc]`
   limit: do 40 znaków
   EN: Explosive Wrath
   PL: Wybuchowy Gniew
313. [Status [AaCfPbBc] — opis] - 분노 속성 내성 +0.3\n- 그 외 속성 내성 -0.5\n- 피격 시 다음 턴에 공격 레벨 증가 1, 방어 레벨 감소 1 얻음 (턴 당 최대 9회 발동)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBc].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Wrath Affinity Resistance +0.3\n- Other Affinity Resistance -0.5\n- When hit: Gain 1 Offense Level Up and 1 Defense Level Down next turn (9 times per turn)
   PL: - Odporność na typ Gniew +0,3\n- Odporność na pozostałe typy -0,5\n- Po przyjęciu ciosu w następnej turze zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1 (maks. 9 razy na turę)
314. [Status [AaCfPbBc] — podsumowanie] 분노 속성에만 취약해짐.\n피격 시 다음 턴에 공격 레벨 증가 1, 방어 레벨 감소 1 얻음.
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBc].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resistance to Wrath(and only Wrath) becomes Fatal.\nWhen hit, gain 1 Offense Level Up and 1 Defense Level Down.
   PL: Podatność tylko na typ Gniew.\nPo przyjęciu ciosu zyskuje na następną turę Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1.
315. [Status [AaCfPbBd] — nazwa] 깊은 상실
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBd].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBd]`
   limit: do 40 znaków
   EN: Deep Bereavement
   PL: Głęboka Strata
316. [Status [AaCfPbBd] — opis] 턴 시작 시 속도 5 감소, 방어 레벨 감소 5 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBd].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 5 Speed and gain 5 Defense Level Down
   PL: Na początku tury szybkość -5, zyskuje Spadek Poziomu Obrony 5
317. [Status [AaCfPbBg] — nazwa] 흐트러진 그림
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBg].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBg]`
   limit: do 40 znaków
   EN: Misshapen Painting
   PL: Rozmazany Obraz
318. [Status [AaCfPbBg] — opis] - 사기저하\n- 공격 위력 증가 1, 취약 1 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBg].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Attack Power Up & 1 Fragile
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 1 i Podatność 1
319. [Status [AaCfPbBh] — nazwa] 흐트러진 그림
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBh].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBh]`
   (powtórzenie elementu 317 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Status [AaCfPbBh] — opis] - 패닉\n- 더하기 코인 강화 1, 취약 3 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBh].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Plus Coin Boost & 3 Fragile
   PL: - Panika\n- Zyskuje Wzmocnienie Monet Dodatnich 1 i Podatność 3
321. [Status [AaCfPbBi] — nazwa] 증오
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBi].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBi]`
   limit: do 40 znaków
   EN: Hatred
   PL: Nienawiść
322. [Status [AaCfPbBi] — opis] - 사기저하\n- 합 승리 시 다음 턴에 공격 레벨 증가를 1 얻음. (턴 당 최대 3)\n합 패배 시 방어 레벨 증가를 1 얻음. (턴 당 최대 3)
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBi].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Clash Win: Gain 1 Offense Level Up next turn. (max 3 per turn)\nClash Lose: Gain 1 Defense Level Up. (max 3 per turn)
   PL: - Niskie morale\n- Po wygranym starciu: na następną turę Wzrost Poziomu Ataku 1. (maks. 3/turę)\nPo przegranym starciu zyskuje Wzrost Poziomu Obrony 1. (maks. 3 na turę)
323. [Status [AaCfPbBj] — nazwa] 증오
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBj].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPbBj]`
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Status [AaCfPbBj] — opis] - 패닉\n- 합 승리 시 이번 턴과 다음 턴에 공격 레벨 증가를 1 얻음. (턴 당 최대 3)\n합 패배 시 방어 레벨 증가를 1 얻음. (턴 당 최대 3)\n턴 종료 시 다음 턴에 신속을 2 얻음
   źródło: Bufs-a1c6p2.json :: dataList[id=AaCfPbBj].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Clash Win: Gain 1 Offense Level Up this turn and next turn. (max 3 per turn)\nClash Lose: Gain 1 Defense Level Up. (max 3 per turn)\nTurn End: Gain 2 Haste next turn
   PL: - Panika\n- Po wygranym starciu: na tę i następną turę Wzrost Poziomu Ataku 1. (maks. 3 na turę)\nPo przegranym starciu zyskuje Wzrost Poziomu Obrony 1. (maks. 3 na turę)\nNa koniec tury zyskuje na następną turę Przyspieszenie 2

## Statusy i efekty bojowe — Bufs-a1c6p3
- plik gry: `Bufs-a1c6p3.json`

325. [Status [AaCfPcBe] — nazwa] 깊은 상실
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBe].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBe]`
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Status [AaCfPcBe] — opis] 공격 종료 시 정신력 5 피해 입힘.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBe].desc
   limit: do 120 znaków
   EN: Inflict 5 SP damage at Attack End.
   PL: Po zakończeniu ataku zadaje 5 pkt obrażeń Poczytalności.
327. [Status [AaCfPcBf] — nazwa] 해방되지 못한 서글픔
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBf].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBf]`
   limit: do 40 znaków
   EN: Fettered Woe
   PL: Niewyzwolony Smutek
328. [Status [AaCfPcBf] — opis] 특정 조건에서 턴 종료시 3이상이면, 다음 턴에 모든 부위가 흐트러짐 상태가 됨.\n사슬 부위에 취약을 3 얻고 소멸함.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBf].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Under a certain condition, and at 3+ Value at Turn End, all Parts become Staggered next turn.\nExpires after applying 3 Fragile to the Chain Part
   PL: Jeśli przy określonym warunku na koniec tury wynosi co najmniej 3, w następnej turze przełamanie wszystkich części.\nZyskuje Podatność 3 na części z łańcuchem i znika.
329. [Status [AaCfPcBg] — nazwa] 분노의 대상
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBg].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBg]`
   limit: do 40 znaków
   EN: Subject of Wrath
   PL: Obiekt Gniewu
330. [Status [AaCfPcBg] — opis] 마음이 찢겨진 히스클리프의 공격에 우선 지정 당함.\n죽음을 맞이할 때, 다른 인격에게 부여가 됨.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBg].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Becomes a priority attack target for Heathcliff The Heartbroken.\nWhen this unit is killed, this effect moves to a different Identity.
   PL: Priorytetowy cel ataków Heathcliffa o rozdartym sercu.\nPo śmierci efekt przechodzi na inną Tożsamość
331. [Status [AaCfPcBb] — nazwa] 버틀러의 표식
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBb].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBb]`
   limit: do 40 znaków
   EN: Butler's Mark
   PL: Znak Butlera
332. [Status [AaCfPcBb] — opis] 특정 공격 스킬의 가중치 증가에 사용됨
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBb].desc
   limit: do 120 znaków
   EN: Used to raise Atk Weight of certain Attack Skills
   PL: Służy do zwiększania wagi określonych umiejętności ataku
333. [Status [AaCfPcBc] — nazwa] 포박술
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBc].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBc]`
   limit: do 40 znaków
   EN: Binding Technique
   PL: Sztuka Pętania
334. [Status [AaCfPcBc] — opis] - 최대 3\n- 턴 종료시 1 증가\n- 턴 종료 시 다음 턴에 속박을 수치만큼 얻음.\n- 턴 종료 시 수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.\n소멸하지 않음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBc].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max 3\n- Turn End: increases by 1\n- Turn End: gain Bind equal to the Value of this effect.\n- Turn End: if at 3 Value, become Staggered for the rest of the Encounter.\nDoes not expire.
   PL: - Maks. 3\n- Na koniec tury rośnie o 1\n- Na koniec tury zyskuje na następną turę Spętanie o wartości efektu.\n- Jeśli na koniec tury wartość wynosi 3, popada w przełamanie do końca tej walki.\nEfekt nie znika.
335. [Status [AaCfPcBc] — podsumowanie] 다음 턴에 속박을 수치만큼 얻음.\n수치가 3이면, 이번 전투 동안 흐트러짐 상태가 됨.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBc].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Bind equal to the Value next turn.\nIf at 3 Value, become Staggered for the rest of the Encounter.
   PL: Zyskuje na następną turę Spętanie o wartości efektu.\nPrzy wartości 3 przełamanie do końca tej walki.
336. [Status [AaCfPcBa] — nazwa] 각오
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBa]`
   limit: do 40 znaków
   EN: Determination
   PL: Determinacja
337. [Status [AaCfPcBa] — opis] 피격 시 다음 턴에 공격 레벨 증가 1 얻음.(턴 당 3회)\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.\n자신이 고정 편성되어야 하는 전투에서 자신의 퇴각 관련 기능이 작동하지 않음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBa].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When attacked, gain 1 Offense Level Up next turn. (3 times per turn)\n- Turn Start: If at less than 0 SP, gain 3 Attack Power Up.\nThis unit's Retreat abilities do not activate for the duration of this Encounter.
   PL: Po przyjęciu ciosu zyskuje na następną turę Wzrost Poziomu Ataku 1. (3 razy na turę)\nJeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.\nW walkach z obowiązkowym udziałem tej jednostki jej funkcje związane z odwrotem nie działają.
338. [Status [AaCfPcBa] — podsumowanie] 피격 시 공격 레벨 증가 1 얻음.\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBa].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit, gain 1 Offense Level Up next turn.\nTurn Start: at less than 0 SP, gain 3 Attack Power Up.
   PL: Po przyjęciu ciosu zyskuje Wzrost Poziomu Ataku 1.\nPrzy Poczytalności poniżej 0 na początku tury: Wzrost Mocy Ataku 3.
339. [Status [AaCfPcBh] — nazwa] 고통스러운 분노
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBh].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBh]`
   limit: do 40 znaków
   EN: Excruciating Rage
   PL: Bolesny Gniew
340. [Status [AaCfPcBh] — opis] 공격자에게 폭발하는 분노가 있으면 받는 피해 +100%
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBh].desc
   limit: do 120 znaków
   EN: If the attacker has Explosive Wrath, take +100% damage
   PL: Jeśli atakujący ma efekt Wybuchowy gniew, otrzymywane obrażenia +100%
341. [Status [AaCfPcBm] — nazwa] 고통의 벼락
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBm].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBm]`
   limit: do 40 znaków
   EN: Lightning of Suffering
   PL: Grom Udręki
342. [Status [AaCfPcBm] — opis] - 합 승리 시 대상에게 찢어지는 마음을 부여하고, 대상에게 체력 피해를 7 준다.\n- 합 패배 또는 일방 공격 종료 시 찢어지는 마음을 얻고, 체력 피해를 7 받는다.\n- 스킬 종료 시 1 감소
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBm].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Win: Inflict Breaking Heart and deal 7 HP damage.\n- Clash Lose or After Unopposed Attack: Gain Breaking Heart and take 7 HP damage.\n- Reduced by 1 at Skill End
   PL: - Po wygranym starciu nakłada na cel Pękające serce i zadaje mu 7 pkt obrażeń HP.\n- Po przegranym starciu lub ataku jednostronnym zyskuje Pękające serce, 7 obrażeń HP.\n- Po zakończeniu umiejętności maleje o 1
343. [Status [AaCfPcBn] — nazwa] 찢어지는 마음
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBn].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBn]`
   limit: do 40 znaków
   EN: Breaking Heart
   PL: Pękające Serce
344. [Status [AaCfPcBn] — opis] - (수치 X 0.2)만큼 모든 죄악 속성 내성 증가\n- 수치가 3이 되면 흐트러짐 상태가 된다.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Every Sin Affinity Resistance is increased by (Value x 0.2)\n- At 3 Value, become Staggered.
   PL: - Odporności na wszystkie typy grzechu rosną o (wartość x 0,2)\n- Gdy wartość osiągnie 3, popada w przełamanie.
345. [Status [AaCfPcBp] — nazwa] 다가갈 용기
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBp].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBp]`
   limit: do 40 znaków
   EN: Courage to Approach
   PL: Odwaga, by Podejść
346. [Status [AaCfPcBp] — opis] - 턴 종료시 정신력 10 회복\n- 매 턴마다 공격 위력 증가 3, 보호 5 얻음\n- 피격 시 정신력 5 회복. 다음 턴에 공격 레벨 증가 1 얻음.(턴 당 3회)\n- 턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.\n- 이번 전투동안 생존한 아군이 자신을 제외하여 1명 이상 있을 때, 히스클리프의 체력이 1 미만으로 감소하지 않는다.\n이번 전투동안 자신의 퇴각 관련 기능이 작동하지 않음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBp].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Heal 10 SP\n- Gain 3 Attack Power Up and 5 Protection every turn\n- When attacked, heal 5 SP. Gain 1 Offense Level Up next turn. (3 times per turn)\n- Turn Start: If at less than 0 SP, gain 3 Attack Power Up.\n- As long as there are 1 or more other surviving ally in this Encounter, Heathcliff's HP does not drop below 1.\nThis unit's Retreat abilities do not activate for the duration of this Encounter.
   PL: - Na koniec tury odzyskuje 10 pkt Poczytalności\n- Co turę zyskuje Wzrost Mocy Ataku 3 i Ochronę 5\n- Po przyjęciu ciosu odzyskuje 5 pkt Poczytalności. W następnej turze zyskuje Wzrost Poziomu Ataku 1. (3 razy na turę)\n- Jeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.\n- Gdy w tej walce żyje co najmniej 1 inny sojusznik, HP Heathcliffa nie spada poniżej 1.\nW tej walce funkcje związane z odwrotem nie działają.
347. [Status [AaCfPcBo] — nazwa] 각오
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBo].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBo]`
   (powtórzenie elementu 336 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Status [AaCfPcBo] — opis] 턴 종료 시 정신력 회복 10. 피격 시 다음 턴에 공격 레벨 증가 1 얻음.(턴 당 3회)\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.\n이번 전투동안 생존한 아군이 자신을 제외하여 1명 이상 있을 때, 히스클리프의 체력이 1 미만으로 감소하지 않는다.\n이번 전투동안 퇴각 관련 기능이 작동하지 않음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBo].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Heal 10 SP. When attacked, heal 5 SP. Gain 1 Offense Level Up next turn. (3 times per turn)\n- Turn Start: If at less than 0 SP, gain 3 Attack Power Up.\n- As long as there are 1 or more other surviving allies in this Encounter, Heathcliff's HP does not drop below 1.\nThis unit's Retreat abilities do not activate for the duration of this Encounter.
   PL: Na koniec tury odzyskuje 10 pkt Poczytalności. Po przyjęciu ciosu zyskuje na następną turę Wzrost Poziomu Ataku 1. (3 razy na turę)\nJeśli na początku tury Poczytalność jest poniżej 0, zyskuje Wzrost Mocy Ataku 3.\nGdy w tej walce żyje co najmniej 1 inny sojusznik, HP Heathcliffa nie spada poniżej 1.\nW tej walce funkcje związane z odwrotem nie działają.
349. [Status [AaCfPcBo] — podsumowanie] 턴 종료 시 정신력 회복 10.\n피격 시 공격 레벨 증가 1 얻음.\n턴 시작 시 정신력이 0 미만이면, 공격 위력 증가 3 얻음.
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBo].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: heal 10 SP. \nWhen hit, gain 1 Offense Level Up.\nTurn Start: at less than 0 SP, gain 3 Attack Power Up.
   PL: Koniec tury: +10 Poczytalności.\nPo przyjęciu ciosu: Wzrost Poziomu Ataku 1.\nPrzy Poczytalności poniżej 0 na początku tury: Wzrost Mocy Ataku 3.
350. [Status [AaCfPcBq] — nazwa] 찢긴 마음
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBq].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBq]`
   limit: do 40 znaków
   EN: Broken Heart
   PL: Rozdarte Serce
351. [Status [AaCfPcBq] — opis] - 최대 속도 값 +2\n- 매 턴마다 피해량 증가, 취약 3 얻음\n- 메인 공격 대상이 히스클리프면 공격 스킬의 최종 위력 +2\n- 히스클리프에게 합 패배 시 다음 턴에 속박 3, 피해량 감소 3 얻음
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBq].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Speed +2\n- Gain 3 Damage Up and 3 Fragile every turn\n- If the main target is Heathcliff, the Attack Skill gains Final Power +2\n- Clash Lose against Heathcliff: gain 3 Bind and 3 Damage Down next turn
   PL: - Maks. szybkość +2\n- Co turę zyskuje Wzrost Obrażeń i Podatność 3\n- Jeśli głównym celem ataku jest Heathcliff, moc końcowa umiejętności ataku +2\n- Po przegranym starciu z Heathcliffem w następnej turze zyskuje Spętanie 3 i Spadek Obrażeń 3
352. [Status [AaCfPcBr] — nazwa] 고통 속에서...비참하게 깨어나기를!
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBr].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBr]`
   limit: do 40 znaków
   EN: May She... Wake in Torment!
   PL: Obyś nędznie ocknął się… w męce!
353. [Status [AaCfPcBr] — opis] 고통의 벼락이 부여된 대상과 합 진행 시 합 위력 -6
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBr].desc
   limit: do 120 znaków
   EN: Clash Power -6 in a Clash against targets with Lightning of Suffering
   PL: W starciu z celem, na którym jest Grom Udręki, siła starcia -6
354. [Status [AaCfPcBi] — nazwa] 고열기전
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBi].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBi]`
   limit: do 40 znaków
   EN: Superthermogenesis
   PL: Mechanizm Gorączki
355. [Status [AaCfPcBi] — opis] 턴 종료 시 수치에 비례하여 고정 피해를 받고 효과 소멸
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBi].desc
   limit: do 120 znaków
   EN: Turn End: Take fixed damage based on Stack and lose this effect
   PL: Na koniec tury otrzymuje stałe obrażenia proporcjonalne do wartości, a efekt znika
356. [Status [AaCfPcBs] — nazwa] 방해하지마
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBs].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBs]`
   limit: do 40 znaków
   EN: Away With You
   PL: Nie Przeszkadzaj
357. [Status [AaCfPcBs] — opis] 남은 보호막 수치 : {0}
   źródło: Bufs-a1c6p3.json :: dataList[id=AaCfPcBs].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Remaining Shield Value : {0}
   PL: Pozostała wartość Tarczy: {0}
358. [Status [RageResonance] — nazwa] 움켜쥔 분노
   źródło: Bufs-a1c6p3.json :: dataList[id=RageResonance].name
   kontekst: identyfikator statusu w tekstach: `[RageResonance]`
   limit: do 40 znaków
   EN: Seized Wrath
   PL: Zaciśnięty Gniew
359. [Status [RageResonance] — opis] 턴 종료 시, 다음 턴에 공격 레벨 증가를 {0} 얻음 (매 턴마다 효과 강화됨)
   źródło: Bufs-a1c6p3.json :: dataList[id=RageResonance].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Turn End: gain {0} Offense Level Up next turn (effect intensifies with each turn)
   PL: Na koniec tury zyskuje na następną turę Wzrost Poziomu Ataku {0} (efekt rośnie z każdą turą)

## Statusy i efekty bojowe — Bufs-a1c7p1
- plik gry: `Bufs-a1c7p1.json`

360. [Status [BloodScissor] — nazwa] 핏빛 가위날
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissor].name
   kontekst: identyfikator statusu w tekstach: `[BloodScissor]`
   limit: do 40 znaków
   EN: Blood-tinged Scissorblades
   PL: Krwawe Ostrza Nożyc
361. [Status [BloodScissor] — opis] - 최댓값 : 10\n- 핏빛 가위날 1단계\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Blood-tinged Scissorblades\n- Used for special skills
   PL: - Maks. wartość: 10\n- Krwawe Ostrza Nożyc, stopień 1\n- Służy umiejętnościom specjalnym
362. [Status [BloodScissorTwo] — nazwa] 핏빛 가위날 II
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorTwo].name
   kontekst: identyfikator statusu w tekstach: `[BloodScissorTwo]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades II
   PL: Krwawe Ostrza Nożyc II
363. [Status [BloodScissorTwo] — opis] - 최댓값 : 20\n- 핏빛 가위날 2단계\n- 턴 시작시 수치 5당 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorTwo].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartość: 20\n- Krwawe Ostrza Nożyc, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1\n- Służy umiejętnościom specjalnym
364. [Status [BloodScissorThree] — nazwa] 핏빛 가위날 III
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorThree].name
   kontekst: identyfikator statusu w tekstach: `[BloodScissorThree]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades III
   PL: Krwawe Ostrza Nożyc III
365. [Status [BloodScissorThree] — opis] - 최댓값 : 30\n- 핏빛 가위날 3단계\n- 턴 시작시 수치 5당 공격 레벨 증가 2, 방어 레벨 감소 1 얻음\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorThree].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Blood-tinged Scissorblades\n- Turn Start: gain 2 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- Used for certain Skills
   PL: - Maks. wartość: 30\n- Krwawe Ostrza Nożyc, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 2 i Spadek Poziomu Obrony 1\n- Służy umiejętnościom specjalnym
366. [Status [BloodDinner] — nazwa] 혈찬
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodDinner].name
   kontekst: identyfikator statusu w tekstach: `[BloodDinner]`
   limit: do 40 znaków
   EN: Bloodfeast
   PL: Krwawa Uczta
367. [Status [BloodDinner] — opis] - 최댓값 : 999\n- 해당 장소에서 발생한 출혈 피해를 저장함\n- 전투 장소가 변경되면, 초기화됨\n- 이 수치는 모든 캐릭터가 공유함\n- 아군 중 같은 턴에 혈찬을 소모하는 상위 권속이 있으면, 해당 캐릭터가 혈찬을 소모할 때까지 혈찬을 소모할 수 없음
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodDinner].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 999\n- Stores all Bleed damage dealt in this zone\n- Resets when moving to a different zone\n- This value is shared by all characters\n- Among allies, if there is a higher Kindred who also consumes Bloodfeast in the same turn, this unit cannot consume Bloodfeast until that ally consumes it first.
   PL: - Maks. wartość: 999\n- Gromadzi obrażenia od Krwawienia zadane w tym miejscu\n- Zeruje się po zmianie miejsca walki\n- Wartość jest wspólna dla wszystkich postaci\n- Jeśli w tej samej turze Krwawą Ucztę zużywa sojuszniczy wyższy rangą krewniak, nie można jej zużyć, dopóki ta postać jej nie zużyje
368. [Status [BloodDinner_Accumulation] — nazwa] 누적 소모 혈찬
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].name
   kontekst: identyfikator statusu w tekstach: `[BloodDinner_Accumulation]`
   limit: do 40 znaków
   EN: Bloodfeast Consumed
   PL: Łącznie Zużyta Krwawa Uczta
369. [Status [BloodDinner_Accumulation] — opis] - 최댓값 : 999\n- 이번 전투 동안 누적 소모한 혈찬 : {0}
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodDinner_Accumulation].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Max Value: 999\n- Total Bloodfeast consumed in this Encounter: {0}
   PL: - Maks. wartość: 999\n- Krwawa Uczta zużyta łącznie w tej walce: {0}
370. [Status [FamineBlood_LowMorale] — nazwa] 굶주림
   źródło: Bufs-a1c7p1.json :: dataList[id=FamineBlood_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[FamineBlood_LowMorale]`
   limit: do 40 znaków
   EN: Hunger
   PL: Głód
371. [Status [FamineBlood_LowMorale] — opis] - 사기 저하\n턴 시작 시, 속박 1, 공격 위력 증가 2 얻음. 턴 종료 시, 정신력 5 피해
   źródło: Bufs-a1c7p1.json :: dataList[id=FamineBlood_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Bind and 3 Attack Power Up. Turn End: take 5 SP damage
   PL: - Niskie morale\nNa początku tury zyskuje Spętanie 1 i Wzrost Mocy Ataku 2. Na koniec tury 5 pkt obrażeń Poczytalności
372. [Status [FamineBlood_Panic] — nazwa] 굶주림
   źródło: Bufs-a1c7p1.json :: dataList[id=FamineBlood_Panic].name
   kontekst: identyfikator statusu w tekstach: `[FamineBlood_Panic]`
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Status [FamineBlood_Panic] — opis] - 패닉\n턴 시작 시, 속박 2, 공격 위력 증가 4 얻음.
   źródło: Bufs-a1c7p1.json :: dataList[id=FamineBlood_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 2 Bind and 4 Attack Power Up.
   PL: - Panika\nNa początku tury zyskuje Spętanie 2 i Wzrost Mocy Ataku 4.
374. [Status [DuelDeclaration_Camille] — nazwa] 결투 선포 - 까미유
   źródło: Bufs-a1c7p1.json :: dataList[id=DuelDeclaration_Camille].name
   kontekst: identyfikator statusu w tekstach: `[DuelDeclaration_Camille]`
   limit: do 40 znaków
   EN: Declared Duel - Camille
   PL: Wyzwanie na Pojedynek - Camille
375. [Status [DuelDeclaration_Camille] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1\n공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회)\n부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸.\n다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: Bufs-a1c7p1.json :: dataList[id=DuelDeclaration_Camille].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash between the unit that inflicted Declared Duel and the unit with the status, the declarer has +1 Clash Power. On Hit, the declarer gains 1 Haste next turn. (4 times per turn)\n- Expires when the unit inflicts Declared Duel on a different target. \n- Replaced when another unit inflicts Declared Duel on the same target.
   PL: Gdy nakładający toczy starcie z oznaczoną postacią, siła starcia +1\nPo trafieniu atakiem w następnej turze zyskuje Przyspieszenie 1. (maks. 4 razy na turę)\nZnika, gdy nakładający nałoży ten efekt na inny cel.\nZastępuje go Wyzwanie na Pojedynek innej postaci.
376. [Status [RecklessDuel] — nazwa] 무모한 결투
   źródło: Bufs-a1c7p1.json :: dataList[id=RecklessDuel].name
   kontekst: identyfikator statusu w tekstach: `[RecklessDuel]`
   limit: do 40 znaków
   EN: Foolhardy Duel
   PL: Zuchwały Pojedynek
377. [Status [RecklessDuel] — opis] 턴 종료시 전투 중 전체 체력의 잃어버린 체력 10%당 다음 턴에 합 위력 증가를 얻음. (최대 5)\n턴 종료시 전투 중 전체 체력의 잃어버린 체력 10%당 다음 턴에 속박을 얻음. (최대 5)
   źródło: Bufs-a1c7p1.json :: dataList[id=RecklessDuel].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: gain 1 Clash Power Up next turn for every 10% of the missing HP. (max 5)\nTurn End: gain 1 Bind next turn for every 10% of the missing HP. (max 5)
   PL: Koniec tury: za każde 10% utraconego HP na następną turę Wzrost Siły Starcia (maks. 5)\nNa koniec tury za każde 10% HP utraconego w walce zyskuje na następną turę Spętanie. (maks. 5)
378. [Status [ConcentratedAttack] — nazwa] 집중 공격
   źródło: Bufs-a1c7p1.json :: dataList[id=ConcentratedAttack].name
   kontekst: identyfikator statusu w tekstach: `[ConcentratedAttack]`
   limit: do 40 znaków
   EN: Focused Attack
   PL: Skupiony Atak
379. [Status [ConcentratedAttack] — opis] 특정 슬롯에 사용됨
   źródło: Bufs-a1c7p1.json :: dataList[id=ConcentratedAttack].desc
   limit: do 120 znaków
   EN: Used on certain Slots
   PL: Użyto na określonym slocie
380. [Status [TrulyWeak] — nazwa] 약자
   źródło: Bufs-a1c7p1.json :: dataList[id=TrulyWeak].name
   kontekst: identyfikator statusu w tekstach: `[TrulyWeak]`
   limit: do 40 znaków
   EN: The Weak
   PL: Słabeusz
381. [Status [TrulyWeak] — opis] - 가하는 피해량 -10%\n- 턴 종료시 수치 1 감소
   źródło: Bufs-a1c7p1.json :: dataList[id=TrulyWeak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal -10% damage\n- Turn End: Reduce Value by 1
   PL: - Zadawane obrażenia -10%\n- Na koniec tury wartość -1
382. [Status [RealPaperBear] — nazwa] 진짜 곰
   źródło: Bufs-a1c7p1.json :: dataList[id=RealPaperBear].name
   kontekst: identyfikator statusu w tekstach: `[RealPaperBear]`
   limit: do 40 znaków
   EN: An Actual Bear
   PL: Prawdziwy Niedźwiedź
383. [Status [RealPaperBear] — opis] - 사람까지 잡아먹는 무시무시한 곰
   źródło: Bufs-a1c7p1.json :: dataList[id=RealPaperBear].desc
   limit: do 120 znaków
   EN: - It eats people. How fearsome!
   PL: - Straszliwy niedźwiedź, który pożera nawet ludzi
384. [Status [BloodScissorScars] — nazwa] 깊게 베인 상처
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorScars].name
   kontekst: identyfikator statusu w tekstach: `[BloodScissorScars]`
   limit: do 40 znaków
   EN: Deep Laceration
   PL: Głęboka Rana Cięta
385. [Status [BloodScissorScars] — opis] 합 패배 시, 출혈 횟수가 3 증가하고, 자신의 출혈이 발동됨. 이후  출혈 횟수 1 감소.\n- 턴 종료 시 제거
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodScissorScars].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Clash Lose: gain +3 Bleed Count and trigger Bleed on self. Then, lose 1 Bleed Count.\n- Expires at Turn End
   PL: Po przegranym starciu licznik Krwawienia +3 i wywołuje efekt Krwawienie na sobie. Następnie licznik Krwawienia -1.\n- Znika na koniec tury
386. [Status [LineCutting] — nazwa] 재봉 대상
   źródło: Bufs-a1c7p1.json :: dataList[id=LineCutting].name
   kontekst: identyfikator statusu w tekstach: `[LineCutting]`
   limit: do 40 znaków
   EN: Sewing Target
   PL: Cel Szycia
387. [Status [LineCutting] — opis] - ???의 우선 공격 대상이 됨.\n- 턴 종료 시 제거
   źródło: Bufs-a1c7p1.json :: dataList[id=LineCutting].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Prioritized by ???.\n- Expires at Turn End
   PL: - Staje się priorytetowym celem ataków ???.\n- Znika na koniec tury
388. [Status [StarvingBarberOne] — nazwa] 노쇠
   źródło: Bufs-a1c7p1.json :: dataList[id=StarvingBarberOne].name
   kontekst: identyfikator statusu w tekstach: `[StarvingBarberOne]`
   limit: do 40 znaków
   EN: Withered
   PL: Zgrzybiałość
389. [Status [StarvingBarberOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: Bufs-a1c7p1.json :: dataList[id=StarvingBarberOne].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 15 Base Offense Level\n- Lose 15 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -15\n- Bazowy poziom obrony -15
390. [Status [StarvingBarberTwo] — nazwa] 노쇠
   źródło: Bufs-a1c7p1.json :: dataList[id=StarvingBarberTwo].name
   kontekst: identyfikator statusu w tekstach: `[StarvingBarberTwo]`
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Status [StarvingBarberTwo] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: Bufs-a1c7p1.json :: dataList[id=StarvingBarberTwo].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 25 Base Offense Level\n- Lose 25 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -25\n- Bazowy poziom obrony -25
392. [Status [BloodShooting] — nazwa] 블러드슈팅!!
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodShooting].name
   kontekst: identyfikator statusu w tekstach: `[BloodShooting]`
   limit: do 40 znaków
   EN: Blood-shooting!!
   PL: Blood-shooting!!
393. [Status [BloodShooting] — opis] 사망 시\n- 혈찬 30 증가\n- 가장 수량이 적은 E.G.O 자원 2 증가\n- 다음 턴에 자신과 같은 팀의 캐릭터의 모든 물리 내성이 0.1 증가. 이 효과는 중첩됨. (최대 5)
   źródło: Bufs-a1c7p1.json :: dataList[id=BloodShooting].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Death:\n- Bloodfeast +30\n- gain 2 E.G.O resource for the least-owned E.G.O resource\n- Next turn: all allies gain 0.1 to all Phys. Resistances. This effect can stack. (max 5)
   PL: Po śmierci:\n- Krwawa Uczta +30\n- Najsłabiej zgromadzony zasób E.G.O +2\n- W następnej turze wszystkie odporności fizyczne postaci z drużyny tej jednostki rosną o 0,1. Efekt się kumuluje. (maks. 5)
394. [Status [RighteousFeeling] — nazwa] 정의로운 기분이라네!!
   źródło: Bufs-a1c7p1.json :: dataList[id=RighteousFeeling].name
   kontekst: identyfikator statusu w tekstach: `[RighteousFeeling]`
   limit: do 40 znaków
   EN: HOW RIGHTEOUS!!
   PL: Ależ to prawe uczucie!!
395. [Status [RighteousFeeling] — opis] - 매 턴 종료 시, 다음 턴에 신속 1, 공격 레벨 증가 3, 방어 레벨 감소 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: Bufs-a1c7p1.json :: dataList[id=RighteousFeeling].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At every Turn End: gain 1 Haste, 3 Offense Level Up, and 3 Defense Level Down next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Na koniec każdej tury zyskuje na następną turę Przyspieszenie 1, Wzrost Poziomu Ataku 3 i Spadek Poziomu Obrony 3\n- Co 3 minione tury dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga, na następną turę: Wzrost Siły Starcia 1 (1 raz na turę)
396. [Status [DuelDeclarationMeursault] — nazwa] 결투 선포 - 뫼르소
   źródło: Bufs-a1c7p1.json :: dataList[id=DuelDeclarationMeursault].name
   kontekst: identyfikator statusu w tekstach: `[DuelDeclarationMeursault]`
   limit: do 40 znaków
   EN: Declared Duel - Meursault
   PL: Wyzwanie na Pojedynek - Meursault
397. [Status [DuelDeclarationMeursault] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1\n공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회)\n부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸.\n다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: Bufs-a1c7p1.json :: dataList[id=DuelDeclarationMeursault].desc
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Status [ConcentratedAttackMeursault] — nazwa] 집중 공격 - 뫼르소
   źródło: Bufs-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].name
   kontekst: identyfikator statusu w tekstach: `[ConcentratedAttackMeursault]`
   limit: do 40 znaków
   EN: Focused Attack - Meursault
   PL: Skupiony Atak - Meursault
399. [Status [ConcentratedAttackMeursault] — opis] <집중 전투 전용>\n집중 공격을 부여한 캐릭터가 대상 슬롯의 집중 공격 수치에 따라 다음 효과를 얻음\n1스택: 합 위력 +1\n2스택: 기본 위력 + 1\n3스택: 기본 위력 + 1, 코인 위력 + 1\n- 부여한 캐릭터가 한 턴 동안 집중 공격이 부여된 슬롯에 공격을 성공하지 못하면, 소멸.
   źródło: Bufs-a1c7p1.json :: dataList[id=ConcentratedAttackMeursault].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Focused Encounters Only>\nThe unit that inflicted this Focused Attack gains the following effects based on the target Slot's Focused Attack Stack.\n  · 1x Stack: Gain Clash Power +1\n  · 2x Stack: Gain Base Power +1\n  · 3x Stack: Gain Base Power +1 and Coin Power +1\n- Expires if, for a turn, the unit that inflicted it fails to hit the Slot inflicted with their Focused Attack.
   PL: <Tylko skupiona walka>\nPostać, która nałożyła Skupiony atak, zyskuje poniższe efekty zależnie od wartości Skupionego ataku na docelowym slocie\nWartość 1: siła starcia +1\nWartość 2: moc bazowa +1\nWartość 3: moc bazowa +1, moc monety +1\n- Jeśli nakładający przez całą turę nie trafi slotu ze Skupionym atakiem, efekt znika.
400. [Status [Duello_LowMorale] — nazwa] 1:1 전력
   źródło: Bufs-a1c7p1.json :: dataList[id=Duello_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Duello_LowMorale]`
   limit: do 40 znaków
   EN: Duel Specialist
   PL: Cała Moc 1:1
401. [Status [Duello_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 2 얻음. 합 패배 시 방어 레벨 감소 1얻음 (턴 당 최대 3). 속도 최솟값 -1
   źródło: Bufs-a1c7p1.json :: dataList[id=Duello_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Offense Level Up. On Clash Lose, gain 1 Defense Level Down(max 3 per turn). Min. Speed -1
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2. Po przegranym starciu zyskuje Spadek Poziomu Obrony 1 (maks. 3 na turę). Min. szybkość -1
402. [Status [Duello_Panic] — nazwa] 1:1 전력
   źródło: Bufs-a1c7p1.json :: dataList[id=Duello_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Duello_Panic]`
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Status [Duello_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 증가 4 얻음. 합 패배 시 방어 레벨 감소 2얻음 (턴 당 최대 6). 속도 최솟값 -1
   źródło: Bufs-a1c7p1.json :: dataList[id=Duello_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 4 Offense Level Up. On Clash Lose, gain 2 Defense Level Down(max 6 per turn). Min. Speed -1
   PL: - Panika\n- Na początku tury zyskuje Wzrost Poziomu Ataku 4. Po przegranym starciu zyskuje Spadek Poziomu Obrony 2 (maks. 6 na turę). Min. szybkość -1
404. [Status [RighteousFeelingSancho] — nazwa] 피눈물을 머금고, 내가 책임지겠다.
   źródło: Bufs-a1c7p1.json :: dataList[id=RighteousFeelingSancho].name
   kontekst: identyfikator statusu w tekstach: `[RighteousFeelingSancho]`
   limit: do 70 znaków
   EN: I will take responsibility, through my bloody tears.
   PL: Przełykając krwawe łzy, biorę to na siebie.
405. [Status [RighteousFeelingSancho] — opis] - 경혈을 얻을 때마다, 경혈을 1 추가로 얻음. (턴 당 최대 5회)\n- 매 턴 종료 시, 다음 턴에 신속 2, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: Bufs-a1c7p1.json :: dataList[id=RighteousFeelingSancho].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 additional Hardblood every time this unit gains Hardblood. (5 times per turn)\n- At every Turn End: gain 2 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Przy każdym zyskaniu Twardej Krwi zyskuje dodatkowo 1 Twardej Krwi. (maks. 5 razy na turę)\n- Na koniec każdej tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Ataku 3\n- Za każde 3 minione tury zyskuje dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga w następnej turze zyskuje Wzrost Siły Starcia 1 (1 raz na turę)
406. [Status [UnfinishedDreamSancho] — nazwa] 물보다 진한 피에서 벗어나지 못하여,
   źródło: Bufs-a1c7p1.json :: dataList[id=UnfinishedDreamSancho].name
   kontekst: identyfikator statusu w tekstach: `[UnfinishedDreamSancho]`
   limit: do 90 znaków
   EN: In which is recounted the thralldom to blood thicker than water.
   PL: Nie mogąc się wyrwać z krwi gęstszej niż woda,
407. [Status [UnfinishedDreamSancho] — opis] - 경혈을 얻을 때마다, 경혈을 2 추가로 얻음. (턴 당 최대 5회)\n- 매 턴 종료 시, 다음 턴에 신속 2, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: Bufs-a1c7p1.json :: dataList[id=UnfinishedDreamSancho].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 2 additional Hardblood every time this unit gains Hardblood. (5 times per turn)\n- At every Turn End: gain 2 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 2 Clash Power Up next turn (once per turn)
   PL: - Przy każdym zyskaniu Twardej Krwi zyskuje dodatkowo 2 Twardej Krwi. (maks. 5 razy na turę)\n- Na koniec każdej tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Ataku 3\n- Za każde 3 minione tury zyskuje dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga w następnej turze zyskuje Wzrost Siły Starcia 1 (1 raz na turę)
408. [Status [FragmentOfHopeSancho] — nazwa] 고통 받은 가족들을 위해 피의 만찬을 열고,
   źródło: Bufs-a1c7p1.json :: dataList[id=FragmentOfHopeSancho].name
   kontekst: identyfikator statusu w tekstach: `[FragmentOfHopeSancho]`
   limit: do 90 znaków
   EN: Which treats the banquet of blood for the Family's suffering.
   PL: Wyprawiając krwawą ucztę dla udręczonej rodziny,
409. [Status [FragmentOfHopeSancho] — opis] 수치만큼 합 위력 증가\n가하는 피해량 +10%
   źródło: Bufs-a1c7p1.json :: dataList[id=FragmentOfHopeSancho].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power Up equal to Stack\nDeal +10% damage
   PL: Siła starcia rośnie o wartość efektu\nZadawane obrażenia +10%
410. [Status [FragmentOfHopeTwoSancho] — nazwa] 자식을 등진 어버이를 처단하여 모든 죄악감을 짊어진 어느 혈귀에 대하여
   źródło: Bufs-a1c7p1.json :: dataList[id=FragmentOfHopeTwoSancho].name
   kontekst: identyfikator statusu w tekstach: `[FragmentOfHopeTwoSancho]`
   limit: do 130 znaków
   EN: Of how a lone Bloodfiend came to bear the guilt of slaying the Father who forsook his Children.
   PL: O pewnym Krwiopijcy, który zgładził Ojca odwróconego od dzieci i wziął na siebie wszystkie winy
411. [Status [FragmentOfHopeTwoSancho] — opis] - 수치당 합 위력 +4\n- 전투 시작 시 자신과 아군에게 보호막 부여\n- 가하는 피해량 +20%\n- 적중시마다 고정 피해 1 입힘
   źródło: Bufs-a1c7p1.json :: dataList[id=FragmentOfHopeTwoSancho].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power +4 for every value\n- Apply Shield to self and all allies at Combat Start\n- Deal +20% damage\n- On Hit, deal 1 fixed damage as well
   PL: - Za każdy punkt wartości siła starcia +4\n- Na początku walki nakłada Tarczę na siebie i sojuszników\n- Zadawane obrażenia +20%\n- Przy każdym trafieniu zadaje 1 pkt stałych obrażeń

## Statusy i efekty bojowe — Bufs-a1c7p2
- plik gry: `Bufs-a1c7p2.json`

412. [Status [BloodyHand] — nazwa] 피로 물든 손
   źródło: Bufs-a1c7p2.json :: dataList[id=BloodyHand].name
   kontekst: identyfikator statusu w tekstach: `[BloodyHand]`
   limit: do 40 znaków
   EN: Bloodied Hand
   PL: Ręka Zbroczona Krwią
413. [Status [BloodyHand] — opis] - 최댓값: 10\n- 기본값 : 0\n- 수치가 10이면, 자신의 스킬 적중시 파열 1 추가로 부여
   źródło: Bufs-a1c7p2.json :: dataList[id=BloodyHand].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Base Value: 0\n- At 10 Stack: inflict +1 additional Rupture On Hit with this unit's Skill
   PL: - Maks. wartość: 10\n- Wartość bazowa: 0\n- Przy wartości 10 trafienie umiejętnością nakłada dodatkowo Rozerwanie 1
414. [Status [BloomingThorns] — nazwa] 피어나는 가시
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns].name
   kontekst: identyfikator statusu w tekstach: `[BloomingThorns]`
   limit: do 40 znaków
   EN: Blooming Thorn
   PL: Kwitnący Cierń
415. [Status [BloomingThorns] — opis] - 최댓값 : 10\n- 스킬로 피해를 받을 때, 공격자에게 스택의 절반만큼 출혈을 부여하고 1 감소 (올림하여 처리)
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- When taking damage from Skills, inflict Bleed equal to half of this effect's Stack against the Attacker (rounded up)
   PL: - Maks. wartość: 10\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe połowie wartości i maleje o 1 (zaokrąglenie w górę)
416. [Status [BloomingThorns] — podsumowanie] 공격자에게 스택 절반만큼 출혈 부여
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns].summary
   limit: do 120 znaków
   EN: Inflict Bleed equal to Stack against the Attacker
   PL: Nakłada na atakującego Krwawienie równe połowie wartości
417. [Status [BloomingThorns_2nd] — nazwa] 피를 엮은 가시
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_2nd].name
   kontekst: identyfikator statusu w tekstach: `[BloomingThorns_2nd]`
   limit: do 40 znaków
   EN: Bloodwoven Thorn
   PL: Cierń z Uplecionej Krwi
418. [Status [BloomingThorns_2nd] — opis] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 3당 공격 레벨 증가 1 얻음 (최대 3)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +1\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 1을 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +1
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_2nd].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 3 Stack (max 3)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +1 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 1 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +1
   PL: - Efekty dające Kwitnący Cierń dają zamiast niego ten efekt\n- Maks. wartość: 10\n- Na początku tury za każde 3 punkty wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 3)\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe wartości i maleje o 1 (zaokrąglenie w górę)\n- Nakładane przy trafieniu efektami umiejętności Krwawienie i licznik Krwawienia +1\n- Gdy efektem monety nakłada na sojusznika (prócz siebie) Wzrost Poziomu Ataku lub Obrony, nakłada dodatkowo na następną turę Wzrost Siły Starcia 1\n- Moc monety umiejętności zużywających Krwawą Ucztę +1
419. [Status [BloomingThorns_2nd] — podsumowanie] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +1\n아군일 경우 합 위력 증가 1 부여\n혈찬 소모 스킬일 경우 코인 위력 +1
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_2nd].summary
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +1 more Bleed Potency & Count\nApply 1 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +1
   PL: Nakłada na atakującego Krwawienie równe wartości\nNakładane Krwawienie i licznik +1\nSojusznikom Wzrost Siły Starcia 1\nUmiejętności zużywające Krwawą Ucztę: moc monety +1
420. [Status [BloomingThorns_3rd] — nazwa] 피로 빚은 가시
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_3rd].name
   kontekst: identyfikator statusu w tekstach: `[BloomingThorns_3rd]`
   limit: do 40 znaków
   EN: Bloodmolded Thorn
   PL: Cierń Ulepiony z Krwi
421. [Status [BloomingThorns_3rd] — opis] - 피어나는 가시를 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 10\n- 턴 시작 시, 수치 2당 공격 레벨 증가 1 얻음 (최대 5)\n- 스킬로 피해를 받을 때, 공격자에게 스택만큼 출혈을 부여하고 1 감소 (올림하여 처리)\n- 스킬 효과로 적중 시 출혈, 출혈 횟수의 부여량 +2\n- 아군(자신 제외)에게 스킬 코인 효과로 공격 레벨 증가 또는 방어 레벨 증가를 부여할 때, 다음 턴에 합 위력 증가 2를 추가로 부여\n- 혈찬을 소모하는 스킬의 코인 위력 +2, 피해량 +50%\n- '퍼레이드는 영원히 반복될거야' 스킬 사용 시, 체력을 회복하는 대신 그 수치만큼 정신력을 회복
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_3rd].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Blooming Thorn gain this effect instead\n- Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 2 Stack (max 3)\n- When taking damage from Skills, inflict Bleed equal to this effect's Stack against the Attacker, then lose 1 Stack (rounded up)\n- On Hit, inflict +2 more Bleed and Bleed Count with this unit's Skill effects\n- When applying Offense Level Up or Defense Level Up to another ally with Skill Coin effects, apply 2 Clash Power Up next turn as well\n- All Skills that consume Bloodfeast gain Coin Power +1\n- When using 'The Parade Repeats for Eternity' Skill, instead of healing HP, heal the same value as SP
   PL: - Efekty dające Kwitnący Cierń dają zamiast niego ten efekt\n- Maks. wartość: 10\n- Na początku tury za każde 2 punkty wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 5)\n- Po otrzymaniu obrażeń od umiejętności nakłada na atakującego Krwawienie równe wartości i maleje o 1 (zaokrąglenie w górę)\n- Nakładane przy trafieniu efektami umiejętności Krwawienie i licznik Krwawienia +2\n- Gdy efektem monety nakłada na sojusznika (prócz siebie) Wzrost Poziomu Ataku lub Obrony, nakłada dodatkowo na następną turę Wzrost Siły Starcia 2\n- Umiejętności zużywające Krwawą Ucztę: moc monety +2, obrażenia +50%\n- Przy użyciu umiejętności ‘Parada będzie trwać w nieskończoność’ zamiast HP odzyskuje tyle samo Poczytalności
422. [Status [BloomingThorns_3rd] — podsumowanie] 공격자에게 스택만큼 출혈 부여\n출혈, 출혈 횟수 부여량 +2\n아군일 경우 합 위력 증가 2 부여\n혈찬 소모 스킬일 경우 코인 위력 +2, 피해량 +50%
   źródło: Bufs-a1c7p2.json :: dataList[id=BloomingThorns_3rd].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Inflict Bleed on the Attacker equal to Stack\nInflict +2 more Bleed Potency & Count\nApply 2 Clash Power Up to allies\nIf the Skill consumes Bloodfeast, Coin Power +2 and deal +50% damage
   PL: Nakłada na atakującego Krwawienie równe wartości\nNakładane Krwawienie i licznik +2\nSojusznikom Wzrost Siły Starcia 2\nUmiejętności zużywające Krwawą Ucztę: moc monety +2, obrażenia +50%
423. [Status [FestivalFever] — nazwa] 축제의 열기
   źródło: Bufs-a1c7p2.json :: dataList[id=FestivalFever].name
   kontekst: identyfikator statusu w tekstach: `[FestivalFever]`
   limit: do 40 znaków
   EN: Festive Fever
   PL: Festynowy Żar
424. [Status [FestivalFever] — opis] - 최댓값 : 10\n- 턴 시작 시, 수치 3당 공격 레벨 증가 1 얻음 (최대 3)\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p2.json :: dataList[id=FestivalFever].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Turn Start: gain 1 Offense Level Up per 3 Stack (max 3)\n- Used for special skills
   PL: - Maks. wartość: 10\n- Początek tury: co 3 punkty Wzrost Poziomu Ataku 1 (maks. 3)\n- Dla umiejętności specjalnych
425. [Status [IncompleteParade] — nazwa] 불완전한 퍼레이드
   źródło: Bufs-a1c7p2.json :: dataList[id=IncompleteParade].name
   kontekst: identyfikator statusu w tekstach: `[IncompleteParade]`
   limit: do 40 znaków
   EN: Imperfect Parade
   PL: Niepełna Parada
426. [Status [IncompleteParade] — opis] - 최댓값 : 50\n- 피주머니 사망 시, 2 얻음\n- 혈귀 사망 시, 3 얻음\n- 턴 시작 시, 누적 소모한 수치 5당 취약 1 얻음\n- 누적 소모량 : {0}
   źródło: Bufs-a1c7p2.json :: dataList[id=IncompleteParade].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Max Value: 50\n- Gain 2 when a Bloodbag dies\n- Gain 3 when a Bloodfiend dies\n- Turn Start: gain 1 Fragile every time this unit consumes 5 cumulative Stack\n- Total Stack consumed: {0}
   PL: - Maks. wartość: 50\n- Gdy ginie Bukłak Krwi, rośnie o 2\n- Gdy ginie Krwiopijca, rośnie o 3\n- Na początku tury za każde 5 łącznie zużytych punktów wartości zyskuje Podatność 1\n- Łącznie zużyto: {0}
427. [Status [FamineBloodDolci_LowMorale] — nazwa] 허무의 굴레
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[FamineBloodDolci_LowMorale]`
   limit: do 40 znaków
   EN: Bridle of Nihility
   PL: Jarzmo Nicości
428. [Status [FamineBloodDolci_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 위력 증가 1, 방어 레벨 감소 3을 얻음\n- 턴 종료 시, 정신력 5 피해
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Attack Power Up and 3 Defense Level Down\n- Turn End: take 5 SP damage
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3\n- Na koniec tury 5 pkt obrażeń Poczytalności
429. [Status [FamineBloodDolci_LowMorale] — podsumowanie] 공격 위력 증가 1, 방어 레벨 감소 3 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_LowMorale].summary
   limit: do 120 znaków
   EN: Gain 1 Attack Power Up & 3 Defense Level Down
   PL: Zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 3
430. [Status [FamineBloodDolci_Panic] — nazwa] 허무의 굴레
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].name
   kontekst: identyfikator statusu w tekstach: `[FamineBloodDolci_Panic]`
   (powtórzenie elementu 427 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Status [FamineBloodDolci_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 위력 증가 2, 방어 레벨 감소 6을 얻음\n- 턴 종료 시, 정신력 10 회복
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: gain 2 Attack Power Up and 6 Defense Level Down\n- Turn End: heal 10 SP
   PL: - Panika\n- Początek tury: Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6\n- Koniec tury: +10 Poczytalności
432. [Status [FamineBloodDolci_Panic] — podsumowanie] 공격 위력 증가 2, 방어 레벨 감소 6 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodDolci_Panic].summary
   limit: do 120 znaków
   EN: Gain 2 Attack Power Up & 6 Defense Level Down
   PL: Zyskuje Wzrost Mocy Ataku 2 i Spadek Poziomu Obrony 6
433. [Status [StarvingDolcineaOne] — nazwa] 노쇠
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingDolcineaOne].name
   kontekst: identyfikator statusu w tekstach: `[StarvingDolcineaOne]`
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Status [StarvingDolcineaOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingDolcineaOne].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 35 Base Offense Level\n- Lose 35 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
435. [Status [StarvingDolcineaServant] — nazwa] 노쇠
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingDolcineaServant].name
   kontekst: identyfikator statusu w tekstach: `[StarvingDolcineaServant]`
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Status [StarvingDolcineaServant] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingDolcineaServant].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Status [ThornyFall_LowMorale] — nazwa] 가시
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[ThornyFall_LowMorale]`
   limit: do 40 znaków
   EN: Thorns
   PL: Ciernie
438. [Status [ThornyFall_LowMorale] — opis] 합 승리 시, 피해량 증가 1 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].desc
   limit: do 120 znaków
   EN: Clash Win: gain 1 Damage Up
   PL: Po wygranym starciu zyskuje Wzrost Obrażeń 1
439. [Status [ThornyFall_LowMorale] — podsumowanie] 합 승리 시, 피해량 증가 1 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_LowMorale].summary
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Status [ThornyFall_Panic] — nazwa] 가시
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_Panic].name
   kontekst: identyfikator statusu w tekstach: `[ThornyFall_Panic]`
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Status [ThornyFall_Panic] — opis] 합 승리 시, 피해량 증가 1 얻음\n턴 종료 시, 다음 턴에 합 위력 증가 2 얻음.
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Win: gain 1 Damage Up\nTurn End: gain 2 Clash Power Up next turn
   PL: Po wygranym starciu zyskuje Wzrost Obrażeń 1\nNa koniec tury zyskuje na następną turę Wzrost Siły Starcia 2.
442. [Status [ThornyFall_Panic] — podsumowanie] 합 승리 시, 피해량 증가 1 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=ThornyFall_Panic].summary
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Status [HonorableDuel_Don] — nazwa] 명예로운 결투
   źródło: Bufs-a1c7p2.json :: dataList[id=HonorableDuel_Don].name
   kontekst: identyfikator statusu w tekstach: `[HonorableDuel_Don]`
   limit: do 40 znaków
   EN: Honorable Duel
   PL: Honorowy Pojedynek
444. [Status [HonorableDuel_Don] — opis] 기억 속 모험담\n능력치가 대폭 증가함
   źródło: Bufs-a1c7p2.json :: dataList[id=HonorableDuel_Don].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Reminisced Tale of Adventures\nBecome immensely powerful
   PL: Przygoda z pamięci\nStatystyki znacznie rosną
445. [Status [HonorableDuel_Knight] — nazwa] 명예로운 결투
   źródło: Bufs-a1c7p2.json :: dataList[id=HonorableDuel_Knight].name
   kontekst: identyfikator statusu w tekstach: `[HonorableDuel_Knight]`
   (powtórzenie elementu 443 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Status [HonorableDuel_Knight] — opis] 기억 속 모험담
   źródło: Bufs-a1c7p2.json :: dataList[id=HonorableDuel_Knight].desc
   limit: do 120 znaków
   EN: Reminisced Tales of Adventure
   PL: Przygoda z pamięci
447. [Status [StarvingPriestOne] — nazwa] 노쇠
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingPriestOne].name
   kontekst: identyfikator statusu w tekstach: `[StarvingPriestOne]`
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Status [StarvingPriestOne] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: Bufs-a1c7p2.json :: dataList[id=StarvingPriestOne].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [Status [FamineBloodPriestServant_LowMorale] — nazwa] 굶주림
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodPriestServant_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[FamineBloodPriestServant_LowMorale]`
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Status [FamineBloodPriestServant_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 합 위력 증가 1, 방어 레벨 감소 3을 얻음\n- 턴 종료 시, 정신력 5 피해
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodPriestServant_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Clash Power Up and 3 Defense Level Down\n- Turn End: take 5 SP damage
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Siły Starcia 1 i Spadek Poziomu Obrony 3\n- Na koniec tury 5 pkt obrażeń Poczytalności
451. [Status [FamineBloodPriestServant_Panic] — nazwa] 굶주림
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodPriestServant_Panic].name
   kontekst: identyfikator statusu w tekstach: `[FamineBloodPriestServant_Panic]`
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Status [FamineBloodPriestServant_Panic] — opis] - 패닉\n- 턴 시작 시, 합 위력 증가 2, 방어 레벨 감소 6을 얻음\n- 턴 종료 시, 정신력 10 회복
   źródło: Bufs-a1c7p2.json :: dataList[id=FamineBloodPriestServant_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: gain 2 Clash Power Up and 6 Defense Level Down\n- Turn End: heal 10 SP
   PL: - Panika\n- Początek tury: Wzrost Siły Starcia 2 i Spadek Poziomu Obrony 6\n- Koniec tury: +10 Poczytalności
453. [Status [UnstoppableFunny] — nazwa] 멈출 수 없는 환희
   źródło: Bufs-a1c7p2.json :: dataList[id=UnstoppableFunny].name
   kontekst: identyfikator statusu w tekstach: `[UnstoppableFunny]`
   limit: do 40 znaków
   EN: Unstoppable Bliss
   PL: Nieposkromiona Radość
454. [Status [UnstoppableFunny] — opis] 사망 시\n- 가장 수량이 적은 E.G.O 자원 3종 각각 1씩 증가\n- 적 하나의 출혈 횟수 3 증가 (자신을 처치한 대상을 우선으로 함)\n- 축제의 열기가 5 이상인 모든 아군이 다음 턴에 신속 1 얻음\n- 축제의 열기가 없는 모든 아군이 다음 턴에 합 위력 증가 1 얻음
   źródło: Bufs-a1c7p2.json :: dataList[id=UnstoppableFunny].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Death:\n- Gain 1 E.G.O resource for 3 least-owned E.G.O resources\n- Inflict +3 Bleed Count against an enemy (prioritizes the unit that killed this unit)\n- All allies at 5+ Festive Fever gain 1 Haste next turn\n- All allies without Festive Fever gain 1 Clash Power Up
   PL: Po śmierci:\n- 3 najsłabiej zgromadzone zasoby E.G.O: każdy +1\n- Licznik Krwawienia 1 wroga +3 (najpierw tego, kto zadał śmierć)\n- Wszyscy sojusznicy z Festynowym Żarem co najmniej 5 zyskują w następnej turze Przyspieszenie 1\n- Wszyscy sojusznicy bez Festynowego Żaru zyskują w następnej turze Wzrost Siły Starcia 1
455. [Status [UnstoppableFunny] — podsumowanie] E.G.O 자원 3종 하나씩 획득\n출혈 횟수 3 증가
   źródło: Bufs-a1c7p2.json :: dataList[id=UnstoppableFunny].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 1 of each 3 E.G.O resources\nInflict +3 Bleed Count
   PL: Zyskuje po jednym z 3 zasobów E.G.O\nLicznik Krwawienia +3

## Statusy i efekty bojowe — Bufs-a1c7p3
- plik gry: `Bufs-a1c7p3.json`

456. [Status [BloodyHand_2nd] — nazwa] 피로 물든 손 II
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodyHand_2nd].name
   kontekst: identyfikator statusu w tekstach: `[BloodyHand_2nd]`
   limit: do 40 znaków
   EN: Bloodied Hand II
   PL: Ręka Zbroczona Krwią II
457. [Status [BloodyHand_2nd] — opis] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 20\n- 기본값 : 10\n- 수치 6당 공격 레벨 1 증가
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodyHand_2nd].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 20\n- Base Value: 10\n- Gain 1 Offense Level for every 6 Stack
   PL: - Efekty dające Rękę Zbroczoną Krwią dają zamiast niej ten efekt\n- Maks. wartość: 20\n- Wartość bazowa: 10\n- Za każde 6 punktów wartości poziom ataku +1
458. [Status [BloodyHand_3rd] — nazwa] 피로 물든 손 III
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodyHand_3rd].name
   kontekst: identyfikator statusu w tekstach: `[BloodyHand_3rd]`
   limit: do 40 znaków
   EN: Bloodied Hand III
   PL: Ręka Zbroczona Krwią III
459. [Status [BloodyHand_3rd] — opis] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 30\n- 기본값 : 20\n- 공격 위력 1 증가\n- 수치가 30이면, 자신의 스킬 적중시 파열 2, 파열 횟수 1 추가로 부여\n- 수치가 30이면, 자신의 스킬 적중시 자신과 공격 대상에게 서로 출혈 3 부여
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodyHand_3rd].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 30\n- Base Value: 20\n- Gain 1 Attack Power\n- At 30 Stack: On Hit with this unit's Skill, inflict additional 2 Rupture and +1 Rupture Count\n- At 30 Stack: On Hit with this unit's Skill, inflict 3 Bleed both on self and against the target
   PL: - Efekty dające Rękę Zbroczoną Krwią dają zamiast niej ten efekt\n- Maks. wartość: 30\n- Wartość bazowa: 20\n- Moc ataku +1\n- Przy wartości 30 trafienie umiejętnością nakłada dodatkowo Rozerwanie 2 (licznik +1)\n- Przy wartości 30 trafienie umiejętnością nakłada Krwawienie 3 na siebie i na cel ataku
460. [Status [WornHeart] — nazwa] 닳아버린 마음
   źródło: Bufs-a1c7p3.json :: dataList[id=WornHeart].name
   kontekst: identyfikator statusu w tekstach: `[WornHeart]`
   limit: do 40 znaków
   EN: Ailing Heart
   PL: Zużyte Serce
461. [Status [WornHeart] — opis] - 최대 10 스택\n- 처음부터 3을 가지고 전투 시작.\n- 턴 시작시, 수치 1당 방어 레벨 감소 1 얻음\n- 턴 시작시, 수치 2당 공격 레벨 증가 1 얻음\n- 턴 시작시, 수치가 10이면 취약 3 얻고 정신력 5 감소\n- 수치가 10이면, 자신의 공격 적중시 피해량의 40%만큼 부위와 본체 체력 회복하고 피로 물든 손을 2 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=WornHeart].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Enters Encounter with 3 Stack\n- Turn Start: gain 1 Defense Level Down for every Stack\n- Turn Start: gain 1 Offense Level Up for every 2 Stack\n- Turn Start: at 10 Stack, gain 3 Fragile and lose 5 SP\n- At 10 Stack: On Hit, heal 40% of the damage dealt to this unit's Part and Core, and gain 2 Bloodied Hand
   PL: - Maks. wartość: 10\n- Zaczyna walkę z wartością 3.\n- Na początku tury za każdy punkt wartości zyskuje Spadek Poziomu Obrony 1\n- Na początku tury za każde 2 punkty wartości zyskuje Wzrost Poziomu Ataku 1\n- Jeśli na początku tury wartość wynosi 10, zyskuje Podatność 3 i Poczytalność spada o 5\n- Przy 10 po trafieniu leczy HP części i Korpusu o 40% obrażeń, zyskuje Rękę Zbroczoną Krwią 2
462. [Status [StarvingPriestTwo] — nazwa] 노쇠
   źródło: Bufs-a1c7p3.json :: dataList[id=StarvingPriestTwo].name
   kontekst: identyfikator statusu w tekstach: `[StarvingPriestTwo]`
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Status [StarvingPriestTwo] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=StarvingPriestTwo].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Status [Guilt_LowMorale] — nazwa] 죄책감
   źródło: Bufs-a1c7p3.json :: dataList[id=Guilt_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Guilt_LowMorale]`
   limit: do 40 znaków
   EN: Guilt
   PL: Poczucie Winy
465. [Status [Guilt_LowMorale] — opis] 턴 종료 시 다음 턴에 취약, 정신력 회복 효율 감소 1 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=Guilt_LowMorale].desc
   limit: do 120 znaków
   EN: Turn End: gain 1 Fragility and SP Heal Efficiency Down
   PL: Na koniec tury zyskuje na następną turę Podatność i Mniejsze Odzyskiwanie Poczytalności 1
466. [Status [Guilt_Panic] — nazwa] 죄책감
   źródło: Bufs-a1c7p3.json :: dataList[id=Guilt_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Guilt_Panic]`
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Status [Guilt_Panic] — opis] 턴 종료 시 다음 턴에 취약, 정신력 회복 효율 감소 2 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=Guilt_Panic].desc
   limit: do 120 znaków
   EN: Turn End: gain 2 Fragility and 1 SP Heal Efficiency Down
   PL: Na koniec tury zyskuje na następną turę Podatność i Mniejsze Odzyskiwanie Poczytalności 2
468. [Status [MentalIncreaseDown] — nazwa] 정신력 회복 효율 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=MentalIncreaseDown].name
   kontekst: identyfikator statusu w tekstach: `[MentalIncreaseDown]`
   limit: do 40 znaków
   EN: SP Heal Efficiency Down
   PL: Mniejsze Odzyskiwanie Poczytalności
469. [Status [MentalIncreaseDown] — opis] 정신력 회복 효율이 스택만큼 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=MentalIncreaseDown].desc
   limit: do 120 znaków
   EN: SP Heal Efficiency decreases by the effect's Stack
   PL: Skuteczność odzyskiwania Poczytalności spada o wartość efektu
470. [Status [AffectionTeddy] — nazwa] 애착
   źródło: Bufs-a1c7p3.json :: dataList[id=AffectionTeddy].name
   kontekst: identyfikator statusu w tekstach: `[AffectionTeddy]`
   limit: do 40 znaków
   EN: Attachment
   PL: Przywiązanie
471. [Status [AffectionTeddy] — opis] - 최댓값 : 9\n- 공격자가 이 효과를 보유한 대상을 공격할 때, 수치만큼 합 위력 증가\n- 턴 종료 시, 1 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=AffectionTeddy].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 9\n- When the Attacker attacks the target with this effect, the Attacker gains Clash Power equal to the Stack\n- Turn End: reduce by 1
   PL: - Maks. wartość: 9\n- Gdy atakujący uderza w cel z tym efektem, siła starcia rośnie o wartość efektu\n- Na koniec tury maleje o 1
472. [Status [FaintMemory] — nazwa] 아련한 기억
   źródło: Bufs-a1c7p3.json :: dataList[id=FaintMemory].name
   kontekst: identyfikator statusu w tekstach: `[FaintMemory]`
   limit: do 40 znaków
   EN: Faint Memories
   PL: Mgliste Wspomnienie
473. [Status [FaintMemory] — opis] - 기본값 : 10\n- 턴 시작 시, 수치만큼 방어 레벨 증가를 얻음\n- 합 패배 시, 1 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=FaintMemory].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Value: 10\n- Turn Start: gain Defense Level Up equal to the Stack\n- Clash Lose: reduce by 1
   PL: - Wartość bazowa: 10\n- Na początku tury zyskuje Wzrost Poziomu Obrony o wartości efektu\n- Po przegranym starciu maleje o 1
474. [Status [CursePackage] — nazwa] 저주 꾸러미
   źródło: Bufs-a1c7p3.json :: dataList[id=CursePackage].name
   kontekst: identyfikator statusu w tekstach: `[CursePackage]`
   limit: do 40 znaków
   EN: Box of Curses
   PL: Zawiniątko z Klątwą
475. [Status [CursePackage] — opis] - 최댓값 : 1\n- 턴 종료시, 공격 위력 감소 1, 수비 위력 감소 1, 공격 레벨 감소 2, 방어 레벨 감소 2를 얻고 수치 1 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=CursePackage].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Turn End: gain 1 Attack Power Down, 1 Defense Power Down, 2 Offense Level Down, 2 Defense Level Down, and reduce the Stack of this effect by 1
   PL: - Maks. wartość: 1\n- Na koniec tury zyskuje Spadek Mocy Ataku 1, Spadek Mocy Obrony 1, Spadek Poziomu Ataku 2 i Spadek Poziomu Obrony 2, a wartość spada o 1
476. [Status [TinyCarmilla] — nazwa] 작은 카르밀라
   źródło: Bufs-a1c7p3.json :: dataList[id=TinyCarmilla].name
   kontekst: identyfikator statusu w tekstach: `[TinyCarmilla]`
   limit: do 40 znaków
   EN: Little Carmilla
   PL: Mała Carmilla
477. [Status [TinyCarmilla] — opis] - 최댓값 3\n- 작은 카르밀라를 얻을 때마다 출혈을 2 얻음\n- 턴 종료시, 출혈 횟수 2 증가\n- 턴 종료시, 3이면 대상의 최대 체력 15%만큼 고정 피해를 입히고 모든 적들의 최대 체력의 5% 회복 이후 제거됨
   źródło: Bufs-a1c7p3.json :: dataList[id=TinyCarmilla].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 2 Bleed every time this unit gains Little Carmilla\n- Turn End: gain +2 Bleed Count\n- Turn End: at 3 Stack, take fixed damage equal to 15% of this unit's max HP, heal HP equal to 5% of each enemy's max HP, then this effect expires
   PL: - Maks. wartość: 3\n- Przy każdym zyskaniu Małej Carmilli zyskuje Krwawienie 2\n- Na koniec tury licznik Krwawienia +2\n- Jeśli na koniec tury wynosi 3, zadaje celowi stałe obrażenia równe 15% maks. HP i przywraca wszystkim wrogom 5% maks. HP, a następnie znika
478. [Status [OneDropNutrition] — nazwa] 한 방울의 양분
   źródło: Bufs-a1c7p3.json :: dataList[id=OneDropNutrition].name
   kontekst: identyfikator statusu w tekstach: `[OneDropNutrition]`
   limit: do 40 znaków
   EN: A Drop of Nourishment
   PL: Kropla Pożywienia
479. [Status [OneDropNutrition] — opis] - 최댓값: 10\n- 자신의 공격으로 체력 회복할 때, 회복한 최대 체력의 비율 10%당, 1 증가\n- 회복한 체력 비율: {0}
   źródło: Bufs-a1c7p3.json :: dataList[id=OneDropNutrition].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Max Stack: 10\n- Gain 1 Stack every time this unit heals 10% of its max HP with its HP-healing Attacks\n- HP healed: {0}%
   PL: - Maks. wartość: 10\n- Przy leczeniu HP własnymi atakami rośnie o 1 za każde 10% maks. HP odzyskanego\n- Odsetek odzyskanego HP: {0}
480. [Status [ThornNoose] — nazwa] 가시 올가미
   źródło: Bufs-a1c7p3.json :: dataList[id=ThornNoose].name
   kontekst: identyfikator statusu w tekstach: `[ThornNoose]`
   limit: do 40 znaków
   EN: Barbed Lasso
   PL: Kolczasta Pętla
481. [Status [ThornNoose] — opis] - 최댓값: 3\n- 턴 종료 시 파열 2, 파열 횟수 2 증가\n- 턴 종료 시 수치가 1 이상이면, 다음 턴에 속도가 1로 고정됨.\n- 턴 종료 시 수치가 2가 되면, 20의 탐식 피해를 입음.\n- 턴 종료 시 수치가 3이 되면, 다음 턴에 강제 흐트러짐 상태가 됨.  버프 제거 및 연결된 가시 올가미 제거됨.\n- 턴 시작 시 1 증가
   źródło: Bufs-a1c7p3.json :: dataList[id=ThornNoose].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: gain 2 Rupture and +2 Rupture Count\n- Turn End: at 1+ Stack, fix this unit's Speed to 1.\n- Turn End: at 2 Stack, take 20 Gluttony damage.\n- Turn End: at 3 Stack, become forcibly Staggered next turn. This effect and the connected Barbed Lasso both expire.\n- Gain 1 at Turn Start
   PL: - Maks. wartość: 3\n- Na koniec tury Rozerwanie +2, licznik Rozerwania +2\n- Jeśli na koniec tury wartość wynosi co najmniej 1, w następnej turze szybkość stale wynosi 1.\n- Przy 2 na koniec tury: 20 pkt obrażeń od Obżarstwa.\n- Przy 3 na koniec tury w następnej turze popada w wymuszone przełamanie. Znika wraz z powiązaną Kolczastą Pętlą.\n- Na początku tury rośnie o 1
482. [Status [SwirlingBlood] — nazwa] 일렁임【혈귀】
   źródło: Bufs-a1c7p3.json :: dataList[id=SwirlingBlood].name
   kontekst: identyfikator statusu w tekstach: `[SwirlingBlood]`
   limit: do 40 znaków
   EN: Shimmering【Bloodfiend】
   PL: Falowanie [Krwiopijca]
483. [Status [SwirlingBlood] — opis] - 이 버프가 있을 때, 피해를 입으면 대상의 공격 종료 시 출혈 5를 부여함.\n- 이 버프가 있는 동안 보호막 체력은 턴 종료 시 사라지지 않음\n- 조건 만족 시, 소멸 및 패턴 변경전까지 취약을 3 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=SwirlingBlood].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - While this effect is active: when this unit takes damage, the Attacker gains 5 Bleed at Attack End.\n- While this effect is active: the Shield HP does not expire at Turn End\n- When conditions are met, gain 3 Fragile until this effect expires and this unit gains a new pattern
   PL: - Z tym efektem po otrzymaniu obrażeń i zakończeniu ataku celu nakłada Krwawienie 5.\n- Dopóki trwa ten efekt, HP Tarczy nie znika na koniec tury\n- Po spełnieniu warunku do zniknięcia i zmiany wzorca zyskuje Podatność 3
484. [Status [BloodArmor] — nazwa] 경혈
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor].name
   kontekst: identyfikator statusu w tekstach: `[BloodArmor]`
   limit: do 40 znaków
   EN: Hardblood
   PL: Twarda Krew
485. [Status [BloodArmor] — opis] - 최댓값: 10\n- 경혈 1단계\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Hardblood\n- Used for special Skills
   PL: - Maks. wartość: 10\n- Twarda Krew, stopień 1\n- Służy umiejętnościom specjalnym
486. [Status [BloodArmor_2nd] — nazwa] 경혈 II
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor_2nd].name
   kontekst: identyfikator statusu w tekstach: `[BloodArmor_2nd]`
   limit: do 40 znaków
   EN: Hardblood II
   PL: Twarda Krew II
487. [Status [BloodArmor_2nd] — opis] - 최댓값: 20\n- 경혈 2단계\n- 턴 시작시 수치 6당 공격 레벨 1, 방어 레벨 1 증가\n- 속도 최솟값, 최댓값 1 증가\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor_2nd].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Hardblood\n- Turn Start: gain 1 Offense Level and Defense Level for every 6 Stack\n- Raise Min & Max Speed values by 1\n- Used for special Skills
   PL: - Maks. wartość: 20\n- Twarda Krew, stopień 2\n- Na początku tury za każde 6 punktów wartości poziom ataku +1 i poziom obrony +1\n- Min. i maks. szybkość +1\n- Służy umiejętnościom specjalnym
488. [Status [BloodArmor_3rd] — nazwa] 경혈 III
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor_3rd].name
   kontekst: identyfikator statusu w tekstach: `[BloodArmor_3rd]`
   limit: do 40 znaków
   EN: Hardblood III
   PL: Twarda Krew III
489. [Status [BloodArmor_3rd] — opis] - 최댓값: 30\n- 경혈 3단계\n- 턴 시작시 수치 6당 공격 레벨 2, 방어 레벨 2 증가\n- 속도 최솟값, 최댓값 2 증가\n- 특수 스킬에 사용됨
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodArmor_3rd].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Hardblood\n- Turn Start: gain 2 Offense Level and Defense Level for every 6 Stack\n- Raise Min & Max Speed values by 2\n- Used for special Skills
   PL: - Maks. wartość: 30\n- Twarda Krew, stopień 3\n- Na początku tury za każde 6 punktów wartości poziom ataku +2 i poziom obrony +2\n- Min. i maks. szybkość +2\n- Służy umiejętnościom specjalnym
490. [Status [Dreamy] — nazwa] 꿈결속 망설임
   źródło: Bufs-a1c7p3.json :: dataList[id=Dreamy].name
   kontekst: identyfikator statusu w tekstach: `[Dreamy]`
   limit: do 40 znaków
   EN: Dreamy Hesitation
   PL: Senne Wahanie
491. [Status [Dreamy] — opis] - 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=Dreamy].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 35 Base Offense Level\n- Lose 35 Base Defense Level
   PL: - Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
492. [Status [BloodringUp_LowMorale] — nazwa] 피올림
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodringUp_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BloodringUp_LowMorale]`
   limit: do 40 znaków
   EN: Resanguination
   PL: Przypływ Krwi
493. [Status [BloodringUp_LowMorale] — opis] - 사기 저하\n출혈이 없는 대상이면, 합 위력 -1, 적중시 대상의 출혈 위력만큼 체력 회복
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodringUp_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nIf the target does not have Bleed, Clash Power -1; On Hit, heal HP equal to Bleed Potency on the target
   PL: - Niskie morale\nJeśli cel nie ma efektu Krwawienie, siła starcia -1. Po trafieniu odzyskuje HP równe mocy Krwawienia celu
494. [Status [BloodringUp_Panic] — nazwa] 피올림
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodringUp_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BloodringUp_Panic]`
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Status [BloodringUp_Panic] — opis] - 패닉\n출혈이 있는 대상이면, 합 위력 +2, 출혈이 없는 대상이면, 합 위력 -2, 적중시 대상의 출혈 위력만큼 체력 회복
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodringUp_Panic].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nIf the target has Bleed, Clash Power +2; if the target does not have Bleed, Clash Power -2; On Hit, heal HP equal to Bleed Potency on the target
   PL: - Panika\nJeśli cel ma efekt Krwawienie, siła starcia +2, a jeśli nie ma, siła starcia -2. Po trafieniu odzyskuje HP równe mocy Krwawienia celu
496. [Status [BloodDinner_Common_Accumulation] — nazwa] 공용 누적 소모 혈찬
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].name
   kontekst: identyfikator statusu w tekstach: `[BloodDinner_Common_Accumulation]`
   limit: do 40 znaków
   EN: Bloodfeast Consumed (shared)
   PL: Wspólnie Zużyta Krwawa Uczta
497. [Status [BloodDinner_Common_Accumulation] — opis] 이번 전투 동안 누적 소모한 혈찬
   źródło: Bufs-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].desc
   limit: do 120 znaków
   EN: Total Bloodfeast consumed in this Encounter
   PL: Krwawa Uczta zużyta łącznie w tej walce
498. [Status [ThirstyRose] — nazwa] 목마른 장미
   źródło: Bufs-a1c7p3.json :: dataList[id=ThirstyRose].name
   kontekst: identyfikator statusu w tekstach: `[ThirstyRose]`
   limit: do 40 znaków
   EN: Polydipsic Rose
   PL: Spragniona Róża
499. [Status [ThirstyRose] — opis] - 최댓값: 5\n- 턴 종료 시 자신의 출혈 위력이 10이상일 때, 자신의 최대 체력 1%만큼 색욕 피해를 입음. (최대 30)\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=ThirstyRose].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 5\n- Turn End: at 10+ Bleed Potency, take Lust damage equal to 1% of this unit's max HP. (max 30)\n- Turn End: reduced by 1
   PL: - Maks. wartość: 5\n- Jeśli na koniec tury moc Krwawienia na sobie wynosi co najmniej 10, otrzymuje obrażenia od Żądzy równe 1% maks. HP. (maks. 30)\n- Na koniec tury maleje o 1
500. [Status [RoseWedge] — nazwa] 장미 쐐기
   źródło: Bufs-a1c7p3.json :: dataList[id=RoseWedge].name
   kontekst: identyfikator statusu w tekstach: `[RoseWedge]`
   limit: do 40 znaków
   EN: Rose Wedge
   PL: Różany Klin
501. [Status [RoseWedge] — opis] - 위력 최댓값 : 10\n- 횟수 최댓값 : 4\n- 출혈 피해를 10 받을 때마다, 위력 1 증가.\n- 피격시 자신에게 스킬 효과로 출혈, 특수 출혈이 부여될 때마다 출혈 2를 얻고, 공격자에게 출혈 1을 부여함. (턴 당 최대 5회)\n· 이 효과의 위력이 10이면, 위 효과 발동 시 추가로 출혈 횟수가 1 증가함.\n- 턴 종료 시 횟수 1 감소\n- 전투 종료 시 위력 10 또는 횟수 1이면, 버프가 소멸하고 (위력 x 10)만큼 색욕 피해를 받음.\n- 부여 대상이 사망하거나 버프 소멸 시 (위력 x 10)만큼 혈찬 증가, 부여 대상의 모든 아군 유닛에게 (위력 x 2)만큼 색욕 피해를 입힘 (최소 1)
   źródło: Bufs-a1c7p3.json :: dataList[id=RoseWedge].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 10\n- Max Count: 4\n- Gain 1 Potency every time this unit takes 10 Bleed damage\n- When gaining Bleed or 'Unique Bleed' from getting hit, gain 2 Bleed and inflict 1 Bleed against the Attacker. (5 times per turn)\n· At 10 Potency, gain +1 Bleed Count as well when triggering the above effect.\n- Turn End: lose 1 Count\n- Combat End: at 10 Potency or 1 Count, this effect expires, and this unit takes (Potency x 10) Lust damage.\n- If the unit inflicted with this effect dies, or when this effect expires: increase Bloodfeast by (Potency x 10), and deal (Potency x 2) Lust damage against all of its allies (min 1)
   PL: - Maks. moc: 10\n- Maks. licznik: 4\n- Za każde 10 otrzymanych obrażeń od Krwawienia moc +1.\n- Gdy po przyjęciu ciosu efekt umiejętności nakłada na jednostkę Krwawienie lub specjalne Krwawienie, zyskuje Krwawienie 2 i nakłada na atakującego Krwawienie 1. (maks. 5 razy na turę)\n· Przy mocy 10 tego efektu aktywacja dodaje jeszcze licznik Krwawienia 1.\n- Na koniec tury licznik -1\n- Jeśli na koniec walki moc wynosi 10 lub licznik 1, efekt znika i otrzymuje (moc x 10) obrażeń od Żądzy.\n- Po śmierci celu lub zniknięciu efektu Krwawa Uczta rośnie o (moc x 10), a wszystkie jednostki sojusznicze celu otrzymują (moc x 2) obrażeń od Żądzy (min. 1)
502. [Status [FerrisWheel] — nazwa] 돌고도는 관람차
   źródło: Bufs-a1c7p3.json :: dataList[id=FerrisWheel].name
   kontekst: identyfikator statusu w tekstach: `[FerrisWheel]`
   limit: do 40 znaków
   EN: The Endless Wheel
   PL: Kręcący się Diabelski Młyn
503. [Status [FerrisWheel] — opis] 곤돌라가 처치될 때마다 1 감소.\n이 수치가 0이고, 다음 턴에 생성될 유닛이 없으면 다음 페이즈로 넘어감.
   źródło: Bufs-a1c7p3.json :: dataList[id=FerrisWheel].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduced by 1 every time a Gondola is defeated.\nIf this value is at 0, and if there are no units to be spawned next turn, move on to the next phase.
   PL: Maleje o 1 po pokonaniu każdej gondoli.\nGdy wartość wynosi 0 i w następnej turze nie pojawi się żadna jednostka, następuje kolejna faza.
504. [Status [StarvingDonqui] — nazwa] 굶주림과 노쇠
   źródło: Bufs-a1c7p3.json :: dataList[id=StarvingDonqui].name
   kontekst: identyfikator statusu w tekstach: `[StarvingDonqui]`
   limit: do 40 znaków
   EN: Starved and Withered
   PL: Głód i Zgrzybiałość
505. [Status [StarvingDonqui] — opis] - 기본 공격 레벨 10 감소\n- 기본 방어 레벨 10 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=StarvingDonqui].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 10 Base Offense Level\n- Lose 10 Base Defense Level
   PL: - Bazowy poziom ataku -10\n- Bazowy poziom obrony -10
506. [Status [RegainedStrength] — nazwa] 다시 도는 피의 충동
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength].name
   kontekst: identyfikator statusu w tekstach: `[RegainedStrength]`
   limit: do 40 znaków
   EN: Returning Bloodlust
   PL: Powracająca Żądza Krwi
507. [Status [RegainedStrength] — opis] - 최댓값: 10\n- 다시 도는 피의 충동 1단계
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Returning Bloodlust
   PL: - Maks. wartość: 10\n- Powracająca żądza krwi, stopień 1
508. [Status [RegainedStrength_2nd] — nazwa] 다시 도는 피의 충동 II
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_2nd].name
   kontekst: identyfikator statusu w tekstach: `[RegainedStrength_2nd]`
   limit: do 40 znaków
   EN: Returning Bloodlust II
   PL: Powracająca Żądza Krwi II
509. [Status [RegainedStrength_2nd] — opis] - 최대 20\n- 다시 도는 피의 충동 2단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 합 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_2nd].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Returning Bloodlust\n- Turn Start: gain 1 Offense Level up and 1 Defense Level Up for every 5 Value\n- Clash Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 20\n- Powracająca żądza krwi, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Siła starcia umiejętności zużywających Powracającą żądzę krwi +1, a nakładane przez nie Krwawienie i Rozerwanie mają moc i licznik +1
510. [Status [RegainedStrength_3rd] — nazwa] 다시 도는 피의 충동 III
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_3rd].name
   kontekst: identyfikator statusu w tekstach: `[RegainedStrength_3rd]`
   limit: do 40 znaków
   EN: Returning Bloodlust III
   PL: Powracająca Żądza Krwi III
511. [Status [RegainedStrength_3rd] — opis] - 최대 30\n- 다시 도는 피의 충동 3단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 2, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 코인 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: Bufs-a1c7p3.json :: dataList[id=RegainedStrength_3rd].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Returning Bloodlust\n- Turn Start: gain 2 Offense Level up and 1 Defense Level Up for every 5 Value\n- Coin Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 30\n- Powracająca żądza krwi, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 2 i Wzrost Poziomu Obrony 1\n- Moc monety umiejętności zużywających Powracającą żądzę krwi +1, a nakładane przez nie Krwawienie i Rozerwanie mają moc i licznik +1
512. [Status [WeightOfResponsibility_LowMorale] — nazwa] 내 꿈을 버리고 이제는...
   źródło: Bufs-a1c7p3.json :: dataList[id=WeightOfResponsibility_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[WeightOfResponsibility_LowMorale]`
   limit: do 40 znaków
   EN: Time to abandon my dream...
   PL: Porzucam swój sen i teraz…
513. [Status [WeightOfResponsibility_LowMorale] — opis] - 사기 저하\n- 공격 위력 증가 2, 취약  1 얻음, 속도 최댓값 2 증가\n- 체력 회복량 30% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 2, 방어 레벨 감소 2 얻음.
   źródło: Bufs-a1c7p3.json :: dataList[id=WeightOfResponsibility_LowMorale].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Fragile; raise max Speed value by 2\n- Heal +30% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 2 Offense Level Up and 2 Defense Level Down
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2 i Podatność 1, maks. szybkość +2\n- Odzyskiwane HP +30%\n- Jeśli na koniec tury Powracająca żądza krwi jest niższa niż na początku, w następnej turze zyskuje Wzrost Poziomu Ataku 2 i Spadek Poziomu Obrony 2.
514. [Status [WeightOfResponsibility_Panic] — nazwa] 어버이로써 가족을 위해....
   źródło: Bufs-a1c7p3.json :: dataList[id=WeightOfResponsibility_Panic].name
   kontekst: identyfikator statusu w tekstach: `[WeightOfResponsibility_Panic]`
   limit: do 60 znaków
   EN: ... for my Family, as their Father...
   PL: Jako Ojciec, dla rodziny…
515. [Status [WeightOfResponsibility_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 신속 2, 취약 2 얻음\n- 체력 회복량 50% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 3, 방어 레벨 감소 5 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=WeightOfResponsibility_Panic].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up, 2 Haste, and 2 Fragile\n- Heal +50% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 3 Offense Level Up and 5 Defense Level Down
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Przyspieszenie 2 i Podatność 2\n- Odzyskiwane HP +50%\n- Jeśli na koniec tury Powracająca żądza krwi jest niższa niż na początku, w następnej turze zyskuje Wzrost Poziomu Ataku 3 i Spadek Poziomu Obrony 5.
516. [Status [Precarious] — nazwa] 무책임한 꿈
   źródło: Bufs-a1c7p3.json :: dataList[id=Precarious].name
   kontekst: identyfikator statusu w tekstach: `[Precarious]`
   limit: do 40 znaków
   EN: Irresponsible Dream
   PL: Nieodpowiedzialny Sen
517. [Status [Precarious] — opis] 돈키호테에게 피격 시 처치됨.
   źródło: Bufs-a1c7p3.json :: dataList[id=Precarious].desc
   limit: do 120 znaków
   EN: Killed when hit by Don Quixote.
   PL: Ginie po przyjęciu ciosu od Don Quixote.
518. [Status [Penetration] — nazwa] 굳어가는 피
   źródło: Bufs-a1c7p3.json :: dataList[id=Penetration].name
   kontekst: identyfikator statusu w tekstach: `[Penetration]`
   limit: do 40 znaków
   EN: Congealing Blood
   PL: Tężejąca Krew
519. [Status [Penetration] — opis] 2턴동안 행동이 불가능하며, 아군을 꿰뚫은 창 유닛이 생성됨.
   źródło: Bufs-a1c7p3.json :: dataList[id=Penetration].desc
   limit: do 120 znaków
   EN: Cannot act for 2 turns; spawns an Impaling Spear unit over the ally.
   PL: Przez 2 tury nie może działać; powstaje jednostka włóczni przebijającej sojusznika.
520. [Status [DecreamentalDefense] — nazwa] 심각한 부상
   źródło: Bufs-a1c7p3.json :: dataList[id=DecreamentalDefense].name
   kontekst: identyfikator statusu w tekstach: `[DecreamentalDefense]`
   limit: do 40 znaków
   EN: Crippling Injury
   PL: Ciężkie Obrażenia
521. [Status [DecreamentalDefense] — opis] - 이전 전투의 부상이 아직 회복되지 않았다.\n- 최대 체력 대폭 감소\n- 턴 시작시, 누적된 턴 1 당 방어 레벨 감소 1 추가로 얻음 (최대 15)
   źródło: Bufs-a1c7p3.json :: dataList[id=DecreamentalDefense].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Yet to recover from the wounds gained in the previous battle.\n- Massively reduce max HP\n- Turn Start: gain 1 Defense Level Down for every cumulative turn (max 15)
   PL: - Rany z poprzedniej walki jeszcze się nie zagoiły.\n- Maks. HP znacznie zmniejszone\n- Na początku tury za każdą minioną turę zyskuje dodatkowo Spadek Poziomu Obrony 1 (maks. 15)
522. [Status [UnfinishedDream] — nazwa] 물보다 진한 피에서 벗어나,
   źródło: Bufs-a1c7p3.json :: dataList[id=UnfinishedDream].name
   kontekst: identyfikator statusu w tekstach: `[UnfinishedDream]`
   limit: do 90 znaków
   EN: IN WHICH IS RECOUNTED THE LIBERATION FROM BLOOD THICKER THAN WATER
   PL: Wyrwawszy się z krwi gęstszej niż woda,
523. [Status [UnfinishedDream] — opis] - 매 턴 종료 시, 다음 턴에 신속 1, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: Bufs-a1c7p3.json :: dataList[id=UnfinishedDream].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At every Turn End: gain 1 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Na koniec każdej tury zyskuje na następną turę Przyspieszenie 1 i Wzrost Poziomu Ataku 3\n- Co 3 minione tury dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga, na następną turę: Wzrost Siły Starcia 1 (1 raz na turę)
524. [Status [SanchoMind_LowMorale] — nazwa] 깨어나는 살육의 고양감
   źródło: Bufs-a1c7p3.json :: dataList[id=SanchoMind_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[SanchoMind_LowMorale]`
   limit: do 40 znaków
   EN: Reawakening Joy Of Carnage
   PL: Budzące się Upojenie Rzezią
525. [Status [SanchoMind_LowMorale] — opis] - 사기 저하\n매 턴 시작 시, 공격 레벨 증가 2 얻음. 정신력 효율 +2
   źródło: Bufs-a1c7p3.json :: dataList[id=SanchoMind_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nGain 2 Attack Power Up at every Turn Start; +2 SP Efficiency
   PL: - Niskie morale\nNa początku każdej tury zyskuje Wzrost Poziomu Ataku 2. Skuteczność Poczytalności +2
526. [Status [SanchoMind_Panic] — nazwa] 깨어나는 살육의 고양감
   źródło: Bufs-a1c7p3.json :: dataList[id=SanchoMind_Panic].name
   kontekst: identyfikator statusu w tekstach: `[SanchoMind_Panic]`
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Status [SanchoMind_Panic] — opis] - 패닉\n턴 시작 시, 방어 레벨 증가 6 얻음. 다음 턴에 공격 레벨 증가 3 얻음
   źródło: Bufs-a1c7p3.json :: dataList[id=SanchoMind_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 6 Defense Level Up. Gain 3 Offense Level Up next turn
   PL: - Panika\nNa początku tury zyskuje Wzrost Poziomu Obrony 6. W następnej turze zyskuje Wzrost Poziomu Ataku 3
528. [Status [FragmentOfHope] — nazwa] 버스에서 동료들과 함께 여러 모험을 겪었으며,
   źródło: Bufs-a1c7p3.json :: dataList[id=FragmentOfHope].name
   kontekst: identyfikator statusu w tekstach: `[FragmentOfHope]`
   limit: do 80 znaków
   EN: WHICH TREATS THE BUS, THE COMPANIONS, AND THE ADVENTURES
   PL: Przeżywszy w autobusie wiele przygód z towarzyszami,
529. [Status [FragmentOfHope] — opis] 수치만큼 합 위력 증가
   źródło: Bufs-a1c7p3.json :: dataList[id=FragmentOfHope].desc
   limit: do 120 znaków
   EN: Gain Clash Power equal to the value
   PL: Siła starcia rośnie o wartość efektu
530. [Status [FragmentOfHopeTwo] — nazwa] 꿈을 끝내지 않을 산초이자 우리의 돈키호테에 대하여
   źródło: Bufs-a1c7p3.json :: dataList[id=FragmentOfHopeTwo].name
   kontekst: identyfikator statusu w tekstach: `[FragmentOfHopeTwo]`
   limit: do 80 znaków
   EN: OF HOW SANCHO, OUR DON QUIXOTE, REFUSED TO END THE DREAM
   PL: O Sancho, która nie zakończy snu, a zarazem naszym Don Quixote
531. [Status [FragmentOfHopeTwo] — opis] 수치당 합 위력 +4\n전투 시작 시 자신과 아군에게 보호막 부여
   źródło: Bufs-a1c7p3.json :: dataList[id=FragmentOfHopeTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Power +4 for every value\nApply Shield to self and all allies at Combat Start
   PL: Za każdy punkt wartości siła starcia +4\nNa początku walki nakłada Tarczę na siebie i sojuszników
532. [Status [ConfinementOfGoldenBranch] — nazwa] 황금가지의 강제 조율
   źródło: Bufs-a1c7p3.json :: dataList[id=ConfinementOfGoldenBranch].name
   kontekst: identyfikator statusu w tekstach: `[ConfinementOfGoldenBranch]`
   limit: do 60 znaków
   EN: The Golden Bough's Forced Arbitration
   PL: Wymuszony Arbitraż Złotej Gałęzi
533. [Status [ConfinementOfGoldenBranch] — opis] - 기본 공격 레벨 30 감소\n- 기본 방어 레벨 30 감소
   źródło: Bufs-a1c7p3.json :: dataList[id=ConfinementOfGoldenBranch].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 30 Base Offense Level\n- Lose 30 Base Defense Level
   PL: - Bazowy poziom ataku -30\n- Bazowy poziom obrony -30

## Statusy i efekty bojowe — Bufs-a1c8p1
- plik gry: `Bufs-a1c8p1.json`

534. [Status [TheDrifter_LowMorale] — nazwa] 박도
   źródło: Bufs-a1c8p1.json :: dataList[id=TheDrifter_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[TheDrifter_LowMorale]`
   limit: do 40 znaków
   EN: Podao
   PL: Tasak
535. [Status [TheDrifter_LowMorale] — opis] - 사기저하\n- 일방 공격에 의한 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: Bufs-a1c8p1.json :: dataList[id=TheDrifter_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +10% damage from Unopposed Attacks; deal +30% damage with Counterattacks
   PL: - Niskie morale\n- Obrażenia otrzymywane od ataków jednostronnych +10%, obrażenia zadawane Kontrą +30%
536. [Status [TheDrifter_Panic] — nazwa] 박도
   źródło: Bufs-a1c8p1.json :: dataList[id=TheDrifter_Panic].name
   kontekst: identyfikator statusu w tekstach: `[TheDrifter_Panic]`
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Status [TheDrifter_Panic] — opis] - 패닉\n- 일방 공격에 의한 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: Bufs-a1c8p1.json :: dataList[id=TheDrifter_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Take +20% damage from Unopposed Attacks; deal +50% damage with Counterattacks
   PL: - Panika\n- Obrażenia otrzymywane od ataków jednostronnych +20%, obrażenia zadawane Kontrą +50%
538. [Status [SipOfAlcohol] — nazwa] 한 모금
   źródło: Bufs-a1c8p1.json :: dataList[id=SipOfAlcohol].name
   kontekst: identyfikator statusu w tekstach: `[SipOfAlcohol]`
   limit: do 40 znaków
   EN: Swig
   PL: Łyk
539. [Status [SipOfAlcohol] — opis] - 최대값: 5\n- 턴 종료 시 수치가 3 이상이면, 전체 체력의 3%만큼 회복 (본체, 부위)\n- 턴 종료 시 수치가 5라면, 다음 턴에 공격 위력 증가 3, 취약 2 얻음
   źródło: Bufs-a1c8p1.json :: dataList[id=SipOfAlcohol].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack :5\n- Turn End: at 3 Stack, heal 3% HP (Core, Part)\n- Turn End: at 5 Stack, gain 3 Attack Power Up and 2 Fragile next turn
   PL: - Maks. wartość: 5\n- Koniec tury, co najmniej 3: leczy 3% HP (Korpus, części)\n- Koniec tury, 5: na następną turę Wzrost Mocy Ataku 3 i Podatność 2

## Statusy i efekty bojowe — Bufs-a1c8p2
- plik gry: `Bufs-a1c8p2.json`

540. [Status [ExaminationOfQiu] — nazwa] 일말의 기대
   źródło: Bufs-a1c8p2.json :: dataList[id=ExaminationOfQiu].name
   kontekst: identyfikator statusu w tekstach: `[ExaminationOfQiu]`
   limit: do 40 znaków
   EN: A Sliver of Anticipation
   PL: Cień Oczekiwania
541. [Status [ExaminationOfQiu] — opis] 전력으로 싸우고 있지 않다.\n- 기본 공격 레벨 35 감소, 기본 방어 레벨 35 감소\n- 대상에게 일방 공격 시 피해량 +30%
   źródło: Bufs-a1c8p2.json :: dataList[id=ExaminationOfQiu].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: He's not giving it his all.\n- Lose 35 Base Offense Level, Lose 35 Base Defense Level\n- Deal +30% damage with Unopposed Attacks
   PL: Nie walczy z całych sił.\n- Bazowy poziom ataku -35, bazowy poziom obrony -35\n- Przy ataku jednostronnym na cel obrażenia +30%
542. [Status [BurstStop] — nazwa] 주살【물동】
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstStop].name
   kontekst: identyfikator statusu w tekstach: `[BurstStop]`
   limit: do 40 znaków
   EN: Deathrite 【Halt】
   PL: Wyrok [Bezruch]
543. [Status [BurstStop] — opis] 기본값: 4\n- 주살\n- 속박이 3 이상 있는 상태에서 파열이 발동될 때, 1 감소.\n- 수치 감소 시 10만큼 흐트러짐 손상\n- 수치가 0이 될 때, 파열 위력만큼 흐트러짐 손상. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstStop].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 4\n- Deathrite\n- When getting Rupture triggered while this unit has 3+ Bind, lose 1 Stack\n- When losing Stacks, raise this unit's Stagger Threshold by 10\n- At 0 Stack, raise this unit's Stagger Threshold by Rupture Potency on self, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 4\n- Wyrok\n- Gdy Rozerwanie zostaje wywołane przy Spętaniu co najmniej 3, maleje o 1.\n- Przy spadku wartości 10 obrażeń przełamania\n- Gdy wartość spadnie do 0, obrażenia przełamania równe mocy Rozerwania. Znika\n- ※ Efekt się nie odnawia.
544. [Status [BurstSuppress] — nazwa] 주살【철주】
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstSuppress].name
   kontekst: identyfikator statusu w tekstach: `[BurstSuppress]`
   limit: do 40 znaków
   EN: Deathrite 【Impede】
   PL: Wyrok [Pęta]
545. [Status [BurstSuppress] — opis] 기본값: 10\n- 주살\n- 다른 주살이 조건에 의해 감소할 때, 수치 1 감소. (턴 당 최대 4)\n- 수치가 0이 될 때, 다음 턴동안 공격 레벨 감소 6 얻음. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstSuppress].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 10\n- Deathrite\n- When this unit loses other Deathrites' Stacks due to their conditions, lose 1 Stack (max 4 per turn)\n- At 0 Stack, gain 6 Offense Level Down for the next turn, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 10\n- Wyrok\n- Gdy inny Wyrok maleje wskutek warunku, wartość spada o 1. (maks. 4 na turę)\n- Gdy wartość spadnie do 0, przez następną turę ma Spadek Poziomu Ataku 6. Znika\n- ※ Efekt się nie odnawia.
546. [Status [BurstWave] — nazwa] 주살【즉감】
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWave].name
   kontekst: identyfikator statusu w tekstach: `[BurstWave]`
   limit: do 40 znaków
   EN: Deathrite 【Wane】
   PL: Wyrok [Ubytek]
547. [Status [BurstWave] — opis] 기본값: 10\n- 주살\n부여자에 의해 파열이 발동될 때, 1 감소.\n- 해당 효과를 제외한 자신이 가지고 있는 주살 중 무작위 1개의 수치가 1 감소함.\n- 수치가 0이 될 때, 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWave].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 10\n- Deathrite\nWhen the unit that inflicted this effect triggers Rupture, lose 1 Stack\n- Also lose 1 Stack of a random Deathrite on self, except for this Deathrite\n- At 0 Stack, expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 10\n- Wyrok\nGdy nakładający wywołuje Rozerwanie, maleje o 1.\n- Wartość 1 losowego innego Wyroku na tej jednostce spada o 1.\n- Gdy wartość spadnie do 0, znika\n- ※ Efekt się nie odnawia.
548. [Status [Teaching] — nazwa] 문답
   źródło: Bufs-a1c8p2.json :: dataList[id=Teaching].name
   kontekst: identyfikator statusu w tekstach: `[Teaching]`
   limit: do 40 znaków
   EN: Dialogues
   PL: Pytania i Odpowiedzi
549. [Status [Teaching] — opis] 최댓값: 3\n- 턴 종료시, 정신력 5 회복\n- 전투 중 체력이 0이 될 때 체력을 최대 체력만큼 회복함 (수치만큼 발동)\n- 발동 횟수: {0}
   źródło: Bufs-a1c8p2.json :: dataList[id=Teaching].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Max Stack: 3\n- Turn End: heal 5 SP\n- When HP drops to 0 during the Encounter, heal up to max HP (activates as many times as this unit has Stacks)\n- Activated: {0} time(s)
   PL: Maks. wartość: 3\n- Na koniec tury odzyskuje 5 pkt Poczytalności\n- Gdy w walce HP spada do 0, odzyskuje HP do maks. (działa tyle razy, ile wynosi wartość)\n- Liczba aktywacji: {0}
550. [Status [BurstWeakness] — nazwa] 주살【약화】
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWeakness].name
   kontekst: identyfikator statusu w tekstach: `[BurstWeakness]`
   limit: do 40 znaków
   EN: Deathrite 【Enfeeble】
   PL: Wyrok [Osłabienie]
551. [Status [BurstWeakness] — opis] 기본값: 5\n- 주살\n- 대상의 속도가 빠르고, 속도 차이가 5 이상일 때, 피격 시 파열이 발동될 때, 1 감소.\n- 수치 감소 시 다음 턴에 방어 레벨 감소 1 을 얻음 (턴 당 최대 1)\n- 수치가 0이 될 때, 다음 턴 방어 레벨 감소 3, 속박 1을 얻고 소멸\n- ※ 이 효과는 갱신되지 않음.
   źródło: Bufs-a1c8p2.json :: dataList[id=BurstWeakness].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 5\n- Deathrite\n- If the target's Speed is faster than this unit's, and if the Speed difference 5 or greater: when getting Rupture triggered, lose 1 Stack\n- When losing Stacks, gain 1 Defense Level Down next turn (once per turn)\n- At 0 Stack, gain 3 Defense Level Down and 1 Bind next turn, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 5\n- Wyrok\n- Gdy cel jest szybszy o co najmniej 5 i przyjęcie ciosu wywołuje Rozerwanie, maleje o 1.\n- Przy spadku wartości w następnej turze zyskuje Spadek Poziomu Obrony 1 (maks. 1 na turę)\n- Gdy wartość spadnie do 0, w następnej turze zyskuje Spadek Poziomu Obrony 3 i Spętanie 1, po czym znika\n- ※ Efekt się nie odnawia.
552. [Status [Qiu_LowMorale] — nazwa] 가치우
   źródło: Bufs-a1c8p2.json :: dataList[id=Qiu_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Qiu_LowMorale]`
   limit: do 40 znaków
   EN: Jia Qiu
   PL: Jia Qiu
553. [Status [Qiu_LowMorale] — opis] - 사기저하\n- 홍루를 제외한 대상에게 가하는 피해량 +10%
   źródło: Bufs-a1c8p2.json :: dataList[id=Qiu_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +10% damage against targets that aren't Hong Lu
   PL: - Niskie morale\n- Obrażenia zadawane celom innym niż Hong Lu +10%
554. [Status [Qiu_Panic] — nazwa] 가치우
   źródło: Bufs-a1c8p2.json :: dataList[id=Qiu_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Qiu_Panic]`
   (powtórzenie elementu 552 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Status [Qiu_Panic] — opis] - 패닉\n- 홍루를 제외한 대상에게 가하는 피해량 +20%
   źródło: Bufs-a1c8p2.json :: dataList[id=Qiu_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +20% damage against targets that aren't Hong Lu
   PL: - Panika\n- Obrażenia zadawane celom innym niż Hong Lu +20%
556. [Status [QiuAndHonglu] — nazwa] 나의 진짜 마음…
   źródło: Bufs-a1c8p2.json :: dataList[id=QiuAndHonglu].name
   kontekst: identyfikator statusu w tekstach: `[QiuAndHonglu]`
   limit: do 40 znaków
   EN: My True Heart...
   PL: Moje prawdziwe serce…
557. [Status [QiuAndHonglu] — opis] - 홍루의 모든 스킬의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: Bufs-a1c8p2.json :: dataList[id=QiuAndHonglu].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Skills gain +1 Final Power\n- On Clash Win, 1 ally(including this unit) with the least SP heals 5 SP\n- When an ally dies, remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)
   PL: - Moc końcowa wszystkich umiejętności Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (także ta jednostka) odzyskuje jej 5 pkt\n- Po śmierci sojusznika reszta na koniec tury zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)
558. [Status [ProtectStance] — nazwa] 보호 태세
   źródło: Bufs-a1c8p2.json :: dataList[id=ProtectStance].name
   kontekst: identyfikator statusu w tekstach: `[ProtectStance]`
   limit: do 40 znaków
   EN: Protective Stance
   PL: Postawa Ochronna
559. [Status [ProtectStance] — opis] 최댓값 : 2\n이 효과는 합산되지 않고, 갱신됨\n턴 종료 시 1 감소\n이 효과를 얻으면 다음 턴에 아래 효과 적용\n- 보호 2 얻음\n- 자신의 각 슬롯 도발치 5 증가
   źródło: Bufs-a1c8p2.json :: dataList[id=ProtectStance].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 2\nThis effect does not compound in potency; stacking it only extends its duration\nReduced by 1 at Turn End\nWhen a unit gains this effect, gain the following effects next turn:\n- Gain 2 Protection\n- Gain 5 Aggro to each of this unit's Slots
   PL: Maks. wartość: 2\nEfekt się nie sumuje, tylko odnawia\nNa koniec tury maleje o 1\nPo zyskaniu efektu w następnej turze:\n- zyskuje Ochronę 2\n- Prowokacja każdego własnego slotu +5
560. [Status [ZiluDebuff] — nazwa] 살기 억제
   źródło: Bufs-a1c8p2.json :: dataList[id=ZiluDebuff].name
   kontekst: identyfikator statusu w tekstach: `[ZiluDebuff]`
   limit: do 40 znaków
   EN: Bloodthirst Suppressed
   PL: Powściąganie Żądzy Krwi
561. [Status [ZiluDebuff] — opis] - 기본 공격 레벨 20 감소, 기본 방어 레벨 20 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=ZiluDebuff].desc
   limit: do 120 znaków
   EN: - Lose 20 Base Offense Level, Lose 20 Base Defense Level
   PL: - Bazowy poziom ataku -20, bazowy poziom obrony -20
562. [Status [WitheredWood_LowMorale] — nazwa] 고목화
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[WitheredWood_LowMorale]`
   limit: do 40 znaków
   EN: Eldtree Mutation
   PL: Obumieranie
563. [Status [WitheredWood_LowMorale] — opis] - 사기 저하\n- 피해량 증가 1, 취약 1, 파열 취약 1 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Damage Up, 1 Fragile, and 1 Rupture Fragility
   PL: - Niskie morale\n- Zyskuje Wzrost Obrażeń 1, Podatność 1 i Podatność na Rozerwanie 1
564. [Status [WitheredWood_Panic] — nazwa] 고목화
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_Panic].name
   kontekst: identyfikator statusu w tekstach: `[WitheredWood_Panic]`
   (powtórzenie elementu 562 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Status [WitheredWood_Panic] — opis] - 패닉\n- 피해량 증가 2, 취약 2, 파열 취약 2 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=WitheredWood_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Damage Up, 2 Fragile, and 2 Rupture Fragility
   PL: - Panika\n- Zyskuje Wzrost Obrażeń 2, Podatność 2 i Podatność na Rozerwanie 2
566. [Status [EvilHeart_LowMorale] — nazwa] 사심
   źródło: Bufs-a1c8p2.json :: dataList[id=EvilHeart_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[EvilHeart_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Evil
   PL: Nieczyste Intencje
567. [Status [EvilHeart_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 2, 취약 1 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=EvilHeart_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +2\nTurn Start: gain 2 Damage Up and 1 Fragile
   PL: - Niskie morale\nW starciu z celem mającym Złowieszczy Talizman siła starcia +2\nNa początku tury zyskuje Wzrost Obrażeń 2 i Podatność 1
568. [Status [EvilHeart_Panic] — nazwa] 사심
   źródło: Bufs-a1c8p2.json :: dataList[id=EvilHeart_Panic].name
   kontekst: identyfikator statusu w tekstach: `[EvilHeart_Panic]`
   (powtórzenie elementu 566 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Status [EvilHeart_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 3, 취약 2 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=EvilHeart_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +3\nTurn Start: gain 3 Damage Up and 2 Fragile
   PL: - Panika\nW starciu z celem mającym Złowieszczy Talizman siła starcia +3\nNa początku tury zyskuje Wzrost Obrażeń 3 i Podatność 2
570. [Status [DeepEvilHeart_LowMorale] — nazwa] 짙은 사심
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepEvilHeart_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DeepEvilHeart_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Oppressive Evil
   PL: Głębokie Nieczyste Intencje
571. [Status [DeepEvilHeart_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 3, 취약 1 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepEvilHeart_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +2\nTurn Start: gain 3 Damage Up and 1 Fragile
   PL: - Niskie morale\nW starciu z celem mającym Złowieszczy Talizman siła starcia +2\nNa początku tury zyskuje Wzrost Obrażeń 3 i Podatność 1
572. [Status [DeepEvilHeart_Panic] — nazwa] 짙은 사심
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepEvilHeart_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DeepEvilHeart_Panic]`
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Status [DeepEvilHeart_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 4, 취약 2 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepEvilHeart_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +3\nTurn Start: gain 4 Damage Up and 2 Fragile
   PL: - Panika\nW starciu z celem mającym Złowieszczy Talizman siła starcia +3\nNa początku tury zyskuje Wzrost Obrażeń 4 i Podatność 2
574. [Status [OminousTalisman] — nazwa] 불길한 부적
   źródło: Bufs-a1c8p2.json :: dataList[id=OminousTalisman].name
   kontekst: identyfikator statusu w tekstach: `[OminousTalisman]`
   limit: do 40 znaków
   EN: Omen Talisman
   PL: Złowieszczy Talizman
575. [Status [OminousTalisman] — opis] - 기본값 : 10\n- 수치가 0이 될 때, 파열 위력만큼 탐식 속성 피해와 정신력 피해를 받고 소멸 (정신력 피해 최대 20)\n- 불길한 부적이 감소할 때 감소한 수치만큼 파열 위력을 얻고 그 수치의 절반만큼 파열 횟수가 증가 (소수점 버림)\n※ 이 효과는 갱신되지 않음
   źródło: Bufs-a1c8p2.json :: dataList[id=OminousTalisman].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- When dropping to 0 Stack: take Gluttony damage and SP damage equal to Rupture Potency on self, then expires (max SP damage: 20)\n- When losing Omen Talismans, gain Rupture Potency equal to the number of Omen Talismans lost; then, gain half of Rupture Potency lost as Rupture Count (rounded down)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 10\n- Gdy wartość spadnie do 0, otrzymuje obrażenia typu Obżarstwo i obrażenia Poczytalności równe mocy Rozerwania i efekt znika (maks. 20 obrażeń Poczytalności)\n- Gdy Złowieszczy Talizman maleje, zyskuje moc Rozerwania równą spadkowi, a licznik Rozerwania rośnie o połowę tej liczby (z zaokrągleniem w dół)\n※ Efekt się nie odnawia
576. [Status [RepressedMurderousIntendTwo] — nazwa] 눌린 살기
   źródło: Bufs-a1c8p2.json :: dataList[id=RepressedMurderousIntendTwo].name
   kontekst: identyfikator statusu w tekstach: `[RepressedMurderousIntendTwo]`
   limit: do 40 znaków
   EN: Concealed Bloodthirst
   PL: Stłumiona Żądza Krwi
577. [Status [RepressedMurderousIntendTwo] — opis] 기본 공격 레벨 5 감소\n기본 방어 레벨 5 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=RepressedMurderousIntendTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 5 Base Offense Level\nLose 5 Base Defense Level
   PL: Bazowy poziom ataku -5\nBazowy poziom obrony -5
578. [Status [UncontrolledChargeAxe_LowMorale] — nazwa] 충전 회로 역류
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[UncontrolledChargeAxe_LowMorale]`
   limit: do 50 znaków
   EN: Charge Circuitry Countercurrent
   PL: Przepięcie Zwrotne Obwodów
579. [Status [UncontrolledChargeAxe_LowMorale] — opis] - 사기 저하\n파열을 보유한 대상과 합 진행 시, 충전 횟수 3, 취약 1 얻음 (턴 당 2회)
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Rupture, gain +3 Charge Count and 1 Fragile (2 times per turn)
   PL: - Niskie morale\n- W starciu z celem mającym Rozerwanie zyskuje Ładunek (licznik 3) i Podatność 1 (2 razy na turę)
580. [Status [UncontrolledChargeAxe_Panic] — nazwa] 충전 회로 역류
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_Panic].name
   kontekst: identyfikator statusu w tekstach: `[UncontrolledChargeAxe_Panic]`
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Status [UncontrolledChargeAxe_Panic] — opis] - 패닉\n파열을 보유한 대상과 합 진행 시, 충전 횟수 5, 피해량 증가 1, 취약 2 얻음 (턴 당 2회)
   źródło: Bufs-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nWhen Clashing against targets with Rupture, gain +5 Charge Count, 1 Damage Up, and 2 Fragile (2 times per turn)
   PL: - Panika\n- W starciu z celem mającym Rozerwanie zyskuje Ładunek (licznik 5), Wzrost Obrażeń 1 i Podatność 2 (2 razy na turę)
582. [Status [MadFeather] — nazwa] 눈알 깃
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather].name
   kontekst: identyfikator statusu w tekstach: `[MadFeather]`
   limit: do 40 znaków
   EN: Eyeball Pinion
   PL: Pióro z Okiem
583. [Status [MadFeather] — opis] - 최대값 : 10\n- 턴 종료시, (수치/2)만큼 파열 횟수, 출혈 횟수 얻음 (소수점 버림)\n- 턴 종료시, 수치 1 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Turn End: gain (Stack / 2) Rupture Count and Bleed Count (rounded down)\n- Turn End: lose 1 Stack
   PL: - Maks. wartość: 10\n- Koniec tury: licznik Rozerwania i Krwawienia +(wartość/2) (w dół)\n- Koniec tury: wartość -1
584. [Status [MadFeather_LowMorale] — nazwa] 양날깃
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[MadFeather_LowMorale]`
   limit: do 40 znaków
   EN: Double-edged Feather
   PL: Obosieczne Pióro
585. [Status [MadFeather_LowMorale] — opis] - 사기 저하\n턴 시작시 취약 1, 체력 회복 증가 1 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 1 Fragile and 1 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Niskie morale\nPoczątek tury: Podatność 1 i Wzmocnienie Leczenia HP 1. Trafienia nakładają Rozerwanie 1 i Krwawienie 1
586. [Status [MadFeather_Panic] — nazwa] 양날깃
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_Panic].name
   kontekst: identyfikator statusu w tekstach: `[MadFeather_Panic]`
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Status [MadFeather_Panic] — opis] - 패닉\n턴 시작시 취약 2, 체력 회복 증가 2 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=MadFeather_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: -Panic\nTurn Start: gain 2 Fragile and 2 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Panika\nPoczątek tury: Podatność 2 i Wzmocnienie Leczenia HP 2. Trafienia nakładają Rozerwanie 1 i Krwawienie 1
588. [Status [JarMaster_LowMorale] — nazwa] 돌격 지시
   źródło: Bufs-a1c8p2.json :: dataList[id=JarMaster_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[JarMaster_LowMorale]`
   limit: do 40 znaków
   EN: Charge Order
   PL: Rozkaz Szarży
589. [Status [JarMaster_LowMorale] — opis] - 사기 저하\n턴 시작시 취약 1을 얻고, 모든 아군에게 피해량 증가 1 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=JarMaster_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 1 Fragile and apply 1 Damage Up to all allies
   PL: - Niskie morale\nNa początku tury zyskuje Podatność 1 i nakłada na wszystkich sojuszników Wzrost Obrażeń 1
590. [Status [JarMaster_Panic] — nazwa] 돌격 지시
   źródło: Bufs-a1c8p2.json :: dataList[id=JarMaster_Panic].name
   kontekst: identyfikator statusu w tekstach: `[JarMaster_Panic]`
   (powtórzenie elementu 588 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Status [JarMaster_Panic] — opis] - 패닉\n턴 시작시 취약 2를 얻고, 모든 아군에게 피해량 증가 2 부여
   źródło: Bufs-a1c8p2.json :: dataList[id=JarMaster_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 2 Fragile and apply 2 Damage Up to all allies
   PL: - Panika\nNa początku tury zyskuje Podatność 2 i nakłada na wszystkich sojuszników Wzrost Obrażeń 2
592. [Status [DeepAngry_LowMorale] — nazwa] 울분
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepAngry_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DeepAngry_LowMorale]`
   limit: do 40 znaków
   EN: Angst
   PL: Rozgoryczenie
593. [Status [DeepAngry_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 2, 취약 1 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepAngry_LowMorale].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Status [DeepAngry_Panic] — nazwa] 울분
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepAngry_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DeepAngry_Panic]`
   (powtórzenie elementu 592 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Status [DeepAngry_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 3, 취약 2 얻음
   źródło: Bufs-a1c8p2.json :: dataList[id=DeepAngry_Panic].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Status [TakeBreath_LowMorale] — nazwa] 숨 돌리기
   źródło: Bufs-a1c8p2.json :: dataList[id=TakeBreath_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[TakeBreath_LowMorale]`
   limit: do 40 znaków
   EN: Catching Breath
   PL: Chwila Oddechu
597. [Status [TakeBreath_LowMorale] — opis] - 사기 저하\n턴 시작시 방어 레벨 증가 2를 얻고 호흡 위력 2 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=TakeBreath_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 2 Defense Level Up and lose 2 Poise Potency
   PL: - Niskie morale\nNa początku tury zyskuje Wzrost Poziomu Obrony 2, a moc Oddechu spada o 2
598. [Status [TakeBreath_Panic] — nazwa] 숨 돌리기
   źródło: Bufs-a1c8p2.json :: dataList[id=TakeBreath_Panic].name
   kontekst: identyfikator statusu w tekstach: `[TakeBreath_Panic]`
   (powtórzenie elementu 596 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Status [TakeBreath_Panic] — opis] - 패닉\n턴 시작시 방어 레벨 증가 5를 얻고 호흡 위력 5 감소
   źródło: Bufs-a1c8p2.json :: dataList[id=TakeBreath_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 5 Defense Level Up and lose 5 Poise Potency
   PL: - Panika\nNa początku tury zyskuje Wzrost Poziomu Obrony 5, a moc Oddechu spada o 5

## Statusy i efekty bojowe — Bufs-a1c8p3
- plik gry: `Bufs-a1c8p3.json`

600. [Status [Bothersome] — nazwa] 절참 [切斬]
   źródło: Bufs-a1c8p3.json :: dataList[id=Bothersome].name
   kontekst: identyfikator statusu w tekstach: `[Bothersome]`
   limit: do 40 znaków
   EN: Severing Slash [切斬]
   PL: Odcinające Cięcie
601. [Status [Bothersome] — opis] - 대상의 참격 내성을 약점(1.5)으로 취급함 (대상의 참격 내성이 1.5 이상인 경우에는 적용되지 않음)\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c8p3.json :: dataList[id=Bothersome].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The target's Slash Resistance counts as 'Weak'(1.5). (does not activate against targets with 1.5 or higher Slash Resistance)\n- Expires at Turn End
   PL: - Odporność celu na Cięcie traktuje jak Słaby punkt (1,5) (nie dotyczy celów z odpornością na Cięcie co najmniej 1,5)\n- Znika na koniec tury
602. [Status [VibrationIgnition] — nazwa] 진동 - 작열
   źródło: Bufs-a1c8p3.json :: dataList[id=VibrationIgnition].name
   kontekst: identyfikator statusu w tekstach: `[VibrationIgnition]`
   limit: do 40 znaków
   EN: Tremor - Scorch
   PL: Drżenie - Żar
603. [Status [VibrationIgnition] — opis] - 진동 폭발 시 (진동 위력과 화상 위력의 합/2)만큼 분노 피해를 입고 화상 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c8p3.json :: dataList[id=VibrationIgnition].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Wrath Damage equal to (sum of Tremor Potency and Burn Potency / 2), and lose 1 Burn Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Gniewu równe (suma mocy Drżenia i mocy Oparzenia/2), a licznik Oparzenia -1\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Po zakończeniu tury licznik -1\n(podlega tym samym efektom zwiększającym i zmniejszającym moc i licznik Drżenia)
604. [Status [BulletPropellant] — nazwa] 호표탄
   źródło: Bufs-a1c8p3.json :: dataList[id=BulletPropellant].name
   kontekst: identyfikator statusu w tekstach: `[BulletPropellant]`
   limit: do 40 znaków
   EN: Tigermark Round
   PL: Nabój Tygrysiego Znaku
605. [Status [BulletPropellant] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모\n- 최댓값 : 6
   źródło: Bufs-a1c8p3.json :: dataList[id=BulletPropellant].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills\n- Max Stack: 6
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności\n- Maks. wartość: 6
606. [Status [BulletPropellantSpecial] — nazwa] 맹호표탄
   źródło: Bufs-a1c8p3.json :: dataList[id=BulletPropellantSpecial].name
   kontekst: identyfikator statusu w tekstach: `[BulletPropellantSpecial]`
   limit: do 40 znaków
   EN: Savage Tigermark Round
   PL: Nabój Srogiego Tygrysiego Znaku
607. [Status [BulletPropellantSpecial] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모 (호표탄의 효과가 적용됨)\n- 장착한 탄환과 남은 탄환이 이 효과의 위력과 횟수로 표기됨\n· 위력 최댓값 (장착한 탄환) : 6\n- 이 탄환을 소모한 코인의 피해량이 30%만큼 증가하고, 부여하는 화상 위력, 화상 횟수의 부여값이 2배로 증가\n- 장착한 탄환과 남은 탄환을 전부 소모하면 호표탄으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=BulletPropellantSpecial].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills (actives the same way as Tigermark Round does)\n- The Potency and the Count of this effect are "Loaded Ammo" and "Remaining Ammo", respectively\n· Max Potency (Loaded Ammo): 6\n- Coins that spent this Ammo deal +30% damage, and inflict double the normal amount of Burn Potency and Count\n- When all Loaded Ammo and Remaining Ammo are spent, converts back to Tigermark Round
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności (działa efekt Naboju Tygrysiego Znaku)\n- Moc i licznik tego efektu pokazują załadowaną i pozostałą Amunicję\n· Maks. moc (załadowana Amunicja): 6\n- Obrażenia monety zużywającej ten nabój +30%, a nakładana przez nią moc i licznik Oparzenia są podwojone\n- Po zużyciu całej załadowanej i pozostałej Amunicji zmienia się w Nabój Tygrysiego Znaku
608. [Status [Prey] — nazwa] 사냥감
   źródło: Bufs-a1c8p3.json :: dataList[id=Prey].name
   kontekst: identyfikator statusu w tekstach: `[Prey]`
   limit: do 40 znaków
   EN: Prey
   PL: Zwierzyna
609. [Status [Prey] — opis] - 적과 합 진행 시, 합 위력 - 5\n- 전투 시작 시,\n· 공격 스킬을 장착하였다면 공격 스킬로 뇌횡에게 가하는 피해량이 50%만큼 감소\n· 수비 스킬을 장착하였다면 뇌횡에게 받는 피해량이 75%만큼 감소\n- 이 효과를 보유한 상태에서 뇌횡과 합하여 승리 시, 제일 적게 보유한 E.G.O 자원 3개 획득\n- 턴 종료 시 사라지고, 자신의 정신력 10 회복
   źródło: Bufs-a1c8p3.json :: dataList[id=Prey].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash with an enemy, Clash Power -5\n- Combat Start:\n· If this unit equipped an Attack Skill, deal -50% damage against Lei Heng using Attack Skills\n· If this unit equipped a Defense Skill, take -75% damage from Lei Heng\n- If this unit wins a Clash against Lei Heng while under this effect, gain 3 of the least-owned E.G.O Resources\n- Expires at Turn End; this unit heals 10 SP
   PL: - W starciu z wrogiem siła starcia -5\n- Na początku walki:\n· Z wyposażoną umiejętnością ataku obrażenia zadawane Lei Hengowi umiejętnościami ataku maleją o 50%\n· Z wyposażoną umiejętnością obronną obrażenia otrzymywane od Lei Henga maleją o 75%\n- Po wygranym starciu z Lei Hengiem z tym efektem zyskuje po 3 zasoby E.G.O z najsłabiej zgromadzonych\n- Na koniec tury znika i odzyskuje 10 pkt Poczytalności
610. [Status [Complacency] — nazwa] 오버히트
   źródło: Bufs-a1c8p3.json :: dataList[id=Complacency].name
   kontekst: identyfikator statusu w tekstach: `[Complacency]`
   limit: do 40 znaków
   EN: Overheat
   PL: Przegrzanie
611. [Status [Complacency] — opis] - 최댓값 : 5\n- 턴 시작 시, 수치만큼 합 위력 감소, 취약 얻음\n- 턴 종료 시, 사라짐
   źródło: Bufs-a1c8p3.json :: dataList[id=Complacency].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: gain Clash Power Down and Fragile equal to the Stack\n- Expires at Turn End
   PL: - Maks. wartość: 5\n- Na początku tury siła starcia spada o wartość efektu, zyskuje Podatność\n- Znika na koniec tury
612. [Status [BattleSense] — nazwa] 저력 [底力]
   źródło: Bufs-a1c8p3.json :: dataList[id=BattleSense].name
   kontekst: identyfikator statusu w tekstach: `[BattleSense]`
   limit: do 40 znaków
   EN: Inner Strength [底力]
   PL: Ukryta Siła
613. [Status [BattleSense] — opis] - 최댓값 : 25\n- 특정 스킬 사용 시 소모하며, 해당 턴 종료 시 소모한 수치만큼 정신력을 회복\n- 합을 진행할 때마다 1 증가 (스킬당 최대 5). 합 패배 시, 해당 합에서 얻은 스택을 잃음\n- 일방 공격으로 적중 시 2 증가 (스킬당 최대 10)\n- 누적 소모한 수치에 비례하여 턴 종료 시 다음 턴에 신속 얻음 (수치 25당 신속 1, 최대 2)\n- 특정 패턴 시, 버프가 변경됨\n\n- 누적 소모량 : {0}
   źródło: Bufs-a1c8p3.json :: dataList[id=BattleSense].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Max Stack: 25\n- Consumed by certain Skills; at Turn End, heal SP equal to the Stack consumed by the end of the turn\n- Gain 1 Stack with every Clash (max 5 per Skill). On Clash Lose, lose the Stacks gained from the said Clash\n- Gain 2 Stack when hitting with an Unopposed Attack (max 10 per Skill)\n- Turn End: next turn, gain Haste based on the total Stack consumed this turn (1 Haste per 25 Stack; max 2)\n- Gains a different buff when using a specific pattern\n\n- Total Stacks Consumed: {0}
   PL: - Maks. wartość: 25\n- Zużywana przez określone umiejętności; na koniec tej tury odzyskuje Poczytalność równą zużytej wartości\n- Przy każdym starciu rośnie o 1 (maks. 5 na umiejętność). Po przegranym starciu traci wartość zyskaną w tym starciu\n- Po trafieniu atakiem jednostronnym rośnie o 2 (maks. 10 na umiejętność)\n- Na koniec tury zyskuje na następną turę Przyspieszenie proporcjonalnie do łącznie zużytej wartości (1 za każde 25, maks. 2)\n- Przy określonym wzorcu efekt się zmienia\n\n- Łącznie zużyto: {0}
614. [Status [RestoredBattleSense] — nazwa] 극력 [極力]
   źródło: Bufs-a1c8p3.json :: dataList[id=RestoredBattleSense].name
   kontekst: identyfikator statusu w tekstach: `[RestoredBattleSense]`
   limit: do 40 znaków
   EN: Extreme Strength [極力]
   PL: Skrajna Siła
615. [Status [RestoredBattleSense] — opis] - 최댓값 : 50\n- 저력으로 취급함. 특정 스킬 사용 시 소모하며, 해당 턴 종료 시 소모한 수치만큼 정신력을 회복\n- 합을 진행할 때마다 2 증가 (스킬당 최대 10). 합 패배 시, 해당 합에서 얻은 스택을 잃음\n- 일방 공격으로 적중 시 3 증가 (스킬당 최대 15)\n- 누적 소모한 수치에 비례하여 턴 종료 시 다음 턴에 신속 얻음 (수치 25당 신속 1, 최대 5)\n\n- 누적 소모량 : {0}
   źródło: Bufs-a1c8p3.json :: dataList[id=RestoredBattleSense].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Max Stack: 50\n- Counts as "Inner Strength". Consumed by certain Skills; at Turn End, heal SP equal to the Stack consumed by the end of the turn.\n- Gain 2 Stack with every Clash (max 10 per Skill). On Clash Lose, lose the Stacks gained from the said Clash\n- Gain 3 Stack when hitting with an Unopposed Attack (max 15 per Skill)\n- Turn End: next turn, gain Haste based on the total Stack consumed this turn (1 Haste per 25 Stack, max 5)\n\n- Total Stacks Consumed: {0}
   PL: - Maks. wartość: 50\n- Liczy się jako Ukryta Siła. Zużywana przy użyciu określonych umiejętności; na koniec tej tury odzyskuje Poczytalność równą zużytej wartości\n- Rośnie o 2 z każdym starciem (maks. 10 na umiejętność). Po przegranym starciu traci wartość zyskaną w tym starciu\n- Po trafieniu atakiem jednostronnym rośnie o 3 (maks. 15 na umiejętność)\n- Na koniec tury zyskuje na następną turę Przyspieszenie zależnie od łącznie zużytej wartości (Przyspieszenie 1 za każde 25 wartości, maks. 5)\n\n- Łącznie zużyte: {0}
616. [Status [Irritation] — nazwa] 천퇴성[天退星]
   źródło: Bufs-a1c8p3.json :: dataList[id=Irritation].name
   kontekst: identyfikator statusu w tekstach: `[Irritation]`
   limit: do 40 znaków
   EN: Tiantui Star [天退星]
   PL: Gwiazda Odwrotu Niebios
617. [Status [Irritation] — opis] - 턴 시작 시, 잃은 체력 20%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 3)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +2\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경\n- 특정 패턴 시, 이 버프가 신(心) - 천퇴성[天退星]으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=Irritation].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 20% missing HP on self (max 3 each)\n- Inflict +2 more Tremor Potency with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coin of 'Triple Slash - Blast' to an Unbreakable Coin\n- This buff changes into Shin (心) - Tiantui Star [天退星] when using a specific pattern
   PL: - Na początku tury za każde 20% utraconego HP zyskuje Wzrost Obrażeń 1 i Wzrost Mocy 1 (maks. po 3)\n- Nakładana wrogom umiejętnościami moc Drżenia +2\n- Jeśli własna szybkość jest wyższa od szybkości celu o co najmniej 3, obrażenia +(różnica szybkości x 5)% (maks. 20%)\n- Ostatnia moneta ‘Potrójnego ciosu - Wybuch’ zmienia się w Niezniszczalną Monetę\n- Przy określonym wzorcu efekt zmienia się w Shin - Gwiazdę Odwrotu Niebios
618. [Status [HugeIrritation] — nazwa] 신(心) - 천퇴성[天退星]
   źródło: Bufs-a1c8p3.json :: dataList[id=HugeIrritation].name
   kontekst: identyfikator statusu w tekstach: `[HugeIrritation]`
   limit: do 50 znaków
   EN: Shin (心) - Tiantui Star [天退星]
   PL: Shin - Gwiazda Odwrotu Niebios
619. [Status [HugeIrritation] — opis] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: Bufs-a1c8p3.json :: dataList[id=HugeIrritation].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Blast' to Unbreakable Coins
   PL: - Na początku tury za każde 15% utraconego HP zyskuje Wzrost Obrażeń 1 i Wzrost Mocy 1 (maks. po 5)\n- Nakładana wrogom umiejętnościami moc Drżenia +3, przyrost licznika Drżenia +1\n- Jeśli własna szybkość jest wyższa od szybkości celu o co najmniej 3, obrażenia +(różnica szybkości x 5)% (maks. 20%)\n- Ostatnie monety ‘Podwójnego cięcia - Wybuch’ i ‘Potrójnego ciosu - Wybuch’ zmieniają się w Niezniszczalne Monety
620. [Status [ReloadKeepAmmo] — nazwa] 재장전 - 잔탄 유지
   źródło: Bufs-a1c8p3.json :: dataList[id=ReloadKeepAmmo].name
   kontekst: identyfikator statusu w tekstach: `[ReloadKeepAmmo]`
   limit: do 40 znaków
   EN: Reload - Tactical
   PL: Przeładowanie - Zachowanie Naboi
621. [Status [ReloadKeepAmmo] — opis] - 탄환을 획득 가능한 최대 수치만큼 다시 얻음 (단, 보유한 탄환을 버리지 않음)
   źródło: Bufs-a1c8p3.json :: dataList[id=ReloadKeepAmmo].desc
   limit: do 120 znaków
   EN: - Restore this unit's Ammo to its maximum capacity (does not discard any remaining Ammo)
   PL: - Zyskuje Amunicję ponownie do maksimum (posiadanej Amunicji nie odrzuca)
622. [Status [BeastEyes_LowMorale] — nazwa] 맹수의 본능 - 사기저하
   źródło: Bufs-a1c8p3.json :: dataList[id=BeastEyes_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BeastEyes_LowMorale]`
   limit: do 50 znaków
   EN: Beastly Instinct - Low Morale
   PL: Instynkt Bestii - Niskie Morale
623. [Status [BeastEyes_LowMorale] — opis] - 자신보다 남은 체력 비율이 더 높은 대상에게 입히는 피해량이 (체력 비율 차이/2)%만큼 증가 (최대 10%)\n- 턴 시작 시, 최종 위력 증가 1, 피해량 증가 1, 취약 1 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=BeastEyes_LowMorale].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals +(HP percentage difference / 2)% damage to targets with higher HP percentages that this unit's (max 10%)\n- Turn Start: gain 1 Final Power Up, 1 Damage Up, and 1 Fragile
   PL: - Obrażenia zadawane celom o wyższym odsetku pozostałego HP rosną o (różnica odsetków HP/2)% (maks. 10%)\n- Na początku tury zyskuje Wzrost Mocy Końcowej 1, Wzrost Obrażeń 1 i Podatność 1
624. [Status [BeastEyes_Panic] — nazwa] 맹수의 본능 - 패닉
   źródło: Bufs-a1c8p3.json :: dataList[id=BeastEyes_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BeastEyes_Panic]`
   limit: do 40 znaków
   EN: Beastly Instinct - Panic
   PL: Instynkt Bestii - Panika
625. [Status [BeastEyes_Panic] — opis] - 자신보다 남은 체력 비율이 더 높은 대상에게 입히는 피해량이 (체력 비율 차이)%만큼 증가 (최대 25%)\n- 턴 시작 시, 코인 위력 증가 1, 피해량 증가 2, 취약 2 얻음\n- 다음 턴 시작 시, 자신의 잃은 체력 비율 수치만큼 정신력 회복 (최대 25)
   źródło: Bufs-a1c8p3.json :: dataList[id=BeastEyes_Panic].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals +(HP percentage difference)% damage to targets with higher HP percentages that this unit's (max 25%)\n- Turn Start: gain 1 Coin Power Up, 2 Damage Up, and 2 Fragile\n- Next Turn Start: heal SP equal to this unit's missing HP percentage (max 25)
   PL: - Obrażenia zadawane celom o wyższym odsetku pozostałego HP rosną o (różnica odsetków HP)% (maks. 25%)\n- Na początku tury zyskuje Wzrost Mocy Monety 1, Wzrost Obrażeń 2 i Podatność 2\n- Na początku następnej tury odzyskuje Poczytalność równą odsetkowi własnego utraconego HP (maks. 25)
626. [Status [DisengageCombat] — nazwa] 전투 이탈
   źródło: Bufs-a1c8p3.json :: dataList[id=DisengageCombat].name
   kontekst: identyfikator statusu w tekstach: `[DisengageCombat]`
   limit: do 40 znaków
   EN: Escape Battle
   PL: Wycofanie z Walki
627. [Status [DisengageCombat] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)
   źródło: Bufs-a1c8p3.json :: dataList[id=DisengageCombat].desc
   limit: do 150 znaków
   EN: - Turn End: recover from Stagger and escape from the Encounter (excluding forced Staggers; does not count as death)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)
628. [Status [Chesed_Mercy] — nazwa] 헤세드의 자비
   źródło: Bufs-a1c8p3.json :: dataList[id=Chesed_Mercy].name
   kontekst: identyfikator statusu w tekstach: `[Chesed_Mercy]`
   limit: do 40 znaków
   EN: Chesed's Mercy
   PL: Miłosierdzie Chesed
629. [Status [Chesed_Mercy] — opis] - 모든 캐릭터의 공격 레벨, 방어 레벨이 평균으로 조정됨\n- 아군 인격은 헤세드 효과가 적용된 후 공격 레벨 3, 방어 레벨 6을 추가로 얻음\n- [최초 개방 효과] 헤세드의 자비가 이번 전투 동안 지속됨
   źródło: Bufs-a1c8p3.json :: dataList[id=Chesed_Mercy].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Averages the Offense Level and Defense Level of all units\n- After the Chesed effect activates, allied Identities gain 3 Offense Levels and 6 Defense Levels\n- [First-time Unleashing Effect]: "Chesed's Mercy" lasts for the duration of this Encounter
   PL: - Poziom ataku i poziom obrony wszystkich postaci wyrównują się do średniej\n- Sojusznicze Tożsamości po zastosowaniu efektu Chesed zyskują dodatkowo poziom ataku +3 i poziom obrony +6\n- [Efekt pierwszego otwarcia] Miłosierdzie Chesed trwa do końca tej walki
630. [Status [Ryoshu_Attackup] — nazwa] 난도질당한 기억
   źródło: Bufs-a1c8p3.json :: dataList[id=Ryoshu_Attackup].name
   kontekst: identyfikator statusu w tekstach: `[Ryoshu_Attackup]`
   limit: do 40 znaków
   EN: Mutilated Memory
   PL: Posiekane Wspomnienie
631. [Status [Ryoshu_Attackup] — opis] [료슈 특수 효과]\n- 이번 전투에서 뇌횡에게 입히는 피해량 +(현재 턴 수 x 2.5)% (최대 30%)
   źródło: Bufs-a1c8p3.json :: dataList[id=Ryoshu_Attackup].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Ryōshū Exclusive Effect]\n- Deal +(Current Turn Count x 2.5)% damage against Lei Heng in this Encounter (max 30%)
   PL: [Specjalny efekt Ryōshū]\n- W tej walce obrażenia zadawane Lei Hengowi +(numer obecnej tury x 2,5)% (maks. 30%)
632. [Status [Honglu_EGOResourceup] — nazwa] 나의 마음과 생각...
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_EGOResourceup].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_EGOResourceup]`
   limit: do 40 znaków
   EN: My Heart, My Own Thoughts...
   PL: Moje serce i myśli…
633. [Status [Honglu_EGOResourceup] — opis] [홍루 특수 효과]\n- 이번 전투에서 자신의 스킬 공격 종료 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 1회)
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_EGOResourceup].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Hong Lu Exclusive Effect]\n- For this Encounter: after using a Skill Attack, gain 2 additional E.G.O resources of the Skill's Affinity (once per turn)
   PL: [Specjalny efekt Hong Lu]\n- W tej walce po zakończeniu ataku własną umiejętnością zyskuje dodatkowo 2 zasoby E.G.O jej typu (1 raz na turę)
634. [Status [BudgetBulletPropellant] — nazwa] 추진탄
   źródło: Bufs-a1c8p3.json :: dataList[id=BudgetBulletPropellant].name
   kontekst: identyfikator statusu w tekstach: `[BudgetBulletPropellant]`
   limit: do 40 znaków
   EN: Propellant Ammo
   PL: Nabój Miotający
635. [Status [BudgetBulletPropellant] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모\n- 최댓값 : 4
   źródło: Bufs-a1c8p3.json :: dataList[id=BudgetBulletPropellant].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills\n- Max Stack: 4
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności\n- Maks. wartość: 4
636. [Status [NEgoFleshSpatula_LowMorale] — nazwa] 살점 주걱
   źródło: Bufs-a1c8p3.json :: dataList[id=NEgoFleshSpatula_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[NEgoFleshSpatula_LowMorale]`
   limit: do 40 znaków
   EN: Flesh Scoop
   PL: Łopatka do Mięsa
637. [Status [NEgoFleshSpatula_LowMorale] — opis] - 사기 저하\n- 턴 시작시 출혈 5 획득, 공격 위력 증가 1 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=NEgoFleshSpatula_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 5 Bleed and 1 Attack Power Up
   PL: - Niskie morale\n- Na początku tury zyskuje Krwawienie 5 i Wzrost Mocy Ataku 1
638. [Status [NEgoFleshSpatula_Panic] — nazwa] 살점 주걱
   źródło: Bufs-a1c8p3.json :: dataList[id=NEgoFleshSpatula_Panic].name
   kontekst: identyfikator statusu w tekstach: `[NEgoFleshSpatula_Panic]`
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Status [NEgoFleshSpatula_Panic] — opis] - 패닉\n- 턴 시작시 출혈 10 획득, 공격 위력 증가 2 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=NEgoFleshSpatula_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 10 Bleed and 2 Attack Power Up
   PL: - Panika\n- Na początku tury zyskuje Krwawienie 10 i Wzrost Mocy Ataku 2
640. [Status [LeRegole_LowMorale] — nazwa] 규율
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[LeRegole_LowMorale]`
   limit: do 40 znaków
   EN: Le Regole
   PL: Dyscyplina
641. [Status [LeRegole_LowMorale] — opis] - 사기 저하\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 1 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 1 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 2 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_LowMorale].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 1 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 1 Wrath DMG Up\n- If this unit failed to inflict anything, gain 2 Defense Level Down
   PL: - Niskie morale\n- Jeśli w poprzedniej turze nakłada co najmniej 2 Drżenia, zyskuje Wzrost Obrażeń od Lenistwa 1,\n- jeśli w poprzedniej turze nakłada co najmniej 2 Oparzenia, zyskuje Wzrost Obrażeń od Gniewu 1,\n- jeśli nic nie nałożono, zyskuje Spadek Poziomu Obrony 2
642. [Status [LeRegole_Panic] — nazwa] 규율
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_Panic].name
   kontekst: identyfikator statusu w tekstach: `[LeRegole_Panic]`
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Status [LeRegole_Panic] — opis] - 패닉\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 2 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 2 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 3 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=LeRegole_Panic].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 2 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 2 Wrath DMG Up\n- If this unit failed to inflict anything, gain 3 Defense Level Down
   PL: - Panika\n- Jeśli w poprzedniej turze nakłada co najmniej 2 Drżenia, zyskuje Wzrost Obrażeń od Lenistwa 2,\n- jeśli w poprzedniej turze nakłada co najmniej 2 Oparzenia, zyskuje Wzrost Obrażeń od Gniewu 2,\n- jeśli nic nie nałożono, zyskuje Spadek Poziomu Obrony 3
644. [Status [GazeReplica] — nazwa] 시선
   źródło: Bufs-a1c8p3.json :: dataList[id=GazeReplica].name
   kontekst: identyfikator statusu w tekstach: `[GazeReplica]`
   limit: do 40 znaków
   EN: Gaze
   PL: Spojrzenie
645. [Status [GazeReplica] — opis] - 최대치 : 7\n- 수치 1당 가환에게 받는 피해량과 가하는 피해량 모두 +10%\n- 수치가 7이 되면 경멸로 변경됨
   źródło: Bufs-a1c8p3.json :: dataList[id=GazeReplica].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 7\n- Take and deal +10% damage from and against Jia Huan\n- At 7 Stack, converts to Contempt
   PL: - Maks.: 7\n- Za każdy punkt wartości obrażenia otrzymywane od Jia Huana i zadawane mu +10%\n- Gdy wartość osiągnie 7, zmienia się w Pogardę
646. [Status [ContemptReplica] — nazwa] 경멸
   źródło: Bufs-a1c8p3.json :: dataList[id=ContemptReplica].name
   kontekst: identyfikator statusu w tekstach: `[ContemptReplica]`
   limit: do 40 znaków
   EN: Contempt
   PL: Pogarda
647. [Status [ContemptReplica] — opis] - 최대치 : 1\n- 가환에게 받는 피해량과 가하는 피해량 -50%\n- 경멸이 있는 대상은 시선을 얻을 수 없음\n- 턴 종료시 소멸
   źródło: Bufs-a1c8p3.json :: dataList[id=ContemptReplica].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take and deal -50% damage from and against Jia Huan\n- Targets with Contempt cannot gain Gaze\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od Jia Huana i mu zadawane -50%\n- Cel z Pogardą nie może zyskać Spojrzenia\n- Znika na koniec tury
648. [Status [GraspReplica] — nazwa] 손아귀
   źródło: Bufs-a1c8p3.json :: dataList[id=GraspReplica].name
   kontekst: identyfikator statusu w tekstach: `[GraspReplica]`
   limit: do 40 znaków
   EN: Grasp
   PL: Uchwyt
649. [Status [GraspReplica] — opis] - 최대치 : 4\n- 턴 종료시 다음 턴에 속박 10 얻음\n- 턴 종료시 수치 1 감소
   źródło: Bufs-a1c8p3.json :: dataList[id=GraspReplica].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn End: gain 10 Bind next turn\n- Turn End: lose 1 Stack
   PL: - Maks. wartość: 4\n- Na koniec tury zyskuje na następną turę Spętanie 10\n- Na koniec tury wartość -1
650. [Status [EgoErodeReplica] — nazwa] E.G.O 침식 - N사
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeReplica].name
   kontekst: identyfikator statusu w tekstach: `[EgoErodeReplica]`
   limit: do 40 znaków
   EN: E.G.O Corrosion - N Corp.
   PL: Korozja E.G.O - N Corp.
651. [Status [EgoErodeReplica] — opis] - 최대치 : 10\n- 턴 시작시마다 아래 효과 적용\n· 수치만큼 정신력 감소\n· 수치 3당 공격 위력 증가 1 얻음\n- 수치가 최대치면 턴 종료시 최대 체력의 5%만큼 피해
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeReplica].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- The following effects activate at every Turn Start:\n· Lose SP by the effect's Stack\n· Gain 1 Attack Power Up for every 3 Stack\n- At Max Stack, take 5% HP damage at Turn End
   PL: - Maks. wartość: 10\n- Na początku każdej tury:\n· traci Poczytalność równą wartości\n· za każde 3 punkty wartości zyskuje Wzrost Mocy Ataku 1\n- Przy maks. wartości na koniec tury obrażenia równe 5% maks. HP
652. [Status [BoseProjektilReplica] — nazwa] 찢어진 추억
   źródło: Bufs-a1c8p3.json :: dataList[id=BoseProjektilReplica].name
   kontekst: identyfikator statusu w tekstach: `[BoseProjektilReplica]`
   limit: do 40 znaków
   EN: Torn Memory
   PL: Rozdarte Wspomnienia
653. [Status [BoseProjektilReplica] — opis] 최대치: 7
   źródło: Bufs-a1c8p3.json :: dataList[id=BoseProjektilReplica].desc
   limit: do 120 znaków
   EN: Max Stack: 7
   PL: Maks. wartość: 7
654. [Status [EgoErodeContempt_LowMorale] — nazwa] 여린 금으로 주조한 마음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeContempt_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[EgoErodeContempt_LowMorale]`
   limit: do 40 znaków
   EN: Soft Goldcasted Heart
   PL: Serce Odlane z Miękkiego Złota
655. [Status [EgoErodeContempt_LowMorale] — opis] - 사기 저하\n- 턴 시작시 공격 위력 증가 1, 취약 1 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeContempt_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Attack Power Up and 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1, Podatność 1
656. [Status [EgoErodeContempt_Panic] — nazwa] 여린 금으로 주조한 마음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeContempt_Panic].name
   kontekst: identyfikator statusu w tekstach: `[EgoErodeContempt_Panic]`
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [Status [EgoErodeContempt_Panic] — opis] - 패닉\n- 턴 시작시 공격 위력 증가 2, 취약 2 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeContempt_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Attack Power Up and 2 Fragile
   PL: - Panika\n- Na początku tury zyskuje Wzrost Mocy Ataku 2, Podatność 2
658. [Status [EgoErodeMemory_LowMorale] — nazwa] 새 시대로 향하는 마음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeMemory_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[EgoErodeMemory_LowMorale]`
   limit: do 40 znaków
   EN: Heart Toward the New Era
   PL: Serce Zwrócone ku Nowej Erze
659. [Status [EgoErodeMemory_LowMorale] — opis] - 사기 저하\n- 공격 적중시 자신의 정신력 3 소모, 침잠 2 부여
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeMemory_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- On Hit, consume 3 SP on self to inflict 2 Sinking
   PL: - Niskie morale\n- Przy trafieniu traci 3 pkt Poczytalności i nakłada Zatonięcie 2
660. [Status [EgoErodeMemory_Panic] — nazwa] 새 시대로 향하는 마음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeMemory_Panic].name
   kontekst: identyfikator statusu w tekstach: `[EgoErodeMemory_Panic]`
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [Status [EgoErodeMemory_Panic] — opis] - 패닉\n- 공격 적중시 침잠 3 부여, 침잠 1 얻음
   źródło: Bufs-a1c8p3.json :: dataList[id=EgoErodeMemory_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- On Hit, inflict 3 Sinking and gain 1 Sinking
   PL: - Panika\n- Przy trafieniu nakłada Zatonięcie 3, zyskuje Zatonięcie 1
662. [Status [PileObedient] — nazwa] 쌓이는 순종
   źródło: Bufs-a1c8p3.json :: dataList[id=PileObedient].name
   kontekst: identyfikator statusu w tekstach: `[PileObedient]`
   limit: do 40 znaków
   EN: Heaping Obedience
   PL: Rosnące Posłuszeństwo
663. [Status [PileObedient] — opis] - 턴 종료 시 수치가 3이면, 다음 턴에 이 효과가 공허한 순종으로 변경됨
   źródło: Bufs-a1c8p3.json :: dataList[id=PileObedient].desc
   limit: do 120 znaków
   EN: - Turn End: at 3 Stack, convert this effect to Hollow Obedience next turn
   PL: - Jeśli na koniec tury wartość wynosi 3, w następnej turze efekt zmienia się w Puste Posłuszeństwo
664. [Status [Obedient] — nazwa] 공허한 순종
   źródło: Bufs-a1c8p3.json :: dataList[id=Obedient].name
   kontekst: identyfikator statusu w tekstach: `[Obedient]`
   limit: do 40 znaków
   EN: Hollow Obedience
   PL: Puste Posłuszeństwo
665. [Status [Obedient] — opis] - 가모와 합 진행 시 합 위력 -2\n- 이 캐릭터의 정신력이 45가 되거나 수치가 0이 되면 해제됨\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c8p3.json :: dataList[id=Obedient].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power -2 in Clashes against Jia Mu\n- Expires when this unit's SP reaches 45, or when the Stack drops to 0\n- Turn End: lose 1 Stack
   PL: - W starciu z Jia Mu siła starcia -2\n- Znika, gdy Poczytalność tej postaci osiągnie 45 lub wartość spadnie do 0\n- Na koniec tury wartość -1
666. [Status [ExpensiveJade] — nazwa] 보옥요람
   źródło: Bufs-a1c8p3.json :: dataList[id=ExpensiveJade].name
   kontekst: identyfikator statusu w tekstach: `[ExpensiveJade]`
   limit: do 40 znaków
   EN: Precious Jade's Cradle
   PL: Nefrytowa Kołyska
667. [Status [ExpensiveJade] — opis] - 버프, 체력, 정신력이 갱신되지 않는 행동 불가능 상태가 되고, 이 캐릭터와 연결된 보옥이 생성됨
   źródło: Bufs-a1c8p3.json :: dataList[id=ExpensiveJade].desc
   limit: do 170 znaków
   EN: - Enter an 'Immobilized' state where this unit's buffs, HP, and SP cannot be changed. Forms a Precious Jade connected to this unit
   PL: - Stan unieruchomienia, w którym wzmocnienia, HP i Poczytalność się nie zmieniają; powstaje Baoyu połączone z tą postacią
668. [Status [FamilyTreasure] — nazwa] 폭발유희
   źródło: Bufs-a1c8p3.json :: dataList[id=FamilyTreasure].name
   kontekst: identyfikator statusu w tekstach: `[FamilyTreasure]`
   limit: do 40 znaków
   EN: Explosive Amusement
   PL: Wybuchowa Zabawa
669. [Status [FamilyTreasure] — opis] - 턴 종료 시\n· 기본 값 : 1\n· 이 유닛과 연결된 캐릭터의 체력이 최대 체력의 25%만큼 회복, 정신력 20 감소\n· 수치 1 증가\n· 수치가 3이면, 자폭 스킬을 사용함. 이 캐릭터가 자폭으로 사망한 경우, 갇혀있던 캐릭터에게 다음 턴에 공허한 순종 3을 부여함
   źródło: Bufs-a1c8p3.json :: dataList[id=FamilyTreasure].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Turn End:\n· Base Stack: 1\n· The unit connected to this unit heals 25% HP and loses 20 SP\n· Gain 1 Stack\n· At 3 Stack, use a self-detonation Skill. If this unit is killed by self-detonation, inflict the caged character with 3 Hollow Obedience next turn
   PL: - Na koniec tury\n· wartość bazowa: 1\n· postać połączona z tą jednostką odzyskuje HP równe 25% maks. HP, Poczytalność -20\n· wartość +1\n· przy wartości 3 używa umiejętności samozniszczenia. Jeśli ta postać zginie od samozniszczenia, nakłada na następną turę na uwięzioną postać Puste Posłuszeństwo 3
670. [Status [OutpouringAnger] — nazwa] 발악
   źródło: Bufs-a1c8p3.json :: dataList[id=OutpouringAnger].name
   kontekst: identyfikator statusu w tekstach: `[OutpouringAnger]`
   limit: do 40 znaków
   EN: Rampage
   PL: Ostatni Zryw
671. [Status [OutpouringAnger] — opis] - ‘너희는 그 눈의 힘과 특별함을 아직도 한참을 모르고 있구나’ 스킬의 메인 공격 대상이 홍루면, 해당 스킬의 모든 코인이 스킬 효과를 무시하고 파괴 불가 코인이 됨
   źródło: Bufs-a1c8p3.json :: dataList[id=OutpouringAnger].desc
   limit: do 250 znaków
   EN: - If the 'You do not know the fathoms of the eye's powers, its special nature' Skill's main target is Hong Lu, ignore all Skill effects and convert all Coins on that Skill to Unbreakable Coins
   PL: - Jeśli głównym celem umiejętności ‘Wciąż nie pojmujesz potęgi i wyjątkowości tego oka’ jest Hong Lu, wszystkie jej monety pomijają efekty umiejętności i stają się Niezniszczalnymi Monetami
672. [Status [Honglu_Xi] — nazwa] 기쁨
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Xi]`
   limit: do 40 znaków
   EN: Happiness
   PL: Radość
673. [Status [Honglu_Xi] — opis] - 홍루의 합 위력 +1\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Clash Power +1\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Siła starcia Hong Lu +1\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- W tej fazie 1 raz nie wpada w stan Baoyu. W starciu z umiejętnością wprawiającą w stan Baoyu siła starcia +5; po wygraniu z nią starcia nie wpada w stan Baoyu, wychodzi z przełamania, Poczytalność Jia Mu -10, nakłada na Jia Mu Podatność 2\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
674. [Status [Honglu_Le] — nazwa] 기쁨, 즐거움
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Le].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Le]`
   limit: do 40 znaków
   EN: Happiness, Joy
   PL: Radość, Uciecha
675. [Status [Honglu_Le] — opis] - 홍루의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Le].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
676. [Status [Honglu_Ai] — nazwa] 기쁨, 즐거움, 슬픔
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Ai].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Ai]`
   limit: do 40 znaków
   EN: Happiness, Joy, Sorrow
   PL: Radość, Uciecha, Żal
677. [Status [Honglu_Ai] — opis] - 홍루의 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Ai].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +3\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
678. [Status [Honglu_Nu] — nazwa] 기쁨, 즐거움, 슬픔, 분노
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Nu].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Nu]`
   limit: do 50 znaków
   EN: Happiness, Joy, Sorrow, Wrath
   PL: Radość, Uciecha, Żal, Gniew
679. [Status [Honglu_Nu] — opis] - 홍루의 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Nu].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +5\n- Na początku każdej tury wszyscy sojusznicy (wliczając siebie) odzyskują 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- Obrażenia rosną o 30% procentu HP utraconego łącznie w tej walce (maks. 100%)\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
680. [Status [SupremeEternalLife] — nazwa] 지고한 불사
   źródło: Bufs-a1c8p3.json :: dataList[id=SupremeEternalLife].name
   kontekst: identyfikator statusu w tekstach: `[SupremeEternalLife]`
   limit: do 40 znaków
   EN: Sublime Immortality
   PL: Najwyższa Nieśmiertelność
681. [Status [SupremeEternalLife] — opis] - 턴 시작 시 가모의 본체와 모든 부위에 각 최대 체력의 5%만큼 보호막 부여
   źródło: Bufs-a1c8p3.json :: dataList[id=SupremeEternalLife].desc
   limit: do 120 znaków
   EN: - Turn Start: Jia Mu's Core and every Part gain 5% of each of their max HP as Shield
   PL: - Na początku tury Korpus i wszystkie części Jia Mu otrzymują Tarczę równą 5% ich maks. HP
682. [Status [ImperfectEternalLife] — nazwa] 불완전한 불사
   źródło: Bufs-a1c8p3.json :: dataList[id=ImperfectEternalLife].name
   kontekst: identyfikator statusu w tekstach: `[ImperfectEternalLife]`
   limit: do 40 znaków
   EN: Imperfect Immortality
   PL: Niedoskonała Nieśmiertelność
683. [Status [ImperfectEternalLife] — opis] - 가모의 특정 스킬에 피격 시 흡수 당함\n- 이 효과가 가모에게 부여된 경우, 수치당 취약 1 얻고, 수치가 5면, 흐트러짐 상태가 됨
   źródło: Bufs-a1c8p3.json :: dataList[id=ImperfectEternalLife].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Absorbed when struck by certain Skills of Jia Mu\n- If this effect was inflicted against Jia Mu, gain 1 Fragile per Stack; at 5 Stack, become Staggered
   PL: - Po przyjęciu ciosu określoną umiejętnością Jia Mu zostaje wchłonięte\n- Gdy ten efekt nałożono na Jia Mu: za każdy punkt wartości zyskuje Podatność 1, przy wartości 5 wpada w przełamanie
684. [Status [GoldenBoughSync] — nazwa] 부감응
   źródło: Bufs-a1c8p3.json :: dataList[id=GoldenBoughSync].name
   kontekst: identyfikator statusu w tekstach: `[GoldenBoughSync]`
   limit: do 40 znaków
   EN: Malattunement
   PL: Rozstrojenie
685. [Status [GoldenBoughSync] — opis] - 기본 공격 레벨 +2, 기본 방어 레벨 +2
   źródło: Bufs-a1c8p3.json :: dataList[id=GoldenBoughSync].desc
   limit: do 120 znaków
   EN: - Base Offense Level +2, Base Defense Level +2
   PL: - Bazowy poziom ataku +2, bazowy poziom obrony +2
686. [Status [GoldenBoughSyncDistorted] — nazwa] 괴력난신
   źródło: Bufs-a1c8p3.json :: dataList[id=GoldenBoughSyncDistorted].name
   kontekst: identyfikator statusu w tekstach: `[GoldenBoughSyncDistorted]`
   limit: do 60 znaków
   EN: Supernatural, Strength, Chaos, and Spirits
   PL: Dziwy, Siła, Zamęt i Duchy
687. [Status [GoldenBoughSyncDistorted] — opis] - 기본 공격 레벨 +4, 기본 방어 레벨 +4
   źródło: Bufs-a1c8p3.json :: dataList[id=GoldenBoughSyncDistorted].desc
   limit: do 120 znaków
   EN: - Base Offense Level +4, Base Defense Level +4
   PL: - Bazowy poziom ataku +4, bazowy poziom obrony +4
688. [Status [LastingHongwonWill_LowMorale] — nazwa] 계승된 홍원의 뜻
   źródło: Bufs-a1c8p3.json :: dataList[id=LastingHongwonWill_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[LastingHongwonWill_LowMorale]`
   limit: do 40 znaków
   EN: Inherited Will of Hongyuan
   PL: Odziedziczona Wola Hongyuan
689. [Status [LastingHongwonWill_LowMorale] — opis] - 사기저하\n- 공격 위력 증가 2, 속박 1 얻음\n- 홍루에게 몸통 부위가 합 패배 시 다음 턴에 몸통 부위가 피해량 증가 1, 취약 1 얻음 (턴 당 1회)
   źródło: Bufs-a1c8p3.json :: dataList[id=LastingHongwonWill_LowMorale].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Bind\n- When the Body Part loses a Clash against Hong Lu: the Body Part gains 1 Damage Up and 1 Fragile next turn (once per turn)
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2, Spętanie 1\n- Gdy Tułów przegra starcie z Hong Lu, zyskuje na następną turę Wzrost Obrażeń 1, Podatność 1 (1 raz na turę)
690. [Status [LastingHongwonWill_Panic] — nazwa] 계승된 홍원의 뜻
   źródło: Bufs-a1c8p3.json :: dataList[id=LastingHongwonWill_Panic].name
   kontekst: identyfikator statusu w tekstach: `[LastingHongwonWill_Panic]`
   (powtórzenie elementu 688 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Status [LastingHongwonWill_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 속박 2 얻음\n- 홍루에게 몸통 부위가 합 패배 시 다음 턴에 몸통 부위가 피해량 증가 2, 취약 2 얻음 (턴 당 1회)
   źródło: Bufs-a1c8p3.json :: dataList[id=LastingHongwonWill_Panic].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up and 2 Bind\n- When the Body Part loses a Clash against Hong Lu: the Body Part gains 2 Damage Up and 2 Fragile next turn (once per turn)
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Spętanie 2\n- Gdy Tułów przegra starcie z Hong Lu, zyskuje na następną turę Wzrost Obrażeń 2, Podatność 2 (1 raz na turę)
692. [Status [LongLastingHongwonWill_LowMorale] — nazwa] 유구히 계승될 홍원의 뜻
   źródło: Bufs-a1c8p3.json :: dataList[id=LongLastingHongwonWill_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[LongLastingHongwonWill_LowMorale]`
   limit: do 60 znaków
   EN: Infinitely Bequeathing Will of Hongyuan
   PL: Wola Hongyuan Dziedziczona po Wieki
693. [Status [LongLastingHongwonWill_LowMorale] — opis] - 사기저하\n- 공격 위력 증가 2, 취약 1 얻음\n- 자신이 생성한 유닛이 방어 레벨 감소 3 얻음\n- 가하는 피해량 20% 증가. 가마 부위의 체력이 0이면, 대신 가하는 피해량 10% 감소
   źródło: Bufs-a1c8p3.json :: dataList[id=LongLastingHongwonWill_LowMorale].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Fragile\n- Units generated by this unit gain 3 Defense Level Down\n- Deal +20% damage. If the Palanquin Part's HP drops to 0, deal -10% damage instead
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2, Podatność 1\n- Jednostki stworzone przez tę postać zyskują Spadek Poziomu Obrony 3\n- Zadawane obrażenia +20%. Jeśli HP części Lektyka wynosi 0, zamiast tego zadawane obrażenia -10%
694. [Status [LongLastingHongwonWill_Panic] — nazwa] 유구히 계승될 홍원의 뜻
   źródło: Bufs-a1c8p3.json :: dataList[id=LongLastingHongwonWill_Panic].name
   kontekst: identyfikator statusu w tekstach: `[LongLastingHongwonWill_Panic]`
   (powtórzenie elementu 692 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Status [LongLastingHongwonWill_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 취약 2 얻음\n- 자신이 생성한 유닛이 방어 레벨 감소 6 얻음\n- 가하는 피해량 30% 증가. 가마 부위의 체력이 0이면, 대신 가하는 피해량 15% 감소
   źródło: Bufs-a1c8p3.json :: dataList[id=LongLastingHongwonWill_Panic].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up and 2 Fragile\n- Units generated by this unit gain 6 Defense Level Down\n- Deal +30% damage. If the Palanquin Part's HP drops to 0, deal -15% damage instead
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Podatność 2\n- Jednostki stworzone przez tę postać zyskują Spadek Poziomu Obrony 6\n- Zadawane obrażenia +30%. Jeśli HP części Lektyka wynosi 0, zamiast tego zadawane obrażenia -15%
696. [Status [YisangParryGubo] — nazwa] 책임감
   źródło: Bufs-a1c8p3.json :: dataList[id=YisangParryGubo].name
   kontekst: identyfikator statusu w tekstach: `[YisangParryGubo]`
   limit: do 40 znaków
   EN: Responsibility
   PL: Poczucie Odpowiedzialności
697. [Status [YisangParryGubo] — opis] 구보와 합을 진행할 때, 합 위력 +2
   źródło: Bufs-a1c8p3.json :: dataList[id=YisangParryGubo].desc
   limit: do 120 znaków
   EN: In Clashes against Gubo, Clash Power +2
   PL: W starciu z Gubo siła starcia +2
698. [Status [HongluParryGahwan] — nazwa] 마주하려는 의지
   źródło: Bufs-a1c8p3.json :: dataList[id=HongluParryGahwan].name
   kontekst: identyfikator statusu w tekstach: `[HongluParryGahwan]`
   limit: do 40 znaków
   EN: The Will to Confront
   PL: Wola Stawienia Czoła
699. [Status [HongluParryGahwan] — opis] 가환과 합을 진행할 때, 합 위력 +2
   źródło: Bufs-a1c8p3.json :: dataList[id=HongluParryGahwan].desc
   limit: do 120 znaków
   EN: In Clashes against Jia Huan, Clash Power +2
   PL: W starciu z Jia Huanem siła starcia +2
700. [Status [GahwanEgoContempt] — nazwa] 불안정 E.G.O 감응 - 경멸
   źródło: Bufs-a1c8p3.json :: dataList[id=GahwanEgoContempt].name
   kontekst: identyfikator statusu w tekstach: `[GahwanEgoContempt]`
   limit: do 50 znaków
   EN: Volatile E.G.O Attunement - Contempt
   PL: Niestabilne Dostrojenie E.G.O - Pogarda
701. [Status [GahwanEgoContempt] — opis] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨 -7\n- 합 승리 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 감소, 방어 레벨 1 증가\n- 수치가 최대치면, 다음 턴에 보호 2를 얻고 수치 0으로 초기화
   źródło: Bufs-a1c8p3.json :: dataList[id=GahwanEgoContempt].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -7\n- On Clash Win, gain 1 Stack\n- Lose 1 Offense Level and gain 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Protection and reset the Stack to 0
   PL: - Sprzęt E.G.O wydobyty przez N Corp. Użytkownik ma predyspozycje, lecz mało doświadczenia i jeszcze nie przywykł.\n- Maks. wartość: 5\n- Poziom ataku i obrony -7\n- Po wygranym starciu wartość +1\n- Za każdy punkt wartości poziom ataku -1, poziom obrony +1\n- Przy maks. wartości zyskuje na następną turę Ochronę 2, a wartość wraca do 0
702. [Status [GuboEgoShooter] — nazwa] 불안정 E.G.O 감응 - 흉탄
   źródło: Bufs-a1c8p3.json :: dataList[id=GuboEgoShooter].name
   kontekst: identyfikator statusu w tekstach: `[GuboEgoShooter]`
   limit: do 60 znaków
   EN: Volatile E.G.O Attunement - Fell Bullet
   PL: Niestabilne Dostrojenie E.G.O - Złowieszcza Kula
703. [Status [GuboEgoShooter] — opis] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨  -2\n- 합 패배 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 증가, 방어 레벨 1 감소\n- 수치가 최대치면, 다음 턴에 피해량 증가 2를 얻고 수치 0으로 초기화
   źródło: Bufs-a1c8p3.json :: dataList[id=GuboEgoShooter].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -2\n- On Clash Lose, gain 1 Stack\n- Gain 1 Offense Level and lose 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Damage Up and reset the Stack to 0
   PL: - Sprzęt E.G.O wydobyty przez N Corp. Użytkownik ma predyspozycje, lecz mało doświadczenia i jeszcze nie przywykł.\n- Maks. wartość: 5\n- Poziom ataku i obrony -2\n- Po przegranym starciu wartość +1\n- Za każdy punkt wartości poziom ataku +1, poziom obrony -1\n- Przy maks. wartości zyskuje na następną turę Wzrost Obrażeń 2, a wartość wraca do 0
704. [Status [FellBulletMarkReplica] — nazwa] 징표
   źródło: Bufs-a1c8p3.json :: dataList[id=FellBulletMarkReplica].name
   kontekst: identyfikator statusu w tekstach: `[FellBulletMarkReplica]`
   limit: do 40 znaków
   EN: Stigmatized
   PL: Piętno
705. [Status [FellBulletMarkReplica] — opis] - 구보의 표적이 됨\n- 턴 종료시 제거됨
   źródło: Bufs-a1c8p3.json :: dataList[id=FellBulletMarkReplica].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Tageted by Gubo\n- Expires at Turn End
   PL: - Cel Gubo\n- Znika na koniec tury
706. [Status [Honglu_Xi_Mirror] — nazwa] 기쁨
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi_Mirror].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Xi_Mirror]`
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Status [Honglu_Xi_Mirror] — opis] - 합 위력 +1\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Xi_Mirror].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power +1\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Siła starcia +1\n- W tej fazie 1 raz nie wpada w stan Baoyu. W starciu z umiejętnością wprawiającą w stan Baoyu siła starcia +5; po wygraniu z nią starcia nie wpada w stan Baoyu, wychodzi z przełamania, Poczytalność Jia Mu -10, nakłada na Jia Mu Podatność 2\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
708. [Status [Honglu_Le_Mirror] — nazwa] 기쁨, 즐거움
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Le_Mirror].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Le_Mirror]`
   (powtórzenie elementu 674 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Status [Honglu_Le_Mirror] — opis] - 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Le_Mirror].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
710. [Status [Honglu_Ai_Mirror] — nazwa] 기쁨, 즐거움, 슬픔
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Ai_Mirror].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Ai_Mirror]`
   (powtórzenie elementu 676 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Status [Honglu_Ai_Mirror] — opis] - 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Ai_Mirror].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa +3\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
712. [Status [Honglu_Nu_Mirror] — nazwa] 기쁨, 즐거움, 슬픔, 분노
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Nu_Mirror].name
   kontekst: identyfikator statusu w tekstach: `[Honglu_Nu_Mirror]`
   (powtórzenie elementu 678 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Status [Honglu_Nu_Mirror] — opis] - 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: Bufs-a1c8p3.json :: dataList[id=Honglu_Nu_Mirror].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa +5\n- Na początku każdej tury wszyscy sojusznicy (wliczając siebie) odzyskują 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Obrażenia rosną o 30% procentu HP utraconego łącznie w tej walce (maks. 100%)\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych

## Statusy i efekty bojowe — Bufs-a1c9114
- plik gry: `Bufs-a1c9114.json`

714. [Status [A1c971a] — nazwa] 끓어오르는 분노
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971a].name
   kontekst: identyfikator statusu w tekstach: `[A1c971a]`
   limit: do 40 znaków
   EN: Boiling Wrath
   PL: Wrzący Gniew
715. [Status [A1c971a] — opis] 매 턴 시작 시, 턴 수만큼 화상을 얻음.
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971a].desc
   limit: do 120 znaków
   EN: Every Turn Start: gain Burn equal to Turn Count
   PL: Na początku każdej tury zyskuje Oparzenie równe liczbie tur.
716. [Status [A1c971b] — nazwa] 퍼져나가는 우울
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971b].name
   kontekst: identyfikator statusu w tekstach: `[A1c971b]`
   limit: do 40 znaków
   EN: Propagating Gloom
   PL: Rozlewające się Przygnębienie
717. [Status [A1c971b] — opis] 턴 종료 시, 수치가 1이라면 체력이 가장 적은 적에게 자신의 현재 체력만큼 피해를 입히고 사망함\n턴 종료 시, 1 감소
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971b].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: at 1 Stack, inflict damage equal to this unit's current HP against the enemy with the least HP, then die\nReduced by 1 at Turn End
   PL: Jeśli na koniec tury wartość wynosi 1, zadaje wrogowi z najniższym HP obrażenia równe własnemu aktualnemu HP i ginie\nNa koniec tury wartość -1
718. [Status [A1c971c] — nazwa] 계속되는 탐식
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971c].name
   kontekst: identyfikator statusu w tekstach: `[A1c971c]`
   limit: do 40 znaków
   EN: Perpetuating Gluttony
   PL: Nieustające Obżarstwo
719. [Status [A1c971c] — opis] 턴 시작 시, 진행된 턴 수 2당 체력 회복량 증가 1 얻음 (최대 5)\n턴 시작 시, 회복한 체력량 10당 피해량 증가 1, 합 위력 증가 1 얻음 (최대 5)\n\n회복한 체력량: {0}
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971c].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Turn Start: gain 1 HP heal boost every 2 turns (max 5)\nTurn Start: gain 1 Damage Up and 1 Clash Power Up for every 10 HP healed (max 5)\n\nHP Healed: {0}
   PL: Na początku tury co 2 minione tury zyskuje Wzmocnienie Leczenia HP 1 (maks. 5)\nNa początku tury za 10 pkt odzyskanego HP zyskuje Wzrost Obrażeń 1 i Wzrost Siły Starcia 1 (maks. 5)\n\nUleczone HP: {0}
720. [Status [A1c971d] — nazwa] 뱉어내는 호흡
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971d].name
   kontekst: identyfikator statusu w tekstach: `[A1c971d]`
   limit: do 40 znaków
   EN: Gasping Breath
   PL: Wyrzucany Oddech
721. [Status [A1c971d] — opis] 호흡을 얻을 때, 호흡 추가 3 얻음 혹은 호흡 횟수 추가 2 증가
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971d].desc
   limit: do 120 znaków
   EN: When gaining Poise, gain 3 additional Poise or +2 additional Poise Count
   PL: Przy zyskiwaniu Oddechu zyskuje dodatkowo Oddech 3 lub licznik Oddechu rośnie o dodatkowe 2
722. [Status [A1c971e] — nazwa] 상처속의 상처
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971e].name
   kontekst: identyfikator statusu w tekstach: `[A1c971e]`
   limit: do 40 znaków
   EN: Wounded Wound
   PL: Rana w Ranie
723. [Status [A1c971e] — opis] 적중시, 출혈 추가 2 부여 혹은 출혈 횟수 추가 1 증가
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971e].desc
   limit: do 120 znaków
   EN: On Hit, inflict 2 additional Bleed or +1 additional Bleed Count
   PL: Przy trafieniu dodatkowo nakłada Krwawienie 2 lub zwiększa licznik Krwawienia o dodatkowe 1
724. [Status [A1c971f] — nazwa] 게으른 나태
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971f].name
   kontekst: identyfikator statusu w tekstach: `[A1c971f]`
   limit: do 40 znaków
   EN: Lazy Sloth
   PL: Leniwe Lenistwo
725. [Status [A1c971f] — opis] 턴 종료 시 1 감소.\n0이 되면, EX클리어 실패.
   źródło: Bufs-a1c9114.json :: dataList[id=A1c971f].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduced by 1 at Turn End.\nFails Extra Condition at 0
   PL: Na koniec tury wartość -1.\nGdy spadnie do 0, ukończenie EX się nie powiedzie.

## Statusy i efekty bojowe — Bufs-a1c9116
- plik gry: `Bufs-a1c9116.json`

726. [Status [BurstAgility] — nazwa] 주살【신속】
   źródło: Bufs-a1c9116.json :: dataList[id=BurstAgility].name
   kontekst: identyfikator statusu w tekstach: `[BurstAgility]`
   limit: do 40 znaków
   EN: Deathrite【Haste】
   PL: Wyrok [Pęd]
727. [Status [BurstAgility] — opis] - 기본값 : 3\n- 속도가 10 이상인 대상에게 공격 스킬로 피격되어 파열이 발동될 때 1 감소, 자신의 파열 횟수 1 증가\n- 수치가 0이 될 때, (파열 위력) 만큼 탐식 속성 피해를 받고 소멸\n※ 이 효과는 갱신되지 않음
   źródło: Bufs-a1c9116.json :: dataList[id=BurstAgility].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- When getting Rupture triggered by getting hit by an Attack Skill from a target with 10+ Speed, lose 1 Stack and gain +1 Rupture Count\n- At 0 Stack, take Gluttony damage equal to Rupture Potency on self; then, this effect expires\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 3\n- Po przyjęciu ciosu umiejętnością ataku od celu o szybkości co najmniej 10, gdy zostaje wywołane Rozerwanie, maleje o 1, a licznik Rozerwania na sobie rośnie o 1\n- Gdy wartość spadnie do 0, otrzymuje obrażenia od Obżarstwa równe (moc Rozerwania) i efekt znika\n※ Efekt się nie odnawia
728. [Status [BurstAgility] — podsumowanie] 조건 만족시, 탐식 추가 피해 입힘
   źródło: Bufs-a1c9116.json :: dataList[id=BurstAgility].summary
   limit: do 120 znaków
   EN: If conditions are met: inflict Gluttony bonus damage
   PL: Po spełnieniu warunku zadaje dodatkowe obrażenia od Obżarstwa
729. [Status [LegStrength] — nazwa] 각력【묘】
   źródło: Bufs-a1c9116.json :: dataList[id=LegStrength].name
   kontekst: identyfikator statusu w tekstach: `[LegStrength]`
   limit: do 40 znaków
   EN: Strider【Mao】
   PL: Siła Nóg [Mao]
730. [Status [LegStrength] — opis] 최댓값: 3\n턴 종료 시 다음 턴에 신속을 5 얻음\n턴 종료 시 1 감소
   źródło: Bufs-a1c9116.json :: dataList[id=LegStrength].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\nTurn End: gain 5 Haste next turn\nReduced by 1 at Turn End
   PL: Maks. wartość: 3\nNa koniec tury zyskuje na następną turę Przyspieszenie 5\nNa koniec tury wartość -1
731. [Status [LegStrength] — podsumowanie] 조건 만족시, 탐식 추가 피해 입힘
   źródło: Bufs-a1c9116.json :: dataList[id=LegStrength].summary
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Status [DarkBeast_LowMorale] — nazwa] 암수
   źródło: Bufs-a1c9116.json :: dataList[id=DarkBeast_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DarkBeast_LowMorale]`
   limit: do 40 znaków
   EN: Deception
   PL: Podstęp
733. [Status [DarkBeast_LowMorale] — opis] - 사기 저하\n- 자신의 속도가 대상보다 빠르거나 일방 공격을 할 경우, 대상에게 피해량 +10%
   źródło: Bufs-a1c9116.json :: dataList[id=DarkBeast_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit's Speed is faster than the target's or when using an Unopposed Attack, deal +10% damage against the target
   PL: - Niskie morale\n- Jeśli jest szybsza od celu lub atakuje jednostronnie, obrażenia zadawane celowi +10%
734. [Status [DarkBeast_Panic] — nazwa] 암수
   źródło: Bufs-a1c9116.json :: dataList[id=DarkBeast_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DarkBeast_Panic]`
   (powtórzenie elementu 732 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Status [DarkBeast_Panic] — opis] - 패닉\n- 자신의 속도가 대상보다 빠르거나 일방 공격을 할 경우, 대상에게 피해량 +20%, 자신의 속도가 대상보다 빠르면, 받는 피해량 -20%
   źródło: Bufs-a1c9116.json :: dataList[id=DarkBeast_Panic].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- If this unit's Speed is faster than the target's or when using an Unopposed Attack, deal +20% damage against the target; if this unit's Speed is faster than the target's, take -20% damage
   PL: - Panika\n- Jeśli jest szybsza od celu lub atakuje jednostronnie, obrażenia zadawane celowi +20%; jeśli jest szybsza od celu, otrzymywane obrażenia -20%
736. [Status [RepressedMurderousIntend] — nazwa] 억눌린 살기
   źródło: Bufs-a1c9116.json :: dataList[id=RepressedMurderousIntend].name
   kontekst: identyfikator statusu w tekstach: `[RepressedMurderousIntend]`
   limit: do 40 znaków
   EN: Repressed Bloodthirst
   PL: Tłumiona Żądza Krwi
737. [Status [RepressedMurderousIntend] — opis] 기본 공격 레벨 -10, 기본 방어 레벨 -10
   źródło: Bufs-a1c9116.json :: dataList[id=RepressedMurderousIntend].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -10\nBase Defense Level -10
   PL: Bazowy poziom ataku -10, bazowy poziom obrony -10
738. [Status [WeighedMurderousIntend] — nazwa] 짓눌린 살기
   źródło: Bufs-a1c9116.json :: dataList[id=WeighedMurderousIntend].name
   kontekst: identyfikator statusu w tekstach: `[WeighedMurderousIntend]`
   limit: do 40 znaków
   EN: Crushed Bloodthirst
   PL: Zdławiona Żądza Krwi
739. [Status [WeighedMurderousIntend] — opis] 기본 공격 레벨 -25, 기본 방어 레벨 -25
   źródło: Bufs-a1c9116.json :: dataList[id=WeighedMurderousIntend].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -25\nBase Defense Level -25
   PL: Bazowy poziom ataku -25, bazowy poziom obrony -25
740. [Status [MiddleFingerBook] — nazwa] 중지의 복수 대상
   źródło: Bufs-a1c9116.json :: dataList[id=MiddleFingerBook].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerBook]`
   limit: do 40 znaków
   EN: The Middle's Vendetta Mark
   PL: Cel Odwetu Środkowego Palca
741. [Status [MiddleFingerBook] — opis] 최댓값 : 10\n중지 소속에게 공격당할 때, 받는 피해량 +3% (최대 30%)
   źródło: Bufs-a1c9116.json :: dataList[id=MiddleFingerBook].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 10\nWhen attacked by The Middle, take +3% damage per Stack (max 30%)
   PL: Maks. wartość: 10\nOtrzymywane obrażenia od ataków członków Środkowego Palca +3% (maks. 30%)
742. [Status [Persistent] — nazwa] 끈질김
   źródło: Bufs-a1c9116.json :: dataList[id=Persistent].name
   kontekst: identyfikator statusu w tekstach: `[Persistent]`
   limit: do 40 znaków
   EN: Persistence
   PL: Nieustępliwość
743. [Status [Persistent] — opis] 최댓값 : 4\n체력이 0이 되는 피해를 받으면, 80% 확률로 해당 피해를 받지 않고, 체력을 60 회복, 흐트러짐 해제하고 이 버프 소멸\n\n아래 상황에서는 사망 방지 및 회복 효과가 발동하지 않음\n- 피격 시 코인 피해량이 자신의 최대 체력을 초과\n- 체력 회복 감소 효과를 보유\n턴 종료시 수치 1 감소
   źródło: Bufs-a1c9116.json :: dataList[id=Persistent].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 4\nWhen taking lethal damage, 80% chance to not take that damage, heal 60 HP, recover from Stagger, and lose this effect\n\nThe above effects do not activate under the following conditions:\n- When the Coin damage taken exceeds this unit's max HP\n- When this unit has the HP Healing Down effect\nReduced by 1 at Turn End
   PL: Maks. wartość: 4\nPo obrażeniach sprowadzających HP do 0 z szansą 80% nie otrzymuje ich, odzyskuje 60 pkt HP, wychodzi z przełamania, a wzmocnienie znika\n\nOchrona przed śmiercią i leczenie nie działają, gdy\n- obrażenia monety przekraczają maks. HP\n- ma efekt Osłabienie Leczenia HP\nNa koniec tury wartość -1
744. [Status [BackstreetsNight_LowMorale] — nazwa] 뒷골목의 밤
   źródło: Bufs-a1c9116.json :: dataList[id=BackstreetsNight_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BackstreetsNight_LowMorale]`
   limit: do 40 znaków
   EN: Night in the Backstreets
   PL: Noc w Zaułkach
745. [Status [BackstreetsNight_LowMorale] — opis] - 사기 저하\n- 턴 시작시 공격 위력 증가 1, 체력 회복 증가 1, 취약 1을 얻음
   źródło: Bufs-a1c9116.json :: dataList[id=BackstreetsNight_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: gain 1 Attack Power Up, 1 HP Healing Boost, and 1 Fragile
   PL: - Niskie morale\n- Początek tury: Wzrost Mocy Ataku 1, Wzmocnienie Leczenia HP 1, Podatność 1
746. [Status [BackstreetsNight_Panic] — nazwa] 뒷골목의 밤
   źródło: Bufs-a1c9116.json :: dataList[id=BackstreetsNight_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BackstreetsNight_Panic]`
   (powtórzenie elementu 744 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Status [BackstreetsNight_Panic] — opis] - 패닉\n- 턴 시작시 공격 위력 증가 2, 체력 회복 증가 2, 취약 1을 얻음
   źródło: Bufs-a1c9116.json :: dataList[id=BackstreetsNight_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: gain 2 Attack Power Up, 2 HP Healing Boost, and 1 Fragile
   PL: - Panika\n- Początek tury: Wzrost Mocy Ataku 2, Wzmocnienie Leczenia HP 2, Podatność 1
748. [Status [SweeperA] — nazwa] 제 1파
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperA].name
   kontekst: identyfikator statusu w tekstach: `[SweeperA]`
   limit: do 40 znaków
   EN: The First Wave
   PL: Pierwsza Fala
749. [Status [SweeperA] — opis] {0}턴 후 제 1파 종료
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperA].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The first wave ends after {0} turn(s)
   PL: Pierwsza fala kończy się za (w turach): {0}
750. [Status [SweeperB] — nazwa] 제 2파
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperB].name
   kontekst: identyfikator statusu w tekstach: `[SweeperB]`
   limit: do 40 znaków
   EN: The Second Wave
   PL: Druga Fala
751. [Status [SweeperB] — opis] {0}턴 후 제 2파 종료
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperB].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The second wave ends after {0} turn(s)
   PL: Druga fala kończy się za (w turach): {0}
752. [Status [SweeperC] — nazwa] 제 3파
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperC].name
   kontekst: identyfikator statusu w tekstach: `[SweeperC]`
   limit: do 40 znaków
   EN: The Third Wave
   PL: Trzecia Fala
753. [Status [SweeperC] — opis] {0}턴 후 제 3파 종료
   źródło: Bufs-a1c9116.json :: dataList[id=SweeperC].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The third wave ends after {0} turn(s)
   PL: Trzecia fala kończy się za (w turach): {0}

## Statusy i efekty bojowe — Bufs-a1c951
- plik gry: `Bufs-a1c951.json`

754. [Status [AaCeSeBa] — nazwa] 호!호!호!
   źródło: Bufs-a1c951.json :: dataList[id=AaCeSeBa].name
   kontekst: identyfikator statusu w tekstach: `[AaCeSeBa]`
   limit: do 40 znaków
   EN: HO! HO! HO!
   PL: Ho! Ho! Ho!
755. [Status [AaCeSeBa] — opis] 턴 종료 시 {1}만큼 다음 턴에 자신의 호흡 횟수를 증가.\n충전 횟수가 0이되면, 제거됨.
   źródło: Bufs-a1c951.json :: dataList[id=AaCeSeBa].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, \n
   EN: Turn End: Gain {1} Poise Count next turn.\nExpires at 0 Charge Count.
   PL: Na koniec tury zwiększa na następną turę licznik Oddechu o {1}.\nGdy licznik Ładunku spadnie do 0, efekt znika.
756. [Status [AaCeSeBb] — nazwa] 선물로 만들어주마
   źródło: Bufs-a1c951.json :: dataList[id=AaCeSeBb].name
   kontekst: identyfikator statusu w tekstach: `[AaCeSeBb]`
   limit: do 40 znaków
   EN: I'll Gift-wrap You
   PL: Zapakuję cię w prezent!
757. [Status [AaCeSeBb] — opis] 매 턴마다 호흡 3을 얻음.\n턴 종료시 피해를 입힌 공격 스킬당 정신력 3 회복
   źródło: Bufs-a1c951.json :: dataList[id=AaCeSeBb].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 3 Poise every turn.\nTurn End: Heal 3 SP for every Attack Skill that dealt damage
   PL: Co turę zyskuje Oddech 3.\nNa koniec tury odzyskuje 3 pkt Poczytalności za każdą umiejętność ataku z obrażeniami

## Statusy i efekty bojowe — Bufs-a1c971
- plik gry: `Bufs-a1c971.json`

758. [Status [Bloodthirst] — nazwa] 피갈망
   źródło: Bufs-a1c971.json :: dataList[id=Bloodthirst].name
   kontekst: identyfikator statusu w tekstach: `[Bloodthirst]`
   limit: do 40 znaków
   EN: Yearning for Blood
   PL: Głód Krwi
759. [Status [Bloodthirst] — opis] - 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: Bufs-a1c971.json :: dataList[id=Bloodthirst].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -35\n- Base Defense Level -35
   PL: - Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
760. [Status [ObservedPerson] — nazwa] 피관찰자
   źródło: Bufs-a1c971.json :: dataList[id=ObservedPerson].name
   kontekst: identyfikator statusu w tekstach: `[ObservedPerson]`
   limit: do 40 znaków
   EN: Subject of Observation
   PL: Obiekt Obserwacji
761. [Status [ObservedPerson] — opis] - 최대 30\n- 턴 시작 시, 3 증가 (획득한 다음 턴부터 적용)\n- 뒤틀린 호엔하임에게 공격 스킬 효과로 피해를 받거나 입힐 때마다 1 증가\n- (수치 x 4)%만큼 적에게 받는 피해량 증가\n- (수치 x 2)%만큼 가하는 피해량이 증가하는 대신 적중 시 입힌 피해량의 (수치 / 2)%만큼 체력 피해를 입음 (이 효과로 흐트러지지 않음)
   źródło: Bufs-a1c971.json :: dataList[id=ObservedPerson].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn Start: gain 3 Stack (starting from the turn after this unit gained this effect)\n- Gain 1 Stack every time this unit takes or deals damage with an Attack Skill effect against Distorted Hohenheim\n- Take +(Stack x 4)% damage from enemies\n- Deal +(Stack x 2)% damage, but On Hit, take (Stack / 2)% of the damage dealt as HP damage (cannot be Staggered from this effect)
   PL: - Maks. 30\n- Na początku tury +3 (od tury po zdobyciu)\n- +1 za każde otrzymanie lub zadanie obrażeń efektem umiejętności ataku w walce ze Zniekształconym Hohenheimem\n- Obrażenia otrzymywane od wrogów +(wartość x 4)%\n- Zadawane obrażenia +(wartość x 2)%, ale przy trafieniu traci HP równe (wartość / 2)% zadanych obrażeń (ten efekt nie wywołuje przełamania)
762. [Status [BloodthirstHard] — nazwa] 피갈망
   źródło: Bufs-a1c971.json :: dataList[id=BloodthirstHard].name
   kontekst: identyfikator statusu w tekstach: `[BloodthirstHard]`
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Status [BloodthirstHard] — opis] - 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: Bufs-a1c971.json :: dataList[id=BloodthirstHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -25\n- Base Defense Level -25
   PL: - Bazowy poziom ataku -25\n- Bazowy poziom obrony -25

## Statusy i efekty bojowe — Bufs-a1c9p1
- plik gry: `Bufs-a1c9p1.json`

764. [Status [MuscleContraction] — nazwa] 근섬유의 기계적 수축과 이완
   źródło: Bufs-a1c9p1.json :: dataList[id=MuscleContraction].name
   kontekst: identyfikator statusu w tekstach: `[MuscleContraction]`
   limit: do 40 znaków
   EN: Automated Myofiber Activity
   PL: Mechaniczne Skurcze i Rozkurcze Włókien
765. [Status [MuscleContraction] — opis] 최댓값: 2\n수치 당 피해량 +15%\n수치가 2일경우, 전투 시작 시 자신이 사용하는 공격 스킬의 모든 코인이 파괴 불가 코인으로 변경됨.\n공격 종료 시 버프 소멸
   źródło: Bufs-a1c9p1.json :: dataList[id=MuscleContraction].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Deal +15% damage per Stack\n- Combat Start: At 2 Stacks, convert all Coins of this unit's Attack Skills into Unbreakable Coins.\n- Attack End: Lose this effect
   PL: Maks. wartość: 2\nObrażenia +15% za każdy punkt wartości\nPrzy wartości 2 na początku walki wszystkie monety własnych umiejętności ataku stają się Niezniszczalnymi Monetami.\nWzmocnienie znika po ataku
766. [Status [DuelEdge] — nazwa] 결투 고조
   źródło: Bufs-a1c9p1.json :: dataList[id=DuelEdge].name
   kontekst: identyfikator statusu w tekstach: `[DuelEdge]`
   limit: do 40 znaków
   EN: The Duel Escalates
   PL: Wzmagający się Pojedynek
767. [Status [DuelEdge] — opis] - 최댓값: 20\n- '엄지 제자 - 루치오'와 합을 진행할 시 '엄지 제자 - 루치오'의 스킬 위력과 피해량 증가\n- 매 턴마다 '엄지 제자 - 루치오'와 합을 하지 않으면 턴 종료 시 소멸
   źródło: Bufs-a1c9p1.json :: dataList[id=DuelEdge].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- 'The Thumb Apprentice - Lucio' gains Skill Power and deals more damage with every Clash with this unit\n- Expires at Turn End if this unit did not Clash with 'The Thumb Apprentice - Lucio' this turn
   PL: - Maks. wartość: 20\n- W starciu z ‘Uczniem Kciuka - Lucio’ moc jego umiejętności i obrażenia rosną\n- Jeśli w danej turze nie ma starcia z ‘Uczniem Kciuka - Lucio’, znika na koniec tury
768. [Status [HostageCharon] — nazwa] 인질극
   źródło: Bufs-a1c9p1.json :: dataList[id=HostageCharon].name
   kontekst: identyfikator statusu w tekstach: `[HostageCharon]`
   limit: do 40 znaków
   EN: Hostage Situation
   PL: Sytuacja Zakładnicza
769. [Status [HostageCharon] — opis] - '엄지 제자 - 루치오'와 합을 진행할 시 합 위력 -1\n- '엄지 제자 - 루치오'에게 가하는 피해량 -20%
   źródło: Bufs-a1c9p1.json :: dataList[id=HostageCharon].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Clashing with 'The Thumb Apprentice - Lucio', Clash Power -1\n- Deal -20% damage to 'The Thumb Apprentice - Lucio'
   PL: - W starciu z ‘Uczniem Kciuka - Lucio’ siła starcia -1\n- Obrażenia zadawane ‘Uczniowi Kciuka - Lucio’ -20%
770. [Status [SeveredTendon] — nazwa] 힘줄 절단
   źródło: Bufs-a1c9p1.json :: dataList[id=SeveredTendon].name
   kontekst: identyfikator statusu w tekstach: `[SeveredTendon]`
   limit: do 40 znaków
   EN: Severed Tendon
   PL: Przecięte Ścięgno
771. [Status [SeveredTendon] — opis] - 최댓값 3\n- 수치 1당 기본 공격 스킬의 기본 위력 -1\n- 턴 종료 시 1 감소
   źródło: Bufs-a1c9p1.json :: dataList[id=SeveredTendon].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Base Attack Skill Base Power -1 for every Stack\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości moc bazowa podstawowych umiejętności ataku -1\n- Na koniec tury wartość -1
772. [Status [HowDareYouApple] — nazwa] 감히…!
   źródło: Bufs-a1c9p1.json :: dataList[id=HowDareYouApple].name
   kontekst: identyfikator statusu w tekstach: `[HowDareYouApple]`
   limit: do 40 znaków
   EN: The Audacity...!
   PL: Jak śmiesz…!
773. [Status [HowDareYouApple] — opis] - 최댓값: 4\n- 수치당 피해량 +20%\n- 특정 스킬 사용시 소모됨
   źródło: Bufs-a1c9p1.json :: dataList[id=HowDareYouApple].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Deal +20% damage for every Stack\n- Consumed when using certain Skills
   PL: - Maks. wartość: 4\n- Obrażenia +20% za każdy punkt wartości\n- Zużywa się przy użyciu określonych umiejętności
774. [Status [RapidGrowthApple] — nazwa] 급한 성장
   źródło: Bufs-a1c9p1.json :: dataList[id=RapidGrowthApple].name
   kontekst: identyfikator statusu w tekstach: `[RapidGrowthApple]`
   limit: do 40 znaków
   EN: Rapid Growth
   PL: Gwałtowny Wzrost
775. [Status [RapidGrowthApple] — opis] - 최댓값: 3\n- 수치당 부위의 방어 레벨 1 감소 (최소 방어 레벨 1)\n- 팔 부위 전부 파괴 시 소멸
   źródło: Bufs-a1c9p1.json :: dataList[id=RapidGrowthApple].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Lose 1 Defense Level for every Stack; minimum Defense Level due to this effect: 1\n- Lose this effect when all Arms are broken
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości poziom obrony części -1 (min. 1)\n- Znika po zniszczeniu wszystkich części Ramię
776. [Status [HumanFleshTheRings] — nazwa] 생체 재료
   źródło: Bufs-a1c9p1.json :: dataList[id=HumanFleshTheRings].name
   kontekst: identyfikator statusu w tekstach: `[HumanFleshTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient
   PL: Materiał z Ciała
777. [Status [HumanFleshTheRings] — opis] - 최댓값: 2\n- 특수 충전 (위력 고정)
   źródło: Bufs-a1c9p1.json :: dataList[id=HumanFleshTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 2\n- Specjalny Ładunek (stała moc)
778. [Status [BoneBladeTheRings] — nazwa] 작품명: 파시아
   źródło: Bufs-a1c9p1.json :: dataList[id=BoneBladeTheRings].name
   kontekst: identyfikator statusu w tekstach: `[BoneBladeTheRings]`
   limit: do 40 znaków
   EN: Artwork: Fascia
   PL: Tytuł Dzieła: Fascia
779. [Status [BoneBladeTheRings] — opis] - 턴 시작 시, 기본 위력 증가 4 얻음\n- 공격 스킬로 출혈 부여 시, 출혈 위력 2 추가 부여
   źródło: Bufs-a1c9p1.json :: dataList[id=BoneBladeTheRings].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Base Power Up\n- When inflicting Bleed with Attack Skills, inflict additional 2 Bleed Potency
   PL: - Na początku tury zyskuje Wzrost Mocy Bazowej 4\n- Przy nakładaniu Krwawienia umiejętnością ataku dodatkowo nakłada Krwawienie 2
780. [Status [UnsteadyTheRings] — nazwa] 심하게 울리는 갑주
   źródło: Bufs-a1c9p1.json :: dataList[id=UnsteadyTheRings].name
   kontekst: identyfikator statusu w tekstach: `[UnsteadyTheRings]`
   limit: do 40 znaków
   EN: Impact-rattled Armor
   PL: Mocno Rozedrgana Zbroja
781. [Status [UnsteadyTheRings] — opis] - 최댓값: 3\n- ‘억압당한 육체’ 사용 시 수치 1당, 최종 위력 10 감소\n- ‘억압당한 육체’ 공격 종료 후 수치가 3이면, 효과 소멸하고 다음 턴까지 흐트러짐 상태가 됨
   źródło: Bufs-a1c9p1.json :: dataList[id=UnsteadyTheRings].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When using 'Repressed Flesh', lose 10 Final Power for every Stack\n- At 3 Stacks after using 'Repressed Flesh', lose this effect and become Staggered until next turn
   PL: - Maks. wartość: 3\n- Przy użyciu ‘Stłamszonego ciała’ za każdy punkt wartości moc końcowa -10\n- Jeśli po ataku ‘Stłamszonym ciałem’ wartość wynosi 3, efekt znika i wpada w przełamanie do następnej tury
782. [Status [IronMaiden_LowMorale] — nazwa] 아이언 메이든
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[IronMaiden_LowMorale]`
   limit: do 40 znaków
   EN: Iron Maiden
   PL: Iron Maiden
783. [Status [IronMaiden_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 감소 1, 방어 레벨 증가 1 얻음
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Down and 1 Defense Level Up
   PL: - Niskie morale\n- Na początku tury zyskuje Spadek Poziomu Ataku 1, Wzrost Poziomu Obrony 1
784. [Status [IronMaiden_LowMorale] — podsumowanie] 턴 시작 시, 공격 레벨 감소 1, 방어 레벨 증가 1 얻음
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].summary
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Offense Level Down and 1 Defense Level Up
   PL: Na początku tury zyskuje Spadek Poziomu Ataku 1, Wzrost Poziomu Obrony 1
785. [Status [IronMaiden_Panic] — nazwa] 아이언 메이든
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_Panic].name
   kontekst: identyfikator statusu w tekstach: `[IronMaiden_Panic]`
   (powtórzenie elementu 782 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [Status [IronMaiden_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 감소 2, 방어 레벨 증가 2 얻음
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Offense Level Down and 2 Defense Level Up
   PL: - Panika\n- Na początku tury zyskuje Spadek Poziomu Ataku 2, Wzrost Poziomu Obrony 2
787. [Status [IronMaiden_Panic] — podsumowanie] 턴 시작 시, 공격 레벨 감소 2, 방어 레벨 증가 2 얻음
   źródło: Bufs-a1c9p1.json :: dataList[id=IronMaiden_Panic].summary
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Offense Level Down and 2 Defense Level Up
   PL: Na początku tury zyskuje Spadek Poziomu Ataku 2, Wzrost Poziomu Obrony 2
788. [Status [DicipleLittleFinger] — nazwa] 월하청도
   źródło: Bufs-a1c9p1.json :: dataList[id=DicipleLittleFinger].name
   kontekst: identyfikator statusu w tekstach: `[DicipleLittleFinger]`
   limit: do 40 znaków
   EN: Moonlit Azure Blade
   PL: Lazurowe Ostrze w Blasku Księżyca
789. [Status [DicipleLittleFinger] — opis] - 최댓값 : 50\n- 턴 시작시 수치 1당 보호막 5 얻음\n- 수치 1당 자신의 크리티컬 피해량 +1%\n- 피격 시 수치 1 감소
   źródło: Bufs-a1c9p1.json :: dataList[id=DicipleLittleFinger].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Turn Start: Gain 5 Shield for every Stack\n- +1% Damage on Critical Hit for every Stack\n- Lose 1 Stack when hit
   PL: - Maks. wartość: 50\n- Na początku tury za każdy punkt wartości zyskuje 5 pkt Tarczy\n- Obrażenia krytyczne +1% za każdy punkt wartości\n- Po przyjęciu ciosu wartość -1
790. [Status [RyoshuSlotPlusA1C9] — nazwa] 과거의 악취
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuSlotPlusA1C9]`
   limit: do 40 znaków
   EN: Stench of Times Past
   PL: Odór Przeszłości
791. [Status [RyoshuSlotPlusA1C9] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)\n- Nie może się wycofać
792. [Status [RyoshuSlotPlusA1C9] — podsumowanie] 거미집 소속 적에게 가하는 피해량 증가
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].summary
   limit: do 120 znaków
   EN: Deal more damage to The House of Spiders enemies
   PL: Obrażenia zadawane wrogom z Domu Pająków rosną
793. [Status [ObservationMoses] — nazwa] 관찰력
   źródło: Bufs-a1c9p1.json :: dataList[id=ObservationMoses].name
   kontekst: identyfikator statusu w tekstach: `[ObservationMoses]`
   limit: do 40 znaków
   EN: Keen Observation
   PL: Bystre Oko
794. [Status [ObservationMoses] — opis] - 매혹 대상이 되지 않음\n- 요정 부위에 가하는 피해량 +25%
   źródło: Bufs-a1c9p1.json :: dataList[id=ObservationMoses].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Cannot be targeted for Charmed\n- Deal +25% damage to Fairy
   PL: - Nie można jej oczarować\n- Obrażenia zadawane części Wróżka +25%
795. [Status [CalmAnalysisMoses] — nazwa] 차분한 분석
   źródło: Bufs-a1c9p1.json :: dataList[id=CalmAnalysisMoses].name
   kontekst: identyfikator statusu w tekstach: `[CalmAnalysisMoses]`
   limit: do 40 znaków
   EN: Untroubled Analysis
   PL: Spokojna Analiza
796. [Status [CalmAnalysisMoses] — opis] - 요정 초롱에게 가하는 피해량 +25%
   źródło: Bufs-a1c9p1.json :: dataList[id=CalmAnalysisMoses].desc
   limit: do 120 znaków
   EN: - Deal +25% damage to Faelantern
   PL: - Obrażenia zadawane Wróżkowej Latarni +25%
797. [Status [TeachersCommand] — nazwa] 엄지 아비의 명령
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersCommand].name
   kontekst: identyfikator statusu w tekstach: `[TeachersCommand]`
   limit: do 50 znaków
   EN: The Thumb Nursefather's Command
   PL: Rozkaz Ojca Kciuka
798. [Status [TeachersCommand] — opis] - 공격 레벨 5 감소
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersCommand].desc
   limit: do 120 znaków
   EN: - Lose 5 Offense Levels
   PL: - Poziom ataku -5
799. [Status [TeachersPet_LowMorale] — nazwa] 교본
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersPet_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[TeachersPet_LowMorale]`
   limit: do 40 znaków
   EN: Textbook
   PL: Podręcznik
800. [Status [TeachersPet_LowMorale] — opis] - 결투 고조를 보유한 적과 합 진행 시 합 위력 +1\n- 합 패배 시 다음 턴 취약 1 얻음 (턴당 1회)
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersPet_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power +1 when Clashing against targets with The Duel Escalates\n- Clash Lose: Gain 1 Fragile next turn (once per turn)
   PL: - W starciu z wrogiem z efektem Wzmagający się Pojedynek siła starcia +1\n- Po przegranym starciu zyskuje na następną turę Podatność 1 (1 raz na turę)
801. [Status [TeachersPet_Panic] — nazwa] 교본
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersPet_Panic].name
   kontekst: identyfikator statusu w tekstach: `[TeachersPet_Panic]`
   (powtórzenie elementu 799 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Status [TeachersPet_Panic] — opis] - 결투 고조를 보유한 적과 합 진행 시 합 위력 +2\n- 합 패배 시 다음 턴 취약 1 얻음 (턴당 1회)
   źródło: Bufs-a1c9p1.json :: dataList[id=TeachersPet_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power +2 when Clashing against targets with The Duel Escalates\n- Clash Lose: Gain 1 Fragile next turn (once per turn)
   PL: - W starciu z wrogiem z efektem Wzmagający się Pojedynek siła starcia +2\n- Po przegranym starciu zyskuje na następną turę Podatność 1 (1 raz na turę)
803. [Status [RyoshuStartA1C9] — nazwa] 되살아나는 희열
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuStartA1C9].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuStartA1C9]`
   limit: do 40 znaków
   EN: Rekindled Exhilaration
   PL: Odżywająca Ekstaza
804. [Status [RyoshuStartA1C9] — opis] - 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: Bufs-a1c9p1.json :: dataList[id=RyoshuStartA1C9].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)
805. [Status [BreathLoss_LowMorale] — nazwa] 흐트러진 숨
   źródło: Bufs-a1c9p1.json :: dataList[id=BreathLoss_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BreathLoss_LowMorale]`
   limit: do 40 znaków
   EN: Ragged Breath
   PL: Rwący się Oddech
806. [Status [BreathLoss_LowMorale] — opis] 턴 시작시 자신의 호흡 위력 3 감소
   źródło: Bufs-a1c9p1.json :: dataList[id=BreathLoss_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 3 Poise Potency
   PL: Na początku tury moc własnego Oddechu -3
807. [Status [BreathLoss_Panic] — nazwa] 흐트러진 숨
   źródło: Bufs-a1c9p1.json :: dataList[id=BreathLoss_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BreathLoss_Panic]`
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Status [BreathLoss_Panic] — opis] 턴 시작시 자신의 호흡 위력 5 감소
   źródło: Bufs-a1c9p1.json :: dataList[id=BreathLoss_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 5 Poise Potency
   PL: Na początku tury moc własnego Oddechu -5
809. [Status [IndexPrescriptTargetMarkToEnemy] — nazwa] 지령 표식
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptTargetMarkToEnemy].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptTargetMarkToEnemy]`
   limit: do 40 znaków
   EN: Mark of the Prescript
   PL: Znak Nakazu
810. [Status [IndexPrescriptTargetMarkToEnemy] — opis] - 조작 슬롯에 배치된 기본 공격 스킬 중 하나에 지령 표식이 새겨짐
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptTargetMarkToEnemy].desc
   limit: do 120 znaków
   EN: - Apply Mark of the Prescript to a Base Attack Skill on this unit's Dashboard
   PL: - Na jednej z podstawowych umiejętności ataku w panelu sterowania zostaje wyryty Znak Nakazu
811. [Status [IndexPrescriptTargetToEnemy] — nazwa] 지령 대상
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptTargetToEnemy].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptTargetToEnemy]`
   limit: do 40 znaków
   EN: The Prescript's Target
   PL: Cel Nakazu
812. [Status [IndexPrescriptTargetToEnemy] — opis] - 검지 소속에게 받는 피해 +10%\n- 검지 소속 인격 수와 상관없이 매 턴마다 하나의 대상에게만 적용됨
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptTargetToEnemy].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from The Index units\n- This effect is applied to a single target every turn regardless of the number of The Index units deployed
   PL: - Obrażenia otrzymywane od członków Wskaziciela +10%\n- Niezależnie od liczby Tożsamości Wskaziciela w każdej turze dotyczy tylko jednego celu
813. [Status [BlessingOfIndexPrescriptAlly] — nazwa] 지령의 가호
   źródło: Bufs-a1c9p1.json :: dataList[id=BlessingOfIndexPrescriptAlly].name
   kontekst: identyfikator statusu w tekstach: `[BlessingOfIndexPrescriptAlly]`
   limit: do 40 znaków
   EN: Grace of the Prescript
   PL: Błogosławieństwo Nakazu
814. [Status [BlessingOfIndexPrescriptAlly] — opis] - 수치 3당 공격 레벨 +1\n- 최대 9
   źródło: Bufs-a1c9p1.json :: dataList[id=BlessingOfIndexPrescriptAlly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1 for every 3 Stacks\n- Max Stack: 9
   PL: - Za każde 3 punkty wartości poziom ataku +1\n- Maks. 9
815. [Status [IndexPrescript_Base] — nazwa] 지령
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescript_Base].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescript_Base]`
   limit: do 40 znaków
   EN: Prescript
   PL: Nakaz
816. [Status [IndexPrescript_Base] — opis] - 특정 조건에 따라 지령[쪽지]가 주어짐
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescript_Base].desc
   limit: do 120 znaków
   EN: - Receive 'Prescript: [Paper Slip]' under specific conditions
   PL: - Pod określonymi warunkami otrzymuje Nakaz [Karteczka]
817. [Status [IndexPrescript_Base] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescript_Base].flavor
   limit: do 220 znaków
   EN: The Prescripts are delivered by many means, their medium determined with finality akin to divine prophecy. Those who receive them hold no power over how they arrive.
   PL: Nakazy docierają w rozmaitej postaci. W jakiej przyjdzie ci otrzymać Nakaz, nie wybierasz: zostaje to rozstrzygnięte za ciebie, jednostronnie, niczym w wyroczni.
818. [Status [IndexPrescriptFaust_0] — nazwa] 지령[쪽지] I
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptFaust_0]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] I
   PL: Nakaz [Karteczka] I
819. [Status [IndexPrescriptFaust_0] — opis] 지령 표식이 새겨진 스킬을 사용하거나 적중한다.\n\n- 턴 시작 시 지령의 가호가 0~2일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a Skill marked with Mark of the Prescript or hit a target with a marked Skill.\n\n- Turn Start: At 0~2 Grace of the Prescript, gain this effect \n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Użyj umiejętności ze Znakiem Nakazu lub traf nią.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 0-2\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
820. [Status [IndexPrescriptFaust_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Status [IndexPrescriptFaust_1] — nazwa] 지령[쪽지] II
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptFaust_1]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] II
   PL: Nakaz [Karteczka] II
822. [Status [IndexPrescriptFaust_1] — opis] 지령 표식이 새겨진 스킬이 적중한다.\n\n- 턴 시작 시 지령의 가호가 3~5일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with a Skill marked with Mark of the Prescript.\n\n- Turn Start: At 3~5 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf umiejętnością ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 3-5\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
823. [Status [IndexPrescriptFaust_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [Status [IndexPrescriptFaust_2] — nazwa] 지령[쪽지] III
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptFaust_2]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] III
   PL: Nakaz [Karteczka] III
825. [Status [IndexPrescriptFaust_2] — opis] E.G.O 각성 스킬 또는 지령 표식이 새겨진 ‘스킬 3’이 적중한다.\n\n- 턴 시작 시 지령의 가호가 6~8일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with E.G.O Awakening Skill or 'Skill 3' marked with Mark of the Prescript.\n\n- Turn Start: At 6~8 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Traf umiejętnością Przebudzenia E.G.O lub ‘Umiejętnością 3’ ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 6-8\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
826. [Status [IndexPrescriptFaust_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Status [IndexPrescriptFaust_3] — nazwa] 지령[쪽지] IV
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptFaust_3]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] IV
   PL: Nakaz [Karteczka] IV
828. [Status [IndexPrescriptFaust_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 지령의 가호가 9일 때 얻음
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: At 9 Grace of the Prescript, gain this effect
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 9
829. [Status [IndexPrescriptFaust_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
830. [Status [KarmaOfIndexAlly] — nazwa] 카르마
   źródło: Bufs-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].name
   kontekst: identyfikator statusu w tekstach: `[KarmaOfIndexAlly]`
   limit: do 40 znaków
   EN: Karmic Consequence
   PL: Karma
831. [Status [KarmaOfIndexAlly] — opis] - 턴 시작 시,\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: Bufs-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stacks\n· Gain 1 Fragile for every 20 Stacks\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Maks. 100
832. [Status [KarmaOfIndexAlly] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: Bufs-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].flavor
   limit: do 200 znaków
   EN: Receive the Prescript and undertake it. Its execution is etched as karma, drawn into a ceaseless cycle that circles back to the hand of its executor.
   PL: Przyjmujesz Nakaz i go wypełniasz. Staje się on karmą, która krąży, wraca i nieuchronnie się gromadzi.

## Statusy i efekty bojowe — Bufs-a1c9p2
- plik gry: `Bufs-a1c9p2.json`

833. [Status [IndexPrescriptTargetToPersonality] — nazwa] 검지의 지령 대상
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptTargetToPersonality]`
   limit: do 50 znaków
   EN: The Prescript's Target - The Index
   PL: Cel Nakazu - Wskaziciel
834. [Status [IndexPrescriptTargetToPersonality] — opis] 검지 소속 적에게 사용하는 스킬 위력 -2, 받는 피해량 +20%
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].desc
   limit: do 120 znaków
   EN: Skill Power -2 against and take +20% damage from The Index enemies
   PL: Moc umiejętności użytych przeciw wrogom ze Wskaziciela -2, otrzymywane obrażenia +20%
835. [Status [BlessingOfIndexPrescriptEnemy] — nazwa] 지령의 가호
   źródło: Bufs-a1c9p2.json :: dataList[id=BlessingOfIndexPrescriptEnemy].name
   kontekst: identyfikator statusu w tekstach: `[BlessingOfIndexPrescriptEnemy]`
   (powtórzenie elementu 813 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Status [BlessingOfIndexPrescriptEnemy] — opis] - 수치 3당 공격 레벨 +1\n- 최대 9
   źródło: Bufs-a1c9p2.json :: dataList[id=BlessingOfIndexPrescriptEnemy].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1 for every 3 Stack\n- Max Stack: 9
   PL: - Za każde 3 punkty wartości poziom ataku +1\n- Maks. 9
837. [Status [IndexPrescript_Base_2nd] — nazwa] 지령
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescript_Base_2nd]`
   (powtórzenie elementu 815 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Status [IndexPrescript_Base_2nd] — opis] 특정 조건에 따라 지령[단말기]가 주어짐
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].desc
   limit: do 120 znaków
   EN: Receive Prescript: [Device] under specific conditions
   PL: Pod określonymi warunkami otrzymuje Nakaz [Urządzenie]
839. [Status [IndexPrescript_Base_2nd] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Status [IndexPrescriptStudent_0] — nazwa] 지령[단말기] I
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptStudent_0]`
   limit: do 40 znaków
   EN: Prescript: [Device] I
   PL: Nakaz [Urządzenie] I
841. [Status [IndexPrescriptStudent_0] — opis] 지령 대상을 공격하여 적중한다.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf cel Nakazu.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
842. [Status [IndexPrescriptStudent_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Status [IndexPrescriptStudent_1] — nazwa] 지령[단말기] II
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptStudent_1]`
   limit: do 40 znaków
   EN: Prescript: [Device] II
   PL: Nakaz [Urządzenie] II
844. [Status [IndexPrescriptStudent_1] — opis] 지령 대상에게 첫 번째 슬롯에 장착된 스킬이 적중한다. 또는 무작위 상대를 처치한다.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a Prescript's Target with the Skill equipped in the first Slot, or eliminate a random target.\n\n- Turn Start: Gain this effect if this unit has Unlock - I\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf cel Nakazu umiejętnością z pierwszego slotu. Albo zabij losowego przeciwnika.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
845. [Status [IndexPrescriptStudent_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Status [IndexPrescriptStudent_2] — nazwa] 지령[단말기] III
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptStudent_2]`
   limit: do 40 znaków
   EN: Prescript: [Device] III
   PL: Nakaz [Urządzenie] III
847. [Status [IndexPrescriptStudent_2] — opis] 무작위 상대를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stagger or eliminate a random target.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Przełam lub zabij losowego przeciwnika.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
848. [Status [IndexPrescriptStudent_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Status [IndexPrescriptStudent_3] — nazwa] 지령[단말기] IV
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptStudent_3]`
   limit: do 40 znaków
   EN: Prescript: [Device] IV
   PL: Nakaz [Urządzenie] IV
850. [Status [IndexPrescriptStudent_3] — opis] 모든 방해물을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all obstacles before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich, którzy stoją na drodze. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
851. [Status [IndexPrescriptStudent_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Status [UnlockBuff_1] — nazwa] 해금 - I
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_1].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_1]`
   limit: do 40 znaków
   EN: Unlock - I
   PL: Odblokowanie - I
853. [Status [UnlockBuff_1] — opis] - 공격 레벨 +1, 방어 레벨 +1\n- 전투 종료 시, 정신력 15 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1, Defense Level +1\n- Combat End: Heal 15 SP
   PL: - Poziom ataku +1, poziom obrony +1\n- Na koniec walki odzyskuje 15 pkt Poczytalności
854. [Status [UnlockBuff_2] — nazwa] 해금 - II
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_2].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_2]`
   limit: do 40 znaków
   EN: Unlock - II
   PL: Odblokowanie - II
855. [Status [UnlockBuff_2] — opis] - 공격 레벨 +2, 방어 레벨 +2\n- 전투 종료 시, 정신력 30 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2, Defense Level +2\n- Combat End: Heal 30 SP
   PL: - Poziom ataku +2, poziom obrony +2\n- Na koniec walki odzyskuje 30 pkt Poczytalności
856. [Status [UnlockBuff_3] — nazwa] 해금 - III
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_3].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_3]`
   limit: do 40 znaków
   EN: Unlock - III
   PL: Odblokowanie - III
857. [Status [UnlockBuff_3] — opis] - 공격 레벨 +3, 방어 레벨 +3\n- 전투 종료 시, 정신력 45 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3, Defense Level +3\n- Combat End: Heal 45 SP
   PL: - Poziom ataku +3, poziom obrony +3\n- Na koniec walki odzyskuje 45 pkt Poczytalności
858. [Status [KarmaOfIndexStudent] — nazwa] 카르마
   źródło: Bufs-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].name
   kontekst: identyfikator statusu w tekstach: `[KarmaOfIndexStudent]`
   (powtórzenie elementu 830 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
859. [Status [KarmaOfIndexStudent] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: Bufs-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stacks\n· Gain 1 Fragile for every 20 Stacks\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Maks. 100
860. [Status [KarmaOfIndexStudent] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: Bufs-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].flavor
   (powtórzenie elementu 832 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Status [Blandishment_Enemy] — nazwa] 당연한 믿음
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Enemy].name
   kontekst: identyfikator statusu w tekstach: `[Blandishment_Enemy]`
   limit: do 40 znaków
   EN: Faith Beyond Question
   PL: Niekwestionowana Wiara
862. [Status [Blandishment_Enemy] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +3, 방어 레벨 +3\n- 스킬로 획득하는 호흡 위력 +1
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Enemy].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +3, Defense Level +3\n- Gain +1 more Poise Potency from Skills
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +3, poziom obrony +3\n- Moc Oddechu zyskiwana z umiejętności +1
863. [Status [Blandishment_Enemy] — tekst klimatyczny] “다, 당연한 것 아닌가요? 삐삐가 전해주는 말들은 당연히… 다, 당연한 거잖아요?”
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Enemy].flavor
   limit: do 140 znaków
   EN: "Isn't... Isn't it self-evident? Each word that the beeper grants is unquestionably... b-beyond question."
   PL: “C-czy to nie oczywiste? To, co przekazuje mi Pikacz, to przecież… p-przecież oczywistość, prawda?”
864. [Status [Blandishment_Shin_Enemy] — nazwa] 신(心) - 소라
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Shin_Enemy].name
   kontekst: identyfikator statusu w tekstach: `[Blandishment_Shin_Enemy]`
   limit: do 40 znaków
   EN: Shin (心) - Sora
   PL: Shin - Sora
865. [Status [Blandishment_Shin_Enemy] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +2, 방어 레벨 +2\n- 스킬로 획득하는 호흡 위력과 횟수 +1\n- 가하는 피해량 +(25+잃은 체력 비율)% (최대 100%)
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Shin_Enemy].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +2, Defense Level +2\n- Gain +1 more Poise Potency and Poise Count from Skills\n- Deal +(missing HP percentage + 25)% damage (max 100%)
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +2, poziom obrony +2\n- Moc i licznik Oddechu zyskiwane z umiejętności +1\n- Zadawane obrażenia +(25 + procent utraconego HP)% (maks. 100%)
866. [Status [PressureOfPrescript] — nazwa] 압박감
   źródło: Bufs-a1c9p2.json :: dataList[id=PressureOfPrescript].name
   kontekst: identyfikator statusu w tekstach: `[PressureOfPrescript]`
   limit: do 40 znaków
   EN: Onus
   PL: Presja
867. [Status [PressureOfPrescript] — opis] - 수치 1당 가하는 피해량 +25% (최대 50%)\n- 개화 E.G.O::대행 상태면,\n· 수치가 1일 때, 최종 위력 +1\n· 수치가 2일 때, 대신 최종 위력 +3\n- 최대 2
   źródło: Bufs-a1c9p2.json :: dataList[id=PressureOfPrescript].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +25% damage for every Stack (max 50%)\n- Under Effloresced E.G.O::Procuration state:\n· At 1 Stack, Final Power +1\n· At 2 Stack, Final Power +3 instead\n- Max Stack: 2
   PL: - Zadawane obrażenia +25% za każdy punkt wartości (maks. 50%)\n- W stanie Rozkwitłe E.G.O::Pełnomocnictwo:\n· przy wartości 1 moc końcowa +1\n· przy wartości 2 zamiast tego moc końcowa +3\n- Maks. 2
868. [Status [PressureOfPrescript] — tekst klimatyczny] ‘어,어떡하지. 당연한 건 당연히 수행되어야만 하는데….’
   źródło: Bufs-a1c9p2.json :: dataList[id=PressureOfPrescript].flavor
   limit: do 120 znaków
   EN: 'W-what should I do? What is unquestionable must be carried out unquestionably...'
   PL: ‘C-co robić. To, co oczywiste, oczywiście musi zostać wykonane…’
869. [Status [PressureOfPrescript_2nd] — nazwa] 극심한 압박감
   źródło: Bufs-a1c9p2.json :: dataList[id=PressureOfPrescript_2nd].name
   kontekst: identyfikator statusu w tekstach: `[PressureOfPrescript_2nd]`
   limit: do 40 znaków
   EN: Extreme Onus
   PL: Skrajna Presja
870. [Status [PressureOfPrescript_2nd] — opis] - 수치 1당 가하는 피해량 +50% (최대 100%)\n- 개화 E.G.O::대행 상태면,\n· 수치가 1일 때, 최종 위력 +2\n· 수치가 2일 때, 대신 더하기 코인 위력 +1, 최종 위력 +3\n- 최대 2\n- 특정 스킬 사용 시, 압박감과 동일하게 취급되어 소모됨
   źródło: Bufs-a1c9p2.json :: dataList[id=PressureOfPrescript_2nd].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +50% damage for every Stack (max 100%)\n- Under Effloresced E.G.O::Procuration state:\n· At 1 Stack, Final Power +2\n· At 2 Stack, Plus Coin Power +1 and Final Power +3 instead\n- Max Stack: 2\n- When using certain Skills, counts as Onus and is consumed
   PL: - Zadawane obrażenia +50% za każdy punkt wartości (maks. 100%)\n- W stanie Rozkwitłe E.G.O::Pełnomocnictwo:\n· przy wartości 1 moc końcowa +2\n· przy wartości 2 zamiast tego moc monety dodatniej +1, moc końcowa +3\n- Maks. 2\n- Przy użyciu określonych umiejętności liczy się jak Presja i zostaje zużyta
871. [Status [BlindFaith_LowMorale] — nazwa] 지령 붕괴 위기
   źródło: Bufs-a1c9p2.json :: dataList[id=BlindFaith_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BlindFaith_LowMorale]`
   limit: do 40 znaków
   EN: Prescript Incompliance Risk
   PL: Groźba Załamania Nakazu
872. [Status [BlindFaith_LowMorale] — opis] - 사기저하\n- 지령 대상에게 가하는 피해량 +20%\n지령 대상이 아닌 대상에게 받는 피해량 +10%
   źródło: Bufs-a1c9p2.json :: dataList[id=BlindFaith_LowMorale].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +20% damage to targets that have The Prescript's Target\n- Take +10% damage from targets that do not have The Prescript's Target
   PL: - Niskie morale\n- Obrażenia zadawane celowi Nakazu +20%\nObrażenia otrzymywane od innych celów niż cel Nakazu +10%
873. [Status [BlindFaith_Panic] — nazwa] 지령 붕괴 위기
   źródło: Bufs-a1c9p2.json :: dataList[id=BlindFaith_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BlindFaith_Panic]`
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Status [BlindFaith_Panic] — opis] - 패닉\n- 지령 대상에게 가하는 피해량 +30%\n지령 대상이 아닌 대상에게 받는 피해량 +20%
   źródło: Bufs-a1c9p2.json :: dataList[id=BlindFaith_Panic].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +30% damage to targets that have The Prescript's Target\n- Take +20% damage from targets that do not have The Prescript's Target
   PL: - Panika\n- Obrażenia zadawane celowi Nakazu +30%\nObrażenia otrzymywane od innych celów niż cel Nakazu +20%
875. [Status [YellowHarpoon] — nazwa] 노란작살
   źródło: Bufs-a1c9p2.json :: dataList[id=YellowHarpoon].name
   kontekst: identyfikator statusu w tekstach: `[YellowHarpoon]`
   limit: do 40 znaków
   EN: The Yellow Harpoon
   PL: Żółty Harpun
876. [Status [YellowHarpoon] — opis] - 턴 시작시, 신속 4, 호흡 8 얻음\n- 턴 종료시 박힌 작살을 보유한 적이 있으면, 호흡 횟수 3 증가
   źródło: Bufs-a1c9p2.json :: dataList[id=YellowHarpoon].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Haste and 8 Poise\n- Turn End: Gain +3 Poise Count if an enemy has Nested Harpoon
   PL: - Na początku tury zyskuje Przyspieszenie 4, Oddech 8\n- Jeśli na koniec tury któryś wróg ma Wbity Harpun, licznik Oddechu +3
877. [Status [YellowHarpoonSin] — nazwa] 신(心) - 노란작살
   źródło: Bufs-a1c9p2.json :: dataList[id=YellowHarpoonSin].name
   kontekst: identyfikator statusu w tekstach: `[YellowHarpoonSin]`
   limit: do 40 znaków
   EN: Shin(心) - The Yellow Harpoon
   PL: Shin - Żółty Harpun
878. [Status [YellowHarpoonSin] — opis] - 기본 공격 레벨 +3, 기본 방어 레벨 +3\n- 전 턴에 자신을 공격한 대상 공격 시 정신력 3 회복\n- 자신의 정신력이 0 이상이면, (정신력 / 10)만큼 최종 위력 증가 (소수점 버림)
   źródło: Bufs-a1c9p2.json :: dataList[id=YellowHarpoonSin].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +3, Base Defense Level +3\n- Heal 3 SP when attacking target that attacked this unit last turn\n- At 0+ SP, gain Final Power by (SP / 10) (rounded down)
   PL: - Bazowy poziom ataku i obrony +3\n- Atakując cel, który w poprzedniej turze atakował tę postać, odzyskuje 3 pkt Poczytalności\n- Przy Poczytalności 0+ moc końcowa +(Poczytalność / 10) (w dół)
879. [Status [BeeSting] — nazwa] 박힌 작살 [벌침]
   źródło: Bufs-a1c9p2.json :: dataList[id=BeeSting].name
   kontekst: identyfikator statusu w tekstach: `[BeeSting]`
   limit: do 40 znaków
   EN: Nested Harpoon [Beesting]
   PL: Wbity Harpun [Żądło Pszczoły]
880. [Status [BeeSting] — opis] - 참격 내성 +0.2, 나태 내성 +0.2\n- 턴 종료 시 다음 턴에 속박 2 얻음\n- 공격 적중시 출혈 위력 1 얻음\n- 베스파에게 피격 시 궁니르 공명 2 얻음\n- 효과 제거 시 자신의 출혈 1회 발동
   źródło: Bufs-a1c9p2.json :: dataList[id=BeeSting].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Slash Resist. +0.2, Sloth Resist. +0.2\n- Turn End: Gain 2 Bind next turn\n- On Hit: Gain 1 Bleed Potency\n- When attacked by Vespa, gain 2 Gungnir's Droning\n- Activate Bleed on this unit once when this effect is removed
   PL: - Odporność na Cięcie +0,2, odporność na Lenistwo +0,2\n- Na koniec tury zyskuje na następną turę Spętanie 2\n- Przy trafieniu atakiem zyskuje Krwawienie 1\n- Po przyjęciu ciosu od Vespy zyskuje Brzęczenie Gungnira 2\n- Po usunięciu efektu własne Krwawienie aktywuje się 1 raz
881. [Status [ArtifactBeeSting] — nazwa] 박힌 작살 [말벌침]
   źródło: Bufs-a1c9p2.json :: dataList[id=ArtifactBeeSting].name
   kontekst: identyfikator statusu w tekstach: `[ArtifactBeeSting]`
   limit: do 40 znaków
   EN: Nested Harpoon [Waspsting]
   PL: Wbity Harpun [Żądło Szerszenia]
882. [Status [ArtifactBeeSting] — opis] - 참격 내성 +1, 나태 내성 +1\n- 턴 종료 시 다음 턴에 속박 4 얻음\n- 공격 적중시 출혈 위력 3 얻음\n- 베스파에게 피격 시 궁니르 공명 3 얻음\n- 효과 제거 시 자신의 출혈 2회 발동
   źródło: Bufs-a1c9p2.json :: dataList[id=ArtifactBeeSting].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Slash Resist. +1, Sloth Resist. +1\n- Turn End: Gain 4 Bind next turn\n- On Hit: Gain 3 Bleed Potency\n- When attacked by Vespa, gain 3 Gungnir's Droning\n- Activate Bleed on this unit 2 times when this effect is removed
   PL: - Odporność na Cięcie +1, odporność na Lenistwo +1\n- Na koniec tury zyskuje na następną turę Spętanie 4\n- Przy trafieniu atakiem zyskuje Krwawienie 3\n- Po przyjęciu ciosu od Vespy zyskuje Brzęczenie Gungnira 3\n- Po usunięciu efektu własne Krwawienie aktywuje się 2 razy
883. [Status [HornetPoison] — nazwa] 궁니르 공명
   źródło: Bufs-a1c9p2.json :: dataList[id=HornetPoison].name
   kontekst: identyfikator statusu w tekstach: `[HornetPoison]`
   limit: do 40 znaków
   EN: Gungnir's Droning
   PL: Brzęczenie Gungnira
884. [Status [HornetPoison] — opis] - 베스파에게 피격 시 효과 위력만큼 고정 피해를 입음\n- 턴 종료 후 횟수 1 감소 (진동 횟수를 증가시키는 효과를 동일하게 적용받음)
   źródło: Bufs-a1c9p2.json :: dataList[id=HornetPoison].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When attacked by Vespa, take fixed damage equal to this effect's Potency\n- Reduce Count by 1 after Turn End (Interacts the same way as normal Tremor does to effects that raise Tremor Count)
   PL: - Po przyjęciu ciosu od Vespy otrzymuje stałe obrażenia równe mocy efektu\n- Po turze licznik -1 (działają na niego efekty zwiększające licznik Drżenia)
885. [Status [HornetPoison] — tekst klimatyczny] <color=#fde55d>이 작살에 박힌 상대는 공격받을수록 강해지는 떨림으로 인해 붕괴된다.</color>
   źródło: Bufs-a1c9p2.json :: dataList[id=HornetPoison].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#fde55d>, </color>
   EN: <color=#fde55d>Those impaled by the harpoon are pulverized as successive strikes amplify its vibrating force.</color>
   PL: <color=#fde55d>Kto ma w ciele ten harpun, rozpada się od drżenia, które z każdym ciosem przybiera na sile.</color>
886. [Status [CriticalDmgUpVespa] — nazwa] 섬봉광검술 - 환도
   źródło: Bufs-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].name
   kontekst: identyfikator statusu w tekstach: `[CriticalDmgUpVespa]`
   limit: do 50 znaków
   EN: Apic Flashburst Blade Art - Hwando
   PL: Szermierka Rozbłysku Ostrza - Szabla
887. [Status [CriticalDmgUpVespa] — opis] 이번 턴 동안 치명타로 가하는 피해량이 수치당 추가로 10%씩 증가함
   źródło: Bufs-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].desc
   limit: do 120 znaków
   EN: Deal +10% more damage on Critical Hit for every Stack this turn
   PL: W tej turze obrażenia krytyczne rosną o dodatkowe 10% za każdy punkt wartości
888. [Status [CriticalDmgUpVespa] — tekst klimatyczny] <color=#fde55d>공간이동에 가까운 순간적이고 폭발적인 도약법을 다루는 자에게 알맞은 검술.\n동부에서 전해져 내려온다.\n소년은 생과 사를 오가는 시술을 필사의 마음으로 받아들였고, 끝내 이겨내어 자격을 증명했다.</color>
   źródło: Bufs-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#fde55d>, </color>, \n
   EN: <color=#fde55d>A swordfighting style originating from the East, suited to those who employ instantaneous bursts of leaping movement that verge on teleportation.\n\nThe boy braved the life-threatening augmentation with a desperate resolve, and his survival proved his worth.</color>
   PL: <color=#fde55d>Szermierka dla tych, którzy władają gwałtownym, wybuchowym skokiem, niemal równym teleportacji.\nPrzekazywana na Wschodzie.\nChłopiec z determinacją przyjął zabieg na granicy życia i śmierci, przetrwał go i dowiódł swej godności.</color>
889. [Status [Vespa_LowMorale] — nazwa] 언짢음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Vespa_LowMorale]`
   limit: do 40 znaków
   EN: Vexation
   PL: Irytacja
890. [Status [Vespa_LowMorale] — opis] - 사기 저하\n- 관통 위력 증가 1, 정신력 회복 효율 감소 1 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Pierce Power Up and 1 SP Heal Efficiency Down
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Przebicia 1, Mniejsze Odzyskiwanie Poczytalności 1
891. [Status [Vespa_Panic] — nazwa] 언짢음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Vespa_Panic]`
   (powtórzenie elementu 889 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Status [Vespa_Panic] — opis] - 패닉\n- 관통 위력 증가 2, 관통 피해량 증가 1, 정신력 회복 효율 감소 2 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=Vespa_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Pierce Power Up, 1 Pierce DMG Up, and 2 SP Heal Efficiency Down
   PL: - Panika\n- Zyskuje Wzrost Mocy Przebicia 2, Wzrost Obrażeń od Przebicia 1, Mniejsze Odzyskiwanie Poczytalności 2
893. [Status [ScarBygoneDays_LowMorale] — nazwa] 애증
   źródło: Bufs-a1c9p2.json :: dataList[id=ScarBygoneDays_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[ScarBygoneDays_LowMorale]`
   limit: do 40 znaków
   EN: Affection and Resentment
   PL: Miłość i Uraza
894. [Status [ScarBygoneDays_LowMorale] — opis] 료슈에게 가하는 피해량과 받는 피해량 +10%
   źródło: Bufs-a1c9p2.json :: dataList[id=ScarBygoneDays_LowMorale].desc
   limit: do 120 znaków
   EN: Deal +10% damage to and take +10% damage from Ryōshū
   PL: Obrażenia zadawane Ryōshū i otrzymywane od niej +10%
895. [Status [ScarBygoneDays_Panic] — nazwa] 애증
   źródło: Bufs-a1c9p2.json :: dataList[id=ScarBygoneDays_Panic].name
   kontekst: identyfikator statusu w tekstach: `[ScarBygoneDays_Panic]`
   (powtórzenie elementu 893 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Status [ScarBygoneDays_Panic] — opis] 료슈에게 가하는 피해량과 받는 피해량 +20%
   źródło: Bufs-a1c9p2.json :: dataList[id=ScarBygoneDays_Panic].desc
   limit: do 120 znaków
   EN: Deal +20% damage to and take +20% damage from Ryōshū
   PL: Obrażenia zadawane Ryōshū i otrzymywane od niej +20%
897. [Status [PhantomIncision] — nazwa] 검흔[잔상]
   źródło: Bufs-a1c9p2.json :: dataList[id=PhantomIncision].name
   kontekst: identyfikator statusu w tekstach: `[PhantomIncision]`
   limit: do 40 znaków
   EN: Bladetrail [Afterimage]
   PL: Ślad Ostrza [Powidok]
898. [Status [PhantomIncision] — opis] - 최댓값 : 99\n- 턴 시작시 수치 10당 취약 1 얻음 (최대 5)
   źródło: Bufs-a1c9p2.json :: dataList[id=PhantomIncision].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 99\n- Turn Start: Gain 1 Fragile for every 10 Stack (max 5)
   PL: - Maks. wartość: 99\n- Na początku tury za każde 10 punktów wartości zyskuje Podatność 1 (maks. 5)
899. [Status [PhantomIncisionTotal] — nazwa] 지혜성도
   źródło: Bufs-a1c9p2.json :: dataList[id=PhantomIncisionTotal].name
   kontekst: identyfikator statusu w tekstach: `[PhantomIncisionTotal]`
   limit: do 40 znaków
   EN: Dihui Star's Blade
   PL: Miecz Gwiazdy Mądrości Ziemi
900. [Status [PhantomIncisionTotal] — opis] - 현재 스테이지의 검흔[잔상] 수치 총합
   źródło: Bufs-a1c9p2.json :: dataList[id=PhantomIncisionTotal].desc
   limit: do 120 znaków
   EN: - Total sum of Bladetrail [Afterimage] Stack in this Encounter
   PL: - Suma wartości efektów Ślad Ostrza [Powidok] na bieżącym etapie
901. [Status [LvDownLittleFingerBoss] — nazwa] 관망
   źródło: Bufs-a1c9p2.json :: dataList[id=LvDownLittleFingerBoss].name
   kontekst: identyfikator statusu w tekstach: `[LvDownLittleFingerBoss]`
   limit: do 40 znaków
   EN: Silent Regard
   PL: Obserwacja z Dystansu
902. [Status [LvDownLittleFingerBoss] — opis] 미사용 버프
   źródło: Bufs-a1c9p2.json :: dataList[id=LvDownLittleFingerBoss].desc
   limit: do 120 znaków
   EN: UNUSED BUFF
   PL: Nieużywane wzmocnienie
903. [Status [TimeGapAb] — nazwa] 괴리
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeGapAb].name
   kontekst: identyfikator statusu w tekstach: `[TimeGapAb]`
   limit: do 40 znaków
   EN: Disjunction
   PL: Rozdźwięk
904. [Status [TimeGapAb] — opis] - 턴 시작 시 수치만큼 부위가 보호막 얻음\n- 보호막이 감소하면 수치도 감소함
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeGapAb].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: The Part gains Shield equal to Stack\n- Reduction in the Shield reduces the Stack as well
   PL: - Na początku tury części zyskują Tarczę równą wartości\n- Gdy Tarcza maleje, maleje też wartość
905. [Status [TimeEntangleFour] — nazwa] 4중 잔상 얽힘
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleFour].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleFour]`
   limit: do 50 znaków
   EN: Fourfold Afterimage Entanglement
   PL: Poczwórne Splątanie Powidoków
906. [Status [TimeEntangleFour] — opis] 잔상 얽힘 4단계\n- 자신의 속도 최댓값, 최솟값 -2\n- 자신의 공격 적중시 아래 효과 적용\n  · 독 1 부여\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleFour].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 4 Afterimage Entanglement\n- Min & Max Speed -2 for this unit\n- On Hit, activate the following effects:\n  · Inflict 1 Poison\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 4\n- Własna maks. i min. szybkość -2\n- Przy trafieniu własnym atakiem:\n  · nakłada Truciznę 1\n  · nakłada Krwawienie 2\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
907. [Status [TimeEntangleFour] — podsumowanie] 잔상 얽힘 4단계
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleFour].summary
   limit: do 120 znaków
   EN: Stage 4 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 4
908. [Status [TimeEntangleThree] — nazwa] 3중 잔상 얽힘
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleThree].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleThree]`
   limit: do 50 znaków
   EN: Threefold Afterimage Entanglement
   PL: Potrójne Splątanie Powidoków
909. [Status [TimeEntangleThree] — opis] 잔상 얽힘 3단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleThree].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 3 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 3\n- Przy trafieniu własnym atakiem:\n  · nakłada Krwawienie 2\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
910. [Status [TimeEntangleThree] — podsumowanie] 잔상 얽힘 3단계
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleThree].summary
   limit: do 120 znaków
   EN: Stage 3 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 3
911. [Status [TimeEntangleTwo] — nazwa] 2중 잔상 얽힘
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleTwo].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleTwo]`
   limit: do 50 znaków
   EN: Twofold Afterimage Entanglement
   PL: Podwójne Splątanie Powidoków
912. [Status [TimeEntangleTwo] — opis] 잔상 얽힘 2단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleTwo].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 2 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 2\n- Przy trafieniu własnym atakiem:\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
913. [Status [TimeEntangleTwo] — podsumowanie] 잔상 얽힘 2단계
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleTwo].summary
   limit: do 120 znaków
   EN: Stage 2 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 2
914. [Status [TimeEntangleOne] — nazwa] 1중 잔상 얽힘
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleOne].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleOne]`
   limit: do 50 znaków
   EN: Onefold Afterimage Entanglement
   PL: Pojedyncze Splątanie Powidoków
915. [Status [TimeEntangleOne] — opis] 잔상 얽힘 1단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 화상 2 부여
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleOne].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 1 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 1\n- Przy trafieniu własnym atakiem:\n  · nakłada Oparzenie 2
916. [Status [TimeEntangleOne] — podsumowanie] 잔상 얽힘 1단계
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleOne].summary
   limit: do 120 znaków
   EN: Stage 1 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 1
917. [Status [LittleFingerBoss_Shin] — nazwa] 신(心) - 지혜성
   źródło: Bufs-a1c9p2.json :: dataList[id=LittleFingerBoss_Shin].name
   kontekst: identyfikator statusu w tekstach: `[LittleFingerBoss_Shin]`
   limit: do 40 znaków
   EN: Shin (心) - Dihui Star
   PL: Shin - Gwiazda Mądrości Ziemi
918. [Status [LittleFingerBoss_Shin] — opis] - 최댓값 : 3\n- 턴 시작 시 아래 효과 적용\n· 수치 1당 호흡 위력 5, 호흡 횟수 1 얻음\n· 자신의 잃은 체력 15% 당 참격 피해량 증가 1 얻음 (최대 5)
   źródło: Bufs-a1c9p2.json :: dataList[id=LittleFingerBoss_Shin].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Apply the following effects\n· Gain 5 Poise Potency and +1 Poise Count for every Stack\n· Gain 1 Slash DMG Up for every 15% missing HP on self (max 5)
   PL: - Maks. wartość: 3\n- Na początku tury:\n· za każdy punkt wartości zyskuje Oddech 5 (licznik +1)\n· za każde 15% utraconego HP zyskuje Wzrost Obrażeń od Cięcia 1 (maks. 5)
919. [Status [RyoshuParrySoji] — nazwa] 뒤엉키고 틀어진 기억과 추억
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuParrySoji].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParrySoji]`
   limit: do 70 znaków
   EN: Twisted and Disjointed Memory and Recollection
   PL: Splątane, Wypaczone Wspomnienia i Pamięć
920. [Status [RyoshuParrySoji] — opis] - 스킬 슬롯 수 +1\n- 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuParrySoji].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
921. [Status [RyoshuParrySoji] — podsumowanie] 생존한 아군이 있으면, 체력이 1 미만으로 감소하지 않음
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuParrySoji].summary
   limit: do 120 znaków
   EN: If there is a surviving ally, HP does not drop below 1
   PL: Dopóki żyje jakiś sojusznik, HP nie spada poniżej 1
922. [Status [RyoshuStartA1C9P2] — nazwa] 난도질당한 기억
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuStartA1C9P2]`
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
923. [Status [RyoshuStartA1C9P2] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작 시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: Bufs-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)
924. [Status [Ryoshu_IndexFightBuff] — nazwa] 난도질당한 기억과 추억
   źródło: Bufs-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].name
   kontekst: identyfikator statusu w tekstach: `[Ryoshu_IndexFightBuff]`
   limit: do 50 znaków
   EN: Mutilated Memory and Recollection
   PL: Poszatkowane Wspomnienia i Pamięć
925. [Status [Ryoshu_IndexFightBuff] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
926. [Status [Ryoshu_IndexFightBuff] — podsumowanie] 료슈 특수 효과
   źródło: Bufs-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].summary
   limit: do 120 znaków
   EN: Ryōshū Exclusive Effect
   PL: Efekt specjalny Ryōshū
927. [Status [Malkuth_Imperfect] — nazwa] 말쿠트의 통치 - 불완전 현현
   źródło: Bufs-a1c9p2.json :: dataList[id=Malkuth_Imperfect].name
   kontekst: identyfikator statusu w tekstach: `[Malkuth_Imperfect]`
   limit: do 60 znaków
   EN: Malkuth's Reign - Imperfect Manifestation
   PL: Panowanie Malkuth - Niepełne Objawienie
928. [Status [Malkuth_Imperfect] — opis] <i><color=#d3a562>완전하지는 않지만 왕국을 다스릴 힘의 편린</color></i>
   źródło: Bufs-a1c9p2.json :: dataList[id=Malkuth_Imperfect].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#d3a562>, </color>, </i>
   EN: <i><color=#d3a562>An imperfect glimpse of the power that shall reign over the Kingdom</color></i>
   PL: <i><color=#d3a562>Okruch mocy, która, choć niepełna, wystarczy, by rządzić królestwem</color></i>
929. [Status [TimeEntangleDesc] — nazwa] 잔상 얽힘
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleDesc].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleDesc]`
   limit: do 40 znaków
   EN: Afterimage Entanglement
   PL: Splątanie Powidoków
930. [Status [TimeEntangleDesc] — opis] 잔상이 얽혀있는 상태\n패턴이 진행됨에 따라 단계가 변화함
   źródło: Bufs-a1c9p2.json :: dataList[id=TimeEntangleDesc].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Afterimages are Entangled\nEffect Stage changes with the progress of combat pattern
   PL: Stan splątanych powidoków\nStopień zmienia się w miarę postępu wzorca
931. [Status [IndexPrescriptDon_0] — nazwa] 지령[단말기] I
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptDon_0]`
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Status [IndexPrescriptDon_0] — opis] 지령 표식이 새겨진 스킬을 사용하거나 적중한다.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a Skill marked with Mark of the Prescript or hit a target with a marked Skill.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Użyj umiejętności ze Znakiem Nakazu lub traf nią.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
933. [Status [IndexPrescriptDon_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
934. [Status [IndexPrescriptDon_1] — nazwa] 지령[단말기] II
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptDon_1]`
   (powtórzenie elementu 843 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Status [IndexPrescriptDon_1] — opis] 지령 표식이 새겨진 스킬이 적중한다.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with a Skill marked with Mark of the Prescript.\n\n- Turn Start: Gain this effect if this unit has Unlock - I\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf umiejętnością ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
936. [Status [IndexPrescriptDon_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [Status [IndexPrescriptDon_2] — nazwa] 지령[단말기] III
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptDon_2]`
   (powtórzenie elementu 846 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Status [IndexPrescriptDon_2] — opis] E.G.O 각성 스킬 또는 개화 E.G.O::대행 상태에서 지령 표식이 새겨진 ‘스킬 3’이 적중한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with E.G.O Awakening Skill, or, in Effloresced E.G.O::Procuration state, 'Skill 3' marked with Mark of the Prescript.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Traf umiejętnością Przebudzenia E.G.O lub ‘Umiejętnością 3’ ze Znakiem Nakazu w stanie Rozkwitłe E.G.O::Pełnomocnictwo.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
939. [Status [IndexPrescriptDon_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [Status [IndexPrescriptDon_3] — nazwa] 지령[단말기] IV
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptDon_3]`
   (powtórzenie elementu 849 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Status [IndexPrescriptDon_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
942. [Status [IndexPrescriptDon_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].flavor
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Status [UnlockBuff_Base] — nazwa] 해금
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_Base].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_Base]`
   limit: do 40 znaków
   EN: Unlock
   PL: Odblokowanie
944. [Status [UnlockBuff_Base] — opis] - 지령의 가호가 일정 수치 이상이면 획득\n- 지령의 가호 수치에 따라 단계 증가\n- 최대 3단계까지 달성 가능
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuff_Base].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain this effect when over certain Grace of the Prescript Stack\n- Effect stage increases based on Grace of the Prescript Stack\n- Max: Stage 3
   PL: - Zyskiwane, gdy Błogosławieństwo Nakazu osiągnie odpowiednią wartość\n- Stopień rośnie wraz z wartością Błogosławieństwa Nakazu\n- Maks. 3 stopnie
945. [Status [UnlockBuffAlly_1] — nazwa] 해금 - I
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_1].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuffAlly_1]`
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [Status [UnlockBuffAlly_1] — opis] - 방어 레벨 +1\n- 전투 종료 시, 정신력 5 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +1\n- Combat End: Heal 5 SP
   PL: - Poziom obrony +1\n- Na koniec walki odzyskuje 5 pkt Poczytalności
947. [Status [UnlockBuffAlly_2] — nazwa] 해금 - II
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_2].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuffAlly_2]`
   (powtórzenie elementu 854 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
948. [Status [UnlockBuffAlly_2] — opis] - 방어 레벨 +2\n- 전투 종료 시, 정신력 10 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +2\n- Combat End: Heal 10 SP
   PL: - Poziom obrony +2\n- Na koniec walki odzyskuje 10 pkt Poczytalności
949. [Status [UnlockBuffAlly_3] — nazwa] 해금 - III
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_3].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuffAlly_3]`
   (powtórzenie elementu 856 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Status [UnlockBuffAlly_3] — opis] - 방어 레벨 +3\n- 전투 종료 시, 정신력 15 회복
   źródło: Bufs-a1c9p2.json :: dataList[id=UnlockBuffAlly_3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3\n- Combat End: Heal 15 SP
   PL: - Poziom obrony +3\n- Na koniec walki odzyskuje 15 pkt Poczytalności
951. [Status [Blandishment] — nazwa] 당연한 믿음
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment].name
   kontekst: identyfikator statusu w tekstach: `[Blandishment]`
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Status [Blandishment] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +2, 방어 레벨 +2\n- 기본 스킬로 획득하는 호흡 위력 +1\n- 기본 공격 스킬의 정신력 감소 효과로 정신력이 -15 미만으로 내려가지 않음\n- 최댓값 : 1
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +2, Defense Level +2\n- Gain 1 more Poise Potency from Base Skills\n- This unit's SP does not drop below -15 from SP loss effects on this unit's Base Attack Skills\n- Max Stack: 1
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +2, poziom obrony +2\n- Moc Oddechu zyskiwana z podstawowych umiejętności +1\n- Spadek Poczytalności z efektów podstawowych umiejętności ataku nie schodzi poniżej -15\n- Maks. wartość: 1
953. [Status [Blandishment_Shin] — nazwa] 신(心) - 대행
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Shin].name
   kontekst: identyfikator statusu w tekstach: `[Blandishment_Shin]`
   limit: do 40 znaków
   EN: Shin (心) - Procuration
   PL: Shin - Pełnomocnictwo
954. [Status [Blandishment_Shin] — opis] - 속도 최솟값, 최댓값 2 증가\n- 공격 레벨 +1, 방어 레벨 +1\n- 기본 스킬로 획득하는 호흡 위력과 횟수 +1\n- 기본 스킬의 피해량 +(잃은 체력 비율/2)% (최대 40%)\n- 최댓값 : 1
   źródło: Bufs-a1c9p2.json :: dataList[id=Blandishment_Shin].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- Offense Level +1, Defense Level +1\n- Gain 1 more Poise Potency and Poise Count from Base Skills\n- Deal +(missing HP percentage / 2)% damage with Base Skills (max 40%)\n- Max Stack: 1
   PL: - Min. i maks. szybkość +2\n- Poziom ataku +1, poziom obrony +1\n- Moc i licznik Oddechu zyskiwane z podstawowych umiejętności +1\n- Obrażenia podstawowych umiejętności +(procent utraconego HP / 2)% (maks. 40%)\n- Maks. wartość: 1
