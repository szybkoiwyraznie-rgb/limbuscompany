# -*- coding: utf-8 -*-
# pv_batch4: odzywki PersonVoice — partia 4 (do Canto V): Meursault [Liu S6, W Corp. L2, N Corp. Wielki Młot, Warsztat Różanego Klucza, R Corp. 4 Pack Nosorożcy] + Hong Lu [Kurokumo Wakashu, Gang Kongkongi, Liu S5, K Corp. Ekstrakcja 3. Klasy, W Corp. L2, Biuro Haka].
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUT_JSON = ROOT / "pv_batch4.json"
OUT_MD = ROOT / "pv_batch4.md"

FIELD_LABELS = {
    "get": ("Pozyskanie Persony", "Identity Acquisition"),
    "lobby_morning": ("Poranne pozdrowienie", "Morning Greeting"),
    "lobby_noon": ("Południowe pozdrowienie", "Afternoon Greeting"),
    "lobby_night": ("Wieczorne pozdrowienie", "Evening Greeting"),
    "smalltalk1": ("Rozmowa #1", "Chatter #1"),
    "smalltalk2": ("Rozmowa #2", "Chatter #2"),
    "smalltalk3": ("Rozmowa #3", "Chatter #3"),
    "smalltalk4": ("Rozmowa po Uptie #1", "Post-Uptie Chat 1"),
    "smalltalk5": ("Rozmowa po Uptie #2", "Post-Uptie Chat 2"),
    "neglect": ("Bezczynność", "Idle"),
    "formation": ("Wysłanie", "Deployment"),
    "battleentry": ("Wejście na etap", "Stage Entry"),
    "battle_select": ("Podgląd w bitwie", "Viewed in Battle"),
    "battle_endcommand": ("Rozpoczęcie ataku", "Commencing Attack"),
    "battle_break": ("Pochwianie", "Staggered"),
    "battle_enemy_break": ("Pochwianie wroga", "Enemy Stagger"),
    "battle_kill": ("Zabójstwo wroga", "Enemy Killed"),
    "battle_dead": ("Śmierć", "Death"),
    "battle_allydead": ("Śmierć sojusznika", "Ally Death"),
    "choice_success_p": ("Test zdany", "Check Passed"),
    "choice_fail_n": ("Test niezdany", "Check Failed"),
    "battle_clear": ("Okrzyk zwycięstwa", "Victory Cry"),
    "battle_clear_ex": ("Spełnienie dodatkowych warunków", "Extra Conditions Fulfilled"),
    "battle_defeat": ("Jęk przegranej", "Defeat Wail"),
    "gacksung": ("Uptie", "Uptying"),
}

