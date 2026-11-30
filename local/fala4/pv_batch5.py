# -*- coding: utf-8 -*-
# pv_batch5: odzywki PersonVoice — partia 5 (do Canto V): Heathcliff [Shi S5, R Corp. 4 Pack Króliki, N Corp. Mały Młot, Lobotomy E.G.O::Lisi Deszcz, Seven S4] + Ishmael [R Corp. 4 Pack Renifery, Shi S5, LCCB Zastępca Kierownika, Lobotomy E.G.O::Chlupot, Liu S4, Centrum Łodzi Trzonowca].
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUT_JSON = ROOT / "pv_batch5.json"
OUT_MD = ROOT / "pv_batch5.md"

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
"Voice_Heathcliff_ShiAsso4_10702": {
"get": "Równa śmierć czemuś tam albo… Cz. Nieważne, jestem tu, by rozwalić graty.",
"lobby_morning": "Cholera… Kto to dalej spał, gdy jego budzik zaczaił dzwonić? Każdemu z nich to wyrównam…",
"lobby_noon": "Na lunch… Zjadłbym coś surowego. Takie rzeczy, z których kapała krew.",
"lobby_night": "Widziałeś kiedyś czerwony księżyc, kumplu? To dopiero widok. Zakochałem się w nim od pierwszego wejrzenia.",
"smalltalk1": "…Martwisz się moimi ranami? Psiakrew, co za udręka. Nigdy więcej nie mów mi tego.",
"smalltalk2": "Jeśli nie ma żywych świadków do przywołania, to jest zamach—czego więcej potrzeba? Degeneraci nie przestają mi o to wypominać.",
"smalltalk3": "Ciągłe dźbanie w żyły szyjne to szczerze nudne. Nawet wręcz niezabawne, co?",
"smalltalk4": "Moje towarzystwo wciąż powtarza głupie bzdety. Cały ten bełkot o wewnętrznym spokoju i cisi albo coś… Nie lepiej nam wszystkim rozładować syf i ruszyć dalej?",
"smalltalk5": "Lubię, że kręcisz tym zegarem bez wielkiego narzekania. Ta dziura, którą ktoś wpiął mi w ramię przed niemało dniami, też musiała być nie lada problemem do wygojenia.",
"neglect": "Gdzieś się zwinąłeś? Cholera, Ishmael znalazłaby ich w kilka sekund…",
"formation": "Dobrze, dam ci coś, czego nie pożałujesz!",
"battleentry": "Po prostu mam zgnieść wszystko, co widzę, tak?",
"battle_select": "Dobrze, kogo mam zarżnąć?",
"battle_endcommand": "No to idę ich pociąć!",
"battle_break": "Cz…!",
"battle_enemy_break": "No i jak? Boli śmiertelnie, co?",
"battle_kill": "Cel wyczyszczony~",
"battle_allydead": "Nie wypada wychodzić na otwartą przestrzeń, jeśli nie ma umiejętności, by sobie z tym poradzić.",
"choice_success_p": "Patrz tu. Proces niech się pogrzebie, wszystko wyszło dobrze i pięknie na końcu, tak?",
"choice_fail_n": "Nie pierwszy raz wysyłają mnie do robót, do których nie nadaję.",
"battle_clear": "To było proste. Kogoś jeszcze mam dźgnąć?",
"battle_clear_ex": "Wszyscy oni byli dla mnie zdobyczą.",
"battle_defeat": "Mój miecz mówi, że to jeszcze nie koniec! Kumplu, wracamy do walki!",
"gacksung": "Mogę im dalej zarzynać, aż mi każesz przestać!",
},
"Voice_Heathcliff_RCorp4_10703": {
"get": "Hip-hop… skok w krop… Królik wskakuje. Żeby zmielić to na mąkę!",
"lobby_morning": "Co? Nigdy nie widział zająca, który wstaje wcześnie, by umyć pysk?",
"lobby_noon": "Masz dla mnie jakieś dobre misje? Takie, od których krew buzuje a oczy żarzą… Jedne z tych porywających.",
"lobby_night": "Może nie wyglądam, ale jestem nocnym stworzeniem— znaczy mrok przepycha mnie dalej.",
"smalltalk1": "Hej tam! Jeśli masz czas na głupie paplaniny, wyślij mnie lepiej na misję.",
"smalltalk2": "Jestem królikiem. Chodzę wszędzie, gdzie jest trawa do skubania.",
"smalltalk3": "Kto mówi, że króliki są słabe? Widziałeś kiedyś, co się dzieje, kiedy próbujesz walczyć z hordą głodnych królików?",
"smalltalk4": "Nie bierz zbyt do serca, jeśli cię obijam, gdy walczę, kumplu. To w naturze królika.",
"smalltalk5": "Twój zegar zdaje się całkiem użyteczny, więc czemu nie dołączysz do Zespołu Królików i nie poskaczesz ze mną?",
"neglect": "Wiedziałeś? Królik ma też dobre uszy.",
"formation": "Dobrze, pora skubać trochę trawy.",
"battleentry": "Oko moje wypatruje świeżej łaty trawy!",
"battle_select": "Masz jakiś bombastyczny plan?",
"battle_endcommand": "Skacz!",
"battle_break": "Hah…!",
"battle_enemy_break": "Dalej, oszalej dla mnie!",
"battle_kill": "Whew, dobrze się to żuje.",
"battle_allydead": "Klasknąłeś już? Czyżbyś tęsknił, albo co.",
"choice_success_p": "Proste jak surówka.",
"choice_fail_n": "Szedłem za rozkazami. Swoje zażalenia możesz powiedzieć wyższym sztosom.",
"battle_clear": "No i jak? Zaskakująco silny i niebywale szybki, co?",
"battle_clear_ex": "Moje mięśnie dygotają z ekscytacji. Masz kogoś jeszcze do szarpanki? Dopiero się rozgrzewam!",
"battle_defeat": "Nie czas na odpoczynek. Wracamy od razu do walki!",
"gacksung": "Dobrze, to jest dokładnie to, co lubię widzieć!",
},
"Voice_Heathcliff_Ncorp_10704": {
"get": "No, ja—ja jestem… Czekaj, ty nie jesteś przełożonym… Co?",
"lobby_morning": "Jestem zajęty o tej porze dnia. Nie odzywaj się do mnie. Oh… Gdzie położyłem swoją książkę?",
"lobby_noon": "Heretycy zostaną oczysz— Gah. Co to było? Diabli… To wciąż się dzieje po posiłkach.",
"lobby_night": "Ciekawe, czy zaśnę dziś na czas… Ty powinien spać, póki możesz.",
"smalltalk1": "Koniec gadania do mnie. Muszę, by ten fragment utkwił mi w głowie, a ty nie pomagasz.",
"smalltalk2": "Mam nadzieję, że kiedyś dostanę porządnego posiłku. Mam dosyć otwierania tych puszek miazgi…",
"smalltalk3": "Heren—! Ah, cholera… Zdejmiesz w końcu tę ohydną maskę? Prawie cię zabiłem!",
"smalltalk4": "Moje oczy wyglądają na zapadnięte…? Tak, nie spałem. Każali mi recytować książkę przez całą noc za pięć minut spóźnienia na ostatnie zebranie.",
"smalltalk5": "Jestem… młotem… On, który będzie ściskany… by rozbić brud…",
"neglect": "…Nikogo nie ma? Zdaje się, że… krótka przerwa nie zaszkodzi.",
"formation": "Tak! Oh… No tak.",
"battleentry": "Haaa… Nadszedł czas.",
"battle_select": "Cóż znowu…",
"battle_endcommand": "„Oczy…szczam.” Tak to szło?",
"battle_break": "…Gah! Gdzie ja…",
"battle_enemy_break": "Wyeliminować heretyka…",
"battle_kill": "…Jeszcze jeden pada.",
"battle_dead": "Diabli… Catherine…",
"choice_success_p": "Zrobiłem, jak kazano.",
"choice_fail_n": "Zrobiłem, jak kazano, a jednak…",
"battle_clear": "Udamy się… teraz z powrotem?",
"battle_clear_ex": "Jeśli się nie zawiodę… zdołam kiedyś wrócić, prawda?",
"battle_defeat": "Nie, to niemożliwe! Je—Jeśli wrócę w takim stanie… Nrgh!",
"gacksung": "Ja…? Nie, nie sądzę, bym zasługiwał na tyle… Tyle że nie mogę odmówić, jeśli mówisz poważnie.",
},
"Voice_Heathcliff_LEGO_10705": {
"get": "...Odejdź. Nie dziubaj mnie.",
"lobby_morning": "Nie pojmuję, która jest pora, jeśli słońce nie wpadnie... Hej, jest już rano?",
"lobby_noon": "Kiedy budzę się po zasnięciu w tych szatach... Znajduję siebie w zaułkach pełnych śmieci jak tu. To miejsce, które jest takie jak ja.",
"lobby_night": "Lepiej śpij wcześnie. Jeśli zrobi się zbyt późno... czasem robi się za zimno, by zasnąć.",
"smalltalk1": "Nie kręć się tak przede mną, jesteś uciążliwością... Mogę cię skatować tym starym parasolem.",
"smalltalk2": "...Imię? Nie nadawałem żadnego. Ono może odejść ode mnie w każdej chwili. ...Nie rób tej miny.",
"smalltalk3": "Mnóstwo ciemnych kątów na Zaułkach... Ten pozwala mi odprężyć się najbardziej. Nikt nie przechodzi, nikt nie zwraca na mnie uwagi.",
"smalltalk4": "Nie waż się być tak pewny siebie. Zniszczę każdą technologię świata własnymi rękami. ...Jeśli staniesz mi na drodze, dźgnę cię od razu.",
"smalltalk5": "Parasole są poręczne... Nie oczekuję od ciebie niczego. Po prostu… śmiało, spróbuj. Pokażę ci, jak bardzo boli mieć postrzępione złamane żebra z wyrzuconego parasola wbite w siebie.",
"neglect": "Hmph. Skończyłeś się ze mną bawić?",
"formation": "...Za wolny świat.",
"battleentry": "Ich zmielę, to jasne.",
"battle_select": "...Co?",
"battle_endcommand": "Rozbiję cię na papkę.",
"battle_break": "Diabli wzięli!",
"battle_enemy_break": "Haha, popatrz, jak się ślizgają.",
"battle_kill": "Nie lada rozgrzebane, co?",
"battle_dead": "Jeszcze nie... Wciąż mam sprawy do zrobienia...",
"choice_success_p": "No cóż, to było proste, co?",
"choice_fail_n": "Nie zrobiłem tego celowo. Wiesz o tym, prawda?",
"battle_clear": "Za porzuconych...",
"battle_clear_ex": "Haah~ Trochę się postarałem.",
"battle_defeat": "Cz... Znowu porażka. I teraz wyrzucisz mnie?",
"gacksung": "Udawać przyzwoitego możesz, ile chcesz... Pozostanę czujny i podejrzliwy wobec ciebie, aż cała technologia zostanie wyzwolona.",
},
"Voice_Heathcliff_Seven_10706": {
"get": "Wszystkie poszlaki wskazują na wniosek, że ta sprawa była… Agh, psiakrew, prawie miałem! Chwila.",
"lobby_morning": "Nie przeszkadzaj mi dziś rano. Staram się pojąć tę sprawę, a nie pragnę żadnych zakłóceń.",
"lobby_noon": "Herbata...? No, południe, więc nie odmówiłbym filiżanki, ale... Haah, trochę niezręcznie tam iść w tej chwili. Mam wieczne zaległości z wnioskiem tej sprawy, a nie chcę, by bufetowa gnała na mnie spojrzenia nad ladą.",
"lobby_night": "Nie jestem tu, bo chcę tu być. Po prostu... Nie mogę mrugnąć okiem, zanim ta sprawa zostanie zakończona. Inaczej będzie mnie gryźć z tyłu głowy całą noc.",
"smalltalk1": "Nie nazywaj mnie profilerem ani innym wielkim tytułem. Nie robię nic wspaniałego... Po prostu snuję domysły na bazie śmieci znalezionych tu i tam.",
"smalltalk2": "Haah... Nie twierdzę, że jestem całkiem pewny, ale popatrz na jego akta. Uważam, że ten palant ma już celę na plecach. Uh, czy ja właśnie—nie, nie. Nie nazwałem naszego klienta 'tym palantem'. Zamknij się, nie nazwałem.",
"smalltalk3": "Cz. Wiesz, co jest trudniejsze niż wyciąganie wniosków o sprawie? Pisanie sprawozdania uzupełniającego. Gdyby tylko jakiś gość mógł uporządkować moje myśli w zgrabne sprawozdanie, podczas gdy je narruję.",
"smalltalk4": "Myślę, że jesteśmy całkiem dobrzy w tym sy— znaczy się, zarządzaniu pokontraktowym. Mogę też potwierdzić, czy moje przewidywania były trafne... Poza tym, mogę połamać kilka czaszek. Dość zaangażowałem się w tę sprawę w toku śledztwa, wiesz.",
"smalltalk5": "Rzecz jasna, ogarnięcie tych idiotów to o wiele łatwiejsza robota. Nawet nie muszę używać mózgu. Cóż... nie żebym nie lubił analiz spraw. To ma swoje uroki.",
"neglect": "Czyli... tak to wygl— Haah, no proszę spojrzeć.",
"formation": "Zarządzanie pokontraktowe, tak?",
"battleentry": "Chodźmy rozwiązać tę sprawę, co?",
"battle_select": "Hm? Co. To nie on? Niemożliwe.",
"battle_endcommand": "To ty?!",
"battle_break": "Kah...",
"battle_enemy_break": "Chwiejesz się, co?",
"battle_kill": "No dobrze, ten jest załatwiony.",
"battle_dead": "Ah... To... dziwne. To odstępuje... od wzorców.",
"choice_success_p": "Hmph, wiedziałem.",
"choice_fail_n": "Nie to? Niemożliwe. Ale moje przeczucie...",
"battle_clear": "Trafiłem w dziesiątkę na końcu, prawda? Nie jestem głupkiem, żebyś wiedział!",
"battle_clear_ex": "I to jest tyle, ile zaniesie mnie moja intuicja. Nie mylę się znowu... prawda?",
"battle_defeat": "Psiakrew, nie spodziewałem się, że sprawy pójdą na opak w zarządzaniu pokontraktowym... To wcale nie tak, jak myślałem, że pójdzie.",
"gacksung": "Ah. Aha. Zanieś tę myśl. Zaczynam łączyć kropki. ...Ahh, więc tak to się stało... Dobrze. Pogadamy później. Aha, dzięki.",
},
"Voice_Ishmael_RCorp4_10802": {
"get": "Whew, odpuśćmy formalności. Co mam zrobić?",
"lobby_morning": "Zwyczajnie spędzam poranek w medytacji. Muszę oczyścić umysł z rozproszeń.",
"lobby_noon": "Haah, czemu wszyscy tak hałasują około południa? Nie mogą jeść swoich posiłków po cichu?",
"lobby_night": "Uff… W końcu mogę mieć trochę pokoju i ciszy. Proszę, nie odzywaj się do mnie. Potrzebuję odpoczynku.",
"smalltalk1": "Knh… Daj mi chwilę. Moja—moja głowa, rozrywa się… Ahh… Już lepiej. Dzieje się to ostatnio bardzo często.",
"smalltalk2": "Muszę pozostać skupiona w każdym czasie. Innymi słowy, nie stać mnie na angażowanie się w nieistotne paplaniny z tobą.",
"smalltalk3": "Unh… Jeśli zobaczysz moje poroże dygotające, jakby zaraz miało pęknąć, każ wszystkim ewakuować się…",
"smalltalk4": "Zarządco, hipotetycznie mówiąc… przy najdrobniejszej szansie, że stracę umysł… Jeśli to się faktycznie stanie… czy twój zegar może to odwrócić także?",
"smalltalk5": "Trzymanie ciasnych lejców na mojej poczytalności… pociąga utrzymywanie świadomej kontroli nawet we śnie. Nie pamiętam już, jak czuje się głęboki sen.",
"neglect": "Robisz jedną z moich najmniej ulubionych rzeczy: przywołujesz mnie tu, by potem mnie zostawić.",
"formation": "Kngh… Jestem—gotowa.",
"battleentry": "Zabierzmy się do tego prędko.",
"battle_select": "Jestem przy zdrowych zmysłach… na razie.",
"battle_endcommand": "Whew… Wstępuję w bój.",
"battle_break": "Argh!",
"battle_enemy_break": "Twój umysł… jest zbytnio łatwy do rozwiania.",
"battle_kill": "Whew… Hałasu jest o odrobinę mniej.",
"battle_allydead": "Urgh… Moja głowa… Za dużo hałasu…",
"choice_success_p": "Zadanie… ukończone.",
"choice_fail_n": "Przepraszam. …Nrh, moja głowa bije.",
"battle_clear": "Jak… szczęśliwie… Udało nam się skończyć to, podczas gdy byłam przy zmysłach.",
"battle_clear_ex": "Hngh… Wyładowanie elektryczne było zbyt intensywne. Boli, ale… przynajmniej się skończyło.",
"battle_defeat": "Gah… Moja głowa… Czy psychiki wszystkich innych są w porządku?",
"gacksung": "Hngh… Haah, czuję, że moja moc stała się silniejsza… ale moje bóle głowy też się pogorszyły…",
},
"Voice_Ishmael_ShiAsso5_10803": {
"get": "Z nieskazitelną szybkością… uciszę ich.",
"lobby_morning": "Poranek zawsze jest cichy. To także zaskakująco zdatna pora na zamach z racji braku przechodniów.",
"lobby_noon": "Czy jest coś, co chcesz powiedzieć? Stać mnie na chwilę, by to usłyszeć.",
"lobby_night": "Księżycowy blask się rozprasza… To sprzyjający dzień, by zatopić się w cieniu.",
"smalltalk1": "Zawsze obserwuję, Zarządco. Po prostu przywołaj, gdy czegoś potrzebujesz.",
"smalltalk2": "Podaj mi mój następny cel. Załatwię go prędko.",
"smalltalk3": "Heathcliff ostatnio mnie irytuje… Choć nie mogę zaprzeczyć, że przynosi znośne rezultaty. Ta notatka? …Nic, o co warto się martwić.",
"smalltalk4": "Tam, gdzie kiedyś byłam… czy sprawy potoczyłyby się inaczej, gdybyś tam był z nami? Czy tamto piekło mogłoby być… nieco znośniejsze?",
"smalltalk5": "Upodobałam sobie barwę czerwoną. Głębszy odcień wyznacza nieustający krwotok i prędko przybywającą zagładę. …Poza tym to też barwa twej głowy.",
"neglect": "Wykonawczy Zarządco…? Naprawdę myślisz, że możesz przede mną się ukryć?",
"formation": "Wyrównany los dla wszystkich.",
"battleentry": "To mój cel? Powinno być łatwo.",
"battle_select": "Nie wypada odwiedzać mnie w środku misji…",
"battle_endcommand": "Niewidziana przez nikogo.",
"battle_break": "Ah!",
"battle_enemy_break": "Następny uciszę ciebie.",
"battle_kill": "Całkowite milczenie.",
"battle_allydead": "Whew… Byłoby ci dobrze, gdybyś pozostał ukryty.",
"choice_success_p": "Nawet nie liczyłoby się jako misja niskiego rzędu.",
"choice_fail_n": "Jestem pewna, że mówiłam ci prawdopodobieństwo sukcesu tej misji…",
"battle_clear": "Przewidziany wniosek. Jaka jest moja następna misja?",
"battle_clear_ex": "To była gładka bitwa. Zdołałam przejrzeć na wylot wszystkie słabości wroga.",
"battle_defeat": "Czy byłam zbyt szybka, by reszta mogła iść za mną?",
"gacksung": "Odpłacę przysługę swoim występem, teraz, gdy jest on bardziej niezawodny i skuteczny.",
},
"Voice_Ishmael_Sode_10804": {
"get": "Tu Ishmael. Czy jest coś, w czym mogę pomóc?",
"lobby_morning": "Ah, byłam… przy porannej rutynie. Muszę rozgrzać ciało przed tym, co nadejdzie.",
"lobby_noon": "Pilnuję, by mieć zrównoważoną dietę w każdym czasie. Prawdziwi profesjonaliści nie są wybrednymi jedzaczami.",
"lobby_night": "Czy miałeś nieskłócony dzień, Zarządco? Wygląda na to, że mogę w końcu odpocząć.",
"smalltalk1": "Znam się na wydajnym planowaniu misji i rekonesansie lepiej niż ktokolwiek.",
"smalltalk2": "Jedną z kluczowych jakości, jakie zarządca musi posiadać, jest zdolność wykorzystania asowych członków swej drużyny.",
"smalltalk3": "Podczas wykonywania misji nie ma nic gorszego niż szarżowanie bez myśli— jak pewien ktoś. Trzeba przewidzieć każdą zmienną.",
"smalltalk4": "Wiem—wiem, że potrafię być obsesyjna co do planowania z wyprzedzeniem. W mojej obronie jednak powiem: powinieneś dobrze wiedzieć, że nawet mały błąd może doprowadzić do dysharmonii i w konsekwencji totalnej klęski.",
"smalltalk5": "Od czasu do czasu… twoje zdolności uspokajają mnie, Zarządco. Ale w tym samym czasie zostawiają mnie z tym pustym uczuciem. Myśląc o moich starych towarzyszach— nie mogli nawet zostać godnie pogrzebani…",
"neglect": "Wzdycham… Udałeś się znowu sprzątać po innych?",
"formation": "Misja potwierdzona, teraz w pogotowiu.",
"battleentry": "Przygotowania ukończone. Czekam na rozkazy.",
"battle_select": "…Wykonuję.",
"battle_endcommand": "Rozpoczynam walkę z celem.",
"battle_break": "Ah!",
"battle_enemy_break": "Cel wyłączony z boju.",
"battle_kill": "Potwierdzona neutralizacja celu.",
"battle_allydead": "…Sanitariuszu, czyż nie mamy zespołu medycznego?",
"choice_success_p": "Achhem, melduję, że jesteśmy czysti.",
"choice_fail_n": "Status misji… porażka.",
"battle_clear": "Misja ukończona. Powrót do bazy zgodnie z procedurą. Kończę.",
"battle_clear_ex": "To może przynieść mi medal… Ah, nie bierz pod uwagę tej transmisji! Misja ukończona. I-Ishmael, kończę!",
"battle_defeat": "Moja metodologia była nieskazitelna. Jeśli szukasz powodu naszej porażki, uprzejmie szukaj gdzie indziej.",
"gacksung": "Awans? Tak, byłam tego świadoma. …Przypuszczam, że należą ci się podziękowania.",
},
"Voice_Ishmael_LEGO_10805": {
"get": "Haah... Proszę, wstrzymaj ten śmiech. Czy wygląda na to, że nosiłam to, bo mi się podobało?",
"lobby_morning": "Jest rano, a już czuję się jak ścierwo... Oh, wybacz, słyszałeś to? Ale... to naprawdę prawda.",
"lobby_noon": "Wiesz, ta lepka rzecz ma obrzydliwy smak. Skąd wiem...? Nie chciało mi się zdejmować jej w porze lunche, i... zatrzymajmy się tu.",
"lobby_night": "Plusy, mówisz? Patrz no na to. Skrzydła świecą. Nie trzeba włączać świateł nocą. Zdaje się, że to jedyny plus, jaki ma.",
"smalltalk1": "Dziwnie rzecz biorąc... podczas gdy ciągnie mój nastrój na dno beczki, nie jest właściwie tak ciężki, jak wygląda.",
"smalltalk2": "Ahah! ...D-Daj mi spokój, proszę... Haah, śmieję się jak pijacy, odkąd to założyłam. To beznadziejne.",
"smalltalk3": "...Ile razy masz pytać? Nie umiem latać. No, spójrz, jak małe są te skrzydła, i... Haah, odpuść.",
"smalltalk4": "Mmm... Kieliszek wina baśniowego... Co sprawia, że wciąż powiem takie rzeczy? Zarządco! Znasz odpowiedź, prawda?!",
"smalltalk5": "Wciąż nie wiem, czemu muszę używać tej rzeczy... ale, staje się coraz znajomsza, im dalej jej używam. Nie! Nie mówię o tej galaretowatej rzeczy, mam na myśli konkretnie broń!",
"neglect": "Haah... Nawet nie mam ochoty siadać, ta rzecz przykleja się do krzeseł, jeśli spróbuję...",
"formation": "Chodźmy uwolnić trochę technologii. Nie jestem aż tak obita w tym, więc... Mogę być odrobinę powolna.",
"battleentry": "Ugh... To galaretowate.",
"battle_select": "Nie w nastroju, proszę krótko.",
"battle_endcommand": "No to ruszam!",
"battle_break": "Bwegh...",
"battle_enemy_break": "Toast! ...Mam na myśli, czyste trafienie, prawda?",
"battle_kill": "Zbity przez trunkę.",
"battle_dead": "Bah... Musiałeś pozostać lepkim... aż do gorzkiego końca...",
"choice_success_p": "Obserwacja z kleistą zawziętością opłaciła się.",
"choice_fail_n": "Ugh, to wina tej rzeczy, że wchodzi w drogę.",
"battle_clear": "Uff. To jakoś załatwione. ...To pomoże uwolnić więcej technologii, prawda?",
"battle_clear_ex": "Ahah! Skoro to zrobione, napijmy się czegoś baśniowego... Oh, znowu przepadłam w tej bredni... Wracajmy.",
"battle_defeat": "Diabli wzięli... Nie udało się wyzwolić. Nic nie wychodzi.",
"gacksung": "Oh, radość... Dostaję uznanie za tę bzdurę... Nie jestem pewna, jak mam się z tym czuć.",
},
"Voice_Ishmael_LiuAsso4_10806": {
"get": "Przywołałeś mnie? Au, mój język płonie... No tak, w czym mogę pomóc?",
"lobby_morning": "Choć często ćwiczymy fizycznie... wciąż mamy papierologię do ogarnięcia rano. Są też spotkania.",
"lobby_noon": "Dobra~ Chodźmy najpierw coś zjeść. Nie pójdziesz z nami, jeśli znów będzie makaron z wołowiną? Znaczy, jakie inne miejsce tutej serwuje tak dobre posiłki?",
"lobby_night": "Haah... Może powinienem nosić okulary przeciwsłoneczne na nocny trening. Wszystkie te migoczące płomienie męczą moje oczy.",
"smalltalk1": "Ten lokal? Jasne, chodzę tu często. Jestem stałą bywalczynią.",
"smalltalk2": "Haft tej odzieży został zrobiony z kamieni księżycowych. Słyszałam, że wyższe sekcje dostają więcej tych wyszywanek.",
"smalltalk3": "Wyglądamy, jakbyśmy dobrze się rozumeli? Cóż... Widzę, skąd to wrażenie. Zbieramy się i ocieramy ramionami o siebie niemal cały czas, w końcu. Hmph, a jednak nie chcą dołączyć do mnie na posiłek ani niemal tak często.",
"smalltalk4": "Stowarzyszenie Liu oferuje sposobności nauki wszelakich sztuk walki i technik, Bajiquan było moim osobistym faworytem.",
"smalltalk5": "Ah... Chcesz wiedzieć, jak radzimy sobie z ostrymi broniami? Heh, ta kurtka nie jest łatwa do przebicia przez takie tam. Tkanina używana przez moich wspólników w wyższych sekcjach zatrzymuje jeszcze więcej, sądzę?",
"neglect": "Hmm... Powinnam poszukać... co zjeść następnym razem?",
"formation": "Jestem z tobą.",
"battleentry": "Zajmę przód.",
"battle_select": "Trzymaj dystans. Nabawisz się kontuzji.",
"battle_endcommand": "Zakończę to za moment.",
"battle_break": "Kgh...",
"battle_enemy_break": "To jeden...",
"battle_kill": "W rynnę!",
"battle_dead": "Agh... Przydałaby się... naprawdę... miska makaronu... z wołowiną.",
"choice_success_p": "To nie jest żadnym kłopotem.",
"choice_fail_n": "Cz... Porażka.",
"battle_clear": "To... nie było aż tak złe, nie sądzisz?",
"battle_clear_ex": "Uff~ To była robota dobrze wykonana. Chcesz zjeść makaron z wołowiną w drodze powrotnej?",
"battle_defeat": "Potrzebuję... więcej doświadczenia i treningu, zdaje się...",
"gacksung": "...Rozumiem. Będę zajętsza, czyż nie. No cóż, będę trenować, by się przygotować.",
},
"Voice_Ishmael_Ucorp_10807": {
"get": "Haah, trzymaj dystans. Wciąż mam masy krabów do polowania. Poza tym... na pewno NIE chcesz krabich wnętrzności na sobie.",
"lobby_morning": "Wczesny ptak dostaje robaka, wiesz. I kolację. I porę na picie.",
"lobby_noon": "Uff... Parzy jak diabli. Poważnie. Chcesz wiedzieć, co więcej? Około południa to miejsce robi się okropnie wilgotne i zaczyna śmierdzieć rybą. To wkurzające.",
"lobby_night": "No, słońce zaszło, i pora mi wracać do domu na dziś. I zgadnij co? Dziś odkorkuję moje sekretne wino! Hehe.",
"smalltalk1": "Gdyby tylko pogoda była odrobinę chłodniejsza. Ugh...",
"smalltalk2": "Hej... Uważaj z tym napędem kraba. Ma dorabianą przeróbkę ze złomu, więc mógłby połamać twe kości, jeśli nie będziesz uważać.",
"smalltalk3": "Oh, co robię? Uh, trzeba najpierw zdjąć złom ze śmietnikowych krabów, zanim je przetworzymy... Tak robimy nowe rzeczy ze złomu, prowadzimy warsztat i ugotowujemy sobie kolację.",
"smalltalk4": "Teraz, kiedy o tym myślę... ten wielki raz wpełzał aż do naszego warsztatu. Zabił wszystkich, którzy pomogli nam stanąć na nogi, i... po prostu odszedł. Nie pielęgnuję jednak żadnej nienawiści do niego. Wielki stwór, ja, oboje walczymy po prostu o przetrwanie. ...Nawet nie wiem, czy to ten sam.",
"smalltalk5": "Hmph~ Przestań być abstynentem i dołączaj do nas czasem, co?",
"neglect": "Uff... tak tu gorąco...",
"formation": "Chwytajcie swoje narzędzia, wszyscy.",
"battleentry": "Gotowa do nurkowania.",
"battle_select": "Co tam?",
"battle_endcommand": "Harponuję cię i rozłupię.",
"battle_break": "Au...",
"battle_enemy_break": "No i jak? Boli, jestem pewna.",
"battle_kill": "Zgnieciona.",
"battle_dead": "Ah... Haa... Czy to... koniec?",
"choice_success_p": "Świetnie, udało się!",
"choice_fail_n": "Ech, nie jestem co do tego pewna...",
"battle_clear": "No chodź, wracajmy do domu, umyć się i odpocząć.",
"battle_clear_ex": "Hmm... To będzie całkiem dochodowe. Co powiecie na grilla z jakiegoś lądowego zwierza, po raz pierwszy?",
"battle_defeat": "Wzdycham... Teraz muszę zapłacić kary pieniężne, czyż nie?",
"gacksung": "Hup... Zrobiłam kilka modyfikacji w napędzie kraba. Mogę spróbować użyć tego, by złapać wielkiego.",
},
}

