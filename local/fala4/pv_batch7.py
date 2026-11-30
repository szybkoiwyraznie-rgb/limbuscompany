# -*- coding: utf-8 -*-
# pv_batch7: odzywki PersonVoice — partia 7 (do Canto V, finał): Outis [Ród Ostrza Salsu, Korp. G Główny Kierownik, Seven S6 Dyrektorka, Biuro Trzonowca Fixer] + Gregor [Liu S6, Korp. G Pierwszy Porucznik, R.B.O.P. Sous-chef, Warsztat Różanego Klucza Fixer, Zwei S4, Piraci Podwójnego Haka Pierwsza Oficer].
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUT_JSON = ROOT / "pv_batch7.json"
OUT_MD = ROOT / "pv_batch7.md"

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
"Voice_Outis_SwordGroup_11102": {
"get": "Podążyłam za nurtem do tego miejsca, i zetnę wszystko, co mu przeszkadza.",
"lobby_morning": "Zwyczajnie wstaję wcześnie rano. Obserwacja słońca nad horyzontem daje mi poczucie, że dzień się rozpoczął.",
"lobby_noon": "Rodion… Nalegała bez końca, by zabrać mnie do restauracji. Choć pojęcie jest mi obce, zdaje się, że niektórzy czerpią radość z jedzenia.",
"lobby_night": "Kiedy pragniesz oczyścić umysł, podziwianie księżycowego blasku może pomóc.",
"smalltalk1": "Nie należy powstrzymywać się od ścinania wszystkiego, co zagradza twej drodze, nawet jeśli ma to zranić także twe serce.",
"smalltalk2": "Nie lubię długich rozmów. Żadne słowa nie trzymają większego ciężaru niż te zderzających się ostrzy.",
"smalltalk3": "Noszenie miecza naturalnie czyni twój umysł spokojnym a twe czyny prędkie.",
"smalltalk4": "Zostać dowódcą to żeglować bezkresnym morzem. To szeroko rozpięta próba, bez celu w jasnym polu widzenia… a jednak nie ma dokąd się cofnąć.",
"smalltalk5": "Do jakich granic jesteś gotów iść dla dobra twego celu, Wykonawczy Zarządco? Wraz z tym… ile z siebie możesz znieść się do utraty?",
"neglect": "Obecnie, zaawansowana technologia czyni zacieranie plam krwi trywialnym zadaniem, jakby tylko słusznie było zapominać o śmierci tak łatwo.",
"formation": "Rozprawię się z nimi.",
"battleentry": "Nastała pora, by ostrza się spotkały.",
"battle_select": "Będę wdzięczna, jeśli zrobisz to najprościej.",
"battle_endcommand": "Nie ustąpię.",
"battle_break": "Mmpf!",
"battle_enemy_break": "Powinnam zdołać zgładzić ich z łatwością.",
"battle_kill": "Rezultat zasłużony przez spokój.",
"battle_allydead": "To musi być trudne do wydobrania, Wykonawczy Zarządco.",
"choice_success_p": "Widzę, że znasz się na mieczu.",
"choice_fail_n": "To była moja wina, że zaniedbałam trening.",
"battle_clear": "Jedynie podążyłam za ścieżką, którą widziałam.",
"battle_clear_ex": "Zgładziłam ich wszystkich, tańcząc w rytm nurte.",
"battle_defeat": "Nie pielęgnuję żadnych żalów.",
"gacksung": "Jeśli tak pragniesz… Będę ci służyć.",
},
"Voice_Outis_GCorpBoss_11103": {
"get": "Od tej chwili, ktokolwiek zmarszczy przy mnie brew zostanie niehonorowo zwolniony ze służby.",
"lobby_morning": "Późne wstawanie nie jest tolerowane pod moim okiem. Takie spóźnienie w czasie wojny to otwarte proszenie się o śmierć.",
"lobby_noon": "Popatrzcie na te narawsze, przygotowujące się do krzątania się po okolicy w poszukiwaniu miejsca na posiłek… Sugeruję, by zgromadzić racje w autobusie.",
"lobby_night": "Nie miałam luksusu porządnego snu od dawna. Widziałam na własne oczy dewastację, która czekała mnie po chwili odpoczynku.",
"smalltalk1": "Nigdy dość nie oczekiwałam spotkania tego człowieka tu— naszego wojennego bohatera, który zniknął, ledwie wojna się skończyła…",
"smalltalk2": "Rój owadów nigdy nie zna odwrotu. Wyruszają bez cienia zastrzeżenia, a ich żuchwy gryzą nawet umarłych.",
"smalltalk3": "Moje stare podwładne… Rzucały się naprzód na jeden gest mej dłoni, posuwając się aż nie zostawały po nich puste łupiny. Ostra opozycja wobec tego, co mam tu.",
"smalltalk4": "Wciąż nie przywykłam do błękitnego nieba, jak i do faktu, że mogę swobodnie oddychać tym powietrzem… i do braku krzyków i wrzasków, które przełamywały świt.",
"smalltalk5": "Przyjmowanie rozkazów od kogoś z zerowym doświadczeniem bojowym było dla mnie niezgłębne. Jednak… Uczę się tu, że każda reguła ma swoje wyjątki.",
"neglect": "Może apel w całym oddziale wleje im trochę rozumu…",
"formation": "Gotowa do wypadu!",
"battleentry": "Polegam na twoim dowodzeniu.",
"battle_select": "Potrzebujesz mej rady?",
"battle_endcommand": "Rzucam się do szarży.",
"battle_break": "Cz!",
"battle_enemy_break": "Wykryłam podatność.",
"battle_kill": "Dokąd idę następnie?",
"battle_allydead": "Dziś nocą będzie pełen apel.",
"choice_success_p": "Doskonałe dowodzenie.",
"choice_fail_n": "Nie mogę oczekiwać, by każdy rozkaz był nieskazitelny.",
"battle_clear": "Jesteście gorsi niż szkodniki.",
"battle_clear_ex": "Muszę przyznać, że twe dowodzenie rywalizuje z moim.",
"battle_defeat": "Gdybym tylko objęła totalne dowodzenie…",
"gacksung": "Pozdrowienia. Będę robić wszystko, by służyć.",
},
"Voice_Outist_SevenAsso6_11104": {
"get": "Hm, to Outis. Co cię tu sprowadza?",
"lobby_morning": "Praca jest w przygotowaniu o tej porze dnia, więc niewiele mogę dla ciebie zrobić, nawet jeśli odwiedzisz mnie teraz… Cóż, przypuszczam, że mogę usłyszeć, co masz do powiedzenia.",
"lobby_noon": "Lunch? Ah, możesz zostawić go tam. Jestem dość zajęta tym dokumentem… Oh, pytałeś o jedzenie na mieście? Wybacz, nie zdołam znaleźć na to czasu.",
"lobby_night": "Możesz opuścić biuro przede mną— dam radę. Tylko słusznie jest, by zwierzchnicy brali na siebie trudne sprawy.",
"smalltalk1": "Czy mógłbyś przynieść mi czarnej herbaty? Oto pieniądze, których potrzebujesz. Weź coś też dla siebie.",
"smalltalk2": "Choć nie zdołam użyczyć wiele czasu… Nie mogę trzymać kogoś w oczekiwaniu wiecznie. W czym sprawa?",
"smalltalk3": "O ile praca w terenie nie jest aż tak zła… Po prostu nie dorównuje wygodzie siedzenia przy biurku.",
"smalltalk4": "Sekcja 6 może być na najniższym szczeblu, ale ma swój udział wartościowych osobników. Ostatnio zauważam ich więcej… Ich gust co do napojów też pasuje do mojego.",
"smalltalk5": "…mówiąc to wszystko, od dłuższego czasu myślę o usłyszeniu myśli kogoś, o kim wiem, że mogę mu zaufać. …Drzemiesz? Hm, praca musiała cię wyrobić. Dam ci pół dnia wolnego, więc idź złapać odpoczynek, którego potrzebujesz. Pogadamy, kiedy dojdziesz do siebie.",
"neglect": "Tu Outis, Dyrektorka Sekcji 6 Południowego Oddziału. Jestem teraz nieobecna, więc jeśli masz jakieś ważne sprawy do przekazania, zostaw wiadomość po sygnale.",
"formation": "Potrzebujesz dowódcy w terenie?",
"battleentry": "…Chodźmy.",
"battle_select": "Masz zdanie, które chcesz wypowiedzieć?",
"battle_endcommand": "Biorę dowództwo.",
"battle_break": "Kgh…",
"battle_enemy_break": "Jesteś pełen dziur.",
"battle_kill": "Padł jeden.",
"battle_dead": "Jak się obawiałam… Nie nadaję się do terenu…",
"choice_success_p": "Dokładnie jak przewidziano.",
"choice_fail_n": "To było… nie całkiem to, co przewidziałam.",
"battle_clear": "To była porządna przechadzka. Wracajmy do biura.",
"battle_clear_ex": "Rozpętałam nieco większy tumult, niż myślałam… Szkoda byłoby uwięzić te zdolności przy biurku.",
"battle_defeat": "Cz… Zardzewiałam aż nazbyt prędko, prawda?",
"gacksung": "To znaczy dla mnie więcej pracy w terenie, prawda… Cóż, dobrze. Nie odmówię dodatkowego doświadczenia.",
},
"Voice_Outis_Molar_11105": {
"get": "Ah... Czego? Powoli, mam piekielnego kaca.",
"lobby_morning": "Ugh... Przeklęte kace... Ah, kontrakt? Wybacz, ale proszę idź porozmawiać z innym— Urk.",
"lobby_noon": "Uff, w końcu zaczynam czuć się odrobinę lepiej. Chyba odpuszczę wino przy tym lunche.",
"lobby_night": "Ah, spotykam się dziś wieczorem z kimś na kolację, więc jeśli pozwolisz... ... Znów wychodzę na picie? Cóż, nie tak, jakbym miała tu wybór! To spotkanie z bardzo ważnym klientem, żebyś wiedział.",
"smalltalk1": "Czasem, czego potrzebujesz, to zuchwała decyzja.",
"smalltalk2": "Trzymaj przyjaciół blisko. Nigdy nie wiadomo, kiedy i gdzie okażą się poręczni. ... Jestem zbyt materialistyczna? Nie bądź tak tępy. Nie mówię o pieniądzach... wyłącznie.",
"smalltalk3": "Haah... Już jestem zdenerwowana. Przy tym kontrakcie trzeba będzie wziąć pociąg WARP, ale za każdym razem, gdy jadę jedną z tych rzeczy, czuję, że zaraz zwymiotuję. Ugh, to nie dlatego, że jestem pijana!",
"smalltalk4": "Umiem być całkiem sprytna, kiedy chodzi o walkę. No, patrz. Zamiast iść od razu do ataku, stwórz najpierw otwarcie przez odbicie!... Zanim ich zdejmiesz.",
"smalltalk5": "Te potyczki były za każdym rogiem, kiedy mieszkałam na Zaułkach. Dlatego, jeśli to nie jest nic zbyt wyzywanego, wolałabym zostawić to tamtym dwom... Ale sprawy nie zawsze wychodzą tak, jak chcę, prawda?",
"neglect": "Wody... Potrzebuję trochę wody...",
"formation": "Ah... Wyruszamy?",
"battleentry": "Z—zaczekaj, zwolnij sekundę...",
"battle_select": "Co, coś nie tak?",
"battle_endcommand": "Zacznijmy tę imprezę.",
"battle_break": "Cz.",
"battle_enemy_break": "Ah~ Trafiłam cię zbyt mocno?",
"battle_kill": "Uff! Hmph, mógłbyś spróbować uniknąć tego.",
"battle_dead": "Przypuśćmy... Poszłam w zbyt głęboko... bez dobrego wsparcia... To było głupie... z mojej strony.",
"choice_success_p": "Hę? To tyle...?",
"choice_fail_n": "Diabli... Powinnam była najpierw wytrzeźwieć.",
"battle_clear": "Nawet nie starałam się aż tak. Ale niezłe, co?",
"battle_clear_ex": "Kolejna opowieść do podzielenia się z moimi kompańcami od picia. Huhu, znakomite.",
"battle_defeat": "Nie... możliwe...! Haah, czy to była moja wina...?",
"gacksung": "Naprawdę muszę się w to wplątywać...? Ale skoro prosisz grzecznie, to jasne.",
},
"Voice_Gregor_LiuAsso6_11202": {
"get": "No powiedz, Zarządco kolego, lubisz fajerwerki?",
"lobby_morning": "Słońce dziś jasne. Powinno być więcej niż dostatek światła.",
"lobby_noon": "Nic dziwnego, że wszyscy byli w pośpiechu, jest pora lunche.",
"lobby_night": "Matko boska, czemu muszą trzymać wszystkich tak późno? Czyż nie zasługuję choćby na odrobinę przestoju, by popalić?",
"smalltalk1": "Co tam? Jeśli się nudzisz, śmiało posiedzisz ze mną chwilę.",
"smalltalk2": "Popatrz na to, Zarządco kolego. Dzięki temu tutaj, nie muszę nosić przy sobie zapalniczki. Próbowałem dać Ryōshū ogień przed niemało dniami, ale podskoczyła, nazywając to 'nieartystycznym' albo coś.",
"smalltalk3": "O Meursaucie? On jest, ech… czymś jak ceglany mur, ale inni mówią, że tworzymy dobrą drużynę.",
"smalltalk4": "„Czy to protezowane ramię nie jest niewygodne?” Nie, wcale. Nie masz pojęcia, jak bardzo brak czucia pomaga mi w walkach. Dopóki nie zna bólu, moje ramię jest niezwyciężone. To wszystko, o co dbam.",
"smalltalk5": "Nienawidzę przodu frontu. Jeśli mogę, chcę zostać z tyłu i odpoczywać, ciskając co jakiś czas trochę płomieni.",
"neglect": "Gdzieś się podział, Zarządco kolego? No cóż, chyba wezmę przerwę na dymka…",
"formation": "Jasne, spalmy trochę gratów.",
"battleentry": "Nie jestem pewien, czy moje ciało ze mną będzie współpracować… ale rozkazy to rozkazy.",
"battle_select": "Cóż, Zarządco kolego?",
"battle_endcommand": "Zabierzmy się od razu do tego.",
"battle_break": "Ugh!",
"battle_enemy_break": "Całkiem palny, co?",
"battle_kill": "Następny.",
"battle_allydead": "Mówiłem, żebyś uważał…",
"choice_success_p": "Lepszy wybór niż oczekiwałem.",
"choice_fail_n": "Ogień może zostawić straszne konsekwencje, jeśli nie jesteś z nim ostrożny…",
"battle_clear": "No… Ten cios, który posłałem na końcu, był całkiem cool, co?",
"battle_clear_ex": "Człowieku, przeciągnąłem się. To jest tydzień warte wymówek, których mógłbym użyć.",
"battle_defeat": "Zapłon nie działa dziś dobrze…",
"gacksung": "No dawaj, nie potrzebuję tego wszystkiego. Napierasz na mnie, bym pracował ambitniej.",
},
"Voice_Gregor_GCorp_11203": {
"get": "Pracownik Gregor, melduje się do służby! To zaszczyt przyłączyć się do twej misji, Zarządco!",
"lobby_morning": "Dzień dobry, Zarządco! Poranny apel przebiegł bez zastrzeżeń!",
"lobby_noon": "Są godziny lunche, Zarządco! Wykonam pozostałe zadania ze stosowną pilnością!",
"lobby_night": "Nic do zameldowania, Zarządco Dante!",
"smalltalk1": "Zarządco! Wciąż przystosowuję się do życia tu… ale dzięki pomocy wszystkich jestem bez kłopotu. Pani Rodya często ma niestosowne komentarze, ale… Haha, wszystko okej.",
"smalltalk2": "Będę walczyć z moimi wrogami bez wahania. Postanowiłem w dniu, w którym zaszczycono mnie sposobnością uzyskania procedury modyfikacji.",
"smalltalk3": "Oh, to ramię? Jestem z niego dumny. To ogromny podarek, móc wstąpić w gąszcz bitwy… zamiast bezradnie patrzeć z daleka.",
"smalltalk4": "Udoskonalenie… Nie żałuję go. Jedna wada jednak… jest taka, że nie zdołam nigdy wrócić do życia cywilnego.",
"smalltalk5": "Obecnie… Staram się nie rozmyślać wiele o tym, co robię. To staje się zbyt uciążliwe, by nadążać z tym inaczej.",
"neglect": "Zarządco? Widzę, że wziąłeś chwilowy urlop. Będę w pogotowiu.",
"formation": "To zaszczyt, Zarządco!",
"battleentry": "Będę robił, co w mojej mocy!",
"battle_select": "Pierwszy Porucznik Gregor melduje!",
"battle_endcommand": "Przyjąłem!",
"battle_break": "Ngh…",
"battle_enemy_break": "Dostałem czyste trafienie!",
"battle_kill": "Zdjąłem jednego!",
"battle_allydead": "Będę pracował ambitniej, by to nadrobić…",
"choice_success_p": "Wspaniała strategia, Zarządco!",
"choice_fail_n": "Powierzyłeś mi to… a jednak zawiodłem.",
"battle_clear": "To wszystko dzięki tobie, Zarządco. Twe taktyczne kunszty zabłysły.",
"battle_clear_ex": "To zwycięstwo było w całości dzięki tobie, Wykonawczy Zarządco.",
"battle_defeat": "To… jest to, czym jest wojna. Byłem całkowicie niekwalifikowany.",
"gacksung": "Pozdrowienia! Będę nadal wspierać cię według najlepszych moich zdolności, Zarządco!",
},
"Voice_Gregor_23GuCooker_11204": {
"get": "Masz dla mnie jakieś dobre mięso…?",
"lobby_morning": "Sklep nie jest otwarty rano. …To kiedy pakuję składniki.",
"lobby_noon": "Ryōshū jest na zapleczu sklepu. …Nie chcesz wychylać tam swojej głowy. Może to ty będziesz mielony na desce, kumasz?",
"lobby_night": "…Nie kręć się na przodzie o tej porze. Prawie wziąłem cię za potencjalny składnik…",
"smalltalk1": "Świeże trudno znaleźć…",
"smalltalk2": "Naprawdę teraz, nie próbowałeś naszych pasztecików…? Klienci nie mogą się nimi nacieszyć… Haha.",
"smalltalk3": "Powinienem trzymać papierosy z dala od mej buzi, kiedy gotuję…? Nie ma przyprawy, która doda takiego ognia, więc o co ci chodzi…?",
"smalltalk4": "Pasty trzymane w dłoni… Naprawdę za nimi tęsknię. Po prostu nie smakuje tak samo, jeśli nie jest zrobione z produktów naszych zwykłych dostawców…",
"smalltalk5": "Trzeba też znać się, kiedy iść na kompromis… Dziewczyna jest zbyt zawzięta o swojej 'sztuce delikatności', zawsze obwiniając składniki.",
"neglect": "Mmgh… Mechaniczne ramię znów obolało… Co stało się z moim starym ramieniem, pytasz? No, co myślisz? Dokądże mogła pójść świeża i soczysta kończyna w tych stronach?",
"formation": "Wyruszamy szukać nowego dostawcy, co?",
"battleentry": "Mam nadzieję na świeże znaleziska.",
"battle_select": "Yech, zaskoczyłeś mnie! Prawie wymachnąłem w twoją stronę.",
"battle_endcommand": "Czas szatkować i kroić!",
"battle_break": "Uh…",
"battle_enemy_break": "Cięcie idzie tu~ Sieknięcie idzie tam~",
"battle_kill": "Uff! Cały poszatkowany~",
"battle_dead": "Ah… Psia rzecz…",
"choice_success_p": "Ten, tak?",
"choice_fail_n": "Mmh… Czy ta część była zepsuta?",
"battle_clear": "Niezły łup jak na łup.",
"battle_clear_ex": "Uff… Czyżby odrobinę za dużo? To zajmie chwilę, by przeciągnąć to z powrotem…",
"battle_defeat": "Ugh… Obstawiam, że to było i tak złe mięso.",
"gacksung": "Ja…? Ha, zdaje się, że wiesz jednak, kto tu jest prawdziwym szefem kuchni, co…?",
},
"Voice_Gregor_Kcorp_11205": {
"get": "Tak, hej tam, miło cię poznać... Masz śrubę w zapasie?",
"lobby_morning": "Zobaczmy~ Dwie roboty na ten poranek, trzy po południu... Yup, zdaje się, że mogę sobie pozwolić na jedną przerwę na kawę.",
"lobby_noon": "Widziałeś moją szefową tutej? Przegrała przed chwilą zakład ze stawką placek curry z pieprzem chili i sałatą, i jeszcze nie wróciła.",
"lobby_night": "Nocny krajobraz Gniazda zawsze fascynuje. Szkoda, że żadne z tamtych świateł nie są moje.",
"smalltalk1": "Hej, to tykanie twego zegara robi mnie nerwowym, możesz pozwolić mi popalić choćby w spokoju...",
"smalltalk2": "Płatności na czas to wszystko, o co proszę. Jeśli jesteś ściski z gotówką, nie będę miał nic przeciwko niektórym użytecznym złomom.",
"smalltalk3": "Czekaj minute, co jest nie tak z... Hę? Oh... Jestem okej. Ta rzecz po prostu czasem kapituluje... Hm? Czemu stoisz aż tak daleko?",
"smalltalk4": "No, tak, wymieniam to ramię, kiedy trzeba. Kiedyś miałem jedno do rozpalania ognia, ale byłem niedbały i spaliłem nim swoją brodę.",
"smalltalk5": "No powiedz, ty i ja rozumiemy się całkiem dobrze, nie uważasz? Jeśli masz dla mnie interes, gdy to zlecenie się skończy, powiedz mojej szefowej, a tam będę.",
"neglect": "Nie zostawiaj mnie samego, kolego. Mogę się dość łatwo poczuć samotny.",
"formation": "Nie obchodzi mnie gdzie. Po prostu prowadź.",
"battleentry": "No tak. Czy wymieniłem baterie do mojego ramienia?",
"battle_select": "Co, coś wymaga konserwacji?",
"battle_endcommand": "Czas przygazować?",
"battle_break": "Au... Łatwo, kumplu.",
"battle_enemy_break": "Wykonalne.",
"battle_kill": "Ostrzenie piły wczoraj się opłaciło.",
"battle_dead": "Powinienem był... dać memu ramieniu... ulepszenie samozniszczenia...",
"choice_success_p": "No, nie należę do tych, co nadymają się z takich rzeczy. Hmmm... Hmhmm~",
"choice_fail_n": "Ojej, czemu moje ramię jest dziś aż tak sztywne... Ahem... Kehm, hmm...",
"battle_clear": "Lepiej wykonać moją część.",
"battle_clear_ex": "Co takiego? Zapłacisz mi premię? Nie zamierzam jej odmówić.",
"battle_defeat": "Ah, psia rzecz... Moje ramię uparcie odmawia współpracy z tym smarem... Było odrobinę skrzypiące.",
"gacksung": "Oh, eee... Nie planowałem zostawać tu długo... Weźmiesz za to odpowiedzialność?",
},
"Voice_Gregor_Zwei_11206": {
"get": "Ah! Hej, nasz klient kolego, kumplu... Czy byłaby sposobność, bym pożyczył ogień?",
"lobby_morning": "Whew, jesteś wczesnym ptakiem. Nie oddalaj się aż tak, co? Ułatw trochę swojemu ochroniarzowi towarzystwo.",
"lobby_noon": "Wybacz, kliente gościu? Czy możemy choćby dostać coś do jedzenia? Nie zdołam walczyć na pustym żołądku...",
"lobby_night": "Robi się ciemno nocą, więc pilnujmy naszych kroków... Jeśli cokolwiek się stanie, po prostu trzymaj się mego boku. Jasne?",
"smalltalk1": "Nie wyglądam na bardzo czujnego? No dawaj, powinieneś wiedzieć, że najlepsi ochroniarze to najmniej oczywiste z nich.",
"smalltalk2": "Oh, rękawica? Heh, nie chcę pokazywać jeszcze wszystkich moich kart, nie uważasz?",
"smalltalk3": "Weźmy przerwę na dymka tu, zanim ruszymy dalej. Diabli, czyż nie mam szczęścia mieć klienta, który pali? Daje mi czas na papierosa.",
"smalltalk4": "Heh~ Tak, tak. Trzymaj się blisko!",
"smalltalk5": "Co ja mówiłem? Myślałeś, że wyślą jakiegoś świeżaka, by cię chronić? Nie jestem w Sekcji 4 dla niczego, tak?",
"neglect": "Hmm hmm, pora na przerwę na dymka... Oh, no tak. Skończyła mi się zapalniczkowa benzyna...",
"formation": "Uh huh. Już idę.",
"battleentry": "Puff... Zwolnij trochę, co?",
"battle_select": "Tak, co tam?",
"battle_endcommand": "Za moje plecy!",
"battle_break": "Ugh...",
"battle_enemy_break": "Oof, czy aż tak zabolało?",
"battle_kill": "Zagrożenie zneutralizowane!",
"battle_dead": "Haah... Wybacz za to... Kliencie gościu...",
"choice_success_p": "Jak ci się to podoba?",
"choice_fail_n": "Psiakrew... Cóż, sprawy nie zawsze wychodzą, zdaje się.",
"battle_clear": "Kontrakt spełniony. Widzisz? To nie było niczym, czym warto się martwić.",
"battle_clear_ex": "Najlepsza obrona to zawsze atak... Ha, słyszałeś kiedyś o ofensywnym użyciu tarczy?",
"battle_defeat": "Cz... Misja nieudana, diabli... Zdaje się, że będę zmuszony rzucić palenie na jakiś czas.",
"gacksung": "Moja pora zabłysnąć, co? Pozwól być twoją tarczą!",
},
"Voice_Gregor_Hook_11207": {
"get": "Hooh... Tak, to ja. Pierwsza Oficer Piratów Podwójnego Haka. Co, chcesz autograf?",
"lobby_morning": "Hej~ Dzień dobry. Oh, gadanie będzie musiało poczekać. No, chłopaki! Chcę raport! Jak idzą nasze 'boczne fuchy'~?",
"lobby_noon": "Lunch? Na statku? Lunch nie jest rzeczą w życiu żeglarza, przyjacielu. Po prostu jedz, kiedy zaczynasz czuć głód. Jeśli jednak ukradniesz z naszej spiżarni... To już jest proszenie się o przywiązanie do masztu.",
"lobby_night": "Robi się późno... I czuję przywołanie alkoholu z zewnątrz. Hook, ty nędzniku. Gdzie ty, do diabła, jesteś? Chętnie wyszedłbym na chwilę, ale mam zobowiązania.",
"smalltalk1": "Perfuma Syreny nie jest tak zyskownym przedsięwzięciem. Trzeba rozgałęziać się jak kraken. Wywiady, olej Wieloryba, albo nawet ludzie!",
"smalltalk2": "Co, wtykamy zbyt wiele gniazd szerszeni? Cóż, to po prostu życie pirata. ... Poza tym, mamy kogoś, kto na nas uważa.",
"smalltalk3": "Hej, zaczekaj. Zaczekaj. Zakładnicy? Odrobinę chropawie nazywać ich tak, co? Po prostu mamy... bardzo ważnych gości w interesach. I po prostu popisujemy się trochę tym twardzielskim aktem.",
"smalltalk4": "Uh huh. Taa taa. To jest groźba. Chodź z nami, albo dam twej czaszce nową dziurę do oddychania. Nie, nie zamierzam strzelać. Pociski są drogie, wiesz. Zamiast tego... pozwól, że przedstawię ci mój hak właśnie tutaj.",
"smalltalk5": "Teraz po prostu idź naprzód i odpocznij w tamtym kontenerze transportowym, okej? Czekaj~ Cz cz! Czemu dygoczesz? Będziesz miał mnóstwo czasu na to, kiedy przytulnie umieścimy cię w tamtej chłodni. Nie marnuj teraz sił~",
"neglect": "Wzdycham~ Robienie takiej nudnej biurkowej roboty na portowcu... Sprawia, że tęsknię za dniami, gdy Hook i ja żeglowaliśmy wielkie Jeziora, grabiąc skarby, statki...",
"formation": "Potrzebujesz Pierwszej Oficer?",
"battleentry": "Dobrze, zrobię to sam.",
"battle_select": "Jestem zajęta. Idź zanudzać jednego z moich podwładnych.",
"battle_endcommand": "Wywierć ci nową dziurę do oddychania.",
"battle_break": "Co...",
"battle_enemy_break": "Fruniesz jak podarta żagiel, co?",
"battle_kill": "Heh, to było nic.",
"battle_dead": "N-nie mogę umrzeć tak... Ś-Środek będzie...",
"choice_success_p": "Heh, łatwiejsze niż podważanie skrzyni skarbów.",
"choice_fail_n": "Co ja mówiłem? Nie jestem dobry w tego rodzaju rzeczach.",
"battle_clear": "Kolejny dzień, kolejne zyskowne interesy. Weźmy kilku z nich jako naszych gości.",
"battle_clear_ex": "No, zmieciśmy z nimi podłogę. To nie zostawia wiele dla naszych... 'interesów'. Hm, sprawdźmy ich portfele i zobaczmy, co mają.",
"battle_defeat": "Haah... Mam wasze twarze i imiona... Kiedy Siostra tu przybędzie, jesteście skończeni. Wszyscy.",
"gacksung": "Chcesz współpracować? Hmm~ No, jasne. Myślę, że się nadajesz. No więc... działajmy.",
},
}

