#!/usr/bin/env python3
"""Generator tabeli K16: terminy statusów i słów kluczowych w tekstach AI według Tłumacza (E-107).

Decyzja Właściciela (30.11.2026): „zmień wszystko na terminy Tłumacza”. Tłumacz (``LC_PL5``,
opisy wyborów Lochów Lustra, nazwy pasywek Refrakcji) używa:

========  =====================  =====================
KR        dawna forma AI         forma Tłumacza
========  =====================  =====================
화상      Podpalenie             **Oparzenie**
진동      Wstrząs                **Drżenie** (r. nijaki)
파열      Rozdarcie              **Rozerwanie**
충전      Ładowanie              **Ładunek** (r. męski)
관통      Kłucie                 **Przebicie**
타격      Obuch                  **Uderzenie** (przymiotnik „obuchowy” zostaje — Tłumacz: „Klątwa obuchowa”)
E.G.O     Dar / podarunek E.G.O  **E.G.O Gift** (nieodmienne; „2 różne E.G.O Gift”, „E.G.O Gift (Oparzenie)”)
기프트
오만      Duma                   **Pycha**
우울      Smutek                 **Przygnębienie**
색욕      Pożądanie              **Żądza**
X사       Korp. X / Korporacja X **X Corp.**
========  =====================  =====================

Bez zmian (Tłumacz ma te same formy albo ich nie ustalił): Krwawienie, Zatonięcie, Oddech (호흡 —
status; „Oddychanie” to tylko nazwa pasywki), Cięcie, Pośpiech, Spętanie, Ochrona, Wrażliwość,
Paraliż, Przełamanie.

Trzy części tabeli (format ``tools/korekta_ai.py podmiany``, tylko ``origin: ai``):

1. opisy wyborów wydarzeń (``…messageDesc``) o typowym KR („선택 시, 화상 E.G.O GIFT 획득”,
   „분노 · 색욕 유리 판정 성공 시, …”) — cały tekst według wzoru Tłumacza („Po wyborze
   otrzymujesz E.G.O Gift (Oparzenie)”, „Test z ułatwieniem (Gniew · Żądza). Sukces: …”);
2. E.G.O Gift i X Corp. we wszystkich tekstach AI;
3. terminy statusów — tylko w tekstach, których KR zawiera termin KR albo token statusu
   (``[Combustion]`` …), poza narracją ``StoryData/``; z uzgodnieniem przymiotników przy
   zmianie rodzaju (Szczególny Wstrząs → Szczególne Drżenie, Szczególne Ładowanie →
   Szczególny Ładunek).

Użycie::

    python tools/terminy_tlumacza.py --out paczki_ai/K16_terminy_tlumacza.tsv
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.localize import Snapshot, iter_strings, load_json

ROOT = Path(__file__).resolve().parent.parent

GRZECHY = {"분노": "Gniew", "색욕": "Żądza", "나태": "Lenistwo", "탐식": "Obżarstwo", "우울": "Przygnębienie",
           "오만": "Pycha", "질투": "Zazdrość"}
SLOWA = {"화상": "Oparzenie", "출혈": "Krwawienie", "진동": "Drżenie", "파열": "Rozerwanie", "침잠": "Zatonięcie",
         "호흡": "Oddech", "충전": "Ładunek", "참격": "Cięcie", "관통": "Przebicie", "타격": "Uderzenie",
         "범용": "uniwersalny"}
SIN = "|".join(GRZECHY)
KW = "|".join(SLOWA)
GIFT = r"E\.G\.O (?:GIFT|기프트)"
SINS = rf"((?:{SIN})(?:\s*[·,]\s*(?:{SIN}))*)"
G = rf"(?:({KW}) )?{GIFT}"


def gift(kw: str | None) -> str:
    return "E.G.O Gift" + (f" ({SLOWA[kw]})" if kw else "")


def grzechy(s: str) -> str:
    return " · ".join(GRZECHY[g] for g in re.findall(SIN, s))


WZORY = [
    (rf"{SINS} 유리 판정 성공 시, {G} 획득", lambda m: f"Test z ułatwieniem ({grzechy(m[1])}). Sukces: otrzymujesz {gift(m[2])}"),
    (rf"{SINS} 유리 판정 진행 시, {G} 획득", lambda m: f"Test z ułatwieniem ({grzechy(m[1])}): otrzymujesz {gift(m[2])}"),
    (rf"선택 시, {G} 획득", lambda m: f"Po wyborze otrzymujesz {gift(m[1])}"),
    (rf"선택 시, 일정 확률로 {G} 획득", lambda m: f"Po wyborze z pewną szansą otrzymujesz {gift(m[1])}"),
    (rf"(?:선택 시, )?다음 선택지의 선택에 따라 {G} 획득", lambda m: f"Zależnie od kolejnego wyboru otrzymujesz {gift(m[1])}"),
    (rf"{G} 획득", lambda m: f"Otrzymujesz {gift(m[1])}"),
    (rf"정답 선택 시, {G} 획득", lambda m: f"Po wyborze poprawnej odpowiedzi otrzymujesz {gift(m[1])}"),
    (rf"전투 승리 시, {G} 획득", lambda m: f"Po wygranej walce otrzymujesz {gift(m[1])}"),
    (rf"전투 승리 시, {G} · {G} 획득", lambda m: f"Po wygranej walce otrzymujesz {gift(m[1])} i {gift(m[2])}"),
    (rf"전투 승리 시, {G} (\d+)종 획득",
     lambda m: f"Po wygranej walce otrzymujesz {m[2]} {'różne' if 2 <= int(m[2]) <= 4 else 'różnych'} {gift(m[1])}"),
    (rf"전투 발생\. 승리 시 {G} 획득", lambda m: f"Rozpoczyna się walka. Po zwycięstwie otrzymujesz {gift(m[1])}"),
    (rf"(\d+)% ?확률로 {G} 획득", lambda m: f"{m[1]}% szansy na {gift(m[2])}"),
]


def opis_wyboru(kr: str) -> str | None:
    k = kr.strip()
    for wz, f in WZORY:
        m = re.fullmatch(wz, k)
        if m:
            return f(m)
    return None


# --- część 2: E.G.O Gift, X Corp. (wszystkie teksty AI) ---------------------------------
GEN = {"Krwawienia": "Krwawienie", "Podpalenia": "Oparzenie", "Poparzenia": "Oparzenie", "Oparzenia": "Oparzenie",
       "Wstrząsu": "Drżenie", "Drgania": "Drżenie", "Drżenia": "Drżenie", "Rozdarcia": "Rozerwanie",
       "Rozerwania": "Rozerwanie", "Zatonięcia": "Zatonięcie", "Tonienia": "Zatonięcie", "Oddechu": "Oddech",
       "Równowagi": "Oddech", "Ładowania": "Ładunek", "Ładunku": "Ładunek", "Cięcia": "Cięcie", "Kłucia": "Przebicie",
       "Przebicia": "Przebicie", "Obuchu": "Uderzenie", "Uderzenia": "Uderzenie",
       "Burn": "Oparzenie", "Bleed": "Krwawienie", "Tremor": "Drżenie", "Rupture": "Rozerwanie",
       "Sinking": "Zatonięcie", "Poise": "Oddech", "Charge": "Ładunek", "Slash": "Cięcie", "Pierce": "Przebicie",
       "Blunt": "Uderzenie"}

OGOLNE = [
    ("*", r"(?<!\w)[Pp]odar(?:unek|unku|unki|unków|unkiem|unkami|unkach|unkom|ki|ku|ków|kiem|kami|ek) E\.G\.O(?!\w)(?!\.\w)",
     "E.G.O Gift", "podarunek E.G.O → E.G.O Gift (Tłumacz, nieodmienne)"),
    ("*", r"(?<!\w)[Dd]ar(?:y|u|em|ów|ami|ach|om|ze)? E\.G\.O(?!\w)(?!\.\w)", "E.G.O Gift", "Dar E.G.O → E.G.O Gift (Tłumacz)"),
] + [
    ("*", rf"(?<!\w)E\.G\.O Gift {gen}(?![\w])", f"E.G.O Gift ({nom})", f"E.G.O Gift ({nom}) — wzór Tłumacza")
    for gen, nom in GEN.items()
] + [
    ("*", r"(?<!\w)Korp\. ?([A-Z])(?![\w-])\.?", r"\1 Corp.", "X사 → X Corp. (Tłumacz)"),
    ("*", r"(?<!\w)Korporacj[aiąę] ([A-Z])(?![\w-])\.?", r"\1 Corp.", "X사 → X Corp. (Tłumacz)"),
]


def zakres(kr: str, *tokeny: str) -> str:
    return " | ".join((kr,) + tokeny) + " & !@StoryData/"


def rzeczownik(sc: str, pary: list[tuple[str, str]], uwaga: str, male: bool = True) -> list:
    out = []
    for s, n in pary:
        out.append((sc, rf"(?<!\w){s}(?!\w)", n, uwaga))
        if male:
            out.append((sc, rf"(?<!\w){s[0].lower() + s[1:]}(?!\w)", n[0].lower() + n[1:], uwaga))
    return out


def statusy() -> list:
    r = []
    # 화상: Podpalenie → Oparzenie (oba nijakie)
    sc = zakres("화상", "Combustion")
    r += rzeczownik(sc, [("Podpalenie", "Oparzenie"), ("Podpalenia", "Oparzenia"), ("Podpaleniem", "Oparzeniem"),
                         ("Podpaleniu", "Oparzeniu"), ("Podpaleń", "Oparzeń"), ("Podpaleniami", "Oparzeniami"),
                         ("Podpaleniach", "Oparzeniach"), ("Podpaleniom", "Oparzeniom")], "화상 → Oparzenie")
    # 진동: Wstrząs (m) → Drżenie (n)
    sc = zakres("진동", "Vibration")
    r.append((sc, r"(?<!\w)Wstrząsowa Tożsamość(?!\w)", "Tożsamość Drżenia", "진동 인격"))
    r.append((sc, r"(?<!\w)([Ss]zczególn|[Ss]pecjaln|[Dd]odatkow|[Zz]wykł|[Pp]rzekształcon|[Zz]ałaman|[Nn]owy?)y Wstrząs(?!\w)",
              r"\1e Drżenie", "진동 — przymiotnik r. nijaki"))
    r.append((sc, r"(?<!\w)Wstrząs równy(?!\w)", "Drżenie równe", "진동"))
    r += rzeczownik(sc, [("Wstrząsu", "Drżenia"), ("Wstrząsem", "Drżeniem"), ("Wstrząsowi", "Drżeniu"),
                         ("Wstrząsie", "Drżeniu"), ("Wstrząsy", "Drżenia"), ("Wstrząsów", "Drżeń"),
                         ("Wstrząsami", "Drżeniami"), ("Wstrząsach", "Drżeniach"), ("Wstrząs", "Drżenie")],
                    "진동 → Drżenie", male=False)
    # 파열: Rozdarcie → Rozerwanie (oba nijakie); „Rozdarcie przestrzeni” (공간 절단) to nazwa Tłumacza
    sc = zakres("파열", "Burst")
    for s, n in [("Rozdarcie", "Rozerwanie"), ("Rozdarcia", "Rozerwania"), ("Rozdarciem", "Rozerwaniem"),
                 ("Rozdarciu", "Rozerwaniu"), ("Rozdarć", "Rozerwań"), ("Rozdarciami", "Rozerwaniami"),
                 ("Rozdarciach", "Rozerwaniach"), ("Rozdarciom", "Rozerwaniom")]:
        r.append((sc, rf"(?<!\w){s}(?!\w)(?! przestrzeni)", n, "파열 → Rozerwanie"))
    # 충전: Ładowanie (n) → Ładunek (m)
    sc = zakres("충전", "Charge")
    r.append((sc, r"(?<!\w)([Ss]zczególn|[Ss]pecjaln|[Uu]nikaln|[Dd]odatkow|[Zz]ałaman|[Zz]wykł|[Cc]ał|[Pp]osiadan|[Zz]użyt)e Ładowanie(?!\w)",
              r"\1y Ładunek", "충전 — przymiotnik r. męski"))
    r.append((sc, r"(?<!\w)Ładowanie (zużyt|kompletn|posiadan)e(?!\w)", r"Ładunek \1y", "충전"))
    r += rzeczownik(sc, [("Ładowania", "Ładunku"), ("Ładowaniem", "Ładunkiem"), ("Ładowaniu", "Ładunku"),
                         ("Ładowań", "Ładunków"), ("Ładowanie", "Ładunek")], "충전 → Ładunek", male=False)
    # 관통: Kłucie → Przebicie
    sc = zakres("관통", "Penetrate")
    r.append((sc, r"(?<!\w)(Umiejętnoś\w+|umiejętnoś\w+|[Oo]brażeni\w*|[Oo]brażeń) [Kk]łut\w+", r"\1 Przebicia", "관통"))
    r += rzeczownik(sc, [("Kłucie", "Przebicie"), ("Kłucia", "Przebicia"), ("Kłuciem", "Przebiciem"),
                         ("Kłuciu", "Przebiciu")], "관통 → Przebicie")
    for s, n in [("e", "e"), ("ej", "ej"), ("ych", "ych"), ("ą", "ą"), ("a", "a"), ("y", "y"), ("ym", "ym"), ("ymi", "ymi")]:
        r.append((sc, rf"(?<!\w)([Kk])łut{s}(?!\w)", f"przebijając{n}", "관통 — obrażenia przebijające"))
    # 타격: Obuch (m) → Uderzenie (n); przymiotnik „obuchowy” zostaje
    sc = zakres("타격")
    r.append((sc, r"(?<!\w)(Umiejętnoś\w+|umiejętnoś\w+|[Oo]brażeni\w*|[Oo]brażeń) Obuchow\w+", r"\1 Uderzenia", "타격"))
    r.append((sc, r"(?<!\w)(Przebicia|Cięcia) i Obuchowych(?!\w)", r"\1 i Uderzenia", "타격"))
    r.append((sc, r"(?<!\w)(Przebicie|Cięcie) i Obuchowe(?!\w)", r"\1 i Uderzenie", "타격"))
    r.append((sc, r"(?<!\w)Obuchow(\w+)", r"obuchow\1", "타격 — przymiotnik małą literą (Tłumacz: „Klątwa obuchowa”)"))
    r += rzeczownik(sc, [("Obuchu", "Uderzenia"), ("Obuchem", "Uderzeniem"), ("Obuchowi", "Uderzeniu"),
                         ("Obuch", "Uderzenie")], "타격 → Uderzenie", male=False)
    # grzechy
    sc = "오만 & !긍지 & !품격 & !@StoryData/"
    r += rzeczownik(sc, [("Duma", "Pycha"), ("Dumy", "Pychy"), ("Dumę", "Pychę"), ("Dumą", "Pychą"), ("Dumie", "Pysze")],
                    "오만 → Pycha", male=False)
    sc = "우울 & !슬픔 & !애 & !@StoryData/"
    r += rzeczownik(sc, [("Smutek", "Przygnębienie"), ("Smutku", "Przygnębienia"), ("Smutkiem", "Przygnębieniem")],
                    "우울 → Przygnębienie", male=False)
    sc = "탐식 & !@StoryData/"
    r += rzeczownik(sc, [("Ochłota", "Obżarstwo"), ("Ochłoty", "Obżarstwa"), ("Ochłotę", "Obżarstwo"),
                         ("Ochłotą", "Obżarstwem"), ("Ochłocie", "Obżarstwu")], "탐식 → Obżarstwo", male=False)
    sc = "출혈 & !파열 & !Burst & !@StoryData/"
    r.append((sc, r"(?<!\w)(\d+) Rozdarcia(?!\w)", r"\1 Krwawienia", "출혈 = Krwawienie (błąd AI)"))
    sc = "색욕 & !욕망 & !@StoryData/"
    r += rzeczownik(sc, [("Pożądanie", "Żądza"), ("Pożądania", "Żądzy"), ("Pożądaniem", "Żądzą"), ("Pożądaniu", "Żądzy")],
                    "색욕 → Żądza", male=False)
    return r


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace("\n", "\\n")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--magazyn", type=Path, default=ROOT / "tlumaczenie")
    ap.add_argument("--localize", type=Path, default=ROOT / "index" / "localize")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)

    import json
    rules_md = []
    with Snapshot.open(args.localize) as snap:
        for f in sorted((args.magazyn / "pliki").rglob("*.json")):
            logical = f.relative_to(args.magazyn / "pliki").as_posix()
            entries = json.loads(f.read_text(encoding="utf-8"))["entries"]
            cand = [(a, e) for a, e in entries.items() if e.get("origin") == "ai" and a.endswith("messageDesc")]
            if not cand or logical not in snap.files.get("kr", {}):
                continue
            kr = dict(iter_strings(load_json(snap.read("kr", logical))))
            for addr, e in cand:
                nowy = opis_wyboru(kr.get(addr, ""))
                if nowy and nowy != e["pl"]:
                    rules_md.append((f"^{logical} :: {addr}", r"\A" + re.escape(e["pl"]).replace("\n", "\\n") + r"\Z",
                                     esc(nowy), "opis wyboru — wzór Tłumacza"))
    lines = [
        "# K16 — terminy statusów i słów kluczowych według Tłumacza (E-107, decyzja Właściciela 30.11.2026).",
        "# Wygenerowano: tools/terminy_tlumacza.py; stosowanie: tools/korekta_ai.py podmiany --id K16.",
        "# Kolumny: zakres (^plik :: adres / KR | token & !@ścieżka) / wzorzec regex / zamiana / uwaga.",
        "# 1. Opisy wyborów (messageDesc) według wzoru Tłumacza.",
    ]
    lines += ["\t".join(r) for r in rules_md]
    lines.append("# 2. E.G.O Gift, X Corp.")
    lines += ["\t".join(r) for r in OGOLNE]
    lines.append("# 3. Terminy statusów (tylko teksty z terminem KR / tokenem statusu, bez StoryData/).")
    lines += ["\t".join(r) for r in statusy()]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"opisy wyborów: {len(rules_md)}; ogólne: {len(OGOLNE)}; statusy: {len(statusy())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
