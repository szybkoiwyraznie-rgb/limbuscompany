# -*- coding: utf-8 -*-
# fala4 parts_69: Announcer 6677-6768 (tl_input_69; Yesod_16 6677-6680, Yisang_6
# 6681-6709, Yuri_9 6710-6738, ZigongZilu_30 6739-6768). Seqy 6769-6772 (EGOvoice
# Voice_EGO_Common_998) POMINIĘTE — nienależą do rodziny Announcer.
# Kanon: Yesod pedant (Anomalia, podręcznik, «trzymajcie się»); Yisang poetycki archaiczny
# (towarzysze/벗, Kierowniku, groby/szpik/motyl/gałąź); Yuri niepewna fem (Dante, pan,
# dziennik zarządzania, Anomalia, Der Freischütz EN 1:1, „Tu Yuri..."); ZigongZilu duet
# Hongyuan: Zigong strateg formalny (mój pan, strateg, rydwany+armaty, bandaże stazy) +
# Zilu rycerski krótki; Hongyuan/Zigong/Zilu EN 1:1; wielogłos „- ” per EN (zestaw niżej).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_69.json"
LO, HI = 6677, 6768

RAW = {
"6677": "Jeden z pracowników odniósł śmiertelne rany. Wszystkie śmierci są bez znaczenia, jak lubię powtarzać. Teraz najlepiej wypracować sposób łagodzenia tych strat.",
"6678": "Jeden z pracowników jest w stanie krytycznym. Stłumcie Anomalię, zanim poniesiecie większe straty.",
"6679": "Wiem, że większość pracowników jest pod obecnym czasem pod dużym stresem. Zakończmy prędko tę bitwę.",
"6680": "Żaden zwrot nie jest tak bez znaczenia i nieefektywny jak tamto «trzymajcie się». Dlatego odmawiam go wypowiedzenia.",
"6681": "O. Roztropna decyzja.",
"6682": "Precyzyjny ruch.",
"6683": "Pozostajemy w nieznacznej przewadze.",
"6684": "Mówią, że rany posuwają wzrost. Wierzę, że moi towarzysze są tego zdolni.",
"6685": "Z czasem wrócą. Przez tę krótką chwilę... odpocznijcie, jak trzeba.",
"6686": "Wasze oblicza zdają się jasne i ożywione.",
"6687": "Czuję upiorną obecność...",
"6688": "Będę oczekiwał bitwy bez żalu.",
"6689": "Nie chwiejcie się. Dopóki pozostaje ostatnia krwinka, życie jakoś zostanie zachowane.",
"6690": "Sytuacja przypomina hubkę. Nie będzie trwać wiecznie, więc dobrze będzie pokazać zdecydowanie.",
"6691": "Ah... To było raczej... zdumiewające... Z pewnością mieliście swoje powody.",
"6692": "Choć to nie był wybór, jakiego dokonano by w zwykłych okolicznościach... Wierzę, że mieliście swoje powody.",
"6693": "To serpentyn trudów... Zamiast rozpraszać się, rozsądniej może zawrócić i szukać nowych ścieżek, Kierowniku.",
"6694": "Chwieją się jak jesienny wiatr. Sytuacja po naszej korzyść, nieprawdaż?",
"6695": "Więc gałąź ulega załamaniu.",
"6696": "Gałąź w końcu pękła. W takim stanie nie udźwignie nawet ciężaru motyla.",
"6697": "Mm, wyczuwa się osobliwą energię. Może warto by uważnie rozpoznać, co się dzieje.",
"6698": "Od nich... dociera do mnie woń grobów.",
"6699": "Czuję, jakby upiorna siła wnikała w mój szpik.",
"6700": "Mam przeczucie, że wkrótce płuca napełnią się czymś ciężkim...",
"6701": "...To ja, Yi Sang.",
"6702": "Ich performans w tak niedawnym starciu był nad wyraz dobry.",
"6703": "Z lekkością jednym zamachem zmiateli wszystkich stojących naprzeciw.",
"6704": "Znakomicie. Nie mam powodu dodawać więcej słów.",
"6705": "To był wybór najbardziej idealny, Kierowniku.",
"6706": "To był dość mocny wstrząs. Czy moi towarzysze cało?",
"6707": "Ta wymiana była śmiertelna... Obawiam się, że nie będzie drugiej szansy, Kierowniku.",
"6708": "Krew to nie urzekające widzisko... Nie cieszy mnie widok krwawiących towarzyszy.",
"6709": "Moi koledzy zdają się bezwitalni. Niekorzystnie byłoby kontynuować natarcie.",
"6710": "To była odpowiednia metoda zarządzania. Jaka ulga.",
"6711": "Ostrze ładnie tnie... Chyba to była ich słabość, co?",
"6712": "Sytuacji nie da się nazwać idealną... Ale wiem, że dacie radę!",
"6713": "Ostrożnie... Ludzie z uszkodzonym umysłem lub ciałem, nawet jeśli to wasi przyjaciele, są nieprzewidywalni...",
"6714": "D-Dante... pan naprawdę zdoła ich przywrócić... prawda...?",
"6715": "Hej, wyglądacie na podniesione nastroje.",
"6716": "Dante... Co powiesz na krótką przerwę dla Grzeszników...?",
"6717": "Czy nagrywarka działa? Czy mówić przez tutaj...? Oh, powodzenia!",
"6718": "Nie wiem, na ile będę pomocna... ale postaram się.",
"6719": "Teraz musicie się skupić. Stawcie czoła, do końca.",
"6720": "Może inna metoda zadziałałaby lepiej przeciw tej Anomalii...",
"6721": "Oh... To nie wyglądało dobrze. Trzeba to zanotować w dzienniku zarządzania...",
"6722": "To totalny chaos... Tak jakbym... znów prawie słyszała syreny...",
"6723": "Tamta Anomalia — najpierw zadbajmy o tę.",
"6724": "Odarliście jedną część! Teraz chyba pójdzie łatwiej.",
"6725": "Trzeba będzie też zanotować, jak zarządzać Anomaliami z brakującymi częściami...",
"6726": "Wroga Anomalia wygląda na rozkręconą. Lepiej podchodzić do tego ostrożnie.",
"6727": "Ups?! Chyba opadły z sił...! Czy to nadeszła nasza szansa?",
"6728": "Gorzki posmak w ustach... Zawsze tak jest tuż przed niebezpieczeństwem...?",
"6729": "Zaraz nadejdzie potężny atak...! Dacie radę, prawda?",
"6730": "Tu Yuri... Nie przypuszczałam, że każe mi się robić coś takiego...",
"6731": "Powoli, ale posuwacie się naprzód. Nie poddawajcie się...!",
"6732": "Tyle naraz... Jak u Der Freischütz...",
"6733": "Woah! Jak to zrobiliście? Zupełnie mnie to zaskoczyło...!",
"6734": "Chyba wasz wcześniejszy atak trochę ułatwił sprawę... Super!",
"6735": "O Boże...! Wszyscy okej?",
"6736": "To był strasznie mocny atak... Chcę tylko, żeby wszystkim było dobrze...",
"6737": "Wszyscy okej...? Ten atak wyglądał na bolesny...",
"6738": "O nie... Wyglądacie mocno poturbowani...",
"6739": "... Skuteczny cios.",
"6740": "- ... Słusznie.",
"6741": '''„- Choć trzymacie przewagę, zarozumiałość chwyta porażkę z paszcz zwycięstwa.
„- ... I co z tego?
„- Chcę powiedzieć, że muszą zachować czujność— Naprawdę muszę to dla was przeliterować?''',
"6742": '''„- Ognisko w ich oczach wciąż płonie.
„- Naprawdę jesteście oddani temu kursowi? Wtedy nie będzie to wola niebios, która wygra tę bitwę; będzie to wasza własna.''',
"6743": '''„- Dziura w waszych defensywach. Zapłonicie ją?
„- Rozsądniej byłoby ją wykorzystać, jednak...
„- Nasz pan pomógłby im.
„- ... Dobrze. Zajmijcie się rannymi.''',
"6744": '''„- ... To była z pewnością pomyłka.
„- Owińcie ich bandażami stazy.''',
"6745": '''„- Pomyłka, czy zamierzony skutek?
„- Jeśli zamierzenia nie da się wydedukować, trzeba najpierw rozważyć jego użycie.''',
"6746": '''„- Zastosowali podstępy.
„- Obserwujcie ich uważnie. Może to być ruch trudny do przyskrócenia.''',
"6747": '''„- Nawet najskuteczniejszy żołnierz jest bezużyteczny w rękach tępego dowódcy. Obejrzyjmy najpierw pole bitwy.
„- Już zrobione. Reszta... to nic, czego nie rozwiąże miecz.''',
"6748": '''„- Nasz pan widzi w was wiele. Oddajcie wszystko.
„- Heh. Nie podciśnijcie sobie presji perfekcji; nasz pan nie karcza za drobne przyczyny.''',
"6749": '''„- Stoją na krawędzi trzech tysięcy metrów spadania.
„- A jednak stoi im ledwie kilka kroków do celu. Muszą przejść ostatni odcinek, by nie żałować.''',
"6750": '''„- Rzekomy cios.
„- Zilu. Czemu niepotrzebnie komentujecie to, co sami mogą zrozumieć?
„- ... Ugh.''',
"6751": '''„- ... Może najpierw trzeba przeanalizować skład naszych wojsk.
„- Jeśli to okaże się niewykonalne, trzeba najpierw ustalić strategię.''',
"6752": '''„- Ja... przegrałem w rozgrywce?
„- Sam Hongyuan roi się od tysięcy talentów, a i dróg do ośmieszenia waszych taktyk nie brakuje.
„- Mógłbyś być trochę dyplomatyczniejszy w słowach.
„- To ty.''',
"6753": "Wróg chwieje się jak pijany próżniak pod ciosami. Teraz byłaby najstosowniejsza pora, by ugruntować swoją dominację w bitwie.",
"6754": "- Hm. Połamaliście im skrzydła.",
"6755": '''„- Jest istotna różnica sił.
„- Oczywiście. Jak kula śniegu tocżąca się w dół zbocza, przewagi naszych sojuszników będą rosnąć wykładniczo.''',
"6756": "- Teraz ich strategia odsłonięta.",
"6757": "Ich działania przeczą im samym. To rzadka sposobność; wykorzystajmy ją, by utrwalić zwycięskie wiatry dla naszych bojowych sztandarów.",
"6758": '''„- Dość tajemnicza strategia. Lecz rozwiązanie, by ją przebić, na pewno istnieje.
„- Bez rozwiązania jednak nasi sojusznicy są w niepewnym położeniu jak odsłonięta świeca przed potężnym porywem.''',
"6759": '''„- Ich forma z pewnością potężna, lecz wystarczy odczytać ich zamysł. Płytkie posunięcie.
„- Nie opuszczajcie gardy, Zigong.''',
"6760": '''„- Jestem Zigong, strateg i prawy oficer mego pana. Na jego rozkaz przejmę dowodzenie waszą jednostką.
„- ... Jestem Zilu.''',
"6761": "Choć nie odwróciliście wielkiego nurtu... to był dobry ruch.",
"6762": '''„- Hmph, jest wielu, co umieją machać klingą. Liczy się, czy ich klinga podąża ścieżką.
„- Chwalcie po prostu, jeśli podobał wam się ten popis, Zilu. Nie pojmuję, czemu powstrzymacie pochwałę dla godnej pochwały czynu.''',
"6763": "Ten ruch bierze i ich armaty, i rydwany. Wasz manewr przewyższa moje oczekiwania.",
"6764": "Oderwaliście im kończyny. Teraz bierzcie za gardło.",
"6765": '''„- Ngh. Czy weszliśmy prosto w zasadzkę wrogów?
„- Wycofać ludzi. Ja—
„- ... Nie, manewrem wyciągnę nas z tego tarapatu.''',
"6766": '''„- Nie bądźcie tak przygnębieni. Niektórych rzeczy nie da się poznać bez zderzenia z nimi z czoła.
„- Czy jednak musieli stawiać czoła im własnym życiem?''',
"6767": '''„- Sytuacja jest... rzeczywiście dość niekorzystna.
„- Zniszczcie wszystko, co staje wam na drodze, i problem zniknie.
„- ... Mówisz na serio?''',
"6768": '''„- Mm. Przed waszą ścieżką leży ciemny cień; promień światła trzeba najpierw odnaleźć, by iść naprzód.
„- Czy twoje metafory muszą być tak rażące?
„- ... Hm, może było to dla ciebie zbyt trudne do pojęcia.''',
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
print(f"parts_69.json OK: {len(parts)} wpisów (expected {len(expected)}; EGOvoice 6769-6772 pominięte); token+break+LEN parity EN↔PL ✓")
