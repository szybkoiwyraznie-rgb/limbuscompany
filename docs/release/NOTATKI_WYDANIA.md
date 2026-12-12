## Limbus Company — polskie tłumaczenie (wydanie $version)

> **Tłumaczenie jest w toku.** To kolejne wydanie robocze, nie wersja
> ostateczna: z każdą zwrotką Tłumacza przybywa przełożonej fabuły i tekstów,
> a tłumaczenie AI w kolejnych wydaniach jest stopniowo zastępowane jego
> przekładem.

**Tłumaczymy z koreańskiego, nie z angielskiego.** Limbus Company powstaje po
koreańsku i to wersja koreańska jest oryginałem. Angielska lokalizacja służy
tylko do kontroli, dzięki czemu polski tekst oddaje ton, grę słów i ducha
oryginału, bez pośrednictwa angielskiego przekładu.

**Kto tłumaczy.** Przekład tworzy wyspecjalizowany Tłumacz, który czyta po
koreańsku. To on ustala nazwy, terminy i styl. Tam, gdzie jego przekładu
jeszcze nie ma, pomaga tymczasowe tłumaczenie AI, robione również z
koreańskiego i dopasowane do jego słownictwa. Wpisy Tłumacza zawsze mają
pierwszeństwo, a AI nigdy ich nie zmienia. Fabułę tłumaczy wyłącznie Tłumacz:
sceny, których jeszcze nie przełożył, zostają po angielsku.

### Stan w tym wydaniu

| | |
|---|---|
| Teksty gry po polsku | **$pct_total%** ($translated / $total) |
| — przekład Tłumacza | $pct_human% ($human) |
| — tymczasowy przekład AI | $pct_ai% ($ai) |
| — po angielsku (jeszcze bez przekładu) | $pct_fallback% ($fallback) |
| Fabuła (`StoryData`) w przekładzie Tłumacza | **$pct_story%** ($story_human / $story_total wpisów) |
| Zwrotki Tłumacza w tym wydaniu | $translator_packages |
| Wersja gry (build Steam) | `$steam_build` |

### Pliki

| Plik | Co to jest |
|---|---|
| `$patch_name` | paczka językowa do gry (oficjalny mechanizm *Custom Language*) |
| `$czytanki_name` | Czytanki: fabuła, profile Tożsamości i E.G.O, historie Grzeszników, deploymenty i META, w Markdownie, do czytania poza grą |
| `PL_COVERAGE.json` | szczegółowe liczby pokrycia tego wydania |
| `SHA256SUMS.txt` | sumy kontrolne plików |

### Instalacja

1. Pobierz `$patch_name`.
2. Otwórz folder gry: Steam → prawy przycisk na *Limbus Company* →
   *Zarządzaj* → *Przeglądaj pliki lokalne*.
3. Rozpakuj archiwum do tego folderu tak, żeby powstał
   `LimbusCompany_Data/Lang/Polski/` (archiwum ma już tę ścieżkę w środku).
4. Uruchom grę. Jeśli ekran tytułowy jest po angielsku, kliknij w lewym dolnym
   rogu **Select Custom Language** → **Polski** i uruchom grę ponownie. Wybór
   zostaje zapamiętany.

**Aktualizacja:** usuń stary folder `LimbusCompany_Data/Lang/Polski/` i
rozpakuj nowe wydanie. **Odinstalowanie:** usuń `LimbusCompany_Data/Lang/`
(gra wraca do języka wybranego w ustawieniach). Paczka nie zmienia żadnych
plików gry.

**Zgodność:** wydanie jest zbudowane dla buildu gry `$steam_build`. Po
aktualizacji gry nowe lub zmienione teksty mogą być po angielsku do czasu
kolejnego wydania.

### Co nowego

$changes

---

Projekt fanowski, niepowiązany z Project Moon. Wszystkie prawa do gry należą
do Project Moon. Paczka zawiera wyłącznie teksty i niemodyfikowane czcionki
na licencji SIL OFL 1.1 (licencje w archiwum), bez plików wykonywalnych gry.

Commit źródłowy: `$commit`.

*English: unofficial, ongoing Polish translation of Limbus Company, made by a
dedicated translator from the original Korean (not from English), supported
by AI translation where his work is not done yet.*
