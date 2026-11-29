# -*- coding: utf-8 -*-
# fala4 parts_35: AbEvents seq 3399-3495 (braki: 3459). walpu8: Przeciążenie Klifot (Repression Work, Trauma Shield), Zespół Bezpieczeństwa kawaleria (E.G.O Gears), Alriune (kwiaty/pracownicy), laboratorium pszczół, stroiciel instrumentów. ActionEvents (generyczna): gliniane laleczki/ofiara, żołnierz pod gruzem, karaluchy, automaty vendingowe, cyborgi z ruletką (Rodya).
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_35.txt"
OUT = ROOT / "fala4" / "parts_35.json"

RAW = {
"3399": 'Nakazujemy Grzesznikowi przeprowadzenie "Insight Work."',
"3400": "Test z Przewagą Lenistwa i Gniewu. Sukces daje podarunek E.G.O Krwawienia.",
"3401": "Opuszczamy korytarz.",
"3402": '''<Czy ktokolwiek z was wie, jak zarządzać tą rzeczą?>
"……."
<... Zmykajmy.>

Z pewnością nic dobrego nie wyjdzie z wciskania się do Pracy nad Anomalią, o której zarządzaniu nie mamy zielonego pojęcia.
Prędko zniknęliśmy z korytarza, nim Licznik Klifot spadł do 0.''',
"3403": '''Syrena Przeciążenia Klifot rozbrzmiewa głośno w korytarzu.
Przez okno przeciążonej jednostki izolacyjnej nie dostrzegamy nic — przesłania je jakiś szary, ziarnisty statyczny szum.
Obok jednostki na ścianie jest przyklejona notatka — "Repression Work is effective."
Licznik Klifot spadł już do 10, lecz nie widzimy żadnych Agentów.

"Chyba, ehh, pani Hod albo ktoś ostrzegał nas o czymś takim przy jednej z naszych poprzednich wizyt...?"
"Mm. Powiedziano nam, że wzrost Wskaźnika Rozpadu może wywołać nadejście Prób."
"Co? To nie czas na gadanie, trzeba prędko wejść!"
"T-ta, pewne, że to dobry pomysł, by to <i>my</i> tam weszli?"

Czy naprawdę byłoby w porządku zostawić to tu i iść dalej?''',
"3404": '''Nakazujemy Grzesznikowi z Trauma Shield przeprowadzenie "Insight Work" nad Anomalią.
<size=75%><color=#a16a3b>Wybór odblokowany z podarkiem E.G.O "Trauma Shield"</color></size>''',
"3405": '''Głosy zwracające się o pomoc i odgłosy eksplozji spadły na Grzesznika, lecz dzięki Trauma Shield zdołał bezpiecznie ukończyć przydzieloną Pracę.
Gdy Grzesznik się wyłonił, do jego piersi była przyklejona krótkofalówka, wydająca szum podobny do tego, co słychać wewnątrz jednostki izolacyjnej.''',
"3406": 'Nakazujemy Grzesznikowi przeprowadzenie "Repression Work."',
"3407": "Test z Przewagą Żądzy i Smutku. Sukces daje podarunek E.G.O Tonienia.",
"3408": '''W pokoju pracowniczym napotykamy pracowników w E.G.O Gears, stojących w grupce i rozprawiających.
Każdy z nich trzyma w dłoni biały kubek z kawą.

"Eh? Nie widziałem was. Z którego działu jesteście?"''',
"3409": "Zdarzenie Wyboru na odpoczynek",
"3410": '''Mówimy, że przybyliśmy z Górnej Warstwy, i prezentujemy nasze podarki E.G.O.
<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 5+ podarków E.G.O wyłącznych dla Theme Pack z pakietów "The Noon of Violet" i "Hatred and Despair"</color></size>''',
"3411": '''Gdy ich oczy padają na różnorodność podarków E.G.O, które nosimy, przemija spojrzenie pełne litości.

"A jednak wciąż w jednym kawałku."
"Jak tam w Górnej Warstwie? Podobno obciążenie pracą jest tam dość ciężkie."

Jeden z pracowników rzucających słowa otuchy na chwilę znika, po czym wraca, podając kubek z kawą.

"No dawaj, łeb do góry. Przeżyjemy i ten dzień, co?"''',
"3412": "Mówimy, że jesteśmy z Zespołu Dyscypliny.",
"3413": '''"... Och. No tak."

Na pokój pracowniczy zapada niezręczna, spięta cisza.
Staliśmy tak przez kilka żałosnych minut, aż ich kawa w końcu wystygła.''',
"3414": '''Drzwi windy otwierają się na ciemny, nieoświetlony korytarz.
Wyraźny, intensywny zapach świeżo kwitnących kwiatów, które rozrosły się po ścianach i podłogach korytarza, kłuje w nos.

Na posłaniu z kwiatów gnuśnie leżą pracownicy, z zamkniętymi oczami, jakby ich ogarniała sennność.''',
"3415": "Zdarzenie Wyboru Alriune (#1)",
"3416": "Próbujemy uratować pracowników",
"3417": "Zdobądź podarunek E.G.O Tonienia zależnie od wyniku następnego wyboru",
"3418": '''Dla nich to jeszcze nie za późno.
Może zdołamy ich uratować, przenosząc ich do windy.''',
"3419": "Poddajemy ich.",
"3420": '''Może już jest za późno.
Lepiej znaleźć inną drogę wokół tego korytarza.''',
"3421": '''Do czasu, gdy skończyliśmy przenosić pracowników do windy,
ze środka korytarza dobiegło przeraźliwe krzyknięcie.

Tam dostrzegliśmy zapadłych w panikę pracowników, zwiniętych w kule...
... i bestię bez oczu, wiszącą nad nimi, o ciele kształtem przypominającym ceramiczną laleczkę.

To właśnie wtedy u stóp bestii zakwitł wielki kwiat.''',
"3422": "Zdarzenie Wyboru Alriune (#2)",
"3423": "Ratujemy także zapadłych w panikę pracowników.",
"3424": "Przenieśliśmy zapadłych w panikę pracowników do windy.",
"3425": "Tym razem ich poddajemy.",
"3426": "Wróciliśmy, zostawiając pracowników za sobą.",
"3427": '''U stóp bestii bez oczu zakwitł kolejny wielki kwiat.
Uratowaliśmy wszystkich, których się dało.
Co teraz?''',
"3428": "Zdarzenie Wyboru Alriune (#3)",
"3429": "Ujarzmiamy bestię.",
"3430": '''Chyba lepiej przynajmniej spróbować ją ujarzmić.
W chwili, gdy zbliżyliśmy się do bestii razem z Grzesznikami, u jej stóp znów zakwitł kwiat.

Z sufitu wyrwały się jaskrawe, soczyste liście, po czym różowe kwiaty zlały się na nas jak deszcz.
W chwili, gdy mętne w drodzy płatków przesłoniły nam widok, Grzesznicy jednocześnie chwycili się za głowy, krzycząc w bólu.

Gdy kwiatowa burza ucichła, bestii już nie było.''',
"3431": "Zawracamy.",
"3432": '''Coś w tym niepokojącym aromacie przesycającym korytarz wzmaga niepokój.
Grabując porzucone przy śniętych pracownikach przedmioty, które mogłyby się przydać, uciekliśmy.''',
"3433": '''Pracownik w laboratorium zaczął spokojnym głosem.

"Ach, trafiliście idealnie w porę. Zwierzchnicy rozkazali nam zaobserwować reakcje obiektu na rodzaje Pracy inne niż Insight Work."
"Nie martwcie się, nie będzie zbyt skomplikowane. Wystarczy wstrzymać oddech, wziąć ten kawałek mięsa i wręczyć go pszczołom wewnątrz jednostki izolacyjnej."
"Będę naprawdę wdzięczny za pomoc, jeśli to nie kłopot."

Pozwierając za jego wzrokiem, spojrzeliśmy na monitor nadzoru jednostki izolacyjnej; kamera była wycelowana w ogromną pszczołę z tułowiem, który bardziej przypominał ul.''',
"3434": "Przyjmujemy propozycję.",
"3435": "Test z Przewagą Gniewu i Lenistwa. Sukces daje podarunek E.G.O Poparzenia.",
"3436": "Odmawiamy.",
"3437": '''"Szkoda. Nigdy nie zarządzałem tą Anomalią, ale wygląda na to, że będę musiał wejść tam sam."

Pracownik, wyszedłszy z jednostki izolacyjnej, zwrócił uwagę na ciągłe drapanie się po karku i ramionach.
Zostawiliśmy go z jego swędzącymi kłopotami i opuściliśmy to miejsce.''',
"3438": '''Od środka jednostki izolacyjnej dobiega płacz kogoś.
Zajrzeliśmy do środka i zobaczyliśmy podejrzaną postać w ubiorze, który wyraźnie odróżniał się od strojów pracowników.
Spostrzegłszy nas, nagle podeszła do nas z jaśniejącą miną.

"M-muszę nastroić mój instrument do idealnej czystości, ale nie ma nikogo, kto by mi pomógł."
"Wy... lubicie muzykę? Pomóżcie mi, a dam wam jeden z moich instrumentów."
"N-no, co ty? Umowa?"''',
"3439": "Zgadzamy się pomóc i bierzemy gitarę.",
"3440": "Test z Przewagą Gniewu i Żądzy. Sukces daje podarunek E.G.O Krwawienia.",
"3441": "Zgadzamy się pomóc i bierzemy gitarę basową.",
"3442": "Odmawiamy pomocy.",
"3443": '''"... Nie. Muszę... muszę znowu usłyszeć tę nieskazitelną, cudowną pieśń. Jeśli nie..."
"M-muszę znowu zagrać tę muzykę własnymi rękami. Jak mam to zrobić, skoro nie mogę sam nastroić instrumentów?"

Jego dzikie spojrzenie przesuwa się ku Grzesznikom; w oczach widoczna jasna szaleństwo.
Zatroskani, prędko oddaliliśmy się od jednostki izolacyjnej.''',
"3444": '''Instrument brzmi znacznie lepiej, w końcu poprawnie nastrojony.
Przeglądając wręczony nam instrument, było jasne, że będzie nam znacznie pomocny w przyszłości.
Zapytaliśmy, czy istnieje sposób, by wydobyć z niego więcej instrumentów.

"N-nie. Nie mogę już słyszeć jego pięknej muzyki."
"... Grajcie dalej, dopóki nie będę zadowolony. W-wtedy wręczę wam dodatkowy instrument."''',
"3445": "Przyjmujemy umowę.",
"3446": "Odchodzimy. Jesteśmy zadowoleni.",
"3447": '''"Dzięki temu, zdołam grać sporo dobrej muzyki przez jakiś czas. Dziękuję."

Opuściliśmy komorę izolacyjną, zostawiając za sobą dźwięk muzyki, który cichł wraz z każdym krokiem.''',
"3448": '''Instrument brzmi znacznie lepiej, w końcu poprawnie nastrojony.
Przeglądając wręczony nam instrument, było jasne, że będzie nam znacznie pomocny w przyszłości.
Zapytaliśmy, czy istnieje sposób, by wydobyć z nich więcej instrumentów.

"N-nie. Nie mogę już słyszeć jego pięknej muzyki."
"... Grajcie dalej, dopóki nie będę zadowolony. W-wtedy wręczę wam dodatkowy instrument."''',
"3449": '''Wygląda na to, że Grzesznicy nie wchodzą w grę.

Czy poświęcić tę umierającą osobę?
A może…''',
"3450": '''Grzebią w zwłokach, jakby czegoś szukali.
Nieustanne głosy żądające ofiary dzwonią w uszach.
Wyglądają, jakby w każdej chwili mogli na nas rzucić się z góry.

Nieopodal widać umierającego człowieka, łapiącego powietrze.
Czy poświęcić tę osobę?
A może…''',
"3451": "Ludzka Ofiara",
"3452": "Poświęcić osobę.",
"3453": "Wszyscy sojusznicy tracą Poczytalność. Zdobądź podarunek E.G.O.",
"3454": "Zadowolone gliniane laleczki zaniosły przyszłe zwłoki gdzieś w dal.",
"3455": "Nie poświęcać osoby.",
"3456": "Rozpoczyna Spotkanie bojowe. Zwycięstwo daje mocniejszy podarunek E.G.O.",
"3457": "Rozgniewane waszą bezczynnością, gliniane laleczki rzuciły się na was.",
"3458": "Poświęcić Grzesznika.",
"3460": '''"Zarządco, czy śruby ci się odkręciły?"

Grzesznicy zdają się być rozgniewani twoją decyzją.''',
"3461": "W dali dostrzegasz gliniane laleczki.",
"3462": '''Słychać cichy głos.

"Proszę, pomóżcie…"

Pójdziemy za dźwiękiem? A może…''',
"3463": "Sprawdzamy źródło głosu.",
"3464": "Test Dumy. Po nim zdobądź podarunek E.G.O.",
"3465": '''Żołnierz zmiażdżony pod gruzem jęczy w agonii.

"Zabijcie mnie, proszę… Zbyt to boli."

Nie można zignorować tej osoby.
Kto dostanie rozkaz zesłać tego żołnierza w pokój?''',
"3466": "Ignorujemy głos.",
"3467": '''Może to tylko twoje zmysły grają na złość.
Nie jest rzadkością, że wycie wiatru bierze się za ludzki głos.

Postanowiliśmy przyspieszyć krok.''',
"3468": '''W trakcie przemierzania wąskiego zaułka na drogę wypadła rojowisko karaluchów.
Szurający odgłos i widok wzbudzają niemal odruch wymiotny.

Czy przejść obok nich? A może…''',
"3469": "Spotkanie z Nieznośnym",
"3470": "Ostrożnie omijamy obrzydliwe rojowisko.",
"3471": "Wszyscy sojusznicy tracą Poczytalność",
"3472": '''"Ewwww… Jeden mi wszedł na nogę!"

Wszyscy zdołali przejść przez zaułek, lecz ich obrzydzenie jest wyraźnie widoczne.
Zdają się być zmęczeni tym doświadczeniem.''',
"3473": "Wystarczy. Wraz z Grzesznikami miazżymy karaluchy.",
"3474": "Gregor traci dużą ilość Poczytalności. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje podarunek E.G.O.",
"3475": '''"Ck..."

Gregor odwrócił głowę od tej masakry, zniechęcony.
Wkrótce potem rój rozzłoszczonych żołnierzy-robaków rzucił się na nas.''',
"3476": "Szurające odgłosy podskórnie drą się na nerwy.",
"3477": '''W samym środku fabryki znajdujesz automat z wielkimi przyciskami.

Kolorowe i efektowne…
Czujesz silną pokusę, by je przycisnąć.

Który przyciśniesz?''',
"3478": "Podejrzanie Błyszczący Automat",
"3479": "Przyciskamy czerwony przycisk z ikoną pięści.",
"3480": "Zdobądź podarunek E.G.O",
"3481": '''"Gratulacje! Gratulacje!"

Coś z hukiem sturlało się w dół zsuwu.

Wygląda to na zabawkową pięść.''',
"3482": "Przyciskamy żółty przycisk z ikoną stopy.",
"3483": '''"Gratulacje! Gratulacje!"

Coś z hukiem sturlało się w dół zsuwu.

Wygląda to na zabawkową stopę.''',
"3484": "Przyciskamy zielony przycisk z ikoną serca.",
"3485": '''"Gratulacje! Gratulacje!"

Coś z hukiem sturlało się w dół zsuwu.

Wygląda to na zabawkową śrubę.''',
"3486": "Przyciskamy wszystkie przyciski naraz.",
"3487": "Zdobądź 3 podarki E.G.O. A jednak…",
"3488": '''"Błąd! Błąd!"

Automat nagle zaczął się gwałtownie trząść.

"T-to czemu ta rzecz się tak zachowuje?"

"Haa, więc nie należy być chciw—"

Nim Grzesznik zdążył skończyć, maszyna wybuchła, ciskając w powietrze roje części zabawek.''',
"3489": "Nie przyciskamy niczego.",
"3490": '''Tego rodzaju dziwne impulsy należy odrzucać.
Mieszać się z nieznanym to na pewno zły pomysł.

Bez podjęcia jakiejkolwiek czynności oddalasz się od automatu.''',
"3491": '''Wychodząc z zaułka, dostrzegasz cyborgów zgromadzonych wokół wielkiej ruletki.

"O. Wysoce. Pobudzeni. Zdecydowanie. Zabawni."
"GA. RA. O. ŻYCIE. I. ŚMIER—CI!"

Zbliżają się, wykrzykując dziwnie zrytmizowane słowa.
Wygląda na to, że chcą, byśmy zagrali w ruletkę. Co robimy?''',
"3492": "Podejmujemy wyzwanie.",
"3493": "Rodion odzyskuje Poczytalność. Testy z Przewagą Gniewu, Lenistwa i Smutku. Sukces leczy Poczytalność wszystkich sojuszników i daje podarunek E.G.O.",
"3494": '''"Wiesz, to ja się tu błyszczę!"

Rodya dźwięcznie ogłosiła, wysuwając się naprzód.
Na jej twarzy widać mieszaninę oczekiwania i podniecenia.''',
"3495": "Jaka gra! Miazżymy ich w walce.",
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
    if "■" in v and "■" not in en_by_seq[k]: sys.exit(f"censor box in {k}")
    if re.search(r"[а-яА-Я]", v): sys.exit(f"cyrillic in {k}")
    if "  " in v: sys.exit(f"double space in {k}")

OUT.write_text(json.dumps(parts, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(f"parts_35.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
