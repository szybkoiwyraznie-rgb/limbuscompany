# Zwrotka AI K17 — formy Tłumacza w tekstach AI według K17_spojnosc_z_tlumaczem.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K17_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 9

1. [AI · desc] - 대상에게 속박이 있으면, 출혈 위력 및 횟수 부여량 +1\n- 스킬 사용시 메인 타겟이 염색실이나 타르 염료를 보유했으면, 해당 스킬의 최종 위력 +1, 가하는 피해량 +20%
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=SpreadingDye].desc
   EN: - If target has Bind, inflict 1 more Bleed Potency and Bleed Count\n- On Skill Use, if the main target has Dyed Thread or Tar Dye, the said Skill gains Final Power +1 and deals +20% damage
   PL: - Jeżeli cel posiada Spętanie, nakłada o 1 więcej Siły Krwawienia i Licznika Krwawienia\n- Przy użyciu Umiejętności, jeżeli główny cel posiada Barwioną Nić lub Barwnik Smołowy, ta Umiejętność zyskuje Moc Końcową +1 i zadaje obrażenia +20%

2. [AI · name] 염색실
   źródło: BattleKeywords-a1c10p2.json :: dataList[id=ThreadDye].name
   EN: Dyed Thread
   PL: Barwiona Nić

3. [AI · flavor] 그 무엇도 보장해 주지 않는 절망적 자유 속에서도, 시지프 백화점 안에서만큼은 설계와 시선에 따라 재단되고, 유지되는 축복을 누릴 수 있다.
   źródło: BattleKeywords-a1c10p3.json :: dataList[id=JeanneBlueprint].flavor
   EN: Amid the freedom of despair that promises nothing, Grand Magasin Sisyphe alone offers a blessing: to be cut to measure by design and gaze, and in doing so, be given certainty and continuity.
   PL: Nawet w rozpaczliwej wolności, która niczego nie gwarantuje, wewnątrz Domu Towarowego Sisyphe można cieszyć się błogosławieństwem bycia skrojonym wedle projektu i spojrzenia — i utrwalonym.

4. [AI · desc] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy na Piętnie Morza Otchłani na koniec tury otrzymują obrażenia stałe równe 5% HP i zyskują 3 Uszkodzenia nerwów\n- Sea Terrory na Piętnie Morza Otchłani znacznie zwiększają nakładane na Grzeszników Uszkodzenia nerwów\n- Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników\n· 1. stopień: terytorium Sea Terrorów\n· 2. stopień: 2 Grzeszników z przodu\n· 3. stopień: 5 Grzeszników z przodu\n· 4. stopień: wszyscy Grzesznicy

5. [AI · desc] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników.\n- 1. stopień: terytorium Sea Terrorów\n- 2. stopień: 2 Grzeszników z przodu\n- 3. stopień: 5 Grzeszników z przodu\n- 4. stopień: wszyscy Grzesznicy

6. [AI · name] 시테러 동화
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   EN: Sea Terror Assimilation
   PL: Asymilacja Sea Terror

7. [AI · name] 붕괴 앰플
   źródło: BattleKeywords.json :: dataList[id=CollapseAmpoule].name
   EN: Decay Ampule
   PL: Ampułka rozpadu

8. [AI · flavor] 쪼용! 쪼용!
   źródło: BattleKeywords.json :: dataList[id=NeedlekinAlly].flavor
   EN: Shaddap! Shaddap!
   PL: Cisio! Cisio!

9. [AI · desc] - 턴 시작 시 전장에 자신과 같은 소속인 아군(자신 포함) 1명당, 공격 레벨 증가 1 얻음 (최대 4)
   źródło: BattleKeywords_Refraction6.json :: dataList[id=NoeulNageuneBuffB3].desc
   EN: - Turn Start: Gain 1 Offense Level Up for every allied unit (including self) in the same faction as self (max 4)
   PL: - Początek tury: 1 Wzrost Poziomu Ataku za każdego sojusznika z tej samej frakcji na polu walki (wliczając siebie; maks. 4)
