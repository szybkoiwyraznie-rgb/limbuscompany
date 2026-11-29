# -*- coding: utf-8 -*-
# fala4 parts_25: AbEvents seq 2426-2523 (bez 2450/2510 - braki w inpucie). ResultLog + Refraction2-6. Kanon: Karma 1:1, Oszołomienie, Poparzenie (Burn), Krwawienie, Oddech (Poise), Moc Końcowa (Final Power), Wzrost/Spadek Poziomu Ataku/Obrony, Obrażeń Cięcia/Kłucia/Uderzenia, Niezniszczalne Monety, Stary Parasol, Wróżka, Krwawa Uczta, Peccatula 1:1, Butterfly of Entangled Lives::Imago + pasywy Past/Present/Future EN 1:1, '%{0} Affinity Attack Skill/%' EN 1:1, podarunek E.G.O.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_25.txt"
OUT = ROOT / "fala4" / "parts_25.json"

RAW = {
"2426": "<color=#ebcaa2>Karma [{0}] została odpokutowana.</color>",
"2427": "Karma losowo uderza w każdego Grzesznika!",
"2428": "<color=#ebcaa2>[{0}] wpada w Oszołomienie!</color>",
"2429": "<color=#ebcaa2>Zdobyto podarunek E.G.O!</color>",
"2430": "<color=#ebcaa2>Wygraj bitwę, by zdobyć podarunek E.G.O!</color>",
"2431": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#ebcaa2>zyskują</color> %{1} {0}/%!",
"2432": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#ebcaa2>zyskują</color> %{2} {1}/% przez następne {0} bitwy.",
"2433": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#e30000>odzyskują {0} PŻ.</color>",
"2434": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#e30000>tracą {0} PŻ<color=#ebcaa2> oraz <color=#fe4b48>Poczytalności.</color>",
"2435": "%{1} {0}/% <color=#ebcaa2>nałożone</color> <color=#ebcaa2>na wszystkich wrogów!</color>",
"2436": "<color=#ebcaa2>Persony bez</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>otrzymują</color> <color=#e30000>{1} obrażeń PŻ.</color>",
"2437": "<color=#ebcaa2>Persony bez</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>odzyskują</color> <color=#00ff9c>{1} PŻ.</color>",
"2438": "<color=#ebcaa2>Persony bez</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>otrzymują</color> <color=#fe4b48>{1} obrażeń Poczytalności.</color>",
"2439": "<color=#ebcaa2>Persony bez</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>odzyskują</color> <color=#80c9ff>{1} Poczytalności.</color>",
"2440": "<color=#ebcaa2>Persony z</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>otrzymują</color> <color=#e30000>{1} obrażeń PŻ.</color>",
"2441": "<color=#ebcaa2>Persony z</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>odzyskują</color> <color=#00ff9c>{1} PŻ.</color>",
"2442": "<color=#ebcaa2>Persony z</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>otrzymują</color> <color=#fe4b48>{1} obrażeń Poczytalności.</color>",
"2443": "<color=#ebcaa2>Persony z</color> %{0} Affinity Attack Skill/% <color=#ebcaa2>odzyskują</color> <color=#80c9ff>{1} Poczytalności.</color>",
"2444": "<color=#ebcaa2>Spotkanie bojowe!</color>",
"2445": "<color=#ebcaa2>[{0}] zyskuje</color> %{3} {2}/% <color=#ebcaa2>przez następne {1} bitwy.</color>",
"2446": "<color=#ebcaa2>[{0}]</color> <color=#00ff9c>odzyskuje {1} PŻ.</color>",
"2447": "<color=#ebcaa2>[{0}]</color> <color=#e30000>traci {1} PŻ<color=#ebcaa2> oraz <color=#fe4b48>Poczytalności.</color>",
"2448": "<color=#ebcaa2>Podarunek E.G.O ‘{0}’</color> <color=#e30000>wygasł.</color>",
"2449": "<color=#ebcaa2>Fale wrogów zmniejszone o {0}!</color>",
"2451": "<color=#ebcaa2>Wszystkie Stare Parasole przywoływane następne</color> zostają przywołane z <color=#00ff9c>zredukowanymi 30% Maks. PŻ</color>",
"2452": "<color=#ebcaa2>[{0}]</color> <color=#fe4b48>traci {1} Poczytalności</color>",
"2453": "<color=#ebcaa2>Wszystkie Części [{0}]</color> <color=#ebcaa2>zyskują</color> % {2} [{1}]/%",
"2454": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>otrzymuje</color> {2} {1}",
"2455": "<color=#ebcaa2>Rdzeń [{0}]</color> <color=#e30000>traci {1} PŻ</color>",
"2456": "<color=#ebcaa2>{0} popada w Oszołomienie</color>",
"2457": "<color=#ebcaa2>[{0}] zyskuje</color> <color=#e30000>{2} [{1}]</color>",
"2458": "<color=#ebcaa2>Wróżka popada w Oszołomienie!</color>",
"2459": "<color=#ebcaa2>[{0}] traci</color> <color=#e30000>20% Maks. PŻ (traci {1} PŻ)</color>",
"2460": "<color=#ebcaa2>[{0}] zyskuje</color> <color=#e30000>{2} [{1}]</color>",
"2461": "<color=#ebcaa2>Grzesznik [{0}]</color> <color=#ebcaa2>zyskuje</color> <color=#e30000>{2} {1}</color>",
"2462": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>traci</color> <color=#e30000>{2} {1}</color>",
"2463": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> <color=#e30000>{2} {1}</color>",
"2464": "Wszystkie postacie <color=#00ff9c>zadają obrażenia {1}%</color> Umiejętnością [{0}] Affinity",
"2465": "Wszystkie postacie <color=#e30000>otrzymują obrażenia {1}%</color> Umiejętnością [{0}] Affinity",
"2466": "Wszystkie postacie zadają obrażenia {0}%",
"2467": "Wszystkie postacie otrzymują obrażenia {0}%",
"2468": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#ebcaa2>zyskują</color> %{1} {0}/% i %{3} {2}/%.",
"2469": "<color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} {1}/% <color=#ebcaa2>na czas Spotkania.</color>",
"2470": "<color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} {1}/% i %{4} {3}/% <color=#ebcaa2>na czas Spotkania.</color>",
"2471": "Sumuje odpowiednio <color=#ebcaa2>{0} i Licznik {0}</color> u <color=#ebcaa2>wszystkich Grzeszników</color>, po czym dzieli sumę przez liczbę Grzeszników. Nakłada otrzymaną liczbę <color=#e30000>{0} i Licznika {0}</color> na wszystkich Grzeszników. (Minimum 1)",
"2472": "<color=#ebcaa2>Wszyscy Grzesznicy</color> tracą %{0}/%.",
"2473": "<color=#ebcaa2>{0}</color> traci %{2} {1}/%",
"2474": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}]/%",
"2475": "<color=#ebcaa2>{0}</color> <color=#fe4b48>traci {1} Poczytalności</color>",
"2476": "<color=#ebcaa2>{0}</color> <color=#e30000>traci {1} PŻ</color>",
"2477": "<color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} [{1}]/% w następnej turze.",
"2478": "<color=#ebcaa2>[{0}]</color> <color=#e30000>otrzymuje {1} obrażeń PŻ</color>",
"2479": "<color=#ebcaa2>{0}</color> <color=#fe4b48>otrzymuje {1} obrażeń Poczytalności</color>",
"2480": "<color=#ebcaa2>{1} [{0}]</color> <color=#ebcaa2>zmienia się w 1.5</color>",
"2481": "<color=#ebcaa2>[{0}]</color> <color=#ebcaa2>zyskuje</color> %{2} {1}/%",
"2482": "<color=#ebcaa2>{0}</color> <color=#fe4b48>traci {1} Poczytalności</color>",
"2483": "<color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} {1}/%",
"2484": "<color=#ebcaa2>{0}</color> <color=#e30000>otrzymuje {2}</color> obrażeń {1}",
"2485": "<color=#ebcaa2>Wszyscy sojusznicy</color> <color=#80c9ff>odzyskują {0} Poczytalności.</color>",
"2486": "Persony z Minus Coin <color=#fe4b48>tracą {0} Poczytalności</color> zamiast tego",
"2487": "Od następnej tury wszyscy sojusznicy zyskują +{0} Maks. Szybkości na czas tego Spotkania",
"2488": "Wszyscy sojusznicy zyskują {0} na pozostałą część Spotkania.",
"2489": "Wszyscy sojusznicy zyskują %{1} {0}/% na czas tego Spotkania",
"2490": "Wszyscy sojusznicy zyskują {0} na pozostałą część Spotkania",
"2491": "Persony z Minus Coin <color=#80c9ff>odzyskują {0} Poczytalności</color> zamiast tego",
"2492": "Zyskaj {0} zasobów E.G.O dla wszystkich atrybutów",
"2493": "Nic się nie stało.",
"2494": "Dzieli na pół Moc i Licznik {0} u wszystkich sojuszników",
"2495": "<color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} {1}/%",
"2496": "<color=#ebcaa2>{0} zyskuje {1} Tarczy</color>",
"2497": '''<color=#ebcaa2>Oporności fizyczne {0} osłabione
- Oporność Cięcia, Kłucia i Uderzenia +0.3</color>''',
"2498": "<color=#ebcaa2>W tej turze {0} zadaje obrażenia +100% przy trafieniu krytycznym</color>",
"2499": "W tej turze <color=#ebcaa2>wszyscy sojusznicy</color> zyskują %{1} {0}/%",
"2500": "Przez 3 tury <color=#ebcaa2>{0}</color> <color=#ebcaa2>zyskuje</color> %{2} {1} i {4} {3}/%",
"2501": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#fe4b48>tracą 10% PŻ.</color>",
"2502": "<color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#fe4b48>tracą 15% PŻ.</color>",
"2503": "<color=#fe4b48>Krwawa Uczta obecna</color> <color=#ebcaa2>w tym Spotkaniu</color> zostaje zmniejszona o połowę",
"2504": "- Przy trafieniu Niezniszczalnymi Monetami otrzymuje obrażenia -20%",
"2505": "- Zyskuje 1 ładunek losowego efektu, wybranego spośród Wzrostu Obrażeń Cięcia, Wzrostu Obrażeń Kłucia i Wzrostu Obrażeń Uderzenia. Przy użyciu Umiejętności E.G.O danego typu ataku zadaje obrażenia +50%",
"2506": "- Trafiając Niezniszczalnymi Monetami zadaje obrażenia +20%",
"2507": "[Wszyscy wrogowie i sojusznicy zyskują następujące pozytywne efekty na tę Sekcję]",
"2508": "- Zyskuje +50% maks. PŻ (maks. 200; z pominięciem Peccatula Invidiae)",
"2509": "- Usuwa pierwszy próg Oszołomienia",
"2511": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Past":
"Gdy zostaje trafiona przez Grzesznika, Butterfly of Entangled Lives nakłada na tego Grzesznika Poparzenie i Licznik Poparzenia"''',
"2512": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Past":
"Umiejętność 'Kalpāgni', ekskluzywna dla stanu 'In the Past' Butterfly of Entangled Lives, zyskuje Moc Końcową, a jej ostatnia Moneta zadaje obrażenia Poczytalności przy trafieniu"''',
"2513": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Past":
"Butterfly of Entangled Lives nakłada Spadek Wydajności Leczenia PŻ i Kruchość Gniewu na Grzeszników posiadających dostateczną ilość Poparzenia"''',
"2514": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Present":
"Gdy Butterfly of Entangled Lives trafia krytycznie, nie traci Licznika Oddechu; na początku tury zyskuje dużą ilość Mocy i Licznika Oddechu"''',
"2515": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Present":
"Umiejętność 'Smite the Wicked', ekskluzywna dla stanu 'In the Present' Butterfly of Entangled Lives, zyskuje Moc Końcową, a jej ostatnia Moneta podnosi próg Oszołomienia przy trafieniu"''',
"2516": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Present":
"Butterfly of Entangled Lives zadaje większe obrażenia przy trafieniu krytycznym w zależności od swojej Mocy i Licznika Oddechu"''',
"2517": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Future":
"Początek tury: Grzesznicy zyskują Licznik Krwawienia"''',
"2518": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Future":
"Umiejętność 'Bloodflower', ekskluzywna dla stanu 'In the Future' Butterfly of Entangled Lives, zyskuje Moc Końcową; przy trafieniu jej ostatnia Moneta przywraca jej PŻ"''',
"2519": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Future":
"Butterfly of Entangled Lives przywraca PŻ za każdym razem, gdy Krwawienie zostaje aktywowane na niej lub Grzesznikach"''',
"2520": "[Wszyscy sojusznicy zyskują następujące pozytywne efekty na tę Sekcję]",
"2521": "- Koniec tury: 4 sojuszników z najniższą Poczytalnością odzyskuje 4 Poczytalności (raz na turę; z pominięciem jednostek pod efektami uniemożliwiającymi odzyskiwanie Poczytalności)",
"2522": "- Początek tury: Zyskuje 1 Wzrost Poziomu Ataku za każdego pokonanego w tym Spotkaniu sojusznika (maks. 6)",
"2523": "- Początek bitwy: Przy Pełnym Rezonansie Umiejętności wchodzące w skład łańcucha Pełnego Rezonansu zadają obrażenia +20%",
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
    if v.count("\\n") != en_by_seq[k].count("\\n"):
        sys.exit(f"break mismatch {k}: EN={en_by_seq[k].count(chr(92)+'n')} PL={v.count(chr(92)+'n')}")
    if re.search(r"[\uac00-\ud7af]", v): sys.exit(f"hangul in {k}")
    if "<!--" in v: sys.exit(f"comment marker in {k}")
    if "■" in v: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_25.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
