# -*- coding: utf-8 -*-
# fala4 parts_66: Announcer 6389-6484 (tl_input_66; Sinclair_4 6389-6393, Sode_90003
# 6394-6407, Sweepers_47 6408-6439, Sweepers_48 6440-6471, Tiphereth_33 6472-6484).
# Kanon: niemieckie wtrącenia Sinclaira 1:1 (Was ein mächtiger Angriff / Das war knapp);
# Sode: Pani Alyssa, K Corp. Ampule, Maestro, Ring Nursefather, Hohenheim EN 1:1;
# Sweepers_47 = czysty gibberish numeryczny EN 1:1 (kopiowany z scope, <size> zachowane);
# Sweepers_48: Sweeperzy/Zaułki/Hongyuan/Heishou EN 1:1, rejestracja zamieszkania, paliwo,
# Matka, Dzień Restrukturyzacji; Tiphereth_33 duet: Tiphereth + drugi głos, Licznik
# Qliphoth, Sephirah, Centralne Dowództwo, Dziennik Obserwacji; wielogłos „- ” per EN.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_66.json"
LO, HI = 6389, 6484
GIBBERISH = set(range(6408, 6440))  # Sweepers_47 numeric EN 1:1

RAW = {
"6389": "Was ein mächtiger Angriff… Jak możecie być tak silni?",
"6390": "Hngh?! J—nawet mnie to zabolało…",
"6391": "Das war knapp…",
"6392": "Oh, umm… Czy nie lepiej byłoby się wycofać i zebrać siły, Kierowniku?",
"6393": "Oh nie… Kiedy wszyscy tak się poszarpani? Co można zrobić…",
"6394": "Pani Alyssa... Co pani teraz robi...!?",
"6395": "Potwierdzono stan nagły poziomu B2! Proszę wstrzyknąć rannym ampulkę K Corp. zgodnie z protokołem.",
"6396": "Co to w ogóle... parametry bojowe Sinclaira...!",
"6397": "Oni... oni nie podołają takiej sile z dwóch wrogów naraz...! J-jest jakiś sposób, by to przeciąć...!",
"6398": "Wyrżnął ich wszystkich jednym ciosem...",
"6399": "... Aktualizacja prognozy bitwy... „Dominacja”. Sinclair, jak ty w ogóle...?",
"6400": "Wsparcie dowodzenia powiercie mnie. Do dzieła, skończmy to, zanim tu przybędzie Ring Nursefather.",
"6401": "Wykryto reakcję spalania w manikinach ze zwłok! Zniszczcie je, nim zostaną w pełni uaktywnione!",
"6402": "Miecz świszczy gwałtowniej niż przed chwilą... Ograniczcie ją maksymalnie, nim— Nim ostrze ruszy na was z większą furią!",
"6403": "Zaraz, to rozpoznaję z raportu pośmiertnego—ah! P-pozostańcie w gotowości i nie atakujcie! Nie uderzać na nią teraz!",
"6404": "Hohenheim zrobił to dobrze... Cel zostanie wkrótce zneutralizowany.",
"6405": "Waszym przeciwnikiem jest... Maestro. ... Podobno tej walki nie da się uniknąć. Wszyscy, dajcie z siebie wszystko...!",
"6406": "Stan sojusznika...! Szybko, zniszczcie tę effigię!",
"6407": "Wykryto atak we wszystkich kierunkach...! To nie mieści się w zasięgu uniku—musicie przeciwstawić mu się z całej siły...!",
"6440": '''„- Rejestracja zamieszkania... właśnie wygasła.
„- Wygasła! W takim razie to nic więcej niż śmieć do zebrania i utylizacji!''',
"6441": "Hak zapada się bez oporu. Paliwo da się ekstrahować ze stosunkową łatwością.",
"6442": '''„- Odkąd pamiętam... taka spokojna pora posiłku.
„- Nikt przed nami nie rokuje szansy wytrzymania fal. Dziś będzie noc wyłącznie Sweeperów i nikogo innego — noc całkowicie nasza.''',
"6443": '''„- Słyszę ich! Głosy sąsiadów donośne i wyraźne!
„- W przeciwieństwie do nas, którzy odzyskaliśmy paliwo sąsiadów i rodzin i znów jesteśmy nienaruszeni, oni są wyczerpani.
„- Sposobność, by wznowić nasz marsz.''',
"6444": "Spadamy! Lecimy! Runiemy! Zachowajcie ostrożność, drodzy sąsiedzi, by i was nie porywało i nie wymiatało w<size=90%>lo</size><size=80%>lo</size><size=70%>o!!!</size>",
"6445": '''„- Życie kolejnego sąsiada dogasło. Ogarnia mnie niewyrażalny smutek po tej tragedii.
„- Zbierać! Trzeba chociaż zebrać i znaleźć zastosowanie dla resztek paliwa naszych poległych sąsiadów!''',
"6446": "Nasi sąsiedzi przybyli z bakami pełnymi paliwa. To bardzo krzepiąca wiadomość.",
"6447": '''„- Zdaję się, że znaleźliśmy się w opałach.
„- Nieważne! Nasz cel jest jeden, a i kierunek, którym musimy podążyć, także!''',
"6448": '''„- Koniec zmiany! Czas po robocie! Czas wrócić do den—nasze dzieci czekają!
„- P-pospieszmy się z powrotem... Pokazywanie naszych form za dnia... może niepokoić mieszkańców Zaułków.''',
"6449": '''„- Nasi sąsiedzi wszyscy ucztowali do syta.
„- Radość Matki! Już teraz zdaję się ją czuć!''',
"6450": '''„- Krąży pogłos, słyszany od rodziny, że w Hongyuan wkrótce powtórzy się tragedia bratobójcza.
„- Żałosna sprawa, tak, lecz w niej kryje się dla nas sposobność! Liczba miejsc naszych uczt wzrośnie!''',
"6451": '''„- Jak się miewają dzieci waszego sąsiada, drogi sąsiedzie?
„- Widzę wiele zmartwień... Nagabuję ich, by zaklinali nasze den z powodu wścibskich nieznajomych... a mimo to zapominają.
„- Wychowanie młodzieży to zawsze uciążliwa sprawa.''',
"6452": '''„- M-my jesteśmy dziś trzecia fala?
„- Jesteśmy. Noc dobiega końca. Godzina uczt naszych rodzin i sąsiadów zbliża się do finiszu.''',
"6453": "Potwierdzam aktywny okres rejestracji zamieszkania. O-obczamamy się.",
"6454": "Zatrzymać się! Zatrzymać się natychmiast! Nad sufitem leży siedziba! Wyjmijcie hak, drogi sąsiedzie!",
"6455": '''„- Musimy oczyścić Zaułki ze wszystkiego, co nieupoważnione. Opłakujcie śmierć rodziny, lecz nie oglądajcie się za siebie.
„- Naprzód! Naprzód! Wiecznie naciskamy!''',
"6456": "Uczta została nam podana. Kieruję wszystkich sąsiadów potrzebujących posiłku ku tej uczcie.",
"6457": "Rozburzono strukturę nieupoważnioną.",
"6458": '''„- Rozbieraj! Rozwalaj! Rozpuszczaj! Radosna, suto uczta!
„- Za wcześnie na ekscytację... W Zaułkach wciąż leży mnóstwo śmieci do wyczyszczenia.''',
"6459": '''„- Anomalia! Nie w porządku! Ci, co tarasują nam marsz, wykazują odstające znaki!
„- Lecz nie wolno się zatrzymać... Ruszajmy... ostrożnie.''',
"6460": "Ci, co tarasują nam marsz, są wyczerpani! Wymiataliśmy ich w odpowiednim czasie!",
"6461": "Dzień Restrukturyzacji wkrótce się rozpocznie. Prosimy uważać na zmienne ruchy budynków, drodzy sąsiedzi.",
"6462": '''„- Słyszę ich! Czy to wołają nasi sąsiedzi...?
„- To nie jest żaden dźwięk naszych sąsiadów. Bądźcie czujni. Naprzód może być Heishou. Przygotujcie się na konfrontację.''',
"6463": '''„- Wymiatać! Godzina żąda od nas wymiatania do czysta!
„- Ulice Hongyuan faktycznie zrobiły się burzliwe w ostatnich czasach—lecz ramię w ramię z naszymi sąsiadami przezwyciężymy tę przeciwność.
„- O-by życzliwe nam było dziś czyste i bezpieczne wymiatanie...''',
"6464": "Śmieć potwierdzony! Zebrać! Utylizować!",
"6465": '''„- Cóż za wspaniała uczta. Dziękuję za tę szczodrość.
„- P-pomaganie sobie tak nawzajem... tworzy szczęśliwe rodziny, szczęśliwych sąsiadów i szczęśliwe dzieci.''',
"6466": "Oblężenie! Godzina dostatku nadeszła!",
"6467": "Nie gubcie kierunku! To właśnie tutaj jest miejsce uczt! Napełnijcie baki paliwa do cna, nim ruszycie, drogi sąsiedzie!",
"6468": '''„- Znów?!
„- Za wielu naszych sąsiadów poległo. Noce Hongyuan i tak bywają długie... Czemu ci ludzie... zamierzają także naruszać naszą?''',
"6469": '''„- Noce wczorajsze, dzisiejsze i jutrzejsze... Powinny należeć do nas. Dla nas.
„- Liczne frakcje spierają się o panowanie nad ulicami nawet o tak późnej porze. Trzeba donieść Matce, zanim nasze rodziny zaczną głodować.''',
"6470": "Ktoś staje między rodziną a jej ucztą...",
"6471": '''„- Zator! Zator! Droga zatyka się na amen!
„- Zwłoka tu... skutkuje niedomkniętym wymiataniem. Nacierajmy, moi sąsiedzi!''',
"6472": '''„- Widzisz? To proste. Sprawdź Dziennik Obserwacji, zobacz, na co są słabe, i atakuj tym.
„- Zdaje się, że przeczytano Dziennik Obserwacji. Dobra robota.''',
"6473": '''„- Dobrze. To była odpowiednia forma ataku dla stojącego celu tłumienia. Dobra robota.
„- Tiphereth? Nie trzeba ich chwalić za robienie minimum.''',
"6474": '''„- Tłumienie idzie dobrze. Powinno udać się ogarnąć wszystko z powrotem, zanim powstałaby wielka strata.
„- Cieszę się, że nie musimy się tym teraz martwić. Dobra robota.''',
"6475": '''„- ... Jak? Sądziłam, że to będzie kolejne całkowite niepowodzenie...
„- Powiedziałem, że dadzą radę. Po prostu spłacają naszą wiarę sukcesem.
„- Nie, ja—
„- Wciąż próbowali i nigdy się nie poddali. A to jest tego rezultat, prawda?''',
"6476": "Jeden z pracowników zdaje się źle się czuć. Wciąż jest czas go ratować, jeśli poświęcicie mu uwagę teraz.",
"6477": '''„- Nie spodziewałam się, że będziecie lepsi od Górnych Sephirot... Mogliście ich uratować, gdybyście poświęcili im więcej uwagi.
„- Patrzenie na takie wydarzenia bardzo mnie martwi.''',
"6478": '''„- Wszyscy są znacznie bardziej zmotywowani niż zwykle. To rzadki nastrój tutaj, więc rozgrzewa.
„- Może po prostu niepotrzebnie się ekscytują. Niewiele to szkodzi.''',
"6479": '''„- Pracownicy nie wyglądają zbyt radośnie. Coś się stało, Tiphereth?
„- ... Skąd mam wiedzieć? «Pracownicy nie wyglądają zbyt radośnie» to tu w zasadzie zwykły dzień pracy.
„- Mm... To prawda.''',
"6480": '''„- To ja powinienem dowodzić pracownikami... Centralny Departament... już nie istnieje...
„- Nie smuć się. Następnym razem stanie się coś dobrego.''',
"6481": '''„- Tłumienie zakończone. Wszystko nareszcie wraca tu do normy.
„- Dobra robota, wszyscy. Ty też, Tiphereth.
„- Uf... Chciałabym, by kiedyś i dla nas wszystko się skończyło.
„- Wtedy będziemy wyczekiwać odpoczynku, śpiewając pieśń naszej ojczyzny.''',
"6482": '''„- Mówi Centralne Dowództwo.
„- Rozpoczynamy tłumienie. Wiem, że robimy to cały czas, ale nie zapomnijcie zachować czujności.
„- Wiem, że wszyscy dacie z siebie wszystko.''',
"6483": '''„- Wiem, że wszystkim się uda. Jak zawsze.
„- I możecie też zawieść. Jak zawsze.''',
"6484": '''„- To prawie jak pozostał tylko jeden słupek Licznika Qliphoth... dla trzech osobnych jednostek izolacyjnych naraz...
„- Nie martw się zbytnio, Tiphereth. Zdołali doprowadzić nas tak daleko, więc jestem pewien, że na końcu także podejmą właściwą decyzję.''',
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

# Sweepers_47 numeric gibberish: EN 1:1 verbatim (numbers, "- " prefixes, <size> tags).
for k in map(str, GIBBERISH):
    RAW[k] = en_by_seq[k]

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
print(f"parts_66.json OK: {len(parts)} wpisów (expected {len(expected)}; gibberish EN 1:1: {len(GIBBERISH)}); token+break+LEN parity EN↔PL ✓")
