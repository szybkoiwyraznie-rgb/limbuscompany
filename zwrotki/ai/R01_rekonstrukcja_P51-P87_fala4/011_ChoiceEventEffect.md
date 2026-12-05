# Zwrotka AI R01 — rekonstrukcja wpisów AI spoza zwrotek P01–P50 (P51–P87, fala 4, poprawki E-015…E-084) ze stanu 3f937e4

Zwrotka AI z wypełnionymi `PL:` (eksport `--tryb ai`). Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `ChoiceEventEffect` · elementów: 120

1. [AI · content] <color=#f8c200>분노 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>오만 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070401].content
   EN: Gain <color=#f8c200>2 Wrath E.G.O resources</color>\nGain <color=#f8c200>2 Pride E.G.O resources</color>
   PL: Zyskaj <color=#f8c200>2 zasoby E.G.O Gniewu</color>\nZyskaj <color=#f8c200>2 zasoby E.G.O Pychy</color>

2. [AI · content] <color=#f8c200>색욕 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>탐식 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070402].content
   EN: Gain <color=#f8c200>2 Lust E.G.O resources</color>\nGain <color=#f8c200>2 Gluttony E.G.O resources</color>
   PL: Zyskaj <color=#f8c200>2 zasoby E.G.O Żądzy</color>\nZyskaj <color=#f8c200>2 zasoby E.G.O Obżarstwa</color>

3. [AI · content] <color=#f8c200>우울 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>질투 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070403].content
   EN: Gain <color=#f8c200>2 Gloom E.G.O resources</color>\nGain <color=#f8c200>2 Envy E.G.O resources</color>
   PL: Zyskaj <color=#f8c200>2 zasoby E.G.O Posępności</color>\nZyskaj <color=#f8c200>2 zasoby E.G.O Zawiści</color>

4. [AI · content] 모든 수감자가 다음 전투 시작 시 <color=#e30000>파열 횟수 4</color> 얻음
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070404].content
   EN: All sinners gain <color=#e30000>+4 Rupture Count</color> at the next Combat Start
   PL: Wszyscy Grzesznicy zyskują <color=#e30000>4 Licznik Rozdarcia</color> na początku następnej walki

5. [AI · content] 모든 수감자가 다음 전투 시작 시 <color=#e30000>파열 4, 파열 횟수 4</color> 얻음
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070405].content
   EN: All sinners gain <color=#e30000>4 Rupture and +4 Rupture Count</color> at the next Combat Start
   PL: Wszyscy Grzesznicy zyskują <color=#e30000>4 Rozdarcia i 4 Licznik Rozdarcia</color> na początku następnej walki

6. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}%만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=LoseRatioHpOnly].content
   EN: <color=#ebcaa2>{conditions}{targets}</color> takes <color=#e30000>{amount}% HP</color> <color=#ebcaa2>Damage!</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>zadano {amount}% HP</color> <color=#ebcaa2>obrażeń!</color>

7. [AI · content] <color=#ebcaa2>기물 {reward}</color> <color=#e30000>소멸!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=DestroyObject].content
   EN: <color=#ebcaa2>{reward} Artifact</color> <color=#e30000>lost!</color>
   PL: <color=#ebcaa2>Artefakt {reward}</color> <color=#e30000>znika!</color>

8. [AI · content] <color=#ebcaa2>기물 {reward} {stack}개 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedCoin].content
   EN: <color=#ebcaa2>{stack} {reward} Artifact(s) obtained!</color>
   PL: <color=#ebcaa2>Zdobyto Artefakt {reward} x{stack}!</color>

9. [AI · content] <color=#ebcaa2>다음 전투 승리 시 기물 {reward} 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedObjectOnWinBattle].content
   EN: <color=#ebcaa2>Win the next battle to gain {reward} Artifact!</color>
   PL: <color=#ebcaa2>Wygraj następną walkę, aby zdobyć Artefakt {reward}!</color>

10. [AI · content] <color=#ebcaa2>기물 {reward} 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedObject].content
   EN: <color=#ebcaa2>{reward} Artifact obtained!</color>
   PL: <color=#ebcaa2>Zdobyto Artefakt {reward}!</color>

11. [AI · content] <color=#ebcaa2>새로운 길이 지도에 추가됨!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=HiddenGiftUnlockHiddenRoute].content
   EN: <color=#ebcaa2>A new path opened up on the map!</color>
   PL: <color=#ebcaa2>Nowa ścieżka dodana do mapy!</color>

12. [AI · content] <color=#ebcaa2>기물 {reward} {stack}개 잃음!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=LoseConfirmedCoin].content
   EN: <color=#ebcaa2>{stack} {reward} Artifact(s) lost!</color>
   PL: <color=#ebcaa2>Utracono Artefakt {reward} x{stack}!</color>

