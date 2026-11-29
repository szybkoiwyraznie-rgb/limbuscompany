# -*- coding: utf-8 -*-
# fala4 parts_46: AbEvents seq 4464-4559 (braki: brak). Refraction3 spojrzenia; Refraction4 bankiet/król/maski (Grand Welcome→Uroczysta Gościna); Refraction5 czaszka+róża (Krwawa Uczta); Refraction6 żółty pomocnik, soki, Motyl Splątanego Żywotu pasywy (reuse PL parts_25 2511-2519); Ycgd automat, Synteza, Zardzewiały Jelec+Klingi.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "fala4" / "tl_input_46.txt"
OUT = ROOT / "fala4" / "parts_46.json"

RAW = {
"4464": "Doznanie spojrzenia, które przygląda się wszystkiemu.",
"4465": "Doznanie spojrzenia, które pożera wszystko.",
"4466": "Doznanie spojrzenia, które zalewa wszystko mrokiem.",
"4467": "Doznanie spojrzenia pełnego pogardy dla wszystkiego.",
"4468": "Doznanie spojrzenia pełnego zazdrości dla wszystkiego.",
"4469": '''Pusta sala bankietowa, owinięta w otoczkę szkarłatnego światła.

Samotny król, skowany do tronu, podnosi ramię w niespiesznym geście.

Stopy toną w zimnej mgle mglistej melodii.

Ten samotny król uprzejmym gestem wskazuje na podest nieopodal was, jakby zapraszał.

Na nim leżą maski, każda odmalowująca inny wachlarz emocji.

Jest maska radości. Maska smutku. Maska gniewu.

Jaką twarz przyoblec na tę audiencję u króla?''',
"4470": "Zakładamy maskę radości.",
"4471": "Wybierz, by zyskać zwiększoną Maks. Szybkość, odzyskiwanie Poczytalności dla wszystkich sojuszników oraz Uroczystą Gościnę na to Spotkanie.",
"4472": '''Przykładasz maskę radości do twarzy.

Pewność siebie, że zdołasz dokonać wszystkiego, owija cię od stóp do głów.

Grzesznicy wkraczają dumnie do sali bankietowej krokiem przesyconym pewnością siebie.

Do tronu, który nigdy nie mógł być schronieniem.

Niech ta walka przyniesie ulotną chwilę radości samotnemu królowi, który panować będzie wiecznie, panować bez towarzystwa.

Tak Grzesznicy, w wyrazach nieskończonej radości, otwierają wstęp do tego wspaniałego bankietu.''',
"4473": "Zakładamy maskę smutku.",
"4474": "Wybierz, by zyskać Moc Starcia, odzyskiwanie Poczytalności dla wszystkich sojuszników oraz Uroczystą Gościnę na to Spotkanie.",
"4475": '''Przykładasz maskę smutku do twarzy.

Presja, opasująca wszystko dokoła, stopniowo cichnie.

Grzesznicy cicho wkraczają do sali bankietowej spokojnym krokiem.

Do tronu, który nigdy nie mógł być schronieniem.

Niech ta walka przyniesie ulotną chwilę pociechy samotnemu królowi, który panować będzie wiecznie, panować bez towarzystwa.

Tak Grzesznicy, w wyrazach uroczystego smutku, otwierają wstęp do tego wspaniałego bankietu.''',
"4476": "Zakładamy maskę gniewu.",
"4477": "Wybierz, by zadać większe obrażenia, zyskać odzyskiwanie Poczytalności dla wszystkich sojuszników oraz Uroczystą Gościnę na to Spotkanie.",
"4478": '''Przykładasz maskę gniewu do twarzy.

Ciało lżejsze niż zwykle, a pięści zaciskają się z większą niż zwykle mocą.

Grzesznicy sprintem rwą się ku tronowi.

Do tronu, który nigdy nie mógł być schronieniem.

Niech ta walka rozpali płomienie radości boju dla samotnego króla, który panować będzie wiecznie, panować bez towarzystwa.

Tak Grzesznicy, w wyrazach bitwy, otwierają wstęp do tego wspaniałego bankietu.''',
"4479": '''Gdy nastroje bankietu dojrzewają.

Król Skuty Więzami daje znak, by walka na chwilę uległa pauzie.

Ta ilość luzu wystarczy, by zdjąć maski rozbite albo uszkodzone i wrócić w nowych.

Jaką nową twarz przyobleczemy na audiencję u króla?''',
"4480": '''Nosisz maskę radości na twarzy.

Twoje myśli stają się orzeźwiającym klarowne.''',
"4481": "Wybierz, by zdobyć Zasoby E.G.O.",
"4482": '''Nosisz maskę smutku na twarzy.

Serca Grzeszników wchłaniają jej siłę i determinację jak gąbki.''',
"4483": "Wybierz, by zyskać Wzrost Obrażeń na to Spotkanie.",
"4484": '''Nosisz maskę gniewu na twarzy.

Pasja przymusza dłonie Grzeszników, by gwałtownie zacisnęły swe bronie.''',
"4485": '''Wielka czaszka podnosi powoli głowę, a wraz z głośnym zgrzytem przeraźliwy rechot wypełnia przestrzeń.

Pod spodem uspokojonego powietrza drga energia gotowa eksplodować; czaszka szykuje potężny atak.

Lecz musi to być skutek jej nadwyrężenia;

korpus pęka i chwie się, dając nam okazję.

Lepiej zaatakować okazję w jej korpusie, niż czekać, aż zaatakuje nas.

Co robimy?''',
"4486": "Celujemy w korpus.",
"4487": "Wybierz, by osłabić odporności Anomalii, ale podnieść jej obrażenia krytyczne",
"4488": '''Grzesznicy z przedniej linii błyskawicznie wbiegli w szczelinę i celnym ciosem ostrzelali korpus istoty.

Pęknięcie na jej korpusie pogłębia się, otwierając w szczelinę.

W tamtej chwili poczułem, jak para oczu spogląda na mnie z odmętu ciemności za kośćmi.''',
"4489": "Czekamy i obserwujemy.",
"4490": "Wybierz, by nałożyć Ochronę na sojuszników",
"4491": '''Tuż przed wydaniem rozkazu ataku, przez nieustający strumień wydechu, ujrzałem oczy figury w cieniach.

Być może prawdziwym zagrożeniem nie jest ochronna czaszka, lecz ów cień-postać.

Pewna ulotna intuicja powstrzymuje moją dłoń. Nie powinniśmy działać pochopnie; zachowajmy obronę i przyglądnijmy się, jak to się rozegra.''',
"4492": '''Róża pije krew chłonnie, przechwalając się swoją czerwienią.

Lecz czy nawet tej zalewowej ilości krwi było jej mało?

Jej lśniące oczy żarliwie patrzą na Grzesznika spomiędzy płatków.''',
"4493": "Wybierz, by podnieść Moc Ataku Anomalii, obniżając jej Poziom Obrony",
"4494": '''Postanowiliśmy nie dawać mu krwi.

Niezaspokojone pragnienie rodzi frustrację, jak się zdaje.

Róża stroszy ostre kolce i szarżuje na Grzeszników.''',
"4495": "Każdy Grzesznik oddaje mu nieco krwi.",
"4496": "Wybierz, by skonsumować PŻ sojuszników, obniżając Moc Ataku Anomalii i podnosząc jej Poziom Obrony",
"4497": '''Kiedy rozdaliśmy krwi Grzeszników, róża wydaje się zadowolona.

Róża chowa swój lśniący wzrok i kurzy płatki.''',
"4498": "Każdy Grzesznik oddaje mu umiarkowaną ilość krwi.",
"4499": "Kazujemy Grzesznikom posprzątać krew",
"4500": "Wybierz, by częściowo usunąć Krwawą Ucztę, podnieść Moc Ataku Anomalii i obniżyć jej Poziom Obrony",
"4501": '''Grzesznicy sprawnie rozbiegli się, sprzątając ile w ich mocy krwi z otoczenia.

Przede wszystkim dlatego, że krwi do picia jest jeszcze mniej...

... jej płatki zaczynają dziwacznie drżeć, a kolce groźnie straszą.''',
"4502": '''Coś bijące żółtym blaskiem czeka na nas.

„Cześć. Dawno nie widzieliśmy się.”

„Ponadto tam czeka dziecko, pozostawione same sobie, niezdolne dotknąć końca opowieści.”

„Czekam tutaj, by podać pomocną dłoń każdemu, kto pokaże dziecku, czym jest koniec.”

„Powiedz mi, jakiej pomocy pragniesz?”<size=0%>''',
"4503": "Pijemy zamarznięty sok.",
"4504": "Grzesznicy rozmrozili zamarznięty sok i wypili go. Wydaje się, że poczuli się wyraźnie lepiej.<size=0%>",
"4505": "Bierzemy lśniącą łuskę skrzydła.",
"4506": "Schowaliśmy lśniącą łuskę skrzydła i ruszyliśmy naprzód.<size=0%>",
"4507": '''Coś bijące żółtym blaskiem nagle zagradza nam drogę.

„Czy zechciałbyś na chwilę przystanąć?”

„Szczerze mówiąc... tam bawi się ze swoimi przyjaciółmi dziecko, wyjątkowo marudne.”

„Utrzymanie dziecka w zabawie tak długo, jak ona chce, to trudna sztuka, więc czekałem tutaj, by podać pomocną dłoń.”

„Powiedz mi, jakiej pomocy pragniesz?”<size=0%>''',
"4508": "Pijemy falujący sok.",
"4509": "Wybierz, by nałożyć efekt wzmacniający przeżywalność na wszystkie jednostki sojusznicze i wrogie przez całą tę Sekcję",
"4510": "Po wypiciu falującego soku Grzesznicy wydają się czuć wyraźnie lepiej.<size=0%>",
"4511": "Zabieramy ze sobą motyla w barwie zachodu słońca.",
"4512": "Wybierz, by nałożyć efekt wzmacniający obrażenia na wszystkie jednostki sojusznicze i wrogie przez całą tę Sekcję",
"4513": "Postanowiliśmy ruszać dalej razem z motylami.<size=0%>",
"4514": "Odmawiamy pomocy.",
"4515": "Postanowiliśmy stawić czoła walce bez żadnej pomocy.<size=0%>",
"4516": '''Udało nam się zdjąć pasma czerwonej nici owinięte wokół Anomalii.

Co robimy dalej?<size=0%>''',
"4517": "Iluzoryczny Motyl Splątanego Żywotu::Wydarzenie Wyboru — Przeszłość",
"4518": "Odcinamy sadzę.",
"4519": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Past":\n"Gdy zostaje trafiona przez Grzesznika, Butterfly of Entangled Lives nakłada na tego Grzesznika Poparzenie i Licznik Poparzenia"''',
"4520": "Iluzja rozprasza się, znikając w przeszłości.<size=0%>",
"4521": "Odcinamy żar.",
"4522": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Past":\n"Umiejętność 'Kalpāgni', ekskluzywna dla stanu 'In the Past' Butterfly of Entangled Lives, zyskuje Moc Końcową, a jej ostatnia Moneta zadaje obrażenia Poczytalności przy trafieniu"''',
"4523": "Odcinamy pozostałości.",
"4524": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Past":\n"Butterfly of Entangled Lives nakłada Spadek Wydajności Leczenia PŻ i Kruchość Gniewu na Grzeszników posiadających dostateczną ilość Poparzenia"''',
"4525": "Iluzoryczny Motyl Splątanego Żywotu::Wydarzenie Wyboru — Teraźniejszość",
"4526": "Odcinamy nić.",
"4527": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Present":\n"Gdy Butterfly of Entangled Lives trafia krytycznie, nie traci Licznika Oddechu; na początku tury zyskuje dużą ilość Mocy i Licznika Oddechu"''',
"4528": "Iluzja rozprasza się, blednąc w teraźniejszości.<size=0%>",
"4529": "Odcinamy chwilę.",
"4530": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Present":\n"Umiejętność 'Smite the Wicked', ekskluzywna dla stanu 'In the Present' Butterfly of Entangled Lives, zyskuje Moc Końcową, a jej ostatnia Moneta podnosi próg Oszołomienia przy trafieniu"''',
"4531": "Odcinamy skrzydło.",
"4532": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Present":\n"Butterfly of Entangled Lives zadaje większe obrażenia przy trafieniu krytycznym w zależności od swojej Mocy i Licznika Oddechu"''',
"4533": "Iluzoryczny Motyl Splątanego Żywotu::Wydarzenie Wyboru — Przyszłość",
"4534": "Odcinamy zapowiedź.",
"4535": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywnego "Future":\n"Początek tury: Grzesznicy zyskują Licznik Krwawienia"''',
"4536": "Iluzja rozprasza się, rozpadając w przyszłości.<size=0%>",
"4537": "Odcinamy możliwość.",
"4538": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje drugi efekt Pasywnego "Future":\n"Umiejętność 'Bloodflower', ekskluzywna dla stanu 'In the Future' Butterfly of Entangled Lives, zyskuje Moc Końcową; przy trafieniu jej ostatnia Moneta przywraca jej PŻ"''',
"4539": "Odcinamy drogę ucieczki.",
"4540": '''W Spotkaniu przeciwko Butterfly of Entangled Lives::Imago w Sekcji 5 wyłączony zostaje trzeci efekt Pasywnego "Future":\n"Butterfly of Entangled Lives przywraca PŻ za każdym razem, gdy Krwawienie zostaje aktywowane na niej lub Grzesznikach"''',
"4541": '''Stacja końcowa.

Podróżnik przesiąknięty blaskiem zachodu słońca podchodzi do nas.

„Zdaje się, że wiele słów nie jest potrzebnych!”

„Poczytajcie sobie i odpocznijcie. Jeśli się spieszycie, możecie wyruszyć wcześniej.”<size=0%>''',
"4542": "Pijemy sok i odpoczywamy porządnie.",
"4543": "Wybierz, by nałożyć efekt wzmacniający przeżywalność na wszystkie jednostki sojusznicze przez całą tę Sekcję",
"4544": "Grzesznicy ukoiwszy pragnienie sokiem i porządnie odpoczywszy, wydają się czuć wyraźnie lepiej.<size=0%>",
"4545": "Odpoczywamy chwilę i wyruszamy z motylami.",
"4546": "Wybierz, by nałożyć efekt wzmacniający obrażenia na wszystkie jednostki sojusznicze przez całą tę Sekcję",
"4547": "Podążyliśmy za motylami, opuszczając miejsce, nim nasze instynkty bojowe jeszcze wygasły.<size=0%>",
"4548": "Pośpiesznie ruszamy dalej.",
"4549": "Postanowiliśmy stawić czoło walce bez żadnego odpoczynku.<size=0%>",
"4550": '''Na wejściu do Dungeonu Głębin zastajemy automat.

Na automacie widnieją rzędy przycisków.

Co robimy?''',
"4551": "Punkt Startowy Odnowienia Dungeonu „Oddam Ciało, by Złamać Ich Kości”",
"4552": "Zdobądź podarunek E.G.O Poise",
"4553": "Podnosimy podarunek E.G.O, który z głuchym stuknięciem wypadł z automatu.",
"4554": "Zdobądź podarunek E.G.O Cięcia",
"4555": '''Zastajemy znajome miejsce odpoczynku.

Wejście jest zamknięte, a na szklanych drzwiach przylepiona jest nota.

„Przepraszamy. Z powodów osobistych właściciela nie jesteśmy dziś otwarci.”

„W zamian urządzenie Syntezy pozostaje dostępne; klienci pragnący skorzystać z Syntezy uprzejmie proszeni są o użycie urządzenia obok wejścia!”

Co robimy?''',
"4556": "Odnowienie Dungeonu „Oddam Ciało, by Złamać Ich Kości” — Zwykła Synteza",
"4557": "Spróbujemy włożyć Zardzewiały Jelec i Połamaną Klingę.",
"4558": "Po długiej serii chrzęstów, po chwili z urządzenia wypada podarunek E.G.O.",
"4559": "Spróbujemy włożyć Zardzewiały Jelec i Złamaną Klingę.",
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
    return sorted(re.findall(r"<color=#[0-9a-fA-F]{6}>|</color>|<size=\d+%>|\{\w+\}|\[\d+\]|%|「|」", s))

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
print(f"parts_46.json OK: {len(parts)} wpisów (expected {len(expected)}); token+break parity EN↔PL ✓")
