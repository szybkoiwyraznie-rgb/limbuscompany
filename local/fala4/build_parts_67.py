# -*- coding: utf-8 -*-
# fala4 parts_67: Announcer 6485-6580 (tl_input_67; Tiphereth_33 6485-6503,
# ValencinaLucio_52 6504-6535, Vergilius_28 6536-6577, Walpu10_90008 6578-6580).
# Kanon: Tiphereth_33 duet — Tiphereth (szorstka, fem) + drugi głos (łagodny): cel
# tłumienia, Licznik Qliphoth, Górne Sephirot/Sephirot EN 1:1, Trzecie Ostrzeżenie,
# Syndrom Górnych Warstw, Zespół Dyscyplinarny, Pole Interferencji Qliphoth,
# Centralny Zespół Dowodzenia, Regenerator, Kapitan, Abnormality EN 1:1;
# ValencinaLucio_52 — Valencina (wulgarna matriarcha, fem: wiedziałam/uczyłam/
# kazałabym) + Lucio (formalny „Mistrzyni”): Famiglia Bognatelli/Consigliere/
# Soldato/Old Parr/Yoshihide EN 1:1, „Podręcznik” (Textbook), *puff*/*hic*/*scoff* 1:1;
# Vergilius_28 — chłodny formalny: Dante/Kierownik, Grzesznik #N, Identity/E.G.O EN 1:1,
# Pani Faust, „Dantehhh” 1:1, porucniczko, Executive Manager EN 1:1; Walpu10 — łagodny.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_67.json"
LO, HI = 6485, 6580