13. [AI · content] <color=#ebcaa2>다음 전투 시작 시 모든 아군이</color> <color=#f8c200>공격 위력 증가 3</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1030301].content
   EN: <color=#ebcaa2>At the start of the next battle, All Ally Units</color> <color=#ebcaa2>gain</color> <color=#f8c200>3 Attack Power Up.</color>
   PL: <color=#ebcaa2>Na początku następnej walki wszyscy sojusznicy zyskują</color> <color=#f8c200>Wzrost Mocy Ataku 3</color>.

14. [AI · content] <color=#ff0000>전투 발생!</color>\n<color=#ebcaa2>모든 적에게</color> <color=#e30000>공격 위력 감소 5</color> <color=#ebcaa2>부여됨!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1030501].content
   EN: <color=#ff0000>Combat Encounter!</color>\n<color=#ebcaa2>All enemies</color> <color=#ebcaa2>are inflicted with</color> <color=#e30000>5 Attack Power Down!</color>
   PL: <color=#ff0000>Wybuch walki!</color>\n<color=#ebcaa2>Wszyscy wrogowie</color> <color=#ebcaa2>otrzymują</color> <color=#e30000>Redukcję Mocy Ataku 5</color>!

15. [AI · content] <color=#ebcaa2>선택한 인격이 다음 전투 2회동안</color> <color=#e30000>피해량 감소 3</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1031001].content
   EN: <color=#ebcaa2>The chosen Sinner</color> <color=#ebcaa2>gains</color> <color=#e30000>3 Damage Down</color> <color=#ebcaa2>for the next 2 battles.</color>
   PL: <color=#ebcaa2>Wybrany Grzesznik</color> <color=#ebcaa2>zyskuje</color> <color=#e30000>Redukcję Obrażeń 3</color> <color=#ebcaa2>na następne 2 walki.</color>

16. [AI · content] <color=#ebcaa2>선택한 인격 다음 전투에서 1턴 동안</color> <color=#e30000>파열 10</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1040301].content
   EN: <color=#ebcaa2>The chosen Sinner</color> <color=#ebcaa2>has</color> <color=#e30000>10 Rupture</color> <color=#ebcaa2>for 1 turn in the next battle.</color>
   PL: <color=#ebcaa2>Wybrany Grzesznik</color> <color=#ebcaa2>ma</color> <color=#e30000>10 Rozdarcia</color> <color=#ebcaa2>przez 1 turę w następnej walce.</color>

17. [AI · content] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>16만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100101].content
   EN: <color=#ebcaa2>Identities without</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>16 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#a0392b>Umiejętności ataku o Afiniczności Gniewu</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>16 HP</color> <color=#ebcaa2>obrażeń!</color>

18. [AI · content] <color=#ebcaa2>전투 시작 시</color> <color=#a0392b>분노 속성 공격 스킬</color>을 보유하지 않은 인격이 <color=#e30000>분노 피해 5</color> <color=#ebcaa2>입음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901001].content
   EN: <color=#ebcaa2>At the start of the combat phase,</color> allies without <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#e30000>5 Wrath damage</color>
   PL: <color=#ebcaa2>Na początku walki</color> Tożsamości bez <color=#a0392b>Umiejętności ataku o Afiniczności Gniewu</color> otrzymują <color=#e30000>5 obrażeń Gniewu</color>

19. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#e30000>12만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>8만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100201].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#e30000>12 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>8 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#e30000>12 HP</color> <color=#ebcaa2>obrażeń i</color> <color=#fe4b48>8 SP</color> <color=#ebcaa2>obrażeń!</color>

20. [AI · content] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901004].content
   EN: <color=#ebcaa2>Identities with</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: Tożsamości z <color=#a0392b>Umiejętnością ataku o Afiniczności Gniewu</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>15 HP.</color>

21. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#e30000>15만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>12만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100502].content ; dataList[id=Choice_90200502].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#e30000>15 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#e30000>15 HP</color> <color=#ebcaa2>obrażeń i</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>obrażeń!</color>

22. [AI · content] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100701].content
   EN: <color=#ebcaa2>Identities with</color> <color=#bb521f>Lust Affinity Attack Skill</color> </color=#ebcaa2>heal</color> <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#bb521f>Umiejętnością ataku o Afiniczności Żądzy</color> </color=#ebcaa2>przywracają</color> <color=#80c9ff>SP.</color>

