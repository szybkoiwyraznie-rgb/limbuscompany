# -*- coding: utf-8 -*-
# fala4 parts_47: AbEvents seq 4560-4659 (braki: 4604, 4619, 4648, 4651). Ycgd tavern Kciuk/Blade Lineage; a1c971 Hohenheim rozmowy (Adaptation/Defense Mechanism/Confirmation Bias EN 1:1); exme 4 ścieżki, baduk Kim reuse 4402, Ch'unokkunowie, starca i syn; lcbcheckup-re Ardor Blossom Moth/Shock Centipede/Faelantern quizy, drzwi+Karta Autoryzacji Operacji; lcbcheckup Dungeon Głębin start, dary, eksperymenty, ściana napisów.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_47.txt"
OUT = ROOT / "fala4" / "parts_47.json"

RAW = {
"4560": "Nie ma niczego, co wydawałoby się właściwe do włożenia w to urządzenie.",
"4561": '''Nie posiadamy niczego szczególnie nadającego się do włożenia w urządzenie.

Nie pozostaje nic innego, jak zawrócić na drogę.''',
"4562": "Odnowienie „Oddam Ciało, by Złamać Ich Kości” — Trudna Synteza",
"4563": "Spróbujemy włożyć Wytarty Jelec i Połamaną Klingę.",
"4564": "Spróbujemy włożyć Wytarty Jelec i Złamaną Klingę.",
"4565": '''„Czyżby karczma?”

Wchodzimy do miejsca wyglądającego na szynk, gdzie goście gwarliwie popijają i gadają w grupach.

Zajmujemy wolne miejsce, lecz grupa siedząca nieopodal podchodzi do nas.

„Co tu się dzieje? Nie widziałem waszych twarz w okolicy...”

„Dobry dzień, chłopaki—odpuścimy to. Nie wywołujcie niepotrzebnego zamieszania.”

„Tak, damo! Oczywiście, damo!”

Wtedy uświadamiamy sobie, że wszyscy noszą przy sobie miecze.

Miecze grawerowane z misternymi wzorami chmur.

„Słyszeliście o nowym Syndykacie, który pojawił się dziś?”

„A, tamten... ten, który używa głównie włóczni, tak...?”

„Tępie. Miecz to najdoskonalsza forma broni, szczyt oręża. A oni używają <i>włóczni</i>?

„Bądźmy tu jednak całkiem szczerczy, goście. Jasne, jesteśmy podporządkowani Kciukowi, ale miecz po prostu ma coś w sobie, co? Dużo fajniejszy niż pięści czy broń palna.”

„Dobrze, że mamy tu tych miłych ludzi, by dał nam najbardziej sprawiedliwą ocenę przewagi mieczy.

Czujemy ich spojrzenia, jednocześnie odwracające się ku nam.''',
"4566": "Wybór Wytartego Jelca",
"4567": "Czy miecze naprawdę są tym wszystkim?",
"4568": '''„Wrzućmy ich sześć stóp pod ziemię. Chodź.”

„Ck. Nie tak, żebyśmy naprawdę myśleli, że miecze są faktycznie najlepszą bronią na świecie.”

„Rozejrzyjcie się, widzicie kogoś bez miecza? Nauczcie się czytać nastroje.”

„Wygląda na to, że wbiliście moim chłopakom w nos. Czy tak trudno było udawać, że przytakujecie?”

„Chyba już wyjdę. Pamiętajcie, co mówiłem wcześniej—nie zaczynajcie burdy i zostawcie ich w spokoju.”

„Tak, damo!”

Ledwie osoba wyglądająca na ich przywódczynię opuściła izbę, nagle zrobiło się o wiele bardziej spięcie...

Cicho i ostrożnie wykradliśmy się z tego miejsca.''',
"4569": "Miecz to w istocie król wszystkich broni. Oto pokłon!",
"4570": '''Idąc wzdłuż kamiennej warstwy muru, słyszymy parę głosów prowadzących rozmowę.

„Rozumiem, że ostatnio macie trochę kłopotów.”

„Nie mielibyśmy żadnych kłopotów z haraczami, gdyby te łajdaki z Blade Lineage nie pojawiły się nagle na naszym terenie, panie...”

Ubiór jednego z tej pary wyraźnie odróżnia się od reszty.

Słyszę, jak niektórzy z Grzeszników szepczą, rozpoznając go jako mundur Kciuka.

„Najpierw wymierzcie stosowną karę za wtargnięcie na wasz teren...”

„Oczywiście, panie.”

„Lecz nie zapomnijcie okazać stosownego szacunku tym, na których go zasłużyli. Zrozumiano?”

„Zaraz. Kto tam? Czyżby Blade Lineage...? Hm, nie wygląda na to.”

Zauważywszy naszą obecność, para odwraca się ku nam.

„Hm. Dlaczego nie zapytamy również o ich zdanie, skoro już tu są?”

„Hej, ty. Co sądzisz o obecnej sytuacji Kurokumo Clan?”

„Lepiej dobieraj słowa ostrożnie.”''',
"4571": "Niestety, wojna z Blade Lineage jawi się jako jedyna opcja.",
"4572": "Zły czas w złym miejscu, człowieku.",
"4573": '''„Zwykły widok w Mieście.”

„Czemu by ich nie wypuścić, panie? Nie wyglądają na takich, którzy mieliby cokolwiek ciekawego do dodania...”

„Słyszałeś. Spadaj, zanim zmienimy zdanie.”''',
"4574": '''„Co cię trapi, Zarządco? Twoje wysiłki tłumienia płyną gładko.”

„Mm. Jest dokładnie tak, jak widziałeś, Zarządco, z wyjątkiem kilku ocenzurowanych fragmentów. Nie ukrywałem przed tobą niczego.”

„Nie wierzę, bym popełnił cokolwiek złego, uciekając z tamtego miejsca w pojedynkę, pozostawiając resztę, by je tam pogrzebano.”

„Ach, oczywiście. Może to być naganne ze stanowiska moralnego. Lecz po co ktokolwiek miałby na to patrzeć z tej perspektywy, Zarządco?”

„Zwłaszcza kiedy doskonale wiesz, że w Mieście taka perspektywa jest całkowicie nieistotna i bezwartościowa.”

Czuję jego wzrok na sobie.

Jak powiedział, tłumienie przebiega dobrze. Lecz to czuje się źle—że nie powinno tak się kończyć.

Co mu powiedzieć?

Czego Hohenheim chce przed nami ukryć?''',
"4575": "A gdybyś jednak <i>czuł</i>, że zrobiłeś coś złego?",
"4576": "Osłabia Pasyw Poise 「Adaptation」 na to Spotkanie",
"4577": '''Faust przekazała moje słowa Hohenheimowi.

„Widzę, jak mogłeś dojść do tego wniosku.”

„Lecz się mylisz.”

„Już wiele nad tamtą sprawą się zastanawiałem i dawno temu definitywnie stwierdziłem, że rzeczywiście nie zrobiłem nic złego.”

„Powiem to z góry: jestem rzadkim gatunkiem badacza, który nienawidzi badania prawdopodobieństwa i statystyki.”

„Ja, Hohenheim, nie jestem kimś, kto czyniłby nieracjonalne sugestie, jak losowanie, któremu przypadnie przetrwanie. Nie jestem też kimś, kto brałby udział w barbarzyńskich zawodach siły, by przeżyć.”

„Rzeczywiście, nie było innego wyjścia.”

„Moją jedyną opcją było przyjść z argumentem, który ostatecznie był próżny wobec naglącej potrzeby przetrwania—argumentować za swoim przetrwaniem na podstawie tego, że byłem z nas wszystkich najbardziej użyteczny.”

„Lecz... oni wszyscy podjęli za mnie całkiem obiektywną decyzję. Przezwyciężyli swe bazowe pragnienia zwykłego przetrwania i podjęli myślącą o przyszłości decyzję.”

„Więc nie. Nie mam powodów, by wierzyć, że zrobiłem coś złego.”

„... To nie powinno być złe.”

'Nie zrobiłem nic złego. To nie jest grzech.'

Nawet gdy Hohenheim bronił się, zdawało się, jakby jakieś poczucie odpowiedzialności ciągnęło go w dół.

Zwłaszcza te ostatnie słowa... Z ledwością czułem jego zwykłą aurę pewności siebie.''',
"4578": "Chyba uciekasz przed czymś.",
"4579": "Osłabia Pasyw Tarczy 「Defense Mechanism」 na to Spotkanie",
"4580": '''Faust przekazała moje słowa Hohenheimowi.

„Ucieczka? Ciekawe spostrzeżenie.”

„Lecz na to, pozwól, że zareaguję. Mój wybór nie był ucieczką. Zaprzeczanie i unikanie tego, co się stało, to zbyt patologiczny wybór, czyż nie?”

„Bardzo dobrze wiem, że jedynym sposobem na rozwiązanie problemu jest stawienie mu czoła.”

„Co jest kolejnym aspektem mojej osoby, który odróżnia mnie od zwykłego człowieka.”

„Kiedy pojawia się problem, albo, w bardzo rzadkich przypadkach, gdy znajdę się w turbulencjach natury emocjonalnej... najpierw próbuję ustalić logiczne wyjaśnienie.”

„Rekonstruję to, co spostrzeżone, i reguluję emocje. Okazywanie furii i gniewu to zwykłe marnotrawstwo zasobów.”

„... Lecz muszę coś przyznać. Teraz, gdy przeprowadziłem pewien poziom zimnej introspekcji...”

„... przyznam, że nie było to całkiem dojrzałe z mojej strony—cenzurować tak dużo mojej Głębi.”

„Oczywiście, nie znaczy to, że zamierzam teraz usunąć ocenzurowane wspomnienia. Moje ego nie jest tak kruche, by wstrząsnęło nim kilka słów.”

Nie zrozumiałem naprawdę większości tego, o czym mówił Hohenheim, lecz...

... nie mogę otrząsnąć się z myśli, że wszystko, co mówił, było po prostu wysiłkiem, by zdystansować się od własnych emocji.''',
"4581": "W tamtej opowieści jest druga strona.",
"4582": "Osłabia Pasyw Poczytalności 「Confirmation Bias」 na to Spotkanie",
"4583": '''Faust przekazała moje słowa Hohenheimowi.

„Druga strona mej opowieści, mówisz? Rzeczywiście, rzeczywiście. To całkiem możliwe.”

„Masz rację. Ta „druga strona” to to, co często ginie w procesie obsesyjnego rozmyślania nad pozornymi konceptami, jak Głębia i serce.”

„Mówiąc z punktu widzenia konsekwencji, perspektywa zapewniana przez pamięć jest z natury wąska.”

„Nawet w Głębi—najgłębszej części czyjegoś serca, gdzie wielu wierzy, że leży nic poza empiryczną, absolutną prawdą—nadal jesteśmy zdolni kłamać. Fascynujące, czyż nie?”

„Mianują to „błędem metapoznania”. Niektórzy mianują to również „nieświadomym uprzedzeniem”.”

„... Widzę. Twierdzisz, że opowieść, którą ci pokazałem, była po prostu fabrykacją.”

„... Rzeczywiście, nie podzieliłem się żadnymi perspektywami moich pracowników. Lecz i tak nie ma sposobu, by zweryfikować je. Czyż nie jest oczywiste, dlaczego?”

„Wszyscy oni pogrzebani są pod ziemią. Odebrano im nawet ostatnie słowa.”

... Zdołałem w końcu, przynajmniej w jakimś stopniu, zrozumieć, co Vergilius i Don Quixote mówili mi.

Choć w jego Zniekształconej formie nie zostało nic, co mianowalibyśmy ludzką „twarz”...

... zdaje się, że dostrzegłem chwilkę samotności w wyrazie twarzy Hohenheima.''',
"4584": '''„Zdaje się, że jest coś jeszcze, co chciałbyś mi powiedzieć.”

„Dobrze, pytaj śmiało. Jestem przygotowany odpowiedzieć na każde z twoich pytań.”

Czuję wzrok Hohenheima, przywierający do mnie.

Co powiedzieć tym razem?

Czego Hohenheim chce przed nami ukryć?''',
"4585": '''„Mam wrażenie, że udzieliłem ci całkiem wielu odpowiedzi... Lecz jest po prostu tyle ciekawości w twoich tykających odgłosach.”

„Może masz pewne zdatności do bycia badaczem, poza tymi Zarządcy.”

„Jednakże... nie na każde pytanie da się odpowiedzieć. To będzie moja ostatnia odpowiedź, jaką ci udzielę.”

Czuję jego wzrok na sobie.

Zadajmy mu ostatnie pytanie.''',
"4586": '''Wylądowaliśmy w ciemnej i parnej grocie, wypełnionej powietrzem tak stęchłym, że prawie przytłaczało.

Naprzód przez ciemność przebijał cienki promień światła, zdawał się prowadzić naszą drogę. Podążenie za nim doprowadziło nas do czterodrogowego rozwidlenia.

Stały, potężny podmuch wył przez jedną ze ścieżek. Inna była napełniona metalicznym posmakiem—zapachem krwi. Potem była ścieżka całkowicie cicha, a ostatnia rozbrzmiewała ostrym dźwiękiem miecza o miecz.

Którą ścieżkę wybrać?''',
"4587": "Wydarzenie Wyboru na Start Dungeonu Fabularnego",
"4588": "Ścieżka wyjąca wiatrem.",
"4589": '''„W-wao, wiatr jest tu... dość... silny...!”

Wiatr im dalej kroczyliśmy, tym bardziej dzikie robił się wir; gdy zbliżaliśmy się do końca przejścia, Grzesznicy z ledwością mogli otworzyć oczy i musieli osłaniać twarze ramionami.

Potem, znienacka... spokój zjawił się, wiatr osiadł, jakby przed chwilą nie bił nas prosto w twarz.

Kurz, który wiatr podrzucił, osiadł, odsłaniając szkarłatną linę byle jak rzuconą na podest układany z ułożonych kamieni.''',
"4590": "Ścieżka pachnąca krwią.",
"4591": '''„Zapach krwi... nasyca samo powietrze...”
„Ej, dziewczyno! Opanuj się, okej? Nie czekaj zbyt długo, żeby wziąć następną paczkę krwi, jeśli jej potrzebujesz.”
„... Ledwie to zdoła wstrząsnąć moją postawą.”

Lecz gdy kroczyliśmy przez przejście, zapach krwi robił się coraz bardziej przytłaczający, zaczynaliśmy się potykać od samej jego gęstości... Aż znienacka powietrze oddychało świeżą czystością.

Gdy odzyskiwaliśmy orientację, spostrzegłem podest z ułożonych kamieni przed nami.

Na nim leżała schludna walizka, wyglądająca na dobrze pielęgnowaną.''',
"4592": "Cicha ścieżka.",
"4593": '''Przejście było ciche, lecz to tylko potęgowało zadającą dreszcze grozę przenikającą jego ciszę.

Nerwowo Grzesznicy kroczyli przez przejście, w towarzystwie całkowitego braku dźwięku poza głębokim echem ich własnych kroków... aż dotarliśmy do tego, co wyglądało na podest ułożony z kamieni.

Na podestze leżało coś, z czym zdążyliśmy się już oswoić—puszka przeznaczona do inhalacji.''',
"4594": "Ścieżka głośna od dźwięku zderzających się mieczy.",
"4595": '''„Ilu ludzi w ogóle walczy tam przed nami...?”
„Musimy kroczyć ostrożnie, Zarządcu Wykonawczy. Może toczyć się walka.”

Grzesznicy wszyscy wyglądali na zaniepokojonych strasznym dźwiękiem metalu o metal; to był nieomylny dźwięk bitwy.

Staliśmy gotowi w zmartwionej ciszy, gdy dźwięki wojny robiły się głośniejsze i głośniejsze... aż nagle ucichły w ciszę.

Podest ułożony z kamieni zjawił się przed nami, choć nikt z nas nie wiedział, jak długo tam stał.

Na nim leżał czerwony dodatek, taki, jaki zawiesza się na dole rękojeści.''',
"4596": '''Zmierzając ulicami S Corp., natrafiamy na młodego człowieka tulącego klingę, z pustym wzrokiem błądzącym po niebie.

„... Ach.”

Najwyraźniej nas wychwycił—odwrócił głowę w naszą stronę, przymierzył nas wzrokiem, po czym opadł z powrotem tam, gdzie siedział.

„Przechodźcie obok. Nie zamierzam wam krzywdzić.”

Jego głos brzmi znajomo... lecz nie mogę przywołać, skąd go znam.

„Nie szukaj objawienia w przepływających chmurach, bo nie mają odpowiedzi.”

Kim wystrzelił nieoczekiwanie, gdy mieliśmy mijać mężczyznę tulącego klingę.
A, więc tamten człowiek musi być...

„... Czy mnie pan zna?”
„Czy trzeba cię znać, by dzielić się nieproszonymi radami? Ten nadgorliwy we mnie po prostu nie umie przejść obojętnie obok przegrywającej partii baduk.”

Mężczyzna rozszerzył oczy w krótkim zdziwieniu, po czym zaczął kontemplacyjnym głosem.

„Jest pan graczem wyższego <i>danu</i> niż ja—to widać; więc jeśli pozwolicie, prosiłbym o radę.”
„Wstyd mi moich dawnych posunięć, bo były niehonorowe i zasługuje je wyśmianie; toteż zacząłem się zastanawiać, czy nie byłbym bardziej użyteczny jako klinga do wynajęcia...”
„Aż pewnego dnia człowiek o nieskalanej uczciwości, sprawiedliwa dusza, odnalazł mnie i poprosił, bym służył za jego klingę. Lecz obawiam się, że my brud może splamić i jego dłonie.”
„Co pan powie? Czy pan doradzi, bym skusił się na tę okazję i zagrał tę figurę? Albo...”''',
"4597": "Twierdzimy, że jesteśmy strażnikami więzienia, śledzącymi więźnia.",
"4598": '''Ktoś z mieczem u pasa i workiem na ramieniu skoczył do snopka siana nieopodal nas.

Kilka chwil później mała grupa Ch'unokkunów, z pochodniami w dłoniach, wbiegła z tej samej strony, z której przybył mężczyzna.

„Ujrzeliśmy złoczyńcę, który pożądał skarbów Królestwa, uciekać w tę stronę. Oznajmijcie, jeśli ujrzeliście łacha!”

Ch'unokkunowie zaczęli podchodzić do cywilów i wypytywać ich o los złoczyńcy. Mimo że wszyscy widzieli, jak mężczyzna wskoczył w snop siana, wszyscy kręcą głowami i odmawiają wydania złoczyńcy.

Czy ukrywają go z jakiegoś powodu?

Wkrótce Ch'unokkunowie, przebyszy przez tłum, podeszli również do nas.

Co robimy?''',
"4599": "Mówimy, że nie wiemy, powoli odwracając wzrok w stronę snopka siana.",
"4600": '''„Hmmmmm...”

Gdy Ch'unokkunowie zaczęli otaczać snop siana, mężczyzna, który ukrywał się w nim, nagle wyskoczył z niego i pędem rzucił się w przeciwną stronę.

„T-to on!”

Ch'unokkunowie przez chwilę zamarli osłupiali, po czym ruszyli biegiem w stronę, w którą uciekł mężczyzna.

... Coś w tym, jak cywile obrzucali nas wzrokiem, dawało jasno do zrozumienia, że się im to nie spodobało.''',
"4601": "Wskazujemy im całkowicie inną stronę, twierdząc, że tam poszedł.",
"4602": "Test z Przewagą Dumy i Zazdrości — uzdrawia PŻ i Poczytalność wszystkich Tożsamości.",
"4603": '''Mężczyzna z mieczem zwisającym z pasa zmagał się ze starą kobietą, próbując odebrać noszone przez nią torby.

Wkrótce stało się jasne z ich sporu, że stara kobieta jest matką tego mężczyzny.

Choć wydawało się, że stara kobieta próbuje zganić syna, on odpowiedział szarpaniem się z nią i odmawiał puścić jej torby.

„Jeżeli nic nie zrobimy i będziemy patrzeć, ów mężczyzna na pewno skrzywdzi staruszkę...!”

Czy wtrącić się w tę sprawę?''',
"4605": "Zastraszamy mężczyznę z klingą i przeganiamy go.",
"4606": "Test z Przewagą Gniewu i Dumy — uzdrawia PŻ wszystkich Tożsamości.",
"4607": "Atakujemy mężczyznę z klingą i odrywamy go od matki.",
"4608": '''Pochłonięty zmaganiami z matką, mężczyzna nie spostrzegł naszego nadejścia—dopuścił do ciosu w plecy.

„Ach, z-zaraza...!”

Mężczyzna natychmiast zawrócił i zniknął w ciemnych zaułkach.

Podeszliśmy do starej kobiety z jej rzeczami, mając nadzieję, że przynajmniej zapewniamy jej spokój ducha...

„Więc wy <i>po cieliście mojego syna bronią?!</i> Co jest z wami nie tak?!”

... lecz musieliśmy zrobić krok w tył, gdy zaczęła z furią osypywać nas ciosami w plecy.

Próbowaliśmy wyjaśnić jej, że najlepszym sposobem na powstrzymanie go przed próbą szarpania się z nią było przestraszenie go, dawając mu lekką ranę ciała, lecz zdawało się, że stara kobieta skończyła nas słuchać.

Wróciliśmy na pierwotną drogę, starając się jak najlepiej, by przekleństwa starej kobiety nas nie dosięgły...''',
"4609": '''Chyba zarządzanie bezpieczeństwem jednostki izolacyjnej rozluźniało się.
Ardor Blossom Moth dryfuje leniwie wzdłuż korytarza, ciągnąc za sobą klaster jaskrawoczerwonych żarów i płomieni.

Wkrótce system ogłoszeń obiektu wybucha ostrzeżeniami o naruszeniu izolacji. Badacze wbiegają korytarzem, rwąc się, by zareagować.

Czy przyłaczymy się do tłumienia i pomożemy badaczom stłumić Anomalię, czy zostawimy im to i ruszymy w drogę?''',
"4610": "Przyłączamy się do tłumienia.",
"4611": "Test z Przewagą Gniewu. Sukces daje podarunek E.G.O Poparzenia.",
"4612": "Zostawiamy tłumienie badaczom.",
"4613": '''Uzbrojeni są po zęby w sprzęty E.G.O. Stłumienie Anomalii nie powinno stanowić dla nich większego zagrożenia.

Naglimy kroku i ruszajmy w dalszą drogę.''',
"4614": '''Fluorescencyjny, bijący odcień turkusowej barwy tańczy i faluje gdzieś w dół korytarza.

Niewytłumaczalny impuls, by iść ku światłu, pogrąża nas.

Lecz patrząc na badaczy rwących się ku niemu, jakby pociągnęła ich nieodparta przynęta, staje się jasne, że to dzieło Anomalii.

Czy powstrzymamy badaczy i pomożemy stłumić Anomalię, czy ominiemy, co może być pułapką przed nami, i ruszymy dalej?''',
"4615": "Test z Przewagą Ochłoty. Sukces daje podarunek E.G.O Rupture.",
"4616": "Unikamy pułapki.",
"4617": '''Anomalia, która wabi swą ofiarę światłem... może to oznaczać tylko Faelantern.

Próbowanie skonfrontowania z nią bez jasnego poczucia, gdzie się czai, byłoby niebezpiecznym zakładem.

Lepiej ominąć to miejsce i zachować naszą siłę bojową nienaruszoną.

... Naglimy kroku i ruszajmy dalej.''',
"4618": '''Po szkle jednostki izolacyjnej widzimy Shock Centipede.

„Ah, pośrodku badania jest, jak Shock Centipede staje się efektywnie „nieśmiertelny” na krótką chwilę tuż przed stłumieniem.”

„Zobaczcie, praca naukowa naszego zespołu skupia się na odkrywaniu potencjalnych źródeł energii, pozwalających na wysoce wydajne sprzęty ładujące.”

„Wierzę, że wszyscy jesteście świadomi nazwy podarunku E.G.O wydobywanego z tej Anomalii?”

... Co to było znowu?''',
"4620": "Wybierz poprawną odpowiedź, by zdobyć podarunek E.G.O Charge",
"4621": '''„Zgadza się! Ponadto bezpiecznie zatrzymują tymczasowe przeładowania, jest też praktycznie żadnej straty w wyjściu! To rzeczywiście najbardziej niezwykłe zjawisko...”

Badacz gawędził z radością szybkim tempem, po czym wyciągnął coś z szafki za nim.

„Niedawno wdrożyliśmy nowy mechanizm kalibrowania Ekstrakcji—wyprodukował całkiem niezwykłą formę podarunku E.G.O.”

„Może bylibyście gotowi wypróbować go? Och, docenilibyśmy też jakiekolwiek uwagi o jego działaniu...”''',
"4622": "Bateria Niestandardowego Użytku",
"4623": '''„.......”

„Sądziłem, że będziecie je pamiętać. Znaczy, korzystaliście z niego całkiem często...”

„Chyba potrzebujecie więcej sesji obserwacyjnych.”

Z długim, rozczarowanym westchnieniem badacz oddalił się od nas.''',
"4624": '''„Zobaczmy, co to powiada... „Wstęp Zabroniony”...?”

Właśnie minęliśmy ścianę wykrojoną nieuporządkowanymi, rozpaczliwymi literami, gdy kolejne drzwi ukazały się nam.

Drzwi były pokryte wgnieceniami, jakby coś masywnego wielokrotnie taranowało je brutalną siłą.

„Nadal... sądzicie, że moglibyśmy po prostu sforsować je siłą?”

„Nie, prąd wciąż płynie przez nie. Byłoby roztropniej otworzyć je właściwym środkiem i ustrzec się konsekwencji nieczułego obchodzenia.”

Panel czytnika kart przylega obok zdewastowanych drzwi.

Co robimy?''',
"4625": '''Otwieramy drzwi Kartą Autoryzacji Operacji.
<size=75%><color=#a16a3b>Wybór odblokowany z 'Kartą Autoryzacji Operacji'</color></size>''',
"4626": '''Metaliczny zgrzyt forsowania pokruszonych drzwi drapał nasze uszy, lecz ostatecznie wysiłek się opłacił.

Co nas przywitało, to widok pokoju pokrytego warstwami krwi, obsypanego kawałkami i śladami rozpaczliwej walki.

„... To zdaje się być karta pracownika.”

Przyjrzałem się małej plastikowej karcie, którą przyniósł Grzesznik.

Krew obeschła na karcie w takich grubych warstwach, że nie mogłem odczytać ani twarzy, ani imienia na niej wyrysowanego.

... Może najlepiej będzie przytrzymać ją sobie na razie.''',
"4627": "Forsujemy drzwi siłą.",
"4628": "Test z Przewagą Gniewu i Zazdrości. Sukces daje podarunek E.G.O bez atrybutu.",
"4629": '''Są ślady kogoś—lub <i>czegoś</i>—forsującego wejście do miejsca, które wyraźnie ostrzegało „Wstęp Zabroniony”.

Szczelina jest dalece za mała dla człowieka, by mógł się przez nią przeczołgać, lecz mały pies czy ptak zdołałby wślizgnąć się w nią z łatwością.

A jeśli to, co weszło przez tę szczelinę, jest Anomalią...

Wtedy to, co czeka w środku, jest prawdopodobnie widokiem, którego nie życzylibyśmy sobie zobaczyć ani choć wyobrazić w głowie.

Idąc dalej jest teraz najbezpieczniejszym wyborem.''',
"4630": '''Jesteśmy na punkcie startowym Dungeonu Głębin.

Znaleźliśmy się w pokoju, który wygląda na warsztat sprzętów E.G.O.

„Jeżeli w teście zdolności uzyskano poniżej 100% wskaźnika synchronizacji, weźcie stąd tylko jedno E.G.O.”

Groźny znak ostrzegawczy wita nas wszystkich, a te same słowa powtarzają się bez końca z głośnika.

Grzesznicy wszyscy ruszają, by się przyjrzeć, kuszeni znakiem, że możemy tu zabrać sprzęty E.G.O... lecz to, co tam znajdujemy, to podarunki E.G.O.

„Co? To nie są sprzęty E.G.O. To są... te podarunki albo coś, prawda?”

„Wygląda na to, że E.G.O manifestują się tu w kształcie podarunków E.G.O.”

„Hm. Nie możemy zabrać ich wszystkich?”

„To Dungeon Głębin. Ponieważ różni się od zwyczajnych Dungeonów Zwierciadlanych, wysoce zalecane jest, by trzymać się jego praw.

Co robimy?''',
"4631": "Bierzemy płonącą rękawicę.",
"4632": '''To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.

Bierzemy podarunek E.G.O „Zapalające Rękawice”.''',
"4633": "Bierzemy buty bojowe z kolczastymi dodatkami.",
"4634": '''To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.

Bierzemy podarunek E.G.O „Kolczaste Buty Bojowe”.''',
"4635": "Bierzemy spray czyszczący.",
"4636": '''To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.

Bierzemy podarunek E.G.O „Iluzoryczne Polowanie”.''',
"4637": '''Napotykamy grupę badaczy gorliwie przeglądających różne dokumenty.

Toczą debatę o dwa tematy: emocjach i płomieniu.

„Zwykłe płomienie nie zdają się bardzo krzywdzić Anomalii. Czemu więc to działa, dziwna sprawa...?”

„Być może większy stopień gniewliwych emocji otwiera przestrzeń, by żar ognia dosięgnął Anomalii i Zniekształconych, obu bytów nieznajomych.”

Museli spostrzec nas uważnie nasłuchujących ich rozmowy—jeden z nich podchodzi do nas z błyskiem w oczach.

„Czy ty jesteś „próbką”, która zgodziła się na ten eksperyment?”

„Jeśli tak, przymierz to.”

W dłoniach badacza było coś, co wyglądało jak zapałka zapłonowa... albo maszyna testująca jakiegoś rodzaju.''',
"4638": "Pomyliliście mnie z kimś innym.",
"4639": '''„Co? Nie jesteś próbką?”

„To czego diabła robisz tutaj? Wynoś się, natychmiast!”

Wyrzucono nas.''',
"4640": '''Kilku badaczy porusza się zajętym ruchem w gorączkowo wyglądającym laboratorium.

Czy coś uciekło, czy coś?

Gdy staliśmy tam osłupiając nad bałaganem, ktoś podszedł do Grzeszników.

„Odsuńcie się z drogi!”

„A-a właściwie, wiecie co? Idealny moment.”

„Zjedzcie to. No, nie mamy wiele czasu do terminu raportu badania klinicznego!”''',
"4641": "Test z Przewagą Ochłoty i Smutku. Sukces daje podarunek E.G.O Rupture.",
"4642": "Nie zjemy tego, nie wiedząc nawet, co to jest.",
"4643": '''„No to wynoście się z drogi!”

Badacz odepchnął nas na bok.''',
"4644": '''Wewnątrz jednostki izolacyjnej widzimy Ardor Blossom Moth.

Małe, karmazynowe cząstki płomienia otaczają ją jak aura.

Płonące skrzydła gasną na jedną chwilę, by w następnej wrzać z pełną siłą...

Nieustająca próba podpalenia wszystkiego wokół niej.

„Cóż za piękny okaz, ten Ardor Blossom Moth. Skończyliście obserwacje?”

„Niedawno nauczyliśmy się bardzo dużo o tej Anomalii.”

„Wciąż jest wiele nieznajomych, lecz i tak.”

„Nawiasem mówiąc, pytanie na gorąco. Jaki podarunek E.G.O można zdobyć z Ardor Blossom Moth?”''',
"4645": "Podwodny Kwiat",
"4646": "Wybierz poprawną odpowiedź, by zdobyć podarunek E.G.O Poparzenia",
"4647": '''„.......”

„Przypatrujcie się uważniej następnym razem.”

Badacz przeczkał obok nas.''',
"4649": '''„To była właśnie ta nazwa. Znacie Ardor Blossom Moth bardzo dobrze.”

„Lecz to nie wszystko. Niedawno zaczęła też wydawać te rzeczy.”

„Weźcie to ze sobą. Po prostu cieszę się, że spotkałem pokrewną duszę.”

Otrzymujecie płonący, migoczący płomień. Zdaje się pochodzić bezpośrednio od samej Ardor Blossom Moth.''',
"4650": '''Wewnątrz jednostki izolacyjnej widzimy Faelantern.

Wróżka o cyjanowym odcieniu leci ku powykręcanym, starożytnym gałęziom drzewa i mięko siada na jednej z nich.

Gałąź, na której siedzi wróżka, kołysze się, jakby kusiła nas, byśmy podeszli bliżej...

Jasne, niezliczone żółte oczy lśnią z cieni pod jej korzeniami.

„Cóż za piękny okaz, ten Faelantern. Skończyliście obserwacje?”

„Niedawno nauczyliśmy się bardzo dużo o tej Anomalii.”

„Wciąż jest wiele nieznajomych, lecz i tak.”

„Nawiasem mówiąc, pytanie na gorąco. Jaki podarunek E.G.O można zdobyć z Faelantern?”''',
"4652": "Wybierz poprawną odpowiedź, by zdobyć podarunek E.G.O Rupture",
"4653": '''„To była właśnie ta nazwa. Znacie Faelantern bardzo dobrze.”

„Lecz to nie wszystko. Niedawno zaczęła też wydawać te rzeczy.”

„Weźcie to ze sobą. Po prostu cieszę się, że spotkałem pokrewną duszę.”

Otrzymujecie kostną gałązkę. Zdaje się pochodzić bezpośrednio od samego Faelantern.''',
"4654": "Wklęśnięcie",
"4655": '''Na końcu tego korytarza grupa badaczy prowadzi dyskusję przed nienaturalnie ciemnym miejscem.

Spostrzegłszy naszą obecność, ich twarze jaśnieją, gdy podchodzą do nas.

„Bądźcie łaskawi, zbadacie dla nas ten teren przed nami?”

„Pomożemy z najlepszych naszych zdolności, jeżeli zaakceptujecie.”''',
"4656": '''Uzdrawia wszystkich sojuszników
Test z Przewagą Dumy i Zazdrości. Sukces daje podarunek E.G.O bez atrybutu.''',
"4657": '''„Dobrze, jeśli nie chcecie, to nic.”

„To my nie jesteśmy tymi, którzy tracą okazję do dobrego interesu.”

Badacze wszyscy odwrócili się bez chwili wahania.''',
"4658": '''Kilka nieuporządkowanych, rozpaczliwych liter wykrojonych jest w ścianie nożami.

Praktycznie czuję czyste przerażenie i desperację ich autorów z dzikich liter.

Przy bliższym przypatrzeniu głębokie znaki opowiadają opowieść napisaną w przerażeniu.

'Szturmuja nas potwory slysze ich oddech zblizaja sie i zaraz nas wszystkich zabija'

'Ratujcie prosze kogokolwiek cokolwiek ratujcie nie chce umrzec'

'Strach pędzi ludzi do szaleństwa. Potwory są blisko, czuję dudnienie ich kroków. Właśnie nadchodzą…'

Pośrodku widać niedokończone zdania.

Śmierć wykroiła głębokie znaki pomiędzy nimi.''',
"4659": '''Z rozglądania się w tym miejscu nic dobrego nie może wyniknąć. To nie będzie dobre dla Grzeszników.

Postanowiliśmy szybko oddalić się od tego miejsca.''',
}

lines = [l for l in SRC.read_text(encoding="utf-8").splitlines() if l.strip()]
expected = {}
en_by_seq = {}
for l in lines:
    seq, rest = l.split("||", 1)
    expected[seq.strip()] = rest
    en_by_seq[seq.strip()] = rest.rsplit("|", 1)[1]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_47.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
