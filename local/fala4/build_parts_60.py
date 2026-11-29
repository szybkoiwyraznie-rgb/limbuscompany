# -*- coding: utf-8 -*-
# fala4 parts_60: Announcer 5812-5907 (tl_input_60; Leiheng_40 5812-5829, Magical_32
# 5830-5861, Malkuth_10 5862-5893, MatthiasKira_51 5894-5907).
# Kanon: Zespół Kontroli (Control Team); Kierownik; Anomalia; cel tłumienia; Próba (Ordeal);
# Lobotomy Corp./Malkuth/Soldatos/Kciuk→EN 1:1; Arcana/Spread/Major/Minor/Arcana Slave/
# Magical Girl/senpais EN 1:1; Leiheng gwarowy (*whistle*/*sigh*/*puff* EN 1:1); MatthiasKira
# duet tata+Kira („- ” per EN; *crunch*/*munch*/*glug* EN 1:1); Kira slang sus/OP/curbstomp/
# DPS check/gimmick/greatsword.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_60.json"
LO, HI = 5812, 5907

RAW = {
"5812": "... <i>Hwat</i> po diable wyprawiacie? Zeby mój wzrok nie siadł z wiekiem, czy... wy naprawdę jesteście aż tak słabi? To nie jest miejsce, gdzie miecz ma być wbity!",
"5813": "Późno na rozum, co? Ruszcie w ten ostatni honorowy szturm, chłopcy. Zawsze mogę przywołać więcej Soldatos, by zapełnili szeregi, jak padniecie.",
"5814": "No nie, patrzcie. Musieliście wybić temu rozum z łba. To potężnie brzydki widok, więc czemu nie zafundujecie mu stare dobre «ścinam ci głowę»?",
"5815": "Naprawdę rozwaliliście tę część na drobiny! Wolę swoje bójki z kopytem, powiadam wam!",
"5816": "Teraz to wygląda znacznie lepiej, jak rozwaliliście tę część na perzynę, nie? Teraz zarżnijcie ją, zanim pojmie, co się dzieje.",
"5817": "Czujecie to, chłopcy? Warczą, gotowe do skoku... To znaczy, że teraz najlepszy czas na polowanie, nie sądzicie?",
"5818": "Ach, po prostu zgasło, co? Niet ma zabawy w zabijanie kogoś, kto nawet nie stawia oporu... No, robota to robota, mniemam.",
"5819": "Przestańcie biegać jak kura bez głowy, zanim to faktycznie się stanie. Tamci ludzie próbują naciąć was wszystkich, bo goła siła nie działa, rozumiecie?",
"5820": "Teraz gotujemy na oleju arachidowym... Wzmocnijcie postawy! Śmiejcie się oszczędzać amunicji...! Phoo-ie, aż mnie parzy od samego patrzenia...",
"5821": '''<i>Hwat</i>...? Znowu jedno z tych dziwacznych zleceń dla mnie? No, to... mówić moje imię i gadać w mikrofon, jakbym wrzeszczał rozkazy do chłopców Kciuka?
No dobrze, w takim razie. Lei Heng to imię, i nie ma innego, którego bym wolał. Ludzie niet mają kręgosłupa, by tak mnie wołać... ha!''',
"5822": "Hot diggity! Zrywanie im głów tak po kolei—no, to jest widowisko, o węże. Może zajmiemy się resztą i zwiniemy to w mgnieniu oka?",
"5823": '''*whistle* Ha! Zastanawia mnie, czy to nie jest podobne do tego, co tamci ludzie próbowali stworzyć, potając gości w lewo i w prawo...
Widzę ten urok, że wam przecię...''',
"5824": "... O! Prawie poparzyłem się papierosem. Czemuście tego nie zrobili wcześniej, skoro umieliście? Ha ha.",
"5825": "No, to mnie cofa. Zajmowałem się raz tutorstwem — każę jej zabić jeden cel, a ona wraca, wybiwszy wszystkich około... Ha! Nie lada coś.",
"5826": "No, proszę pana...! To musiało boleć porządnie. Hot damn... Życzyłbym sobie być tam dołem sam, z wyciągniętym mieczem, tarając się z tamtym.",
"5827": "No... szkoda chłopców, co zdechli, ale niektóre rzeczy w życiu niet da się pomóc, słabość będąc jedną z nich. No to, jak czuć? Czujecie te mrowienie na końcach palców? Nie wiem, tamci goście zdają się być na tym samym poziomie co wy wszyscy.",
"5828": "Chłopcy, chłopcy... czy to naprawdę wasza najlepsza gra? Hot damn, jesteście sini, cární na całym! Naprawdę przykopali wam w zadki, co?",
"5829": "No dobrze, co to diabli jest? Przestańcie dmuchać, chłopcy... No, ę— Czemu nie przestaniecie się kompromitować i nie wrócicie do domu? Jak to?",
"5830": "Czuję, jak los woła! Na pewno wybraliście właściwy rodzaj ataku!",
"5831": "Udało się! Hehe~ Ja bym zrobiła to samo!",
"5832": "Heh heh, teraz jasne jak dzień, że Arcana zostaną oczywiste przez przytłaczającą moc miłości! No dalej, była wam ogromną pomocą, prawda?",
"5833": '''Phewie... to było blisko. Przez chwilę bałam się, że nie damy rady...
Ale przeszłyśmy przez to, wszystkie razem jako jedno! Dzięki wielkie, wszyscy!''',
"5834": "Nie... Arcana ich dorwą przy tym tempie... Jako ich przyjaciel, musicie ich chronić!",
"5835": "Po-pochłonięte ponownie... ale tyle się staram... Czemu to się wciąż dzieje?",
"5836": "Czujecie? Właśnie zaklęłam czar, by pomóc wszystkim... Ah! Chyba działa. Do boju!",
"5837": "Co się... dzieje? Wszyscy wyglądacie przygnębieni... Tylko nie mówcie, że walczycie między sobą albo coś...? Nie, przyjaciele nie powinni się kłócić...",
"5838": "Jestem tak bezużyteczna, nie umiem nawet zająć się tymi Arcana... Nie, może... może dlatego, że to nie był— Może dlatego, że ja, wybranka, tam nie byłam...? Gdybym tylko tam była...",
"5839": "Kolejny łotrzyk~ Pokonany! Kolejny dzień imponujących popisów, wszyscy! Obiecajcie zawołać mnie też jutro, ok? Fuhu, takie miłe uczucie widzieć świat robiący się spokojniejszy. Hmm~ Ciekawe, czy jutro też będzie tak cicho?",
"5840": "Sprawmy, by to był kolejny dzień wymierzania sprawiedliwości! Wszyscy razem~ <i>Arcana... Beats!</i>",
"5841": "Major... hm, nie. One są mniej więcej tak silne jak Minor Arcana, myślę? Niemniej, uważajcie. Nawet Minor Arcana mogą być silniejsze, niż się spodziewacie. Będę wam kibicować!",
"5842": "Arcana zostały już tylko z ich finalnym Spreadem. Dawałyśmy radę do tej pory, lecz los lubi kaprysić na ostatnią minutę... Trzymajmy formę aż do końca!",
"5843": "Eh...? Ja... nie wiem, czy to coś dało...? Ugh, gdyby tylko moi senpais tu byli, by nas ratować! N-nie wiem, co tam poszło nie tak, ale... może spróbujcie uderzyć mocniej?",
"5844": "Mm... Chyba to nie działa... Może po prostu potrzebujecie więcej mocy miłości?",
"5845": "Ale... myślałam, że sprawiedliwość ma zwyciężać, dopóki nigdy nie uciekamy...? Jestem... taka jak wszyscy inni na końcu, tak? To... po co ja... właściwie... jestem...?",
"5846": "Wiedziałam, że to w was siedzi! Pokonywanie tych łotrzyków będzie banalnie proste!",
"5847": "Zniszczyliście Arcanum centralne dla Spreadu! Zacznie się teraz osłabiać... super!",
"5848": "Postawiliście łotrzyków na nogi tyłem przez rozbicie tej części! Czas na atak totalny! Ruszajmy, w imię miłości i sprawiedliwości...!",
"5849": "Ten Spread Arcana musi być zaczarowany potężną sugestią. Uważajcie!",
"5850": "Odwrócony...? To na pewno to. Wątpię, by łotrzykowie spodziewali się tej sytuacji. Teraz wasza szansa!",
"5851": "Nngh... Niet jestem dobra w skomplikowane rzeczy jak moi senpais, więc nie mogę tu wiele pomóc, ale... Wiem, że one próbowałyby znaleźć rozwiązanie, przeglądając znalezione wskazówki. Może wy też powinniście to robić?",
"5852": "Poziomy rosną... Nie żartujmy, czyżby to były Major Arcana od początku? Czuję to, ten następny atak będzie dewastujący...!",
"5853": "W imię Miłości i Sprawiedliwości~ Oto nadchodzi Magical Girl! Jeśli potrzebujecie pomocy w zajmowaniu się Arcana, jestem tu! Moc Sprawiedliwości rośnie tym bardziej, im bardziej współpracujemy! Do dzieła!",
"5854": "Świetna robota! Hę? Co masz na myśli? Nie można służyć sprawiedliwości bez zabijania łotrzyków, prawda? Nie trzeba się nad nimi smucić.",
"5855": "Hehe, to było prawie tak silne jak mój Arcana Slave! Super silny atak niszczący wielu łotrzyków naraz... to jest właśnie ruch ultimate, super! Ciekawe, czy ja wyglądam tak samo fajnie, gdy to robię?",
"5856": "To było fantastyczne! Wasza moc miłości i światła triumfowała nad złymi Arcana ciemności! Zwycięstwo to już tylko kwestia czasu!",
"5857": "Wiecie, my Magical Girls zawsze cierpimy na brak ludzi, więc... jeśli wam to nie przeszkadza, możecie nam pomóc... Ah, nieważne. To nie może się zdarzyć bez «wybrania», więc to nie ode mnie zależy... Um, szkoda, co?",
"5858": "Nngh... Czy... z wami okej? Ten atak zdawał się wstrząsnąć samą przestrzenią— Trafiony? Haah... T-to nic! Trzymajcie głowy wysoko i pchnijmy naprzód!",
"5859": "Arcana są znacznie dziksze, niż spodziewałam się, ale... to los Magical Girls, by zmagać się z przytłaczającymi łotrzykami! Głowy do góry!",
"5860": "Czekajcie! Zostaniecie skorodowane przez Arcana przy tym tempie... No dobrze, uciekajcie stąd! Ja— J-ja znaczy... Nngh, czy naprawdę nie mogę tu nic zrobić...?",
"5861": "Ngh... Nie będę kłamać, to nie wygląda dobrze. Ale sprawiedliwość triumfuje nad złem niezależnie od wszystkiego, tak długo, jak się nie poddacie...!",
"5862": "To był skuteczny atak. Ale stanowczo niewystarczający. Sprawmy, by nasze następne uderzenie było jeszcze lepsze!",
"5863": "Ten atak był skuteczny. Powinniście spróbować tego znowu!",
"5864": "Mamy przewagę. Ale jeszcze nie pora odpuszczać. Zespół Kontroli musi być doskonały od początku do końca, nie sądzisz?",
"5865": "Wszystko okej, błędy zdarzają się cały czas. Wiem, że jestem wolniejsza od innych, więc zapisywałam wszystko w moim notatniku. Tylko nie trać woli.",
"5866": "Jeśli zobaczysz pracowników mówiących, że nie dają już rady... Daj mi znać, ok?",
"5867": "Jeden z pracowników przestał się ruszać. Hę? Co to za mina u wszystkich? Mamy już słabowitych pracowników? Tylko z tego powodu?",
"5868": "Zyskaliśmy przewagę. Nieźle!",
"5869": "Chyba pracownik cierpi na coś. Nie pozwólcie, by coś tak błahego osłabiło wolę waszych kolegów z zespołu, ok? Dbajmy wszyscy o siebie nawzajem!",
"5870": "Kolejny początek radosnego dnia, co? ... Uh, dajcie mi chwilę, by sprawdzić głośność. Nie słyszę waszej odpowiedzi.",
"5871": "Skupcie się tylko na moim głosie, wszyscy! Jestem tu, by pomagać!",
"5872": "Wszystko okej. Mój notatnik zawiera instrukcje, co robić we wszystkich sytuacjach. Chyba będziemy musieli ponieść pewne konieczne ofiary!",
"5873": "Widzicie, wszyscy? To nie był odpowiedni atak. Czy to brak uwagi... czy brak wysiłku?",
"5874": "To nie było zbyt skuteczne. Czyżby któryś z was nie przeczytał z góry instrukcji?",
"5875": "Wrogowie mają przewagę. Może zorganizujemy kilka dni wspólnych szkoleń międzydziałowych? Wszyscy uh... dużo się zmieniają po przejściu szkoleń!",
"5876": "Cel tłumienia chwieje się. To nasza okazja, by zapewnić, że już nigdy nie poruszy palcem!",
"5877": "Anomalia się męczy. Wykorzystajmy tę szansę, by stłumić ją całkowicie!",
"5878": "Część została oderwana. W tym tempie rozbijemy każdą pojedynczą jej część.",
"5879": "Widzicie? Część została oderwana. Rozbijajmy i wyrywajmy jej części po kolei, a będziemy w stanie stłumić ją w mig.",
"5880": "Rozerwaliście część Anomalii. Zapewnijmy, by jej koniec był powolny i bolesny, co wy na to?",
"5881": "Chyba Anomalie mają lekki atut. Ale bez obaw. I tak damy z siebie wszystko, prawda?",
"5882": "One są w lekkiej niekorzyści. Możemy użyć tego, by przechylić tę bitwę na naszą korzyść.",
"5883": "Chyba przygotowują specjalny atak. Możemy być na to gotowi, prawda?",
"5884": "Nadchodzi potężny atak. Skoro ostrzegłam, lepiej, bym nie widziała żadnych pracowników, którzy nie zdołają uciec z jego drogi na czas!",
"5885": "Miło cię widzieć! Nazywam się Malkuth! Dowodzę Zespołem Kontroli w centrali Lobotomy Corp.! Zróbcie dokładnie tak, jak mówię, a jestem pewna, że odniesiecie sukces!",
"5886": "Woah, udało się! Patrzcie, Anomalia przestała się ruszać. Trwale unieruchommy też pozostałe.",
"5887": "Wow, to było imponujące uderzenie! Kierownik da nam pozytywną ocenę.",
"5888": "Anomalie cierpią na krytyczne obrażenia. Nie czujecie ich bólu? Dobrze, kontynuujmy.",
"5889": "To było dewastujące uderzenie w cel. Wrogowie są już osłabieni dostatecznie, by zadać końcowy cios!",
"5890": "Woah, to musiało być skrajnie bolesne. Oddajmy dokładnie ten sam ból i nienawiść naszym wrogom.",
"5891": "Widzę wielu naszych pracowników w bólu. Ale nie martwcie się. Dopóki to ja dowodzę Zespołem Kontroli, nie zawiedziemy. ... Porażka jest nie do przyjęcia.",
"5892": "Nie wygląda dobrze... Widzę wielu rannych. Ale to okej! Zespół Kontroli jest więcej niż zdolny ogarnąć coś takiego, prawda?",
"5893": "Jestem pewna, że wszyscy się zmagają. Ale głęboko wierzę, że każdy pracownik tutaj jest gotów dać z siebie wszystko, gotów poświęcić za to życie!",
"5894": '''„- Hm, cóż... Dobra robota, podobno.
„- Brzmisz tak obojętnie. Znów ci się znudził ten nowy, tato?
„- Tata niet jest fanem forsowanych walk strategicznych, wiesz~ *sigh* Goła siła przeciwko gołej sile! To dopiero prawdziwa walka!''',
"5895": "Badass! To zasługuje na naklejkę «dobrze zrobione!».",
"5896": '''„- Co nie tak? Nudzi cię to, dzieciaku?
„- No... To robi się staro, gdy każda walka to curbstomp.
„- Nie lubisz OP protagów...? To jest to! Dziś wieczorem marathon klasyków power fantasy!
„- Uh... Ale ja... no dobrze.''',
"5897": '''„- Jedno machnięcie OP miecza taty i wszystkie byłyby toast...
„- Wciąż trzymają się mocno, choć dygocą w butach... To godna pochwały hart.
„- Jest <i>taki</i> trop dla takich postaci—Odrobina przestoju i zrobią swoje «to nasz ostatni strzał!!» i skasują bossa.''',
"5898": "Bruh... zero komórek mózgowych. W komiksach zawsze jest ten jeden cholerny troll—facet, który powinien grać bezpiecznie, ale ciągle gada i farmi klipy z przodu, aż go złożą.",
"5899": "Serio? Padacie już teraz...? Hej, ktoś powinien sprawdzić, kto siedzi na padzie, bo nie mają pojęcia, co robią!",
"5900": '''„- Tamci faceci to totalnie sus. Co, tato?
„- Może ustawiają... to jak to zwą, gun? Hm. Nie wiem, czy lubię takie kruczaste ficzery.''',
"5901": '''„- Trzeba po prostu—
„- Hart! Wszystko chodzi o hart!
„- Piekielnie tak, to moja dziewczyna! Właśnie—Trzeba zaciąść zęby i przetrzymać!''',
"5902": '''„- <i>To</i> jest to zakończenie, które wybrali? Jest tak cholernie scuffed...!
„- Słuchaj, dzieciaku... W sad endingach jest coś, czego nie dostaniesz z—
„- Halo, tato? Możesz, no, nie? Nie wolno im tak gotować! Hej! To nie był koniec odcinka, prawda? <i>Prawda?!</i>''',
"5903": '''„- O, stary... To był dobry seans. Prawie jakbyśmy wynajęli całe kino, co?
„- Były kawałki, których dosłownie nie załapałam, bo wył, tuż obok mnie, tato... Eh, ale to w zasadzie każde watch party z tobą.''',
"5904": '''„- No zobaczmy... Popcorn, jest. Nachosy... są.
„- Tato! Cola jak zwykle? Bez lodu?
„- Dokładnie tak, dzieciaku! No, wszystko się zgadza... No, to ruszamy z widowiskiem!''',
"5905": '''„- Ooh~ Ładowanie... Ładowanie... i zderzenie!
„- Hmm~ Tata niet traci czasu na mierzenie ich. Wpadłbym od razu i <i>BAM!</i> Rozbiłbym jego głowę na truskawkowy dżem.
„- Hę? W <i>głowę</i>, tato? To zła strategia! Ostatnio mówiłeś mi, by chwycić greatsword i zrobić donuta z jego «Ciała»—to jest gimmick!''',
"5906": '''„- *crunch* *munch* Oooh...!!
„- *glug* *glug* Phoo...
„- Hej, tato, myślisz, że—
„- Szcit, dzieciaku. Ważna scena nadchodzi.''',
"5907": '''„- Eh? Jesteś pewien, że to właściwa strategia...?
„- Dobrze, źle, komu to przeszkadza? Wszystko jest DPS checkiem, jak masz dość gołej siły!
„- .......''',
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
print(f"parts_60.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
