# -*- coding: utf-8 -*-
# pv_batch2: odzywki PersonVoice — partia 2 (do Canto V): Yi Sang [Seven6, Blade Lineage, Spicebush, Molar, W Corp L3] + Faust [W Corp L2, Lobotomy Remnant, One Who Grips, Zwei S4, Seven S4, Lobotomy E.G.O::Regret].
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUT_JSON = ROOT / "pv_batch2.json"
OUT_MD = ROOT / "pv_batch2.md"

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
"Voice_Yisang_Seven6_10102": {
"get": "Nie musisz przed mną ukrywać żadnych sekretów.",
"lobby_morning": "Rozmyślaj nad swoim wczoraj. Okaże się pomocne, by wyzwolić teraźniejszość z trwogi.",
"lobby_noon": "Nieskończone widmo promieni składa się na światło słoneczne. Podobnie ten świat skrywa niezliczone sekrety.",
"lobby_night": "W ciemności szepczą się potajemne słowa. Wypada zawsze mieć ucho przy ziemi.",
"smalltalk1": "Chciałbym kiedyś przestudiować twoją głowę, gdyby tylko nadarzyła się taka sposobność.",
"smalltalk2": "Nie ma człowieka bez słabości. Właśnie dlatego żadna ekstrawagancja ani zastraszanie nie zdołają mnie zagrozić.",
"smalltalk3": "Odrobina uwagi potrafi przynieść mnóstwo informacji. Na przykład dowiesz się, że teraz nie jest dobry moment na rozmowę z Heathcliffem.",
"smalltalk4": "Jeśli kiedykolwiek zatęsknisz za poznaniem własnej przeszłości, wystarczy mi to zgłosić. …Widzę, że wolisz nie… Dante, jesteś rzeczywiście osobliwym i ciekawym okazem.",
"smalltalk5": "Jak dotąd wciąż nie zabrakło mi tu ciekawostek do odkrycia. Radość odkrywania koi mój głód — i ty tak.",
"neglect": "Hmm… Milczenie także potrafi wiele powiedzieć, w pewien sposób.",
"formation": "Pora wzbogacić moją wiedzę.",
"battleentry": "Co mam tym razem przestudiować?",
"battle_select": "Co powiesz na zbadanie tamtego?",
"battle_endcommand": "Ukończyłem swoje studia.",
"battle_break": "Och…",
"battle_enemy_break": "Tamten stał się podatny.",
"battle_kill": "Popadł w milczenie.",
"battle_allydead": "Nie najbardziej sytuacja pochlebcza.",
"choice_success_p": "Zgodnie z przewidywaniem.",
"choice_fail_n": "To było nieoczekiwane…",
"battle_clear": "Z powodzeniem przeanalizowałem zachowanie wroga.",
"battle_clear_ex": "To była skuteczna eksploatacja ich słabości.",
"battle_defeat": "Powinniśmy zbadać inne tryby…",
"gacksung": "Było tak, jak przewidywałem.",
},
"Voice_Yisang_SwordGroup_10103": {
"get": "Znam sposoby, by przeciąć serce z elegancją i ekscentrycznością.",
"lobby_morning": "Znów czas na ucztę szermierki.",
"lobby_noon": "Strzeż się tych, którzy mają w zapasie mnóstwo śmiechu i uśmiechów. Ostry brzeg czai się pod tą zwodniczą miną.",
"lobby_night": "Nie przepadam za blaskiem księżyca. Czyni on jedynie to, co powinno pozostać nieoświetlone, widocznym.",
"smalltalk1": "Te blizny? Już się zagoiły. Powinieneś raczej pytać, co stało się z tymi, którzy mi je zafundowali.",
"smalltalk2": "Najostrzejsze ostrze nie znaczy nic, jeśli leży nieużywane.",
"smalltalk3": "Ciekawi cię moja przeszłość? Takie rzeczy… zostały odcięte już dawno temu.",
"smalltalk4": "Powiedzę ci w sekrecie: potrafię poskromić wroga z zamkniętymi oczami i uszami. …Żartowałem. Dante, jesteś istną łatwowierną duszą.",
"smalltalk5": "Jak dotąd zegar był dla mnie jedynie bezużyteczną rzeczą. Twój jednak ma w sobie tak osobliwy urok, Dante.",
"neglect": "Jesteś dość chłodny — odwracasz się w momencie, gdy rozmowa zamiera.",
"formation": "Czas wzniecić potop krwi.",
"battleentry": "Czy potrzebujesz tego ostrza?",
"battle_select": "Miecz wciąż jest ostry.",
"battle_endcommand": "Wyciosam w tobie ten grzech.",
"battle_break": "Hmh…",
"battle_enemy_break": "To rozlew krwi.",
"battle_kill": "Konsekwencja blizn.",
"battle_allydead": "To blizny nie zostawi.",
"choice_success_p": "Blizny znaczą doświadczenie.",
"choice_fail_n": "Zdaje się, że wykopalem grób.",
"battle_clear": "Uspokojeni jestem, widząc, że umieją się podporządkować.",
"battle_clear_ex": "Poszatkowałem ich na kawałki. Mój umysł jest teraz jaśniejszy niż kiedykolwiek.",
"battle_defeat": "Mój miecz trochę już nacinał. Nic nie stoi na przeszkodzie, bym przyjął ten rezultat.",
"gacksung": "Pozostanę przy twoim boku, aż mój miecz się złamie.",
},
"Voice_Yisang_LEGO_10104": {
"get": "Witaj. Cóż mówi twoje serce… o tym, co widzisz w moim?",
"lobby_morning": "Trzymaj drzwi uchylone. Promień słońca… jest dziś po raz pierwszy ciepły.",
"lobby_noon": "Zastanawiam się, czy jadłeś już obiad. Zobaczmy… Co powiecie na ziemniaki? Dość pasują na lunche. …Nie martw się, nie wykiełkowały.",
"lobby_night": "Nie przywykłem jeszcze do nocy… To zasługa ciemności, która nie pozwala mi widzieć dalej niż na wyciągnięcie nosa. Myśl o nowych kolegach, którzy pomarli… ta samotność wzbudza we mnie lęk, że wnet zostanę pochłonięty przez kolejną.",
"smalltalk1": "Chcesz usłyszeć, co myślę o tamtym mężczyźnie z K Corp. On już nie jest towarzyszem ani kimś godnym wzmianki; jest niczym więcej niż robakiem z nędznymi pomysłami, hańbiącym technologię… nie, nie warto brudzić sobie języka.",
"smalltalk2": "…Czy zdarza ci się, gdy widzisz coś niezwykłego, że pragniesz podzielić zdumieniem z innymi? Że chciałoby się, by ktokolwiek doświadczył tej samej chwili, kiedy ujrzałeś to po raz pierwszy?",
"smalltalk3": "Widziałem, jak biją się kury. Mniejsza zawsze dostawała dziobaniem w głowę. Dotąd byliśmy do siebie podobni… ale czy to się utrzyma? Wnet się wyjaśni.",
"smalltalk4": "Czyni ostry zapach, prawda? Uderza w zmysły tak intensywnie, że można runąć na ziemię… Głęboki to i pachnący zapach.",
"smalltalk5": "Czymże zasłużyłeś na tak wpatrywanie się w moją twarz? Widzę… Czyżbyś na moment zamilkł z zachwytu?",
"neglect": "No dobrze. Wróć do swoich zajęć, skoro tak chcesz. W końcu nic nie znaczy dla nas więcej niż nasze cele.",
"formation": "Nie poganiaj mnie. Pójdę, gdy trzeba będzie.",
"battleentry": "…Za niewinne czasy.",
"battle_select": "Przywołałeś mnie?",
"battle_endcommand": "Rozkwitnijmy to.",
"battle_break": "Ahh… Droga.",
"battle_enemy_break": "Iż i oni rozkwitnęli.",
"battle_kill": "Już nikogo nie będą trapić.",
"battle_dead": "Gdy… nadejdzie ten moment… i ja przyjdzie mi zwiędnąć…",
"choice_success_p": "Dziękuję za ukazanie mi takiej chwili.",
"choice_fail_n": "…Przykryjmy tę chwilę ziemią, co?",
"battle_clear": "Pąk się uniósł. Trud wydał owoc.",
"battle_clear_ex": "Iż rozkwitło… Chciałbym utrwalić tę chwilę gdziekolwiek.",
"battle_defeat": "Dotąd sprzyjało nam po prostu szczęście… To jedynie ziemia, którą uprawialiśmy, była urodzajna…",
"gacksung": "Teraz… Patrz. Te kwiaty są w pełnym rozkwicie. Gdy wszystkie zostaną zabarwione na czerwono… wtedy rozkwitnie także 'ja'.",
},
"Voice_Yisang_Molar_10105": {
"get": "Niestety, zdaje się, że musimy włączyć się w tę sprawę.",
"lobby_morning": "A zatem jest ranek jak każdy inny, jego rytm niezmienny od zawsze. Jeśli masz sprawę dotyczącą kontraktu, proszę, poczuj się u nas swobodnie w naszym biurze.",
"lobby_noon": "Hmm… Połowa dnia jeszcze pozostała. Jak ci idzie?",
"lobby_night": "Choć mogę wydawać się godny politowania, pracując tak późno w noc… nie jest to całkiem niepożądane, bo znaczy, że jest praca do zrobienia. Wiele biur w tym mieście potrafi czekać dniami, nie ujrzawszy ani jednego porządnego kontraktu.",
"smalltalk1": "By przyjąć zlecenie, musimy najpierw spisać i podpisać urzędowy kontrakt. Cóż… nie ma potrzeby, by się krępować. To jedynie prosty układ między dwiema stronami.",
"smalltalk2": "Siostra jest… zajęta w tej chwili jakąś sprawą na zewnątrz. Jeśli masz jej coś przekazać, możesz powiedzieć to mnie. …Prosić o jej dane kontaktowe… może być nierozsądne. Mogę z całą pewnością rzec, że nie jest ona w stanie odpowiednim do prowadzenia dialogu.",
"smalltalk3": "Pytasz o tę broń? Rzeczywiście, to rękodzieło jakiegoś warsztatu. Modyfikacje…? Hmm, po co miałaby być potrzebna modyfikacja? Ja również nie widzę siebie grzebiącym w jej konstrukcji.",
"smalltalk4": "Kontrakty od Stowarzyszeń i kontrakty od Skrzydeł niosą zupełnie różne poziomy znaczenia. Zostać skontraktowanym przez Skrzydło to mieć nasze kompetencje uznane. Tym samym kontrakt od R Corp. jest także… rzeczą nadzwyczaj doniosłą.",
"smalltalk5": "Choć żywię pewne wątpliwości… rozumiem też, że może to być nadzwyczajna sposobność. Żywię nadzieję, że zdołamy zrealizować ten kontrakt, o ile okażę się wystarczającym wsparciem dla Siostry.",
"neglect": "Wykorzystam ten przestój, by skatalogować nasze dokumenty. Wypada nie gnuśnieć… w takich czasach.",
"formation": "Wyjazd, mówisz? Pozwól, że towarzyszyć ci będę.",
"battleentry": "Niech to będzie dla nas wszystkich pozytywne doświadczenie.",
"battle_select": "Sytuacja jest dotąd dość… idealna.",
"battle_endcommand": "Zachowaj spokój.",
"battle_break": "Ach…",
"battle_enemy_break": "To sposobność.",
"battle_kill": "Nie było się czym martwić.",
"battle_dead": "…Tyleż i oczekiwałem po sobie.",
"choice_success_p": "Zdaje się, że moja gra przyniosła owoc.",
"choice_fail_n": "…Źle oszacowałem ryzyka tej gry.",
"battle_clear": "…Kontrakt zrealizowany. Zbierzmy się, nim dalsze kłopoty nas znajdą.",
"battle_clear_ex": "Zakładając, że pozostaniemy stali, kontrakt takiego kalibru nie powinien stanowić dla nas trudności.",
"battle_defeat": "Nafabrykowałem zbyt wiele błędów… Przepraszam. Nie pomogłem ci w niczym.",
"gacksung": "Hm. To niemałe zobowiązanie. Postaram się jak najlepiej sprostać twoim oczekiwaniom.",
},
"Voice_Yisang_Wcorp_10106": {
"get": "Wolę, by nie przeszkadzano mi podczas porannego dojazdu… Czego chcesz?",
"lobby_morning": "Niewielka to fortuna, że zdołałem o tej porze dnia zapewnić sobie miejsce w drodze do pracy. Może… dziś… wolno mi będzie na chwilę… drzemnąć…",
"lobby_noon": "Ten dzień jest już w połowie… A jednak po dwóch dalszych połówkach dnia wrócę na to samo miejsce, by czynić to samo, niezmienne dzieło. Nie widzę drogi wyzwolenia z tego cyklicznego jarzma.",
"lobby_night": "Gdy miesiąc kończy się księżycową, ciemną nocą, wszystko ginie w mroku i nic przed mną nie jaśnieje. Takie godziny lubię. Myśli znikają w otchłani… gdy świadomość zagarnia sen.",
"smalltalk1": "Nie myślę o niczym szczególnym. Może trafniej rzec: staram się o niczym nie myśleć. Możliwe, że przywłaszczy sobie nieco spokojniejszą noc… gdybym odpłynął w tym stanie.",
"smalltalk2": "Jest ironicznym humorem brać pociąg, by wysprzątać inny pociąg tak… osobliwej natury, nieprawdaż?",
"smalltalk3": "Powierzono mi ostatnio zadanie szkolenia naszych nowych wspólników. Jest to całkiem przyjemne. O wiele bardziej niż sprzątanie pociągów. Może mam talent do nauczania. Albo przynajmniej zainteresowanie.",
"smalltalk4": "Przy pracy tej natury nie myślę o niczym szczególnym. Może trafniej rzec— Ach, te słowa padły już niegdyś. Proszę zrozumieć. Pragnę po prostu zebrać się, zanim zostanę złamany.",
"smalltalk5": "Moja wspólniczka, której powierzono to samo zadanie kształcenia nowych rekrutów, ma do takiej pracy wstręt. Wolałbym, by przejęła moją część… tamtej pracy. Lecz mało wiary pokładam w tym, że spółka na taką zmianę pozwoli.",
"neglect": "Haah… Kiedy ten cykl zostanie przerwany?",
"formation": "W drodze do pracy.",
"battleentry": "Rozpoczynam sprzątanie.",
"battle_select": "Czy jest coś jeszcze?",
"battle_break": "Ah…",
"battle_enemy_break": "Teraz…",
"battle_kill": "Możesz odpocząć.",
"battle_dead": "Czyż uwolniłem się w końcu… z jarzma?",
"choice_success_p": "Zostało to załatwione.",
"choice_fail_n": "…Nie dało się tego załatwić.",
"battle_clear": "To sprzątanie jest ukończone. Pozwól sobie drzemnąć do następnego zlecenia.",
"battle_clear_ex": "Zdaje się, że rozwiązałem także część odpowiedzialności moich wspólników. Czy za te wyniki przysługuje nagroda? Doceniłbym choćby przeniesienie do innej linii pracy.",
"battle_defeat": "…Proszę, rozejrzyj się uważnie. Nie wierzę już, że nadaję się do tej linii pracy. Zweryfikuj swoją ocenę mojej przydatności, jeśli zechcesz…",
"gacksung": "Sugestyjne, że jestem dość zdolny? …Bardzo dobrze. …Doceniłbym, gdybyś odnotował także moje zdolności nauczycielskie.",
},
"Voice_Faust_WCorp6_10202": {
"get": "Twoje problemy… zostaną załatwione in actum.",
"lobby_morning": "Faust z szczególną niechęcią podróżuje koleją. W podróży nie zawsze to ciało przemieszcza się z miejsca na miejsce.",
"lobby_noon": "Ważne jest, by przejrzeć na wylot istotę rzeczy. Na przykład twój zegar nie jest tak naprawdę zegarem, a pociągi WARP nie wypaczają się wcale.",
"lobby_night": "Nie pozwól, by plotki umknęły twej uwadze, Dante. Każdy kłamstwo wykiełkowuje z okruchu prawdy.",
"smalltalk1": "Mówiąc ci prawdę, Faust nie lubiła sprzątania. Przeciwnie, właściwie.",
"smalltalk2": "Czy cel naprawdę uświęca środki? Czy nieznośny ból, który znosisz, naprawdę jest wart przywracania ich?",
"smalltalk3": "Nie wyglądasz na tak zaciekawionego swoją sytuacją jak Faust. Czyżbyś raczej postanowił ją przyjąć?",
"smalltalk4": "Pewnego dnia Faust planuje zebrać wszystkie sekrety Miasta i wypisać je wszystkie na płótnie. Będzie czym podziwiać.",
"smalltalk5": "Faust lubi przenosić się z miejsca na miejsce. Nie ma pod tym względem zajęcia lepszego od tego.",
"neglect": "…Podobno znikają niekiedy bez zapowiedzi. Koniec zapisu.",
"formation": "Zrozumiano, ruszamy.",
"battleentry": "Faust, rozpoczyna bitwę.",
"battle_select": "Zdąża się dość natłok spraw.",
"battle_endcommand": "Będzie to dzieło szybkości.",
"battle_break": "Cz!",
"battle_enemy_break": "Zauważona słabość.",
"battle_kill": "Zadanie wykonane.",
"battle_allydead": "Dlatego to właśnie Faust nie znosi pociągów.",
"choice_success_p": "Faust, misja zrealizowana.",
"choice_fail_n": "Może działaliśmy zbyt pośpiesznie?",
"battle_clear": "Spróbujmy następnym razem zająć się tym prędzej.",
"battle_clear_ex": "Faust melduje się z kolejnym nieskazitelnie zrealizowanym sukcesem.",
"battle_defeat": "Niektóre osobniki wykonały dość zbyteczne ruchy.",
"gacksung": "Zaczynam dobrze rozpoznawać to miejsce.",
},
"Voice_Faust_Yuri_10203": {
"get": "To Faust, błogo mi cię poznać.",
"lobby_morning": "Nabrałam nawyku starannego obserwowania otoczenia. Mam też odnotowane twoje obecne przeznaczenie.",
"lobby_noon": "Korzystne jest wyznaczyć pory dnia, kiedy wszyscy możemy odetchnąć. Zarządzanie zdrowiem psychicznym potrafi zaskakująco opierać się wysiłkom.",
"lobby_night": "Przywykłam do ciemności. Raz spędziłam samotnie w ciasnym pokoju bez prądu 59 dni.",
"smalltalk1": "Moje dawne miejsce pracy leżało pod ziemią. Zimne sztuczne światło było wszystkim, co mieliśmy.",
"smalltalk2": "Choć staram się pojąć większość praw i mieszkańców tego świata… Niektóre rzeczy po prostu nie są przeznaczone do zrozumienia.",
"smalltalk3": "…Moje dawne zajęcie też miało zarządcę. Choć nigdy nie przyszła mi sposobność rozmowy z nim bezpośrednio, jak teraz. To nowe dla mnie… ale nie złe.",
"smalltalk4": "Często musiałam sprzątać ciała wspólników, z którymi dzień wcześniej jadłam obiad. Tu… takich rzeczy nie doświadczam, przynajmniej. Tak, powiedziałabym, że nie jest tu źle.",
"smalltalk5": "Nieznośny ból, niezgłębione potwory, umierający koledzy… Tego się nie boję. Raczej…",
"neglect": "Nagłe zniknięcie. Często widziane.",
"formation": "Jestem gotowa.",
"battleentry": "Oby poszło dobrze.",
"battle_select": "Co zrobiono źle?",
"battle_endcommand": "Obecnie nie ma żadnego strachu.",
"battle_break": "Ah!",
"battle_enemy_break": "Ty jesteś następny.",
"battle_kill": "To nie było straszne.",
"battle_allydead": "Dobrze, że chociaż było cię.",
"choice_success_p": "Przygotowanie ułatwia sprawy.",
"choice_fail_n": "Jestem aż nazbyt do tego przywykła.",
"battle_clear": "To daleko od najcięższej bitwy, jaką staczałam.",
"battle_clear_ex": "Faust zawsze była kompetentna.",
"battle_defeat": "Szczęściem jest to, że mamy jeszcze jedną szansę.",
"gacksung": "Przypuszczam, że wkładę wysiłek jeszcze raz.",
},
"Voice_Faust_Ncorp_10204": {
"get": "Czy przyłączysz się do mnie… w wielkim dziele oczyszczenia odrażającego brudu?",
"lobby_morning": "Przybywasz dokładnie na kazania! Huhu, należysz się ci pochwała.",
"lobby_noon": "Och… To już czas lunche na zewnątrz? Chihi… Wybacz, obchodzić mnie to mało obchodzi.",
"lobby_night": "Nastała pora oczyszczenia… godzina, w której zbierzemy brud z gleby czystości.",
"smalltalk1": "Musisz przyjąć ból! Musisz go przenieść ponad siebie… Dopiero wtedy możesz się odrodzić.",
"smalltalk2": "Chodź, podążaj za Faust… Moje dłonie ci ściską… Chihi.",
"smalltalk3": "Czyni człowieka ciało, krew… i kość. Cała reszta to brud. …Twojej masce wyświadczę litość. To w istocie kawałek odzieży.",
"smalltalk4": "Czy… nie myjesz rąk, gdy się pobrudzą? Chihi… Widzisz, oczyścić brud to rzecz naturalna.",
"smalltalk5": "Spółka… nie zawsze ma właściwą odpowiedź. Niekiedy… trzeba wykuć własną ścieżkę, wiesz?",
"neglect": "Trzymasz Faust tu bez niczego do powiedzenia…? Hah, wyświadczę ci wybaczenie tylko tym razem.",
"formation": "Z młotem w dłoni.",
"battleentry": "Niech to będzie godne udziału Faust.",
"battle_select": "Zachowaj spowiedź na później.",
"battle_endcommand": "Oczyścić!",
"battle_break": "…O Boże.",
"battle_enemy_break": "Z brudu…",
"battle_kill": "…w brud!",
"battle_dead": "Jeszcze… niecała…",
"choice_success_p": "Naturalnie!",
"choice_fail_n": "Jakże mogło…?",
"battle_clear": "Czy oczyszczenie się skończyło…? Heheh.",
"battle_clear_ex": "Ku światu najczystszemu!",
"battle_defeat": "Porażka…? To niewiarygodne. Gdzie są moje młoty?",
"gacksung": "Wyżej… Jeszcze wyżej! Pozwól mi iść naprzód… ku czystszemu ciału… Huhu!",
},
"Voice_Faust_Zwei_10205": {
"get": "Zlecenie przyjęte. To Faust. Wyruszam do lokalizacji chronionego celu.",
"lobby_morning": "Bezpieczny poranek. Jak zawsze zobowiązujemy się zapewnić bezpieczeństwo okolicznych terenów. Miłego dnia.",
"lobby_noon": "Melduję: podczas południowego patrolu nie wykryto żadnych nieprawidłowości. Ah… Nie ma potrzeby martwić się, czy spożyłyśmy posiłek. Podczas gdy Faust je, jej partnerka obsługuje patrol. O, i nie ma potrzeby martwić się o wspominaną partnerkę; Faust pracuje z wybitną jednostką z Sekcji 4. Faust pozostaje jednak nadrzędna.",
"lobby_night": "W porze nocnej… Proszę pozostawać w bliskiej odległości od Faust. Zawężone pole widzenia może opóźnić manewry ochronne.",
"smalltalk1": "Ochrona terytorium wymaga znaczących sił ludzkich, jak i indywidualnych zdolności, skoro personel musi być rozstawiony na całym obszarze kontraktu. Choć usługa jest kosztowna… dodatkowe bezpieczeństwo warte jest ceny.",
"smalltalk2": "Przy kontraktach ochrony terytorium staramy się nosić cywilne ubrania. Lepiej skryć się na jawnym krajobrazie, by rozpoznać tych, którzy chcą skrzywdzić naszych klientów.",
"smalltalk3": "Nie wszyscy agenci Zwei przyjmują kontrakty ochrony terytorium. Oczywiście, ochrona terytorium nie jest też wyłącznym przeznaczeniem Sekcji 4.",
"smalltalk4": "Normalnie kontrakty te podpisuje się, gdy klient zleca ochronę kilku celów. Dlatego… często kończy nam się na bronieniu klientów przed wieloma zagrożeniami. I Faust także.",
"smalltalk5": "Czy moja praca jest wyczerpująca, pytasz? Takie szczegóły nie wchodzą w zakres moich rozważań. Faust rozważa wyłącznie bezpieczeństwo chronionych przez siebie celów.",
"neglect": "Jeśli nic więcej, chciałabym wyruszyć na następny zaplanowany patrol.",
"formation": "W pogotowiu.",
"battleentry": "Otrzymano zlecenie ochrony.",
"battle_select": "Czy inne terytoria wymagają mej uwagi?",
"battle_endcommand": "Przechodzę do ochrony.",
"battle_break": "Ngh...",
"battle_enemy_break": "Zostałeś unieruchomiony.",
"battle_kill": "Wrogowie wyeliminowani.",
"battle_dead": "Nie martw… się. Moi koledzy… będą… chronić…",
"choice_success_p": "Problem elementarny.",
"choice_fail_n": "To nie leżało w kompetencjach Faust.",
"battle_clear": "Zlecenie ochrony zrealizowane. Powrót do patrolu.",
"battle_clear_ex": "Zajęliśmy się wszystkimi potencjalnymi kłopotami w tym terytorium. Zakończmy dzisiejszy patrol tutaj.",
"battle_defeat": "Wszystko… w porządku. W Zwei są inne tarcze. Proszę przemyśleć decyzję o rozwiązaniu naszego kontraktu…",
"gacksung": "Tak, istotnie. To naturalne, że większe zobowiązania powierza się lepszym agentkom. Liczę na owocną współpracę.",
},
"Voice_Faust_Seven_10206": {
"get": "Witamy. Przyjmę tu zamówienie.",
"lobby_morning": "Ta bufetowa nieustannie tętni ruchem, lecz teraz trwa jej największe oblężenie. Całkiem zrozumiałe — przeżyć dzień bez filiżanki herbaty to potykać się przez niego z umysłem na wpół rozbudzonym.",
"lobby_noon": "Wyznaczenie pory na szybkie drugie śniadanie albo pięciogodzinną herbatę to mądry wybór zarządcy, skoro wiadomo, że poprawia sprawność pracy. Przyjmę tu zamówienie.",
"lobby_night": "Przyjmujemy zamówienia do późnych godzin — dla kolegów na nocnych zmianach czy nadgodzinach. Jeśli masz dziś wolne, czy mogę zaparzyć ci porządną herbatę z nutą sherry lub brandy?",
"smalltalk1": "Ta bufetowa to prowadzony przez pracowników lokal, założony przez członków Stowarzyszenia Seven, którzy kochają herbatę ponad wszystko na świecie. Zmiany są całkowicie ochotnicze, a w wolnych chwilach wracamy do naszych zwykłych obowiązków. A, i oczywiście cały zysk idzie na zakupy lepszych gatunkowo liści herbaty i imbryków.",
"smalltalk2": "MLEKO!...powinno już być w filiżance, zanim naleje się herbatę. Tak brzmi nasz… polecany sposób.",
"smalltalk3": "Chciałbyś… lodu? Wybacz, ale ten lokal nie serwuje herbaty 'mrożonej'. Jeśli to niema kłopotu, czy mogę poświęcić chwilę twego czasu, by wyłożyć, czemu czarna herbata musi być delektowana w wysokich temperaturach?",
"smalltalk4": "Ah, jestem zajęta w obecnej chwili. Choć zawsze cieszą mnie nasze dysputy herbaciane, muszą poczekać.",
"smalltalk5": "Precyzyjna etyka pracy i talent do zaparzania herbaty smaku dokładnego i czystego. Faust uważa to za swoje dwa nadrzędne cele.",
"neglect": "Przeparzenie herbaty to dopuszczenie do głosu smaków nieczystych. Proszę tego się wystrzegać.",
"formation": "Pilne zamówienie, prawda?",
"battleentry": "Spotkam się z tobą na polu akcji.",
"battle_select": "Zanim herbata ostygnie.",
"battle_endcommand": "Nieskazitelnie.",
"battle_break": "Ah…",
"battle_enemy_break": "Jak rozsypane listki herbaty.",
"battle_kill": "Nie ma już informacji do zdobycia.",
"battle_dead": "Haah... Ale... nie ma nikogo... kto by mnie zastąpił na następnej zmianie...",
"choice_success_p": "Owoc skrupulatnej obserwacji.",
"choice_fail_n": "…Powinnam była obserwować staranniej.",
"battle_clear": "Misja zakończona sukcesem. Ah, a teraz muszę wyruszyć na moją zmianę w bufecie. Więc, jeśli pozwolisz…",
"battle_clear_ex": "Herbatę z mlekiem, proszę. Nalaną, nie wymieszaną. Istotnie, herbata smakuje lepiej, gdy jest ci podana, niż gdy sam ją serwujesz.",
"battle_defeat": "To było… nieoczekiwane. Musimy wypić za mało herbaty. Odczyńmy się na chwilę na herbatę przed następną próbą.",
"gacksung": "Tak, oczywiście. Możesz przywołać mnie w każdej chwili, gdy zajdzie potrzeba. Chyba że to pora herbaty, rzecz jasna.",
},
"Voice_Faust_LEGO_10207": {
"get": "Rozpoczynam pracę nad Wyodrębnioną Anomalią T-01-54.",
"lobby_morning": "Dzień dobry, Zarządco. Proszę o dzisiejszy zstępujący spis Prac nad Anomaliami — przekażę go zespołowi.",
"lobby_noon": "Zdaje mi się, że Urzędnicy smacznie jedzą razem lunche. Nam, agentom Zespołu Kontroli, nie szczególnie podoba się jedzenie w grupach… Ale zastanawiam się, czy tego chciałaby pani Malkuth.",
"lobby_night": "Postęp pracy: 95%. Nie powinno być dziś kłopotu z osiągnięciem naszego celu PE-Boxów. Dobra robota.",
"smalltalk1": "'Porzucony Morderca'? Hm. Wyróżnia się chyba tym, że nie ma szczególnych preferencji co do jakiejkolwiek Pracy. Zdaje się jednak, że unikanie Pracy Tłumienia jest wskazane.",
"smalltalk2": "Przewiduję niewiele kłopotów, o ile przydzielony pracownik ma porządne rozumienie tej Pracy. Zły wynik może jednak doprowadzić do wyrwania się Anomalii z wyodrębnienia.",
"smalltalk3": "Kombinezony E.G.O przydzielone nam zdają się odpowiednie. Słyszę jednak doniesienia od pracowników o słabszej odporności psychicznej, że wrażenie jest takie, jakby kaftan zaciskał się wokół nich. Te kombinezony są słabe przeciwko BIAŁYM obrażeniom, w końcu…",
"smalltalk4": "Ten podarunek E.G.O nie jest tak nieprzyjemny, jak oczekiwałam. Choć wyposażono mnie w niego bez mej wiedzy.",
"smalltalk5": "Ciekawi mnie: jak to jest, gdy jego głowa powoli zamienia się w metal? Czy to czuje? Czy głowa mu dzwoni, gdy ten młot miażdży naszych wrogów?",
"neglect": "…Znowu te stukotliwe hałasy…",
"formation": "Jestem gotowa.",
"battleentry": "Przygotowania do stłumienia.",
"battle_select": "Czy wymagasz wykonania większej ilości Pracy?",
"battle_endcommand": "Potwierdzono wyrwanie się z wyodrębnienia.",
"battle_break": "Uh...",
"battle_enemy_break": "Istota słabnie.",
"battle_kill": "Wyrwana istota zneutralizowana.",
"battle_dead": "Praca Tłumienia nieudana...",
"choice_success_p": "To była odpowiednia praca poboczna.",
"choice_fail_n": "Ta Praca nie leży w moich kompetencjach… Odnotuję to w dzienniku.",
"battle_clear": "Możemy tu zakończyć Pracę Tłumienia. Powrót do zarządzania.",
"battle_clear_ex": "Zagrożenie stłumione. Polecam zaznajomić się z tymi alarmami. Faust wie, że mamy wiele dni do 50. dnia.",
"battle_defeat": "Praca Tłumienia Zespołu Kontroli nieudana. Zwracam się o wsparcie do innych działów…",
"gacksung": "Kapitan Zespołu Kontroli, agentka Faust. Rozpoczynam stłumienie Próby Zielonego Świtu, zgodnie z rozkazem Zarządcy.",
},
}