RAW = {
"Voice_Meursault_LiuAsso6_10502": {
"get": "Jeśli potrzebujesz ognia, dostarczę go.",
"lobby_morning": "Otworzyłem oczy, bo nadszedł czas wstania. Nie ma potrzeby zdumiewać się, jak wcześnie wstaję.",
"lobby_noon": "W wolnym czasie pomagam innym w ich treningu. Początkowo robiłem to tylko dla jednej osoby, ale z czasem stało się to rutyną.",
"lobby_night": "Mogę rozjaśnić twoje otoczenie, jeśli nie lubisz ciemności. Mój ogień jest najjaśniejszy w Sekcji 6.",
"smalltalk1": "Jeśli sprawy nie idą dobrze… zaczyna się od uważnego zbadania problemu.",
"smalltalk2": "Inni często oceniają moją rzadkość słowa jako duszącą. Ponieważ nie jest to czynnik negatywny, nie przykładam aktywnych starań, by to zmienić.",
"smalltalk3": "Przybyłem tu i spotkałem cię, bo nadszedł czas… Podobnie Złotą Gałąź znajdziemy, gdy nadejdzie właściwa pora.",
"smalltalk4": "Sądząc po dotychczasowym doświadczeniu zarządczym, ktoś o twoim formacie powinien z łatwością stworzyć płomień. Jeśli chcesz…",
"smalltalk5": "Nie pozwól, by utrata pamięci zbyt cię rozpraszała. Jestem pewien, że moment odzyskania nadejdzie naturalnie.",
"neglect": "Możesz mnie zostawić, jeśli jesteś gdzieś pilnie potrzebny.",
"formation": "Jeśli ognia pragniesz.",
"battleentry": "Jeśli potrzebujesz tego mojego ognia.",
"battle_select": "Nie posuwa się dobrze?",
"battle_endcommand": "Podążaj za moim ogniem.",
"battle_break": "Nkh!",
"battle_enemy_break": "Zdaje się, poszło dobrze.",
"battle_kill": "Naturalny rezultat.",
"battle_allydead": "Gdyby tylko ogień był intensywniejszy…",
"choice_success_p": "Rozświetliłem ścieżkę, jak wymagano.",
"choice_fail_n": "Ognie są podatne na nagłe porywy.",
"battle_clear": "Udało mi się zobaczyć, gdzie uderzyć.",
"battle_clear_ex": "Tak, spodobał mi się ogień, który udało mi się teraz wzniecić.",
"battle_defeat": "W porządku. Pojąłem problem.",
"gacksung": "Będę dążyć, by stać się ostrzejszym płomieniem.",
},
"Voice_Meursault_Wcorp_10503": {
"get": "Powiedz mi swój cel, a odprowadzę cię tam.",
"lobby_morning": "Wiele rzeczy przerasta moje pojmowanie, a jedną z nich są spóźnienia do pracy. Uważam, że punktualne przybycie jest podstawowym wymogiem dla pracownika.",
"lobby_noon": "Często wystawiam się na światło słoneczne o tej porze. Może to wynikać z tego, że natura mojego zajęcia uniemożliwiała mi częste jego oglądanie.",
"lobby_night": "Niewielu ludzi lubi ze mną rozmawiać. To czyniłoby z ciebie osobnika osobliwego, Zarządco.",
"smalltalk1": "Znam się na trupach. Znajomość nie gwarantuje jednak przyjemności.",
"smalltalk2": "Don Quixote mówi, że jest dumna z dołączenia do W Corp. Znalazłem to dość ciekawym.",
"smalltalk3": "Jeśli kiedykolwiek pojedziesz pociągiem WARP, możesz mi dać znać, Zarządco. Osobiście zbiorę twe części.",
"smalltalk4": "Jeśli współczucie innym jest rzeczywiście aż tak ważne… powinny były zawrzeć to w wytycznych spółki.",
"smalltalk5": "W Corp. widziało wyjątkowo dużo odejść. Odchodzący pracownicy mieli zawsze obfite ilości łez i śliny na twarzach. Nie przykładam aktywnych starań, by pojąć ich zachowanie.",
"neglect": "Pilnuj, by wrócić na czas.",
"formation": "Zrozumiano. Zaprowadzę cię do celu.",
"battleentry": "Ku naszemu celowi.",
"battle_select": "Jesteś z pewnością osobliwym osobnikiem.",
"battle_endcommand": "Usuwam przeszkody.",
"battle_break": "Hmpfh!",
"battle_enemy_break": "Nie jestem specjalnie rozbawiony.",
"battle_kill": "Nie będę musiał zbierać tych szczątków.",
"battle_allydead": "Zbiorę ich szczątki później.",
"choice_success_p": "Jedynie trzymałem się procedur.",
"choice_fail_n": "Tego nie było w procedurach.",
"battle_clear": "Trupy tutaj są trwalsze niż te, z którymi pracuję.",
"battle_clear_ex": "Wszystkie zostały pocięte na odpowiednie kawałki.",
"battle_defeat": "To konieczny krok ku zaznajomieniu.",
"gacksung": "Awansowanie… Do tego przywykłem.",
},
"Voice_Meursault_Ncorp_10504": {
"get": "Oto młot Tej, Której Ściska.",
"lobby_morning": "Porę dojrzałą uważam, by kazać ciału. Sugeruję, byś także wziął udział w zebraniu, by wspomóc oczyszczenie swego umysłu.",
"lobby_noon": "Nie przewidziałem spotkania z tobą o tej porze. Jeśli masz jakieś troski dotyczące twej pracy, nie wahaj się mnie poinformować.",
"lobby_night": "Sugeruję wcześniejsze udanie się na spoczynek, byś mógł zachować swoje siły. Co do mnie… jest sprawa, która wymaga, bym był ściskany.",
"smalltalk1": "Najwyższym honorem jest wspierać Tę, Którą Ściska. Wciąż nie zapomniałem momentu, w którym zostałem na to mianowany.",
"smalltalk2": "Więc ciekawi cię ten gwóźdź. Ten służy do wyrobu puszkowanych doznań Korp. N. Co do jego użycia… Najlepiej będzie, jeśli zobaczysz, gdzie jest używany, sam.",
"smalltalk3": "Tę maskę wkazała mi Ta, Która Ściska. Ta, którą nosiłem w przeszłości, nie mogła już ukryć rur niosących płyn życia.",
"smalltalk4": "…Zdaje się, że jest ktoś, kto od niedawna trzyma uwagę Tej, Której Ściska. Chodzi o coś związanego z potencjałem, by służyć jako Gwóźdź. Chciałbym wiedzieć, jak wyznaczasz, kogo mianować. Proszę, podziel się swoją mądrością.",
"smalltalk5": "Jestem jedynie Młotem, służącym pojedynczemu Gwoździowi. Choć Ta, Która Ściska nalega, bym uczył tamtego ucznia, ziarna o obliczu Gwoździa… Nie. Skoro Ta, Która Ściska rozkazuje, to ja mam iść za tym.",
"neglect": "Młot zawsze czeka na miejscu, gotów być ściskanym.",
"formation": "Jestem tu.",
"battleentry": "Oni nie spoczną pod ziemią.",
"battle_select": "Słucham twoich słów.",
"battle_endcommand": "Będziesz żałować.",
"battle_break": "Taka słaba wiara.",
"battle_enemy_break": "Bezwartościowy opór.",
"battle_kill": "Heretyk został oczyszczony.",
"battle_dead": "Młot… będzie cię ścigał do końca…",
"choice_success_p": "Bo Ta, Która Ściska rozkazała mi odnieść sukces.",
"choice_fail_n": "To była wina mojej niezdolności.",
"battle_clear": "Jeśli Ta, Która Ściska jest zadowolona, to dla mnie dość.",
"battle_clear_ex": "To znakomite zwycięstwo poświęcam Tej, Której Ściska.",
"battle_defeat": "To wszystko… wina mojej słabości…",
"gacksung": "Choć uważam się za zawsze zbyt nędznego, by zasługiwać na takie uznanie, przyjmę, jeśli nalegasz.",
},
"Voice_Meursault_Kcorp_10505": {
"get": "Hm… Nowe zlecenia można składać po lewej— Ah, ty mnie przywołałeś.",
"lobby_morning": "…Czy… poranek? C'est étrange. Nie pamiętam, bym wybijał kartę.",
"lobby_noon": "Pozwól mi… na chwilę drzemki. Ty możesz… zjeść lunch pierwszy…",
"lobby_night": "Moje wieczory zajmują głównie zlecenia plenerowe. Ah, odprężałem się wcześniej dziś, więc nic się nie stało.",
"smalltalk1": "Zająłem się zadaniem, o którym mówiłeś. Aktualnie mam zlecenia od czterech osób, więc jeśli masz kolejną prośbę… Będzie musiała poczekać, aż skończę z tymi.",
"smalltalk2": "Minęło… niemało czasu, odkąd ostatnio wybiłem kartę. Nie mogę jednak wyjść, póki powierzona mi praca nie jest skończona.",
"smalltalk3": "Ciekawi… cię ten napój, widzę. Nie, to nie jest mój gust. To po prostu jedyna metoda, jaką mam, by szybko odgonić wyczerpanie.",
"smalltalk4": "Zrobisz… część mojej pracy za mnie? Nie pojmuję. Te zlecenia są moją odpowiedzialnością. Nie ma potrzeby dzielić mój ciężar.",
"smalltalk5": "Obciążenie pracą nie zawsze było takie ciężkie. Gdy inni porzucali swoją pracę na mnie, po prostu okazywałem zdolność jej udźwignięcia.",
"neglect": "…… (Chrapie cicho)",
"formation": "Widzę, że mnie potrzebujesz.",
"battleentry": "Podejmuję zlecenie zewnętrzne.",
"battle_select": "Przypuszczam, że masz prośbę.",
"battle_endcommand": "Entendu, zrobię.",
"battle_break": "Gasp.",
"battle_enemy_break": "Zlecenie stopniowo zbliża się do ukończenia.",
"battle_kill": "Jeden został załatwiony.",
"battle_dead": "Ah… Pozwól mi… chwilę odpocząć…",
"choice_success_p": "Wygląda na to, że… zdołam wyjść z pracy na czas.",
"choice_fail_n": "To potwierdziło, że… czekają mnie nadgodziny.",
"battle_clear": "Zlecenie ukończone. Wracam do biura.",
"battle_clear_ex": "Zlecenie ukończone. …Mówisz, że dziś mogę wrócić do domu. Entendu. Ouf…",
"battle_defeat": "Sprawy… się skomplikowały.",
"gacksung": "Hm. Podwyższasz mi pensję. Entendu. W takim razie wybacz mi, bo mam sprawy do załatwienia…",
},
"Voice_Meursault_Rcorp_10506": {
"get": "Jestem gotowy. Pozwól, że zajmę szpice.",
"lobby_morning": "Każdego poranka czuję, jakbym świeżo się wykluty.",
"lobby_noon": "Południe — pora treningu manewrów. Co do lunche, jadłem coś prostego.",
"lobby_night": "Noc przynosi z powrotem wspomnienia mojej selekcji.",
"smalltalk1": "Ten skafander...? Przykro mi, ale tylko Drużyna Nosorożców może używać tego skafandra. Nie podniesiesz palca bez specjalnej procedury pozwalającej skafandrowi wykryć twe bioelektryctwo, a co dopiero znosić jego ciężar.",
"smalltalk2": "Jesteśmy szpicami pola bitwy. Bronimy tych, którzy pracują z nami, i rozbijamy linie wroga.",
"smalltalk3": "Trening może zdawać się nadmiernie częsty... lecz wszystko jest konieczne. Nieprzewidziane wysłanie może nadejść w każdej chwili. ...Mało kto z nich jednak wygląda na entuzjastycznie nastawionego.",
"smalltalk4": "Szczerze mówiąc, niewielu brakuje doświadczenia bojowego. Wstąpienie do R Corp. znaczy, że wkrótce będzie go pod dostatkiem, dlatego… Nie pragnę jednak wracać do nich pamięcią.",
"smalltalk5": "Łamanie i rozrywanie samego siebie to okropnie nieprzyjemne doświadczenie. Rozumiem jednak jego konieczność… Mam nadzieję, że nigdy sam tego nie doświadczysz.",
"neglect": "To zdaje się być dobry czas na beztlenowy wysiłek.",
"formation": "Ruszamy.",
"battleentry": "Rozpoczynam... sprężanie skafandra.",
"battle_select": "Nie jest tu bezpiecznie.",
"battle_endcommand": "Haah!",
"battle_break": "Hnnh...",
"battle_enemy_break": "Ich linie są przerwane.",
"battle_kill": "Potwierdzam ustanie aktywności biologicznej.",
"battle_dead": "Ah... czy muszę powtórzyć proces selekcji...?",
"choice_success_p": "Wybranie mnie przynosi sukces.",
"choice_fail_n": "Nie przewidziałem... tego rezultatu.",
"battle_clear": "Wystarczający rezultat. Naprawię dzisiejsze błędy dodatkowym treningiem.",
"battle_clear_ex": "Skazitelny rezultat. Wynik możliwy dzięki surowemu procesowi selekcji Wylęgarni.",
"battle_defeat": "Brakowało mi... doświadczenia bojowego... Będę odesłany do Wylęgarni, tedy...",
"gacksung": "Zrozumiano. Przyniosę ci rezultaty tak dobre, jak twe wsparcie.",
},
"Voice_Honglu_Kurokumo_10602": {
"get": "Mogę iść za twoimi rozkazami bez problemu~ Posłuszeństwo to jednak może za wysoko poprzeczka~",
"lobby_morning": "Kiedy jest się zbyt zmęczonym, by wstać, najlepiej może zostać i odprężyć się~",
"lobby_noon": "W cudowne dni… czasem kąpię się w blasku słońca. Lubię ciepło, którym mnie otula.",
"lobby_night": "Gdy zmierzch zapada, a nawet księżycowy blask okryty jest chmurami… Spójrz, naprawdę zlewa się z cieniami, prawda?",
"smalltalk1": "Zawsze zabawnie jest cięć rzeczy. Robienie tego z obowiązku… dość gasi jednak nastrój.",
"smalltalk2": "Zagadką jest, jak ludzie tak się obsesyjnie klepią do tego, co posiadają. Gdyby tylko potrafili pielęgnować ducha hojności.",
"smalltalk3": "Wolę mieć autonomię w wyborze przeciwnika. Robienie wciąż tego, co ci każą… To skończyłoby się bezsensownym życiem.",
"smalltalk4": "Jesteś jedynym, którego traktuję ze szczerym szacunkiem, Wielmożny Dante. Nie zwracałbym się do ciebie 'wielmożny', gdybym nie czuł szczerze, że zasługujesz na ten tytuł.",
"smalltalk5": "Wielmożny Dante, to, co w tobie lubię… to że nie wymagasz, bym ci się kłaniał. Przyjmowanie rozkazów od szefa z grzecznie wygiętymi plecami… To tak naprawdę zabawne tylko w filmach, nie?",
"neglect": "Gdzieś się podział, Wielmożny Dante? Ukryłeś się między chmurami?",
"formation": "Skoro takie twe rozkazy~",
"battleentry": "Czy mogę ich pociąć, jak mi się podoba?",
"battle_select": "Ah, ty tu jesteś, Wielmożny Dante~",
"battle_endcommand": "Nie będzie to tak zabawne, ale zrobię to~",
"battle_break": "Mmpf!",
"battle_enemy_break": "Myślę, że następnym razem mógłbym dać radę lepiej?",
"battle_kill": "Cóż za radość cięć~",
"battle_allydead": "Nie zazdroszczę ci tamtej perspektywy, Wielmożny Dante~",
"choice_success_p": "Mówiłem: idę za twoimi rozkazami bez problemu~",
"choice_fail_n": "Mmm… Nieważne~ W końcu szedłem za twoimi rozkazami, prawda?",
"battle_clear": "Czyż moje szermowanie nie było błyskotliwe w oglądaniu? Huhu…",
"battle_clear_ex": "Po prostu posłałem ich tam, gdzie ich miejsce— ścinając jedynie to, co widziałem~",
"battle_defeat": "Ostrze musiało się trochę stępić~",
"gacksung": "Dziękuję. Czy jest coś jeszcze, co chciałbyś, żebym ściął?",
},
"Voice_Honglu_Kongkong_10603": {
"get": "Kto wybrał, by mnie tu przywlec? Myślisz, że podołasz konsekwencjom?",
"lobby_morning": "Świt to nie moja pora. Ciekawi mnie, czemu ludzie postanawiają marnować energię wstając wcześnie?",
"lobby_noon": "Wow~ Cóż za wspaniały dzień na okaleczenia~ Prawdaż, Dante? …Aha, żartowałem, rzecz jasna.",
"lobby_night": "Słyszałem, że Rodya jest dość zręczną hazardzistką, tak jest? Może zaproszę ją na partyjkę czy dwie?",
"smalltalk1": "Dante, co powiesz na zmianę tej szarugowej odzieży w coś bardziej unikatowego, co lepiej przystoi zarządcy? Mogę ci pożyczyć trochę ubrań, jeśli chcesz.",
"smalltalk2": "No więc… Nie gniewasz się na mnie ani nic podobnego, prawda, Dante? Nie widzę twej miny, więc trochę mnie to gryzie~",
"smalltalk3": "Jak trzyma się nóż? To proste. Chwycić jak lubisz i wymachiwać w górę, w dół i naokoło, jak podpowiadają zachcianki.",
"smalltalk4": "Wiesz, szczęście… to coś, co się zarabia. Życie nie podaje ci głównej wygranej, jeśli po prostu siadasz i czekasz~",
"smalltalk5": "Przedstawię ci moich kumpli później~ Bywają obrzejni w gadaniu, ale wszyscy są mili, gdy się ich pozna~",
"neglect": "Nooo, wygląda na to, że ktoś nie ceni własnego życia, co?",
"formation": "Moja kolej?",
"battleentry": "Pora na rozgrzewkę~",
"battle_select": "Potrzebujesz mej pomocy, Dante?",
"battle_endcommand": "Mam nadzieję, że szczęście jest po mojej stronie~",
"battle_break": "Unk!",
"battle_enemy_break": "No i jak, Dante? Widziałeś?",
"battle_kill": "Aż nazbyt proste~",
"battle_allydead": "Może powinienem był pożyczyć odrobinę swego szczęścia?",
"choice_success_p": "Szczęście idzie w parze z zręcznością.",
"choice_fail_n": "Hmm… Fortuna nie jest po mojej stronie.",
"battle_clear": "No cóż, to była w zasadzie dziecinna zabawa~",
"battle_clear_ex": "Och, już z nimi skończyliśmy~ Mogę iść teraz, prawda?",
"battle_defeat": "To… niemożliwe~?",
"gacksung": "Och, schlebiasz mi~ Nie powiem jednak nie~",
},
"Voice_Honglu_LiuAsso5_10604": {
"get": "Co powiesz, żebyśmy napili się razem? Rozgrzeje cię to od razu~",
"lobby_morning": "Jesteś wczesnym ptakiem, widzę~ Odrobina gnuśności by nie zaszkodziła, wiesz?",
"lobby_noon": "Filiżanka herbaty to po tłustym posiłku rzecz konieczna~ Więc, raczyłbyś sobie zaparzyć?",
"lobby_night": "Udajesz się na nocny spoczynek? Och… Ta odzież toż wcale nie wygląda na wygodną bieliznę nocną… Trzeba będzie pożyczyć ci jedną z moich jedwabnych szat~",
"smalltalk1": "To, co robię w pracy, jest w większości tym samym co moje zwykłe treningi… A jednak nie mogę nie czuć zmęczenia, kiedy to praca.",
"smalltalk2": "Nie przepadam za fizyczną pracą. Odczuwam jej ochotę tylko od czasu do czasu… Zaparzanie herbaty jest o wiele zabawniejsze. W domu rodzinnym niejedna okazja wymagała ode mnie ruchu, czy chciałem czy nie… Haha!",
"smalltalk3": "Jak rozpalić ogień...? Kluczem jest nie pytać jak. Nie było użytku z rozważania takich rzeczy, mówię ci~",
"smalltalk4": "Interesują cię moje liście herbaty? Oczywiście, mogę cię nauczyć~ Ah… Powinienem wspomnieć, że moje zestawy do herbaty i zaparzane napary potrafią być dość kosztowne… Um, wszystko z tobą w porządku?",
"smalltalk5": "Jeśli interesuje cię ćwiczenie naszych sztuk walki, mógłbym pomóc~ Zresztą, pouczałem już paru moich wspólników z Sekcji 6~ Jestem pewien, że będę dobrym nauczycielem!",
"neglect": "Hmm… Cóż za cudowny zapach wydzielają promienie słońca~",
"formation": "Z ciepłem—czasem żarem.",
"battleentry": "Czas płonąć jaśniej, prawda?",
"battle_select": "Czy jest coś, co chcesz powiedzieć?",
"battle_endcommand": "Z wdziękiem!",
"battle_break": "Ojej…",
"battle_enemy_break": "Ich równowaga jest złamana!",
"battle_kill": "Płonie jasno!",
"battle_dead": "No, przydałby mi się… naprawdę… ciepły kubek… herbaty.",
"choice_success_p": "Poszedłem za ładnym zapachem.",
"choice_fail_n": "Nic dziwnego, że smak był nieprzyjemny…",
"battle_clear": "Hm~ To dało mi dobry ruch.",
"battle_clear_ex": "Och~ Zdaje się, rozpaliłem się odrobinę bardziej, niż oczekiwałem. Ahahah…",
"battle_defeat": "No dobrze, przenieśmy się gdzie indziej na herbatę. Takie rzeczy po prostu się czasem zdarzają, nie?",
"gacksung": "Rozumiem~ Zdążyłem już się zastanawiać, kiedy poruszysz tę sprawę~",
},
"Voice_Honglu_Kcorp_10605": {
"get": "Hmm... Więc mam ekstrahować wszystkich w zasięgu wzroku, tak?",
"lobby_morning": "Trudno rozróżnić, czy na zewnątrz dzień, czy noc. Poza porami, kiedy ekstrakcja jest potrzebna... zawsze tu zostaję.",
"lobby_noon": "Rozumiem... Więc teraz jest dzień? To przywołuje wspomnienia. Kiedyś leniwie piłem to o tej porze dnia.",
"lobby_night": "Ah, byłem świadom, że jest noc. Personel na nocnej zmianie złożył właśnie wizytę.",
"smalltalk1": "Poza sytuacjami, gdy jesteśmy potrzebni... My, personel Ekstrakcji 3. Klasy, musimy upewnić się, że nasze ciała nadają się do typu i stężenia ampuli HP, jaka ma być podana.",
"smalltalk2": "Ampule regeneracji to tak wygodny wynalazek... Tak jak ta, mogą służyć do utrzymania nas w zdrowiu i załatania każdej rany~ A stężenie można zmienić, by wywołać zgniliznę u naszych wrogów.",
"smalltalk3": "Ah... Nie lubię walczyć z maszynami. Ostrze na mej broni reaguje tylko na tkanki organiczne, więc na stali nie działa aż tak dobrze~",
"smalltalk4": "Zastanawiasz się, jak skończyłem w tej robocie? Haah~ Czuję się to jak sprzed wieków... Chyba babka mnie tu wysłała, każąc odtąd tu pracować. No, jakiż inny powód mógłby być?",
"smalltalk5": "Oto sekret... Prawda jest taka, że jeden z tutejszych dygnitarzy zna moją rodzinę! Huhu, czy to to, co zwą nepotyzmem, ciekawe?",
"neglect": "Nie pogadasz ze mną dłużej? Jaka szkoda~",
"formation": "Jestem gotowy w każdej chwili.",
"battleentry": "Wchodzę.",
"battle_select": "Jestem teraz zajęty~ Ale zrobię sobie czas, by wysłuchać, co mówisz.",
"battle_endcommand": "Przeprowadzam ekstrakcję.",
"battle_break": "Ojej.",
"battle_enemy_break": "To będzie trudne do wydobrania się.",
"battle_kill": "Rozpłynąłeś się w kałużę, co?",
"battle_dead": "Och… Czyżbym… przedawkował… ampulę…?",
"choice_success_p": "Huhu, nie zabrało to ani chwili.",
"choice_fail_n": "Mm... To nie tak, jakby personel ekstrakcji zwykle to robił, tak?",
"battle_clear": "Haah~ Miło było odetchnąć świeżym powietrzem po raz pierwszy od dawna.",
"battle_clear_ex": "Huhu, to było znakomite, jeśli mogę tak rzec. Czy mogę dostać odrobinę wolnego przed powrotem?",
"battle_defeat": "Ojej... Przypuszczam, że powinni byli wezwać posiłki.",
"gacksung": "Czy to... rozkaz wysłania? Będziesz mnie przywoływał częściej w przyszłości? Cóż za wspaniale~ Strasznie się nudziłem.",
},
"Voice_Honglu_Wcorp_10606": {
"get": "Tamte pociągi WARP bywają raczej ciasne, nie uważasz?",
"lobby_morning": "Nie mam większych kłopotów ze wstaniem rano... Ale robienie tej samej pracy dzień w dzień szybko się zestarzało.",
"lobby_noon": "Mmm~ Dziś ładna pogoda! Sklep, który odwiedziłem, serwuje też świetne napoje. ... Muszę jednak wrócić do środka i przygotować się do sprzątania kolejnych pociągów.",
"lobby_night": "Wiesz, czasem gubię rachubę czasu, pracując późno w noc dla tamtych nocnych pociągów. Perony pociągów zawsze tak jasno oświetlone i takie tam.",
"smalltalk1": "Babka kazała mi tu pracować, ale robiąc te same rzeczy w kółko, bywa odrobinę nudno~",
"smalltalk2": "Zastanawiam się, czy kiedykolwiek dostaniemy spółkowe wycieczki? Jesteśmy agentami od sprzątania pociągów, więc byłoby to całkiem stosowne. Oh, nie żebym chciał jechać pociągami WARP, rzecz jasna~",
"smalltalk3": "Aw~ Wszyscy robią się coraz cichsi. Ich twarze też wyglądają ponuro... Ciekawe, czy krąży grypa?",
"smalltalk4": "Uff... Wszyscy znowu w kawałkach. Podobno był raz taki czas, kiedy pasażerowie modlili się na swoich miejscach, wszyscy mili i potulni. Ależ łatwa to musiała być robota!",
"smalltalk5": "Czy sprzątanie pociągów jest trudne? No... bywa, kiedy chodzi o sprzątanie osobliwszych pasażerów. Oh, chodziło ci o psychikę? Hm... Nie, to po prostu praca, prawda? Nie rozmyślam o tym aż tak.",
"neglect": "Mm, sprawdzę listy od mojej rodziny, jeśli nie przeszkadza ci to~",
"formation": "Jestem całkiem gotowy do sprzątania~",
"battleentry": "Czas zacząć sprzątać.",
"battle_select": "Ojej~ Nie wypada wchodzić, kiedy sprzątamy.",
"battle_endcommand": "Zajmuję się problematycznymi pasażerami.",
"battle_break": "Au!",
"battle_enemy_break": "Zachowaj spokój i leż, no~",
"battle_kill": "Dobrze, zanieśmy ich kończyny i torsy tutaj~",
"battle_dead": "Ah... To miało być... proste sprzątanie...?",
"choice_success_p": "Hmhmm. To było proste.",
"choice_fail_n": "Dziwne... Podręczniki uczyły mnie robić to w ten sposób.",
"battle_clear": "Dobrze, skoro to za nami, powinienem zajrzeć do kawiarni na krótką przerwę.",
"battle_clear_ex": "Ohh~ Dzisiejszą robotę skończyliśmy o wiele szybciej niż zwykle, nie? Może jesteś stworzony na agenta oczyszczania~",
"battle_defeat": "Pasażerowie byli tym razem odrobinę za hałaśliwi...",
"gacksung": "Oh, czy to nowa lekcja? Mam nadzieję, że tym razem o czymś nowym~",
},
"Voice_Honglu_Hook_10607": {
"get": "Wow~ W tym Biurze można po prostu zabijać ludzi na lewo i prawo i dostawać za to pochwały?",
"lobby_morning": "Minęło sporo czasu, odkąd zjadłem śniadanie nie dygocząc z zimna~ Przywykłem jeść na ulicach.",
"lobby_noon": "My, my~ Chyba nabawiłem się skurczy mięśni, rozrywając wczoraj tak wiele ludzi~ Powinienem naprawdę przestać dawać się porywać cudzemu ekscytowaniu.",
"lobby_night": "Uwielbiam te ciemne pory dnia. Nie tylko sprzyja to mojemu fachu, ale też zabawnie jest niepokoić ludzi w cieniach~ To najbardziej rozrywkowa pora dnia, prócz Nocy na Zaułkach.",
"smalltalk1": "Cóż za miły gość nasz reprezentant, zbierający ludzi z zabójczych Syndykatów jak nasz. Nigdy nie wyobrażałem sobie, że ludzie tacy jak my będą pracować jako Fixerzy!",
"smalltalk2": "Biuro Haka... Hm. Nie wiem, jak długo będę tu pracował. To jeszcze długa droga... Ale wiesz, jakie bywają Biura. Tak łatwo, jak się je zakłada, równie łatwo się zamykają bez ostrzeżenia.",
"smalltalk3": "Nie sądzę, by nazwa naszego Biura była jakoś specjalnie pamiętliwa. Nawet kiedy się przedstawiam, rzadko zdaje się kojarzyć ludziom...?",
"smalltalk4": "Hm, hm. Nie mów tak cicho. To odrobinę... irytujące. Nie sprawiajmy, by twoja śmierć była jeszcze boleśniejsza, hm?",
"smalltalk5": "Ten bioniczny sprzęt z tamtego Warsztatu jest naprawdę poręczny. Podobno łatwiejszy do założenia niż inne. I poruszają się właśnie jak moje własne kończyny. Rozrywanie, darcie, zdobienie... Ma mnóstwo zastosowań~",
"neglect": "Mm~ Znów przestój. Czy naprawdę mają dla nas tak mało pracy?",
"formation": "Mamy kontrakt?",
"battleentry": "Ileż dziś mam podrzeć i rozedrzeć?",
"battle_select": "Ah, nie wypadało ich tak powiesić?",
"battle_endcommand": "Chodź... tu!",
"battle_break": "Ojej...",
"battle_enemy_break": "Hmm~ Nie ma sensu przeciągać.",
"battle_kill": "Skończmy z tym, dobrze?",
"battle_dead": "Oh... oni... przewidywali moje ruchy...",
"choice_success_p": "Hm, to było łatwe. Ja się wybieram pierwszy!",
"choice_fail_n": "Daj mi coś, w czym jestem dobry. Nie coś takiego.",
"battle_clear": "Nie bawiło mnie to. Nie wytrzymali dla mnie dostatecznie długo.",
"battle_clear_ex": "Haah~ Chyba w końcu zaczynam prostować swoje życie! Powinienem dalej odkładać pieniądze i kupić sobie lepszy sprzęt.",
"battle_defeat": "Co...? Fixerom nie wolno po prostu zabijać ludzi...? Więc okłamali mnie...",
"gacksung": "Zgadzam się, zrobiłem kawał dobrej roboty~ Przynieś mi tylko trochę więcej, a pokażę ci, na mnie naprawdę stać. Zrobisz to, prawda?",
},
}

