# -*- coding: utf-8 -*-
# pv_batch1: odzywki Person (PersonVoice) — partia 1 = 12 bazowych "Grzesznik LCB" (start gry, przed Canto I).
# RAW[stem][field] = PL; EN pobierany z scope (addr .dlg). Wyjście: pv_batch1.json + pv_batch1.md.
import json, re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
OUT_JSON = ROOT / "pv_batch1.json"
OUT_MD = ROOT / "pv_batch1.md"
SCOPE = ROOT / "scope.json"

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
    "battle_allydead": ("Śmierć sojusznika", "Ally Death"),
    "choice_success_p": ("Test zdany", "Check Passed"),
    "choice_fail_n": ("Test niezdany", "Check Failed"),
    "battle_clear": ("Okrzyk zwycięstwa", "Victory Cry"),
    "battle_clear_ex": ("Spełnienie dodatkowych warunków", "Extra Conditions Fulfilled"),
    "battle_defeat": ("Jęk przegranej", "Defeat Wail"),
}

RAW = {
"Voice_Yisang_LCB_10101": {
"get": "Jestem Yi Sang. Moje imię to wszystko, co mam do powiedzenia.",
"lobby_morning": "Czy nic cię nie doległo tym rankiem? Czy wróciłeś do jawnego świata, nie zostawiwszy po nocy żadnych wspomnień?",
"lobby_noon": "Słońce wpatruje się w moją twarz. Czuję jego żar nawet przy zamkniętych oczach.",
"lobby_night": "Jedynie stałem tu, podczas gdy dzień powoli gasł.",
"smalltalk1": "Czy odkryłeś sposób, by powrócić do przeszłości, czy też sposób, by odprzeć przyszłość?",
"smalltalk2": "Pewnego momentu przerwałem swój bieg i uwięziłem się w tym autobusie.",
"smalltalk3": "Twój zegar zdaje się nie znać zatrzymania. Nieustannie sprowadza mnie z powrotem do domu, za każdym razem, gdy ginę.",
"neglect": "Czy zlokalizowałeś w końcu swój cel?",
"formation": "Prowadź.",
"battleentry": "Nasz cel ma wiele wybojów.",
"battle_select": "Czy znalazłeś to, czego szukasz?",
"battle_endcommand": "Usunę te wyboje.",
"battle_break": "Hnf…",
"battle_enemy_break": "Taki to los częstego celu.",
"battle_kill": "Zwierciadło tego wyboju pękło.",
"battle_allydead": "Twój zegar trzeba będzie naciągnąć.",
"choice_success_p": "Doczekałem się wesołości.",
"battle_clear": "Jestem pewien, że to nie potrwa wiecznie. Jestem więc obojętny.",
"battle_clear_ex": "Owoce żmudnej pracy. Czuję, jakbym więdł.",
"battle_defeat": "A zatem, we mgle, blaknie…",
},
"Voice_Faust_LCB_10201": {
"get": "To Faust. Geniusz, z którym przydarzy ci się zetknąć raz w życiu — i to, jeśli masz szczęście.",
"lobby_morning": "Niezmiennie budzę się po trzech godzinach snu. Sądziłam, że to naturalne zjawisko, lecz z czasem odkryłam, że nie dotyczy to każdego.",
"lobby_noon": "Faust uważa krótkie przebywanie na słońcu za czynność użyteczną.",
"lobby_night": "Choć nie zawracam sobie głowy hobby, niegdyś lubiłam obserwować gwiazdy.",
"smalltalk1": "…Jeśli należysz do typu, który najpierw przywołuje innych, a dopiero potem myśli, co powiedzieć, polecam komunikację za pośrednictwem dokumentów.",
"smalltalk2": "Rozważam dopasowanie poziomu rozmowy do poszczególnych Grzeszników. Powtarzanie się dwa razy i więcej bywa dość nieefektywne.",
"smalltalk3": "Dante, pragnę, byś rozumiał: wszechwiedza nie oznacza chęci odpowiadania na każde twoje pytanie.",
"neglect": "Krótkie uchybienia mieszczą się w dozwolonym zakresie.",
"formation": "Pójdę z tobą.",
"battleentry": "Jestem gotowa tobie towarzyszyć.",
"battle_select": "Co to za sprawa, Zarządco?",
"battle_endcommand": "Rozpoczynam działanie.",
"battle_break": "Uch!",
"battle_enemy_break": "Oto nadeszła okazja.",
"battle_kill": "Oczywisty rezultat.",
"battle_allydead": "To nie było zbyt efektywne.",
"choice_success_p": "Staraj się nie przywiązywać do tego sukcesu.",
"choice_fail_n": "Staraj się nie rozmyślać nad tą porażką.",
"battle_clear": "Czy jest powód, by cieszyć się z takiej sprawy?",
"battle_clear_ex": "Wydałeś się nieco bardziej kompetentny, niż można było oczekiwać.",
"battle_defeat": "Nie pokładałam w tobie wielkich oczekiwań.",
},
"Voice_Donquixote_LCB_10301": {
"get": "Czyż nastała moja godzina? Jestem Don Quixote!",
"lobby_morning": "Haaam… Wygląda na to, Dostojny Zarządco, że jesteś pilnym pracownikiem. Jakżeż tobie w ogóle udaje się wstawać o tej porze…?",
"lobby_noon": "Co tobie wypada na lunche, Dostojny Zarządco? Ja zaś z zapartym tchem wypatruję wyboru Señority Rodyi — rzekomo wytwornej jadłodajni.",
"lobby_night": "Gwiazdy dziś lśnią jasno. Widzisz je także ty, Dostojny Zarządco?",
"smalltalk1": "Dostojny Zarządco, czy zechciałbyś rzucić na to okiem? To mój skarbiec skarbów, hehe… Niektóre to edycje limitowane, o które walczyłem dzielnie, by je zdobyć!",
"smalltalk2": "O, spójrzcież na owych Fixerów, pędzących, by nieść sprawiedliwość! Czyż nie olśniewają?",
"smalltalk3": "Powiedz mi, który Fixer jest twoim ulubieńcem, Dostojny Zarządco? Daruję ci odznakę z jego uczty — przydaniem by ją nosić przy szacie, prawda?",
"neglect": "Dostojny Zarządco!!!!! Dokądżeś to zniknął!!!!!!!!!!!",
"formation": "Naprzód, Rocinante!",
"battleentry": "Nadeszła moja chwila chwały!",
"battle_select": "Twoje oczy na mnie spoczywały!",
"battle_endcommand": "Do broni!",
"battle_break": "Ai!",
"battle_enemy_break": "Tak właśnie przewidziałem!",
"battle_kill": "Tryumf!",
"battle_allydead": "Dostojny Zarządco, liczę na ciebie, by odbić stracony grunt!",
"choice_success_p": "Nie będę się kąpać w chwale! Historia i tak zapisze ten czyn!",
"battle_clear": "Zaiste! Sprawiedliwość zawsze zwycięża!",
"battle_clear_ex": "Wiedziałem, że drzemie we mnie wielki Fixer!!!! Mwahahahaha!!!!",
"battle_defeat": "Kgh… Oni… za to… zapłacą…",
},
"Voice_Ryoshu_LCB_10401": {
"get": "Ryōshū. Shūre miło cię poznać. …Pft.",
"lobby_morning": "Czemu tak od rana się błąkasz? Szukasz baterii?",
"lobby_noon": "Tak, niewiele równa się z dymkiem po obiedzie, by przegonić marazm.",
"lobby_night": "Publiczność tu jest nudna. Prawdziwe dzieło sztuki otworzyłoby jej oczy.",
"smalltalk1": "Minęło sporo czasu, odkąd widziałam sztukę wartą oceny. Obecnie wszędzie widać tylko tanie imitacje. Hmph.",
"smalltalk2": "Jeśli chcesz ze mną hulać, to przynajmniej noś przy sobie zapalniczkę, zegarze.",
"smalltalk3": "Nie zawracaj mi głowy, skoro nie zamierzasz powiedzieć mi, która godzina.",
"neglect": "Najpierw zagadasz, a potem znikasz… Gdzie się takiego zwyczaju nauczyłeś?",
"formation": "Pokażę im, czym jest sztuka.",
"battleentry": "Chciałoby się zobaczyć jakąś prawdziwą sztukę.",
"battle_select": "Masz przy sobie ogień?",
"battle_endcommand": "Pokażę ci, czym jest prawdziwa sztuka.",
"battle_break": "Cz!",
"battle_enemy_break": "Zaczekaj. To jeszcze niedokończone.",
"battle_kill": "Mogło być piękniejsze.",
"battle_allydead": "Widok, który nie cieszy.",
"choice_fail_n": "Zrobiłam, co kazano.",
"battle_clear": "Nawet mnie to nie spociło. Potrzeba więcej, by mnie rozbujać.",
"battle_clear_ex": "Jeśli to cię wystarcza do uniesień, nie jesteś prawdziwym artystą.",
"battle_defeat": "PO.FAKCIE. Artystyczna porażka rozbrzmiewa doniośniej niż uniesienia, a wszystkie drogi wlecą się dalej.",
},
"Voice_Meursault_LCB_10501": {
"get": "Meursault. Proszę tak właśnie mnie nazywać, Zarządco.",
"lobby_morning": "Regulamin firmy stanowi, że pracownicy wstają o wyznaczonych godzinach. Wygląda na to, że większość Grzeszników nie zdaje sobie z tego sprawy — tak jak i Zarządca.",
"lobby_noon": "Jeśli Zarządca pyta, jak zamierzam spędzić popołudnie… Żadne przepisy tego nie określają.",
"lobby_night": "Gdybym jednak miał porównać pory dnia, przedkładam dzień nad noc. Ciemność zasłania widok, a to, co trudno zobaczyć, trudno też zrozumieć.",
"smalltalk1": "Czy ma Zarządca do mnie jakąś sprawę? Jeśli istnieje konkretny powód, proszę go jasno przedstawić.",
"smalltalk2": "Ludzie radzą mi częściej się uśmiechać. Czy Zarządca również tego sobie życzy?",
"smalltalk3": "…Zarządca nieustannie ze mną rozmawia. Czy przepisy nakazują tak postępować?",
"neglect": "Będę czekać tutaj do powrotu Zarządcy.",
"formation": "Tak, jeśli tego chce Zarządca.",
"battleentry": "Jeśli tak mówią przepisy.",
"battle_select": "Czy jest jakiś problem, Zarządco?",
"battle_endcommand": "Wykonuję rozkaz zgodnie z przepisami.",
"battle_break": "Uch!",
"battle_enemy_break": "Wyczekuję kolejnego rozkazu.",
"battle_kill": "Zgodnie z przepisami.",
"battle_allydead": "Proszę uporać się z tym zgodnie z przepisami.",
"battle_clear": "Wykonałem po prostu rozkazy.",
"battle_clear_ex": "To, co należało uczynić; pochwały są zbyteczne.",
"battle_defeat": "Proszę przemyśleć strategię na nowo.",
},
"Voice_Honglu_LCB_10601": {
"get": "Nazywam się Hong Lu. Mam nadzieję, że dogadamy się znakomicie.",
"lobby_morning": "Dzień dobry, Dante! Mój kucharz uczył mnie, że przy porannym zmęczeniu nic nie działa tak dobrze jak trufla~",
"lobby_noon": "Jedna z ciekawszych rzeczy, jaką tu zauważyłem: po raz pierwszy przekonałem się, jak to jest być głodnym. Co za osobliwe doznanie!",
"lobby_night": "Wieczór ma swój własny urok. Choć widok tu nie dorównuje temu z okna mego pokoju… i tak miło, że jesteś tu ze mną.",
"smalltalk1": "Kiedy wrócę w końcu do domu, Dante, chętnie przywołam cię na wspaniałą galę. Przedstawię Ojcu także moich nowych przyjaciół… Zabawa zapowiada się znakomita.",
"smalltalk2": "Gdy w głowie ci się miecha, sprawa jest prosta: pomyśl tylko, że życie toczy się dalej, nawet jeśli to, co robisz, nie wypali. Wtedy troski znikną.",
"smalltalk3": "Rodzina… Podobno rodzina to jak sanktuarium, gdzie każdy chroni drugiego, nieprawdaż? Bo ja przez całe życie sądziłem, że to po prostu klan, który co i rusz wbija nóż w plecy~",
"neglect": "O? Dante? Wygląda na to, że wyszła na jaw jakaś pilna sprawa? Nie spiesz się~",
"formation": "Och, nie mogę się doczekać~",
"battleentry": "Oby wydarzyło się coś zabawnego~",
"battle_select": "Co to za sprawa, Dante?",
"battle_endcommand": "Zrobię, co w mojej mocy~ A jak się nie uda, to trudno~",
"battle_break": "Ojej!",
"battle_enemy_break": "Haha. Co za zabawna chwila~",
"battle_kill": "Nigdy nie brakuje mi nowych widoków do obejrzenia~",
"battle_allydead": "Ojej, bardzo boli? Opowiedz mi o tym później.",
"choice_success_p": "Ahaha, nie trzeba mnie tak obsypywać pochwałami.",
"choice_fail_n": "Ojej~ Nie bierz tego aż tak do serca. Po prostu to nie był twój dzień.",
"battle_clear": "O… Czy to przypadkiem dzięki mnie? W każdym razie miło słyszeć, że wygraliśmy~",
"battle_clear_ex": "Nie trzeba mnie tak obsypywać komplementami~ Pewnie i ty masz w tym swój udział.",
"battle_defeat": "Takie rzeczy się zdarzają, prawda? Nie przybieraj tak ponurej miny~",
},
"Voice_Heathcliff_LCB_10701": {
"get": "Heathcliff. Rozwalać ludzi to moja specjalność. Jasne, tylko jak mam ochotę.",
"lobby_morning": "Odsuń ten zegar mi od twarzy… Drażni.",
"lobby_noon": "Co? Liczyłeś, że wypytam, co jadłeś na obiad, albo rzucę jakieś grzecznościowe bzdury?",
"lobby_night": "No dobra, zamknij dziób. Jeśli znów myślisz o dodatkowym treningu czy misjach, to się dwa razy zastanów.",
"smalltalk1": "Skoro jesteś Zarządcą, to jeszcze nie znaczy, że możesz mnie strofować albo wpakowywać w chłamowate plany. Ja cudzych rozkazów nie wykonuję.",
"smalltalk2": "Nigdy cię nie kusiło, stary, zajrzeć, co jest po drugiej stronie tego zegara na twoich ramionach? Hahah, żartowałem. No, czemuś się tak zatrząsł jak osika?",
"smalltalk3": "Długie gawędy między nami są zbędne. Choć wymiany ciosów nie odmówię.",
"neglect": "No to masz ochotę dostać w ryj, co? Stój, gdzie stoisz.",
"formation": "Długo nie miałem ruchu. Czas coś porozwalać!",
"battleentry": "Nie przeciągaj, ruszam!",
"battle_select": "Co? Po co?",
"battle_endcommand": "Już tam jestem!",
"battle_break": "Grh…!",
"battle_enemy_break": "Hah, jak ci to podoba?",
"battle_kill": "Lekkie jak picuch.",
"battle_allydead": "Co? Kiedyś zdążył się zmiażdżyć na miazgę?",
"choice_success_p": "Czemu ta dumna mina? To ja to załatwiłem.",
"choice_fail_n": "…To mnie serdecznie wkurza. Nie mówiłem, żebyś posłał kogoś innego?",
"battle_clear": "No, nie zamierzam hychać z drobnego zwycięstwa.",
"battle_clear_ex": "Heh, widzisz to? Rozwaliłem to porządnie, jak się patrzy!",
"battle_defeat": "Cholera, to mnie doprowadza do białej gorączki! Nie zostawisz tego tak, co, stary?",
},
"Voice_Ishmael_LCB_10801": {
"get": "Nazywaj mnie Ishmael, jeśli tak wolisz.",
"lobby_morning": "Tak, rozpoczął się kolejny dzień. Ruszamy w rejs.",
"lobby_noon": "Połowa dnia za nami. Czy spędzasz go efektywnie?",
"lobby_night": "Czas zamknąć dzień. Dograjmy pozostałe obowiązki i odpocznijmy.",
"smalltalk1": "Uważam, że to szczęście, że mamy cię po swojej stronie. Lepiej mieć dwoje ludzi, którzy myślą trzeźwo, niż jednego.",
"smalltalk2": "Większość rozkazów potrafię wykonać bez większych trudności — o ile opierają się na racjonalnym i efektywnym osądzie.",
"smalltalk3": "Odpowiednie użycie tej kompanii Grzeszników różnej maści to chyba część twojej roli, Zarządco.",
"smalltalk4": "Dla jasności: moje uwagi mają pomóc ci zapewnić powodzenie misji. Nie kieruje nimi żadna zła krew wobec ciebie.",
"smalltalk5": "Na moim poprzednim stanowisku drobny błąd mógł postawić pod znakiem zapytania nasze bezpieczeństwo. Moja skłonność do wrażliwości pochodzi z tamtych doświadczeń. Och… Nie, nie proszę o zrozumienie.",
"neglect": "Zarządca? Uch… No cóż, to się wycofuję.",
"formation": "Jasne, nie ma problemu.",
"battleentry": "Będę postępować za rozkazami, o ile są efektywne.",
"battle_select": "Jestem w tej chwili zajęta, proszę więc mówić krótko.",
"battle_endcommand": "Brzmi sensownie. Ruszamy.",
"battle_break": "Nghk…!",
"battle_enemy_break": "Wróg osiadł na mieliźnie.",
"battle_kill": "Idą na dno.",
"battle_allydead": "Wygląda na to, że Zarządca ma tu robotę do odrobienia.",
"choice_success_p": "Mimo wszystko… jakoś mi się udało.",
"choice_fail_n": "Trzeba było powierzyć to komuś innemu. Nie obwiniaj mnie o to.",
"battle_clear": "Zwykle nie robię z takich rzeczy histerii.",
"battle_clear_ex": "Hmm… Skoro wolno mi być szczerym, zrobiliśmy całkiem niezłą robotę, co?",
"battle_defeat": "…Kto to był, kto zignorował moje słowa i pędem runął w środek batalii?",
},
"Voice_Rodion_LCB_10901": {
"get": "Cześć~ Jestem Rodya. Mam też dłuższe imię, ale to brzmi chłodno, więc mówcie po prostu Rodya~",
"lobby_morning": "Jaaam~ Już wstajesz? Ja posztram jeszcze spać. Oby ktoś zrobił mi śniadanie.",
"lobby_noon": "Co jadłeś na lunche? Ja to soczysty kąsek mięsa… chciałam, ale Faust powiedziała, że nie.",
"lobby_night": "Nie idzie ci spać? Może partyjkę pokera ze mną? Gramy jeden na jeden. Fuhu.",
"smalltalk1": "Podobno należy stronić od pieniędzy… ale to bzdury. Owszem, kult pieniędzy wiedzie prosto na dno, ale kto kocha pieniądze tak jak ja, ten sukces ma w kieszeni.",
"smalltalk2": "Odpuszczaj sobie czasem w robocie, Dante. Każdy potrzebuje chwili wytchnienia. …Więc może wyszedłbyś i kupił mi coś słodkiego. No, co?",
"smalltalk3": "Moje ulubione rzeczy… ugryźć mięso najwyższej próby i pograć w karty. A zwycięzcą i tak zawsze będę ja, w co byśmy nie grali.",
"smalltalk4": "W moim rodzinnym mieście było mroźno. To miejsce to przy tym szklarnia. Czasem tylko trochę za ciepła. A twoje, Dante? A, tak… Odpowiedz, kiedy sobie przypomnisz, dobra?",
"smalltalk5": "Jesteś naprawdę osobliwy, Dante kochany. Jak możesz wytrzymać z tak nudnym życiem? Zapomniałeś o wszystkich ulubionych rzeczach, gdy straciłeś głowę? Jeśli tak, to… No tak, to trochę smutne…",
"neglect": "Dante? Wyszedłeś na zakupy? Może przywieziesz mi też coś pod ząb?",
"formation": "Potrzebujesz wsparcia?",
"battleentry": "Szybko to skończmy i ruszymy na przekąski~",
"battle_select": "Co? Za mną tęskniłeś?",
"battle_endcommand": "Zaraz wracam~",
"battle_break": "Ngh…!",
"battle_enemy_break": "To wszystko?",
"battle_kill": "Mam jedną! Stawiasz mi przysmak, Dante~",
"battle_allydead": "Ojej… Roboty ci przybyło, Dante~",
"choice_success_p": "Obstawiam, że inni by się sypnęli.",
"choice_fail_n": "Bah~ Ostrzegałam.",
"battle_clear": "Bułka z masłem~ No wiesz, liczę na większą nagrodę niż komplementy… Kapujesz?",
"battle_clear_ex": "Pe~rfe~kcja! Nawet stwierdzę, że to było poniżej mojego poziomu.",
"battle_defeat": "Mogłeś się lepiej przyłożyć~ Tak tylko mówię, nie moja wina.",
},
"Voice_Sinclair_LCB_11001": {
"get": "Jestem Sinclair… Emil Sinclair. A, mój numer to, hm… jedenastka.",
"lobby_morning": "Dzień dobry! Czy wypoczął… A, Zarządca też może spać… prawda?",
"lobby_noon": "O tej porze dnia czuję się najswobodniej. Niech popołudnie będzie przyjemne i dla Zarządcy.",
"lobby_night": "Jak minął dzień? U mnie… chyba nie zdołałem skupić się na obowiązkach.",
"smalltalk1": "Chyba nigdy nie wyobrażałbym sobie, że będę to robił… Nie, nie chodzi o to, że nie lubię mojej roboty, po prostu… coś mi się tak nasunęło.",
"smalltalk2": "Zarządco, Pan naprawdę niezwykły… Ja wciąż się zgrzytam i nie mogę się przystosować, a Pan prowadzi nas jak zawodowiec, mimo utraty pamięci.",
"smalltalk3": "Patrzcie, Rodya dała mi przekąski. Zostawię sobie część na później. Hehe.",
"smalltalk4": "Słuchaj, Dante… Czy z tą głową… naprawdę nie czujesz niczego? Czy świat… nadal wygląda dla ciebie normalnie?",
"smalltalk5": "Więc skoro nie pamiętasz przeszłości, to chyba nie masz też żalów, co, Dante? Może to niestosowne, ale… zazdroszczę. Możesz w całości skupić się na tym, co jest teraz.",
"neglect": "Um, Zarządco…? Gdzie się podział Zarządca? Zajęty?",
"formation": "Em… Chodzi o mnie? Mmh… Dołożę wszelkich starań…",
"battleentry": "Chyba tak będzie najlepiej, co…?",
"battle_select": "Czy zrobiłem coś źle…?",
"battle_endcommand": "Spróbuję…!",
"battle_break": "Ngh…!",
"battle_enemy_break": "Udało mi się, prawda…?",
"battle_kill": "Zdołałem!",
"battle_allydead": "Czy mnie też to spotka…?",
"choice_success_p": "Na szczęście… udało mi się…",
"choice_fail_n": "To wszystko moja wina…",
"battle_clear": "Um… Udało nam się? Ogromna ulga.",
"battle_clear_ex": "Nie sądzę, by to była moja zasługa. Niemniej dziękuję za komplement, Zarządco. Na moment przypomniała mi się matka.",
"battle_defeat": "Przepraszam. Powinienem był zrobić to lepiej… Widać, wciąż mam dużo do nadrobienia.",
},
"Voice_Outis_LCB_11101": {
"get": "Nazywam się Outis. Proszę ją sobie dobrze zapamiętać, Panie Zarządco.",
"lobby_morning": "Piękny ranek, Panie Zarządco! Czy spożył Pan śniadanie? Wygląda Pan niepokojąco blado — wolno mi przypomnieć, że zrównoważona dieta to sprawa najwyższej wagi!",
"lobby_noon": "Wodzowi takiego kalibru nie wypada znosić żałosnego upokorzenia jedzenia w samotności! Zasiądę przy stole razem z Panem!",
"lobby_night": "Radzę pójść spać wcześniej, by jutrzejsze obowiązki podejmować w dobrej formie.",
"smalltalk1": "Choć jestem zajęta, skoro Zarządca przywoła, natychmiast przerwę wszystkie moje sprawy i przybędę.",
"smalltalk2": "Ile jest Zarządca gotów poświęcić dla zwycięstwa? Jak wiele z samego siebie jest Pan gotów porzucić, byle zwyciężyć…?",
"smalltalk3": "Absurd polega na tym, że trzeba wykonywać misje z młodzikami, którzy realnego pola bitwy nawet nie tknęli… A, rzecz jasna, nie mówię tu o Zarządcy.",
"neglect": "Panie Zarządco! Niebezpiecznie wychodzić samemu, zwłaszcza komuś tak pozbawionemu zdolności bojowych!",
"formation": "Natychmiast wyruszam na wypad.",
"battleentry": "Outis, wstępuje do bitwy.",
"battle_select": "Czy ma Pan do mnie jakąś sprawę, Panie Zarządco?",
"battle_endcommand": "Zgodnie z rozkazem.",
"battle_break": "Uch!",
"battle_enemy_break": "Plan toczy się gładko.",
"battle_kill": "Wyborna strategia.",
"battle_allydead": "Młodziki.",
"choice_fail_n": "Wina leży po mojej stronie…",
"battle_clear": "Olśniewająco jak zawsze, Panie Zarządco!",
"battle_clear_ex": "To w 99% owoc Pana olśniewającego dowodzenia i w 1% moich zdolności!",
"battle_defeat": "Jak by nie patrzeć, wina ani Pana, ani moja, Panie Zarządco.",
},
"Voice_Gregor_LCB_11201": {
"get": "Mm… To Gregor. No, śmiało, zagaduj, kiedy tylko nie śpię.",
"lobby_morning": "Niezły zresztą ranek, co?",
"lobby_noon": "Dobra, wiem, że zaraz, ale obiad i tak trzeba zjeść.",
"lobby_night": "Kolejny ciężki dzień. Dobra robota.",
"smalltalk1": "No to co, Zarządco kolego, czym zwykłeś się zajmować w wolnej chwili? Chętnie podarowałbym ci papierosa… ale widzę, że niewiele by ci dała.",
"smalltalk2": "Czego najmniej lubię? Te stwory w ciemnych pancerzach z parą długich czułków. Szczególnie nienawidzę ich uporu — żyją nawet zatopione w wodzie.",
"smalltalk3": "Hej, Zarządco kolego, nie masz czasem płynu do szkieł…? Już nic, zapomnij. Ciesz, że nie musisz nosić okularów.",
"smalltalk4": "Wiem, że nie zbyt ładnie mówić to komuś, kto cierpi na amnezję… Ale czasami myślę, że niektóre wspomnienia można by wyrzucić w całości. Rozumiesz, co mam na myśli? Jak czekać na koniec wojny, która nigdy nie nadejdzie.",
"smalltalk5": "Ta rzecz odrastała za każdym razem, gdy próbowałem ją obciąć. Mówię o tym ramieniu. A może nazwać je nogą… W sumie to stało się jak rodzina. To znaczy: musiałem pogodzić się z tym, że ze mną zostaje — albo mi się podoba, albo nie.",
"neglect": "Hm? Zarządco kolego? Dokądś tak odpadł?",
"formation": "No dobra, dam radę, co się da.",
"battleentry": "Iść? Chodzi o mnie…? Uch… No, dam z siebie wszystko.",
"battle_select": "Co tam? Masz coś do powiedzenia?",
"battle_endcommand": "No dobrze, ruszam!",
"battle_break": "A, psia kos…",
"battle_enemy_break": "Łii, weszło całkiem czysto.",
"battle_kill": "To była formalność.",
"battle_allydead": "No i masz robotę, co, Zarządco kolego?",
"choice_success_p": "No i patrzcie, Zarządco kolego! Całkiem zgrabna robota, co?",
"choice_fail_n": "Chyba mówiłem już… To było najlepsze, co mogłem.",
"battle_clear": "Uff~ Jakimś cudem ich przepierzchliśmy. Dobra robota, Zarządco kolego.",
"battle_clear_ex": "Medale mi niepotrzebne. Papierosy natomiast przyjmuję z obiema rękami.",
"battle_defeat": "Przepraszam za to. Coś mi dziś głowa nie leżała do gry. Widać taki dzień.",
},
}