NAMES = {
"Voice_Yisang_Seven6_10102": ("Yi Sang — Południowe Stowarzyszenie Seven, Sekcja 6", "Seven Assoc. South Section 6 Yi Sang"),
"Voice_Yisang_SwordGroup_10103": ("Yi Sang — Ród Ostrza, Salsu", "Blade Lineage Salsu Yi Sang"),
"Voice_Yisang_LEGO_10104": ("Yi Sang — Rozkwitłe E.G.O::Spicebush", "Effloresced E.G.O::Spicebush Yi Sang"),
"Voice_Yisang_Molar_10105": ("Yi Sang — Biuro Trzonowca, Fixer", "Molar Office Fixer Yi Sang"),
"Voice_Yisang_Wcorp_10106": ("Yi Sang — W Corp. L3, Agent Oczyszczania", "W Corp. L3 Cleanup Agent Yi Sang"),
"Voice_Faust_WCorp6_10202": ("Faust — W Corp. L2, Agentka Oczyszczania", "W Corp. L2 Cleanup Agent Faust"),
"Voice_Faust_Yuri_10203": ("Faust — Ocalała pracownica Lobotomy Corporation", "Lobotomy Corp. Remnant Faust"),
"Voice_Faust_Ncorp_10204": ("Faust — Ta, Która Ściska", "The One Who Grips Faust"),
"Voice_Faust_Zwei_10205": ("Faust — Południowe Stowarzyszenie Zwei, Sekcja 4", "Zwei Assoc. South Section 4 Faust"),
"Voice_Faust_Seven_10206": ("Faust — Południowe Stowarzyszenie Seven, Sekcja 4", "Seven Assoc. South Section 4 Faust"),
"Voice_Faust_LEGO_10207": ("Faust — Lobotomy E.G.O::Skrucha", "Lobotomy E.G.O::Regret Faust"),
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
    "# Odzywki Person (IDs) — partia 2: Yi Sang i Faust (do Canto V)",
    "",
    "Partie 1–2 obejmują pełne roster początkowy Yi Sanga i Fausta: identity wydane 2023-02-27 (premiera) oraz banner do **Canto V** (cutoff 2023-11-16).",
    "",
    "## Yi Sang",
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
print(f"pv_batch2 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