23. [AI · content] <color=#ebcaa2>턴 시작 시</color> <color=#00ff9c>10만큼 체력</color>, <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color> (최대 3턴)
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901007].content
   EN: <color=#ebcaa2>At the start of the turn,</color> </color=#ebcaa2>heal</color> <color=#00ff9c>10 HP</color> and <color=#80c9ff>10 SP</color> (Up to 3 turns)
   PL: <color=#ebcaa2>Na początku tury</color> </color=#ebcaa2>przywraca</color> <color=#00ff9c>10 HP</color> i <color=#80c9ff>SP</color> (maks. 3 tury)

24. [AI · content] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>10만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901008].content
   EN: <color=#ebcaa2>Identities with</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>10 HP.</color>
   PL: Tożsamości z <color=#bb521f>Umiejętnością ataku o Afiniczności Żądzy</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>10 HP.</color>

25. [AI · content] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100901].content
   EN: <color=#ebcaa2>Identities without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#bb521f>Umiejętności ataku o Afiniczności Żądzy</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>obrażeń!</color>

26. [AI · content] <color=#ebcaa2>전투 시작 시</color> <color=#e30000>스킬 최종 위력 -1</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901009].content
   EN: <color=#e30000>Skill Final Power -1</color> <color=#ebcaa2>at the start of the combat phase.</color>
   PL: <color=#ebcaa2>Na początku walki</color> <color=#e30000>Moc Końcowa Umiejętności -1</color>

27. [AI · content] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101001].content
   EN: <color=#ebcaa2>Identities without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#bb521f>Umiejętności ataku o Afiniczności Żądzy</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>obrażeń!</color>

28. [AI · content] <color=#ebcaa2>전투 시작 시</color> <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격이 흐트러짐 상태로 시작함</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901010].content
   EN: <color=#ebcaa2>At the start of the next battle,</color> <color=#ebcaa2>Ally Units without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>are Staggered</color>
   PL: <color=#ebcaa2>Na początku walki</color> Tożsamości bez <color=#bb521f>Umiejętności ataku o Afiniczności Żądzy</color> <color=#ebcaa2>zaczynają w stanie Oszołomienia</color>

29. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>15만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101101].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>obrażeń!</color>

30. [AI · content] <color=#e48801>나태 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>12만큼 체력</color>과 <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101401].content
   EN: <color=#ebcaa2>Identities without</color> <color=#e48801>Sloth Affinity Attack Skill</color> <color=#fe4b48>take</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#e48801>Umiejętności ataku o Afiniczności Lenistwa</color> <color=#fe4b48>otrzymują 12 HP</color> <color=#ebcaa2>obrażeń i</color> <color=#fe4b48>SP</color> <color=#ebcaa2>obrażeń!</color>

31. [AI · content] <color=#e48801>나태 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901014].content
   EN: <color=#ebcaa2>Identities without</color> <color=#e48801>Sloth Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#e48801>Umiejętności ataku o Afiniczności Lenistwa</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>obrażeń!</color>

32. [AI · content] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101601].content
   EN: <color=#ebcaa2>Identities with</color> <color=#61822b>Gluttony Affinity Attack Skill</color> </color=#ebcaa2>heal</color> <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#61822b>Umiejętnością ataku o Afiniczności Obżarstwa</color> </color=#ebcaa2>przywracają</color> <color=#80c9ff>SP.</color>

33. [AI · content] <color=#ebcaa2>판정에 성공한 수감자</color> <color=#fe4b48>5만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101701].content
   EN: <color=#ebcaa2>The Sinner who passed the check takes</color> <color=#fe4b48>5 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który zaliczył test, otrzymuje</color> <color=#fe4b48>5 SP</color> <color=#ebcaa2>obrażeń!</color>

34. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>25만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101702].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>25 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#fe4b48>25 SP</color> <color=#ebcaa2>obrażeń!</color>

35. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>12만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101801].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>obrażeń!</color>

36. [AI · content] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 무작위 인격 1명</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901018].content
   EN: <color=#ebcaa2>One random Identity without</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>takes</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: 1 losowa Tożsamość bez <color=#a0392b>Umiejętności ataku o Afiniczności Gniewu</color> <color=#ebcaa2>otrzymuje</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>obrażeń!</color>

37. [AI · content] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101901].content
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Grzesznik, który nie zaliczył testu, otrzymuje</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>obrażeń!</color>

38. [AI · content] <color=#ebcaa2>전투 시작 시</color> <color=#e30000>속도 -2</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901019].content
   EN: <color=#e30000>Speed -2</color> <color=#ebcaa2>at the start of the combat phase.</color>
   PL: <color=#ebcaa2>Na początku walki</color> <color=#e30000>Szybkość -2</color>

39. [AI · content] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>5만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102001].content
   EN: <color=#ebcaa2>Identities without</color> <color=#61822b>Gluttony Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#61822b>Umiejętności ataku o Afiniczności Obżarstwa</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>obrażeń!</color>