NAMES = {
"Voice_Meursault_LiuAsso6_10502": ("Meursault — Południowe Stowarzyszenie Liu, Sekcja 6", "Liu Assoc. South Section 6 Meursault"),
"Voice_Meursault_Wcorp_10503": ("Meursault — W Corp. L2, Agent Oczyszczania", "W Corp. L2 Cleanup Agent Meursault"),
"Voice_Meursault_Ncorp_10504": ("Meursault — Korp. N, Wielki Młot", "N Corp. Großhammer Meursault"),
"Voice_Meursault_Kcorp_10505": ("Meursault — Warsztat Różanego Klucza, Fikser", "Rosespanner Workshop Fixer Meursault"),
"Voice_Meursault_Rcorp_10506": ("Meursault — R Corp. 4 Pack, Oddział Nosorożców", "R Corp. 4th Pack Rhino Meursault"),
"Voice_Honglu_Kurokumo_10602": ("Hong Lu — Klan Kurokumo, Wakashu", "Kurokumo Clan Wakashu Hong Lu"),
"Voice_Honglu_Kongkong_10603": ("Hong Lu — Gang Kongkongi, Szef Szefów", "Tingtang Gang Gangleader Hong Lu"),
"Voice_Honglu_LiuAsso5_10604": ("Hong Lu — Południowe Stowarzyszenie Liu, Sekcja 5", "Liu Assoc. South Section 5 Hong Lu"),
"Voice_Honglu_Kcorp_10605": ("Hong Lu — Korp. K, Pracownik Ekstrakcji 3. Klasy", "K Corp. Class 3 Excision Staff Hong Lu"),
"Voice_Honglu_Wcorp_10606": ("Hong Lu — W Corp. L2, Agent Oczyszczania", "W Corp. L2 Cleanup Agent Hong Lu"),
"Voice_Honglu_Hook_10607": ("Hong Lu — Biuro Haka, Fikser", "Hook Office Fixer Hong Lu"),
}

