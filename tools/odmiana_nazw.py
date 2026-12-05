#!/usr/bin/env python3
"""Odmiana polskich nazw wielowyrazowych (pomocniczo, Morfeusz 2) — dla generatora K15.

Nazwy jednostek, Umiejętności i statusów to frazy rzeczownikowe: przymiotniki + rzeczownik
główny (+ dopełnienia, które się nie odmieniają: „Ojciec Kciuka”, „Uczeń z Małego Palca”).
``odmien(fraza, przypadek, liczba)`` odmienia grupę główną (przymiotniki przed i po pierwszym
rzeczowniku, zgodne z nim), resztę zostawia. Zwraca ``None``, gdy frazy nie da się pewnie
odmienić (np. nazwa czasownikowa „Zmiażdżyć kości”, słowo nieznane słownikowi).

Moduł jest używany wyłącznie przy *generowaniu* jawnych tabel reguł (``paczki_ai/K15_*.tsv``);
build i import z niego nie korzystają. Wymaga ``pip install morfeusz2``.
"""
from __future__ import annotations

import functools
import re

PRZYPADKI = ("nom", "gen", "dat", "acc", "inst", "loc")
TOKEN_RE = re.compile(r"\w+(?:-\w+)*|\s+|[^\w\s]")


@functools.lru_cache(maxsize=1)
def _morf():
    import morfeusz2  # noqa: PLC0415 — zależność opcjonalna, tylko dla generatora

    return morfeusz2.Morfeusz(expand_tags=True)


@functools.lru_cache(maxsize=200_000)
def analizy(slowo: str) -> tuple[tuple[str, str], ...]:
    """[(lemat, tag)] — lemat z sufiksem homonimów (``:s1``), jak przyjmuje ``generate``."""
    out = []
    for cand in dict.fromkeys((slowo, slowo.lower())):
        wynik = _morf().analyse(cand)
        if any(end > 1 for _, end, _ in wynik):
            return ()  # słowo dzielone na segmenty (np. z łącznikiem) — nie odmieniamy
        for _, _, (_, lemat, tag, kwal, _q) in wynik:
            if tag.startswith(("depr", "ign")) or lemat[:1].isupper() and not cand[:1].isupper():
                continue
            if lemat[:1].isupper() and any(k in kwal for k in ("nazwisko", "imię")):
                continue  # „Trzewiki” to trzewiki, nie nazwisko Trzewik
            out.append((lemat, tag))
    return tuple(out)


@functools.lru_cache(maxsize=50_000)
def formy(lemat: str) -> tuple[tuple[str, str], ...]:
    return tuple((f[0], f[2]) for f in _morf().generate(lemat))


def _cechy(tag: str) -> list[str]:
    return tag.split(":")


def _pos(tag: str) -> str:
    return tag.split(":", 1)[0]


def _ma(tag: str, przypadek: str, liczba: str) -> bool:
    c = _cechy(tag)
    return len(c) > 2 and liczba in c[1].split(".") and przypadek in c[2].split(".")


def _rodzaj(tag: str) -> set[str]:
    c = _cechy(tag)
    pos = c[0]
    idx = 3
    if pos in ("subst", "depr"):
        idx = 3
    elif pos in ("adj", "ppas", "pact"):
        idx = 3
    return set(c[idx].split(".")) if len(c) > idx else set()


def _wielkosc(wzor: str, slowo: str) -> str:
    if wzor.isupper() and len(wzor) > 1:
        return slowo.upper()
    if wzor[:1].isupper():
        return slowo[:1].upper() + slowo[1:]
    return slowo


def _wybierz(lemat: str, pos: tuple[str, ...], przypadek: str, liczba: str, rodzaj: set[str],
             wzor: str, aspekt: str | None = None) -> str | None:
    kandydaci = []
    for forma, tag in formy(lemat):
        if _pos(tag) not in pos or not _ma(tag, przypadek, liczba):
            continue
        c = _cechy(tag)
        if _pos(tag) in ("adj", "ppas", "pact"):
            if "pos" not in c and _pos(tag) == "adj":
                continue
            if rodzaj and not (_rodzaj(tag) & rodzaj):
                continue
            if "neg" in c:
                continue
            if aspekt and aspekt not in c:
                continue
        kandydaci.append(forma)
    if not kandydaci:
        return None
    # rzeczownik może mieć warianty (np. „Kiciusiu”/„Kiciuś”); bierzemy pierwszy słownikowy
    return _wielkosc(wzor, kandydaci[0])


ADJ = ("adj", "ppas", "pact")
SUBST = ("subst", "depr")