40. [AI · content] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102002].content
   EN: <color=#ebcaa2>Identities without</color> <color=#61822b>Gluttony Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#61822b>Umiejętności ataku o Afiniczności Obżarstwa</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>obrażeń!</color>

41. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901021].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Posępności</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>obrażeń!</color>

42. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>13만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102201].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>13 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Posępności</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>13 HP</color> <color=#ebcaa2>obrażeń!</color>

43. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 무작위 인격 1명</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102301].content
   EN: <color=#ebcaa2>One random Identity without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>takes</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: 1 losowa Tożsamość bez <color=#306471>Umiejętności ataku o Afiniczności Posępności</color> <color=#ebcaa2>otrzymuje</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>obrażeń!</color>

44. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>9만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901023].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>9 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Posępności</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>9 SP</color> <color=#ebcaa2>obrażeń!</color>

45. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 정신력이 가장 낮은 인격</color> <color=#f8c200>체력 최대로</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901024].content
   EN: <color=#ebcaa2>The Identity with the lowest Sanity who possesses</color> <color=#306471>Gloom Affinity Attack Skill</color> </color=#ebcaa2>fully heals their</color> <color=#f8c200>HP.</color>
   PL: <color=#ebcaa2>Tożsamość z najniższą Poczytalnością, posiadająca</color> <color=#306471>Umiejętność ataku o Afiniczności Posępności</color> </color=#ebcaa2>przywraca</color> <color=#f8c200>pełne HP.</color>

46. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>20만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102501].content
   EN: <color=#ebcaa2>Identities with</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>20 HP.</color>
   PL: Tożsamości z <color=#306471>Umiejętnością ataku o Afiniczności Posępności</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>20 HP.</color>

47. [AI · content] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901025].content
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#306471>Umiejętności ataku o Afiniczności Posępności</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>obrażeń!</color>

48. [AI · content] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>10만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102601].content
   EN: <color=#ebcaa2>Identities with</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>10 HP.</color>
   PL: Tożsamości z <color=#185188>Umiejętnością ataku o Afiniczności Pychy</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>10 HP.</color>

49. [AI · content] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901026].content
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#185188>Umiejętności ataku o Afiniczności Pychy</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>obrażeń!</color>

50. [AI · content] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>25만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102701].content ; dataList[id=Choice_901027].content
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>25 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#185188>Umiejętności ataku o Afiniczności Pychy</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>25 HP</color> <color=#ebcaa2>obrażeń!</color>

51. [AI · content] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102801].content
   EN: <color=#ebcaa2>Identities with</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: Tożsamości z <color=#185188>Umiejętnością ataku o Afiniczności Pychy</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>15 HP.</color>

52. [AI · content] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>5만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901028].content
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#185188>Umiejętności ataku o Afiniczności Pychy</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>obrażeń!</color>

53. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901032].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zawiści</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>obrażeń!</color>

54. [AI · content] <color=#ebcaa2>이번 전투 동안</color> <color=#f8c200>속도 +1</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103301].content
   EN: <color=#f8c200>Speed +1</color> <color=#ebcaa2>for this battle</color>
   PL: <color=#ebcaa2>W tej walce</color> <color=#f8c200>Szybkość +1</color>

55. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#e30000>15만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103302].content ; dataList[id=Choice_901034].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#fe4b48>take</color> <color=#e30000>15 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zawiści</color> <color=#ebcaa2>otrzymują</color> <color=#e30000>15 HP</color> i <color=#fe4b48>SP</color> <color=#ebcaa2>obrażeń!</color>

56. [AI · content] <color=#ebcaa2>이번 전투 동안</color> <color=#f8c200>속도 +2</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103402].content
   EN: <color=#f8c200>Speed +2</color> <color=#ebcaa2>for this battle</color>
   PL: <color=#ebcaa2>W tej walce</color> <color=#f8c200>Szybkość +2</color>

57. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103501].content
   EN: <color=#ebcaa2>Identities with</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: Tożsamości z <color=#7d4e94>Umiejętnością ataku o Afiniczności Zawiści</color> <color=#ebcaa2>przywracają</color> <color=#f8c200>15 HP.</color>

58. [AI · content] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>12만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901035].content
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>damage!</color>
   PL: Tożsamości bez <color=#7d4e94>Umiejętności ataku o Afiniczności Zawiści</color> <color=#ebcaa2>otrzymują</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>obrażeń!</color>

