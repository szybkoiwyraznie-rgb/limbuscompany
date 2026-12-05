#!/usr/bin/env python3
"""Generator tabeli K15: teksty AI zgodne z nazwami i przekładami Tłumacza (E-107).

Zasada nadrzędna: **Tłumacz decyduje** (D-11). Po zwrotce ``LC_PL5`` wiele wpisów AI
różni się od Tłumacza w dwóch miejscach:

A. **ten sam tekst KR, inny przekład** — wpis AI ma identyczny KR co wpis Tłumacza
   (nazwa Umiejętności, statusu, przeciwnika, mówca, tytuł, krótka kwestia), ale inny PL.
   Reguła zastępuje cały tekst przekładem Tłumacza (zakres ``^plik :: adres``, wzorzec
   ``\\A…\\Z`` — działa tylko na dokładnie tym starym tekście). Bezpieczniki: ten sam rodzaj
   pola (nazwa ↔ nazwa, tekst ↔ tekst); krótkie KR (≤ 2 sylaby, bez spacji) tylko w tej
   samej rodzinie plików (호흡 = nazwa pasywki „Oddychanie” ≠ status Poise „Oddech”);
   różnica tylko w odmianie (Cierń → Ciernie, Grzesznik → Grzesznicy) jest pomijana.
B. **stara nazwa w tekście AI** — opisy pasywek i Umiejętności, przewodniki, wydarzenia
   cytują nazwy, które Tłumacz przełożył inaczej (Łamanie Kości → Zmiażdżyć kości).
   Reguła działa tylko na tekstach, których KR zawiera KR tej nazwy, i podmienia wszystkie
   formy przypadków (odmiana: ``tools/odmiana_nazw.py``, Morfeusz 2): „Krwawą Ucztę” →
   „Krwawą ucztę”, „Piastuna z Kciuka” → „Ojca Kciuka”. Nazw, których Tłumacz nie da się
   odmienić (czasownikowe, obce), formy zależne trafiają w cudzysłów Tłumacza “…”.
   Pomijane: nazwy niejednoznaczne, nazwy wciąż używane przez inne wpisy AI, nazwy,
   które sam Tłumacz w tekstach o tym KR zostawia w dawnej formie, oraz takie, których
   nowa forma zawiera starą.

Wynik: ``paczki_ai/K15_spojnosc_z_tlumaczem.tsv`` (format ``tools/korekta_ai.py podmiany``)
i raport JSON. Stary magazyn (sprzed zwrotki Tłumacza) daje pary „dawna nazwa AI → nazwa
Tłumacza”::

    git archive 9d45566 tlumaczenie | tar -x -C build/k15/stary
    python tools/spojnosc_tlumacza.py --stary build/k15/stary/tlumaczenie \\
        --out paczki_ai/K15_spojnosc_z_tlumaczem.tsv --raport build/k15/raport.json
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import odmiana_nazw as odm
from tools.localize import Snapshot, iter_strings, load_json

ROOT = Path(__file__).resolve().parent.parent
NAZWY = {"name", "nickName", "title", "nameWithTitle", "place", "chaptertitle", "area", "company", "chapter",
         "abName", "displayName", "speaker", "panicName", "relatedChapterText", "shortName", "codeName", "teller"}
HANGUL = re.compile(r"[가-힣]")


def rodzaj_pola(addr: str) -> str:
    return "N" if re.sub(r"\[.*", "", addr.split(".")[-1]) in NAZWY else "T"


def rodzina(logical: str) -> str:
    return re.split(r"[-_.]", logical.split("/")[-1], maxsplit=1)[0]


def krotkie(kr: str) -> bool:
    sylaby = len(HANGUL.findall(kr))
    return " " not in kr and (sylaby <= 2 if sylaby else len(kr) <= 3)


def wczytaj(store: Path, snap: Snapshot) -> dict:
    out = {}
    for f in sorted((store / "pliki").rglob("*.json")):
        logical = f.relative_to(store / "pliki").as_posix()
        entries = json.loads(f.read_text(encoding="utf-8"))["entries"]
        src = []
        for lang in ("kr", "en"):
            src.append(dict(iter_strings(load_json(snap.read(lang, logical))))
                       if logical in snap.files.get(lang, {}) else {})
        for addr, e in entries.items():
            out[(logical, addr)] = (src[0].get(addr, ""), e["pl"], e.get("origin", "tlumacz"))
    return out


def ten_sam_lemat(a: str, b: str) -> bool:
    if " " in a or " " in b:
        return False
    la = {lem.split(":")[0].lower() for lem, _ in odm.analizy(a)}
    lb = {lem.split(":")[0].lower() for lem, _ in odm.analizy(b)}
    return bool(la & lb) or a.lower().rstrip("aeiouyąęó") == b.lower().rstrip("aeiouyąęó")


def obca(fraza: str) -> bool:
    """Wszystkie słowa nieznane polskiemu słownikowi (Wild Hunt, Code Purple)."""
    slowa = [t for t in odm.TOKEN_RE.findall(fraza) if re.match(r"[^\W\d_]", t)]
    if not fraza.isascii():  # Śmieciokrab, Jednonóg — polskie neologizmy, odmienne
        return False
    return bool(slowa) and not any(odm.analizy(t) for t in slowa)


GRUPY = (("KW", r"Bufs|BattleKeywords|EgoGiftCategory|BuffAbilities|Passive|Passives|Skills"),
         ("UNIT", r"Enemies|Personalit|Abnormality|ScenarioModelCodes|Assist|Announcer"),
         ("PLACE", r"StageNode|DungeonNode|ThreadDungeon|StageChapter|MirrorDungeon|DungeonArea"))


def grupa(fam: str) -> str:
    for nazwa, rx in GRUPY:
        if re.match(rx, fam):
            return nazwa
    return fam


# podstawowe statusy i atrybuty (Bufs/BattleKeywords/EgoGiftCategory): ich nazw nie bierzemy z nazw pasywek
RDZEN = {"Combustion", "Laceration", "Vibration", "Burst", "Sinking", "Breath", "Charge", "Agility", "Binding",
         "Protection", "Vulnerable", "Paralysis", "DefenseUp", "DefenseDown", "AttackUp", "AttackDown",
         "AttackDmgUp", "Weak", "Slash", "Penetrate", "Hit", "Mark", "Nail", "Ammo", "BlackFlame"}


def rdzen_statusu(addr: str) -> bool:
    m = re.match(r"dataList\[id=([^\]]+)\]", addr)
    return bool(m) and m.group(1) in RDZEN


def esc_repl(s: str) -> str:
    return s.replace("\\", "\\\\").replace("\n", "\\n")


def esc_pat(s: str) -> str:
    return re.escape(s).replace("\n", "\\n")


def slowo(s: str) -> str:
    return r"(?<![\w])" + esc_pat(s) + r"(?![\w])"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tlumaczenie", type=Path, default=ROOT / "tlumaczenie")
    ap.add_argument("--stary", type=Path, required=True, help="magazyn sprzed zwrotki Tłumacza (pary nazw)")
    ap.add_argument("--localize", type=Path, default=ROOT / "index" / "localize")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--raport", type=Path, default=None)
    ap.add_argument("--reczne", type=Path, default=None, help="reguły ręczne (TSV), wstawiane po A, przed B")
    args = ap.parse_args(argv)

    with Snapshot.open(args.localize) as snap:
        cur = wczytaj(args.tlumaczenie, snap)
        old = wczytaj(args.stary, snap)
    raport: dict = {"A": {}, "B": {}}

    # ------------------------------------------------------------------ A: identyczny KR
    tl = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    tl_rodziny = collections.defaultdict(set)
    for (lg, a), (kr, pl, o) in cur.items():
        if o == "tlumacz" and kr.strip():
            tl[kr.strip()][rodzaj_pola(a)][pl] += 1
            tl_rodziny[(kr.strip(), rodzaj_pola(a))].add(rodzina(lg))
    rules_a = []
    pary_a = collections.Counter()
    pominiete_a = collections.Counter()
    zmienione_a = set()
    for (lg, a), (kr, pl, o) in sorted(cur.items()):
        if o != "ai" or kr.strip() not in tl:
            continue
        k, rp = kr.strip(), rodzaj_pola(a)
        if rp not in tl[k]:
            pominiete_a["inny rodzaj pola"] += 1
            continue
        if len(tl[k][rp]) > 1:
            pominiete_a["Tłumacz niejednoznaczny"] += 1
            continue
        new = next(iter(tl[k][rp]))
        if "\n" in new and "\n" not in pl:
            new = new.replace("\n", " ")
        if new == pl:
            continue
        grupy_tl = {grupa(r) for r in tl_rodziny[(k, rp)]}
        if krotkie(k) and rodzina(lg) not in tl_rodziny[(k, rp)] and (
                grupa(rodzina(lg)) not in grupy_tl
                or " " not in pl.strip() and (grupa(rodzina(lg)) != "KW" or rdzen_statusu(a))):
            pominiete_a["krótki KR w innej rodzinie plików"] += 1
            continue
        if rp == "N" and ten_sam_lemat(pl, new):
            pominiete_a["tylko odmiana / liczba"] += 1
            continue
        rules_a.append((f"^{lg} :: {a}", r"\A" + esc_pat(pl) + r"\Z", esc_repl(new),
                        f"A {k[:40]}".replace("\t", " ").replace("\n", " ")))
        zmienione_a.add((lg, a))
        if rp == "N":
            pary_a[(pl, new, k)] += 1
    raport["A"] = {"reguly": len(rules_a), "pominiete": dict(pominiete_a)}

    # ------------------------------------------------------------------ B: nazwy w tekstach
    ren = collections.defaultdict(collections.Counter)
    krs = collections.defaultdict(set)
    for key, (kr, pl, o) in cur.items():
        if o != "tlumacz" or key not in old or rodzaj_pola(key[1]) != "N":
            continue
        okr, opl, oo = old[key]
        if oo != "ai" or opl == pl or "\n" in opl or "\n" in pl or len(opl) > 60:
            continue
        ren[opl][pl] += 1
        krs[opl].add(kr.strip())
    for (opl, pl, k), n in pary_a.items():
        if "\n" not in opl and "\n" not in pl and len(opl) <= 60:
            ren[opl][pl] += n
            krs[opl].add(k)
    zyje = set()  # nazwy wciąż używane przez wpisy AI (po A)
    for key, (kr, pl, o) in cur.items():
        if o == "ai" and rodzaj_pola(key[1]) == "N" and key not in zmienione_a:
            zyje.add(pl)
    tl_teksty = [(kr, pl) for (kr, pl, o) in cur.values() if o == "tlumacz"]
    ai_teksty = [(key, kr, pl) for key, (kr, pl, o) in cur.items() if o == "ai" and key not in zmienione_a]

    pominiete_b = collections.defaultdict(list)
    rules_b = []
    formy_bez_odmiany = collections.Counter()
    for stara in sorted(ren, key=lambda s: (-len(s), s)):
        cel = ren[stara]
        if len(cel) > 1:
            pominiete_b["niejednoznaczna"].append(f"{stara} → {' | '.join(cel)}")
            continue
        nowa = next(iter(cel))
        kr_set = sorted(k for k in krs[stara] if len(k) >= 2)
        if not kr_set or len(stara) < 3:
            continue
        if " " not in stara and max(len(HANGUL.findall(k)) for k in kr_set) < 3:
            pominiete_b["jedno słowo, krótki KR"].append(f"{stara} → {nowa}")
            continue
        if stara in zyje:
            pominiete_b["wciąż nazwa innego wpisu AI"].append(f"{stara} → {nowa}")
            continue
        if re.search(slowo(stara), nowa):
            pominiete_b["nowa zawiera starą"].append(f"{stara} → {nowa}")
            continue
        if ten_sam_lemat(stara, nowa):
            pominiete_b["tylko odmiana / liczba"].append(f"{stara} → {nowa}")
            continue
        rx_stara = re.compile(slowo(stara))
        if any(stara in pl and rx_stara.search(pl) and any(k in kr for k in kr_set) for kr, pl in tl_teksty):
            pominiete_b["Tłumacz sam używa dawnej formy"].append(f"{stara} → {nowa}")
            continue
        fs, fn = odm.wszystkie_formy(stara), odm.wszystkie_formy(nowa)
        mapa: dict[str, str] = {stara: nowa}
        tylko_cytat = False
        if fs is None and fn and len(set(fn.values())) > 1:
            # dawna nazwa nieodmienna (Sea Terror, Grand Magasin Sisyphe), nowa odmienna — przypadek
            # w zdaniu nieznany: podmiana tylko w cudzysłowie / nawiasie
            tylko_cytat = True
        if fs:
            od_formy = collections.defaultdict(set)
            for p, f in fs.items():
                od_formy[f].add(p)
            for f, przyp in od_formy.items():
                if f == stara:
                    continue
                if fn:
                    cele = {fn[p] for p in przyp}
                    if len(cele) == 1:
                        mapa[f] = cele.pop()
                    else:
                        pominiete_b["forma niejednoznaczna"].append(f"{f} → {cele}")
                elif obca(nowa):
                    mapa[f] = nowa  # nazwa obca, nieodmienna: „dla Wild Hunt Heathcliffa”
                else:
                    mapa[f] = f"“{nowa}”"
                    formy_bez_odmiany[nowa] += 1
            if fn and fn["acc"] != nowa and fs["acc"] == stara:
                tylko_cytat = True
        if tylko_cytat:
            # mianownik = biernik w dawnej nazwie, a w nowej nie (Złoty Czas → Złota godzina) albo dawna
            # nieodmienna: bez kontekstu nie wiadomo, który przypadek — tylko w cudzysłowie / nawiasie
            mapa.pop(stara)
            for q1, q2 in (("„", "”"), ("“", "”"), ("\"", "\""), ("[", "]"), ("'", "'")):
                rules_b.append((q1 + stara + q2, esc_pat(q1 + stara + q2), esc_repl(q1 + nowa + q2), stara, kr_set))
            pominiete_b["mianownik tylko w cudzysłowie"].append(f"{stara} → {nowa}")
        for f, n in mapa.items():
            rules_b.append((f, slowo(f), esc_repl(n), stara, kr_set))
    # wystąpienia (dla raportu i odchudzenia tabeli): tylko reguły, które coś zmienią
    import bisect

    duzy = "\x00".join(pl for (_, _, pl) in ai_teksty)
    poczatki, pos = [], 0
    for (_, _, pl) in ai_teksty:
        poczatki.append(pos)
        pos += len(pl) + 1
    used = []
    for lit, pat, repl, stara, kr_set in sorted(rules_b, key=lambda r: (-len(r[0]), r[0])):
        rx = re.compile(pat)
        idx, start = set(), 0
        while (i := duzy.find(lit, start)) >= 0:
            idx.add(bisect.bisect_right(poczatki, i) - 1)
            start = i + 1
        teksty = [ai_teksty[i] for i in sorted(idx) if rx.search(ai_teksty[i][2])]
        for k in kr_set:
            n = sum(1 for (_, kr, _) in teksty if k in kr)
            if n:
                used.append((k, pat, repl, f"B {stara} ({n})"))
    raport["B"] = {"nazwy": len(ren), "reguly": len(used),
                   "pominiete": {k: len(v) for k, v in pominiete_b.items()},
                   "pominiete_lista": {k: v[:400] for k, v in pominiete_b.items()},
                   "w_cudzyslowie_bez_odmiany": len(formy_bez_odmiany)}

    lines = [
        "# K15 — teksty AI zgodne z Tłumaczem (E-107): A = ten sam KR co wpis Tłumacza → jego przekład;",
        "# B = dawne nazwy AI w tekstach AI → nazwy Tłumacza (z odmianą; tylko teksty, których KR zawiera KR nazwy).",
        "# Wygenerowano: tools/spojnosc_tlumacza.py; stosowanie: tools/korekta_ai.py podmiany --id K15.",
        "# Kolumny: zakres (^plik :: adres / fragment KR) / wzorzec regex / zamiana / uwaga.",
    ]
    reczne = []
    if args.reczne:
        for line in args.reczne.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                cols = line.split("\t")
                reczne.append((cols[0], cols[1], cols[2], "R " + (cols[3] if len(cols) > 3 else "")))
    for scope, pat, repl, note in rules_a + reczne + used:
        assert "\t" not in scope + pat + repl and "\n" not in scope + pat + repl, note
        lines.append(f"{scope}\t{pat}\t{repl}\t{note}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"A: {len(rules_a)} reguł; ręczne: {len(reczne)}; B: {len(used)} reguł ({len(ren)} par nazw); "
          f"pominięte A {dict(pominiete_a)}; B { {k: len(v) for k, v in pominiete_b.items()} }")
    if args.raport:
        args.raport.parent.mkdir(parents=True, exist_ok=True)
        args.raport.write_text(json.dumps(raport, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