def norm(k):
    return k if k.startswith("smalltalk") else re.sub(r"\d+$", "", k)

scope = json.load(SCOPE.open(encoding="utf-8"))
EN = {}
for e in scope:
    if e.get("fam") != "PersonVoice":
        continue
    for f, a in e["addrs"]:
        stem = f.split("/")[-1].replace(".json", "")
        if stem not in RAW:
            continue
        m = re.match(r"dataList\[id=([a-zA-Z_0-9]+)\]\.dlg$", a)
        if not m:
            continue
        mm = re.match(r"([a-z_]+?)_(\d+)(?:_(\d+))?(_[A-Z])?$", m.group(1))
        if not mm:
            continue
        k = mm.group(1) + (mm.group(3) or "") if mm.group(1) == "smalltalk" else mm.group(1)
        EN.setdefault(stem, {}).setdefault(k, e["en"])

total = 0
for stem, fields in RAW.items():
    miss = sorted(set(fields) - set(EN[stem]))
    extra = sorted(set(EN[stem]) - set(fields))
    if miss or extra:
        sys.exit(f"{stem}: RAW bez EN={miss} EN bez RAW={extra}")
    for k, v in fields.items():
        if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul {stem}.{k}")
        if "  " in v: sys.exit(f"double space {stem}.{k}")
        if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic {stem}.{k}")
    total += len(fields)

