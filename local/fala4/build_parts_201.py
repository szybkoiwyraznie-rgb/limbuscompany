# -*- coding: utf-8 -*-
# fala4 parts_201: EGOvoice 6862-6955 (minus pool: 6874). Faust_2 korozja/Res Arachnes; Gregor_12; Heathcliff_7 poczatek; HongLu_6.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_201.json"
LO, HI = 6862, 6955

RAW = {
"6862": "Piorun: w pełni naładowany.",
"6863": "Zapis jest ukończony. Pozostało... uczynić cię wolnym.",
"6864": '''Jak jawi się moja postać w twoich oczach?
Może w trybach zegara czasu kryje się odpowiedź?''',
"6865": '''Idź wyznaczoną opowieści drogą.
Daj się pochwycić, albowiem tak tylko jest słusznie.''',
"6866": '''Czy pamiętasz moment, gdy po raz pierwszy odetchnąłeś wolno?
Dla mnie... ten moment jest teraz.''',
"6867": '''W tej długiej podróży, w czasach niepokoju,
szukaj nadziei i przyszłości. Odnajdź własną odpowiedź.''',
"6868": '''Choć nie zdołam cię poprowadzić w tę ogniem haftowaną chmurę gwiazd...
W moim uścisku możesz wciąż stać się promykiem światła gwiazd.''',
"6869": "Choć nie zdołam cię poprowadzić w tę ogniem haftowaną chmurę gwiazd...",
"6870": "W moim uścisku możesz wciąż stać się promykiem światła gwiazd.",
"6871": '''Nieszczęście, gdy raz wyceluje,
niezmiennie wraca z ukąszeniem.
Tak człowiek staje się nicością, a zostaje jedynie popiół.''',
"6872": '''Nieszczęście, gdy raz wyceluje,
niezmiennie wraca z ukąszeniem.
Tak człowiek staje się nicością,''',
"6873": "pozostawiając jedynie popiół.",
"6875": "Nawet jeśli muszę zwrócić wszystko…",
"6876": "Podejdź… Przytulę cię mocno…",
"6877": "Prawda, prawda jest tuż przede mną... Hihih, Hihihih, hihih!!!",
"6878": "W takim razie. Przestajesz się poruszać. Uwięziony w zatrzymanym czasie. Na wieczność.",
"6879": "Zejdź mi z oczu...! Jabłko, jabłko...! Gdzie je ukryłeś?!",
"6880": "Weź głęboki oddech... Będzie to twój ostatni.",
"6881": '''Wykonaj Rozkaz: Rozpad. Przejdź przez pył,
uchwyć samotność i posuwaj się naprzód ku bladej, odległej przyszłości.''',
"6882": '''Jeszcze raz i znów, aż dotkniemy płonącej mgławicy...!
Razem, spłoniemy.''',
"6883": "Jeszcze raz i znów,",
"6884": "aż dotkniemy płonącej mgławicy...!",
"6885": "Razem, spłoniemy.",
"6886": '''Spojrzenia ponad wszelką miarą, kule ponad wszelkim liczeniem.
Samotny młot uderza dwadzieścia cztery razy...''',
"6887": "a salwa, niestrudzona w cieniu,",
"6888": "spadnie jak ulewna.",
"6889": "Moje ramię… było już przemienione.",
"6890": "Słuchaj, pewny jesteś, że po tym jeszcze staniesz?",
"6891": "Może przeczytać ci bajkę?",
"6892": "Dobrze, spróbuj to przetrwać... Usmaży cię dokładnie na tyle, by zabić.",
"6893": "Nie powiem, że przyniosłem ci podarunek... Aha! Weź to zamiast niego!",
"6894": "Pozwól... że przedstawię ci ten dwór...",
"6895": '''Jakie nieszczęsne, tragiczne dzieci...
Pozostaje mi jedynie je opłakiwać.''',
"6896": "Widziałeś potwora, hm...? Czy przypadkiem nie wyglądał on <i>tak</i>?!",
"6897": "Nie lękaj się braku blasku.",
"6898": "Zapewniam... ten miecz!",
"6899": "Ten honor!",
"6900": "I ta chwała!",
"6901": "...Nie utraci blasku.",
"6902": '''... Ha! Wygrzebałem prawdziwe trofeum! Teraz każdy turysta, który odmówi współpracy...
zostanie potraktowany zgodnie z Regułą A62GBFE1!''',
"6903": "Razem… gnijemy.",
"6904": "Za późno… Wszyscy już są zauroczeni.",
"6905": "Muheheheheh... Jesteś nowym obiektem testowym?",
"6906": "Ręce precz! ... Nie próbuj rozplatać tych cierni. Tak jest... lepiej.",
"6907": "Kamerdynerzy... Gdzie są zarządcy tego domu? Ty musisz wiedzieć... Zaprowadź mnie do nich, natychmiast!",
"6908": '''Ta wiara to nic prócz pustej nadziei, prawda...?
Odpuść ją i zanurz się łagodnie w głęboką, kojącą noc.''',
"6909": "Strach, groza i niepokój. W cieniu pod twoim łóżkiem czeka... potwór!!",
"6910": "W tym czasie, tym śnie,",
"6911": "i tej fałszywej chwale,",
"6912": "pozbawionej czegokolwiek godnego sentymentu…",
"6913": "nawet olśniewające światła nie zranią ich oczu...",
"6914": '''Wywołuję Administratora... PORAŻKA, PORAŻKA. Restart... ODRZUCONO, ODRZUCONO!
Protokół Przechwycenia... KONTYNUUJ, KONTYNUUJ! KONTYNUUJ WYKONYWANIE PROTOKOŁU!!''',
"6915": "Ty też… zostaniesz wciśnięty do tego worka!",
"6916": "Ja... muszę spotkać Catherine. A wszystko, co stanie mi na drodze, zostanie...",
"6917": "Nawet jeśli świat o tobie zapomni... odzyskam cię.",
"6918": "Dobrze, przypieczę cię aż do trzewi!",
"6919": "Kahahaha! Usmażę cię... aż do samego serca!",
"6920": "Jeden. Dwa. Z każdym wstrząsem ziemi wraca ciężar twojej Karmy.",
"6921": "Ha, będzie z ciebie znakomity podarunek!",
"6922": "Jestem skazany panować samotnie na tym opuszczonym tronie...",
"6923": '''Uciekaj, jeśli chcesz. Moje rozsypujące się kule...
...zamienią twój mózg w fajerwerki, gdziekolwiek biegasz.''',
"6924": "Nie tracę równowagi — bujałem się tylko w tę stronę, żeby na powrocie uderzyć ich jeszcze mocniej!",
"6925": '''Spokojnie—stop. Zostawiłeś... pamiątkę z wycieczki, prawda?
Stój dokładnie tak, jak stoisz... Włożę ci ją teraz!''',
"6926": "Teraz moja kolej, by cię torturować... Potrzebujesz odrobiny prądu w żyłach?!",
"6927": "Koło sansary obraca się raz. I ty natychmiast przestajesz istnieć. Albowiem tak jest istnienie. Albowiem tak jestem ja.",
"6928": "WESOŁE! DZIECI! ZASŁUGUJĄ! NA PODARUNKI!",
"6929": "Te nici bandażują i okuwają mnie... Kiedy w końcu mnie uwolnią?!!",
"6930": '''Jedna kula to za mało...
Aż echa strzałów i kłęby dymu pogrzebią wszystko, co kiedykolwiek pamiętałem...!''',
"6931": "Mogłeś mi pomóc... Zanim się rozpadłem...!",
"6932": '''Podobała ci się Wycieczka po Miasteczku, drogi goś—łobuzie?!
Do widzenia, żegnaj. Żegnaj,
ŻegnajŻegnajŻegnajŻegnaj... Spadaj!!''',
"6933": "Aktywacja Oszalałego E.G.O",
"6934": '''Ty... i wszystko, co deptało mnie pod stopami,
wzniosło tę ścianę między mną a Cathy...''',
"6935": "Wciskam to wszystko do tego worka... i wlokę aż po kres piekieł...",
"6936": "...i pretuję, na ile pozwoli mi siła...!",
"6937": "Odwiedźmy świat cudów.",
"6938": '''Oczyszczenie wszelkiej nietrwałości i obojętności może być niczym.
Mimo to i tak rzucam się w ten świat zamętu.''',
"6939": "Związuję cię dokładnie na tyle.",
"6940": "Aby przeskoczyć do następnego świata… Hurra! Ruszamy!",
"6941": "Tadaa~ Transformacja zakończona! Hah, mamy tu całą łódź!",
"6942": "Będzie szczypać~ Nie zejdzie, gdy już cię pokroję.",
"6943": "Serce poruszone smutkiem pęka... właśnie tak.",
"6944": "Pobiegnij z nurtem i voilà~ Już cię mam!",
"6945": "Z uroczystą łaską przyjmuję tę zasłużoną karę.",
"6946": '''Rozmyślaniem zaciemnię jasne niebiosa nade mną;
poświęceniem wyleję swoją cielesną krew na tę ziemię.''',
"6947": '''Blady blask lampy rozlewa się po starannie złożonym papierze;
kreska pędzla z wiersza staje się loongiem na wyschłym kamieniu kałamarza.''',
"6948": '''Pewnego dnia i ty zaczniesz za nim tęsknić...
za światem, który był nasz. Ah—Aah—!''',
"6949": '''Pewnego dnia i ty zaczniesz za nim tęsknić...
za światem, który był nasz.''',
"6950": "Aa—",
"6951": "Aah—!",
"6952": '''Ten miecz, naostrzony niedotrzymanymi przysięgami...
...musi znać żal głębszy niż jakikolwiek inny...
...gdy nie pozostał już nikt, by podzielić smutek.''',
"6953": "Ten miecz, naostrzony niedotrzymanymi przysięgami...",
"6954": "Musi znać żal głębszy niż jakikolwiek inny...",
"6955": "Gdy nie pozostał już nikt, by podzielić smutek.",
}

scope = json.loads((FALA / "scope.json").read_text(encoding="utf-8"))
entries = scope if isinstance(scope, list) else scope.get("entries", scope.get("data", []))
pool = json.loads((FALA / "pool.json").read_text(encoding="utf-8"))
ego = [r for r in entries if r["fam"] == "EGOvoice"]
expected = {}
en_by_seq = {}
kr_by_seq = {}
addrs_by_seq = {}
for r in ego:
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
print(f"parts_201.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
