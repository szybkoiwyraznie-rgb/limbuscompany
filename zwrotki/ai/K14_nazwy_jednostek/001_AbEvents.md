# Zwrotka AI K14 — angielskie nazwy jednostek i Umiejętności w tekstach AI (E-104)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K14_nazwy_jednostek.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEvents` · elementów: 4

1. [AI · eventDesc] 신사 요정은 즐겁다는 듯 웃으며 말했어.\n"후후… 이렇게나 많이 들이켰을 줄이야."\n짧게 딸꾹거리는 소리도 올라왔지.\n"아주 살짝… 당황 했지 뭔가."\n요정은 그렇게 말하면서 손에 들고 있던 잔을 입가로 가져다 대.\n"앗! 저거, 해장 하려는 거 아냐?"\n"계속 정신을 못차리게 해야하오!"\n…요정이 잔을 기울이지 못하게 해야만 할 것 같아.
   źródło: AbEvents.json :: dataList[id=804801].eventDesc
   EN: The Fairy Gentleman spoke with a jolly laugh.\n"Huhu... Didn't think this much would be gulped down."\nA short hiccup could also be heard.\n"I admit, it caught me off guard a tiny bit... Just a tiny bit."\nThe fairy then puts the cup in his hand to his mouth.\n"Hey! Is that thing trying to sober up?"\n"We must keep the blackguard disoriented!"\n…It seems the fairy must be stopped from drinking from the cup.
   PL: Wróżkowy Dżentelmen przemówił z wesołym śmiechem.\n"Huhu... Nie myślałem, że wypije się tyle."\nSłychać też krótkie czknięcie.\n"Przyznaję, lekko mnie to zaskoczyło... Lekko."\nWróżkowy Dżentelmen przystawia trzymany w dłoni kieliszek do ust.\n"Ej! Ona próbuje się trzeźwić?"\n"Musimy trzymać tego łobuzniaka w otumanieniu!"\n…Chyba trzeba powstrzymać Wróżkowego Dżentelmena przed piciem z kieliszka.

2. [AI · failureDesc] [{0}] 수감자는 배를 높이 쳐들고 있는 요정의 앞에 섰어.\n"아, 아무리 자네라고 해도, 이것까지 나눌 수는 없지 않겠나?"\n[{0}] 수감자는 아무런 말도 하지 않아, 그저 물끄러미 쳐다볼 뿐이야.\n"…크흠."\n미동도, 하지 않아.\n"…그렇게 있어보아야 내 대답이 바뀌지는 않네만?"\n요정은 호탕하게 웃더니, 잔에 든 것을 그대로 뱃속에 털어 넣어 버렸지.\n"아무리 그대라지만, 내 간이며 쓸개를 다 내줄 수는 없지 않겠나? 하하."\n[{0}] 수감자는 풀이 죽은 채로 돌아왔어.
   źródło: AbEvents.json :: dataList[id=804801].failureDesc[#0]
   EN: [{0}] stood before the gentleman's mountainous belly.\n"Ah, I couldn't share this with you, even if you're a privileged guest."\nInstead of demanding it, [{0}] just stares into the fairy.\n"...Ahem."\nCompletely still, not moving a muscle.\n"...Standing like that won't change my answer, you know?"\nAfter vigorous laughter, the fairy gulped down all of the cup's content into his stomach.\n"As much as I care about you, I couldn't give you everything I have, could I? Haha."\nDefeated, [{0}] returned.
   PL: Grzesznik {0} stanął przed górującym brzuchem Wróżkowego Dżentelmena.\n"Ah, tego ci nawet tobie, uprzywilejowany gościu, nie mogę się podzielić."\nZamiast żądać, [{0}] po prostu wpatruje się w Wróżkę.\n"...Ahem."\nCałkowita bezruch, ani mięśniem nie poruszy.\n"...Takie stanie nic nie zmieni w mojej odpowiedzi, wiecie?"\nPo głośnym śmiechu Wróżkowy Dżentelmen wlał zawartość kieliszka prosto do brzucha.\n"Choćbym cię jak brata lubił, nie mogę oddać ci wszystkiego, co moje, prawda? Haha."\nPobity, [{0}] wrócił.

3. [AI · successDesc] [{0}] 수감자는 배를 높이 쳐들고 있는 요정의 앞에 섰어.\n"아, 아무리 자네라고 해도, 이것까지 나눌 수는 없지 않겠나?"\n[{0}]  수감자는 아무런 말도 하지 않아, 그저 물끄러미 쳐다볼 뿐이야.\n"…크흠."\n미동도, 하지 않아.\n"…아, 알겠네! 조금이라면… 나누어 주지."\n[{0}] 수감자는 고개를 가로 저었어.\n"설마, 전부 내놓으라는 건가?"\n[{0}] 수감자는 고개를 끄덕였어.\n"자넨…"\n"후, 하하. 알겠네. 내가 졌군. 가져가시게나."\n[{0}] 수감자는 그제야 엷게 웃으며 잔을 받았어.
   źródło: AbEvents.json :: dataList[id=804801].successDesc[#0]
   EN: [{0}] stood before the gentleman's mountainous belly.\n"Ah, I couldn't share this with you, even if you're a privileged guest."\nInstead of demanding it, [{0}] just stares into the fairy.\n"...Ahem."\nCompletely still, not moving a muscle.\n"...A-Alright, alright! I can give you... a little bit."\n[{0}] shook their head.\n"Are you... telling me to give you all of it?"\nThe Sinner nodded.\n"You..."\n"Fuu, haha. Fine, I've lost. You can have this."\n[{0}] finally made a light smile as they claimed the cup.
   PL: Grzesznik {0} stanął przed górującym brzuchem Wróżkowego Dżentelmena.\n"Ah, tego ci nawet tobie, uprzywilejowany gościu, nie mogę się podzielić."\nZamiast żądać, [{0}] po prostu wpatruje się w Wróżkę.\n"...Ahem."\nCałkowita bezruch, ani mięśniem nie poruszy.\n"...A-alright! Mogę oddać... trochę."\nGrzesznik {0} potrząsnął głową.\n"Myślisz, że oddam ci wszystko?"\nGrzesznik {0} skinął głową.\n"Ty..."\n"Fu, haha. Dobrze. Poddaję się. Weź."\nGrzesznik {0} dopiero teraz uśmiechnął się lekko, odbierając kieliszek.

4. [AI · title] 사백 송이 장미
   źródło: AbEvents_Refraction5.json :: dataList[id=863301].title
   EN: Four-hundred Roses
   PL: Czterysta Róż