59. [AI · content] <color=#ebcaa2>다음 전투에서 모든 인격이 <color=#f8c200>최종 스킬 위력 2</color> <color=#ebcaa2>증가</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_9010400101].content
   EN: <color=#ebcaa2>All allies have</color> <color=#f8c200>+2 Skill Final Power</color> <color=#ebcaa2>for the next battle</color>
   PL: <color=#ebcaa2>W następnej walce wszystkie Tożsamości zyskują</color> <color=#f8c200>Moc Końcową Umiejętności 2</color>

60. [AI · content] <color=#ebcaa2>다음 전투에서 모든 속성의 <color=#f8c200>E.G.O 자원을 2</color> <color=#ebcaa2>얻고 시작함</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90104001].content
   EN: <color=#ebcaa2>Start the next battle with</color> <color=#f8c200>+2 E.G.O resources</color> <color=#ebcaa2>of all affinities</color>
   PL: <color=#ebcaa2>Następną walkę rozpoczynasz z</color> <color=#f8c200>2 zasobami E.G.O</color> <color=#ebcaa2>każdej Afiniczności</color>

61. [AI · content] <color=#ebcaa2>다음 전투에서 모든 인격이 <color=#f8c200>스킬 위력 1</color> <color=#ebcaa2>증가</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90104002].content
   EN: <color=#ebcaa2>All allies have</color> <color=#f8c200>+1 Skill Power</color> <color=#ebcaa2>for the next battle</color>
   PL: <color=#ebcaa2>W następnej walce wszystkie Tożsamości zyskują</color> <color=#f8c200>Moc Umiejętności 1</color>

62. [AI · content] 편성한 모든 인격 레벨 2 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90105801].content ; dataList[id=Choice_90107402].content ; dataList[id=Choice_90109101].content
   EN: All Deployed Identities gain 2 Levels
   PL: Wszystkie przydzielone Tożsamości zyskują 2 poziomy

63. [AI · content] 편성한 모든 인격 레벨 3 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90106802].content
   EN: All Deployed Identities gain 3 Levels
   PL: Wszystkie przydzielone Tożsamości zyskują 3 poziomy

64. [AI · content] 전투 승리 시, E.G.O 기프트 "지옥나비의 꿈", "불빛꽃" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901001].content
   EN: Win the battle to gain E.G.O Gifts "Hellterfly's Dream" & "Ardent Flower"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Sen Piekielnego Motyla” i „Płonący Kwiat”

65. [AI · content] 전투 승리 시, E.G.O 기프트 "도착증", "경외심" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901002].content
   EN: Win the battle to gain E.G.O Gifts "Perversion" & "Awe"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Perwersja” i „Groza”

66. [AI · content] 전투 승리 시, E.G.O 기프트 "작열우모", "융해된 파라핀" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901009].content
   EN: Win the battle to gain E.G.O Gifts "Fiery Down" & "Melted Paraffin"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Żarzące Pióro” i „Roztopiony Parafin”

67. [AI · content] 전투 승리 시, E.G.O 기프트 "블러디 가젯", "장엄" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901010].content
   EN: Win the battle to gain E.G.O Gifts "Bloody Gadget" & "Grandeur"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Krwawy Gadżet” i „Wielkość”

68. [AI · content] 전투 승리 시, E.G.O 기프트 "여우비", "해진 우산" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901011].content
   EN: Win the battle to gain E.G.O Gifts "Sunshower" & "Ragged Umbrella"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Lisi Deszcz” i „Zniszczony Parasol”

69. [AI · content] 전투 승리 시, E.G.O 기프트 "부적 묶음", "낡은 목각 인형" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901013].content
   EN: Win the battle to gain E.G.O Gifts "Talisman Bundle" & "Old Wooden Doll"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Plik Talizmanów” i „Stara Drewniana Lalka”

70. [AI · content] 전투 승리 시, E.G.O 기프트 "녹슨 기념 주화", "울화통" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901014].content
   EN: Win the battle to gain E.G.O Gifts "Rusty Commemorative Coin" & "Pain of Stifled Rage"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Zardzewiała Moneta Pamiątkowa” i „Przytłumiona Wściekłość”

71. [AI · content] 전투 승리 시, E.G.O 기프트 "초록빛 결실", "시큼한 주향" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901016].content
   EN: Win the battle to gain E.G.O Gifts "Green Spirit" & "Sour Liquor Aroma"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Zielony Owoc” i „Kwaśny Zapach Alkoholu”

72. [AI · content] 전투 승리 시, E.G.O 기프트 "장미 면류관", "안식처" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901018].content
   EN: Win the battle to gain E.G.O Gifts "Crown of Roses" & "Respite"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Korona z Róż” i „Azyl”

73. [AI · content] 전투 승리 시, E.G.O 기프트 "끈적거리는 진액", "생체 맹독 바이알" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901019].content
   EN: Win the battle to gain E.G.O Gifts "Sticky Muck" & "Bio-venom Vial"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Lepka Wydzielina” i „Fiolka Biojadu”