NAMES = {
    "Voice_Yisang_LCB_10101": "Yi Sang — Grzesznik LCB",
    "Voice_Faust_LCB_10201": "Faust — Grzesznik LCB",
    "Voice_Donquixote_LCB_10301": "Don Quixote — Grzesznik LCB",
    "Voice_Ryoshu_LCB_10401": "Ryōshū — Grzesznik LCB",
    "Voice_Meursault_LCB_10501": "Meursault — Grzesznik LCB",
    "Voice_Honglu_LCB_10601": "Hong Lu — Grzesznik LCB",
    "Voice_Heathcliff_LCB_10701": "Heathcliff — Grzesznik LCB",
    "Voice_Ishmael_LCB_10801": "Ishmael — Grzesznik LCB",
    "Voice_Rodion_LCB_10901": "Rodion — Grzesznik LCB",
    "Voice_Sinclair_LCB_11001": "Sinclair — Grzesznik LCB",
    "Voice_Outis_LCB_11101": "Outis — Grzesznik LCB",
    "Voice_Gregor_LCB_11201": "Gregor — Grzesznik LCB",
}

def norm(k):
    return k if k.startswith("smalltalk") else re.sub(r"\d+$", "", k)

# --- EN z scope (addr .dlg per plik) ---
scope = json.load(SCOPE.open(encoding="utf-8"))
EN = collections.defaultdict(dict)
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
        t = m.group(1)
        mm = re.match(r"([a-z_]+?)_(\d+)(?:_(\d+))?(_[A-Z])?$", t)
        if not mm:
            continue
        k = mm.group(1) + (mm.group(3) or "") if mm.group(1) == "smalltalk" else mm.group(1)
        EN[stem].setdefault(k, e["en"])

