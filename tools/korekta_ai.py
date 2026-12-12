#!/usr/bin/env python3
"""Rule-based corrections of AI entries → AI correction return (one AI procedure, D-13).

Korekty wpisów ``"origin": "ai"`` w ``tlumaczenie/`` wykonywane regułami i zapisywane
**wyłącznie** jako zwrotka korekty AI (``zwrotki/ai/<ID>_<slug>/``) przez
``tools/export_zwrotka_ai.py --tryb ai --bazowy tlumaczenie``. Magazyn zmienia się
dopiero po rejestracji zwrotki i ``tools/rebuild_store.py --write``.

Tryby:

* ``artefakty`` — usuwa z tekstów AI przecieki etykiet elementów pakietu
  (``— nazwa] ``, ``— opis] ``, ``(ulepszenie N) — moneta N, efekt N — opis] ``),
  które trafiły do gry z rekonstrukcji ``R01`` (E-090);
* ``terminy`` — nomenklatura Tłumacza (``Tłumacz ma zawsze pierwszeństwo``):
  1. nazwy własne o identycznym KR co wpisy zwrotek ``--nazwy`` (np. ``K03``:
     nazwy E.G.O, pasywek, umiejętności z surowych przekładów Tłumacza),
  2. tytuły wiążące z glosariusza Tłumacza (Canto, Intervallo) dla identycznego KR,
  3. reguły terminów z ``glossary_pl.tsv`` (``REGULY``), każda ograniczona do
     wpisów, których KR (albo EN) zawiera dany termin;
* ``mapa`` — uzupełnia wpisy AI, które zostały po angielsku (PL = EN), jawną tabelą
  ``--mapa`` (TSV: KR, EN, PL, źródło; ``\n`` = łamanie wiersza) dla identycznej pary
  KR + EN, np. ``paczki_ai/B01_nazwy_pasywek.tsv`` (E-091). Wiersze z PL = EN to
  świadome decyzje 1:1 i niczego nie zmieniają;
* ``podmiany`` — podmienia w tekstach AI stare formy nazw na formy Tłumacza jawną
  tabelą ``--podmiany`` (TSV: zakres KR, wzorzec regex, zamiana, uwaga): reguła działa
  tylko na wpisach, których KR zawiera ``zakres KR`` (``*`` = bez ograniczenia, ``=KR`` = KR
  dokładnie równy, ``@ścieżka`` = plik logiczny zaczyna się od ``ścieżka``, ``^plik :: adres`` =
  dokładnie ten wpis, jak w linii ``źródło:`` zwrotek; warunki można łączyć `` & ``, negować ``!``,
  a alternatywy podawać `` | ``, np. ``화상 | [Combustion] & !@StoryData/``), np.
  ``paczki_ai/K06_nazwy_tlumacza_w_tekstach.tsv`` (E-093),
  ``paczki_ai/K07_cudzyslowy_komentatorow.tsv`` (E-094).

Wpisy zwrotek ``--chronione`` (domyślnie te same co ``--nazwy``) nie są nigdy
zmieniane — to teksty Tłumacza. Wpisy Tłumacza (bez ``origin``) nie są czytane.

Użycie::

    python tools/korekta_ai.py artefakty --id K04 --out zwrotki/ai/K04_artefakty_etykiet
    python tools/korekta_ai.py terminy --id K05 --nazwy zwrotki/ai/K03_nomenklatura_tlumacza \\
        --out zwrotki/ai/K05_terminy_tlumacza
    python tools/korekta_ai.py mapa --id B01 --mapa paczki_ai/B01_nazwy_pasywek.tsv \\
        --nazwy zwrotki/ai/K03_nomenklatura_tlumacza --out zwrotki/ai/B01_nazwy_pasywek
    python tools/korekta_ai.py podmiany --id K06 --podmiany paczki_ai/K06_nazwy_tlumacza_w_tekstach.tsv \\
        --nazwy zwrotki/ai/K03_nomenklatura_tlumacza --out zwrotki/ai/K06_nazwy_tlumacza_w_tekstach
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Callable

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import export_zwrotka_ai
from tools.localize import Snapshot, iter_strings, load_json

ROOT = Path(__file__).resolve().parent.parent
PL_LETTERS = set("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ")

# --------------------------------------------------------------------------- artefakty
ARTIFACT_RE = re.compile(r"^(?:\(ulepszenie \d+\) )?(?:— moneta \d+, efekt \d+ )?— (?:nazwa|opis)\] ?")


def fix_artifacts(pl: str, kr: str, en: str) -> str:
    return ARTIFACT_RE.sub("", pl, count=1)


# --------------------------------------------------------------------------- terminy
def W(word: str) -> str:
    """Regex for a whole word (Unicode-aware boundaries)."""
    return rf"(?<![\w]){word}(?![\w])"


def case_map(mapping: dict[str, str]) -> list[tuple[str, str]]:
    """Exact word forms → replacement, plus the lower-case variant of each."""
    out: list[tuple[str, str]] = []
    for old, new in mapping.items():
        out.append((W(re.escape(old)), new))
        low_old, low_new = old[:1].lower() + old[1:], new[:1].lower() + new[1:]
        if low_old != old:
            out.append((W(re.escape(low_old)), low_new))
    return out


def stem_swap(old_stem: str, new_stem: str, endings: str) -> list[tuple[str, Callable]]:
    """``Old<ending>`` → ``New<ending>`` with first-letter case preserved."""
    pat = rf"(?<![\w])([{old_stem[0].upper()}{old_stem[0].lower()}]){re.escape(old_stem[1:])}({endings})(?![\w])"

    def repl(m: re.Match) -> str:
        first = new_stem[0].upper() if m.group(1).isupper() else new_stem[0].lower()
        return first + new_stem[1:] + m.group(2)

    return [(pat, repl)]


STAGGER = (
    # rzeczownik 흐트러짐 (nagłówek stanu, etykiety UI) — bez końcówki fleksyjnej, także wersaliki
    [(r"(?<![\w])OSZOŁOMIENIE(?![\w])", "PRZEŁAMANIE"),
     (r"(?<![\w])Oszołomienie(?![\w])", "Przełamanie"),
     (r"(?<![\w])oszołomienie(?![\w])", "przełamanie"),
     (r"(?<![\w])oszołomienia(?![\w])", "przełamania"),
     # mianownik l. mn. bez końcówki fleksyjnej („흐트러짐 상태인 아군”)
     (r"(?<![\w])([Oo])szołomieni(?![\w])", lambda m: ("P" if m.group(1).isupper() else "p") + "rzełamani")]
    # 3. os. i 2. os. (흐트러뜨리거나 처치한다 = „przełamuje lub zabija”, „przełamujesz”)
    + [(r"(?<![\w])([Oo])szłamia(?![\w])", lambda m: ("P" if m.group(1).isupper() else "p") + "rzełamuje"),
       (r"(?<![\w])([Oo])szołomiasz(?![\w])", lambda m: ("P" if m.group(1).isupper() else "p") + "rzełamujesz")]
    + stem_swap("oszołomieni", "przełamani", "e|a|u|em|ami|ach|om")
    + stem_swap("oszołamiani", "przełamani", "e|a|u|em|ami|ach|om")
    + stem_swap("oszołamieni", "przełamani", "e|a|u|em|ami|ach|om")
    + stem_swap("ogłuszeni", "przełamani", "e|a|u|em|ami|ach|om|")
    + stem_swap("oszołomień", "przełamań", "")
    + stem_swap("oszołomion", "przełaman", r"\w*")
    + stem_swap("ogłuszon", "przełaman", r"\w*")
    + stem_swap("oszołomić", "przełamać", "")
    + stem_swap("ogłuszyć", "przełamać", "")
    + stem_swap("oszołomił", "przełamał", r"\w*")
    + stem_swap("ogłuszył", "przełamał", r"\w*")
    + stem_swap("oszołomią", "przełamią", "")
    + stem_swap("ogłuszą", "przełamią", "")
    + stem_swap("oszołomi", "przełamie", "")
    + stem_swap("ogłuszy", "przełamie", "")
    + stem_swap("oszołomiono", "przełamano", "")
    + stem_swap("ogłuszono", "przełamano", "")
    + stem_swap("oszołamiają", "przełamują", "")
    + stem_swap("ogłuszają", "przełamują", "")
    + stem_swap("oszołamion", "przełaman", r"\w*")
    + stem_swap("oszołamuj", "przełamuj", "e|ą|esz|emy|ecie")
    + stem_swap("nieoszołomion", "nieprzełaman", r"\w*")
    + stem_swap("oszołomuj", "przełamuj", "e|ą|esz|emy|ecie")
    + stem_swap("oszołamić", "przełamać", "")
    + stem_swap("oszołomia", "przełamuje", "")
    + stem_swap("oszołom", "przełam", "")
    + stem_swap("oszołamiasz", "przełamujesz", "")
    + stem_swap("oszołamiać", "przełamywać", "")
    + stem_swap("ogłuszać", "przełamywać", "")
    + stem_swap("oszołamia", "przełamuje", "")
    + stem_swap("ogłusza", "przełamuje", "")
)

DISTORTION = (
    stem_swap("wypaczeni", "zniekształceni", "e|a|u|em|ami|ach|om")
    + stem_swap("wypaczeń", "zniekształceń", "")
    + stem_swap("wypaczon", "zniekształcon", r"\w*")
    + stem_swap("wypaczając", "zniekształcając", r"\w*")
    + stem_swap("wypaczać", "zniekształcać", "")
    + stem_swap("wypaczą", "zniekształcą", "")
    + stem_swap("wypacza", "zniekształca", "")
)

MIRROR_DUNGEON = case_map({
    "Lustrzane Lochy": "Lochy Lustra", "Lustrzanych Lochów": "Lochów Lustra",
    "Lustrzanych Lochach": "Lochach Lustra", "Lustrzanych Loch": "Lochów Lustra", "Lustrzanym Lochom": "Lochom Lustra",
    "Lustrzanymi Lochami": "Lochami Lustra", "Lustrzany Loch": "Loch Lustra",
    "Lustrzanego Lochu": "Lochu Lustra", "Lustrzanym Lochu": "Lochu Lustra",
    "Lustrzanemu Lochowi": "Lochowi Lustra", "Lustrzanym Lochem": "Lochem Lustra",
})

# Każda reguła: kr = podciągi KR (dowolny), en = regex EN (opcjonalnie), bez_kr = wyklucz,
# gdy KR zawiera którykolwiek; subs = (regex, zamiana) w kolejności.
REGULY: list[dict] = [
    {"id": "stagger", "opis": "흐트러짐 Stagger → Przełamanie (glosariusz: 흐트러지다 (전투) → przełamanie)",
     "kr": ["흐트러"], "en": r"(?i)stagger", "bez_kr": ["기절"], "subs": STAGGER},
    {"id": "distortion", "opis": "뒤틀림/왜곡 Distortion → Zniekształcenie (zamiast Wypaczenie)",
     "kr": ["뒤틀", "왜곡"], "en": r"(?i)distort", "subs": DISTORTION},
    {"id": "gloom", "opis": "우울 Gloom → Przygnębienie (zamiast Posępność)",
     "kr": ["우울"], "en": r"Gloom", "subs": [
         (W("Posępnością"), "Przygnębieniem"), (W("posępnością"), "przygnębieniem"),
         (r"(?<![\w])(w|o|przy|ku|W|O|Przy|Ku) Posępności(?![\w])", r"\1 Przygnębieniu"),
         (W("Posępności"), "Przygnębienia"), (W("posępności"), "przygnębienia"),
         (W("Posępność"), "Przygnębienie"), (W("posępność"), "przygnębienie")]},
    {"id": "envy", "opis": "질투 Envy → Zazdrość (zamiast Zawiść)",
     "kr": ["질투"], "en": r"Envy", "subs": case_map({"Zawiścią": "Zazdrością", "Zawiści": "Zazdrości", "Zawiść": "Zazdrość"})},
    {"id": "index", "opis": "검지 The Index → Wskaziciel (zamiast Wskazujący)",
     "kr": ["검지"], "en": r"\bIndex\b", "subs": case_map({
         "Wskazującego": "Wskaziciela", "Wskazującemu": "Wskazicielowi", "Wskazującym": "Wskazicielem",
         "Wskazujący": "Wskaziciel"})},
    {"id": "mephistopheles", "opis": "메피스토펠레스 → Mephistopheles (zamiast Mefistofeles)",
     "kr": ["메피스토펠레스"], "en": r"Mephistopheles", "subs": [(r"Mefistofeles", "Mephistopheles")]},
    {"id": "mefi", "opis": "메피 (zdrobnienie) → Mefi (r. m.)",
     "kr": ["메피"], "en": r"\bMephi\b", "subs": [
         (r"Mephi była głodniutka", "Mefi był głodniutki"),
         (W("Mephiego"), "Mefiego"), (W("Mephiemu"), "Mefiemu"), (W("Mephim"), "Mefim"), (W("Mephi"), "Mefi")]},
    {"id": "kierownik", "opis": "관리자 → Kierownik (bez „Wykonawczy”, bez „Menedżer”)",
     "kr": ["관리자"], "en": r"Executive Manager|\bManager\b", "bez_kr": ["매니저"], "subs": case_map({
         "Kierowniku Wykonawczym": "Kierowniku", "Kierowniku Wykonawczy": "Kierowniku",
         "Kierownika Wykonawczego": "Kierownika", "Kierownika Wykonawczemu": "Kierownikowi",
         "Kierownikowi Wykonawczemu": "Kierownikowi", "Kierownikiem Wykonawczym": "Kierownikiem",
         "Kierownika Wykonawczy": "Kierownika", "Kierownik Wykonawczy": "Kierownik",
         "Panie Menedżerze": "Panie Kierowniku", "Menedżerze": "Kierowniku", "Menedżera": "Kierownika",
         "Menedżerem": "Kierownikiem", "Menedżerowi": "Kierownikowi", "Menedżer": "Kierownik"})},
    {"id": "grzesznik", "opis": "수감자 Sinner → Grzesznik (zamiast Skazaniec)",
     "kr": ["수감자"], "subs": [(W(old), new) for o, new in {
         "Skazańcami": "Grzesznikami", "Skazańcowi": "Grzesznikowi", "Skazańcom": "Grzesznikom",
         "Skazańców": "Grzeszników", "Skazańcem": "Grzesznikiem", "Skazańcu": "Grzeszniku",
         "Skazańca": "Grzesznika", "Skazańcy": "Grzesznicy", "Skazaniec": "Grzesznik"}.items()
         for old in (o, o.lower())]},
    {"id": "don_quixote", "opis": "돈키호테 → Don Quixote (nieodm., r. ż.)",
     "kr": ["돈키호테"], "subs": [(r"(?<![\w])Don Kichot\w*", "Don Quixote")]},
    {"id": "imiona_nieodm", "opis": "imiona kobiet i Hong Lu nieodmienne (Faust, Ishmael, Rodion, Outis, Charon, Hong Lu)",
     "kr": ["홍루", "이스마엘", "파우스트", "로쟈", "오티스", "카론"], "subs": [
         (r"(?<![\w])(Hong Lu|Ishmael|Faust|Rodion|Outis|Charon)(?:a|owi|em|ie)(?![\w])", r"\1")]},
    {"id": "anomalia", "opis": "환상체 Abnormality → Anomalia",
     "kr": ["환상체"], "subs": case_map({
         "Abnormalnościami": "Anomaliami", "Abnormalnościom": "Anomaliom", "Abnormalnością": "Anomalią",
         "Abnormalności": "Anomalii", "Abnormalność": "Anomalia"}) + [("@PL@" + W("Abnormality"), "Anomalia")]},
    {"id": "tozsamosc", "opis": "인격 Identity → Tożsamość (zamiast Osobowość)",
     "kr": ["인격"], "subs": [(W(o), n) for o, n in {
         "Osobowościami": "Tożsamościami", "Osobowościach": "Tożsamościach", "Osobowościom": "Tożsamościom",
         "Osobowością": "Tożsamością", "Osobowości": "Tożsamości", "Osobowość": "Tożsamość"}.items()]},
    {"id": "barwny_fikser", "opis": "색 해결사/특색 Color Fixer → Barwny Fikser",
     "kr": ["색 해결사", "특색"], "en": r"Color Fixer", "subs": [
         (r"(?<![\w])(?:Fixer|Fikser)owi Koloru(?![\w])", "Barwnemu Fikserowi"),
         (r"(?<![\w])(?:Fixer|Fikser)em Koloru(?![\w])", "Barwnym Fikserem"),
         (r"(?<![\w])(?:Fixer|Fikser)a Koloru(?![\w])", "Barwnego Fiksera"),
         (r"(?<![\w])(?:Fixer|Fikser) Koloru(?![\w])", "Barwny Fikser"),
         (r"(?<![\w])Kolorow(y|ych|i|ego|emu|ym|ymi) (Fikser\w*|Fixer\w*)", lambda m: "Barwn" + m.group(1) + " Fikser" + re.sub(r"^(Fikser|Fixer)", "", m.group(2)))]},
    {"id": "fikser", "opis": "해결사 Fixer → Fikser (w polskim zdaniu)",
     "kr": ["해결사"], "subs": [
         ("@PL@" + r"(?<![\w])(?<!Office )(?<!Association )(?<!Workshop )(?<!Color )(?<!Lone )Fixer(a|em|ze|zy|owi|ów|ami|om|ach|)(?![\w])", r"Fikser\1")]},
    {"id": "kolej", "opis": "거울굴절철도 Refraction Railway → Lustrzana Kolej Refrakcyjna",
     "kr": ["굴절"], "en": r"Refraction Railway", "subs": [
         (r"(?<![\w])([Uu]kończ) (?:Lustrzaną )?Kolej Załamania", r"\1 Lustrzaną Kolej Refrakcyjną"),
         (r"(?<![\w])(?:Lustrzanej )?Kolei Załamania(?![\w])", "Lustrzanej Kolei Refrakcyjnej"),
         (r"(?<![\w])(?:Lustrzaną )?Koleją Załamania(?![\w])", "Lustrzaną Koleją Refrakcyjną"),
         (r"(?<![\w])(?:Lustrzana )?Kolej Załamania(?![\w])", "Lustrzana Kolej Refrakcyjna")]},
    {"id": "lochy_lustra", "opis": "거울 던전 Mirror Dungeon → Lochy Lustra (propozycja Tłumacza)",
     "kr": ["거울 던전", "거울던전"], "en": r"Mirror Dungeon", "subs": MIRROR_DUNGEON},
    {"id": "lustrzane_swiaty", "opis": "거울 세계 → lustrzane światy",
     "kr": ["거울 세계", "거울세계"], "en": r"Mirror World", "subs": [
         (r"(?<![\w])Świat(\w*) Lustrzan(\w*)", lambda m: _sentence_case(m, "lustrzan" + m.group(2) + " świat" + m.group(1)))]},
    {"id": "interpretacja_ego", "opis": "E.G.O 해석 → Interpretacja E.G.O (zamiast Splot Nici E.G.O)",
     "kr": ["E.G.O 해석"], "bez_kr": ["환상"], "subs": [(W("Splot Nici E.G.O"), "Interpretacja E.G.O")]},
    {"id": "interpretacja", "opis": "환상 해석 Threadspin → Interpretacja Anomalii (zamiast Splot Nici)",
     "kr": ["환상해석", "환상 해석"], "en": r"Threadspin", "subs": [
         (W("Splot Nici Ukończony"), "Interpretacja Anomalii ukończona"),
         (r"(?<![\w])([Ww]ykonaj\s+)Splot Nici(?![\w])", r"\1Interpretację Anomalii"),
         (W("Splotu Nici"), "Interpretacji Anomalii"), (W("Splotem Nici"), "Interpretacją Anomalii"),
         (W("Splot Nici"), "Interpretacja Anomalii")]},
    {"id": "loch_nici", "opis": "끈 채광 Thread Luxcavation → Loch Wydobywczy nici",
     "kr": ["끈 채광"], "subs": [(W("Kopalnia Nici"), "Loch Wydobywczy nici"),
                                (r"(?<![\w])(Loch\w* Wydobywcz\w*) Nici", r"\1 nici")]},
    {"id": "hells_chicken", "opis": "헬스 치킨 → Hell’s Chicken (WIĄŻĄCE)",
     "kr": ["헬스 치킨", "헬스치킨", "Hell's Chicken"], "en": r"Hell's Chicken", "subs": [(r"(?<![\w])Piekieln\w* Kurczak\w*", "Hell’s Chicken")]},
    {"id": "intervallo", "opis": "tytuły Intervallo / wydarzeń (WIĄŻĄCE)",
     "kr": ["육참골단", "시간살인시간", "LCB 정기검진", "심야청소", "절차탁춘", "선의의 순례", "타래 엮기", "경험기억"],
     "subs": [
         (W("Oddam Ciało, by Złamać Ich Kości"), "Poświęcić ciało, by zmiażdżyć kości"),
         (W("Czasu Zabijania Czasu"), "Czasu zabijania czasu"), (W("Czas Zabijania Czasu"), "Czas zabijania czasu"),
         (W("Okresowe Badania LCB"), "Okresowe badania LCB"),
         (W("Nocnego Sprzątania"), "Nocnego zamiatania"), (W("Nocne Sprzątanie"), "Nocne zamiatanie"),
         (W("Wiosennego Szlifu"), "Wiosennych szlifów"), (W("Wiosenny Szlif"), "Wiosenne szlify"),
         (W("Pielgrzymki Współczucia"), "Pielgrzymki dobrej woli"), (W("Pielgrzymka Współczucia"), "Pielgrzymka dobrej woli"),
         (W("Splatania Pasm"), "Splatania nici"), (W("Splatanie Pasm"), "Splatanie nici"),
         (W("Pamięci Doświadczenia"), "Pamięci doświadczeń"), (W("Pamięć Doświadczenia"), "Pamięć doświadczeń")]},
    {"id": "syndykaty_c2", "opis": "콩콩이파 Gang Tingtang, 철공회 Ekipa Tieqiu",
     "kr": ["콩콩이", "철공회"], "subs": [
         (W("Gangu Kongkongi"), "Gangu Tingtang"), (W("Gang Kongkongi"), "Gang Tingtang"),
         (W("Związku Ślusarski(?:ego)?"), "Ekipy Tieqiu"), (W("Związek Ślusarski"), "Ekipa Tieqiu"),
         (W("Gangu Tieqiu"), "Ekipy Tieqiu"), (W("Gang Tieqiu"), "Ekipa Tieqiu"),
         (W("Szajki Tieqiu"), "Ekipy Tieqiu"), (W("Szajka Tieqiu"), "Ekipa Tieqiu")]},
]

# Po regułach: przyimek „ze” przed nowym słowem, które go nie wymaga.
PO_REGULACH = [(r"(?<![\w])([Zz])e (Grzeszni\w*|lustrzan\w*|Lustrzan\w*)", r"\1 \2")]


def _sentence_case(m: re.Match, text: str) -> str:
    before = m.string[:m.start()]
    if not before.strip() or before.rstrip(" ")[-1:] in ".!?\n„\"(:—-":
        return text[:1].upper() + text[1:]
    return text


# Tytuły wiążące z glosariusza Tłumacza (identyczny KR całego tekstu albo cytat w tekście).
TYTULY: dict[str, tuple[str, list[str]]] = {
    # KR: (PL Tłumacza, dawne formy AI do zamiany w cytatach)
    "악으로 규정되는": ("Uznana za zło", ["Naznaczające Zło"]),
    "마음이 어긋나는": ("Rozdarty", ["Rozdzierające Serca"]),
    "꿈이 끝나는": ("Przebudzona", ["Koniec Snu"]),
    "바라볼 수밖에 없는": ("Skazany na patrzenie", ["Skazany na Patrzenie"]),
    "끊어지지 않는": ("Nierozerwana", ["Nierozerwalne"]),
    "바라보아지는": ("Obserwowany", ["Pod Spojrzeniem"]),
    "헬스 치킨": ("Hell’s Chicken", []),
    "육참골단": ("Poświęcić ciało,\nby zmiażdżyć kości", []),
}

# Nazwy z --nazwy, których nie przenosimy na inne pliki (etykiety UI o innym znaczeniu).
NAZWY_POMIN_PL = {"Start", "Słaba", "Obżar."}
NAZWY_POMIN_PLIKI = ("FormationNameFilterUI", "ResistText", "BattleUIText", "LimtochessUI")


def apply_rules(pl: str, kr: str, en: str, counts: collections.Counter) -> str:
    has_pl_letters = bool(PL_LETTERS & set(pl))
    for rule in REGULY:
        in_scope = any(k in kr for k in rule["kr"]) or bool(rule.get("en") and re.search(rule["en"], en))
        if not in_scope or any(k in kr for k in rule.get("bez_kr", [])):
            continue
        for pat, repl in rule["subs"]:
            if pat.startswith("@PL@"):
                if not has_pl_letters:
                    continue
                pat = pat[4:]
            new, n = re.subn(pat, repl, pl)
            if n:
                counts[rule["id"]] += n
                pl = new
    for pat, repl in PO_REGULACH:
        pl = re.sub(pat, repl, pl)
    return pl


# --------------------------------------------------------------------------- wspólne
def load_map(path: Path) -> dict[tuple[str, str], str]:
    """TSV KR/EN/PL/źródło → {(KR, EN): PL}; tylko wiersze z PL różnym od EN."""
    out: dict[tuple[str, str], str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        cols = [c.replace("\\n", "\n") for c in line.split("\t")]
        if len(cols) < 3:
            raise ValueError(f"{path}: za mało kolumn: {line[:60]!r}")
        kr, en, pl = cols[0].strip(), cols[1].strip(), cols[2]
        if pl.strip() and pl.strip() != en:
            if out.get((kr, en), pl) != pl:
                raise ValueError(f"{path}: sprzeczne PL dla {kr!r} / {en!r}")
            out[(kr, en)] = pl
    return out


def load_substitutions(path: Path) -> list[tuple[str, re.Pattern, str, str]]:
    """TSV zakres KR / wzorzec / zamiana / uwaga → lista reguł w kolejności pliku."""
    rules = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) < 3:
            raise ValueError(f"{path}: za mało kolumn: {line[:60]!r}")
        scope, pattern, repl = cols[0], cols[1], cols[2]
        if not scope or not pattern:
            raise ValueError(f"{path}: pusty zakres lub wzorzec: {line[:60]!r}")
        rules.append((scope, re.compile(pattern), repl, cols[3] if len(cols) > 3 else ""))
    return rules


def _cond_match(cond: str, kr: str, logical: str, addr: str | None) -> bool:
    """Jeden warunek zakresu; ``addr``/``kr`` = None → sprawdzenie wstępne dla całego pliku."""
    if cond.startswith("!"):
        inner = cond[1:]
        if addr is None and not inner.startswith("@"):
            return True  # negacji warunku KR nie da się rozstrzygnąć dla całego pliku
        return not _cond_match(inner, kr, logical, addr)
    if cond.startswith("^"):
        if addr is None:
            return cond[1:].startswith(logical + " :: ")
        return cond[1:] == f"{logical} :: {addr}"
    if cond.startswith("@"):
        return logical.startswith(cond[1:])
    if cond.startswith("="):
        return cond[1:] in kr if addr is None else cond[1:] == kr.strip()
    return cond == "*" or cond in kr


def scope_match(scope: str, kr: str, logical: str, addr: str | None) -> bool:
    """Zakres reguły: warunki rozdzielone `` & `` (wszystkie muszą być spełnione), ``!`` = negacja,
    alternatywy w warunku KR rozdzielone `` | ``."""
    for cond in scope.split(" & "):
        alts = cond.split(" | ")
        if not any(_cond_match(c, kr, logical, addr) for c in alts):
            return False
    return True


def rules_for_file(rules, logical: str, kr_texts) -> list:
    """Reguły, które mogą zadziałać w pliku ``logical`` (przyspieszenie; kolejność zachowana)."""
    kr_all = "\n".join(kr_texts)
    return [rule for rule in rules if scope_match(rule[0], kr_all, logical, None)]


def apply_substitutions(pl: str, kr: str, rules, counts: collections.Counter, logical: str = "",
                        addr: str = "") -> str:
    new = pl
    for scope, pattern, repl, _ in rules:
        if not scope_match(scope, kr, logical, addr):
            continue
        new, n = pattern.subn(repl, new)
        if n:
            counts["podmiany"] += n
    return new


def parse_return_addresses(paths: list[Path]) -> set[tuple[str, str]]:
    out: set[tuple[str, str]] = set()
    for root in paths:
        files = sorted(root.rglob("*.md")) if root.is_dir() else [root]
        for f in files:
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("   źródło: "):
                    logical, _, addrs = line[len("   źródło: "):].partition(" :: ")
                    for a in addrs.split(" ; "):
                        out.add((logical.strip(), a.strip()))
    return out


def load_sources(snapshot: Snapshot, logical: str) -> tuple[dict, dict]:
    res = []
    for lang in ("kr", "en"):
        if logical in snapshot.files.get(lang, {}):
            res.append(dict(iter_strings(load_json(snapshot.read(lang, logical)))))
        else:
            res.append({})
    return res[0], res[1]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tryb", choices=("artefakty", "terminy", "mapa", "podmiany"))
    parser.add_argument("--podmiany", type=Path, default=None, help="TSV reguł dla trybu podmiany")
    parser.add_argument("--mapa", type=Path, default=None, help="TSV KR/EN/PL dla trybu mapa")
    parser.add_argument("--id", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--tytul", default=None)
    parser.add_argument("--nazwy", type=Path, action="append", default=[], help="zwrotka z nazwami Tłumacza (KR → PL)")
    parser.add_argument("--chronione", type=Path, action="append", default=None, help="zwrotki, których adresów nie zmieniać")
    parser.add_argument("--tlumaczenie", type=Path, default=ROOT / "tlumaczenie")
    parser.add_argument("--localize", type=Path, default=ROOT / "index" / "localize")
    parser.add_argument("--work", type=Path, default=ROOT / "build" / "korekta_ai")
    parser.add_argument("--raport", type=Path, default=None, help="opcjonalny raport JSON z liczbą zmian")
    args = parser.parse_args(argv)

    if args.tryb == "mapa" and not args.mapa:
        parser.error("tryb mapa wymaga --mapa")
    mapping = load_map(args.mapa) if args.tryb == "mapa" else {}
    if args.tryb == "podmiany" and not args.podmiany:
        parser.error("tryb podmiany wymaga --podmiany")
    subst = load_substitutions(args.podmiany) if args.tryb == "podmiany" else []
    protected = parse_return_addresses(args.chronione if args.chronione is not None else args.nazwy)
    if args.work.exists():
        shutil.rmtree(args.work)
    store = args.work / "magazyn"
    shutil.copytree(args.tlumaczenie, store)

    counts: collections.Counter = collections.Counter()
    changed = 0
    with Snapshot.open(args.localize) as snapshot:
        names: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        if args.tryb == "terminy":
            for logical, addr in sorted(parse_return_addresses(args.nazwy)):
                kr, _ = load_sources(snapshot, logical)
                f = args.tlumaczenie / "pliki" / logical
                entry = json.loads(f.read_text(encoding="utf-8"))["entries"].get(addr)
                if entry and kr.get(addr):
                    names[kr[addr].strip()][entry["pl"]] += 1
            names = {k: v for k, v in names.items() if len(v) == 1}
        for f in sorted((store / "pliki").rglob("*.json")):
            logical = f.relative_to(store / "pliki").as_posix()
            doc = json.loads(f.read_text(encoding="utf-8"))
            entries = doc["entries"]
            kr_map = en_map = None
            file_rules = None
            dirty = False
            for addr, entry in entries.items():
                if entry.get("origin") != "ai" or (logical, addr) in protected:
                    continue
                if kr_map is None:
                    kr_map, en_map = load_sources(snapshot, logical)
                kr, en, pl = kr_map.get(addr, ""), en_map.get(addr, ""), entry["pl"]
                if args.tryb == "podmiany":
                    if file_rules is None:
                        file_rules = rules_for_file(subst, logical, kr_map.values())
                    new = apply_substitutions(pl, kr, file_rules, counts, logical, addr)
                elif args.tryb == "mapa":
                    new = pl
                    if pl.strip() == en.strip() and (kr.strip(), en.strip()) in mapping:
                        new = mapping[(kr.strip(), en.strip())]
                        counts["mapa"] += 1
                elif args.tryb == "artefakty":
                    new = fix_artifacts(pl, kr, en)
                    if new != pl:
                        counts["artefakt"] += 1
                else:
                    new = pl
                    key = kr.strip()
                    if key in names and not logical.startswith(NAZWY_POMIN_PLIKI):
                        cand = next(iter(names[key]))
                        if pl not in NAZWY_POMIN_PL and cand != pl and ("\n" not in cand or "\n" in pl):
                            new = cand
                            counts["nazwy_tlumacza"] += 1
                    if key in TYTULY:
                        title = TYTULY[key][0]
                        if "\n" in title and "\n" not in pl:
                            title = title.replace("\n", " ")
                        if new != title:
                            new = title
                            counts["tytuly"] += 1
                    else:
                        for kr_title, (title, olds) in TYTULY.items():
                            if kr_title in kr:
                                for old in olds:
                                    if old in new:
                                        new = new.replace(old, title.replace("\n", " "))
                                        counts["tytuly"] += 1
                    if new == pl:
                        new = apply_rules(pl, kr, en, counts)
                if new != pl:
                    entry["pl"] = new
                    dirty = True
                    changed += 1
            if dirty:
                f.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Zmienione wpisy AI: {changed}; reguły: {dict(sorted(counts.items()))}")
    if args.raport:
        args.raport.write_text(json.dumps({"zmienione": changed, "reguly": dict(sorted(counts.items()))},
                                          ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if not changed:
        return 1
    if args.tryb == "podmiany":
        title = args.tytul or f"formy Tłumacza w tekstach AI według {args.podmiany.name}"
        opis = ("Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej"
                f" tabeli `{args.podmiany.name}` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` —"
                " zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`;"
                " import wyłącznie przez `tools/import_zwrotki.py --ai`.")
    elif args.tryb == "mapa":
        title = args.tytul or f"uzupełnienie wpisów AI po angielsku według {args.mapa.name}"
        opis = ("Uzupełnienie: wpisy AI, które zostały 1:1 po angielsku (PL = EN), przełożone według jawnej tabeli"
                f" `{args.mapa.name}` (KR + EN → PL; glosariusz Tłumacza i istniejące przekłady tego samego KR"
                " mają pierwszeństwo, nazwy obce zostają 1:1). Wygenerowano `tools/korekta_ai.py mapa`;"
                " import wyłącznie przez `tools/import_zwrotki.py --ai`.")
    elif args.tryb == "artefakty":
        title = args.tytul or "usunięcie przecieków etykiet pakietu z tekstów AI"
        opis = ("Korekta: z tekstów AI usunięto przecieki etykiet elementów pakietu (`— nazwa] `, `— opis] `,"
                " `(ulepszenie N) — moneta N, efekt N — opis] `), które trafiały do gry. Pozostała treść bez zmian."
                " Wygenerowano `tools/korekta_ai.py artefakty`; import wyłącznie przez `tools/import_zwrotki.py --ai`.")
    else:
        title = args.tytul or "terminologia i nazwy według Tłumacza"
        opis = ("Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`,"
                " seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie,"
                " Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej"
                " Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…)."
                " Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.")
    return export_zwrotka_ai.main([
        "--tryb", "ai", "--id", args.id, "--tytul", title, "--opis", opis,
        "--tlumaczenie", str(store), "--bazowy", str(args.tlumaczenie), "--out", str(args.out),
    ])


if __name__ == "__main__":
    raise SystemExit(main())