74. [AI · content] 전투 승리 시, E.G.O 기프트 "흰 목화", "옭아맨 타래" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901020].content
   EN: Win the battle to gain E.G.O Gifts "White Gossypium" & "Tangled Bundle"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Białe Gossypium” i „Spowity Klębek”

75. [AI · content] 전투 승리 시, E.G.O 기프트 "쪽빛 지포라이터", "순찰용 손전등" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901021].content
   EN: Win the battle to gain E.G.O Gifts "Blue Zippo Lighter" & "Patrolling Flashlight"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Zapalniczka Indygo” i „Latarka Patrolowa”

76. [AI · content] 전투 승리 시, E.G.O 기프트 "녹아내린 눈알", "극독성 외피" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901024].content
   EN: Win the battle to gain E.G.O Gifts "Melted Eyeball" & "Venomous Skin"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Stopiona Gałka Oczna” i „Trująca Skóra”

77. [AI · content] 전투 승리 시, E.G.O 기프트 "닉시 다이버전스", "톱니바퀴 태엽" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901031].content
   EN: Win the battle to gain E.G.O Gifts "Nixie Divergence" & "Clockwork Spring"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Dywergencja Nixie” i „Sprężyna Zegarowa”

78. [AI · content] 전투 승리 시, E.G.O 기프트 "근무용 통상 배터리", "제한 풀린 제세동기" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901033].content
   EN: Win the battle to gain E.G.O Gifts "Standard-duty Battery" & "Uncapped Defibrilator"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Standardowa Bateria Służbowa” i „Bezlimitowy Defibrylator”

79. [AI · content] 전투 승리 시, E.G.O 기프트 "일점타격논리회로", "무정전 전원장치" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901034].content
   EN: Win the battle to gain E.G.O Gifts "Pinpoint Logic Circuit" & "UPS System"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Obwód Logiczny Punktowego Uderzenia” i „Zasilacz Bezprzerwowy”

80. [AI · content] 전투 승리 시, E.G.O 기프트 "네잎클로버", "녹빛 겉날개" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901056].content
   EN: Win the battle to gain E.G.O Gifts "Four-leaf Clover" & "Emerald Elytra"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Czterolistna Koniczyna” i „Smaragdowe Pokrywy”

81. [AI · content] 전투 승리 시, E.G.O 기프트 "한겨울 밤의 악몽", "고목 함정" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901059].content
   EN: Win the battle to gain E.G.O Gifts "Midwinter Nightmare" & "Eldtree Snare"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Koszmara Środka Zimy” i „Wnyki Prastarego Drzewa”

82. [AI · content] 전투 승리 시, E.G.O 기프트 "엔도르핀 키트", "형광색 램프" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901073].content
   EN: Win the battle to gain E.G.O Gifts "Endorphin Kit" & "Fluorescent Lamp"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Zestaw Endorfin” i „Lampa Fluorescencyjna”

83. [AI · content] 전투 승리 시, E.G.O 기프트 "미니어처 전봇대" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901101].content
   EN: Win the battle to gain E.G.O Gifts "Miniature Telepole"
   PL: Wygraj walkę, aby zdobyć Dar E.G.O „Miniatura Telepole”

84. [AI · content] 전투 승리 시, E.G.O 기프트 "찢어진 피주머니" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901104].content
   EN: Win the battle to earn the E.G.O Gift "Ruptured Blood Sac"
   PL: Wygraj walkę, aby zdobyć Dar E.G.O „Rozdarty Worek Krwi”

85. [AI · content] 전투 승리 시, E.G.O 기프트 "E식 차원 단검", "휴대용 역장 배터리" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO971029].content
   EN: Win the battle to gain E.G.O Gifts "E-Type Dimensional Dagger" & "Portable Barrier Battery"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Wymiarowy Sztylet Typu E” i „Przenośna Bateria Bariery”

86. [AI · content] 전투 승리 시, E.G.O 기프트 "찰랑이는 연료통" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO971054].content
   EN: Win the battle to gain E.G.O Gift "Swishing Fuel Tank"
   PL: Wygraj walkę, aby zdobyć Dar E.G.O „Chlupoczący Zbiornik Paliwa”

87. [AI · content] <color=#ff0000>전투 패배 시, 보상 없음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_LoseBattle].content
   EN: <color=#ff0000>No rewards upon Defeat</color>
   PL: <color=#ff0000>W razie przegranej walki — brak nagród</color>