NAMES = {
"Voice_Outis_SwordGroup_11102": ("Outis — Ród Ostrza, Salsu", "Blade Lineage Salsu Outis"),
"Voice_Outis_GCorpBoss_11103": ("Outis — Korp. G, Główny Kierownik", "G Corp. Head Manager Outis"),
"Voice_Outist_SevenAsso6_11104": ("Outis — Południowe Stowarzyszenie Seven, Dyrektorka Sekcji 6", "Seven Assoc. South Section 6 Director Outis"),
"Voice_Outis_Molar_11105": ("Outis — Biuro Trzonowca, Fixer", "Molar Office Fixer Outis"),
"Voice_Gregor_LiuAsso6_11202": ("Gregor — Południowe Stowarzyszenie Liu, Sekcja 6", "Liu Assoc. South Section 6 Gregor"),
"Voice_Gregor_GCorp_11203": ("Gregor — Korp. G, Pierwszy Porucznik", "G Corp. Manager Corporal Gregor"),
"Voice_Gregor_23GuCooker_11204": ("Gregor — R.B.O.P., Sous-chef", "R.B. Sous-chef Gregor"),
"Voice_Gregor_Kcorp_11205": ("Gregor — Warsztat Różanego Klucza, Fikser", "Rosespanner Workshop Fixer Gregor"),
"Voice_Gregor_Zwei_11206": ("Gregor — Południowe Stowarzyszenie Zwei, Sekcja 4", "Zwei Assoc. South Section 4 Gregor"),
"Voice_Gregor_Hook_11207": ("Gregor — Piraci Podwójnego Haka, Pierwsza Oficer", "Twinhook Pirates First Mate Gregor"),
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
    "# Odzywki Person (IDs) — partia 7: Outis i Gregor (do Canto V) — FINAŁ",
    "",
    "Tożsamości wydane do 2023-11-16 (premiera Canto V). Ostatnia część rosteru Outis i Gregora — z tą partią komplet 76 IDs do Canto V.",
    "",
    "## Outis",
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
print(f"pv_batch7 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