# --- sanity ---
total = 0
for stem, fields in RAW.items():
    miss = sorted(set(fields) - set(EN[stem]), key=lambda k: list(FIELD_LABELS).index(k) if k in FIELD_LABELS else 99)
    extra = sorted(set(EN[stem]) - set(fields))
    if miss or extra:
        sys.exit(f"{stem}: RAW bez EN={miss} EN bez RAW={extra}")
    for k, v in fields.items():
        if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul {stem}.{k}")
        if "  " in v: sys.exit(f"double space {stem}.{k}")
        if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic {stem}.{k}")
    total += len(fields)

identities = {stem: {norm(k): v for k, v in f.items()} for stem, f in RAW.items()}
OUT_JSON.write_text(
    json.dumps({"labels": {en: pl for en, (pl, _e) in [
        ("Identity Acquisition", FIELD_LABELS["get"]), ("Morning Greeting", FIELD_LABELS["lobby_morning"]),
        ("Afternoon Greeting", FIELD_LABELS["lobby_noon"]), ("Evening Greeting", FIELD_LABELS["lobby_night"]),
        ("Chatter #1", FIELD_LABELS["smalltalk1"]), ("Chatter #2", FIELD_LABELS["smalltalk2"]),
        ("Chatter #3", FIELD_LABELS["smalltalk3"]), ("Post-Uptie Chat 1", FIELD_LABELS["smalltalk4"]),
        ("Post-Uptie Chat 2", FIELD_LABELS["smalltalk5"]), ("Idle", FIELD_LABELS["neglect"]),
        ("Deployment", FIELD_LABELS["formation"]), ("Stage Entry", FIELD_LABELS["battleentry"]),
        ("Viewed in Battle", FIELD_LABELS["battle_select"]), ("Commencing Attack", FIELD_LABELS["battle_endcommand"]),
        ("Staggered", FIELD_LABELS["battle_break"]), ("Enemy Stagger", FIELD_LABELS["battle_enemy_break"]),
        ("Enemy Killed", FIELD_LABELS["battle_kill"]), ("Ally Death", FIELD_LABELS["battle_allydead"]),
        ("Check Passed", FIELD_LABELS["choice_success_p"]), ("Check Failed", FIELD_LABELS["choice_fail_n"]),
        ("Victory Cry", FIELD_LABELS["battle_clear"]), ("Extra Conditions Fulfilled", FIELD_LABELS["battle_clear_ex"]),
        ("Defeat Wail", FIELD_LABELS["battle_defeat"]), ("Uptying", ("Uptie", "Uptying")),
        ("Death", ("Śmierć", "Death")), ("On Kill 1", ("Po zabójstwie 1", "On Kill 1")),
        ("On Kill 2", ("Po zabójstwie 2", "On Kill 2")),
    ]}, "identities": identities}, ensure_ascii=False, indent=1) + "\n",
    encoding="utf-8",
)