88. [AI · content] <color=#ebcaa2>E.G.O 기프트 {reward}</color> <color=#e30000>소멸!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=DestroyEgogift].content
   EN: <color=#ebcaa2>E.G.O Gift {reward}</color> <color=#e30000>destroyed!</color>
   PL: <color=#ebcaa2>Dar E.G.O {reward}</color> <color=#e30000>zniszczony!</color>

89. [AI · content] <color=#ebcaa2>다음 전투에서 스테이지 진입 시 {conditional}{target} {buffName} {stack} 획득</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetBuff_OnStageStart].content
   EN: <color=#ebcaa2>{target} {conditional} will enter the next combat encounter with {stack} {buffName}.</color>
   PL: <color=#ebcaa2>{target} {conditional} wejdzie do następnej walki z {stack} {buffName}.</color>

90. [AI · content] <color=#ebcaa2>수감자 추가 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetCharacter].content
   EN: <color=#ebcaa2>Event: Sinner Recruitment!</color>
   PL: <color=#ebcaa2>Wydarzenie: rekrutacja Grzesznika!</color>

91. [AI · content] <color=#ebcaa2>다음 전투 승리 시 E.G.O 기프트 {reward} 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedEgogiftOnWinBattle].content
   EN: <color=#ebcaa2>Win the next battle to gain E.G.O Gift {reward}!</color>
   PL: <color=#ebcaa2>Wygraj następną walkę, aby zdobyć Dar E.G.O {reward}!</color>

92. [AI · content] <color=#ebcaa2>E.G.O 기프트 {reward} 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedEgogift].content ; dataList[id=GetImmediateConfirmedEgogifts].content
   EN: <color=#ebcaa2>E.G.O Gift {reward} obtained!</color>
   PL: <color=#ebcaa2>Zdobyto Dar E.G.O {reward}!</color>

93. [AI · content] <color=#ebcaa2>E.G.O 기프트 {reward} {stack}개 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedStackableEgogift].content
   EN: <color=#ebcaa2>E.G.O Gift {stack} {reward} obtained!</color>
   PL: <color=#ebcaa2>Zdobyto Dar E.G.O {reward} x{stack}!</color>

94. [AI · content] <color=#ebcaa2>랜덤 에고기프트 획득 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetEgogift].content
   EN: <color=#ebcaa2>Event: Random E.G.O Gift!</color>
   PL: <color=#ebcaa2>Wydarzenie: losowy Dar E.G.O!</color>

95. [AI · content] <color=#ebcaa2>다음 전투 승리 시 수감자 추가 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LevelupPersonalityOnWinBattle].content
   EN: <color=#ebcaa2>Win the next battle to recruit a Sinner!</color>
   PL: <color=#ebcaa2>Wygraj następną walkę, aby zrekrutować Grzesznika!</color>

96. [AI · content] <color=#ebcaa2>수감자 강화 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LevelupPersonality].content
   EN: <color=#ebcaa2>Event: Sinner Power-up!</color>
   PL: <color=#ebcaa2>Wydarzenie: wzmocnienie Grzesznika!</color>

97. [AI · content] <color=#ebcaa2>E.G.O 기프트 {reward} {stack}개 잃음!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseConfirmedStackableEgogift].content
   EN: <color=#ebcaa2>E.G.O Gift {stack} {reward} lost!</color>
   PL: <color=#ebcaa2>Utracono Dar E.G.O {reward} x{stack}!</color>

98. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{hpAmount}만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>{mpAmount}만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpMpDifferentAmount].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{hpAmount} HP</color> and <color=#fe4b48>{mpAmount} SP damage!</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>zadano</color> <color=#e30000>{hpAmount} HP</color> i <color=#fe4b48>{mpAmount} SP</color> <color=#ebcaa2>obrażeń!</color>

99. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpMpSameAmount].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{amount} HP</color> and <color=#fe4b48>SP damage!</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>zadano</color> <color=#e30000>{amount} HP</color> i <color=#fe4b48>SP</color> <color=#ebcaa2>obrażeń!</color>

100. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpOnly].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{amount} HP Damage!</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>zadano {amount} HP</color> <color=#ebcaa2>obrażeń!</color>

101. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>정신력 최소치로</color> <color=#ebcaa2>감소</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseMpOnlyUntilMin].content
   EN: <color=#ebcaa2>Reduce</color> <color=#fe4b48>SP to minimum value for</color> <color=#ebcaa2>{conditions}{targets}</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>SP do wartości minimalnej</color> <color=#ebcaa2>zredukowane</color>

102. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>{amount}만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseMpOnly].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>lost</color> <color=#fe4b48>{amount} SP!</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>zadano {amount} SP</color> <color=#ebcaa2>obrażeń!</color>