NAMES = {
"Voice_Heathcliff_ShiAsso4_10702": ("Heathcliff — Południowe Stowarzyszenie Shi, Sekcja 5", "Shi Assoc. South Section 4 Heathcliff"),
"Voice_Heathcliff_RCorp4_10703": ("Heathcliff — R Corp. 4 Pack, Oddział Królików", "R Corp. 4th Pack Rabbit Heathcliff"),
"Voice_Heathcliff_Ncorp_10704": ("Heathcliff — Korp. N, Mały Młot", "N Corp. Kleinhammer Heathcliff"),
"Voice_Heathcliff_LEGO_10705": ("Heathcliff — Lobotomy E.G.O::Lisi Deszcz", "Lobotomy E.G.O::Sunshower Heathcliff"),
"Voice_Heathcliff_Seven_10706": ("Heathcliff — Południowe Stowarzyszenie Seven, Sekcja 4", "Seven Assoc. South Section 4 Heathcliff"),
"Voice_Ishmael_RCorp4_10802": ("Ishmael — R Corp. 4 Pack, Zespół Reniferów", "R Corp. 4th Pack Reindeer Ishmael"),
"Voice_Ishmael_ShiAsso5_10803": ("Ishmael — Południowe Stowarzyszenie Shi, Sekcja 5", "Shi Assoc. South Section 5 Ishmael"),
"Voice_Ishmael_Sode_10804": ("Ishmael — LCCB, Zastępca Kierownika", "LCCB Assistant Manager Ishmael"),
"Voice_Ishmael_LEGO_10805": ("Ishmael — Lobotomy E.G.O::Chlupot", "Lobotomy E.G.O::Sloshing Ishmael"),
"Voice_Ishmael_LiuAsso4_10806": ("Ishmael — Południowe Stowarzyszenie Liu, Sekcja 4", "Liu Assoc. South Section 4 Ishmael"),
"Voice_Ishmael_Ucorp_10807": ("Ishmael — Centrum Łodzi Trzonowca, Fikser", "Molar Boatworks Fixer Ishmael"),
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
    "# Odzywki Person (IDs) — partia 5: Heathcliff i Ishmael (do Canto V)",
    "",
    "Tożsamości wydane do 2023-11-16 (premiera Canto V). Część 1/2 rosteru Heathcliffa i Ishmael.",
    "",
    "## Heathcliff",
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
print(f"pv_batch5 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