identities = {stem: {norm(k): v for k, v in f.items()} for stem, f in RAW.items()}
labels = {en: pl for en, (pl, _e) in [
    ("Identity Acquisition", FIELD_LABELS["get"]), ("Morning Greeting", FIELD_LABELS["lobby_morning"]),
    ("Afternoon Greeting", FIELD_LABELS["lobby_noon"]), ("Evening Greeting", FIELD_LABELS["lobby_night"]),
    ("Chatter #1", FIELD_LABELS["smalltalk1"]), ("Chatter #2", FIELD_LABELS["smalltalk2"]),
    ("Chatter #3", FIELD_LABELS["smalltalk3"]), ("Post-Uptie Chat 1", FIELD_LABELS["smalltalk4"]),
    ("Post-Uptie Chat 2", FIELD_LABELS["smalltalk5"]), ("Idle", FIELD_LABELS["neglect"]),
    ("Deployment", FIELD_LABELS["formation"]), ("Stage Entry", FIELD_LABELS["battleentry"]),
    ("Viewed in Battle", FIELD_LABELS["battle_select"]), ("Commencing Attack", FIELD_LABELS["battle_endcommand"]),
    ("Staggered", FIELD_LABELS["battle_break"]), ("Enemy Stagger", FIELD_LABELS["battle_enemy_break"]),
    ("Enemy Killed", FIELD_LABELS["battle_kill"]), ("Death", FIELD_LABELS["battle_dead"]),
    ("Ally Death", FIELD_LABELS["battle_allydead"]), ("Check Passed", FIELD_LABELS["choice_success_p"]),
    ("Check Failed", FIELD_LABELS["choice_fail_n"]), ("Victory Cry", FIELD_LABELS["battle_clear"]),
    ("Extra Conditions Fulfilled", FIELD_LABELS["battle_clear_ex"]), ("Defeat Wail", FIELD_LABELS["battle_defeat"]),
    ("Uptying", FIELD_LABELS["gacksung"]),
]}
OUT_JSON.write_text(json.dumps({"labels": labels, "identities": identities}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

lines = [
    "# Odzywki Person (IDs) — partia 4: Meursault i Hong Lu (do Canto V)",
    "",
    "Tożsamości wydane do 2023-11-16 (premiera Canto V). Część 1/2 rosteru Meursaulta i Hong Lu.",
    "",
    "## Meursault",
    "",
]
for stem, fields in RAW.items():
    pl_name, en_name = NAMES[stem]
    lines.append(f"## {pl_name} — `{stem}`")
    lines.append(f"*EN: {en_name}*")
    lines.append("")
    for k, (pl, en) in FIELD_LABELS.items():
        if k not in fields:
            continue
        lines.append(f"- **{pl}:** {fields[k]}")
        lines.append(f"  *EN: {EN[stem][k]}*")
    lines.append("")
OUT_MD.write_text("\n".join(lines), encoding="utf-8")
print(f"pv_batch4 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