103. [AI · content] <color=#ebcaa2>코스트 {amount} 획득 </color>
   źródło: ChoiceEventEffect.json :: dataList[id=MirrorDungeonAcquireCost].content
   EN: <color=#ebcaa2>Cost {amount} gained</color>
   PL: <color=#ebcaa2>Zyskano Koszt {amount} </color>

104. [AI · content] <color=#ebcaa2>코스트 {amount} 소멸 </color>
   źródło: ChoiceEventEffect.json :: dataList[id=MirrorDungeonLossCost].content
   EN: <color=#ebcaa2>Cost {amount} lost</color>
   PL: <color=#ebcaa2>Koszt {amount} przepadł </color>

105. [AI · content] <color=#ebcaa2>아무 일도 일어나지 않았다.</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Nothing].content
   EN: <color=#ebcaa2>Nothing happened.</color>
   PL: <color=#ebcaa2>Nic się nie stało.</color>

106. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{hpAmount}만큼 체력</color> <color=#ebcaa2>회복</color>, <color=#80c9ff>{mpAmount}만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpMpDifferentAmount].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{hpAmount} HP</color> and <color=#80c9ff>{mpAmount} SP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono</color> <color=#00ff9c>{hpAmount} HP</color> i <color=#80c9ff>{mpAmount} SP.</color>

107. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{amount}만큼 체력</color>, <color=#80c9ff>정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpMpSameAmount].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount} HP</color> and <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono</color> <color=#00ff9c>{amount} HP</color> i <color=#80c9ff>SP.</color>

108. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>체력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpOnlyUntilMax].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed back to</color> <color=#00ff9c>Full HP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono do</color> <color=#00ff9c>pełnego HP.</color>

109. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{amount}만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpOnly].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount} HP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono</color> <color=#00ff9c>{amount} HP.</color>

110. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#80c9ff>정신력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverMpOnlyUntilMax].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed back to</color> <color=#80c9ff>Full SP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono do</color> <color=#80c9ff>pełnego SP.</color>

111. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#80c9ff>{amount}만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverMpOnly].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#80c9ff>{amount} SP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono</color> <color=#80c9ff>{amount} SP.</color>

112. [AI · content] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>최대 체력의 {amount}%만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverRatioHpOnly].content
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount}% of max HP.</color>
   PL: <color=#ebcaa2>{conditions}{targets}</color> <color=#ebcaa2>przywrócono</color> <color=#00ff9c>{amount}% Maks. HP.</color>

113. [AI · content] <color=#ebcaa2>다음 전투에서 적 웨이브 {waveNum} 감소</color>
   źródło: ChoiceEventEffect.json :: dataList[id=ReduceEnemyWave].content
   EN: <color=#ebcaa2>Enemy waves reduced by {waveNum} for the next battle</color>
   PL: <color=#ebcaa2>Liczba fal wrogów w następnej walce zmniejszona o {waveNum}</color>

114. [AI · content] 사망한 수감자 부활 및 모든 수감자 <color=#00ff9c>체력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=ReviveOutOfBattleAndRecoverHpAll].content
   EN: Revive all dead Sinners and <color=#ebcaa2>heal</color> any surviving Sinners <color=#00ff9c>to max HP</color>
   PL: Wskrzeszenie zmarłych Grzeszników oraz <color=#00ff9c>przywrócenie pełnego HP</color> <color=#ebcaa2>wszystkim Grzesznikom</color>

115. [AI · content] <color=#ff0000>전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle].content
   EN: <color=#ff0000>Combat Encounter!</color>
   PL: <color=#ff0000>Wybuch walki!</color>

116. [AI · content] <color=#ff0000>집중 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Abnormality].content
   EN: <color=#ff0000>Focused Encounter!</color>
   PL: <color=#ff0000>Wybuch walki skupionej!</color>

117. [AI · content] <color=#ff0000>위험 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Danger].content
   EN: <color=#ff0000>Risky Encounter!</color>
   PL: <color=#ff0000>Wybuch ryzykownej walki!</color>

118. [AI · content] <color=#ff0000>층 보스 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_FloorBoss].content
   EN: <color=#ff0000>Floor Boss Encounter!</color>
   PL: <color=#ff0000>Wybuch walki z Bossem Piętra!</color>

119. [AI · content] <color=#ff0000>일반 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Normal].content
   EN: <color=#ff0000>Regular Encounter!</color>
   PL: <color=#ff0000>Wybuch zwykłej walki!</color>

120. [AI · content] <color=#ebcaa2>새로운 길이 지도에 추가됨!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=UnlockHiddenRoute].content
   EN: <color=#ebcaa2>There’s a new path on the map!</color>
   PL: <color=#ebcaa2>Nowa ścieżka na mapie!</color>