RAW = {
"6485": '''„- Czy w ogóle trzymacie otwarte oczy? Nie złapaliście „Syndromu Górnych Warstw” albo coś?
„- Wszystko w porządku. Teraz już wiecie, że ten typ wymaga innego rodzaju ataku.
„- ... Haah. Tylko spróbujcie jeszcze raz popełnić ten sam błąd.''',
"6486": '''„- To... nie zdaje się być właściwym podejściem.
„- Nie, Tiphereth. Pomyślcie. Może celowali celowo w część, która jest na to odporna. No bo jaki debil robiłby coś takiego?''',
"6487": '''„- ... Coś czułam. Obijaliście się, jak tylko oderwałam wzrok, prawda?
„- Trzecie Ostrzeżenie wkrótce zabrzmi. Odwrócenie tego może być trochę... trudne.
„- Byłam głupia, że zaufałam...
„- Nie słuchajcie Tiphereth. Uciekajcie pod ziemię. Mhm, tak trzeba.''',
"6488": "Świetnie. To ułatwi nam tłumienie tej jednostki. Tylko spróbujcie wykonać coś głupiego, jak zmarnowanie tej okazji, dobrze?",
"6489": '''„- Pocięli ją na dwa kawałki. Nie powinna już tak łatwo się poruszać.
„- My też jesteśmy dwoma kawałkami, ale nie mamy żadnego problemu z poruszaniem. Prawda?
„- Prawda. Powiedzmy po prostu, że jesteśmy wyjątkami od reguły.''',
"6490": '''„- Cel tłumienia, który zniszczyliście, wciąż nie odzyskuje formy.
„- Czemu mówisz o tym, jakby to była zła rzecz, Tiphereth?
„- To nie jest zła rzecz. Po prostu mówię im, co się dzieje.''',
"6491": '''„- Co...? Czy jakaś Abnormality się uwolniła? Cel tłumienia stał się silniejszy.
„- Nie mamy dostępu do takich informacji. Zapytam pozostałych Sephirot.''',
"6492": '''„- Hm...? Czy wystrzelił pocisk?
„- Zespół Dyscyplinarny ostatnio badał technologię zwaną Polem Interferencji Qliphoth.
„- To od tego taki efekt...? Cóż, cokolwiek to było, zrobiło robotę.''',
"6493": "Ah... to właściwie wygląda dość skomplikowanie. Będę szczera: to dla mnie też trochę trudne. Zrozumiem, jeśli nie damy rady.",
"6494": '''„- Mówi Tiphereth. Za chwilę uderzy coś potwornie potężnego.
„- Powinniście zminimalizować straty, o ile wczytaliście się w cel tłumienia.''',
"6495": '''„- Hej. Jestem Tiphereth!
„- Miło cię poznać. Ja też jestem Tiphereth.
„- Tylko spróbuj się obijać — skupcie się na tłumieniu.
„- Oczywiście, że dacie radę.''',
"6496": '''„- Jedna przeszkoda za nami. Radzicie sobie dobrze, tak jak myślałem.
„- Słyszeliście, prawda? To wasza dzienna racja komplementów. Poza tym walka jeszcze się nie skończyła.''',
"6497": '''„- Kilka celów tłumienia zostało ściągniętych.
„- Ooh... Muszę przyznać, że to była dobrze wykonana robota.
„- Wygląda, że idzie dobrze. Ale cóż za ulga.
„- Chociaż to minimum, by ktoś chcecy dowodzić rozległym Centralnym Zespołem Dowodzenia.''',
"6498": "Imponująca skuteczność tłumienia. Zdaje mi się, że to mogło ustanowić rekord.",
"6499": '''„- Co to za liczby...?
„- Liczba obrażeń, którą jeden z pracowników zadał celowi tłumienia jednym ciosem.
„- Zaraz, serio? Czemu nie mianowano tego pracownika na Kapitana?''',
"6500": '''„- Otrząśnij się! Jeden z pracowników prawie nie żyje!
„- Zajmijmy się tym, zanim wymknie się spod kontroli.''',
"6501": '''„- Dobra, zrozumiano. ... Tiphereth, Regenerator uzyskał zgodę na użycie.
„- Tak, jasne. Dobrze, zaprowadźcie tego pracownika do lobby z Regeneratorem. Szybko!''',
"6502": '''„- Oszalałeś? Popatrz na waszych pracowników — co to za rozkazy im wydawałeś?
„- Uważam, że to zły pomysł, by wciąż wystawiać pracowników na ciągłe niebezpieczeństwo.''',
"6503": '''„- Sigh... cóż poradzić? Przecież nie możecie im teraz rozkazać wycofać się.
„- Poszukajmy sposobu na zminimalizowanie strat, zanim skończymy tłumienie.''',
"6504": "Ha! Pomysłowe.",
"6505": "Godna podziwu precyzja.",
"6506": '''„- *puff* To jest kurwa nudne. *hic* Resztę ogarnij, Lucio. Obudź mnie, jak skończą.
„- ... Tak, Mistrzyni.''',
"6507": '''„- Zdołali odwrócić bieg bitwy, Mistrzyni.
„- Haha... Wiedziałam, że wy zjebane niedojdy nie jesteście zupełnie bezużyteczne... Naprawdę muszę was za każdym razem poganiać kopniakiem w tyłek?''',
"6508": "... Forma jest rozbita.",
"6509": "Żałosna słabota.",
"6510": "Dzisiejsze dzieciaki to mięczaki... Nie mają ani krzty dumy. Popatrzcie na nich — całymi dniami czekają na łaski, bez motywacji, by samemu na nie zarobić.",
"6511": '''„- *hic* Czym to chuja się obmazali? Obrzydliwe.
„- To powinno stłumić ich ruchy.''',
"6512": '''„- Nawet w porażce to doświadczenie posłuży jako pokarm dla wzrostu.
„- *puff* Pokarm, chuj z nim. Raczej cuchnący worek gnijącego nawozu.''',
"6513": '''„- ... Dobrze zawalczyliście.
„- Polowanie dobiega końca. Idę przodem—jak skończycie, wynoście się na chla.''',
"6514": '''„- *puff* Przynieś kieliszek, Lucio.
„- ... Czy ja też mam pić, Mistrzyni?
„- Mam siedzieć i patrzeć na tych żenujących nieudaczników <i>i</i> pić samotnie jak jakaś żałosna sterta gówna?!
„- Najpokorniejsze przeprosiny, Mistrzyni. Oczywiście, że nie. Zaraz wrócę.''',
"6515": '''„- Obserwowanie tej bitwy było z pewnością oświecające.
„- Oświecające...? A kim ty jesteś, kurwa ślepy? Nie masz <i>gówna</i> do nauczenia się od tych amatorskich nieudaczników, Lucio. Ani nie miałbyś, gdybyś trzymał się moich instrukcji, jak ci kazałam.
„- ... Przeprosiny, Mistrzyni.''',
"6516": '''„- Cts, już pusto?
„- Pozwól, że przyniosę Mistrzyni dokładkę.
„- Odpuść. I tak są już zjebani.''',
"6517": '''„- Bezmózgie chuje.
„- Spróbujcie zidentyfikować słabe punkty zdobyczy na nowo.''',
"6518": "Czy oni są kurwa tępi czy co?",
"6519": '''„- Kolejni żółtodzioby, którzy nie skosztowali Wojny... Słuchajcie. To jest <i>nic</i> w porównaniu z gównem, które widziałam podczas Wojny, jasne? Weźcie się w garść—to wasza szansa na wielką zdobycz i nazwisko!
„- Są oczywiście w odwrocie, lecz spróbujcie skupić się na radzeniu sobie z nimi po jednym naraz.''',
"6520": "*sigh* Naprawdę? Nawet ciosu łaski sami zadać nie potraficie? Jakość Soldatów poleciała do rynny w mojej nieobecności, co?",
"6521": "Część rozebrana.",
"6522": "Dokładnie. Rozbierając zdobycz, zaczynajcie od rąk i nóg, bo inaczej zapomni o swoim miejscu i spróbuje się odpełzać.",
"6523": "Więc szkodnik w końcu wykluwa się ze skorupki, co?",
"6524": "Spójrzcie, jaką breją te robaki się obkleiły.",
"6525": "Haha, zobaczmy, jaki pojebany popis pokażą nam tym razem.",
"6526": '''„- Widzicie? Jak już zaczynacie takie zamieszanie, lepiej nie pokazujcie tego na twarzy. Nie chcecie, by wrogowie się połapali.
„- Zapamiętam tę lekcję, Mistrzyni.''',
"6527": '''„- Mistrzyni, pora podjąć zadanie zlecone przez Consigliere.
„- Pojawia się po milionie lat, tylko by zwalić na nas ten bezwartazowy busywork? Nie do zniesienia łotr. Cts, Lucio! Zwyczajne.
„- ... Old Parr z lodem. Od razu, Mistrzyni.''',
"6528": "Pchnijcie ramię prosto przez. Prosto, kurwa! Ha, proszę. Widzicie? Nic prostszego—wystarczy robić <i>dokładnie</i> tak, jak was uczyłam.",
"6529": "... Tak. Takie były moje ruchy za dawnych czasów... Kiedy każda dusza nie mogła się powstrzymać, by nie błagać Valencinę z Famiglia Bognatelli o ratunek... *puff*",
"6530": '''„- ...!
„- A co wy tak dyszecie? Nie da się wystrzelić w żadnym kierunku, by nie trafić jakiegoś losowego szczeniaka, który potrafi tyle.''',
"6531": '''„- *puff* Yoshihide robiła te wszystkie gówna z zawiązaną za sobą ręką mając 14 lat. <i>Czternaście</i> lat, słyszycie? Cts. Więcej niż mogę powiedzieć o pewnym żałosnym mianem Podręcznika. Idiotko.
„- Najgłębsze przeprosiny, Mistrzyni. Postaram się jak najbardziej naśladować ją do ostatniej—
„- Cisza. Jesteś co najmniej 10 lat za wcześnie, by o tym bekać.''',
"6532": "Jeśli zjebecie — grzebie was dwa metry pod ziemią.",
"6533": '''„- Czy moja pozycja spadła tak nisko, że spodziewają się, żebym przesiedziała przez ten amatorski spektakl? Hahaha... Do kurwy z tym wszystkim.
„- Samo widowisko tej haniebnej performansji jest obrazą honoru mojej mistrzyni.''',
"6534": "*scoff* Co za zjebana zbieranina. Gdyby wasza jednostka była pod moim dowództwem, kazałabym was wszystkich rozstrzelać za kiepskie performanse! Zrozumiano?!",
"6535": '''„- Ich rana zdaje się dość poważna, Mistrzyni.
„- Kazać im przestać marudzić. To tylko zadrapanie—zostawcie ich, a znów będą jak nowe.''',
"6536": "Na waszym miejscu zrobiłbym to samo. Dobrze.",
"6537": "Zatem całe to doświadczenie bojowe nie poszło na marne, jak widzę. To była dobra decyzja, Dante.",
"6538": "Hm... szansa wciąż jest. Sytuacja może wydawać się beznadziejna, lecz droga wyjścia istnieje, Kierowniku Dante. Trzeba tylko znaleźć właściwą drogę.",
"6539": "Z pewnym niesmakiem patrzę, jak ich narażacie... Koncentracja, Kierowniku. Nie zostawiajcie Grzeszników na pastwę losu.",
"6540": "Pozwalanie Grzesznikom umierać tylko wam zaszkodzi... Tylko nie mówcie, że przyzwyczailiście się zbytnio do kręcenia tym swoim zegarem.",
"6541": "Nie bez powodu kupuję Grzesznikom przekąski, Dante. Liczyłem na takie pozytywne skutki.",
"6542": "Czemu ta ponura mina? Coś nieprzyjemnego zobaczyliście? Hm...",
"6543": "To zdaje się sposobność, by zobaczyć wasze zdolności dowódcze na własne oczy, Dante. Proszę działać po swojemu.",
"6544": "Wyżsi musieli mieć powód, by wybrać was na Kierownika... Będę z niecierpliwością śledzić wasze czyny, Kierowniku Dante.",
"6545": "Czas to ograniczony zasób, Dante. Dokończcie to. Pamiętajcie o dwóch prawdach—nic nie jest nieskończone, nic nie jest darmowe... hah.",
"6546": "Być może przyczyną nieskutecznego dowodzenia jest brak rzeczywistego doświadczenia bojowego Kierownika. Hm... Mógłbym zasugerować, by Kierownikowi przydzielono także kilka sesji treningu bojowego.",
"6547": "Co za... <i>twórcza</i> decyzja. Wolałbym, by te dziwne eksperymenty zostawialiście na później.",
"6548": "To nie wystarczy... Jak wiecie, nie będę tam, by służyć pomocą. To, co słuchacie, to przecież zaledwie nagranie głosu. Wycofajcie się i ułóżcie lepszą strategię... albo nie. Wybór należy do was.",
"6549": "Oh. Ledwo żyją... teraz skończenie ich nie powinno sprawiać kłopotu. Proszę, Kierowniku Dante. Pozwólcie Grzesznikom robić to, w czym są najlepsi.",
"6550": "Wydaje mi się, że Grzesznicy zmiażdżyli część, która sprawiłaby im kłopot, Kierowniku. Mam nadzieję, że to był cel o wysokim priorytecie.",
"6551": "Hm, ciekawie. Więc tak wygląda rozerwanie tej części od tego wroga. Urządzacie mi całkiem widowisko, Dante.",
"6552": "Spójrzcie na tych idiotów, jak się cieszą. Chociaż najpewniej mają ku temu dobry powód. Teraz zidentyfikujcie i wyeliminujcie ten powód.",
"6553": "Paranoja, strach i niepokój... to jest ich moment słabości. Rozumiecie? Teraz nacierać.",
"6554": "Przytłaczający wyczyn siły powinien móc zmiażdżyć ten cyrkowy pokaz, który urządzają. Chociaż przypuszczam, że to nie jest dla was opcja.",
"6555": "Nie wolno odwracać wzroku. Patrzcie prosto w uzębioną paszczę bestii i mierzcie się z nią z czoła.",
"6556": "Czy naprawdę muszą zmuszać mnie do czegoś tak bezsensownego...? Ciężka praca za ciężką pracą... haah.",
"6557": "Nieźle, Dante. Zredukowaliście swoje zmartwienia do stosu czerwonego mięsa.",
"6558": "Zapamiętam czyny tego Grzesznika, Dante. Wyżsi rozkazali chwalić tam, gdzie to się należy, podczas rozmów.",
"6559": "Bardzo dobrze. To coś warte poświęcenia wzroku. Zdecydowanie wolę prezesować nad tymi, którzy wiedzą, co robią.",
"6560": "Potężny atak robi więcej niż tylko unicestwia wroga, w którego celuje. Unieruchamia ocalałych wrogów, paraliżując ich strachem, że to sami mogą być następnym celem...",
"6561": "... Cóż. Nie będę wam tej gafy wytykać, skoro ich atak zdawał się przyjść z zupełnie lewej strony. Przecież nie mogliście świadomie pozwolić Grzesznikom przyjąć pełne uderzenie tego ataku, hm?",
"6562": "Nie ma dość czasu, by skręcić zegar, Kierowniku. Myślcie szybko. Rozważcie wycofanie tych, którzy przeżyli swoją użyteczność.",
"6563": "Znowu macie na sobie krew, #11. ... Hm, przypuszczam, że faktycznie trochę dojrzałeście w ostatnim czasie. Myślałem, że już na kolanach wyjecie.",
"6564": "Co to ma być, porucniczko? Jak to się stało, że daliście się pociąć na kawałki? Będziecie największym obciążeniem dla waszego dostojnego Executive Managera.",
"6565": "To nie czas na waszą postawę defetysty, Grzeszniku #13. Na nogi i naprzód jak żołnierz. Gdzie wasze zwykłe usposobienie, hm?",
"6566": "Imponujące, Grzeszniku #1. Wydajecie się mieć zaskakująco wysokie predyspozycje do używania Identity i E.G.O.",
"6567": "Pani Faust... Wiedziała Pani, że ta część wroga w końcu sprawi kłopot, prawda?",
"6568": "... Co tym razem narobił Grzesznik #3? Haah...",
"6569": "Hm, wyczucie bitwy jest równie znakomite, nawet jako Grzesznik. Teraz, czy coś da się zrobić z waszą niezrozumiałą manierą mowy, Grzeszniku #4?",
"6570": "Znakomicie, Grzeszniku #5. Słyszałem, że wasze prędkie działania zapobiegły niejednej katastrofie.",
"6571": "... Nie myślcie, że przykryjecie uśmiechem niewiniątka wasz potwornie nieskuteczny atak, Grzeszniku #6.",
"6572": "Grzeszniku #7. Myślałem, że w końcu nauczyliście się używać tej swojej głowy... Minęło już trochę czasu od naszej ostatniej rozmowy, prawda?",
"6573": "Słyszałem, że jesteście teraz przewodniczącym klasy, Grzeszniku #8? To chyba pora wziąć ster w swoje ręce.",
"6574": "Doceniam, jak łatwo was ucieszyć, Grzeszniku #9. Możecie spodziewać się słodkości, jeśli dobrze się sprawdzicie w tej bitwie, oczywiście.",
"6575": "Sytuacja... nie zdaje się sprzyjać ich stronie. Czy zdołają to wygrać bez kręcenia Zegarem, martwię się.",
"6576": "Hm, zredukowani do strzępów... Czy jestecie pewni, że ogarniecie to tylko z pozostałymi Grzesznikami?",
"6577": "... Hm. Czy to coś się zepsuło? Tylko nie mówcie, że odpływacie w środku bitwy, Dantehhh...",
"6578": "Nie obwiniajcie się. Na pewno daliście z siebie wszystko.",
"6579": "Nie panikujcie, wszyscy! To właśnie w takie chwile trzeba zachować zimną krew.",
"6580": "Wygraliśmy, naprawdę wygraliśmy! Udało mi się. To znaczy, że mogę pomóc wszystkim, prawda?",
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
print(f"parts_67.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
