# -*- coding: utf-8 -*-
# pv_batch3: odzywki PersonVoice — partia 3 (do Canto V): Don Quixote [W Corp. L3, Shi S5 Director, N Corp. Mittelhammer, Cinq S5 Director] + Ryōshū [Seven S6, Kurokumo Wakashu, R.B. Chef de Cuisine, W Corp. L3, LCCB Assistant Manager].
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
SCOPE = ROOT / "scope.json"
OUT_JSON = ROOT / "pv_batch3.json"
OUT_MD = ROOT / "pv_batch3.md"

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
"Voice_Donquixote_WCorp5_10302": {
"get": "Witajcie na pokładzie, drodzy pasażerowie!!! Ja. Właśnie. Przybyłam!!!",
"lobby_morning": "Niczym pierwszy pociąg przebijający świt, ruszę przed siebie z niegasnącym zapałem!",
"lobby_noon": "Aż trudno uwierzyć, że spółka usługuje posiłki w południe…! Jestem zachwycona! Zostałabym tu w służbie przez eony, gdyby się dało!",
"lobby_night": "Działałam dziś na spotkaniu ze wszech miar pilnie, robiąc notatki! Popatrzcie, użyłam wielkiej rozmaitości barw, by ożywić pismo! Z gwiazdami i kwiatami i…",
"smalltalk1": "Jechał już Dostojny Zarządco którymś z pociągów W Corp.? Ani razu?! Zaczekaj, ja… Daj mi chwilkę.",
"smalltalk2": "Co powiesz na wspólną podróż pociągiem, Dostojny Zarządco? Zbiorę nam prowiant!",
"smalltalk3": "Widział gdziekolwiek Panią Rodyę? Obiecałam jej wcześniej, że wyłożę jej rozległy wykład o historii W Corp., a jej ani śladu!",
"smalltalk4": "Dostojny Zarządco, czy to tylko moje wrażenie, czy ten metaliczny odór, który mrowi mój nos, wznosi się w powietrzu?",
"smalltalk5": "Czy wiesz, że życie ludzkie jest bardziej wytrzymałe, niż się zdaje? Człowiek może wciąż oddychać nawet po obfitym krwotoku i połamaniu większości kości.",
"neglect": "…i tak to osiągnięcia W Corp. zyskały powszechną zna— Hm? Dostojny Zarządco?",
"formation": "No to ruszamy!",
"battleentry": "Popędzę naprzód niczym pociąg!",
"battle_select": "Zawsze jestem gotowa pędzić naprzód!",
"battle_endcommand": "Nikt nie zdoła mnie powstrzymać!",
"battle_break": "Urk!",
"battle_enemy_break": "Teraz zdaje się być nasza sposobność!",
"battle_kill": "Dokąd dalej?!",
"battle_allydead": "Dostojny Zarządco! Policzę na ciebie, gdy to się skończy!",
"choice_success_p": "Dostojny Zarządco! Wykonałam dość imponującą robotę, prawda?",
"choice_fail_n": "Strasznie mi przykro, musiałam koniecznie odnieść sukces…",
"battle_clear": "Otóż TO jest wartościowy nabytek dla spółki!",
"battle_clear_ex": "Czyż stałam się tak zwaną elitą?! Awansuj mnie, Dostojny Zarządco!",
"battle_defeat": "Ja… nie poddam się nigdy…",
"gacksung": "Czyż w końcu dostanę ważne zadanie?!",
},
"Voice_Donquixote_Shi_10303": {
"get": "Hurra, sprawiedliwość nadeszła! Wpędzę wszystkich łotrów w równą zagładę!",
"lobby_morning": "Cii, cicho, Dostojny Zarządco. Ćwiczyłam moje zasadzkowe manewry. Czy słyszałeś moje kroki?",
"lobby_noon": "Wiesz, Dostojny Zarządco, dążę do tego, by wytrwać przez burze rzucane przez świat. Warto znosić ten zgiełk, bo gwiazd na niebie jest więcej, niż zgołe oko dostrzeże.",
"lobby_night": "Czuję, jak namiętność mej młodości odradza się, kiedy wpatruję się w jasny księżyc.",
"smalltalk1": "Może łotrzy są bliżej nas, niż ktokolwiek przypuszczał. Ach, 'to jedynie bezsensowne dywagacje. Zapomnij, że mówiłam.",
"smalltalk2": "Ogromnych trudu kosztowało mnie nauczenie się, by bić wroga nie wydawszy ani dźwięku.",
"smalltalk3": "Hm? Wydaję się ocierająca mrok? Pewnie ci się wydaje. Zatopiona byłam jedynie w kontemplacji.",
"smalltalk4": "Dostojny Zarządco, myślałam, że wszyscy ludzie staczają sprawiedliwe bitwy w imię sprawiedliwości, jak ja. Cały ten spętany zawiłościami politycznymi i wywodzonymi frakcjami układ… Przerasta moje pojęcie…",
"smalltalk5": "Zadanie średniego zarządzania… jest prawdziwie mozolne, zwłaszcza dla umysłu… Czy ty także znosisz taką zmagę, Dostojny Zarządco?",
"neglect": "Czy ukryłeś się między cieniami?",
"formation": "Będę ścigać owych złoczyńców!",
"battleentry": "Jakie nikczemne czyny popełnili tamci łotrzy?",
"battle_select": "Przygotowywałam atak z zaskoczenia — zdołałeś mnie wykryć?",
"battle_endcommand": "Zgładźmy owych złoczyńców!",
"battle_break": "Ack…",
"battle_enemy_break": "Nie pozwolę ci ani chwili jasnomyślności!",
"battle_kill": "Zgładziłam ich!",
"battle_allydead": "Pomszczę cię i zgładzę owego łotra!",
"choice_success_p": "Moja sprawiedliwość wydała owoc!",
"choice_fail_n": "Nie, nie poddam się!",
"battle_clear": "Sprawiedliwość rozkwitnie w blasku księżyca!",
"battle_clear_ex": "W najciemniejszą noc rodzi się najjaśniejsza gwiazda! Takim momentem jest właśnie ten!",
"battle_defeat": "Nie mam już pewności. Księżyc ubywa. Czy jest nadzieja na spełnienie sprawiedliwości?",
"gacksung": "Ja… włożę jeszcze większe starania! Popatrz, Dostojny Zarządco!",
},
"Voice_Donquixote_Ncorp_10304": {
"get": "Młot sprawiedliwości oczyszcza zło. Czy wymagasz mej pomocy? Fuhuhu…",
"lobby_morning": "…Ah, przepraszam. Mało baczę innych dźwięków, kiedy jestem skupiona na doktrynie. Nastała już pora śniadania?",
"lobby_noon": "Gdy noc upadnie, zajmę się wymierzaniem sprawiedliwości… Muszę wykorzystać ten czas, by przeczytać pozostałe fragmenty…",
"lobby_night": "…Hihik?! Ah, hah… Maska… Czy mógłbyś zdejmować ją w zwykłych porach? Ciemność sprawiła, że wzięłam cię za heretyka do oczyszczenia…",
"smalltalk1": "W wersecie 6:18… „Lecz zawieram ślub z tobą…” Hihhi! Ślub nakazany przez Tę, Którą Ściska… Hihhik!",
"smalltalk2": "Nadmiar zła panuje w świecie… Ponieważ Ta, Która Ściska jest po prostu zbyt zajęta, by oczyszczać je wszystkie sama, przychodzę jej z pomocą.",
"smalltalk3": "Ahh, więc to ten pergamin cię zaciekawił. Przepisałam tekst własnoręcznie… Nie mogę być w towarzystwie fragmentów Tej, Której Ściska w każdym czasie, gdy są one uwięzione w tomach, prawda…? Hihhih.",
"smalltalk4": "Ten młot jest dla mnie jak sędziowski młotek. Celuję nim w serce zła… i wymierzam mu wyrok.",
"smalltalk5": "Słyszeć, że wspierasz Tę, Którą Ściska w jej wielkim dziele, ukojenie mi przynosi. Z tobą moje własne sprawowanie sprawiedliwości poczyni wielkie kroki.",
"neglect": "Nie mogę pozwolić, by cenny odpoczynek się zmarnował.",
"formation": "…Mm, ruszajmy naprzód.",
"battleentry": "Zło nie zachowa swej właściwej postaci.",
"battle_select": "Hahahahah! Ah, ty stojasz obok!",
"battle_endcommand": "Cię przebędę!",
"battle_break": "*Maniakalny śmiech*",
"battle_enemy_break": "*Maniakalny śmiech*",
"battle_kill": "Sprawiedliwie wymierzone.",
"battle_dead": "Krh… Jeszcze tyle—czynów niedopełnionych…",
"choice_success_p": "Nie było to trudne zadanie.",
"choice_fail_n": "…To zagadka dla mnie.",
"battle_clear": "Hmm… Czyż nastała pora odpoczynku?",
"battle_clear_ex": "Ten krajobraz… Och, jak piękne stają się krainy, gdy raz deptane młotem sprawiedliwości!",
"battle_defeat": "Ehihihihi… Może… Byłam bezsilna… by oczyszczać zło.",
"gacksung": "Kihhi! Ahahahah! Wyniośle…! Oczyszcza.",
},
"Voice_Donquixote_Cinq_10305": {
"get": "Aha! Czyż to ty jesteś moim towarzyszem pojedynku?!",
"lobby_morning": "Dobry ranek! Hmhm, istotnie kolejny jasny dzień. Zobaczmy, być może wybiorę się na wesoły spacer?",
"lobby_noon": "Hm... Południe istotnie wywabia tłumy. Aha! Spójrz tam! Zwada, być może?!",
"lobby_night": "Czyjadłeś już kolację? Znalazłam ci miłą restaurację nieopodal! Ich kolacyjne menu szczyci się dość pysznym sufletem. Zechcesz mi towarzyszyć?",
"smalltalk1": "Nie mogę gnuśnieć! Miasto obfituje w zwady, a wielu szuka tych, którzy wzięliby broń w ich miejsce!",
"smalltalk2": "Przechadzanie się ulicami i oderwanie mej myśli od trosk to ważna część mojego zawodu!",
"smalltalk3": "Rzucić moją rękawicę to godne i honorowe oświadczenie mej intencji pojedynku! 'To niezastąpiona część etykiety pojedynku.",
"smalltalk4": "Zaprawdę, nie mogę przestać być zakłopotana… Czemuż ci, których trafiła moja rękawica, czerwienieją z furii? Co sprawia, że dymią z gniewu, ciekawe…? Może ich serca po prostu nie są godne honorowego pojedynku.",
"smalltalk5": "Godność Dyrektorki niczym nie różni się od godności moich towarzyszy! Szczerze mówiąc, nawet nie nazywam ich moimi podwładnymi. Mam jedynie skromną zasługę doświadczenia, nic więcej. A poza tym, może mamy wśród nas nowicjusza przewyższającego mój kunszt bojowy!",
"neglect": "(Nuci)",
"formation": "Aha, zlecenie pojedynku!",
"battleentry": "Może wąska uliczka będzie mi na rękę...",
"battle_select": "Nierozsądnie jest przemawiać do mnie, kiedy toczę pojedynek.",
"battle_endcommand": "Allez!",
"battle_break": "Cz...",
"battle_enemy_break": "Czy się poddajesz?",
"battle_kill": "'To był pojedynek najbardziej zabawny!",
"battle_dead": "Aah... 'To był... hańbiący występ...",
"choice_success_p": "Poezja w ruchu!",
"choice_fail_n": "Ahh, to było... Błagam o wybaczenie.",
"battle_clear": "Gorący pojedynek! Wy z was nie lada zaradni, a jednak... Hm, z zapałem wyczekuję waszego następnego wyzwania.",
"battle_clear_ex": "Wspaniale! Zostaliście przewyższeni moim kunsztem, choć odrobinę.",
"battle_defeat": "Ugh... Jakie to hańbiące...!",
"gacksung": "Aha! Być uznanym to być obdarzonym honorem! Dziękuję ci!",
},
"Voice_Ryoshu_Seven6_10402": {
"get": "Ty… Widziałeś już szczyt sztuki? Jestem tu, by go znaleźć.",
"lobby_morning": "Poranna gimnastyka? Czemuż to mam to robić? Macham mieczem, kiedy mi się podoba.",
"lobby_noon": "WILT. To znaczy, że dziś nie przyjmuję lunche, odpuściłam.",
"lobby_night": "Gdy zapada zmierzch, ukryte informacje wypełzają z zakamarków. Wtedy trzeba je trafić w tył głowy.",
"smalltalk1": "Machanie mieczem tak samo za każdym razem to zwykła nuda.",
"smalltalk2": "Moje źródła mówią… że wszyscy oprócz mnie to idioci.",
"smalltalk3": "Chcę kiedyś wymyślić własną technikę miecza. Hej, czemu nie potrenujesz ze mną?",
"smalltalk4": "By podawać informacje szybciej niż ktokolwiek… nie wypada rozpisywać wszystkiego. GRASPED. (Zrozumiano, co? Sztuka stoi w czystej wzorcowości, Dante.)",
"smalltalk5": "Twoja głowa jest tak… niepodobna do żadnej technologii, jaką widziałam. Jeśli kiedykolwiek potrzebujesz ściąć sobie głowę, powierz to mnie, nie innym debilom.",
"neglect": "Hmph, tak czy inaczej miejsc, w których możesz być, jest niewiele.",
"formation": "GRASPED już dawno.",
"battleentry": "Pokażę wam sztukę.",
"battle_select": "Znalazłeś potrzebne info?",
"battle_endcommand": "Czas się ruszać. Idioci.",
"battle_break": "Ugh!",
"battle_enemy_break": "Odnotowałam ich słabe punkty.",
"battle_kill": "PACTS.",
"battle_allydead": "GENNED.",
"choice_success_p": "Dokładnie jak dane. Artystycznie.",
"choice_fail_n": "Masz teraz wszystko? Nowe oczekiwania, Dante.",
"battle_clear": "Wciąż długa droga przede mną, zanim dosięgnę szczytu.",
"battle_clear_ex": "Istotnie, to było… PACTS.",
"battle_defeat": "Zdaje się, ta robota… była porażką.",
"gacksung": "Hmph, wiedziałam, że tak będzie.",
},
"Voice_Ryoshu_Kurokumo_10403": {
"get": "Jeśli stanie mi na drodze… nawet cienie nie będą bezpieczne przed moim ostrzem.",
"lobby_morning": "Ostrzę swój miecz. Nie ma czegoś bardziej znaczącego, by rozpocząć dzień.",
"lobby_noon": "Czyścę swój miecz. Nic stosowniejszego na przepędzenie południa.",
"lobby_night": "Poleruję swój miecz. Niczego godniejszego na zakończenie dnia.",
"smalltalk1": "Wolę działać samodzielnie. Inni tylko mi przeszkadzają. Ach, jest jeden wyjątek.",
"smalltalk2": "Najlepiej nie przemawiać zbędnymi słowami. Niektórzy mogą wziąć to za zaproszenie do walki.",
"smalltalk3": "Rodya jest jedyną, z którą potrafię się dogadać. To ktoś, z kim mogę krzyżować ostrza, kumasz?",
"smalltalk4": "Za dużo ludzi jest w tym autobusie. Ćwiartka tego, co mamy teraz, wystarczyłaby. Co myślisz?",
"smalltalk5": "Jeśli to dla pogoni za wyższym kalibrem artystycznym… Jestem skora przyjąć tę przysługę.",
"neglect": "Hej, ty naprawdę zniknąłeś bez słowa? Ale z ciebie zuchwały zegar.",
"formation": "Mój miecz jest gotowy.",
"battleentry": "Chcesz zobaczyć, co potrafię wyrazić ostrym ostrzem?",
"battle_select": "Nie szukasz awantury, co?",
"battle_endcommand": "Po prostu nie wchodź mi w drogę.",
"battle_break": "Cz!",
"battle_enemy_break": "Ostrze było tępe?",
"battle_kill": "Dość nieźle naostrzone.",
"battle_allydead": "O jedno źródło hałasu mniej na jakiś czas.",
"choice_success_p": "Doszło do porozumienia.",
"choice_fail_n": "To było za kłopotliwe.",
"battle_clear": "Popatrzcie, idioci. Tak się używa miecza.",
"battle_clear_ex": "Uważam, że widziałam zadowalającą ilość krwi.",
"battle_defeat": "Załatwiłabym to w kilka sekund, gdybym zrobiła to sama.",
"gacksung": "Pokażę ci szermierkę ostateczną.",
},
"Voice_Ryoshu_23GuCooker_10404": {
"get": "Ty tu? Chcesz pasztecik na przekąskę?",
"lobby_morning": "NOUN. Jestem zajęta M.E.P.",
"lobby_noon": "To są szczytowe godziny interesów. Oby nie zabrakło nam składników…",
"lobby_night": "Wybacz, paszteciki są na dziś wyprzedane. …Cóż, mogłabym ci zrobić kolejny, gdybyś pomógł.",
"smalltalk1": "Stop. Nie… wchodź dalej. Jestem w środku najważniejszego kroku.",
"smalltalk2": "Choć nie mogę odtworzyć pierwotnego smaku, bo dostawy zostały odcięte od wszystkich moich zwykłych dostawców… Z pewnością mogę spróbować.",
"smalltalk3": "Gregor… Nieustannie patrzy na miejsce szefa kuchni… Ha, co za śmiech.",
"smalltalk4": "Dążę do tego, by wyróżnić się spośród innych farsowych restauracji. To… jest gastronomia. To sztuka.",
"smalltalk5": "Precz, przestań się kręcić przede mną. Nie chcę robić pasztecika z moich stałych bywalców… …Cz, czemu musisz wyglądać aż tak świeżo?",
"neglect": "…Jeśli nie masz nic do powiedzenia, idę. Nie czas gnuśnieć, jeśli chcę być jedną z 'Ośmiu Szefów'.",
"formation": "Pokażę wam gotowanie od zera.",
"battleentry": "Wyczekuję poczęstunku.",
"battle_select": "Zamówione na wynos?",
"battle_endcommand": "Jak będziesz smakować?",
"battle_break": "Cz…",
"battle_enemy_break": "Trzeba dopilnować, by spuścić całą krew.",
"battle_kill": "No, teraz wyglądasz na użyteczne.",
"battle_dead": "Nigdy nie myślałam… że zostanę składnikiem…",
"choice_success_p": "Mhm. To był dobry przepis.",
"choice_fail_n": "Cholera, spalone.",
"battle_clear": "Kosz pełen składników.",
"battle_clear_ex": "Z tymi wszystkimi towarami… Nie będę musiała martwić się o wczesny koniec zapasów.",
"battle_defeat": "Cz… Nieważne. Składniki zawsze można znaleźć gdzie indziej.",
"gacksung": "Nareszcie, dołączam do Ośmiu— To nie o to chodzi? Cz, nie w tym tedy rzecz.",
},
"Voice_Ryoshu_Wcorp_10405": {
"get": "Absurd. Nie wierzę, że zepchnięto mnie do B.S.",
"lobby_morning": "Skup się na porannych lekcjach... I nie zawracaj mi głowy.",
"lobby_noon": "Lunch...? I.D.C. Bycie tu o tej porze to udręka sama w sobie.",
"lobby_night": "Noc, mówisz... Pociąg wkrótce przybędzie. W końcu coś zabawnego.",
"smalltalk1": "„Zwykła robota oczyszczania”…? Ha, to nie jest zwykłe sprzątanie. To forma sztuki.",
"smalltalk2": "Za każdym razem, gdy przechodzę przez drzwi tego pociągu, wita mnie ogromnie odmienne style sztuki. To sposobność, by obserwować jednostkową, odosobnioną historię artystyczną, formowaną i szlifowaną przez tysiące lat. Po prostu elektryzujące, prawda?",
"smalltalk3": "Powinni mnie wysyłać do robót oczyszczania, nie do czułowania nad nowymi pracownikami... Hej, ty. Zaskarż mnie władzom albo coś.",
"smalltalk4": "Niektóre... Nieobrobione dzieła sztuki potrafią się wtaczać, a nawet biegać. Zwykle wynika to z połączenia wielu pasażerów w jedno ciało. Muszę przyznać, że samo w sobie to piękny widok... Szkoda tylko, że w końcu trzeba je wszystkie rozdzielić.",
"smalltalk5": "Moja ulubiona część tej pracy...? Jasne, nasłuchaj uważnie. To fakt, że kiedy brali ten pociąg z własnej woli, każde pojedyncze z tych dzieł sztuki nie wiedziało, na co się zapisuje. Cóż, może to, że nawet nie chciało wiedzieć. Wykwintna ironia, nieprawdaż?",
"neglect": "Hmmm... Robię się niespokojna. Kiedy w końcu zabierzemy się do roboty?",
"formation": "W końcu praca w terenie.",
"battleentry": "Czas sprzątnąć.",
"battle_select": "Zejdź z drogi. Jestem... w swoim żywiole.",
"battle_endcommand": "Patrzcie na moje dzieło.",
"battle_break": "Ha.",
"battle_enemy_break": "Już niemal ukończone...",
"battle_kill": "Ostatnie szlify.",
"battle_dead": "Hah, i to też... całkiem awangardowe...",
"choice_success_p": "N.P.",
"choice_fail_n": "S.H.I.T.",
"battle_clear": "Było znośnie. Teraz, czekać na następny pociąg.",
"battle_clear_ex": "To była niemała wystawa. Może powinnam podziękować im za tak urzekającą kolekcję sztuk?",
"battle_defeat": "Ohydne. ...Nie. Zakładam, że degradacja do L2 dałaby mi więcej pracy w terenie.",
"gacksung": "Hmph. Więc uznajesz moje zdolności. To przydziel mnie do właściwej pracy w terenie, nie do ochronki.",
},
"Voice_Ryoshu_LCCB_10406": {
"get": "Ryōshū. I.A.L. Hm? To nie jest standardowy protokół łączności? Przestać używać akronimów? Co, czemu? ...Bo jestem nowicjuszką...? Haah...",
"lobby_morning": "Nie masz porannych lekcji? Masz wtedy szczęście. Chętnie podzieliłabym ból powtarzalnych codziennych obowiązków.",
"lobby_noon": "Rada sobie z tym, co przydzielono nam na misję. ... Dużo bardziej wolę smak papierosa.",
"lobby_night": "Czy oni myślą, że coś może się stać, jeśli nie będą urządzać tych zbiórek nowym rekrutom co noc...? Haah...",
"smalltalk1": "'My, Drużyna Przednia, mamy przydzielone najważniejsze zadanie: oczyścić ścieżkę, zanim zrobi to ktokolwiek inny. Krewawy krok, każdy kawał ciała oddany...' Diabli. Powtarzałam to tyle razy, że zaczęłam wypowiadać to bez powodu.",
"smalltalk2": "Nasza następna misja odbywa się na jakimś portowcu U Corp. Hmph, wątpię, by przydzielili mi coś istotnego do zrobienia.",
"smalltalk3": "B.A.H. Wstąpiłam, słysząc, że Sekcja 3 jest najtwardsza... Ale ta nuda to odmiana twardości, której nie oczekiwałam...",
"smalltalk4": "Ta strzelba jest najbardziej użyteczna z całej serii. Skoro Dowódczyni drużyny zostawiła mi ją na pamiątkę... Czas na moje własne wyrażenie wdzięczności.",
"smalltalk5": "Ktokolwiek z odrobiną zdrowego rozsądku musiał wyciągnąć z lekcji, że wrzucają nas wszystkich do mielarki do mięsa. Dzięki temu w końcu mam miejsce, gdzie mogę się wyżyć. Czas na S.P.",
"neglect": "Haah... Pragnę... papierosa...",
"formation": "Czyż w końcu dostanę jakąś prawdziwą robotę?",
"battleentry": "Pojedynczy nabój w komorze. Gotowa do ognia.",
"battle_select": "Oh, czy nadchodzi sygnał? Potwierdzam.",
"battle_endcommand": "Skatuję cię i rozwalię na kawałki.",
"battle_break": "Cz...",
"battle_enemy_break": "Jesteś chwiejny... Następnie rozwalę twoje trzewia na drobiny.",
"battle_kill": "T.N. To znaczy... Cel Zneutralizowany.",
"battle_dead": "Akh... Cz, nie myślałam... że pójdę za nimi tak szybko...",
"choice_success_p": "Strzelba to piękny rozwiązywacz problemów. Heh.",
"choice_fail_n": "Nie moja wina. Przydzielili mi śmieciowy sprzęt.",
"battle_clear": "Misja ukończona. Powrót do punktu zbiórki. LCCB / P.O. / Jednostka 3. Powracające jednostki... Tylko jedna.",
"battle_clear_ex": "Powrót do bazy ze zmiennymi współrzędnymi. To zdaje się był cel naszej misji. Hmph, od teraz lepiej mnie dobrze traktuj.",
"battle_defeat": "Misja nieudana. Całkowite unicestwienie, i po co? Nic. Cz, jestem pewna, że wyniosłe i możne LCCA zaopiekuje się resztą.",
"gacksung": "Potwierdzam. Tu Ryōshū. Zgłaszam całkowite unicestwienie jednostki... Huh. Radio również martwe. W końcu... Mogę się wyżyć.",
},
}

