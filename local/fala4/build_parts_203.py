# -*- coding: utf-8 -*-
# fala4 parts_203: EGOvoice 7051-7143. Rodion_9 (cyrk/Sheath Melt); Ryoshu_4 (O.S.H.A.R.E./Sanzendaisekai 1:1); Sinclair_10; YiSang_1 (sutra/Trisahasra 1:1); E.G.O Wyzwolenie.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_203.json"
LO, HI = 7051, 7143

RAW = {
"7051": '''Jedynie ja mogę tańczyć ten piękny taniec...
Więc gdy utnę ci kostki...!''',
"7052": "No dalej, miśku~ Tańcz za mną! Tada!",
"7053": "Powiesić ich, spalić ich. Zmieńcie ich kości w popiół.",
"7054": '''Wiem... Męczące było dojście aż tu?
Czemu nie zatrzymasz się na chwilę i nie odetchniesz?
Sam ten widok ogrzeje twe serce.''',
"7055": '''Wszystkie umysły, które opuściły cię, by błądzić... Zgromadzę je w ramionach, przytulę mocno...
i zaniosę do tej mojej wydrążonej zjawy.''',
"7056": "W popiół… W pył…",
"7057": "Zamarznij… a bólu nie będzie.",
"7058": "Hmm... Ach, fujka. Nawet nie warte zamiany w perłę!",
"7059": "Wszystko zostanie stracone, tak jak zapisano.",
"7060": '''Ahahaha! Zaostrzę to na tyle, by skrało...
Wszystko dla bardziej krwawego, soczystego odcienia czerwieni...!''',
"7061": "No więc, Rodya. Skrzywdź ich własnymi rękami. Fuhu, tada!",
"7062": "Kto to będzie? Ty, czy... ty? Który z was spłoni z większą gracją... Ciekawi mnie?",
"7063": '''Wyglądasz na strasznie zajętego... Ale naprawdę, zatrzymaj się na chwilę.
Spójrz! Te maluchy aż się pchają, by pójść z tobą.''',
"7064": '''Muszę coś trzymać... ściskać to własnymi dłońmi... cokolwiek.
Nie chcę zostać wydrążona tak, jak teraz!''',
"7065": '''O.S.H.A.R.E.
(Obligate style hearkens aflame this robust earth.)''',
"7066": '''O.S.H.A.R.E.
(Overcome the Searing Hellfire for Araya, to Reality's Extinction.)''',
"7067": "I ten płomień to artystyczna ekstaza.",
"7068": "No, czas skosztować.",
"7069": "Zawsze... śledziłam cię wzrokiem.",
"7070": "No dalej, otwórzcie szeroko. Rozluźnijcie się i wlejcie ten napój w gardła, heheh.",
"7071": "No to dobrze. Otwórzcie szeroko, wszyscy.",
"7072": "Jedynie ja poruszam się w tych falach. ... Roztrzaskajcie się.",
"7073": "Rozprosz się. Do tej plugawości przyciągnięte będą wszystkie spojrzenia.",
"7074": '''Uraza, pokuta... wszystko to na nic.
Jedynie sięgałam, by uchwycić coś, cokolwiek.''',
"7075": "Trzy odcięcia: Przekuj przeszłość tysiąckroć, by ją przeciąć, cofnij przyszłość tysiąckroć, by ją rozedrzeć, rozeszarpnij kṣaṇę obrotu o kolejne tysiąc. Sanzendaisekai (三千大世界).",
"7076": "Trzy odcięcia:",
"7077": "Przekuj przeszłość tysiąckroć, by ją przeciąć,",
"7078": "cofnij przyszłość tysiąckroć, by ją rozedrzeć,",
"7079": '''rozeszarpnij kṣaṇę obrotu o kolejne tysiąc.
Sanzendaisekai (三千大世界).''',
"7080": "Ogień pożerający wszystko…",
"7081": "Czas służyć jako pożywka... Heh.",
"7082": "Nikt jednak nie przyszedł cię ratować... Kehehe.",
"7083": "Zaczyna cię brać senność... co nie?",
"7084": "Siedź cicho... Nabiję cię na tę świetlówkę!",
"7085": "Pogarda...! Pulsuj, eksploduj tym parzącym, przebijającym obrzydzeniem!",
"7086": "Wdech... i wydech... a ból nie ustępuje...",
"7087": "Zniszcz przyszłość zrodzoną z gwiazd.",
"7088": "Trwaj w świetnej przeszłości.",
"7089": "Rozetnij wszystko pojedynczym ciosem Bhadrakalpy.",
"7090": "Sanzendaisekai (三千大世界).",
"7091": "Jeśli mogę odciąć to własnymi rękami…",
"7092": "Zgniotę cię…",
"7093": "To jest o-o-stateczne…! Whoa, uaaahh…",
"7094": "Zetnę cię... wraz z drzewami.",
"7095": "Twoja słabość jest zapisana... Właśnie tutaj!",
"7096": "Gdybym tylko mógł zebrać cały smutek i wszystkie łzy, i zapłakać za nich...",
"7097": '''Czemu więc nie spróbujesz nabijać się na nią sam.
Poczuj, jak to jest, gdy ktoś cię przeklina...''',
"7098": "Skuty z ziemią się stałem, ale... by cię objąć, znoszę ten bezkresny spadek.",
"7099": '''Wiem, że boli, ale proszę, przestań się szarpać...!
Obiecuję — nic nie stworzy tak intrygującej muzyki, jak człowiek...
Nic!''',
"7100": "Wiem, że boli, ale proszę, przestań się szarpać...!",
"7101": '''Obiecuję — nic nie stworzy tak intrygującej muzyki, jak człowiek...
Nic!''',
"7102": "Ty także będziesz ofiarą żywą.",
"7103": "Uff… Wszystko… strawione…",
"7104": "Trzeba było uważać na kroki w lesie...!",
"7105": "Ruina, dewastacja, ruina...! @#()*!%&#@&(!*)",
"7106": "Skoro cię rozedrano, zaszyję cię! Hihi... Podejdź tutaj!",
"7107": '''Ziemia nie zna kary za twe grzechy.
Zamknij oczy, teraz. Przyjmij odwety niebios.''',
"7108": '''Tędy, jeszcze trochę bliżej... Hahah! Idealnie!
Ten krzyk, wplatający się w akord nonowy! Taka cudowna... harmonia.''',
"7109": "Tędy, jeszcze trochę bliżej...",
"7110": '''Hahah! Idealnie!
Ten krzyk, wplatający się w akord nonowy!''',
"7111": "Taka cudowna... harmonia.",
"7112": "Powiedz mi, czym jest twoim zdaniem ideał.",
"7113": "Palę to, co chcę palić.",
"7114": "Jeśli szukasz fortuny—módl się z całą szczerością.",
"7115": "Jakie czarujące barwy… Ta droga konsekwentnie krzyżuje wszelkie próby zapamiętania jej.",
"7116": "Boję się, że ten sączący się deszcz przeciekać będzie przez parasol.",
"7117": "To portret tej osoby. Chcesz się przyjrzeć... odrobinę bliżej?",
"7118": '''Poczuję ciężar lufy, spoczywający na moich trzewiach.
Niech przeklęta kula przebije je na wylot...!''',
"7119": "Rozszarpnij teraźniejszość tysiąckroć. Rozszarpnij przyszłości rzucone na odłamki o kolejne tysiąckroć. Na koniec zrujnowana przeszłość legnie roztrzaskana — konstytucja wszechświata w ślad za jedynym, nieuchronnym obrotem—Trisāhasramahāsāhasra.",
"7120": "Rozszarpnij teraźniejszość tysiąckroć (一千).",
"7121": "Rozszarpnij przyszłości rzucone na odłamki o kolejne tysiąckroć (二千).",
"7122": "Na koniec zrujnowana przeszłość legnie roztrzaskana,",
"7123": '''konstytucja wszechświata w ślad za jedynym,
nieuchronnym obrotem—Trisāhasramahāsāhasra (三千大天)!''',
"7124": "Pierwszy Dzwon Śmierci. Przybywam z nekrologiem, albowiem twój stos pogrzebowy zajmie się w żałobnej salwie motyli! ... A po nim nie zostanie nic.",
"7125": "Dla umarłych bije pierwszy dzwon.",
"7126": "Przybywam z nekrologiem,",
"7127": "Bo twój stos pogrzebowy zajmie się w żałobnej salwie motyli!",
"7128": "... A po nim nie zostanie nic.",
"7129": "Ono… zamieni wszystko w popiół.",
"7130": "Wypowiedz mi swoje życzenie… Wyraź swą żarliwość…",
"7131": "Nawiasem mówiąc, zaułek jest otwarty.",
"7132": "Jest zbyt zimno... a krople deszczu tylko gęstnieją.",
"7133": "Odejdź natychmiast, natręcie! Opuść to miejsce...!",
"7134": "Nie ma nic; ani odłamków wspomnień, ani potrzeby w nie zaglądać... ogień, tylko ogień!",
"7135": '''Niech mnogie światy pięciuset tysięcy
nayuta asaṃkhyeya znowu się zabarwią.''',
"7136": '''W nich przyjdę odwiedzić siebie,
rozbitego na kalapy,
którego niezliczone kalpy przyszłości legły rozszarpane.''',
"7137": "Historie mnie samego, zmielone w pył, w końcu się rozpraszają... i spotka je zagłada.",
"7138": '''Punkty proksymalny i dystalny przecinają łuk,
ssawka motyla przeszywa obwódkę nektarników.''',
"7139": "I przy pochówku,",
"7140": "Moje liniowe ja uśpi okrąg.",
"7141": "Wyzwolenie E.G.O",
"7142": "Złam klatkę ptaka,",
"7143": "I bądź wolny.",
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
print(f"parts_203.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
