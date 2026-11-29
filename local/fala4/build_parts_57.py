# -*- coding: utf-8 -*-
# fala4 parts_57: Announcer 5524-5619 (tl_input_57; Honglu_31 5524-5542, Hubert_34
# 5543-5574, Ishmael_8 5575-5603, JackPierre_11 5604-5619).
# Kanon: Hongyuan/Bolus EN 1:1; Yurodiviye EN 1:1; „panie Dante" (단테 님);
# Kierownik (Manager, E-031); Ishmael marynarska metaforyka, Fale (Waves) wielką literą;
# Jack/Pierre rzeźniczy żargon; wielogłos = „- " per linia (EN).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_57.json"
LO, HI = 5524, 5619

RAW = {
"5524": "Ups! To była pomyłka, prawda?",
"5525": "Spokojnie, panie Dante. Bywają takie chwile.",
"5526": '''Gdy działo się coś takiego, zawsze odwracałem wzrok i uśmiechałem się nieprzemyślanie.
Lecz... nie muszę już tak postępować.''',
"5527": "Ała? Popatrzcie, tam ktoś szwankuje na nogach. Um. Odłożymy go już porządnie do snu?",
"5528": "Panie Dante, tamten pan właśnie stracił coś bardzo, bardzo ważnego.",
"5529": '''Czasem, przy dość silnym wstrząsie, odpadają nawet części odrastające dzięki Bolusom.
Skoro jedna z jego stron runęła... trudno będzie mu urządzić siłę z poprzedniej pełni.''',
"5530": '''Wspominają mi starsi bracia i siostry, którzy po raz pierwszy chwytali za uzdy.
Znaczy... gdzie tu podobieństwo... a! To po prostu aura typowa dla ludzi, którzy dopiero co zyskali moc.''',
"5531": "Hm. Ciekawe, czy mu coś dolega? W porównaniu z przedtem wygląda na siłach opadniętego.",
"5532": "Łała~ Jak oni to robią? Za Hongyuan naprawdę... pełno ciekawostek.",
"5533": "Gotowy jest pan, panie Dante? Zaraz posypią się na nas przerażające uderzenia.",
"5534": "Jak płatki, które wszyscy po kolei zbieraliście, tak i czas układał się warstwa po warstwie... Fufu. I ta wspaniała sposobność zjawiła się przy mnie.",
"5535": "Ciężko było żyć i egzystować w tym zawirującym świecie. Skoro odłożyliście już wszystko, oby na końcu czekał spokojny odpoczynek.",
"5536": "Ła~ Widział pan to, panie Dante? Po powrocie trzeba będzie ich obsypać pochwałami~",
"5537": '''Wszyscy... robią się naprawdę silniejsi niż wtedy, gdy ruszaliśmy w pierwszą podróż.
Choć widuję ich każdego dnia, dziś czuję to... jak za pierwszym razem.''',
"5538": "Nie wyglądają, by zamierzali rezygnować. ... Czyżby upór tej osoby wynikał z obdarzonego złem zawzięcia? A może z powodu własnego, którego nie potrafi odłożyć?",
"5539": "To... obrażenia krytyczne. Bez nakręcenia zegara po skończonej bitwie odbudowa będzie trudna.",
"5540": '''Już wiem. To... tak czuje się <i>gniew</i>. Płonący z dna piersi, rozlewający się jak pożar stepowy...
Wciąż kuleję w jego okazywaniu, lecz nie wolno mu dogasać. Żeby ujących spływać, gdy nadejdzie pora stanąć do przeciwstawienia.''',
"5541": "To znajome zagrożenie. Uważałem takie sprawy za doświadczenie... lecz chyba trzeba będzie się nad tym bardziej zastanowić.",
"5542": "Pamiętam, jak gdyśmy się poznali, pan Dante kurczył się z bólu przy odwracaniu umarłych. Chyba lepiej będzie omijać takie chwile. Nawet przyzwyczajeniu ból się bowiem nawarstwia.",
"5543": "Katarza, gdy właściwe elementy w końcu do siebie trafią, niewiele rzeczy zdoła zastąpić. I właśnie to państwo poczuli. Prawda?",
"5544": "Mhm, mieści się w normie. W takiej sytuacji i tak nie było innego wyboru, nieprawdaż?",
"5545": "No, płynie gładko. Ale właśnie wtedy, gdy płynie gładko, jest najstraszniej. Podczas eksperymentów też wystarczy odwrócić wzrok na mgnienie, a wysypuje się burdel. Problem w tym, że nie wiadomo już, czy było to z góry skazane na klęskę, czy coś się zdarzyło, gdy nie patrzyłem... Rozumiecie? Rozkazy bez wsparcia w widoku potrafią nagle skończyć się klęską.",
"5546": "Hm... fascynujące. Tak, czasami się to zdarza. Wszystkie wskazówki przyrządów pokazują wartości odbiegające od prognozy, a ja już błagam, żeby się udało... i nagle — pyr! Sukces. No cóż, prawdę mówiąc... jeżeli nie da się tego powtórzyć, to bez większej wartości, ale mimo to odrobina radości stuka w drzwi. I wam pewnie miło, bo widzicie sposobność wśród przeciwności. Prawda?",
"5547": "Chwila, chwila. Macie przyjaciela, który się zatrzymał. Ukradziono mu czas? Hm... cóż, to powinno być przejściowe. Wystarczy postać obok i pilnować go chwilę — wróci jak ręka odwrócona.",
"5548": "Hm... nie żyje? Cóż, przy trofeum za udział nie ma powodu do smutku — prędko wróci. Wciąż mnie to fascynuje. Jaki to może być mechanizm?",
"5549": "Hm... czyżby coś mi umknęło? A może trofeum za udział coś uczyniło? Czas do waszego zwycięstwa nagle się skrócił.",
"5550": "Ła? Popatrzcie. Więc tak, nagle, czas może się wydłużać? Wedle maszyny... do waszego zwycięstwa potrzeba jeszcze 145 godzin! A? 644 godziny? Coraz więcej... Sprawdźcie prędko, czy coś u was nie działa jak trzeba. W tym tempie przegrawcie, mówię wam?",
"5551": "No, nie bierzcie tego do serca. Całe to zmagania oglądałem osobiście — daliście z siebie naprawdę wszystko. Oczywiście, nie zmienia to wyniku, który był porażką, ale... cóż począć? Trzeba próbować znowu. Będę dalej kibicować — kibicowanie mi się podoba.",
"5552": "Whew~ skończyło się. Wyszło tak, jak państwo chcieli, prawda? A, wszędzie coś połamanego — kazałem sobie to naprawić naszym pracownikom. Weźmiemy opłatę za naprawy, a mieszkańcy prędko odetchną. O? Wygląda, że i mnie wyszło po myśli. Współdziałanie!",
"5553": "Ee, czyli od teraz to wy będziecie walczyć? Aa, chwilę. To się dobrze nadaje? Jaki to model mikrofonu... a, tym to nie ma co się martwić. Dobrze, zaczynajmy?",
"5554": "Ja, jako stołowy majsterkowicz, trochę odsunąłem się od roboty terenowej, więc może się nie znać. Hm, ale zainteresowanie było — więc nieraz... znaczy często się wgłębiałem, więc jakoś pomogę.",
"5555": "No tak, w takich momentach nawet ja, wiecznie rozleniwiony, zbieram się do skupienia. Bywa, że jeden trybik psuje całą maszynę. Będę zwięzły: przemyślcie to. Przemyślcie trzykrotnie. Przynajmniej.",
"5556": "Ee... Nie polecam łączyć dwóch sprzecznych elementów. Zbadajmy to w prostszej metaforze — kamień kije nożyczki, nożyczki kają papier... a takie reguły istnieją z jakiegoś powodu. A, no... jeżeli chcecie wynaleźć nożyczki tnące kamień, to jako współwynalazca rozumiem was do pełna!",
"5557": "Hm... czyżby cierpienie było waszym hobby? Typ, który potrzebuje stresu, by wpadł na pomysł? No... tacy ludzie też bywają. Wartości tego ataku to czysty błąd, ale próbujecie dalej.",
"5558": "Wśród wynalazców krąży takie powiedzenie — tysiączka porażek to nie porażka, lecz dopiero tysięczny stopień po drodze do sukcesu. Ja myślę jednak odrobinę inaczej? Jeżeli ktoś potyka się tysiąc razy, może po prostu głupio idzie. Czasem — jak w państwa obecnym położeniu — pewne rzeczy po prostu nie działają. Przemyślcie to.",
"5559": "O, niechże to. Wygląda na wyczerpanie. Może utrata przytomności? Wyglądają też, jakby czasu im było mało... Hm, gwarancja minimum 4 godzin na dobę chyba okazała się dobrym przepisem. Wy też tak uważacie?",
"5560": "Au... Zawsze boli oglądać takie niepohamowane niszczenie. No, by zatrzymać szaloną maszynę, najpierw trzeba rozbić generator... ale włożono w nią przecież tyle trudu...",
"5561": "Tak, zdecydowanie roznieślicie ją na kawałki. Przez jakiś czas nie będzie działać po myśli... Chętnie bym poszedł naprawić... ale chyba się nie da? Tak, tak — moja sekretarka już mnie karciła. Że tykam się wszystkiego, gdzie nie moja sprawa. Radzi, bym to ograniczał.",
"5562": "Ah... to urządzenie dźwięczy, kiedy wrogowie mają zamiar coś uczynić, co znacząco skróci bitwę na ich korzyść. Innymi słowy... wkrótce zyskają przewagę wystarczającą, by zakończyć starcie prędko.",
"5563": "O, coś odpaliliście? Czas do wrogiego zwycięstwa wydaje się wydłużać... a gdy rozciągnie się niemal w nieskończoność... to znaczyłoby tylko jedno, prawda?",
"5564": "Oof... ta jedna wyraźnie nie będzie prosta, co? Nakierunkowo szukałem takich zagadności, by oziębić głowę. Hm... no tak, ta nie wygląda zbyt trudna. Pierws— o, right. Wszyscy nienawidzą, gdy rozkładam odpowiedzi na talerzu... Dobra, zamknę się. Proszę, niech pan weźmie swój czas.",
"5565": "Ła, słyszycie? Czy mikrofon działa prawidłowo? Widzicie, mam przy sobie trzy detektory zmienności energii przestrzennej, a cała trójka szaleńczo dźwięczy! Och droga, chyba przytniemy tę sesję nagraniową!",
"5566": "Potrzebujecie mnie do tego? Nieboga, wy żyjecie raczej... ciekawym życiem, nieprawdaż? No, nie widzę przeciwwskazań. Nazwecie mnie „Asystentem”? A może „Herbert”? Proszę, tylko nie „Dyrektor Nadrzędny” — to strasznie nudne, nie uważacie? A, proszę zrozumieć, że tu i ówdzie będę mówił odrobinę pośpiesznie; nie mogę poświęcić zbyt wiele czasu temu przedsięwzięciu.",
"5567": "Nieboga, położyliście tego biedaka na stałe! Ja bym posłużył się znacznie mniej grubiańską metodą, ale... przyznać trzeba, że bycie świadkiem tak dzikich, surowych interakcji fizyki ma swój urok.",
"5568": "Wiedziecie, jak efektywnie zużywać swój czas? Robić wiele naraz. Ludzie nazywają to „multitaskingiem”, prawda? Właśnie to zrobiliście. Gdyby czas miał uczucia, ten, który właśnie zużyliście, odszedłby zadowolony.",
"5569": "Igiełka strzałem poleciała na sam drugi koniec!? Szczerze mówiąc, nie sądziłem, że siedzicie w stanie uderzyć tak mocno naraz — przyniosłem maszynę z dawnych czasów. No cóż, choć nie znam dokładnych wartości, udało wam się zadanie naprawdę imponującego ciosu. Macie prawo do dumy.",
"5570": "Państwa potężny cios z przedtem strzelił igłę aż do końca i nie zanosi się, by wróciła. Hm, chyba muszę na chwilę otworzyć to urządzenie... a, czy w tym ubraniu nie noszę wkrętaka? Hm... teraz muszę się skupić, więc skończę mówić. A, tak przy okazji — dobra robota.",
"5571": "Minęła chwila, odkąd oglądaliśmy czerwony alarm, nieprawdaż? To pierwsze od czasu, gdy ludzie Yurodiviye wrzucili bombę do naszego lobby! Ranno wtedy mnóstwo naszych ochroniarzy... Wy też na pewno mocno cierpicie.",
"5572": "Fakt, że alarm nadal dźwięczy, znaczy, że jeszcze nie odzyskaliście sił po stratach. No... racja, nie jesteście maszynami. Ten ból w końcu Was dogoni, zwłaszcza przy odbudowie. A, trofeum za udział nie ma sił na przewinięcie zegara? No tak. Tak imponujące zdatności zwykle mają swoje ograniczenia.",
"5573": "Ah, dzień dobry? Jak słyszycie wyraźnie, mój prototyp wynalazku V32 wydaje całkiem hałas. Pozwólcie, że wyjaśnię, co to znaczy. W skrócie: ten alarm oznacza, że... zaraz wszyscy pójdziecie do ziemi! Więc albo przemyślcie prędko nową strategię, albo... odsuńcie się od obecnego zagrożenia, hm?",
"5574": "Zdążyliście już pewnie otrzymać wszystkie ostrzeżenia, ale gdybyście byli zbyt zajęci, by o nich pamiętać — może blaknąć zbyt szybko — powtórzę jeszcze raz. W tym tempie zwycięstwo będzie trudne. Powód też podać? Nie zostało wam sił, by utrzymać bitwę. A, gdybyście byli pracownikami naszej firmy... moglibyśmy przyspieszyć czas i spróbować innej focha.",
"5575": "Zdumiewający rozkaz...! Czytacie wroga jak otwartą księgę.",
"5576": "To było skuteczne. Warto zapamiętać, co działa.",
"5577": "Ha. Niespodzianka. Nawet w takiej sytuacji jakoś widać koniec... Wciśnijmy jeszcze trochę.",
"5578": "Och... Kilku z naszych towarzyszy potrzebuje uwagi, Kierowniku.",
"5579": "Haah... Kierowniku, pora nakręcić zegar.",
"5580": "Wygląda, że wszystkich napełniły siły. Teraz idealna pora, by ich rzucić.",
"5581": "Hm... nie wiem, co uczynili, ale wszyscy mają miny jak zepsuta ryba... Hm. Pójdźmy na razie defensywnie.",
"5582": "No, popatrzmy im w oczy. Taka drobna fala to dla nas nic!",
"5583": "Taki rejs należy uznać za gładki. I wiatr idealny.",
"5584": "Ostatnia szansa. Przemyślcie to porządnie... żeby potem nie żałować.",
"5585": "Um... Pewnie mieliście swoje powody, lecz w tej chwili trudno mi je pojąć...",
"5586": "... Nie, to... um. Zostawmy temat...",
"5587": "W tym tempie poniesiemy wrak. Rozumiecie?!",
"5588": "Tamten, kołyszący się jak boja na sztormie. To nasz cel numer jeden.... Skończmy z nim.",
"5589": "Część złamana! Dobra robota. To jak przerwać maszty statku.",
"5590": "Teraz będzie odrobinę łatwiej, Kierowniku, skoro złamała się już ta część.",
"5591": "Oni... wyglądają całkiem ożywieni. Może brali coś, co wybujało im siły.",
"5592": "... Heh, popatrzcie na ich twarze. Jakby ktoś polał ich zgniłym atramentem. Chyba zadziałało.",
"5593": "To pachnie tak jak... tuż przed Uderzeniem Fal.",
"5594": "Ziemia dygocze... Jak Fale, które zbierają siłę przed uderzeniem...",
"5595": "Naprawdę? Tak szybko po pracy...? No cóż, nie tak, żebym nie lubiła być nawigatorką przygody.",
"5596": "To było udane polowanie. Idźmy tym nurtem i skończmy ten łów.",
"5597": "Jednym ciosem... aż tyle...?",
"5598": "O...! A, to... Achm. Niezależnie od tego — wspaniały cios.",
"5599": "To była imponująca wprawa bojowa. W tym tempie żaden Wiel nie byłby poza naszym zasięgiem.",
"5600": "Ugh...! To było surowsze, niż się spodziewałam.",
"5601": "Tamte Fale zostawiły jednego z naszych z obrażeniami krytycznymi. Powinniście się tym zająć...",
"5602": "Ła, w tym tempie rozbije nas wszystkich. Czy na pewno to dobry plan?",
"5603": "Um... Wiem, że nie do mnie to należy, ale chyba lepiej byłoby obrócić statek.",
"5604": '''„- Nóż na mięso, piła na kość!
„- Zgoda, Pierre.''',
"5605": '''„- Czyste cięcie.
„- To jest dopiero idealny kawałek mięsa!''',
"5606": '''„- Chyba w końcu wygrają... ale mięso po obu stronach już zepsute.
„- C. Nie sprzedamy tego.''',
"5607": '''„- Och, zbytnio się pewli?
„- Tak sobie pójdą do bruku.''',
"5608": '''„- Zamienić się w składnik, idąc po składniki...?
„- Prawdziwi amatorzy. Prawda, Pierre?''',
"5609": '''„- Naprawdę rozpierają ich siły.
„- Może upiekłaś im placuszki, Pierre? To syci.''',
"5610": '''„- Chyba zjadły zepsute mięso.
„- No...? Wyglądają naprawdę żałośnie.''',
"5611": '''„- Jack~, noże naostrzone?
„- Mhm. Gotowe.''',
"5612": '''„- Ła, popatrzcie! Chodzące składniki!
„- Wystarczy zebrać mięso, gdy się pozabijają.''',
"5613": '''„- Naprawdę trzeba aż tak daleko chodzić po składniki?
„- Jack, gdy znajdziesz się w takiej sytuacji, lepiej uciekaj, dobrze?''',
"5614": '''„- Osobliwy wybór narzędzi.
„- Ech... Oni tylko tępią własne ostrza.''',
"5615": '''„- Ochu, to, tak to...?
„- Mięso zrobi się gumowate.''',
"5616": '''„- Ehu, sprawa stracona!
„- Lepiej uciekać, nim zrobią się z was mielonka.''',
"5617": '''„- O. Podoba mi się, gdy są w takim stanie do przywózki.
„- Tak też zaopatrujesz się w mięso, Jack?''',
"5618": '''„- Ła~ Cały kawałek składnika odłamał się!
„- Mhm. Wygląda na wyborny sztuk.''',
"5619": '''„- Tamta część, którą odłamali wcześniej. Czy mogłabym po nią pójść?
„- A czemu nie? Jak będzie ci wygodnie, Jack~''',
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
print(f"parts_57.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
