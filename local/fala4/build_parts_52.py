# -*- coding: utf-8 -*-
# fala4 parts_52: Announcer 5044-5139 (tl_input_52; Chesed_44 5044-5075, Dante_1 5076-5110,
# Dawn_19 5111-5139). Kanon: Tłumienie Qliphoth; Zespół Dyscypliny (walpu8) → Zespół Opieki
# (Welfare); Pani Angela (Lady Angela); seonbae/ssanghwa-cha/Wojna Dymów; Dante = bezokolicznie
# niepłciowy mówca (unikać rodzajowych form 1. os.); wielosobowe linie = EN „- ” per linia.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FALA = ROOT / "fala4"
OUT = FALA / "parts_52.json"
LO, HI = 5044, 5139

RAW = {
"5044": "„Przynajmniej nie zsyłacie pracowników na skraj śmierci jak niejaka Pani w czerwieni, Kierowniku.",
"5045": "„Podobno Zespół Dyscypliny nie pozniszczył <i>wszystkiego</i>. Część sprzętu została nietknięta.",
"5046": '''„To powinno wydłużyć życie naszych pracowników, choćby odrobinę.
Nikt nie rzuci złośliwego słowa, nawet jeśli poprzestaniecie na tym, co jest teraz, Kierowniku.''',
"5047": '''„No cóż, wygląda na to, że nie było tak źle. Widać, że nie jesteście tak niezdolni, jak mówią.
Och, nie mam trudności ze zrozumieniem waszej determinacji, by dążyć do samego końca. Zastanawiam jedynie, jaki to wszystko ma sens — o ile w ogóle go ma.''',
"5048": "„Bywacie czasem bez serca, Kierowniku. Naprawdę trzeba to wykrzyknąć na głos, zanim zauważycie, że jeden z waszych pracowników zredukowany został do takiego stanu?”",
"5049": '''„Jeden z pracowników zginął.
... Przydałby mi się kubek kawy.''',
"5050": "„Ten płomień w ich sercach nie potrwa długo. Ale też nie ma powodu, by zniechęcać Pana i Panią Gorliwość do wypalania się na złość.",
"5051": "„Życie od czasu do czasu potrzebuje odrobinę gorzawego posmaku.",
"5052": '''„Ile razy jeszcze mamy się walić, ilu ciemnościom mamy się oswajać, by w końcu ujrzeć światło? ... Hah. Zazdroszczę wam, Kierowniku. Musza to być przyjemność — tak wygodnie zapominać nawet te wstydliwe chwile.''',
"5053": "„Znów wypadliście znakomicie. Pani Angela musiała obsypać was pochwałami za tę robotę, co? „Wasz trud przyczyni się do tego, że to miejsce stanie się czymś lepszym...” Wiesz — te wspaniałe, a przecież pozbawione wszelkiej przyjemności banały.",
"5054": "„Cicho tu, prawda? Nieważne, ile razy tego świadczę, wciąż trudno uwierzyć, że tak ciche miejsce zaraz pochłonie piekło zamieszania.",
"5055": '''„To kłopotliwe. Jestem pewien, że potrafię dogadać się z każdym, lecz wy, Kierowniku, jesteście wyjątkiem.
Życie z wami beztrosko i wesoło to zbyt duże obciążenie, nawet dla mnie.''',
"5056": "„Dzisiejsza robota wkrótce się skończy. Nie ma w tym wielkiej wagi. Wszystko ma swój koniec, lecz to nie ten, na który czekam, Kierowniku.",
"5057": "„Jest tu tyle rzeczy do pilnowania. Zabrakłoby ducha u każdego, kto wiecznie czuwałby nad każdym takim drobnym potknięciem.",
"5058": "„W porządku. Nie od was wymaga się troski o każdą drobnostkę.",
"5059": "„Nie bądźcie dla nich zbyt surowi. Ci pracownicy i tak wkrótce znikną — po co inwestować tyle wysiłku, karząc i pogardzając ich za drobne wpadki?",
"5060": "„Poziom Tłumienia Qliphoth jest obecnie najwyższy z możliwych — radziłbym pośpieszyć się ze stłumieniem, Kierowniku.",
"5061": "„Odłamkowaście część tej jednostki. Wiedzieliście, że wczoraj zabiła ona 8 pracowników Zespołu Opieki? Pozostawiła ich ciała poszatkowane — makabryczny widok.",
"5062": "„Teraz, Kierowniku, pracownicy spotkają spokojniejszą śmierć.",
"5063": '''„... Osłabiłem Tłumienie Qliphoth. Nic nie mogłem na to poradzić, Kierowniku. Tak rozkazała Pani Angela.
A ja... wolałbym nie wywoływać jej gniewu, o ile się da.''',
"5064": "„Podniosłem Tłumienie Qliphoth o odrobinę. Mówiłem przecież. Zespół Opieki to całkiem zajęty dział.",
"5065": '''„Czyż nie wygodnie, że każdy ma tak jasno przypisaną rolę?
Oszczędza to głębszego myślenia — wystarczy skupić się na tym, co akurat do zrobienia.''',
"5066": '''„Poziom Tłumienia osłabł. Moce uśpionych źródeł wkrótce je przebudzą.
Wygląda na to, trzeba się przygotować na to, kiedy los zdecyduje, co was spotka, Kierowniku.''',
"5067": '''„Dziękuję, że zaczekaliście. Mam nadzieję, że nie uraza was mój sposób mówienia?
Cześć. Jestem Chesed. Kieruję Zespołem Opieki. Pani Angela rozkazała, byśmy na razie współpracowali.''',
"5068": "„Zdążyliście stłumić, zanim zrobiło się strasznie brzydko. Ładnie zrobione, Kierowniku.",
"5069": "„Hm... Kierowniku, chyba ten pracownik nie trafił do odpowiedniego dla jego zdatności działu.",
"5070": "„Czy ten plan stłumienia nie jest odrobinę zbyt rozmachisty? Można przecież iść spokojniej.",
"5071": '''„Taka rzeź stłumienia może wydawać się „efektywna”, jeśli przemilczy się straty. O ile nie należycie do tych, którzy uważają kilku martwych pracowników za uczciwą cenę, nie traćcie się w stłumieniu Anomalii. Masakrowanie Anomalii nie jest naszym celem, Kierowniku — to i tak wiecie.''',
"5072": "„Kawa ostatecznie wystygła. Najlepiej wylać ją bez zbędnych wahań.",
"5073": "„To miejsce jest jak kawa, która wystygła dawno temu. Niezależnie od moich uczuć albo waszego trudu, Kierowniku, wszyscy i tak gramy wedle reguł Pani Angeli. Chcę przez to powiedzieć, że nie ma potrzeby inwestować uczuć i pracy w takie uciążliwe drobnostki jak ranni pracownicy.",
"5074": "„Ludzie z Zespołu Opieki nie wyglądają najlepiej. Bądźcie czujni i przyglądajcie im się.",
"5075": "„Miałem nadzieję, że skończy się to bez bólu... Ale chyba i to było zbyt wielkim pragnieniem.",
"5076": "„Ishmaelu... Nie słuchaj nikogo innego. Słuchaj tego, co mówi ci serce.",
"5077": "„NADCHODZĄ! BROŃCIE SIĘ!",
"5078": "„Wygląda na to, że ten Grzech całkiem skutecznie wglebił się we wrogów. Tak trzymać.",
"5079": "„Przed chwilą — świetnie. Widać było, że ten atak wszedł naprawdę mocno.",
"5080": "„Wygląda, że sprzyja nam los? Póki tak jest, nie zatrzymujmy się.",
"5081": "„Ojej, zaraz czeka was niemiłosierna czterdziestka...",
"5082": "„Grzesznik zmarł. Oczywiście mogę ich później przywrócić...",
"5083": "„Widzę, że czujecie się lepiej niż zwykle. Póki ten rozpęd trwa, walczmy dalej.",
"5084": "„Wygląda na drobną perturbację. Wszystko u was w porządku? No cóż, i tak nie mam jak pomóc...",
"5085": "„Mój zegar nie jest magicznym panaceum na wasze kłopoty... Nie ruszajcie na oślep, dobrze?",
"5086": "„Starajcie się nie nadwyrężać zdrowia. Nie, to... to ja... po prostu się o was martwię.",
"5087": "„To wygląda na krytyczny moment, nie? Liczę na to, że podejmiecie właściwą decyzję.",
"5088": "„Och... Ten Grzech chyba niezbyt wszedł. Następnym razem wycelujmy lepiej.",
"5089": "„Szkoda. Nasz atak chyba nie wszedł do końca.",
"5090": "„Jak nic, przy tym tempie wrogowie wygrają. Wtedy przyjdzie mi znów nakręcić zegar.",
"5091": "„Wrogowie się zachwiali. Można atakować bez obaw.",
"5092": "„Świetnie, jedną z części wroga rozbiliśmy. Teraz celujmy w resztę tak samo.",
"5093": "„Część wroga zniszczona. Jeszcze tylko odrobinę więcej wysiłku.",
"5094": "„Chyba szykują jakiś korzystny dla siebie numer? Trzeba by się strożyć.",
"5095": "„Wrogom chyba coś dolega. Wykorzystajmy to.",
"5096": "„Czy to tylko ja, czy... coś złowrogiego się zbliża?",
"5097": "„Mam wrażenie, że wrogowie zaraz zrobią coś naprawdę złego. Przygotujcie się, dobrze?",
"5098": "„Wiem, to samo znudzone oblicze jak zawsze... ale oto jestem.",
"5099": "„Dobrze. Grzesznik zdołał powalić wroga. Póki ten rozpęd trwa, ruszajmy.",
"5100": "„Jeden z Grzeszników pokonał kilku wrogów naraz. Zalegam wam kilka słów uznania.",
"5101": "„Ten cios był naprawdę świetny. Może tak dalej, dobrze?",
"5102": "„Zróbcie to jeszcze raz. Macie w sobie drugi miażdżący cios, prawda?",
"5103": "„Ktoś dostał poważnie, nie?",
"5104": "„Tożsamość poniosła poważne uszczerbki.",
"5105": "„Nie będę ukrywać — sytuacja nie wygląda dobrze. Lecz nigdyśmy się nie poddawali. Skupmy się i walczmy dalej.",
"5106": "„Nawet... nawet jeśli was zabiją, nie przestanę nakręcać zegara. Proszę, wytrzymajcie.",
"5107": "„To... naprawdę ma to w ogóle koniec?",
"5108": "„Oni znowu... się zjawiają? Cóż to w ogóle...",
"5109": "„Ee... Nie jesteście mocno poszkodowani? Czy ja powoli zaczynam się przygotowywać?",
"5110": "„Nie ruszacie przecież na oślep w niebezpieczeństwo tylko dlatego, że mogę was naprawić, prawda? Nie bądźcie zbyt lekkomyślni.",
"5111": '''„- Podoba mi się wasze wielowymiarowe myślenie. To był właściwy sposób ataku.
„- Spróbujcie zapamiętać, coście właśnie zrobili, dobrze?''',
"5112": '''„- To był całkiem niezły plan ataku.
„- Da się to poznać jednym spojrzeniem, seonbae...?
„- No, to tylko podstawowa obserwacja.''',
"5113": '''„- Czy macie pewność, że im dobrze...? Wygląda na niebezpieczeństwo.
„- Mm... Przyjrzyjcie się bliżej, Philipie. Wrogowie też nie wyglądają na dużo lepiej, prawda?''',
"5114": '''„- Za moich czasów znosiliśmy takie uderzenia na samym krzyku... Młodzież dzisiejsza ma takie kruche ciała.
„- Znów te dawne opowieści, co.''',
"5115": '''„- Czy to naprawdę jedyny wybór... siedzieć i patrzeć, jak giną koledzy...?
„- Philipie... nie zawsze dane nam wybierać.''',
"5116": '''„- Wygląda, że będzie chwila oddechu. W tym sensie, Philipie, zaparz mi kubek ssanghwa-cha, skoro można?
„- Z-zaraz będzie, mistrzu!
„- Ech...''',
"5117": '''„- W takich stanach... nadal zamierzacie walczyć? To lekkomyślność.
„- Czy to lekkomyślność, czy nie, decydować mają ci na polu, Philipie. Nie nam to orzec.''',
"5118": '''„- Fu, ten zapach ssanghwa-cha... Naprawdę zawieźliście to aż tutaj?
„- Zaraz... to, otwieram okno, seonbae.
„- To jedna z ostatnich radości tego starca, Yuna. Zróbcie mu łaskę i zrozumcie.''',
"5119": '''„- Gdy skończy się to zlecenie, spróbuję zaproponować seonbae wspólną wizytę w herbaciarni...
„- Mm... Zastanowię się, gdy ogarniemy czynsz.
„- S-seonbae! Od kiedy tu pani!?''',
"5120": '''„- To napięcie... Przypomina mi czasy Wojny Dymów.
„- Nie nazwiesz siebie prawdziwym Fixerem, póki nie pokonasz tak stresujących sytuacji.''',
"5121": '''„- Ten... atak... wyglądał jak zupełnie bezsensowny—
„- To znaczy, nie tak, żeby całkiem nie trafił, prawda?''',
"5122": '''„- Hehe, ta była całkiem nieskuteczna.
„- Też to zauważył pan, dziadku?
„- Starzejące się ciało gromadzi tyle doświadczenia, ile lat przetrwało.''',
"5123": '''„- Walczyć do końca, choćby prąd był przeciwko wam.
„- Seonbae ma rację. Trzeba... walczyć do końca...''',
"5124": '''„- Uderzenie bez wahania to odpowiedź w takich sytuacjach. Prawda, mistrzu?
„- Zupełnie słusznie. To doskonała okazja.''',
"5125": '''„- Odłamkowali część wroga!
„- He, niezła taktyka.''',
"5126": '''„- Niszczenie najpierw jednej części zawsze wydaje się skuteczną strategią.
„- Rzecz oczywista. Ogranicza to ich opcje, przez co ataki stają się przewidywalne.''',
"5127": '''„- Szczerze, nie chce mi się wierzyć... ale wrogowie chyba się wzmocnili.
„- Mm. Wciąż wierzę, że zwycięstwo pozostaje w zasięgu.''',
"5128": '''„- Coś nie tak z wrogami. Może szykują coś?
„- Nie, to jest...
„- ... Szansa. Szansa, która nie przychodzi łatwo.''',
"5129": '''„- Seonbae, ta potęg...!
„- Tak. Coś się tam warzy... strożcie się.''',
"5130": '''„- Patrząc na ruchy wroga, ich następne posunięcie jawi się samo.
„- Prawda. Przewidywanie tego, co potem, rozstrzyga o porażce i zwycięstwie.''',
"5131": '''„- W tym zleceniu mamy przyglądać się walce innych Fixer—
„- Hm, nie trzeba czytać słowo w słowo. Już to przejrzałem.
„- Ja też znam wszystko, co trzeba. Bez briefingu obędziemy się.
„- Dobra...''',
"5132": '''„- Gdy raz postanowi się zabijać, trzeba porzucić wszelką litość. Tak jak oni.
„- Zapamiętam to, mistrzu.''',
"5133": '''„- Hehe... Jakbym oglądał własną młodość w boju.
„- Słyszałem, że i naon czasach był pan niebywały, mistrzu.
„- Przestań przypodobować się dziadkowi, Philipie. Albo zacznie tego oczekiwać w każdym drugim zdaniu.''',
"5134": '''„- Nie byle jaki cios. Miasto przyjęłoby więcej takich Fixerów.
„- Ja też... spróbuję się bardziej starać.''',
"5135": '''„- Czy ja kiedyś też będę umiał coś takiego?
„- Oczywiście, Philipie. Widzę w tobie wielki potencjał.
„- No pewnie. Dlatego to jemu ciągle zleca się zaparzanie ssanghwa-cha?''',
"5136": '''„- To źle. Wrogowie trafili ich dokładnie w boleść.
„- Gdy ich natarcie się wyczerpie, i dla was nadejdzie chwila, nieprawdaż?''',
"5137": '''„- Czy z nimi na pewno wszystko w porządku, mistrzu? Może teraz pora się wycofać...
„- Wycofanie nie zawsze jest możliwe, Philipie. Teraz to właśnie taki czas.''',
"5138": '''„- Ah...
„- Hehe, Philipie. Spójrzcie tam; wygląda na to, że popełniają ten sam błąd, co ty zazwyczaj.''',
"5139": '''„- C-co robimy? Robi się tam naprawdę groźnie.
„- Trzymać się ich blisko.
„- Zlecenie trwa, dziadku.''',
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
print(f"parts_52.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break+LEN parity EN↔PL ✓")