NAMES = {
"Voice_Donquixote_WCorp5_10302": ("Don Quixote — W Corp. L3, Agentka Oczyszczania", "W Corp. L3 Cleanup Agent Don Quixote"),
"Voice_Donquixote_Shi_10303": ("Don Quixote — Południowe Stowarzyszenie Shi, Dyrektorka Sekcji 5", "Shi Assoc. South Section 5 Director Don Quixote"),
"Voice_Donquixote_Ncorp_10304": ("Don Quixote — Korporacja N, Mittelhammer", "N Corp. Mittelhammer Don Quixote"),
"Voice_Donquixote_Cinq_10305": ("Don Quixote — Południowe Stowarzyszenie Cinq, Dyrektorka Sekcji 5", "Cinq Assoc. South Section 5 Director Don Quixote"),
"Voice_Ryoshu_Seven6_10402": ("Ryōshū — Południowe Stowarzyszenie Seven, Sekcja 6", "Seven Assoc. South Section 6 Ryōshū"),
"Voice_Ryoshu_Kurokumo_10403": ("Ryōshū — Klan Kurokumo, Wakashu", "Kurokumo Clan Wakashu Ryōshū"),
"Voice_Ryoshu_23GuCooker_10404": ("Ryōshū — R.B., Szef Kuchni", "R.B. Chef de Cuisine Ryōshū"),
"Voice_Ryoshu_Wcorp_10405": ("Ryōshū — W Corp. L3, Agentka Oczyszczania", "W Corp. L3 Cleanup Agent Ryōshū"),
"Voice_Ryoshu_LCCB_10406": ("Ryōshū — LCCB, Zastępca Kierownika", "LCCB Assistant Manager Ryōshū"),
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
    "# Odzywki Person (IDs) — partia 3: Don Quixote i Ryōshū (do Canto V)",
    "",
    "Tożsamości wydane do 2023-11-16 (premiera Canto V). Część 1/2 rosteru DQ i Ryōshū.",
    "",
    "## Don Quixote",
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
print(f"pv_batch3 OK: {len(RAW)} person, {total} linii; EN dopasowany 1:1")