# --- MD ---
lines = [
    "# Odzywki Person (IDs) — partia 1: Grzesznicy LCB",
    "",
    "Pierwsza partia odzywek PersonVoice: **12 bazowych person „Grzesznik LCB”** (roster startowy, wydane przed Canto I).",
    "Źródło EN: `PersonalityVoiceDlg/Voice_<Grzesznik>_LCB_<nr>.json` (scope fali 4, rodzina PersonVoice).",
    "Kolejne planowane partie: persony z premier bannerów (000/00) → fale Canto I–V.",
    "",
    "## Etykiety pól (PL ← EN)",
    "",
]
for k, (pl, en) in FIELD_LABELS.items():
    lines.append(f"- **{pl}** ← *{en}* (`{k}`)")
lines += [
    "- **Śmierć** ← *Death* (`battle_dead`) — linia śmierci własnej; bazowe persony jej nie mają w danych.",
    "- **Uptie** ← *Uptying* (`gacksung`) — bazowe persony jej nie mają w danych.",
    "",
    "Konwencje adresowania Dana: Faust/Meursault/Ishmael/Sinclair/Heathcliff → **Zarządco**; Ryōshū → **zegarze**;",
    "Don Quixote → **Dostojny Zarządco**; Gregor → **Zarządco kolego**; Hong Lu/Rodion/Sinclair (Rozmowy po Uptie) → **Dante**.",
    "",
    "---",
    "",
]
for stem, fields in RAW.items():
    lines.append(f"## {NAMES[stem]} — `{stem}`")
    lines.append("")
    for k, (pl, en) in FIELD_LABELS.items():
        if k not in fields:
            continue
        lines.append(f"- **{pl}:** {fields[k]}")
        lines.append(f"  *({en[stem][k]})*" if False else f"  *EN: {EN[stem][k]}*")
    lines.append("")
OUT_MD.write_text("\n".join(lines), encoding="utf-8")
print(f"pv_batch1 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
