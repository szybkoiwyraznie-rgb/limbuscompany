# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `StageNode` · elementów: 8

1. [AI · title] 부선장
   źródło: StageNode-a1c5p1.json :: dataList[id=10509].title
   EN: The First Mate
   PL: Zastępca kapitana

2. [AI · desc] 싱클레어의 활약으로 그들의 보스가 있는 방을 알아냈다. 자신을 쌍갈고리 해적단의 부선장이라고 소개하는데…
   źródło: StageNode-a1c5p1.json :: dataList[id=10510].desc
   EN: We learned where the boss's room was, all thanks to Sinclair. She introduced herself as the first mate of the Twinhook Pirates...
   PL: Dzięki Sinclairowi odnaleźliśmy właściwe drzwi. Czekająca w środku kobieta przedstawiła się jako zastępca kapitana Piratów Dwóch Haków…

3. [AI · title] 부선장 2
   źródło: StageNode-a1c5p1.json :: dataList[id=10510].title
   EN: The First Mate 2
   PL: Zastępca kapitana 2

4. [AI · desc] 쌍갈고리 해적단의 부선장, 스미로부터 납치된 LCCB 부서의 팀장이라는 자가 잡혀있는 위치를 전달받았다. 이스마엘은 확실한 몰살을 원하는 것 같았지만… 나는 몸을 던지면서까지 막았다. 논리적으로 설명할 수도, 납득시킬 수도 없었지만, 후회는 없다.
   źródło: StageNode-a1c5p1.json :: dataList[id=10511].desc
   EN: Smee, first mate of the Twinhook Pirates, told us where they were keeping the captured LCCB Team Leader. Ishmael wanted to leave no loose threads behind... But I stopped her, even if it meant putting myself in danger. I have no logical explanation for what I did, nor could I convince Ishmael... But I don't regret what I did.
   PL: Smee, zastępca kapitana Piratów Dwóch Haków, zdradziła nam miejsce przetrzymywania kierownika zespołu LCCB. Ishmael chciała wybić piratów co do nogi, lecz własnym ciałem zastąpiłem jej drogę. Nie potrafiłem jej tego logicznie wytłumaczyć, ale nie żałuję swojej decyzji.

5. [AI · desc] 쌍갈고리 해적단들이 우리를 뒤쫓고 있었다. 이스마엘의 제안에 따라 우리가 먼저 그들의 배로 넘어가기로 했다.
   źródło: StageNode-a1c5p1.json :: dataList[id=10517].desc
   EN: The Twinhook Pirates were tailing us. I decided to follow Ishmael's advice and board their ship first before they did ours.
   PL: Na ogonie siedzieli nam Piraci Dwóch Haków. Za radą Ishmael postanowiliśmy pierwsi wedrzeć się na ich pokład.

6. [AI · title] 버틀러
   źródło: StageNode-a1c6p1.json :: dataList[id=10611].title
   EN: Butlers
   PL: Butlerzy

7. [AI · title] 데드레빗츠
   źródło: StageNode-a1c6p1.json :: dataList[id=10617].title
   EN: The Dead Rabbits
   PL: Dead Rabbits

8. [AI · title] 데드레빗츠 2
   źródło: StageNode-a1c6p1.json :: dataList[id=10618].title
   EN: The Dead Rabbits 2
   PL: Dead Rabbits 2
