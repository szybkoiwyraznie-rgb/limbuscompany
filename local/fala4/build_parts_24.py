# -*- coding: utf-8 -*-
# fala4 parts_24: AbEvents seq 2329-2425 (bez 2374 - brak w inpucie). ResultLog a1c6p2/a1c6p3/a1c7p3/a1c971/a1c9p1/pilgrimage + ogólny AbEventsResultLog. Kanon: gains=zyskuje, loses=traci, heal=odzyskuje, HP=PŻ, SP=Poczytalność, Encounter=Spotkanie, Stagger=Oszołomienie (wpada w Oszołomienie), Tremor=Wstrząs, Offense Level Up=Wzrost Poziomu Ataku, Core=Rdzeń, Parts=Części, All Identities=Wszystkie Persony, Rose Hunter=Łowca Róż, Catherine 1:1 (obie dłonie), Distorted Hohenheim EN 1:1 + pasywy EN 1:1 w 「」.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_24.txt"
OUT = ROOT / "fala4" / "parts_24.json"

RAW = {
"2329": "Podwaja wielkość podniesienia progu Oszołomienia, wliczając w to wspomniany efekt od wybuchu Wstrząsu, dla <color=#ebcaa2>[{0}]</color>",
"2330": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} [{1}]/% w następnej turze",
"2331": "<color=#ebcaa2>[{0}]</color> otrzymuje {1} obrażeń Poczytalności",
"2332": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} [{1}]/%",
"2333": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} [{1}]/% w następnej turze",
"2334": "<color=#ebcaa2>[{0}]</color> przywraca Rdzeniowi i Części {1} PŻ",
"2335": "<color=#ebcaa2>[{0}]</color> odzyskuje {1} PŻ i {2} Poczytalności",
"2336": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} [{1}]/%",
"2337": "<color=#ebcaa2>Wszyscy Grzesznicy zyskują</color> {1} {0} na pozostałą część Spotkania",
"2338": "<color=#ebcaa2>Wszyscy Grzesznicy</color> odzyskują {0} Poczytalności",
"2339": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} {1}/% na pozostałą część Spotkania",
"2340": "<color=#ebcaa2>Wszyscy Grzesznicy zyskują</color> %{1} {0}/% na pozostałą część Spotkania",
"2341": "<color=#ebcaa2>[{0}]</color> odzyskuje {1} Poczytalności",
"2342": "[{0}] zyskuje %{3} {2}/% na {1} tur(y)",
"2343": "Obie dłonie każdej Catherine zyskują %{2} {1}/% na {0} tur(y)",
"2344": "[{0}] <color=#80c9ff>odzyskuje pełną Poczytalność</color>",
"2345": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#80c9ff>odzyskują {0} Poczytalności.</color>",
"2346": "[{0}]: {1} zmienia się w {2}",
"2347": "Grzesznik {0} <color=#e30000>otrzymuje obrażenia równe 15% swoich maks. PŻ</color>",
"2348": "Łowca Róż zyskuje <color=#f8c200>3 Wzrosty Poziomu Ataku i 3 Wzrosty Poziomu Obrony</color>",
"2349": "Łowca Róż zyskuje <color=#e30000>3 Spadki Poziomu Ataku i 3 Spadki Poziomu Obrony</color>",
"2350": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#fe4b48>otrzymują {0} obrażeń Poczytalności</color>",
"2351": "<color=#ebcaa2>[{0}]</color> <color=#e30000>otrzymuje {1} obrażeń PŻ</color> oraz <color=#80c9ff>odzyskuje {2} Poczytalności</color>",
"2352": "<color=#ebcaa2>[{0}]</color> zyskuje %{2} [{1}]/% co turę",
"2353": "Pasywna równowagi Distorted Hohenheim 「Adaptation」 słabnie, stając się 「Maladaptation」",
"2354": "Pasywna tarczy Distorted Hohenheim 「Defense Mechanism」 słabnie, stając się 「Inadequate Defense Mechanism」",
"2355": "Pasywna Poczytalności Distorted Hohenheim 「Confirmation Bias」 słabnie, stając się 「Self-doubt」",
"2356": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> <color=#e30000>{2} {1}</color>",
"2357": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> <color=#e30000>{2} {1}</color>",
"2358": "<color=#ebcaa2>Wróżka popada w Oszołomienie!</color>",
"2359": "<color=#ebcaa2>Wróżka trwale zyskuje {1} {0}</color>",
"2360": "<color=#ebcaa2>{0}</color> <color=#e30000>traci {1} PŻ.</color>",
"2361": "<color=#ebcaa2>{0}</color> zyskuje % [{2} {1}]/%",
"2362": "Usuwa <color=#16849f>[{0}]</color> z <color=#ebcaa2>wszystkich sojuszników</color>",
"2363": "<color=#ebcaa2>Umiejętność</color> <color=#185188>[{0}]</color> staje się zdolna do Starcia",
"2364": "Nakłada %[{2} {1}]/% na <color=#ebcaa2>{0}</color>",
"2365": "<color=#ebcaa2>Pasywny</color> <color=#e46324>[{0}]</color> dezaktywowany",
"2366": "<color=#ebcaa2>{0}</color> zyskuje %[{1}]/%",
"2367": "<color=#ebcaa2>Wszyscy Grzesznicy</color> zyskują %[{0}]/% na czas trwania tego Spotkania",
"2368": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#fe4b48>tracą {0} Poczytalności.</color>",
"2369": "<color=#ebcaa2>[Rodion]</color> <color=#80c9ff>odzyskuje {0} Poczytalności.</color>",
"2370": "<color=#ebcaa2>[Rodion]</color> <color=#fe4b48>traci {0} Poczytalności.</color>",
"2371": "<color=#ff8000>Spotkanie bojowe!</color>",
"2372": "<color=#ebcaa2>[{0}]</color> <color=#80c9ff>odzyskuje {1} Poczytalności.</color>",
"2373": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#80c9ff>odzyskują {0} Poczytalności.</color>",
"2375": "<color=#ebcaa2>Efekty [{0}]</color> <color=#e30000>wygasły.</color>",
"2376": "Część <color=#ebcaa2>[{0}]</color> <color=#f8c200>została zniszczona!</color>",
"2377": "<color=#ebcaa2>[{0}] wpada w Oszołomienie!</color>",
"2378": "<color=#ebcaa2>Wszystkie Części [{0}]</color> <color=#ebcaa2>zyskują</color> %{2} [{1}]/%.",
"2379": "<color=#ebcaa2>[{0}]</color> <color=#e30000>traci {1} PŻ.</color>",
"2380": "<color=#ebcaa2>[{0}]</color> <color=#fe4b48>traci {1} Poczytalności.</color>",
"2381": "<color=#ebcaa2>Wszystkie Części [{0}]</color> <color=#ebcaa2>zyskują</color> %{2} [{1}] i {4} [{3}]/%.",
"2382": "<color=#ebcaa2>[{0}]</color> <color=#e30000>traci {1} PŻ.</color>",
"2383": "<color=#ebcaa2>[{1}] na [{0}]</color> <color=#e30000>wygasł.</color>",
"2384": "<color=#ebcaa2>[{0}]</color> <color=#fe4b48>traci {1} Poczytalności.</color>",
"2385": "%{1} [{0}]/% <color=#ebcaa2>nałożone</color> na <color=#ebcaa2>wszystkich Grzeszników.</color>",
"2386": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#fe4b48>tracą {0} Poczytalności.</color>",
"2387": "<color=#ebcaa2>Anomalię stłumiono!</color>",
"2388": "<color=#ebcaa2>[{0}]</color> <color=#e30000>traci [{1}] PŻ.</color>",
"2389": "Wszystkie Części [{0}] zyskują %{3} {2} na {1} tur(y)/%.",
"2390": "<color=#ebcaa2>Złote Jabłko utworzyło nowe ciało!</color>",
"2391": "<color=#ebcaa2>Badamy fabrykę…</color>",
"2392": "<color=#ebcaa2>Zdecydowaliśmy nie badać fabryki.</color>",
"2393": "<color=#ebcaa2>Naciśnięto „Tak”.</color>",
"2394": "<color=#ebcaa2>Wszystkie Persony</color> <color=#e30000>tracą {0} PŻ.</color>",
"2395": "<color=#ebcaa2>Wszystkie Cyborgi</color> <color=#e30000>straciły</color> <color=#ebcaa2>swoje Pasywne [Upgrade Factory at Work]!</color>",
"2396": "<color=#ebcaa2>Naciśnięto „Nie”.</color>",
"2397": "<color=#ebcaa2>Wszyscy wrogowie</color> <color=#e30000>stracili</color> <color=#ebcaa2>swoje Pasywne [Upgrade Factory at Work]!</color>",
"2398": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#e30000>tracą {0} PŻ.</color>",
"2399": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#ebcaa2>zyskują</color> %{1} [{0}]/%.",
"2400": "<color=#ebcaa2>Wszyscy wrogowie stają się %[{0}]/%.</color>",
"2401": "<color=#ebcaa2>Przez pozostałe tury wszyscy wrogowie</color> <color=#ebcaa2>zyskują</color> %{1} [{0}] i {3} [{2}]/%.",
"2402": "<color=#ebcaa2>Wszyscy wrogowie nie będą już stawać się [{0}].</color>",
"2403": "<color=#ebcaa2>[{0}] używa umiejętności</color> <color=#e30000>[{1}]</color>!",
"2404": "<color=#ebcaa2>Ciało [{0}]</color> <color=#e30000>traci {1} PŻ.</color>",
"2405": "<color=#ebcaa2>[{0}] używa</color> umiejętności <color=#e30000>[{1}]</color>!",
"2406": "<color=#ebcaa2>[{0}] zyskuje</color> {2} <color=#e30000>[{1}]</color>.",
"2407": "<color=#ebcaa2>[{0}] zyskuje %{2} [{1}]/%</color>",
"2408": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}]/%",
"2409": "<color=#ebcaa2>[{0}] traci %{2} [{1}]/%</color>",
"2410": "<color=#ebcaa2>Wszystkie Części [{0}]</color> <color=#ebcaa2>zyskują</color> %{2} [{1}]/%",
"2411": "<color=#ebcaa2>Wszystkie [{0}]</color> <color=#00ff9c>otrzymują obrażenia równe {1} maks. PŻ</color>",
"2412": "<color=#ebcaa2>[{0}]</color> <color=#00ff9c>traci {1} Poczytalności</color>",
"2413": "<color=#ebcaa2>Usunięto wszystkie {1}</color> z <color=#ebcaa2>[{0}]</color>",
"2414": "<color=#ebcaa2>So That No One Will Cry zyskuje</color> 5 Reattached Curse Talisman",
"2415": "[{0}] zyskuje <color=#00ff9c>{2} {1}</color> w następnej turze",
"2416": "<color=#ebcaa2>[{0}]</color> <color=#00ff9c>odzyskuje {1} PŻ</color>",
"2417": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}], {4} [{3}] i {6} [{5}]/%",
"2418": "<color=#ebcaa2>[{0}] traci</color> <color=#e30000>{1} PŻ</color> i <color=#fe4b48>{2} Poczytalności</color>",
"2419": "<color=#ebcaa2>Wszyscy sojusznicy zyskują</color> {1} <color=#e30000>[{0}]</color>",
"2420": "Powstrzymano Dongranga",
"2421": "<color=#ebcaa2>[{0}]</color> <color=#e30000>traci {1} PŻ.</color>",
"2422": "<color=#ebcaa2>[{0}] zyskuje</color> {2} <color=#e30000>[{1}]</color>.",
"2423": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}] i {4} [{3}]/%.",
"2424": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zużywa wszystkie</color> [{1}].",
"2425": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}]/%.",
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|\{\d+\}|\[\d+\]|%|「|」", s))

for k, v in parts.items():
    if toks(v) != toks(en_by_seq[k]):
        sys.exit(f"token mismatch {k}:\nEN={toks(en_by_seq[k])}\nPL={toks(v)}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_24.json OK: {len(parts)} wpisów (expected {len(expected)}); token-parity EN↔PL ✓")
