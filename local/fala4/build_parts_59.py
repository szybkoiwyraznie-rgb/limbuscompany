# -*- coding: utf-8 -*-
# fala4 parts_59: Announcer 5716-5811 (tl_input_59; Kira_46 5716-5725, LCDAengdu_90004
# 5726-5736, LCE_45 5737-5768, LaMancha_22 5769-5797, Leiheng_40 5798-5811).
# Kanon: Dungeon Zwierciadlany; Kapłan; Dulcinea/Barber/hemobar/Moses/Alyssa EN 1:1;
# Bloodfiends/Abnos/Distortion/E.G.O/LCB-LCA-LCD-LCE EN 1:1; 개체→Anomalia; 관리자→Kierownik;
# Ordeal→Próba; Parade→Parada; Kira slang (crit/game over/comeback/OG/OP); LCDAengdu
# archaiczny seonbae-narrator; LCE = dwaj badacze + Szef („- ” per EN); LaMancha parada
# wielogłos („- ”); Leiheng lekka gwarowa stylizacja (*puff*/*sigh* EN 1:1).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_59.json"
LO, HI = 5716, 5811

RAW = {
"5716": "Zaprzestańcie... co to za kręcenie się...? O stwore! To musi być ten najobłędszy mech twardego wyczyścienia, o którym mówiła instrukcja!",
"5717": '''... Czyli jak to zrobię, oddacie moje komiksy? Lepiej dotrzymajcie słowa, jeśli chcecie zachować te okulary!
Dobrze, zawieźcie mnie tam. Chyba oglądanie testów bojowych będzie ciekawsze niż siedzenie w celi bez niczego.''',
"5718": "Oooooh~ No nieźle.",
"5719": "On ma być <i>badaczem</i>? Łajno z tego! Nie, zaczekaj — to nie jakiś były Fixer-rookie? Ech, szkoda, bruh... Mówię tylko, że... Mogliby robić tu dużo więcej...",
"5720": "Yeahhh! O cudach... To było bajerskie jak diabli! ... O, no dalej, ludzie! Nie dostanę popcornu? Przy takim widowisku?",
"5721": "O, to jest <i>tak</i> overpowered! Są takie rzeczy w samym absolutnym dominowaniu w walce, prawda? Oczywiście, że się znudzi co jakiś czas, ale trzeba przyznać — jest w tym starym kliszu coś, co po prostu wciąga!",
"5722": "O stwore, czy to crit?! Bruh... to jest jak game over, bruh. Wyciągnijcie go stamtąd, póki możecie, i zostawcie furtkę na niespodziewany comeback w sequelu. Wiecie, jak to ze śmierciami offscreen — nie są prawdziwymi śmierciami.",
"5723": "Yo... To jakaś magia pikseli do diabła... Tsk... Hej, wciąż czekam na power up w ostatniej chwili i odwrócenie losu, nie zawiedźcie mnie! Ugh, nie możecie jeszcze rzucać ręcznika, nie mam dziś nic w planach... Postarajcie się mocniej, albo oddajcie mi mój telewizor!",
"5724": "Czyli jednak macie <i>coś</i> przygotowanego, co? Sto pierwszy zestaw E.G.O, który zupełnie nie istnieje, albo jednorazowe ult z gigantycznego złamania limitera? Dobra, powiedzcie, że macie przynajmniej prototypowe OG E.G.O albo transformację przy krytycznym HP.",
"5725": "Minął czas na comebacki, bracia... Uderzacie w żelazo, póki lodowate, wiecie? To krzyczy: losowi statyści biorą się w garść miłością i przyjaźnią 8 kadrów przed final bossem, który ich no diffuje!",
"5726": "Fioletowy puls... Oni staną się tym bardziej zuchwali.",
"5727": "Blask wzmacniającego tuszu, malowanego pod ich skórą, jaśnieje z każdego uderzenia, które zadacie...",
"5728": "Moi seonbae doznali ich już przedtem; w momentach wielkiej wagi powierzcie im straż nad waszymi ślepymi stronami.",
"5729": "Oddech Pani Moses będzie kluczem, którym przemóc tę próbę... Ona musi być chroniona za wszelką cenę!",
"5730": "„Warstwa została zdjęta... Być może to uczyni klingę śmiertelniejszą.”",
"5731": "Drgający zawieruch ognia wzdłuż broni... Strzeżcie się jej żarzącego gorąca!",
"5732": "... Istotnie — była to żadna tęga broń, lecz ostra. Świadkami jesteśmy prawdziwej formy... miecza.",
"5733": "Wasze ofiary chwieją się od harpuna! Teraz jest wasz moment...!",
"5734": "Tym samym nastał moment rozstrzygający. W przepaści zaprzątniętych umysłów uderzy ich nieustający szturm...",
"5735": "Córka tamtego człowieka także przygotowuje coś... Niech czujność prowadzi wasze zmysły, i rozważajcie starannie.",
"5736": "Klinga córki także czerwienieje...!",
"5737": '''„- Gdyby tylko nowi zatrudnieni robili swoją robotę tak dobrze jak oni.
„- Marzenia na niby. Abnormality jak i Distortion mają po tyle reguł zarządczych i odporności do zapamiętania.''',
"5738": '''„- Chyba ta Anomalia nie wytrzyma już długo.
„- Naturalnie. Kierownik wybrał najbardziej skuteczny środek ataku dla tej sytuacji — to oczywisty rezultat.''',
"5739": '''„- Odczyty wyglądają solidnie. Test powinien zakończyć się gładko i czysto, zgodnie z przewidywaniem.
„- Cóż, patrząc na wydarzenia, które dotąd przetrwali, byłoby to już dość anomalne, gdyby mieli kłopotać się z próbą bojową tego podstawowego poziomu.''',
"5740": '''„- To... jest dość intrygujące. Zmienne stanowczo niekorzystne, a mimo to zdają się zbliżać do rozwiązania.
„- No cóż? Teraz już widać, jaką zasadą kieruje się Kierownik przy dowodzeniu zespołem, prawda?''',
"5741": '''„- Może najlepiej priorytetowo osłonić wyłączonych z akcji Grzeszników, jeśli nie macie strategii.
„- A co, jeśli <i>to</i> jest ich strategia?
„- No, cóż, cóż. Może da nam to po teście okazję, by udokumentować liczne wyrazy bólu na twarzy Kierownika.''',
"5742": '''„- Grzesznik został zabity.
„- Nie podważam waszych możliwości, ale próbuje się nie obojętnieć. Chociaż... biorąc pod uwagę poziom bodźców bólu, wątpię, by obojętnieć przyszło łatwo.''',
"5743": '''„- Zostaliście wzmocnieni przez czynniki zewnętrzne, lecz nie trzeba się tym straszyć.
„- Postarajcie się pomyśleć o potencjalnych drogach wykorzystania tej szansy.''',
"5744": '''„- Ogólne parametry umiejętności Grzeszników spadły.
„- Chyba niezbyt dobrym pomysłem jest pozwalać, by ten efekt ciągnął się zbyt długo.''',
"5745": '''„- Czyż to nie było dla nich zbyt trudne? Może obniżymy poziom trudności o odrobinę...
„- Hm. Nie, nie trzeba. Jesteśmy pewni, że ta potyczka nauczyła ich cennych lekcji. Zróbmy krótką przerwę, a potem niech spróbują jeszcze raz.''',
"5746": '''„- Ile to już zwycięstw?
„- 17 zwycięstw. Widzę — szansa sukcesu rośnie znacząco, gdy Kierownik trzyma sterownicę.''',
"5747": '''„- Otrzymaliśmy raporty o wszystkim, co dotąd przeżyliście. Przeczytałem też dzienniki obserwacji.
„- Wszyscy tu gorąco pragnęli zobaczyć, jacy to ludzie. Osoby stawiające działanie przed teorią robią się w dzisiejszych czasach rzadkością, w końcu.''',
"5748": '''„- Za dużo testów bojowych? No, to dlatego, że...
„- Raporty sugerowały wysoki poziom zainteresowania tymi «Dungeonami Zwierciadlanymi», więc zaprojektowałem testy na bazie podobnych doświadczeń.
„- To jak mówić, że lubimy pracę po godzinach, tylko dlatego, że ciągle ją wykonujemy, Szefie...''',
"5749": '''„- Szefie. Powinniśmy przechodzić do następnego punktu planu, bo ryzykujemy, że zabraknie nam czasu.
„- Hm. Już? Godzina zdaje się wymknąć moim rachubom. Kierowniku, czas nam przyznany zdaje się robić dość rzadkim. Proszę kontynuować ekspedycję.''',
"5750": '''„- Nie tak wielki błąd. Czy pozwolimy mu przejść?
„- Czemu nie. Oczywiście, że nie możemy oczekiwać zbyt wiele precyzji od zwyczajnych umysłów.
„- Uh-hu... Jasne.''',
"5751": '''„- Co za kreatywne użycie tej zdolności. Najbardziej fascynujące.
„- Szefie, jestem prawie pewien, że to był błąd...
„- Jestem świadomy. Fascynacja nie zawsze oznacza pochwałę.''',
"5752": '''„- Eh... Zaczynamy od nowa?
„- Nie, proszę kontynuować na razie. Niektóre dane da się pozyskać tylko w warunkach niekorzystnych.''',
"5753": '''„- Zważywszy na typowe wzorce rozkazów Kierownika, teraz będą z większą agresją celować w nieruchomy cel.
„- Nie—popatrzcie na tę sekcję. Dane mówią, że gdy mają odrobinę luzu, przerzucają uwagę na inny cel...
„- Haha... Prosimy nie zwracać na nas uwagi i skupić się na teście, LCB.''',
"5754": '''„- Naprawdę kopnęliście temu w tyłek.
„- Integralność strukturalna Anomalii wyraźnie spadła.''',
"5755": "Czy zidentyfikowaliście tę część jako potencjalne źródło ryzyka? Chciałbym usłyszeć, co weszło w waszą decyzję, by ją usunąć.",
"5756": '''„- Stan Anomalii musiał się trochę zmienić. Gdy tylko wychwycicie zmianę, powiedzcie nam— znaczy, zapiszcie to na papierze.
„- Nie zapomnijcie również zarejestrować tykania Kierownika. Będziemy analizować fale i dopasowywać je do sytuacji, w których występują.''',
"5757": '''„- Osłabianie wroga to przyzwoita taktyka. Adekwatna robota.
„- «Adekwatna» od naszego szefa? To ogromna pochwała.''',
"5758": '''„- Nienawidzę Abnos i Distortion, które to robią.
„- A jednak to właśnie ten typ staje się dużo łatwiejszy do opanowania, gdy nazbiera się dostatek danych. Osobiście uważam je za łatwiejsze niż Anomalie reagujące wyłącznie na przytłaczającą siłę łoma.''',
"5759": '''„- Letnia odpowiedź na taką grozę byłaby wysiłkiem bezowocnym.
„- Nie czujcie się zmuszeni hamować się z używaniem E.G.O. Ściany laboratorium to wytrzymają.''',
"5760": '''„- Departament LCB wkrótce przybędzie. Wierzę, że przygotowania stoją na porządku?
„- Tak, Szefie. Ponad 100 procesów przeglądu, w tym 27 różnych testów bojowych, czeka gotowych.
„- Haha... Obciążenie zmalałoby o połowę, gdybyśmy tylko nie odkładali...''',
"5761": '''„- Tłumienie Anomalii zakończone. Trochę inne niż metoda zwykła z podręcznika, ale niezły rezultat, nie sądzicie?
„- Zapiszmy metodę i odtwórzmy ją potem sami.''',
"5762": '''„- Ładne ruchy. Zastanawiam się, czy pożyczone od Persony?
„- Inne możliwości to powrót własnej biegłości Grzesznika albo pozytywny wpływ rozkazów Kierownika na ich zdolności.
„- Zostawmy to na później i wróćmy do tego przy analizie.''',
"5763": '''„- Ekstrapolowane wyjście obrażeń przekracza wszystkie projekcje.
„- Hm. Nie jestem pewien, czy mamy w ogóle jakieś indeksy porównawcze dla tych danych. Prześlij mi pośpiesznie wszystkie podobne zapisy testów.''',
"5764": '''„- Ekstrapolowane liczby przewyższają nawet te Alyssy, gdy podniosła swoje Attunement do 93%.
„- W odróżnieniu od wartości odstających ekstrapolowanych z LCA i LCD, te liczby zdają się naprawdę użyteczne. To dobre dane.''',
"5765": '''„- Hę, nie spodziewałem się, że ta bitwa potoczy się tak. Cierpią znacznie większe straty, niż przewidywano.
„- Musiała zajść potknięcie w dowodzeniu.''',
"5766": '''„- Jak to się stało? Dowolny wybór Persony? Nieprzewidziane zmienne w trakcie bitwy?
„- Najprawdopodobniej kombinacja wielu, jak to bywa z takimi porażkami. Ufam, że Kierownik będzie uważniejszy przy następnej próbie.''',
"5767": '''„- Łączna stopa obrażeń przekroczyła próg 70%.
„- Według norm LCE to oznacza przerwanie testu. Jak postępujemy, Szefie?''',
"5768": '''„- Hm... Nie powinno być problemów — ma przy sobie Kierownika. Kontynuujcie test.
„- Posłuchaliście go. Przycisk «przerwij» jest tamże, na ścianie, gdyby bitwa okazała się dla was zbyt wielka.''',
"5769": '''„- Hę? Czy to butelka wody?
„- H-hey, d-dzieciaczku! Butelki wody są zakazane wewnątrz naszych atrakcji— WAAAAAH!!!''',
"5770": '''„- Widzę, że osiągnęliście zrozumienie.
„- Perfekcyjnie! Bloodfiends w kapeluszach są słabe na piankowe miecze!''',
"5771": '''„- Czyż moja Parada nie jest znacznie przyjemniejsza od tej fizycznie wyczerpującej atrakcji?
„- Zauważyłem, że ludzie jak i Bloodfiends lubią od czasu do czasu swawolić i ruszać swoje ciała.''',
"5772": '''„- O nie! Tam wasz przyjaciel jest w niebezpieczeństwie!
„- Fixer wart swojego imienia nie porzuca tak lekko swego towarzysza. Ojciec wielokroć pouczał nas o tej lekcji.''',
"5773": '''„- ... Gość padł. Proszę przetransportować ich do ambulatorium.
„- No weźcie... Chłopcy, dziewczyny! Mówiłem wam, żebyście ich oszczędzali!''',
"5774": '''„- Ta-da! Przygotowałam dla was wszystkich prezent-niespodziankę!
„- Aha... ubranie własnego projektu.
„- Włóżcie moje stroje fashionisty i ruszajcie korzystać z atrakcji!''',
"5775": '''„- Ah, straszna próba odwiedzi wkrótce naszych drogich gości...
„- Hej, Kapłanie... to nie jest żadna «Próba». To czas karny! Uciekajcie przed pistoletami na wodę, ile sił, albo złapie was piłka spadająca z sufitu!''',
"5776": '''„- Czy mamy też iść im pomóc, Pani Dulcineo?
„- Nie, nie zniosę upokorzenia, by pozwolić im bić mnie tymi kijami.
„- Ooh... prawdziwie stanowisko najrozumniejsze.''',
"5777": '''„- ... Trochę osobliwe, by mieć tu atrakcję polującą na Bloodfiends.
„- To tylko pokaz miłosierdzia i pojemności Ojca.
„- Czyżbyśmy mieli zmienić jej nazwę na «Ojcowski Miłosierny Popis Jego Zdolności do Tolerancji»?
„- ... Jak głupio.''',
"5778": '''„- Tyk-tak! Czas ucieka, wszyscy! Naprzód, pchnąć!
„- A jednak radzę nie spieszyć się zbyt bardzo.''',
"5779": '''„- Nastała godzina, by odgonić nadciągających Bloodfiends czosnkiem.
„- Bezczelność. Czy którykolwiek z nas naprawdę boi się czosnku?''',
"5780": '''„- Ojej! Tamto uderzenie kompletnie minęło się!
„- Może spróbujecie innej broni, która lepiej pasuje do okazji? Przy wejściu.''',
"5781": '''„- No cóż. To koniec gry.
„- Moje, Pani Dulcinea! Dzieci słuchają! Nie wolno tak mówić, wasza łaskawość!''',
"5782": '''„- FEVER TIME! Przywalcie tym nieprzytomnym Bloodfiends tam, by zdobyć DODATKOWE punkty!
„- O Barberze... tak flirciarskie wykręcanie się od reguł nie może służyć zdrowiu gry.
„- Tak jest zabawniej, nie martwcie się!''',
"5783": '''„- Punkty bonusowe za trafienie w naklejkę na ramieniu.
„- Prosimy, prosimy pamiętać, by odebrać waszą specjalną nagrodę przy wyjściu.''',
"5784": '''„- Specjalną nagrodą jest... darmowe wejście do Haunted: Bloody Mary.
„- Teraz możecie doświadczyć spoooookiego Haunted: Bloody Mary, nie płacąc paczką krwi! Prosimy dobrze się bawić!''',
"5785": '''„- Ah... chyba smakowali im hemobary. Odgrywają gniewne Bloodfiends zadowalająco.
„- Oni naprawdę są zli.
„- Hę? Naprawdę...?
„- Cóż, hemobary są obrzydliwe.''',
"5786": "Na wszystkie— widzieliście to? C-czyżeś oblali się wodą! ... Gdzie podziali wszyscy? P-Pani Dulcineo, nie zostawiajcie mnieee!!!",
"5787": '''„- ... Czyż to pytanie nie jest odrobinę za trudne?
„- Ojciec podniósł poziom trudności pytań, by atrakcja była przyjemna także dla dorosłych.
„- Haaah...''',
"5788": '''„- Bloodfiends przygotowują przerażający szturm.
„- O nie! Kto, jeśli nie nasi najmilszi goście, powstrzyma ten wielki, straszliwy atak?''',
"5789": '''„- Wiem, że dzieciaczki czekały na ten moment~!
„- ... «Dziś Jestem Fixerem Tutajszej Strefy» czas.
„- Atrakcja zaraz się rozpocznie. Prosimy wejść w porządku.''',
"5790": '''„- Hej, wy tam! Zejdź ze sceny, jeśli jesteś martwy!
„- Jeśli jesteście ranni, prosimy odwiedzić ambulatorium albo odebrać hemobar.
„- No, więc! Następna fala Bloodfiends, wejście ze sceny po lewej!''',
"5791": '''„- Co za występ! Psst, Kapłanie. Czemu oni wszyscy padają jak w dwa uderzenia?
„- Kolejny świetny Fixer! ... Chyba że był jakiś wypadek na scenie.
„- ... Skoro mają padać tak niepozornie, to niech lepiej idą się prześpią.''',
"5792": '''„- T-to może było za mocn—
„- Co za swing! Słyszycie, jak wasz stres odlatuje w dal?!''',
"5793": '''„- Pani Dulcineo, czyżby tamten Bloodfiend, który musiał pójść wcześniej do ambulatorium, czuł się dobrze?
„- Ma lekki siniak, ale będzie okej. ... Czy to metalowy kij?
„- ... Oczywiście, że nie, moja pani! To piankowy kij!''',
"5794": '''„- Jeśli czujecie się zmęczeni, śmiało idźcie odpocząć.
„- Prosimy zapytać jednego z uprzejmych Bloodfiends o drogę wyjścia~''',
"5795": '''„- Wyjście z tyłu po lewej! I powrót z tyłu po lewej!
„- T-to narracja z wejścia. Tutaj jest «wyjście z przodu po prawej»...''',
"5796": '''„- No no! Timer wciąż tyka! Tylko nie mówcie, że jesteście już wykończeni!
„- Jeśli jesteście duchowo zmęczeni, nie wahajcie się mnie odwiedzić.''',
"5797": '''„- Popatrzcie na nich, chwiejących się z boku na bok tak niezdarnie.
„- Ja przypuszczam, że to mogłoby być kolejnym sposobem na cieszenie się tym—
„- Nie zmywajcie im. Ja nie dostrzegam w tym nic, co choćby z daleka byłoby rozrywką.''',
"5798": "No dobra, dobra... Teraz wasze. Z jednego rzutka jasne, co wypada dać, nie?",
"5799": "No i o to chodziło. Trzeba dać właściwe narzędzie do roboty. Nie było przecie trudne, co?",
"5800": "*puff* Aha, waszym zdaniem to nie przez rękę, jak wyjdę na papierosa? Mniemam, że dadzą sobie radę, jak nie będę wisiał im nad głowami.",
"5801": '''Patrzcie-że, niet ma nic, co by mi się bardziej podobało niż ten oszalały wzrok w okach gościa, jak ma umrzeć. To ten rodzaj morderczej obsesji, co ją naprawdę cenię, rozumiecie?
Mnie to pasuje! Pójdźmy aż do końca i zobaczmy, kto się utrzyma!''',
"5802": "Ech... co ten niezdarny bałwan wyprawia? Pomóżcie mu, chłopcy. Albo... zetnijcie go, jak nic z niego nie będzie.",
"5803": "Hoo... Niet tracicie teraz głów, ludzie. Co ja mogę? Mówiłem im w kółko, a tamci sobie dali się tak rzezać. No cóż, teraz chodzi o resztę z was!",
"5804": "Co? Ktoś strzelił wam prosto przez łba, czy co? Czemu się uśmiechacie, jakby osioł chrupał ciernie?",
"5805": "Serio wzdychacie, jak zasięgam wam zaszczytu słuchania mnie? Dajcie spokój... niet zapominajmy o manierach w żarze bitwy... wiecie, o co mi?",
"5806": "Czasem, jak wylądujesz w łajennym potoku bez wiosła, to znaczy śmierć, i... niet wiele można na to poradzić. Zapytajcie ich, czy oszczędzą wam życie, a jak powiedzą «nie», to pora się poddać. Tak trwać przy życiu to już trochę nie w smak, no nie?",
"5807": "Chłopcy, wybiliście się tam na zabawę? No to zbierajmy się w mig i do domu! Dobra robota dzisiaj, ludzie!",
"5808": "No, popatrzmy... gotowi powalić niektóre łby? Ech, niet siedźcie tam i gapcie się na nich! Mniemam, że ściąłbym ich wszystkich w trzy albo tak cięcia.",
"5809": "*puff* Mam nadzieję, że tamci ludzie zamierzają dać nam dobry czas! Nie przyszłoby im do głowy rozczarować nas wysyłając słabeuszki, gdyby mieli jakiś rozum. Nie sądzicie?",
"5810": "To jedna potężnie cienka lina, po której chodzicie... Mały ślizg pośle was wrzeszczeć w wąwozy.",
"5811": "Czy wy próbujecie... zagasić ogień, wlewając <i>oliwę</i>? Po prostu hwa—*sigh* Wiecie co? Niet mam nic. Błogosławieństwa waszym sercom—już nawet nie obchodzi mnie to.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ann = [r for r in entries if r["fam"] == "Announcer"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ann:
    s = str(r["seq"])
    if LO <= int(s) <= HI and s not in pool:
        expected[s] = r["en"]
        en_by_seq[s] = r["en"]
        kr_by_seq[s] = r["kr"]
        addrs_by_seq[s] = r["addrs"]

keys = set(RAW.keys())
if keys != set(expected.keys()):
    missing = sorted(set(expected) - keys, key=int)
    extra = sorted(keys - set(expected), key=int)
    sys.exit(f"MISMATCH: missing={missing[:10]} extra={extra[:10]} (raw={len(RAW)} exp={len(expected)})")

parts = {k: v.replace("\n", "\\n") for k, v in RAW.items()}

def toks(s):
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|</size>|\{\w+\}|\[\d+\]|%|「|」", s))

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.package_views import compute_limit, encode_view_text, visible_len
from tools.localize import field_name

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if v.count("\\n") != en_by_seq[k].count("\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(10))} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")
    pl_raw = v
    lim = min(compute_limit(field_name(a), encode_view_text(kr_by_seq[k]), encode_view_text(en_by_seq[k])) for lf, a in addrs_by_seq[k])
    if visible_len(pl_raw) > lim:
        sys.exit(f"LEN {k}: {visible_len(pl_raw)} > {lim}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_59.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