def _glowa(slowa: list[str], liczba: str):
    """{indeks: (lemat, pos, rodzaj, aspekt)} dla słów grupy głównej albo None.

    Grupa główna = przymiotniki* rzeczownik przymiotniki* (zgodne w rodzaju i liczbie),
    wszystkie w mianowniku; reszta frazy (dopełniacze, wyrażenia przyimkowe) się nie odmienia.
    """
    nom_an = []
    for s in slowa:
        nom_an.append([(l, t) for l, t in analizy(s) if _pos(t) in ADJ + SUBST and _ma(t, "nom", liczba)])
    run = 0
    while run < len(slowa) and nom_an[run]:
        run += 1
    if run == 0:
        return None
    for head in range(run - 1, -1, -1):
        substy = [(l, t) for l, t in nom_an[head] if _pos(t) in SUBST]
        for lem, tag in substy:
            rodz = _rodzaj(tag)
            przed = []
            for j in range(head):
                aj = [(l, t) for l, t in nom_an[j] if _pos(t) in ADJ and _rodzaj(t) & rodz]
                if not aj:
                    break
                przed.append(aj[0])
            if len(przed) != head:
                continue
            grupa = {head: (lem, SUBST, rodz, None)}
            for j, (l, t) in enumerate(przed):
                grupa[j] = (l, (_pos(t),), rodz, _cechy(t)[-2] if _pos(t) != "adj" else None)
            for j in range(head + 1, run):
                aj = [(l, t) for l, t in nom_an[j] if _pos(t) in ADJ and _rodzaj(t) & rodz]
                if not aj or any(_pos(t) in SUBST for _, t in nom_an[j]):
                    break
                l, t = aj[0]
                grupa[j] = (l, (_pos(t),), rodz, _cechy(t)[-2] if _pos(t) != "adj" else None)
            return grupa
    return None


def liczba_frazy(fraza: str) -> str | None:
    pierwszy = fraza.split(" - ")[0]
    slowa = [t for t in TOKEN_RE.findall(pierwszy) if re.match(r"\w", t)]
    if not slowa:
        return None
    wyniki = [(len(g), -i, liczba) for i, liczba in enumerate(("sg", "pl")) if (g := _glowa(slowa, liczba))]
    return max(wyniki)[2] if wyniki else None


def odmien(fraza: str, przypadek: str, liczba: str | None = None) -> str | None:
    """Fraza w danym przypadku (liczba jak w mianowniku frazy). ``None`` = nie umiem pewnie."""
    if przypadek == "nom":
        return fraza
    czesci = fraza.split(" - ", 1)
    pierwsza = czesci[0]
    tokeny = TOKEN_RE.findall(pierwsza)
    idx_slow = [i for i, t in enumerate(tokeny) if re.match(r"\w", t)]
    slowa = [tokeny[i] for i in idx_slow]
    if not slowa:
        return None
    liczba = liczba or liczba_frazy(fraza)
    if liczba is None:
        return None
    grupa = _glowa(slowa, liczba)
    if not grupa:
        return None
    for j, (lemat, pos, rodz, aspekt) in grupa.items():
        forma = _wybierz(lemat, pos, przypadek, liczba, rodz, slowa[j], aspekt)
        if forma is None:
            return None
        tokeny[idx_slow[j]] = forma
    wynik = "".join(tokeny)
    return wynik + (" - " + czesci[1] if len(czesci) > 1 else "")


CZASOWNIKOWE = ("fin", "praet", "impt", "inf", "imps", "bedzie", "pcon", "pant", "winien", "pred", "aglt")


def nominalna(fraza: str) -> bool:
    """Fraza bez form czasownikowych (np. „Szalony rumak rozdziera pustkę” — nie)."""
    for t in TOKEN_RE.findall(fraza):
        if not re.match(r"[^\W\d_]", t):
            continue
        an = analizy(t)
        if an and all(_pos(tag) in CZASOWNIKOWE for _, tag in an):
            return False
        if an and _pos(an[0][1]) in CZASOWNIKOWE and not any(_pos(tag) in ADJ + SUBST for _, tag in an):
            return False
    return True


def wszystkie_formy(fraza: str) -> dict[str, str] | None:
    if not nominalna(fraza):
        return None
    liczba = liczba_frazy(fraza)
    if liczba is None:
        return None
    out = {}
    for p in PRZYPADKI:
        f = odmien(fraza, p, liczba)
        if f is None:
            return None
        out[p] = f
    return out


if __name__ == "__main__":  # szybki podgląd
    import sys

    for f in sys.argv[1:]:
        print(f, "→", wszystkie_formy(f))
