# Limbus Company — Sinclair: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `en`; liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Wiersz pod tytułem** = przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z nazwą wydarzenia w nawiasie dla wydarzeń sezonu), `Walpurgisnacht - N`.
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Fatal, ×0,5 = Endure).
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Akta więźnia

> Even with the volatile nature of human growth around his age taken into consideration,
> this Sinner seems to get particularly startled or frown when spoken to.
> He isn't used to real combat at the moment,
> meaning that he may struggle to keep himself together at the sight of something as mild as spilt innards at first.
> As there may be those with violent tendencies among your crew,
> we recommend taking an approach focused on positive reinforcement with this Sinner.
> He appears to possess a murderous gaze that he himself isn't aware of;
> this is a hopeful sign that he has the potential to grow into an expert of our company's profession with the right stimuli.

## Katalog Identity

| Rzadkość | Identity                                    | Sezon                                       | Grzech wyróżniony | Tagi                                     | Słowa kluczowe |
| -------: | ------------------------------------------- | ------------------------------------------- | ----------------- | ---------------------------------------- | -------------- |
|        0 | LCB Sinner                                  | Standard                                    | Pride             | Limbus Company, LCB                      | Rupture        |
|      000 | Blade Lineage Salsu                         | Standard                                    | Glut.             | Syndicate, Blade Lineage                 | Poise, Bleed   |
|       00 | Zwei Assoc. South Section 6                 | Standard                                    | Gloom             | Fixer, Zwei Association                  | Tremor         |
|       00 | Los Mariachis Jefe                          | Season 1: Orientation                       | Sloth             | Syndicate, The Backstreets, Los          | Poise, Sinking |
|          |                                             |                                             |                   |   Mariachis                              |                |
|      000 | The One Who Shall Grip                      | Season 1: Orientation                       | Wrath             | N Corp., N Corp. Fanatic                 | Bleed, Burn    |
|       00 | Lobotomy E.G.O::Red Sheet                   | Season 2: Reminiscence                      | Lust              | E.G.O Gear, Technology Liberation        | Rupture        |
|          |                                             |                                             |                   |   Alliance                               |                |
|       00 | Molar Boatworks Fixer                       | Season 2: Reminiscence [S.E.A]              | Gloom             | Fixer, Molar Office                      | Tremor         |
|      000 | Cinq Assoc. South Section 4 Director        | Standard                                    | Glut.             | Fixer, Cinq Association                  | Poise          |
|      000 | Dawn Office Fixer                           | Walpurgisnacht - III                        | Gloom             | Fixer, Dawn Office                       | Burn           |
|       00 | Zwei Assoc. West Section 3                  | Season 5: Oblivion                          | Lust              | Fixer, Zwei Association                  | Tremor         |
|      000 | Devyat' Assoc. North Section 3              | Standard                                    | Glut.             | Fixer, Devyat' Association               | Rupture        |
|      000 | The Middle Little Brother                   | Standard                                    | Glut.             | The Fingers, The Middle                  | Bleed          |
|      000 | The Thumb East Soldato II                   | Season 6: Zàng Huā Yín                      | Wrath             | The Fingers, Soldato II, The Thumb       | Burn, Tremor   |
|      000 | Heishou Pack - You Branch                   | Season 6: Zàng Huā Yín [Spring Cultivation] | Lust              | Heishou Pack, Heishou Pack - You Branch, | Rupture, Burn  |
|          |                                             |                                             |                   |   H Corp.                                |                |
|      000 | The House of Spiders: The Pinky Apprentice  | Season 7: Kumo no ito · oti on akA          | Gloom             | The House of Spiders                     | Poise, Bleed   |
|      000 | Haute Couture:: The Crimson God of Le Rouge | Season 8: Punctum                           | Glut.             | Le Rouge, Sisyphe                        | Charge, Bleed  |
|      000 | Wedge Office Fixer                          | Walpurgisnacht - X                          | Glut.             | Fixer, Wedge Office                      | Poise, Tremor  |

## Profile

### 0 LCB Sinner — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 0                                                         |
| Sezon                     | Standard                                                  |
| HP                        | 60 (+2,07 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −4                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Limbus Company, LCB                                       |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Downward Swing

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          2 |         +7 |      1 |           +3 |    1 |
|          3 | Pride  | Slash |          3 |         +7 |      1 |           +3 |    1 |
|          4 | Pride  | Slash |          4 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 2 Rupture

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 2 Rupture

#### Umiejętność 2 (×2): Halberd Combo

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          3 |         +2 |      3 |           +3 |    1 |
|          3 | Wrath  | Slash |          4 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Clash Win] +10% damage

*Od ulepszenia 2:* [Clash Win] +30% damage

#### Umiejętność 3 (×1): Ravaging Cut

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Slash |          5 |         +2 |      3 |           +3 |    1 |
|          4 | Envy   | Slash |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Clash Win] Gain 1 Attack Power Up

*Od ulepszenia 4:* [Clash Win] Gain 1 Attack Power Up  
Moneta 1: [Heads Hit] Inflict 1 Rupture  
Moneta 2: [Heads Hit] Inflict 1 Rupture  
Moneta 3: [Heads Hit] Inflict 1 Rupture

#### Obrona: Counter

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | obrona: kontra |          7 |         +4 |      1 |           +3 |    1 |

#### Pasywka bojowa: Pluckiness

*od ulepszenia 1; posiadane 3× Pride*

When an ally is defeated, gain 1 Attack Power Up next turn.

#### Pasywka wsparcia: Grudge

*od ulepszenia 3; posiadane 3× Pride*

1 ally with the least SP gains 1 Attack Power Up the turn after an ally is defeated.

#### Kwestie

- **Identity Acquisition:** I’m Sinclair… Emil Sinclair. Oh, my number is, uhm… eleven.
- **Morning Greeting:** Good morning! Did you have a good… Oh, you can sleep, right, Manager…?
- **Afternoon Greeting:** I feel the most comfortable at this time of the day. Have a nice afternoon, Manager.
- **Evening Greeting:** How was your day? As for me… I couldn’t really focus on my tasks, I think.
- **Chatter #1:** I don’t think I could ever have imagined doing this… Oh, it’s not that I dislike my job or anything, it’s just… something that randomly occurred to me.
- **Chatter #2:** You really are amazing, Manager… I’m still struggling to adjust, and you’re leading us like a pro despite your memory loss.
- **Chatter #3:** Look, Rodya gave me some snacks. I’m gonna save some for later. Hehe.
- **Chatter #4:** Say, Dante… Do you… really feel nothing having that for your head? Is the world… still normal to you?
- **Chatter #5:** So, if you don’t remember your past, I guess that means you don’t have regrets either, right, Dante? It might be rude of me to say this, but… I envy that. You get to completely focus on the present.
- **Idle:** Um, Manager…? Where are you? Are you busy?
- **Deployment:** Umm… You want me? Mmh… I will do my best…
- **Stage Entry:** I guess this is for the best, right…?
- **Viewed in Battle:** Did I do something wrong…?
- **Commencing Attack:** I’ll try…!
- **Enemy Stagger:** I did it, right…?
- **Staggered:** Ngh…!
- **Enemy Killed:** I did it!
- **Ally Death:** Will that happen to me too…?
- **Check Passed:** Thank goodness I made it…
- **Check Failed:** It’s all my fault…
- **Victory Cry:** Umm… Did we make it? I’m so relieved.
- **Extra Conditions Fulfilled:** I don’t really think it’s thanks to me. I appreciate the compliment, though. I was reminded of my mother for a moment.
- **Defeat Wail:** Sorry. I should have done better… I still have a lot of room for improvement.

### 000 Blade Lineage Salsu — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 86 (+2,96 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                     |
| Poziom obrony             | poziom +2                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 60% / 30%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Syndicate, Blade Lineage                                  |
| Słowa kluczowe            | Poise, Bleed                                              |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Slice then Stab

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Pierce |          4 |         +1 |      2 |           +2 |    1 |
|          3 | Glut.  | Pierce |          5 |         +1 |      2 |           +2 |    1 |
|          4 | Glut.  | Pierce |          5 |         +2 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Heads Hit] Gain +1 [Poise] Count

*Od ulepszenia 2:* Moneta 2: [On Hit] Gain +2 [Poise] Count

*Od ulepszenia 4:* If at 3+ [Poise] Count, Coin Power +1  
Moneta 2: [On Hit] Gain +2 [Poise] Count

#### Umiejętność 2 (×2): Slash Series

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          5 |         +1 |      3 |           +2 |    1 |
|          3 | Wrath  | Slash |          6 |         +1 |      3 |           +2 |    1 |
|          4 | Wrath  | Slash |          6 |         +2 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Gain 2 [Poise]  
Moneta 2: [Heads Hit] Gain 1 [Poise]  
Moneta 3: [Heads Hit] Gain 1 [Poise]

*Od ulepszenia 2:* [Clash Lose] Gain 2 Attack Power Up next turn  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 1 [Poise]  
Moneta 3: [On Hit] Gain 1 [Poise]

*Od ulepszenia 4:* [Clash Lose] Gain 2 Attack Power Up next turn  
[Clash Win] Do not spend [Poise] Count with critical attacks landed with this skill  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 1 [Poise]  
Moneta 3: [On Hit] Gain 1 [Poise]

#### Umiejętność 3 (×1): To Claim Their Bones

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Slash |          8 |        +14 |      1 |           +2 |    1 |
|          4 | Pride  | Slash |          8 |        +18 |      1 |           +2 |    1 |

*Od ulepszenia 3:* Moneta 1: [On Hit] Inflict 5 Paralyze  
Moneta 1: [On Hit] Inflict 3 Bleed

*Od ulepszenia 4:* At 10+ [Poise] Count, +150% Critical Damage  
Moneta 1: [On Hit] Inflict 5 Paralyze  
Moneta 1: [On Hit] Inflict 3 Bleed

#### Obrona: Newsprung Counter

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | obrona: kontra |          9 |         +6 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain 1 Damage Up next turn

*Od ulepszenia 4:* [On Use] Gain 1 Damage Up next turn  
[On Use] Gain +3 [Poise] Count

#### Pasywka bojowa: Slayer

*od ulepszenia 2; rezonans 2× Pride*

The last Coin on the last skill in the chain deals +20% damage.

#### Pasywka bojowa: Slayer

*od ulepszenia 4; rezonans 2× Pride*

The last Coin on the last skill in the chain deals +20% damage.  
Whenever an ally other than this unit gains Poise Count, this unit gains +1 Poise Count at a 50% chance.

#### Pasywka wsparcia: Bloodied Hands

*od ulepszenia 3; rezonans 3× Pride*

1 ally with the slowest Speed gains +1 final Power for their last skill.

#### Kwestie

- **Identity Acquisition:** Tell me… What do I need to cut?
- **Morning Greeting:** There’s nothing refreshing like swinging my sword through the morning air.
- **Afternoon Greeting:** Manager, who do you usually have your lunch with? Um… As for me, I tend to eat alone. I’m more comfortable that way.
- **Evening Greeting:** It’s dark out. The sky would be brighter if I could cut out the moon. …I’m kidding, of course.
- **Chatter #1:** Are you satisfied with what you’re doing, Manager? Is your job fulfilling?
- **Chatter #2:** Oh, hi, Manager! I was just standing guard. You’ll join me…? Mmm… Sure! Go ahead.
- **Chatter #3:** I envy Ms. Rodya. She never thinks too deeply and has no problem following her heart. It’s something I could never do.
- **Post-Uptie Chat 1:** I was taught that you should show no hesitation when you wield a sword. But I can’t help but keep questioning myself… asking if it’s really okay to take others’ lives so easily…
- **Post-Uptie Chat 2:** However, when I actually cut someone down… I would get such a rush. I guess that’s my nature.
- **Idle:** Huh? Manager, where did you go? Is this some kind of prank?
- **Uptying:** I’ll become a sharper blade.
- **Deployment:** Without hesitation.
- **Stage Entry:** This will help me hone my edge, right…?
- **Viewed in Battle:** Please trust my blade…
- **Commencing Attack:** I won’t hesitate…!
- **Enemy Stagger:** I’ll be able to cut them down next, right?
- **Staggered:** Hng…!
- **Enemy Killed:** I slew them!
- **Ally Death:** Don’t joke with me like this…
- **Check Passed:** You have no hesitation!
- **Check Failed:** This was inconceivable…
- **Victory Cry:** I was a little nervous… but it’s nice to see that it ended well.
- **Extra Conditions Fulfilled:** To slay others… was more delightful than I thought.
- **Defeat Wail:** I let my reluctance hold me back when it mattered most. It’s my fault.

### 00 Zwei Assoc. South Section 6 — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Standard                                                  |
| HP                        | 88 (+3,05 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–3 / 2–3 / 2–4 / 2–4                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 55% / 20%                                                 |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | Fixer, Zwei Association                                   |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Baton

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          3 |         +6 |      1 |           −2 |    1 |
|          3 | Gloom  | Blunt |          4 |         +6 |      1 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 2 [Tremor]

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 4:* [Clash Lose] Gain 2 Protection  
Moneta 1: [On Hit] Inflict 2 [Tremor]

#### Umiejętność 2 (×2): Suppress

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          5 |         +1 |      2 |           −2 |    1 |
|          3 | Wrath  | Blunt |          6 |         +1 |      2 |           −2 |    1 |
|          4 | Wrath  | Blunt |          6 |         +2 |      2 |           −2 |    1 |

*Od ulepszenia 1:* Moneta 2: [Heads Hit] Inflict 3 [Tremor]  
Moneta 2: [On Hit] Inflict 1 Damage Down next turn

*Od ulepszenia 2:* Moneta 2: [On Hit] Inflict 6 [Tremor]  
Moneta 2: [On Hit] Inflict 2 Damage Down next turn

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
[Clash Lose] Inflict 6 [Tremor]  
Moneta 2: [On Hit] Inflict 6 [Tremor]  
Moneta 2: [On Hit] Inflict 2 Damage Down next turn

#### Umiejętność 3 (×1): Strong Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Sloth  | Blunt |          7 |        +13 |      1 |           −2 |    1 |

*Od ulepszenia 3:* [On Use] Give 1 Protection to the ally with the least HP next turn  
Moneta 1: [On Hit] Trigger [Tremor Burst]  
Moneta 1: [On Hit] Inflict 2 Blunt Fragility

*Od ulepszenia 4:* [On Use] Give 1 Protection to the ally with the least HP next turn  
[On Use] Gain +10 Aggro to this Skill Slot next turn  
Moneta 1: [On Hit] Trigger [Tremor Burst]  
Moneta 1: [On Hit] If target has 5+ [Tremor] upon [Tremor Burst], gain 2 Protection next turn  
Moneta 1: [On Hit] Inflict 2 Blunt Fragility

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +3 |      1 |           +5 |    1 |
|          4 | Gloom   | obrona: blok |         12 |         +6 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn

#### Pasywka bojowa: Your Shield

*od ulepszenia 2; rezonans 2× Gloom*

At the start of the combat phase, apply 2 Defense Power Up and 1 Protection to allies adjacent to this unit on the Dashboard.

#### Pasywka wsparcia: Stubbornness

*od ulepszenia 3; posiadane 4× Gloom*

1 ally with the least HP takes -10% damage.

#### Kwestie

- **Identity Acquisition:** I’ll protect you with all I can, Manager! Oh, um… Don’t go too far ahead…
- **Morning Greeting:** Have you had a good night’s sleep? Sorry? Oh, you’re wondering why I’m up so early? That’s just what the Zwei are like.
- **Afternoon Greeting:** It’s lunchtime. I usually have food that’s easy to carry around. I guess I’ve grown a habit from my training days.
- **Evening Greeting:** I should stay wide awake at night. You never know when an ambush might happen.
- **Chatter #1:** Even if I can’t land a devastating blow… I can take one for you.
- **Chatter #2:** Wagh, you startled me…! Sorry, I just don’t really like being snuck up on.
- **Chatter #3:** When I first started joint training with Don Quixote, it was rather troubling… But now, I’ve gotten quite used to her antics.
- **Post-Uptie Chat 1:** In the past… I’d lost many precious people because I didn’t know what to do. That experience taught me desperation. It’s what drives me to do my best now.
- **Post-Uptie Chat 2:** I’d rather be a broken shield than a runaway. …I don’t want to suffer losing anyone else.
- **Idle:** Manager…? Please let me know in advance if you plan to go somewhere… I’m worried sick.
- **Uptying:** I’ll work even harder! I’ll be sure to not let you down.
- **Deployment:** To be an unyielding shield.
- **Stage Entry:** I’ll protect you with all my strength!
- **Viewed in Battle:** I’ll try my best to keep the others safe!
- **Commencing Attack:** This way!
- **Enemy Stagger:** Now’s our chance!
- **Staggered:** Ah!
- **Enemy Killed:** I did it!
- **Ally Death:** I couldn’t protect you…
- **Check Passed:** Thank you for having faith in me!
- **Check Failed:** I couldn’t keep harm away…
- **Victory Cry:** I think I’m on the way to becoming a proper guardian.
- **Extra Conditions Fulfilled:** I gave it my all, and I’m glad my effort paid off.
- **Defeat Wail:** I couldn’t protect the others. I thought things would be different this time…

### 00 Los Mariachis Jefe — Sinclair
Season 1: Orientation

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 1: Orientation                                     |
| HP                        | 95 (+3,26 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–2 / 1–2 / 2–3 / 2–3                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 50%                                                       |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | Syndicate, The Backstreets, Los Mariachis                 |
| Słowa kluczowe            | Poise, Sinking                                            |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Baile y Rola

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Blunt |          3 |         +2 |      2 |           −3 |    1 |
|          3 | Sloth  | Blunt |          4 |         +2 |      2 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 2 [Sinking]

*Od ulepszenia 2:* Moneta 1: [Heads Hit] Inflict 4 [Sinking]

*Od ulepszenia 4:* If target has 4+ [Sinking], Coin Power +1  
Moneta 1: [On Hit] Inflict 4 [Sinking]

#### Umiejętność 2 (×2): Danza de Pasión

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          4 |         +1 |      3 |           −3 |    1 |
|          3 | Envy   | Blunt |          5 |         +1 |      3 |           −3 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Sinking]  
Moneta 3: [On Hit] Inflict 1 [Sinking]

*Od ulepszenia 2:* Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 1: [Heads Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [Heads Hit] Inflict +1 [Sinking] Count  
Moneta 3: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 4:* If target has 6+ [Sinking], Coin Power +2  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [On Hit] Inflict +1 [Sinking] Count  
Moneta 3: [On Hit] Inflict 2 [Sinking]

#### Umiejętność 3 (×1): Pañata Party

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Blunt |          8 |        +11 |      1 |           −3 |    1 |

*Od ulepszenia 3:* If target’s SP is below 0, boost crit chance proportional to target’s SP  
Moneta 1: [Heads Hit] Lower user’s Stagger Threshold by 50% of damage dealt

*Od ulepszenia 4:* If target's SP is below 0, boost crit chance proportional to target's SP  
If user has 5+ [Poise] Count, +30% Critical Damage  
Moneta 1: [On Hit] Lower user’s Stagger Threshold by 50% of damage dealt

#### Obrona: Evade

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Gloom   | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [On Evade] Gain +1 [Poise] Count

#### Pasywka bojowa: Júbilo Hedonista

*od ulepszenia 2; rezonans 3× Gloom*

After a successful evade, lower Stagger Threshold by the evade skill’s Power at a (5x Gloom Reson.)% chance.

#### Pasywka wsparcia: Jugar con Enemigos

*od ulepszenia 3; posiadane 4× Gloom*

1 ally with the most SP deals +10% damage to enemies with lower SP.

#### Kwestie

- **Identity Acquisition:** Salutations… I’ve been told that this is… where I’ll stir with entertainment.
- **Morning Greeting:** A fresh morning. Let’s kick off today with an energetic start.
- **Afternoon Greeting:** What a lazy afternoon… When I feel drowsy, I tend to shake the instruments in my hands to whatever rhythm. Like this, and like that.
- **Evening Greeting:** The favorite hours of the dead… When do you go to sleep, Dante?
- **Chatter #1:** Oh… You wanna hear my music? Hmm… I’ll shake something out, if you insist.
- **Chatter #2:** You should keep your head empty in a fight. It’s all about the rhythm. Stay lively, but without missing a beat.
- **Chatter #3:** What do you do when your mind is disturbed, Manager? How about learning to play music with me? It’s something that helped me a lot.
- **Post-Uptie Chat 1:** I wasn’t always like this. One day, I chanced upon music and dance… They opened a window into my own psyche.
- **Post-Uptie Chat 2:** I know of a way to shake off the agony, fear, anxiety, and all else that weighs you down. Just surrender yourself to the rhythm, and it will lead you.
- **Idle:** …Did you not like my performance?
- **Uptying:** I’ll repay you with merrier music.
- **Deployment:** Let’s shake it.
- **Stage Entry:** Is this the right choice…?
- **Viewed in Battle:** What’s up, Dante…?
- **Commencing Attack:** I’ll bust your head.
- **Enemy Stagger:** I’ll take your head next.
- **Staggered:** Unk!
- **Enemy Killed:** Too easy.
- **Ally Death:** Who’s up next…?
- **Check Passed:** That was easier than I thought.
- **Check Failed:** Not what I wished for…
- **Victory Cry:** Just as I was about to feel some enthusiasm… it’s over already.
- **Extra Conditions Fulfilled:** Today’s performance was satisfying. It entertained me to no end.
- **Defeat Wail:** We can always try again. Nothing says we can’t give it another shake.

### 000 The One Who Shall Grip — Sinclair
Season 1: Orientation

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 1: Orientation                                     |
| HP                        | 79 (+2,73 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 3–8 / 3–8                                     |
| Poziom obrony             | poziom −4                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 30%                                                 |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | N Corp., N Corp. Fanatic                                  |
| Słowa kluczowe            | Bleed, Burn                                               |
| Data aktualizacji         | 20230504                                                  |

#### Umiejętność 1 (×3): Coerced Judgement

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          7 |         −2 |      2 |           +4 |    1 |
|          3 | Gloom  | Blunt |          8 |         −2 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [On Use] Lose 7 SP  
Moneta 2: [Tails Hit] Inflict 2 Burn

*Od ulepszenia 2:* [On Use] Lose 7 SP  
Moneta 2: [Tails Hit] Gain 1 Fanatic next turn  
Moneta 2: [On Hit] Inflict 2 Burn

*Od ulepszenia 4:* [On Use] Lose 7 SP  
Moneta 2: [Tails Hit] Gain 1 Fanatic next turn  
Moneta 2: [On Hit] Inflict 3 Burn

#### Umiejętność 2 (×2): Amoral Enactment

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |         12 |         −3 |      4 |           +5 |    1 |
|          3 | Lust   | Blunt |         16 |         −4 |      4 |           +5 |    1 |

*Od ulepszenia 1:* [On Use] Lose 10 SP  
If this unit is Fanatic, deal +5% damage  
Moneta 2: [Tails Hit] Inflict 1 Burn  
Moneta 3: [Tails Hit] Inflict 1 Burn  
Moneta 4: [On Hit] Inflict 2 Bleed

*Od ulepszenia 2:* [On Use] Lose 10 SP  
If this unit is Fanatic, deal +10% damage  
Moneta 2: [Tails Hit] Inflict 2 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [Tails Hit] Inflict 2 Burn  
Moneta 3: [On Hit] Inflict 1 Burn  
Moneta 4: [Tails Hit] Inflict +1 Burn Count  
Moneta 4: [On Hit] Inflict 2 Bleed

#### Umiejętność 3 (×1): Self-destructive Purge

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Blunt |         30 |        −12 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [On Use] Lose 15 SP  
If this unit is Fanatic, deal +15% damage  
If target is a \<Mechanical Amalgam>, deal +10% damage  
Moneta 2: [On Hit] Raise Stagger Threshold by 50% of damage dealt  
Moneta 3: [On Hit] If target has 5+ Bleed, inflict 5 Burn  
Moneta 3: [On Kill] Gain 1 Blunt Power Up next turn

*Od ulepszenia 4:* - [On Use] Lose 15 SP  
- If this unit is Fanatic, deal +15% damage  
- If target is a \<Mechanical Amalgam>, deal +10% damage  
Moneta 2: [On Hit] Raise Stagger Threshold by 50% of damage dealt  
Moneta 3: [On Hit] If target has 5+ Bleed, inflict 7 Burn  
Moneta 3: [On Kill] Gain 1 Blunt Power Up next turn

#### Obrona: Enough…

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | obrona: blok |         17 |         −7 |      1 |           +2 |    1 |

[Combat Start] Heal 5~10 SP

#### Pasywka bojowa: Mad Flame

*od ulepszenia 2; posiadane 2× Wrath*

Heal 50% less SP from winning a clash or defeating an enemy.

#### Pasywka bojowa: Mad Flame

*od ulepszenia 4; posiadane 2× Wrath*

Heal 50% less SP from winning a clash or defeating an enemy.  
If 5 or more surviving units, including this unit, are 'N Corp. Fanatics', they deal +10% damage.

#### Pasywka wsparcia: Cornering

*od ulepszenia 3; posiadane 6× Wrath*

1 ally with the least SP deals +10% Blunt damage.  
If said ally is below 0 SP, further boost their Blunt damage the lower their SP is. (Max 10%)

#### Kwestie

- **Identity Acquisition:** Everything—I’ll burn it all… and my whole disgusting life, too.
- **Morning Greeting:** So it’s you. Have you slept well? As for me… sleep wouldn’t come.
- **Afternoon Greeting:** I don’t feel like eating. You should take off your mask and have a nice meal.
- **Evening Greeting:** Have you ever been afraid of dreaming? …I wish I were like you.
- **Chatter #1:** Ever since I realized that my life had been intertwined with disgusting beings, my every memory haunts me as its own nightmare.
- **Chatter #2:** I burned and scorched them away… I saw them turn to ashes before my eyes, yet they still torment me.
- **Chatter #3:** …She is right—I must carry out more purification… That will then purify my mind with certainty.
- **Post-Uptie Chat 1:** I skewered sixteen today. Tomorrow, I will nail and cremate twice as many. Huhu… It gets fun as you keep at it, doesn’t it?
- **Post-Uptie Chat 2:** The power to cleanse filth with fire… Indeed, it was certainly a good idea to listen to her.
- **Idle:** …If you have nothing to say, then may I go see her now?
- **Uptying:** This doesn’t really feel special. I have… always had talent… as the chosen one.
- **Deployment:** I’ll wrest them upon stakes.
- **Stage Entry:** To purge the grounds with fire, and build anew a clean world.
- **Viewed in Battle:** I’m busy right now.
- **Commencing Attack:** Unto the fire.
- **Enemy Stagger:** …Good.
- **Staggered:** Huch!
- **Enemy Killed:** …Go down in flames.
- **Death:** Was this… not the answer…?
- **Check Passed:** That wasn’t troublesome at all.
- **Check Failed:** Tsk, I knew that wouldn’t work.
- **Victory Cry:** I think… I did well enough to be acknowledged by her.
- **Extra Conditions Fulfilled:** It’s only natural. Because I… am the chosen one… Isn’t that right?
- **Defeat Wail:** Scheiße, just how did—? Grrmgh…

### 00 Lobotomy E.G.O::Red Sheet — Sinclair
Season 2: Reminiscence

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 2: Reminiscence                                    |
| HP                        | 76 (+2,7 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 30%                                                 |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | E.G.O Gear, Technology Liberation Alliance                |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20230629                                                  |

#### Umiejętność 1 (×3): Magnify Wound

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          4 |         +5 |      1 |           +0 |    1 |
|          3 | Glut.  | Blunt |          5 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 2 Rupture

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 2 Rupture  
Moneta 1: [Heads Hit] If target has 5+ [Rupture], gain 1 Talisman

*Od ulepszenia 4:* Moneta 1: [On Hit] Inflict 2 Rupture  
Moneta 1: [On Hit] If target has 5+ [Rupture], gain 1 Talisman

#### Umiejętność 2 (×2): Proliferating Talismans

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          3 |         +3 |      3 |           +0 |    1 |
|          3 | Pride  | Blunt |          4 |         +3 |      3 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Gain 1 Talisman  
Moneta 2: [Heads Hit] Gain 1 Talisman  
Moneta 3: [On Hit] Gain 1 Talisman

*Od ulepszenia 2:* Moneta 1: [On Hit] Gain 1 Talisman  
Moneta 2: [On Hit] Gain 1 Talisman  
Moneta 3: [On Hit] Gain 1 Talisman  
Moneta 3: [On Hit] If target has 3+ [Rupture], gain 1 Talisman

*Od ulepszenia 4:* Moneta 1: [On Hit] Gain 1 Talisman  
Moneta 1: [On Hit] If target has [Rupture], gain 1 Talisman  
Moneta 2: [On Hit] Gain 1 Talisman  
Moneta 2: [On Hit] If target has [Rupture], gain 1 Talisman  
Moneta 3: [On Hit] Gain 1 Talisman  
Moneta 3: [On Hit] If target has [Rupture], gain 1 Talisman

#### Umiejętność 3 (×1): Rupturing Talisman

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 3:* Moneta 1: [On Hit] Spend 5 Talisman on self; Give 5 Talisman  
Moneta 2: [On Hit] If target has [Talisman], inflict +1 [Rupture] Count

*Od ulepszenia 4:* Moneta 1: [On Hit] Spend 5 Talisman on self; Give 5 Talisman  
Moneta 2: [On Hit] If target has [Talisman], inflict +3 [Rupture] Count

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          8 |         +5 |      1 |           +1 |    1 |
|          4 | Glut.   | obrona: blok |          8 |         +8 |      1 |           +1 |    1 |

[On Use] Gain 1 Talisman

#### Pasywka bojowa: Unfixing Talismans

*od ulepszenia 2; rezonans 3× Glut.*

On hit, if the target had [Rupture], gain 1 Talisman.

#### Pasywka wsparcia: Wishing Talisman

*od ulepszenia 3; posiadane 4× Glut.*

1 ally with the highest current HP inflicts +1 more Rupture Potency with Attack and Counter Skills

#### Kwestie

- **Identity Acquisition:** Ah... You've done it, you've... found me.
- **Morning Greeting:** Is there anything you wish? Why don't you come over... and try this with me?
- **Afternoon Greeting:** Judging from the slanted ray of sunlight seeping in... Now must be noon. That's what time it is.
- **Evening Greeting:** I should light more candles. If it's too dark... you won't see well in the night.
- **Chatter #1:** It was such a long time... How many hours have passed while we stayed in here?
- **Chatter #2:** The talismans... shouldn't be too sparse. But... there shouldn't be too many of them on my body, either.
- **Chatter #3:** These talismans... can impede movement. The more of them are attached... the more the curse piles up.
- **Post-Uptie Chat 1:** Ah... You'll use them with me... thank you. ...Ah! Y-You shouldn't attach them to me, even as a prank!
- **Post-Uptie Chat 2:** The ones on my body... I can't remove on my own. It's... that kind of curse.
- **Idle:** If you have the time, I'd suggest resting while watching fire. It calms your mind.
- **Uptying:** For the liberation... I'll bear this, even if it's a curse.
- **Deployment:** So there's something you want cursed.
- **Stage Entry:** I'll follow.
- **Viewed in Battle:** Stay... focused.
- **Commencing Attack:** Stop there, and stay there.
- **Enemy Stagger:** They've become sluggish.
- **Staggered:** Hkh...
- **Enemy Killed:** Into the curse they sink.
- **Death:** Ah... So it stops... in the end...
- **Check Passed:** It worked as we wished.
- **Check Failed:** This, too, is a curse...
- **Victory Cry:** We did it. Phew... I hope this brings us closer to the liberation.
- **Extra Conditions Fulfilled:** They have all been stopped... Now, we'll be able to liberate technology.
- **Defeat Wail:** It must be... that the cursed can't so much as curse others...

### 00 Molar Boatworks Fixer — Sinclair
Season 2: Reminiscence [S.E.A]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 2: Reminiscence [S.E.A]                            |
| HP                        | 69 (+2,39 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom −2                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×0,5 (Endure), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | Fixer, Molar Office                                       |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20230727                                                  |

#### Umiejętność 1 (×3): Fierce Assault

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          2 |         +1 |      4 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [On Hit] Gain +1 Tremor Count  
Moneta 4: [On Hit] Gain +1 Tremor Count

*Od ulepszenia 2:* At 10+ Tremor Count, Coin Power +1  
Moneta 2: [On Hit] Gain +2 Tremor Count  
Moneta 2: [Heads Hit] Inflict +1 Tremor Count  
Moneta 4: [On Hit] Gain +2 Tremor Count  
Moneta 4: [Heads Hit] Inflict +1 Tremor Count

*Od ulepszenia 4:* At 10+ Tremor Count, Coin Power +1  
Moneta 2: [On Hit] Gain +2 Tremor Count  
Moneta 2: [On Hit] Inflict +1 Tremor Count  
Moneta 4: [On Hit] Gain +2 Tremor Count  
Moneta 4: [On Hit] Inflict +1 Tremor Count

#### Umiejętność 2 (×2): Steady...

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Pierce |          3 |        +12 |      1 |           +1 |    1 |
|          3 | Envy   | Pierce |          4 |        +12 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 Tremor Count  
Moneta 1: [On Hit] Inflict 2 Tremor

*Od ulepszenia 2:* [On Use] Gain +4 Tremor Count  
Moneta 1: [On Hit] Inflict 4 Tremor

*Od ulepszenia 4:* [On Use] Gain +6 Tremor Count  
Moneta 1: [On Hit] Inflict 6 Tremor

#### Umiejętność 3 (×1): Gamble

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Pierce |          4 |         +6 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Moneta 1: [On Hit] At 10+ Tremor Count, consume all Tremor Count on self to inflict the same amount of Tremor Count on target  
[On Hit] At less than 10 Tremor Count, gain 6 Tremor and trigger Tremor Burst on self  
Deal Blunt damage equal to Tremor Burst damage

*Od ulepszenia 4:* Coin Power +1 for every 10 Tremor Count on self (Max 2)  
Moneta 1: [On Hit] At 10+ Tremor Count, consume all Tremor Count on self to inflict the same amount of Tremor Count on target  
[On Hit] At less than 10 Tremor Count, gain 10 Tremor and trigger Tremor Burst on self  
Deal Blunt damage equal to Tremor Burst damage

#### Obrona: Crab Bastards...!

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          8 |         +5 |      1 |           −2 |    1 |
|          4 | Gloom   | obrona: blok |          8 |         +8 |      1 |           −2 |    1 |

[On Use] Gain 1 Rupture Protection (3 times per turn)

#### Pasywka bojowa: Unstable Power Output

*od ulepszenia 2; posiadane 4× Gloom*

On hit with Heads Coins at 10+ Tremor Count on self, Inflict +1 Tremor and Tremor Count with Coin effects.

#### Pasywka wsparcia: Modified Power Output

*od ulepszenia 3; posiadane 4× Gloom*

1 ally that has the most Max HP inflicts +1 Tremor with the effects of their Attack Skills/Coins

#### Kwestie

- **Identity Acquisition:** Mm... Are you here to get your boat fixed up? We'll take good care of it.
- **Morning Greeting:** The shop isn't open yet... Oh, I'll get you a chair so you can sit and rest while you wait.
- **Afternoon Greeting:** Mmgh... I wanna eat something else for once... We've made all kinds of dishes out of those trash crabs—steamed, stewed, roasted, souped, you name it... but none of them ever taste any good!
- **Evening Greeting:** Ah! Did the flash from the welding rod hurt your eyes? Sorry about that... There's work to be done even after the shop's closed.
- **Chatter #1:** When I first got up and found myself here, I had no idea what to make of anything... I almost starved to death wandering around.
- **Chatter #2:** I'm not all too used to handling machinery...but I've got to practice hard if I want to get back to where I used to live. And who knows, this experience might be pretty handy in the future.
- **Chatter #3:** I'm used to it now, but U Corp's Singularity was always so fascinating to me... Attaching parts with this thing melds them together, as though they were made this way from the start.
- **Post-Uptie Chat 1:** This weapon too, was made from mechanical knowledge and welding skills I learned here. It doesn't look very sophisticated, but... Not bad, right?
- **Post-Uptie Chat 2:** We could come this far thanks to all the help from people in other boat shops here. ...They're no longer around, though.
- **Idle:** Hmm... I should read more books on maintenance in the meantime.
- **Uptying:** The upgrade certainly improved the output... but it kinda feels redundant if all I'm doing with it is catching more crabs.
- **Deployment:** The gears are in motion.
- **Stage Entry:** Häää? What's wrong with the power output...?
- **Viewed in Battle:** Need something repaired?
- **Commencing Attack:** Stabilizing output... There!
- **Enemy Stagger:** Good going...!
- **Staggered:** Ngh…
- **Enemy Killed:** Phew, took care of that one.
- **Death:** No... They're... waiting... for me.
- **Check Passed:** That was the right answer!
- **Check Failed:** This... wasn't quite it.
- **Victory Cry:** I should go back and deal with the remaining work.
- **Extra Conditions Fulfilled:** That was clean, wasn't it? I'm pretty proud of it if I do say so myself. Huh, my weapon's going... Wha, what's wrong with it?
- **Defeat Wail:** Noo... I didn't think it'd go this way... What was I missing...

### 000 Cinq Assoc. South Section 4 Director — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 79 (+2,73 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×0,5 (Endure), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Fixer, Cinq Association                                   |
| Słowa kluczowe            | Poise                                                     |
| Data aktualizacji         | 20231221                                                  |

#### Umiejętność 1 (×3): Remise

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Pierce |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Glut.  | Pierce |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [Heads Hit] Gain 1 [Haste] next turn  
Moneta 2: [Heads Hit] Gain 1 [Haste] next turn

*Od ulepszenia 2:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 1 [Haste] next turn  
Moneta 2: [On Hit] Gain 1 [Haste] next turn

*Od ulepszenia 4:* If this unit's Speed is faster than the target's by 2 or more, Coin Power +1  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 1 [Haste] next turn  
Moneta 2: [On Hit] Gain 1 [Haste] next turn

#### Umiejętność 2 (×2): Engagement

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Pierce |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Pride  | Pierce |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Clash Win] Gain +2 [Poise] Count  
Moneta 1: [Heads Hit] Gain +1 [Poise] Count  
Moneta 2: [Heads Hit] Gain +1 [Poise] Count

*Od ulepszenia 2:* If this unit's Speed is faster than the target's by 2 or more, Coin Power +1  
[Clash Win] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Gain +1 [Poise] Count

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +1 for every 2 Speed difference (Max 2)  
[Clash Win] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Gain +1 [Poise] Count

#### Umiejętność 3 (×1): Contre Attaque

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          5 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 3:* If this unit's Speed is faster than the target's by 2 or more, Coin Power +1  
[Clash Win] Consume 10 [Poise] Count. Gain [Poise] equal to [Poise] Count consumed.  
[Clash Win] If this unit conducted a [Single Combat] with the target Slot's Attack Skill, inflict 1 [Fragile] On Hit (Twice per turn)  
Moneta 1: [On Hit] Inflict [Declared Duel - Sinclair]  
Moneta 3: +30% Damage on Critical Hit

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +1 for every 2 Speed difference (Max 3)  
[Clash Win] Consume 10 [Poise] Count. Gain [Poise] equal to [Poise] Count consumed. Against targets with [Declared Duel - Sinclair], gain [Poise] equal to ([Poise] Count consumed x 2) instead  
[Clash Win] If this unit conducted a [Single Combat] with the target Slot's Attack Skill, inflict 1 [Fragile] On Hit (Twice per turn)  
Moneta 1: [On Hit] Inflict [Declared Duel - Sinclair]  
Moneta 3: +50% Damage on Critical Hit

#### Obrona: Défensive

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Glut.   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

#### Pasywka bojowa: Slumbering Bloodthirst

*od ulepszenia 2; posiadane 5× Pride*

Turn End: Gain +2 Max Speed next turn for every 5 [Poise] Count (Max 6)

#### Pasywka bojowa: Slumbering Bloodthirst

*od ulepszenia 4; posiadane 5× Pride*

Turn End: Gain +2 Max Speed next turn for every 5 [Poise] Count (Max 6)  
Combat Start: If Speed of all allies is higher than Speed of all enemies, gain 1 [Pierce DMG Up]

#### Pasywka wsparcia: Too Slow

*od ulepszenia 3; rezonans 3× Pride*

The fastest ally, On Evade, gains 1 [Haste] next turn (Max 5)

#### Kwestie

- **Identity Acquisition:** O—oh, I'm sorry! W-was I too rough...?!
- **Morning Greeting:** Ah, hello~ Having a good morning today? You're looking pretty upbeat!
- **Afternoon Greeting:** How about we grab lunch together today— Ah, uh... Give me a second. Haah, I'm sorry. My coworkers are calling me over, and I shouldn't refuse them.
- **Evening Greeting:** I love breathing in the night air. It helps me focus solely on my sword... All I can see are the tip of my blade and my enemy's throat.
- **Chatter #1:** Sometimes... I wonder if the sword is wielding me and not the other way around. I sometimes lose myself and get too aggressive, even during a friendly spar.
- **Chatter #2:** I'm a bit all over the place, and I make a lot of mistakes... but I like it here! My coworkers are so nice to me. Mmm... Sometimes, they give me worried looks, though. I guess they're worried that I might stumble into another blunder?
- **Chatter #3:** So uh... I just need to use my arm to... Woaaah?! Did I do that right...? I can just topple them, just like that?!
- **Post-Uptie Chat 1:** Imagine that the end of the blade is already touching the enemy's vitals. Did you ever learn about the exercise where you can make your fingers touch just by imagining it really hard? It's just like that. See?
- **Post-Uptie Chat 2:** When I'm ready to duel, my surroundings fade away. A part of me does, too. There is nothing before me but the enemy in a dark, dark place.
- **Idle:** Ah! I'm finally free from work! Now we can talk... Ah, where are you?
- **Uptying:** I'll show you impeccable focus. Though you will never see as I do.
- **Deployment:** Is it work?
- **Stage Entry:** Focus... on the tip of my blade...
- **Viewed in Battle:** .......
- **Commencing Attack:** There it is.
- **Enemy Stagger:** More.
- **Staggered:** Hah?!
- **Enemy Killed:** I've hit all of your vital areas.
- **Death:** Huh? No... I thought... the duel was... going well...
- **Check Passed:** Hmph... Huh? That worked?
- **Check Failed:** That didn't work? Then how about here? No, here?!
- **Victory Cry:** Well, that worked out... somehow! Whew, I guess I didn't make any mistakes this time.
- **Extra Conditions Fulfilled:** More... Oh hey, guys! Uh... why are you backing away?
- **Defeat Wail:** It can't end like this. I have—I know I can do better!

### 000 Dawn Office Fixer — Sinclair
Walpurgisnacht - III

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Walpurgisnacht - III                                      |
| HP                        | 66 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | Fixer, Dawn Office                                        |
| Słowa kluczowe            | Burn                                                      |
| Data aktualizacji         | 20240502                                                  |

#### Umiejętność 1 (×3): Fierce Charge

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Slash |          2 |         +7 |      1 |           +2 |    1 |
|          3 | Gloom  | Slash |          3 |         +7 |      1 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 1 [Burn]  
Moneta 1: [Heads Hit] When in a Volatile E.G.O state, Reuse Coin (once per Skill)

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 2 [Burn]  
Moneta 1: [Heads Hit] When in a Volatile E.G.O state, Reuse Coin (once per Skill)

*Od ulepszenia 4:* Moneta 1: [On Hit] Inflict 2 [Burn]  
Moneta 1: [Heads Hit] When in a Volatile E.G.O state, Reuse Coin (once per Skill)

#### Umiejętność 2 (×2): Sunset Blade

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Slash |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Envy   | Slash |          5 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] When in a Volatile E.G.O state, consume 5 SP  
[Before Attack] When in a Volatile E.G.O state, Atk Weight +1  
[Attack End] When in a Volatile E.G.O state, consume 5 SP  
Moneta 1: [On Hit] Inflict +1 [Burn] Count  
Moneta 2: [On Hit] Inflict +1 [Burn] Count  
Moneta 3: [On Hit] Inflict +1 [Burn] Count

*Od ulepszenia 2:* If target has 4+ [Burn], Clash Power +1  
[On Use] When in a Volatile E.G.O state, consume 5 SP  
[Before Attack] When in a Volatile E.G.O state, Atk Weight +1  
[Attack End] When in a Volatile E.G.O state, consume 5 SP  
Moneta 1: [On Hit] Inflict +1 [Burn] Count  
Moneta 2: [On Hit] Inflict +1 [Burn] Count  
Moneta 3: [On Hit] Inflict +1 [Burn] Count

*Od ulepszenia 4:* If target has 4+ [Burn], Clash Power +1  
[On Use] When in a Volatile E.G.O state, consume 5 SP  
[Before Attack] When in a Volatile E.G.O state, Atk Weight +1  
- At 45 SP, Atk Weight +2 instead  
[Attack End] When in a Volatile E.G.O state, consume 5 SP  
Moneta 1: [On Hit] Inflict +1 [Burn] Count  
Moneta 2: [On Hit] Inflict +1 [Burn] Count  
Moneta 3: [On Hit] Inflict +1 [Burn] Count

#### Umiejętność 3 (×1): Stigmatize

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Pierce |          4 |         +7 |      2 |           +3 |    1 |

*Od ulepszenia 3:* If target has 10+ [Burn], Coin Power +1  
When in a Volatile E.G.O State, activate Blazing Strike instead  
[Clash Win] Heal 10 SP  
[Clash Lose] Lose 10 SP  
Moneta 1: [On Hit] Inflict 3 [Burn]  
Moneta 2: [On Hit] Inflict 3 [Burn]

*Od ulepszenia 4:* Coin Power +1 for every 7 [Burn] on target (max 2)  
When in a Volatile E.G.O state, activate Blazing Strike instead  
[Clash Win] Heal 10 SP  
[Clash Lose] Lose 10 SP  
Moneta 1: [On Hit] Inflict 3 [Burn]  
Moneta 2: [On Hit] Inflict 3 [Burn]

#### Umiejętność 4 (×0): Blazing Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |         13 |        +15 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Coin Power +1 for every 4 (sum of [Burn] Potency on all enemies) (max 8)  
[Clash Win] Heal 10 SP  
[Clash Lose] Lose 30 SP  
Deal +5% damage for every Wrath Reson. (max 30%)  
[Attack End] Lose 15 SP  
Moneta 1: Deal +2.5% damage for every 1 [Burn] on target (max 100%)  
Moneta 1: [On Hit] If target has 10+ [Burn], inflict 2 [Burn] against (# of highest Reson.) random enemies  
Moneta 1: [On Hit] Inflict 10 [Burn]  
Moneta 1: [On Kill] Randomly inflict [Burn] Potency of the defeated target between all enemies (max 10. In Focused Encounters, between all Parts)

*Od ulepszenia 4:* Coin Power +2 for every 4 (sum of [Burn] Potency on all enemies) (max 8)  
[Clash Win] Heal 10 SP  
[Clash Lose] Lose 30 SP  
Deal +10% damage for every Wrath Reson. (max 60%)  
If at 4+ highest Wrath A-Reson., deal +20% damage for every Wrath Reson. instead (max 120%)  
[Attack End] Lose 15 SP  
Moneta 1: Deal +4% damage for every 1 [Burn] on target (max 120%)  
Moneta 1: [On Hit] If target has 10+ [Burn], inflict 2 [Burn] against (# of highest Reson.) random enemies  
- If the above Reson. was a Wrath Reson., inflict +1 [Burn] Count as well  
Moneta 1: [On Hit] Inflict 10 [Burn]  
Moneta 1: [On Kill] Randomly inflict [Burn] Potency of the defeated target between all enemies (max 10. In Focused Encounters, between all Parts)

#### Obrona: Rue

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |
|          4 | Lust    | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 3:* When in a Volatile E.G.O state, Base Power +1 for every 2 [Burn] on target (max 10)

*Od ulepszenia 4:* When in a Volatile E.G.O state, Base Power +1 for every 2 [Burn] on target (max 20)

#### Pasywka bojowa: Unstable Shell of Ego

*od ulepszenia 1*

Turn Start: At 40+ SP, consume 20 SP to enter the Volatile E.G.O::Waxen Pinion state. (this 'Turn Start' effect does not activate repeatedly)  
  
If 2+ allies are defeated in a single turn, and if this unit's SP isn't at -45 at Turn End, reset SP to 20; then, enter the Volatile E.G.O::Waxen Pinion state. (if both conditions are met at the same time, whichever condition that results in a higher SP goes into effect)  
  
If this unit gets Staggered due to damage or raised Stagger Threshold when entering the Volatile E.G.O state, recover from Stagger. If the Stagger is something that cannot be naturally recovered from, this unit does not enter the Volatile E.G.O state.  
  
Gain [Volatile Passion] while in the Volatile E.G.O state.  
  
Turn Start: At 0 or less SP, exit the Volatile E.G.O::Waxen Pinion state.

#### Pasywka bojowa: 1100903

*od ulepszenia 1*



#### Pasywka bojowa: Unstable Shell of Ego

*od ulepszenia 2*

Turn Start: At 40+ SP, consume 20 SP to enter the Volatile E.G.O::Waxen Pinion state. (this 'Turn Start' effect does not activate repeatedly)  
  
If 2+ allies are defeated in a single turn, and if this unit's SP isn't at -45 at Turn End, reset SP to 20; then, enter the Volatile E.G.O::Waxen Pinion state. (if both conditions are met at the same time, whichever condition that results in a higher SP goes into effect)  
  
If this unit gets Staggered due to damage or raised Stagger Threshold when entering the Volatile E.G.O state, recover from Stagger. If the Stagger is something that cannot be naturally recovered from, this unit does not enter the Volatile E.G.O state.  
  
Gain [Volatile Passion] while in the Volatile E.G.O state.  
  
Turn Start: At 0 or less SP, exit the Volatile E.G.O::Waxen Pinion state.

#### Pasywka bojowa: 1100903

*od ulepszenia 2*



#### Pasywka bojowa: Stigma Workshop Weaponry / Passion

*od ulepszenia 2; posiadane 5× Wrath*

This unit inflicts +1 more [Burn] Potency with its Skills (Activates 6 times per turn)  
When in a Volatile E.G.O state, and at 0+ SP, gain Coin Power +(SP/20). At 45 SP, gain Coin Power +3 instead.

#### Pasywka bojowa: Unstable Shell of Ego

*od ulepszenia 4*

Turn Start: At 40+ SP, consume 20 SP to enter the Volatile E.G.O::Waxen Pinion state. (this 'Turn Start' effect does not activate repeatedly)  
  
If 2+ allies are defeated in a single turn, and if this unit's SP isn't at -45 at Turn End, reset SP to 20; then, enter the Volatile E.G.O::Waxen Pinion state. (if both conditions are met at the same time, whichever condition that results in a higher SP goes into effect)  
  
If this unit gets Staggered due to damage or raised Stagger Threshold when entering the Volatile E.G.O state, recover from Stagger. If the Stagger is something that cannot be naturally recovered from, this unit does not enter the Volatile E.G.O state.  
  
Gain [Volatile Passion] while in the Volatile E.G.O state.  
  
Turn Start: At 0 or less SP, exit the Volatile E.G.O::Waxen Pinion state.

#### Pasywka bojowa: 1100903

*od ulepszenia 4*



#### Pasywka bojowa: Stigma Workshop Weaponry / Passion

*od ulepszenia 4; posiadane 5× Wrath*

This unit inflicts +1 more [Burn] Potency and Count with its Skills (Activates 6 times per turn)  
When in a Volatile E.G.O state, and at 0+ SP, gain Coin Power +(SP/20). At 45 SP, gain Coin Power +3 instead.

#### Pasywka wsparcia: Flaring Brand

*od ulepszenia 3; rezonans 3× Wrath*

When the #1 Sinner to be Deployed Heads Hits, inflict +1 [Burn] Count (4 times per turn)

#### Kwestie

- **Identity Acquisition:** Sometimes I get hand tremors... I hope that doesn't make me look like a coward.
- **Morning Greeting:** Oh! You're back early. As always, I placed any and all contract requests we received today on your desk.
- **Afternoon Greeting:** We should get to work soon. Or our Office might not make our next month's rent.
- **Evening Greeting:** It's pretty cold tonight. How about a warm cup of ssanghwa-cha?
- **Chatter #1:** Do you listen to music from time to time? I enjoy the sound of cello myself. One day, I hope to have a chance to try my hand at learning it. I'm sure creating music with my own hands feels different.
- **Chatter #2:** Weapons from Stigma Workshop brand their victims with their unique 'stigma'. Even if they were to survive the fight, they'll have to live with that mark for the rest of their lives.
- **Chatter #3:** Oh, did you enjoy the ssanghwa-cha? Huh? They'd call me 'The Yellow Ssanghwa' if I ever became a Color...? I mean, I guess my blonde hair does resemble an egg yolk, but... Come on, don't tease me like that.
- **Post-Uptie Chat 1:** Are people of the City... not allowed to do anything on behalf of others?
- **Post-Uptie Chat 2:** "For them". "For the others". "For someone else's sake"... You know, they were all just... selfish disguises to hide my true self. Have you ever pretended to be something you're not?
- **Idle:** Everyone... needs the time to collect their thoughts.
- **Uptying:** No one's going to shed their tears on behalf of my sorrow.
- **Deployment:** Do we have... a contract? Okay, I'll go get ready.
- **Stage Entry:** I'll try my best not to hold you back.
- **Viewed in Battle:** Give me the courage to stand up to something...
- **Commencing Attack:** I will follow your judgment.
- **Commencing Attack 2:** I'm just as scared as I was before. But... despite everything, I don't want to stop.
- **Enemy Stagger:** I shouldn't hesitate...
- **Staggered:** I feel like I'm just causing you concern...
- **Enemy Killed:** ... I have to be bold!
- **Death:** I thought... I'd be there for you all the way...
- **Check Passed:** It was for everyone's sake.
- **Check Failed:** I didn't want to be a baggage... to you all...
- **Victory Cry:** We did suffer some losses, but... only the outcome matters in the end.
- **Extra Conditions Fulfilled:** That was certainly a perfect victory. How about we throw a house party like we did last time?
- **Defeat Wail:** Not yet... I've got to, I've got to go ask for help...!

### 00 Zwei Assoc. West Section 3 — Sinclair
Season 5: Oblivion

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 5: Oblivion                                        |
| HP                        | 86 (+2,96 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +4                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 60%                                                       |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | Fixer, Zwei Association                                   |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20241010                                                  |

#### Umiejętność 1 (×3): Suppressing.

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Slash |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Lust   | Slash |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up]  
[Clash Win] Gain +2 [Tremor] Count  
Moneta 1: [Hit after Clash Win] Inflict +1 [Tremor] Count  
Moneta 2: [Heads Hit] Gain 2 [Defense Level Up] next turn

*Od ulepszenia 2:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 2 [Defense Level Up]  
[On Use] If target has 4+ [Tremor] Count, Clash Power +1  
[Clash Win] Gain +2 [Tremor] Count  
Moneta 1: [Hit after Clash Win] Inflict +2 [Tremor] Count  
Moneta 2: [Heads Hit] Gain 2 [Defense Level Up] next turn

*Od ulepszenia 4:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 2 [Defense Level Up]  
[On Use] If target has 4+ [Tremor] Count, Clash Power +2  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [Hit after Clash Win] Inflict +2 [Tremor] Count  
Moneta 2: [On Hit] Gain 2 [Defense Level Up] next turn

#### Umiejętność 2 (×2): Combat Preparation

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Slash |          3 |         +5 |      2 |           +1 |    1 |
|          3 | Gloom  | Slash |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[Clash Win] Gain +2 [Tremor] Count  
Moneta 2: [On Hit] On 1 other ally with [Defense Level Up], apply (([Defense Level Up] on the ally)/3) [Offense Level Up] next turn (once per turn, max 3)

*Od ulepszenia 2:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 3)  
[On Use] At 4+ [Defense Level Up], Coin Power +1  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [Hit after Clash Win] On 1 other ally with the lowest HP percentage, apply 2 Defense Level Up next turn  
Moneta 2: [On Hit] On 1 other ally with [Defense Level Up], apply (([Defense Level Up] on the ally)/2) [Offense Level Up] next turn (once per turn, max 3)

*Od ulepszenia 4:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 3)  
[On Use] At 4+ [Defense Level Up], Coin Power +1  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [Hit after Clash Win] On 2 other allies with the lowest HP percentage, apply 2 Defense Level Up next turn  
Moneta 2: [On Hit] On 2 other allies with [Defense Level Up], apply (([Defense Level Up] on the ally)/2) [Offense Level Up] next turn (once per turn, max 3)

#### Umiejętność 3 (×1): Fence

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Sloth  | Blunt |          4 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 3:* [On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 2)  
[On Use] Coin Power +1 for every 3 [Defense Level Up] on self (max 2)  
Moneta 1: [On Hit] On 1 other ally with the lowest HP percentage, apply 3 [Defense Level Up] next turn  
Moneta 3: [On Hit] Consume up to 8 [Tremor] Count on self, and inflict the same amount of [Tremor] Count on target  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 4)  
[On Use] Coin Power +1 for every 3 [Defense Level Up] on self (max 3)  
Moneta 1: [On Hit] On 1 other ally with the lowest HP percentage, apply 4 [Defense Level Up] next turn  
Moneta 3: [On Hit] Consume up to 8 [Tremor] Count on self, and inflict the same amount of [Tremor] Count on target  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Obrona: Zwei Knight's Greatsword Form - Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |
|          4 | Sloth   | obrona: blok |          2 |         +9 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
[Combat Start] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Gain +2 [Tremor] Count (once per turn)  
[Clash Win] Trigger [Tremor Burst]  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
[Combat Start] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Gain +3 [Tremor] Count (once per turn)  
[Clash Win] Trigger [Tremor Burst]  
Moneta 1: [Unbreakable Coin]

#### Pasywka bojowa: Begin Protection Mission

*od ulepszenia 2; posiadane 5× Sloth*

At Combat Start, gain [Defense Level Up] equal to [Tremor] Count on self (max 5)

#### Pasywka wsparcia: Contract Target Protection

*od ulepszenia 3; posiadane 4× Sloth*

Turn End: apply 1 [Haste] and 3 [Defense Level Up] to 1 ally with the lowest HP percentage next turn

#### Kwestie

- **Identity Acquisition:** We'll rescue the survivor like you requested, so... can you stop pointing that finger at me...?
- **Morning Greeting:** ... I-it's morning already?! I gotta run if I wanna suit up and make it to the morning assembly—
- **Afternoon Greeting:** There's a lot of paperwork to be done. Hopefully we can take care of this process before the sun goes down... Let's hurry.
- **Evening Greeting:** Can't be too careful when taking on late night rescue contracts. It often ends up putting us in danger, too.
- **Chatter #1:** The Zwei Knights wear these gaudy armors not only because it's our uniform... but also because it draws attention away from our clients when the battle gets messy. And here I was, thinking that this cape was bothersome... I guess everything has a reason.
- **Chatter #2:** There's something I realized whenever I go on joint operations with other Association Fixers... It's that most people don't care about protecting or saving someone. I know that we only move when we're paid to do so, but... our Association's the best when it comes to protecting their clients.
- **Chatter #3:** Sometimes, we receive contracts that are clearly above our pay grade. I hate taking those contracts, but... If they pay enough, us Zwei Fixers have no choice but to do as our Association tells us to do.
- **Post-Uptie Chat 1:** I hate myself for growing so accustomed to people dying around me. I know, I don't have a choice. But... ... No. I can't be so weak-willed... I can't protect anything like this. Just like that day...
- **Post-Uptie Chat 2:** I don't think there's anything wrong with wishing safety for everyone. It's just that it's... impossible. It's the City. We can't even protect the people we love.
- **Idle:** ... Huh? O-oh! Please don't go wandering off on your own!
- **Uptying:** Don't worry. You're my target... so I'll protect you no matter what.
- **Deployment:** Quest... confirmed.
- **Stage Entry:** Thus becomes your blade and shield, this greatsword...
- **Viewed in Battle:** I thought I submitted everything...? What's wrong?
- **Commencing Attack:** Securing personnel...!
- **Enemy Stagger:** Get behind me, now...!
- **Staggered:** Nngh...
- **Enemy Killed:** Excluding high-risk individuals...
- **Death:** I'll be fine... so run... get as far away as you can from here...
- **Check Passed:** I can protect one more person, yeah... But only this time, okay? I can't do this again.
- **Check Failed:** ... I'm sorry. This was not a part of my contract.
- **Victory Cry:** We suffered some losses, but... I guess it couldn't be helped. There's only so much a shield can protect.
- **Extra Conditions Fulfilled:** We actually rescued everyone. I guess days of hard work does pay off... sometimes.
- **Defeat Wail:** We... failed the contract. I couldn't protect anyone... They're... all dead...

### 000 Devyat' Assoc. North Section 3 — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 73 (+2,39 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −2                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Fixer, Devyat' Association                                |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20241128                                                  |

#### Umiejętność 1 (×3): Courier Trunk - Decay Hammer

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lust   | Blunt |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count: this Skill does not inflict [Rupture] with this Skill's On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 1 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict +2 [Rupture] Count

*Od ulepszenia 2:* At 10+ [Courier Trunk - Sinclair], or if target has 6+ [Rupture], Coin Power +1  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] Count with its On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 1 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict +2 [Rupture] Count  
- At 15+ [Courier Trunk - Sinclair], inflict +1 additional [Rupture] Count

*Od ulepszenia 4:* Coin Power +1 for every 10 [Courier Trunk - Sinclair] on self or for every 6 [Rupture] on target (max 2)  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] Count with its On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 1 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict +2 [Rupture] Count  
- At 15+ [Courier Trunk - Sinclair], inflict +1 additional [Rupture] Count

#### Umiejętność 2 (×2): Courier Trunk - Demolition Gadget

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Glut.  | Blunt |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count: this Skill does not inflict [Rupture] or [Rupture] Count with this Skill's On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 2 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
Moneta 3: [On Hit] Inflict 3 [Rupture]

*Od ulepszenia 2:* At 10+ [Courier Trunk - Sinclair], or if target has 6+ [Rupture], Coin Power +1  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] or [Rupture] Count with its On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
[On Use] At 20- [Courier Trunk - Sinclair], gain 1 [Haste] next turn (once per turn)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 2 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
- At 15+ [Courier Trunk - Sinclair], inflict +1 [Rupture] Count  
Moneta 3: [On Hit] Inflict 3 [Rupture]  
- At 15+ [Courier Trunk - Sinclair], inflict +1 [Rupture] Count

*Od ulepszenia 4:* Coin Power +1 for every 10 [Courier Trunk - Sinclair] on self or for every 6 [Rupture] on target (max 2)  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] or [Rupture] Count with its On Hit effects; instead, it inflicts 2 [Defense Level Down] (once per Coin)  
[On Use] At 30- [Courier Trunk - Sinclair], gain 1 [Haste] next turn (once per turn)  
Moneta 1: [On Hit] Gain 1 [Courier Trunk - Sinclair]  
- If this unit has less than 15 [Courier Trunk - Sinclair], gain 2 additional [Courier Trunk - Sinclair]  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
- At 15+ [Courier Trunk - Sinclair], inflict +2 [Rupture] Count  
Moneta 3: [On Hit] Inflict 3 [Rupture]  
- At 15+ [Courier Trunk - Sinclair], inflict +2 [Rupture] Count

#### Umiejętność 3 (×1): Poludnitsa... I trust you!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Blunt |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* At 10+ [Courier Trunk - Sinclair], or if target has 6+ [Rupture], Coin Power +1  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] or [Rupture] Count with its On Hit effects; instead, the final Coin gains +2 Coin Power  
[On Use] If target has 15+ [Rupture], deal +3% damage for every [Courier Trunk - Sinclair] (max 90%)  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
- Inflict +1 additional [Rupture] Count for every 10 [Courier Trunk - Sinclair] (max 2)  
Moneta 2: [On Hit] Inflict 3 [Rupture]  
- Inflict +1 additional [Rupture] for every 10 [Courier Trunk - Sinclair] (max 2)  
Moneta 3: [On Hit] If this Skill failed to increase the final Coin Power, gain 1 [Haste] next turn

*Od ulepszenia 4:* Coin Power +1 for every 10 [Courier Trunk - Sinclair] on self or for every 6 [Rupture] on target (max 2)  
[On Use] If target has 15+ [Rupture] and 3+ [Rupture] Count, this Skill does not inflict [Rupture] or [Rupture] Count with its On Hit effects; instead, the final Coin gains +4 Coin Power  
[On Use] If target has 15+ [Rupture], deal +4% damage for every [Courier Trunk - Sinclair] (max 120%)  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
- Inflict +1 additional [Rupture] Count for every 10 [Courier Trunk - Sinclair] (max 3)  
Moneta 2: [On Hit] Inflict 3 [Rupture]  
- Inflict +1 additional [Rupture] for every 8 [Courier Trunk - Sinclair] (max 4)  
Moneta 3: [On Hit] If this Skill's effect to raise its final Coin Power did not activate, gain 2 [Haste] next turn

#### Obrona: Courier Assistance & Crisis Control System

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] At 15+ [Courier Trunk - Sinclair], activate 'W-wait, I need to do some maintenance...!.' instead (once per turn)  
[Combat Start] If this Skill is to be activated, gain ([Courier Trunk - Sinclair] / 2)% of this unit's max HP as Shield (max 15%, once per turn)

*Od ulepszenia 4:* [Combat Start] At 15+ [Courier Trunk - Sinclair], activate 'W-wait, I need to do some maintenance...!' instead (once per turn)  
[Combat Start] If this Skill is to be activated, gain ([Courier Trunk - Sinclair])% of this unit's max HP as Shield (max 25%, once per turn)

#### Obrona: W-wait, I need to do some maintenance...!

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: kontra |          9 |         +7 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] If this Skill is to be activated, gain ([Courier Trunk - Sinclair])% of this unit's max HP as Shield (max 15%, once per turn)  
[Turn End] Activate [Strategic R&R Mode]

*Od ulepszenia 4:* [Combat Start] If this Skill is to be activated, gain ([Courier Trunk - Sinclair])% of this unit's max HP as Shield (max 25%, once per turn)  
[Turn End] Activate [Strategic R&R Mode]

#### Pasywka bojowa: I'll do better next time...

*od ulepszenia 1*

\<For Chain Battles> When, after Retreating using '[Strategic R&R Mode]', if this unit rejoins the battle, halve the [Courier Trunk - Sinclair] value (once per Encounter, rounded up)

#### Pasywka bojowa: I'll do better next time...

*od ulepszenia 2*

\<For Chain Battles> When, after Retreating using '[Strategic R&R Mode]', if this unit rejoins the battle, halve the [Courier Trunk - Sinclair] value (once per Encounter, rounded up)

#### Pasywka bojowa: A moment, please...

*od ulepszenia 2; posiadane 4× Glut.*

Turn Start: At 6+ Speed, or if this unit has [Haste], gain ([Courier Trunk - Sinclair])% of this unit's max HP as Shield (max 20%)

#### Pasywka bojowa: I'll do better next time...

*od ulepszenia 4*

\<For Chain Battles> When, after Retreating using '[Strategic R&R Mode]', if this unit rejoins the battle, halve the [Courier Trunk - Sinclair] value (once per Encounter, rounded up)

#### Pasywka bojowa: A moment, please...

*od ulepszenia 4; posiadane 4× Glut.*

Turn Start: At 6+ Speed, or if this unit has [Haste], gain ([Courier Trunk - Sinclair])% of this unit's max HP as Shield (max 20%)  
Upon Retreat, apply 1 [Clash Power Up] to 2 allies next turn (prioritizes Substituted units first, then in Deployment order)  
- Lasts for 1 additional turn for every 15 [Courier Trunk - Sinclair] (2 more turns max)

#### Pasywka wsparcia: Speedy Courier

*od ulepszenia 3; posiadane 6× Glut.*

When 1 ally with the fastest Speed hits an enemy with [Rupture], inflict 1 [Defense Level Down] (3 times per enemy per turn)

#### Kwestie

- **Identity Acquisition:** I think I can lump this package with that one, and... let's see where this one's gotta go... W-why is the sorting process so complicated this time?
- **Morning Greeting:** I haven't been sleeping well, with the recent surge of late-night delivery contracts... I'll try to get some sleep in now.
- **Afternoon Greeting:** Boxed lunches usually end up freezing solid when we're making deliveries through the cold. That's why some Fixers keep their lunches in the Courier Trunks they've been assigned, but... that's a violation of the Devyat' Association rules...
- **Evening Greeting:** It's dangerous to travel at night, but... I don't have a choice. There's a package that needs to be delivered before the Night in the Backstreets.
- **Chatter #1:** It's important for Fixers of the Devyat' Association to keep themselves up-to-date about cultures of each District. Speed is one thing, but we also have to be careful not to accidentally break a Taboo of a Wing or a Syndicate's rule.
- **Chatter #2:** Why don't I just drive there, you ask? Um... I'm pretty sure going on foot and following Poludnitsa's shortcut directions would get me there much faster than driving would.
- **Chatter #3:** I can survive most risky situations by having Poludnitsa disengage the output threshold. But that'll deduct way too much money from my payout... If it doesn't kill me in the process.
- **Post-Uptie Chat 1:** *[Possible delivery delay detected: Syndicate altercation 200m ahead. Rerouting.]* Lots of route adjustments today, huh... Left turn, then? *[New route discovered; navigating courier.]* You want me to... *scale* the building?!
- **Post-Uptie Chat 2:** Only lower-rung Syndicate henchmen who don't know about these dimensional bags are dumb enough to attack us. Courier Trunks are locked by Protection Mode anyway, so... Oh, what about members of the Fingers? They're... we usually meet them as our clients.
- **Idle:** Poludnitsa, I'm bored. Can you play me a song? *[Poludnitsa does not support the requested functionality.]* Huh? But Miss Rodya said— *[Correction. This AI model does not support the requested functionality.]*
- **Uptying:** Ugh, I really hoped it wouldn't have to come to this, but I need to get there in time...! Poludnitsa, engage mode conversion! *[Hammer mode engaged. Swing to the undulation of decay particles.]*
- **Deployment:** Is it a new delivery order?
- **Stage Entry:** My next destination is...
- **Viewed in Battle:** Uh... did you call me? Oh, did you order something through the Devyat'?
- **Commencing Attack:** I still have time...
- **Enemy Stagger:** Can you clear the way, please...?
- **Staggered:** Nngh...
- **Enemy Killed:** ... I said move!
- **Death #1:** Poludnitsa... help... *[Pathfinding failed. Courier absence detected. Poludnitsa, engaging Protection Mode.]*
- **Death #2:** N-no! Please, please give me another chance! I've never been late bef— *[Update. Delivery failed. The courier will be collected shortly. Thank you for your service. Poludnitsa, engaging Protection Mode.]*
- **Check Passed:** ... I'm not running an errand like this for you again.
- **Check Failed:** I-I'm busy, okay?
- **Victory Cry:** AAAHHHHH! Your package has been delivered! I'm not late, am I? I'm on time for the delivery, right?
- **Extra Conditions Fulfilled:** This package will be delivered earlier than expected. The client will be happy to hear that.
- **Defeat Wail:** Pant... pant... I-I'm almost there, Poludnitsa! I just need five more minutes, please...!

### 000 The Middle Little Brother — Sinclair
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 92 (+3,05 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +5                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 50% / 20%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | The Fingers, The Middle                                   |
| Słowa kluczowe            | Bleed                                                     |
| Data aktualizacji         | 20250403                                                  |

#### Umiejętność 1 (×3): Is it You?!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Glut.  | Blunt |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Aggro] to this Skill Slot next turn  
[On Use] Heal 5 SP on self  
Moneta 1: [Heads Hit] Inflict 1 [Bleed]  
Moneta 2: [Heads Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* If target has 6+ [Bleed], Coin Power +1  
[On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Heal 5 SP on self  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* If target has 6+ [Bleed], Coin Power +1  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Heal 5 SP on self  
- At max SP, gain Clash Power +1 instead  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

#### Umiejętność 2 (×2): Payback with Interest

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Envy   | Blunt |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Aggro] to this Skill Slot next turn  
[Combat Start] This Skill gains (highest Reson. / 3) Offense Level (max 2, rounded down)  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: At 4+ Reson. that includes this Skill, deal +10% damage

*Od ulepszenia 2:* If target has 6+ [Bleed], Coin Power +1  
[On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[Combat Start] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: At 4+ Reson. that includes this Skill, deal +15% damage

*Od ulepszenia 4:* If target has 6+ [Bleed], Coin Power +1  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[Combat Start] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)  
- If the said Reson. includes an A-Reson., double the Offense Level gained from the above effect  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: At 3+ Reson. that includes this Skill, deal +20% damage

#### Umiejętność 3 (×1): Write 'em all down

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Envy   | Blunt |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Deal +1% damage for every 2 [Book of Vengeance [Sinclair]] (max 15%)  
If target has 6+ [Bleed], Coin Power +1  
[Combat Start] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: Deal +2.5% damage for every Reson. that includes this Skill (max 15%)  
Moneta 3: Deal +7.5% damage for every 10 [Book of Vengeance [Sinclair]] (max 22.5%)

*Od ulepszenia 4:* Deal +1% damage for every 1 [Book of Vengeance [Sinclair]] (max 30%)  
Coin Power +1 for every 6 [Bleed] on target (max 2)  
[Combat Start] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)  
- If the said Reson. includes an A-Reson., double the Offense Level gained from the above effect  
Moneta 2: [On Hit] Inflict 4 [Bleed]  
Moneta 3: Deal +5% damage for every Reson. that includes this Skill (max 30%)  
Moneta 3: Deal +15% damage for every 10 [Book of Vengeance [Sinclair]] (max 45%)

#### Obrona: Warmup in the East

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          5 |         +4 |      2 |           +5 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain 20% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* [Combat Start] Skill behavior changes based on the sum of Envy A-Reson.:  
- At 4+ sum of A-Reson., use 'Payback with Interest' as Counter  
- At 6+ sum of A-Reson., use 'Write 'em all down' as Counter  
(Activates from the leftmost Skill Slot. Activates 2 times per turn)  
[Combat Start] Gain 30% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

#### Obrona: 1101205

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Envy   | obrona: kontra |          4 |         +4 |      3 |           +3 |    1 |

#### Obrona: 1101206

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | obrona: kontra |          5 |         +3 |      3 |           +4 |    1 |
|          4 | Envy   | obrona: kontra |          5 |         +4 |      3 |           +4 |    1 |

#### Pasywka bojowa: The Middle Never Forgets

*od ulepszenia 2; posiadane 3× Envy*

When hit by an enemy, inflict 3 [Vendetta Mark] against the attacker(or Part) (once per turn)  
  
When another ally is hit by an enemy, inflict 2 [Vendetta Mark] against the attacker(or Part) (once per turn per Identity)  
  
Attack End with Base Attack Skills or Counter Skills: Consume all [Vendetta Mark] on the target  
- Every time the target consumes [Vendetta Mark], gain [Book of Vengeance [Sinclair]] equal to the amount consumed

#### Pasywka bojowa: The Middle Never Forgets

*od ulepszenia 4; posiadane 3× Envy*

When hit by an enemy, inflict 5 [Vendetta Mark] against the attacker(or Part) (once per turn)  
  
When another ally is hit by an enemy, inflict 2 [Vendetta Mark] against the attacker(or Part) (once per turn per Identity)  
- If the said ally is from the Middle, inflict 3 additional [Vendetta Mark]  
  
Attack End with Base Attack Skills or Counter Skills, consume all [Vendetta Mark] on the target  
- Every time the target consumes [Vendetta Mark], gain [Book of Vengeance [Sinclair]] equal to the amount consumed

#### Pasywka wsparcia: We've Got Your Back

*od ulepszenia 3; posiadane 5× Envy*

Combat Start: 1 ally with the least current HP percentage gains 2 [Defense Level Up]

#### Pasywka wsparcia: We've Got Your Back

*od ulepszenia 4; posiadane 5× Envy*

Combat Start: 1 ally with the least current HP percentage gains 2 [Defense Level Up]  
- If the said ally is from the Middle, also gain 2 [Offense Level Up]

#### Kwestie

- **Identity Acquisition:** We crossed off everyone on the list for today, and... Alright, time to tell Big Brother we’re all set to chase down those hair coupon thieves.
- **Morning Greeting:** Uh-huh. Good morning to you, too. ... Hey, just a heads-up, apparently the Great Sister's coming down to join us during mealtime. ... Don't freak out, I'll be right there with you for the prep.
- **Afternoon Greeting:** Sorry, I won't be joining for lunch today. Gotta start getting ready to head east.
- **Evening Greeting:** All good? Phew... it's sundown already, huh. Looks like the Young Brother's gone out to check on our 'businesses', and... we're... hm. Let's start by taking care of some easier targets in the Book. We'll have to clear our schedule if we want to keep up with the Big Brother.
- **Chatter #1:** It's one of those Restructuring Days at H Corp. soon, isn't it? That'll get all the vermin hiding in the Backstreets maze to come out crawling... Disgusting fugitives of the Book of Vengeance, wastes of paper... Let's take this chance to clear out the trash.
- **Chatter #2:** Normally, this would fall under our eastern family's jurisdiction, but... our Big Brother was dead set on personally handling this specific case.
- **Chatter #3:** Looks like... some District 8 family's Vengeance list has been added to our own. Right, so we take care of these guys, and they'll overlook us starting a ruckus in the east, huh. What was that saying again? We scratch their backs, and they scratch ours, yeah.
- **Post-Uptie Chat 1:** You're making things hard for both of us. Why don't you just accept your punishment instead of fighting back and making a mess? You know that once your name's in the book, the Middle'll stop at nothing to track you down wherever you go, right?
- **Post-Uptie Chat 2:** They're really doing us a solid by letting these one or two favors pay for our Big Brother's request. Awfully generous of them. We should gift them some expensive Boluses as thanks, at least...
- **Idle:** ... Would you like some recommendations on places to visit in District 8, Big Bro?
- **Uptying:** Aha... Yeah, yeah. Pipe down, one at a time. Where's Big Brother headed to again?
- **Deployment:** You can count on me to guide your way through H Corp. and District 8.
- **Stage Entry:** Let's take care of one Vengeance at a time.
- **Viewed in Battle:** Who meddles in our business?
- **Commencing Attack:** I'll pummel them to dust.
- **Enemy Stagger:** Don't resist.
- **Staggered:** You... little... shit!
- **Enemy Killed:** ... Nice, now I can cross that off the book.
- **Death:** Heh... heh. Killing me won't clear your name off the book.
- **Check Passed:** I am glad you found my guidance helpful, Big Bro.
- **Check Failed:** ... Why don't we just break this thing in half?
- **Victory Cry:** We finally had our vengeance, but many of the family died in the process. Even those that I shared a meal with just a few hours ago... I'll... avenge you, I swear I will.
- **Extra Conditions Fulfilled:** Big Brother gave us some tortoise Boluses as a reward for a job well done. Here's some info for the Brothers and Sisters who've never been to District 8 before—these things are pretty darn rare. So consider yourselves lucky.
- **Defeat Wail:** ... I don't care that we failed. It's my failure, not the Middle's. And the Middle always pays its debts.

### 000 The Thumb East Soldato II — Sinclair
Season 6: Zàng Huā Yín

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 6: Zàng Huā Yín                                    |
| HP                        | 79 (+2,96 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×0,5 (Endure), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | The Fingers, Soldato II, The Thumb                        |
| Słowa kluczowe            | Burn, Tremor                                              |
| Data aktualizacji         | 20250619                                                  |

#### Umiejętność 1 (×3): Adherence to Propriety.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Pierce |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lust   | Pierce |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict 1 [Tremor]

*Od ulepszenia 2:* [On Use] Coin Power +1 for every 6 ([Burn] + [Tremor]) on target (max 2)  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict 1 [Tremor]

*Od ulepszenia 4:* [On Use] Coin Power +1 for every 6 ([Burn] + [Tremor]) on target (max 2)  
[On Use] If target has 'Unique Tremor' as [Tremor], Clash Power +1  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict 1 [Tremor]

#### Umiejętność 2 (×2): Respect the Thumb.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Sloth  | Pierce |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] If target has 6+ ([Burn] + [Tremor]), Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Tremor]  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] If target has 6+ [Tremor], trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 2:* [On Use] Coin Power +1 for every 6 ([Burn] + [Tremor]) on target (max 2)  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] If target has 10+ [Tremor - Scorch], inflict +1 [Burn] Count  
Moneta 2: [On Hit] If target has 6+ [Tremor], trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] Coin Power +1 for every 6 ([Burn] + [Tremor]) on target (max 2)  
[On Use] Deal +10% damage for every 4 ([Burn] + [Tremor]) on target (max 30%)  
[On Use] If target has 10+ 'Unique Tremor', Base Power +2  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] If target has 10+ [Tremor - Scorch], inflict +2 [Burn] Count  
Moneta 2: [On Hit] If target has 6+ [Tremor], trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Umiejętność 3 (×1): Thruster Compression

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Wrath  | Slash |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* [On Use] Coin Power +1 for every 8 ([Burn] + [Tremor]) on target (max 2)  
[On Use] At 3+ [Scorch Propellant Ammo], Base Power +1  
Moneta 1: Spend 1 [Scorch Propellant Ammo]  
Moneta 1: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +20% damage  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Inflict +2 [Burn] Count  
Moneta 1: [On Hit] Trigger [Amplitude Conversion] into [Tremor - Scorch]  
Moneta 2: Spend 1 [Scorch Propellant Ammo]  
Moneta 2: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +20% damage  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict 3 [Burn]  
Moneta 3: Spend 1 [Scorch Propellant Ammo]  
Moneta 3: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +20% damage  
Moneta 3: [On Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] Inflict 4 [Burn]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit spent [Scorch Propellant Ammo], trigger [Tremor Burst]; then, reduce the target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] Coin Power +1 for every 8 ([Burn] + [Tremor]) on target (max 2)  
[On Use] At 3+ [Scorch Propellant Ammo], Base Power +3, deal +30% damage, and convert the Coins to [Unbreakable Coin]s  
Moneta 1: Spend 1 [Scorch Propellant Ammo]  
Moneta 1: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +25% damage  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Inflict +3 [Burn] Count  
Moneta 1: [On Hit] Trigger [Amplitude Conversion] into [Tremor - Scorch]  
Moneta 2: Spend 1 [Scorch Propellant Ammo]  
Moneta 2: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +25% damage  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict 3 [Burn]  
Moneta 3: Spend 1 [Scorch Propellant Ammo]  
Moneta 3: If this unit spent [Scorch Propellant Ammo] due to this Coin's effect, deal +25% damage  
Moneta 3: [On Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] Inflict 4 [Burn]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit spent [Scorch Propellant Ammo], trigger [Tremor Burst]; then, reduce the target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this Skill spent 3 [Scorch Propellant Ammo], trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Obrona: Ferrous Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |
|          4 | Pride   | obrona: blok |          9 |         +6 |      1 |           +3 |    1 |

*Od ulepszenia 1:* Inflict 1 [Tremor] against the Attacker when hit as long as this unit has remaining Shield (3 times per turn)

*Od ulepszenia 4:* Inflict 2 [Tremor] against the Attacker when hit as long as this unit has remaining Shield (4 times per turn)

#### Pasywka bojowa: Bayonets

*od ulepszenia 2*

Always Active: begin Encounters with 15 [Scorch Propellant Ammo]  
  
If this unit spent [Scorch Propellant Ammo] with Skills or Passives, gain [Damage Up] equal to the amount spent next turn (max 3)  
  
When flipping a Coin that spends [Scorch Propellant Ammo]: while not having [Scorch Propellant Ammo] does not cancel this unit's attacks, the Coin's On Hit "inflict [Burn]" and "inflict [Burn] Count" effects do not activate

#### Pasywka bojowa: Ammunition Tribute

*od ulepszenia 2; rezonans 3× Pride*

When the 1 ally Identity with the earliest Deployment order among those using [Ammo] finishes their attack, if their current [Ammo] count is fewer than half (rounded up), spend [Scorch Propellant Ammo] on self equal to the total [Ammo] count the affected unit spent and supply them with the same amount of [Ammo] as [Scorch Propellant Ammo] this unit just spent. (can spend up to 3 ammunition) (once per Encounter)  
  
- If the [Ammo] receiving Identity is a Thumb Identity of a higher rank, supply 1 additional [Ammo] they use  
- If the [Ammo] receiving Identity has separate values for Potency and Count, they will be supplied at random.  
- If either Potency or Count is maxed out, supply whichever is not maxed.

#### Pasywka bojowa: Bayonets

*od ulepszenia 3*

Always Active: begin Encounters with 15 [Scorch Propellant Ammo]  
  
If this unit spent [Scorch Propellant Ammo] with Skills or Passives, gain [Damage Up] equal to the amount spent next turn (max 3)  
  
When flipping a Coin that spends [Scorch Propellant Ammo]: while not having [Scorch Propellant Ammo] does not cancel this unit's attacks, the Coin's On Hit "inflict [Burn]" and "inflict [Burn] Count" effects do not activate

#### Pasywka bojowa: Ammunition Tribute

*od ulepszenia 3; rezonans 3× Pride*

When the 1 ally Identity with the earliest Deployment order among those using [Ammo] finishes their attack, if their current [Ammo] count is fewer than half (rounded up), spend [Scorch Propellant Ammo] on self equal to the total [Ammo] count the affected unit spent and supply them with the same amount of [Ammo] as [Scorch Propellant Ammo] this unit just spent. (can spend up to 3 ammunition) (once per Encounter)  
  
- If the [Ammo] receiving Identity is a Thumb Identity of a higher rank, supply 1 additional [Ammo] they use  
- If the [Ammo] receiving Identity has separate values for Potency and Count, they will be supplied at random.  
- If either Potency or Count is maxed out, supply whichever is not maxed.

#### Pasywka bojowa: Bayonets

*od ulepszenia 4*

Always Active: begin Encounters with 15 [Scorch Propellant Ammo]  
  
If this unit spent [Scorch Propellant Ammo] with Skills or Passives, gain [Damage Up] equal to the amount spent next turn (max 3)  
  
When flipping a Coin that spends [Scorch Propellant Ammo]: while not having [Scorch Propellant Ammo] does not cancel this unit's attacks, the Coin's On Hit "inflict [Burn]" and "inflict [Burn] Count" effects do not activate

#### Pasywka bojowa: Ammunition Tribute

*od ulepszenia 4; rezonans 3× Pride*

When the 1 ally Identity with the earliest Deployment order among those using [Ammo] finishes their attack, if their current [Ammo] count is fewer than half (rounded up), spend [Scorch Propellant Ammo] on self equal to the total [Ammo] count the affected unit spent and supply them with the same amount of [Ammo] as [Scorch Propellant Ammo] this unit just spent. (can spend up to 5 ammunition) (once per Encounter)  
  
- If the [Ammo] receiving Identity is a Thumb Identity of a higher rank, supply 1 additional [Ammo] they use  
- If the [Ammo] receiving Identity has separate values for Potency and Count, they will be supplied at random.  
- If either Potency or Count is maxed out, supply whichever is not maxed.

#### Pasywka wsparcia: Reloader

*od ulepszenia 3; rezonans 4× Pride*

When the 1 ally Identity with the earliest Deployment order among those using [Ammo] finishes their attack, if their current [Ammo] count is fewer than half (rounded up), regain half of the maximum [Ammo] capacity (rounded up; once per Encounter; max [Ammo] regained: 5)  
  
- If the [Ammo] receiving Identity has separate values for Potency and Count, they will gain them at random  
- If either Potency or Count of [Ammo] is maxed out, gain whichever is not maxed  
- This effect does not activate if there are no Identities that use [Ammo]

#### Kwestie

- **Identity Acquisition:** I listen carefully to every order I'm given. I... just look to the ground to not risk staring at my superiors straight in their eyes.
- **Morning Greeting:** ... Sun's up. Time to collect some protection fees. If I don't get right on it, my superiors might be compelled to act, and that's... well, I wouldn't deserve to be a member of The Thumb if I let that happen.
- **Afternoon Greeting:** Lunch is still a while away for me. Soldato Terzo and Quarto, my superiors, have to finish eating their meals first before I eat dinner.
- **Evening Greeting:** I usually study other Syndicates at night, trying to learn more about companies and organizations' internal structure to gauge their hierarchy. I have to... try my best to uphold the perfect manners and etiquette.
- **Chatter #1:** Hm. I think I can leave the ammo-cleaning job for the Soldato Primo juniors. I'm a Soldato Secondo, you know...? It's about time I moved away from ammo cleaning duty to something more important, like ammo carrying duty for the esteemed Capos.
- **Chatter #2:** It's important to learn how to think before we speak. Treating punished tongues or jaws can get pretty expensive. Well... sure, replacing them with prosthetics can be a lot cheaper. I don't like it, though...
- **Chatter #3:** ... Anyone in The Thumb has to know how to wield bayonets. Nothing like the sharp blade and the hard stock of a rifle in situations when we can't use ammunition. It's also something The Thumb's eastern branch specializes in, in combination with the usage of propellant rounds... so we're pretty good at it.
- **Post-Uptie Chat 1:** The Thumb is very gentlemanly. We don't subscribe to the patternless Prescripts, vicious philosophies on art, or a sense of brotherhood that's more akin to chains. There's nothing difficult about what we do, right? It's just a recognition of the accomplishments, and giving them the respect they deserve.
- **Post-Uptie Chat 2:** Primo, Secondo, Terzo, Quarto. Even within the same ranks there exists distinctly tiered subdivisions. It's those details that allow us to be more... gentlemanly and courteous toward anyone we come across.
- **Idle:** ... Speaking thoughtlessly is a good way to display bad manners. Even by accident.
- **Uptying:** Daring to breathe when you haven't even followed the underboss's command? Now that's quite discourteous.
- **Deployment:** I will await your next command at this spot.
- **Stage Entry:** As you command.
- **Viewed in Battle:** Progressing through the mission as commanded.
- **Commencing Attack:** I will follow your command.
- **Enemy Stagger:** We all have our lots...
- **Staggered:** So, in this life dedicated to propriety...
- **Enemy Killed:** ... there's no need for sympathy, mutual or otherwise.
- **Death:** I don't think I was discourteous...
- **Check Passed:** Mission completed as ordered.
- **Check Failed:** ... I failed to complete my duties. This is but a punishment I deserve.
- **Victory Cry:** That wasn't perfect, but I completed every one of your orders! I hope... you like it.
- **Extra Conditions Fulfilled:** I am honored to report that we have achieved a most perfect victory! All credits go to my superiors, including the manager.
- **Defeat Wail:** I won't blame anyone else or make excuses. ... I must pay for my inadequacies.

### 000 Heishou Pack - You Branch — Sinclair
Season 6: Zàng Huā Yín [Spring Cultivation]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 6: Zàng Huā Yín [Spring Cultivation]               |
| HP                        | 75 (+2,5 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom −4                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | Heishou Pack, Heishou Pack - You Branch, H Corp.          |
| Słowa kluczowe            | Rupture, Burn                                             |
| Data aktualizacji         | 20250828                                                  |

#### Umiejętność 1 (×3): Oh, Let the Smell of Burning Blood...

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Slash |          2 |         +2 |      3 |           +1 |    1 |
|          3 | Lust   | Slash |          2 |         +3 |      3 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict +1 [Burn] Count

*Od ulepszenia 2:* [On Use] If target has 6+ ([Burn] + [Rupture]), Coin Power +1  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict +1 [Burn] Count

*Od ulepszenia 4:* [On Use] If target has 6+ ([Burn] + [Rupture]), Coin Power +1  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [Heads Hit] Inflict 1 [Burn]  
Moneta 3: [On Hit] Inflict +1 [Burn] Count  
Moneta 3: [Heads Hit] Inflict +1 [Rupture] Count

#### Umiejętność 2 (×2): ... Fuel My Rampage.

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Slash |          3 |         +3 |      3 |           +2 |    1 |
|          3 | Glut.  | Slash |          3 |         +4 |      3 |           +2 |    1 |
|          4 | Glut.  | Slash |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Burn]  
Moneta 3: [Heads Hit] If this unit has [Bloodflame [血炎]], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)

*Od ulepszenia 2:* [On Use] If target has 6+ ([Burn] + [Rupture]), Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Burn]  
Moneta 3: [Heads Hit] If this unit has [Bloodflame [血炎]], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)

*Od ulepszenia 4:* [On Use] If target has 6+ ([Burn] + [Rupture]), Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 1: [Heads Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 1 [Burn]  
Moneta 2: [Heads Hit] Inflict +1 [Rupture] Count  
Moneta 3: [Heads Hit] If this unit has [Bloodflame [血炎]], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)  
Moneta 3: [Heads Hit] Deal (10% of this Coin's final damage) bonus Wrath damage

#### Umiejętność 3 (×1): Bloodflame Massacre [血炎亂舞]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          3 |         +3 |      4 |           +3 |    3 |
|          4 | Wrath  | Slash |          4 |         +3 |      4 |           +3 |    3 |

*Od ulepszenia 3:* [Unfocused Volley]  
[Combat Start] If this unit has [Bloodflame [血炎]], or if this unit has less than 50% HP, convert all Coins to [Unbreakable Coin]  
[On Use] Gain 1 [Bloodflame [血炎]]  
[On Use] If target has 6+ ([Burn] + [Rupture]), Coin Power +1  
[Clash Lose] Apply 2 [Burn] to target and self  
Moneta 2: [On Hit] Inflict +1 [Burn] Count  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count  
Moneta 3: [On Hit] Inflict 1 [Burn]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 4: [On Hit] Inflict 2 [Burn]  
Moneta 4: [On Hit] Inflict 2 [Rupture]

*Od ulepszenia 4:* [Unfocused Volley]  
Deal +1% damage for every 2% (missing HP percentage on target + missing HP percentage on self) (max 50%)  
[Combat Start] If this unit has [Bloodflame [血炎]], or if this unit has less than 50% HP, convert all Coins to [Unbreakable Coin]  
[On Use] Gain 1 [Bloodflame [血炎]]  
[On Use] Coin Power +1 for every 6 ([Burn] + [Rupture]) on target (max 2)  
[On Use] Clash Power +1 for every 20% missing HP on self (max 2)  
[Clash Lose] Apply 2 [Burn] to target and self  
Moneta 2: [On Hit] Inflict +1 [Burn] Count  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count  
Moneta 3: [On Hit] Inflict 1 [Burn]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [Heads Hit] Deal (10% of this Coin's final damage) bonus Gluttony damage  
Moneta 4: [On Hit] Inflict 2 [Burn]  
Moneta 4: [On Hit] Inflict 2 [Rupture]  
Moneta 4: [Heads Hit] Deal (20% of this Coin's final damage) bonus Gluttony damage against all targets

#### Obrona: Rooster's Deathstrike [鷄窮則殺]

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Glut.  | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Clashable Counter]  
[On Use] Gain 3 [Bloodflame [血炎]] next turn  
[On Use] If this unit has [Bloodflame [血炎]], Coin Power +1  
[Clash Lose] Apply 2 [Burn] to target and self  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 1 [Burn]

*Od ulepszenia 4:* [Clashable Counter]  
[On Use] Gain 3 [Bloodflame [血炎]] next turn  
[On Use] If target has 10+ ([Burn] + [Rupture]), Base Power +1  
[On Use] If this unit has [Bloodflame [血炎]], Coin Power +1  
[On Use] This Skill deals +1% damage for every 3% HP this unit cumulatively lost in this Encounter (max 30%)  
[Clash Lose] Apply 2 [Burn] to target and self  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 1 [Burn]

#### Pasywka bojowa: Gamefowl [鬪鷄]

*od ulepszenia 1*

When activating [Exalted Command], The Lord of Hongyuan Hong Lu gains the following effect as the [Heishou Bolus Contamination [黑獣丸染]] effect:  
- When using a Skill to inflict [Rupture] Potency or Count, inflict 1 [Burn] (3 times per turn)  
  
Cannot be Staggered or fall below 1 HP due to [Burn] damage.  
  
Gain 3 [Bloodflame [血炎]] in the same turn it Substitutes or Returns in.

#### Pasywka bojowa: Gamefowl [鬪鷄]

*od ulepszenia 2*

When activating [Exalted Command], The Lord of Hongyuan Hong Lu gains the following effect as the [Heishou Bolus Contamination [黑獣丸染]] effect:  
- When using a Skill to inflict [Rupture] Potency or Count, inflict 1 [Burn] (3 times per turn)  
  
Cannot be Staggered or fall below 1 HP due to [Burn] damage.  
  
Gain 3 [Bloodflame [血炎]] in the same turn it Substitutes or Returns in.

#### Pasywka bojowa: Let's Get Battle-drunk

*od ulepszenia 2; posiadane 3× Wrath, posiadane 3× Glut.*

On Hit against targets that have 7+ [Rupture], (highest Reson. x 15)% chance to inflict 1 [Burn] (4 times per turn)  
  
Combat End: If this unit has [Burn], gain 1 [Bloodflame [血炎]], 1 [Wrath DMG Up], and 1 [Gluttony DMG Up] at the next Turn Start  
  
Combat Start: Gain 1 [Offense Level Up] and [Defense Level Up] for every 20% missing HP on self (max 3)

#### Pasywka wsparcia: Bloodflame Blade [血炎刀]

*od ulepszenia 3; posiadane 3× Wrath, posiadane 3× Glut.*

When an ally with the fastest Speed inflicts [Burn] or [Rupture] Potency with their Skills, inflict 1 [Burn] and [Rupture] Potency (once per turn)

#### Kwestie

- **Identity Acquisition:** The lord has finally permitted the roosters to crow. The time to exterminate the vermin infesting Hongyuan... has come.
- **Morning Greeting:** It's so boring to just sit on a perch and doze off... I hope the new lord calls upon us roosters soon.
- **Afternoon Greeting:** Lunch...? I've got to let off some of this steam first. If I'm not getting sent on a mission today, I'm gonna have to go beat up—I mean, spar with a fellow rooster.
- **Evening Greeting:** Leave it to roosters to count the night(使鷄司夜). The sun's set, but if you don't mind the whole world finding out about the deed, why don't you leave it to us roosters instead of snakes or rabbits?
- **Chatter #1:** From the moment we were infused with the You Boluses, the roosters are cursed with an endless hunger for battle. To find a field of war where blood rains and embers rise, to spread and thrash our wings there! ... And that became our only joy in life.
- **Chatter #2:** Each one of the twelve branches of the Heishou inspire fear in people for different reasons, but most of the average citizenry that're not involved with Hongyuan's politics fear us roosters the most. That's because the sight of our branch walking down the main street in serried ranks usually implies that... an all-out war's about to break out somewhere.
- **Chatter #3:** Once the mission begins, we'll jump and peck at every little thing, every brief passing shadow. So... keep your distance, huh? Unless you're one of us, I won't have the wherewithal to tell whether I'm ripping up an enemy or a friend.
- **Post-Uptie Chat 1:** You think jumping around all over the place makes me look clownish? I don't care. I don't care as long as I get to cut more of 'em down, as long as I get to enjoy the slaughter a little more... I cut, I cut, I cut, and I cut... that's all there is to it.
- **Post-Uptie Chat 2:** Xueyan(Bloodflame) Blade, ironically enough, doesn't have a long blade. Instead, there's a special H Corp. oil flowing inside—the kind of oil that sparks into flames from the friction of this weapon hitting blood.
- **Idle:** ... We're alert even in sleep, so rest easy.
- **Uptying:** There's nothing unfair about the way you're going out. It's not bad luck or the lord's disfavor that killed you here today. It's your weakness.
- **Deployment:** The lord has given us feed...
- **Stage Entry:** From the perch to the battlefield.
- **Viewed in Battle:** ... Stop gawking around like a chicken in a battlefield. A rooster with a particularly violent streak might just peck you to death.
- **Commencing Attack:** Spread my wings, and bore them with my talons.
- **Enemy Stagger:** You're cornered. Nowhere to go.
- **Staggered:** ... **spits**
- **Enemy Killed:** ... Dead. Where to next...
- **Death:** I wanted to see the sun rise... over this battlefield...
- **Check Passed:** ... That ended even before I had the chance to heat up.
- **Check Failed:** I must've been too drunk on the heat of battle...
- **Victory Cry:** This isn't enough. This isn't enough to achieve my lord's goals. I gotta be wilder, hotter, and puff my feathers up.
- **Extra Conditions Fulfilled:** A family has been reduced to ash(家門一消). Just give us roosters feed... and we'll make sure the sand circle's picked clean of any vermin. Now that you've seen how useful the roosters can be, my lord, command us to our next battlefield, so that we may spread our wings there.
- **Defeat Wail:** My talons may break... my wings may burn... and my flesh may tear, but... I need to fight... more...! More...! Nngh...

### 000 The House of Spiders: The Pinky Apprentice — Sinclair
Season 7: Kumo no ito · oti on akA

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 7: Kumo no ito · oti on akA                        |
| HP                        | 66 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom −2                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35%                                                 |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | The House of Spiders                                      |
| Słowa kluczowe            | Poise, Bleed                                              |
| Data aktualizacji         | 20260205                                                  |

#### Umiejętność 1 (×3): Chainstrike [連擊]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Slash |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Gloom  | Slash |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count

*Od ulepszenia 2:* [On Use] Gain +3 [Poise] Count  
[On Use] At 6+ [Poise], Coin Power +1  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 2: [On Hit] Gain 1 [Haste] next turn (once per turn)

*Od ulepszenia 4:* [On Use] Gain +3 [Poise] Count  
[On Use] Coin Power +1 for every 6 [Poise] on self (max 2)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Gain 1 [Haste] next turn (once per turn)  
Moneta 2: [On Crit - Heads Hit] Gain 1 [Haste] next turn (once per turn)

#### Umiejętność 2 (×2): Nameless Slash [無名斬]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          5 |         +5 |      2 |           +3 |    3 |
|          3 | Pride  | Slash |          6 |         +5 |      2 |           +3 |    3 |

*Od ulepszenia 1:* [Unfocused Volley]  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: Deal +10% damage on Critical Hit  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* [Unfocused Volley]  
[On Use] At 6+ [Poise], Base Power +1  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: Deal +10% damage on Critical Hit  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Crit - Heads Hit] Reuse this Coin (once per Skill)

*Od ulepszenia 4:* [Unfocused Volley]  
[On Use] Base Power +1 for every 6 [Poise] on self (max 2)  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: Deal +10% damage on Critical Hit  
Moneta 2: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Crit - Heads Hit] Reuse this Coin (once per Skill)  
Moneta 2: [Reuse - Heads Hit] At 10+ [Moonlit Azure Blade], Reuse this Coin (once per Skill)

#### Umiejętność 3 (×1): Fallstar Slayer [落星一殺]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          6 |        +12 |      1 |           +5 |    1 |
|          4 | Wrath  | Slash |          8 |        +14 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)  
[On Use] At 20 [Moonlit Azure Blade], convert all Coins of this Skill into [Unbreakable Coin]s  
[On Use] Coin Power +1 for every 4 [Poise] on self (max 3)  
[On Use] Base Power +1 for every 4 [Moonlit Azure Blade] on self (max 3)  
[On Use] Gain 5 [Poise]  
  
[Before Attack] Atk Weight +1 for every 10 [Moonlit Azure Blade] on self (max 2)  
[Attack End] Consume 7 [Moonlit Azure Blade] for every Atk Weight gained due to this Skill's effect  
Moneta 1: Deal +50% damage on Critical Hit  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 1: [On Crit - Heads Hit] Deal (25% of this Coin's final damage) Slash damage

*Od ulepszenia 4:* Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)  
[On Use] At 20 [Moonlit Azure Blade], convert all Coins of this Skill into [Unbreakable Coin]s  
[On Use] Coin Power +1 for every 4 [Poise] on self (max 5)  
[On Use] Base Power +1 for every 4 [Moonlit Azure Blade] on self (max 5)  
[On Use] Gain 7 [Poise]  
  
[Before Attack] Atk Weight +1 for every 10 [Moonlit Azure Blade] on self (max 2)  
[Attack End] Consume 5 [Moonlit Azure Blade] for every Atk Weight gained due to this Skill's effect  
Moneta 1: Deal +70% damage on Critical Hit  
Moneta 1: [On Hit] Inflict 5 [Bleed]  
Moneta 1: [On Crit - Heads Hit] Deal (25% of this Coin's final damage) Slash damage

#### Obrona: Defend [守]

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |         +8 |      1 |           +2 |    1 |
|          4 | Pride   | obrona: blok |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
Turn Start: At 25+ [Poise], change this Skill to 'Swerve'  
  
[Combat Start] Gain 6 [Poise] (once per turn)  
[Combat Start] Gain +1 [Poise] Count (once per turn)  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
Turn Start: At 25+ [Poise], change this Skill to 'Swerve'  
  
[Combat Start] Gain 8 [Poise] (once per turn)  
[Combat Start] Gain +2 [Poise] Count (once per turn)  
Moneta 1: [Unbreakable Coin]

#### Obrona: Swerve [回]

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pride   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain Shield equal to [Moonlit Azure Blade] Stack (once per turn)  
[Combat Start] Gain +4 [Poise] Count (once per turn)

*Od ulepszenia 4:* [Combat Start] Gain Shield equal to [Moonlit Azure Blade] Stack (once per turn)  
[Combat Start] Gain +4 [Poise] Count (once per turn)  
[On Evade] Gain 1 [Crit DMG Up] next turn (max 2 times per turn)

#### Pasywka bojowa: Singular Focus of the Mind

*od ulepszenia 1*

Turn End: Any excess [Poise] Potency gained past 25 will be converted to [Moonlit Azure Blade] (max 15)  
  
Combat Start: If this unit did not equip Attack Skills (including E.G.O Skills) this turn, heal 5 SP and gain 1 [Slash Power Up] next turn

#### Pasywka bojowa: Singular Focus of the Mind

*od ulepszenia 2*

Turn End: Any excess [Poise] Potency gained past 25 will be converted to [Moonlit Azure Blade] (max 15)  
  
Combat Start: If this unit did not equip Attack Skills (including E.G.O Skills) this turn, heal 5 SP and gain 1 [Slash Power Up] next turn

#### Pasywka bojowa: The Orthodox Blade [整劍]

*od ulepszenia 2; rezonans 2× Pride*

Combat Start: Gain ((Pride Reson. / 2) + 1) [Poise] (max 4, rounded down)  
  
Combat End: At 20+ [Poise], gain +1 [Poise] Count

#### Pasywka wsparcia: Tranquility [靜念]

*od ulepszenia 3; rezonans 2× Pride*

The ally with the fastest Speed heals 5 SP and gains 5 Shield when starting combat with a Defense Skill equipped

#### Kwestie

- **Identity Acquisition:** This lowly self of mine is yet to deserve the name of a Star. Until such a time arrives that I might inherit the title, I shall continue to be of service to my master and hone myself without end.
- **Morning Greeting:** The day has dawned—I must pay my morning respects to master. Though I may find no welcome there, to hear my master groan so in constant torment, doomed to never know the reprieve of peaceful sleep, is... Yes, I must act as Ren (仁)—the Virtue of Humanity—dictates.
- **Afternoon Greeting:** Once again, half the day has already slipped away. My humble self grows restless with such squandering of time, for it calls to mind the impending end of my existence. And yet... Whenever I witness the disorder and havoc those others raise, I find myself musing upon the merits of idleness.
- **Evening Greeting:** As my master expects naught from my insignificant self... I must polish my blade through the dark of the night and persistently sharpen the form of my body so I may endure the dullness of todays and the emptiness of morrows.
- **Chatter #1:** The child of the Thumb... appears to have been brutally manhandled by the Nursefather yet again. While it is indeed of great import to instruct one's apprentice with a stern hand, this lack of restraint hardly conforms to Li (禮)—the Virtue of Propriety. I see the child, though thrashed and beaten down into the dust, dutifully bring the Nursefather a fresh round of liquor...
- **Chatter #2:** Keep silent for a moment, if you would. On a day such as this, with no duty calling my humble self beyond the House, there is a certain someone I must be wary of. Let us tread lightly here... Huh? You stayed put at the House of Spiders all day? Okay, then didya check out *The Cloudburst Blade* I told ya about? Hey, wait! Where are you going?!
- **Chatter #3:** The depths of man's heart is indeed beyond fathoming. The hand that now pats the head of his apprentice—is it a gesture given out of sincere affection, or merely an act performed at the behest of the Prescript?
- **Post-Uptie Chat 1:** Though this blade of mine may impeccably mimic that of the one who came before me... they say the one true apprentice of the House had a prowess that my humble self cannot ever hope to match. What kind of warrior that one was, I have but my imagination to rely upon. And so my lowly self brandishes this blade in training, forever simulating, approaching the height to which I aspire.
- **Post-Uptie Chat 2:** The Nursefathers of the House of Spiders each receive a task of their own from the upper echelons of the Fingers, and their apprentices, in turn, either assist them with it or are given separate charges. Yet... they say the one who came before me used to complete all of those tasks single-handedly. To house within one's self the teachings and trials that embody each Nursefather's art of battle—the road toward such a realm seems unimaginably taxing.
- **Idle:** I do not well understand these other Nursefathers... But at times, I find myself stricken... with envy. Whether it be affection or resentment, such attentiveness to one's apprentice evinces a degree of care.
- **Uptying:** A rare assignment my master has bestowed upon me. I shall treasure this chance, so as not to cast shame upon the Moonlit Azure Blade (月下靑刀) my master has imparted unto me.
- **Deployment:** A summons? Then I shall gladly answer it.
- **Stage Entry:** ... At long last.
- **Viewed in Battle:** A single straight stroke to fell them all...!
- **Commencing Attack:** Permit me to demonstrate.
- **Enemy Stagger:** One mustn't submit so easily.
- **Staggered:** Hngh...!
- **Enemy Killed:** Another step closer to that singular Way of the Blade.
- **Death:** A life so fleeting, a death meant to be... But this failure to inherit the name of a Star... is my woeful regret.
- **Check Passed:** Such trifling matters does my master entrust me with...
- **Check Failed:** No outcome is without reason... This must be why I am yet unworthy of standing as one of The Pinky.
- **Victory Cry:** My endeavors were rather... wanting, but I shall not be dismayed. Though I may fail to inherit the name of a Star in this life, following in my master's footsteps shall sharpen and temper this insignificant self of mine.
- **Extra Conditions Fulfilled:** How did you find the demonstration? My humble self is inclined to believe that I have gained something of value. Should I return bearing the heads of these fallen foes... Then perhaps, this time, my master might speak of the name Dihui Star... and how I am growing to deserve it.
- **Defeat Wail:** It seems my lowly self's usefulness... has run its course here. This sword of mine is still soft and dull—unable to safeguard the fragile, delicate master I serve, nor attain the uttermost height of the Way of the Blade. In the end, I have achieved nothing of worth...

### 000 Haute Couture:: The Crimson God of Le Rouge — Sinclair
Season 8: Punctum

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 8: Punctum                                         |
| HP                        | 77 (+2,9 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 3–6 / 4–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 55%                                                       |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Le Rouge, Sisyphe                                         |
| Słowa kluczowe            | Charge, Bleed                                             |
| Data aktualizacji         | 20261015                                                  |

#### Umiejętność 1 (×3): La Pulsion

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Pierce |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Glut.  | Pierce |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Glut.  | Pierce |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Target Fixed]  
[Duality]  
  
[On Use] Gain +5 [Pulsation] Count  
- If target is an ally, gain an additional +5 [Pulsation] Count  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects (2 times per turn):  
- Target heals 10% HP  
  · If target is a "Le Rouge" ally, consume 20% of its max HP and apply 2 [Power Up] instead  
- Target heals 10 SP  
  · If target is at max SP, apply +4 [Charge] Count instead

*Od ulepszenia 2:* [Target Fixed]  
[Duality]  
  
[On Use] Clash Power +1 for every 4 [Bleed] on target (max 2)  
[On Use] Gain +5 [Pulsation] Count  
- If target is an ally, gain an additional +5 [Pulsation] Count  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects (2 times per turn):  
- Target heals 10% HP  
  · If target is a "Le Rouge" ally, consume 20% of its max HP and apply 2 [Power Up] instead  
- Target heals 10 SP  
  · If target is at max SP, apply +4 [Charge] Count instead

*Od ulepszenia 4:* [Target Fixed]  
[Duality]  
  
[On Use] Gain +([Pulsation] Potency on self - 1) Atk Weight (max 2)  
- Prioritize "Le Rouge" allies as sub-targets; selected in ascending order of HP percentage  
  
[On Use] Clash Power +1 for every 4 [Bleed] on target (max 2)  
[On Use] Gain +5 [Pulsation] Count  
- If target is an ally, gain an additional +5 [Pulsation] Count  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects (2 times per turn):  
- Target heals (10 + [Pulsation] Potency on self)% HP (max 15%)  
  · If target is a "Le Rouge" ally, consume 20% of its max HP and apply 2 [Power Up] instead  
- Target heals (10 + [Pulsation] Potency on self) SP (max 15)  
  · If target is at max SP, apply +4 [Charge] Count instead

#### Umiejętność 2 (×2): L'Appétit

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Pierce |          4 |         +4 |      2 |           +2 |    1 |
|          3 | Wrath  | Pierce |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Target Fixed]  
[Duality]  
  
[On Use] Gain +3 [Pulsation] Count  
[On Use] If target is an ally, end Skill after activating Coin 1 effects  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects:  
- Apply 1 [Desperate Hunger]  
- If target is a [Charge ID], apply +4 [Charge] Count  
- If target is a "Le Rouge" ally, consume 10% of its max HP and apply 2 [Offense Level Up]  
Moneta 2: [On Hit] Inflict 3 [Bleed]

*Od ulepszenia 2:* [Target Fixed]  
[Duality]  
  
[On Use] Clash Power +1 for every 3 [Pulsation] Count on self (max 3)  
[On Use] Gain +3 [Pulsation] Count  
[On Use] If target is an ally, end Skill after activating Coin 1 effects  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects:  
- Apply 1 [Desperate Hunger]  
- If target is a [Charge ID], apply +4 [Charge] Count  
- If target is a "Le Rouge" ally, consume 10% of its max HP and apply 2 [Offense Level Up]  
Moneta 2: [On Hit] Inflict 3 [Bleed]

*Od ulepszenia 4:* [Target Fixed]  
[Duality]  
  
[On Use] Gain +1 Atk Weight for every 2 [Pulsation] Potency on self (max 2)  
- Prioritize "Le Rouge" allies as sub-targets; selected in descending order of HP percentage  
  
[On Use] Clash Power +1 for every 3 [Pulsation] Count on self (max 3)  
[On Use] Gain +3 [Pulsation] Count  
[On Use] If target is an ally, end Skill after activating Coin 1 effects  
Moneta 1: [Current Coin Attack End] If target is an ally, apply the following effects:  
- Apply 1 [Clash Power Up] and 1 [Desperate Hunger]  
- If target is a [Charge ID], apply +4 [Charge] Count  
- If target is a "Le Rouge" ally, consume 10% of its max HP and apply 2 [Offense Level Up]  
Moneta 2: [On Hit] Inflict 3 [Bleed]

#### Umiejętność 3 (×1): Le Baptême rouge

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          5 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Combat Start] Consume 15% of their max HP on 2 other allies and apply 3 [Offense Level Up]  
- Selected in descending order of current HP among allies that have 50%+ HP  
- "Le Rouge" allies:  
  · Prioritized regardless of their HP as long as they have 2+ HP  
  · Consume 25% HP instead of 15%; additionally apply 1 [Attack Power Up]  
  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
  
[On Use] When in [Uncontrollable Rampage] state, convert all Coins to [Unbreakable Coin]s  
- At 10+ [Pulsation] Count, consume up to 10 [Pulsation] Count to gain +2 Atk Weight and Coin Power +1  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: [On Hit] Inflict +3 [Bleed] Count

*Od ulepszenia 4:* [Combat Start] Consume 15% of their max HP on 2 other allies and apply 3 [Offense Level Up]  
- Selected in descending order of current HP among allies that have 50%+ HP  
- "Le Rouge" allies:  
  · Prioritized regardless of their HP as long as they have 2+ HP  
  · Consume 25% HP instead of 15%; additionally apply 1 [Attack Power Up]  
  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 2)  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
  
[On Use] When in [Uncontrollable Rampage] state, convert all Coins to [Unbreakable Coin]s  
- At 10+ [Pulsation] Count, consume up to 10 [Pulsation] Count to gain +2 Atk Weight and Coin Power +1  
[On Use] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 1: [On Hit] Gain 3 [Relentless Hunger]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Gain 3 [Relentless Hunger]  
Moneta 3: [On Hit] Inflict +3 [Bleed] Count  
Moneta 3: [On Hit] Gain 3 [Relentless Hunger]

#### Umiejętność 4 (×0): Je vous aide

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Pierce |          4 |         +5 |      1 |           +1 |    1 |
|          3 | Pride  | Pierce |          4 |         +6 |      1 |           +1 |    1 |
|          4 | Pride  | Pierce |          5 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Unclashable]  
This Skill does not trigger Defense Skills  
  
When in [Uncontrollable Rampage] state, deal +50% damage  
[On Use] Gain 5 [Relentless Hunger]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count

*Od ulepszenia 2:* [Unclashable]  
This Skill does not trigger Defense Skills  
  
When in [Uncontrollable Rampage] state, deal +50% damage  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 4)  
[On Use] Gain 5 [Relentless Hunger]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count

*Od ulepszenia 4:* [Unclashable]  
This Skill does not trigger Defense Skills  
  
When in [Uncontrollable Rampage] state, deal +50% damage  
Deal +5% damage for every 1% missing HP on target (max 100%)  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 4)  
[On Use] Gain 5 [Relentless Hunger]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [Lust Fragility] (once per turn)

#### Umiejętność 5 (×0): Je m'expulse

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Pierce |          3 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [Noble Dignity] exclusive Skill  
[On Use] Gain +3 [Pulsation] Count  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [L'Abject]

*Od ulepszenia 4:* [Noble Dignity] exclusive Skill  
[On Use] If target has 6+ [Bleed], Coin Power +1  
[On Use] Gain +3 [Pulsation] Count  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: [On Hit] Inflict 2 [L'Abject]

#### Umiejętność 6 (×0): Je m'abjecte

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Pierce |          4 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* [Noble Dignity] exclusive Skill  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
  
[Before Attack] Consume 15% of their max HP on 2 other allies  
- Prioritize "Le Rouge" allies; selected in descending order of current HP  
- Deal +15% damage for every ally whose HP was consumed  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 2 [L'Abject]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [L'Abject]  
- When in [Uncontrollable Rampage] state, inflict 2 [L'Abject] instead  
Moneta 3: [On Hit] Inflict 1 [Lust Fragility] (once per turn)

*Od ulepszenia 4:* [Noble Dignity] exclusive Skill  
[On Use] If target has 6+ [Bleed], Coin Power +1  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
  
[Before Attack] Consume 15% of their max HP on 2 other allies  
- Prioritize "Le Rouge" allies; selected in descending order of current HP  
- Deal +15% damage for every ally whose HP was consumed  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 2 [L'Abject]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [L'Abject]  
- When in [Uncontrollable Rampage] state, inflict 2 [L'Abject] instead  
Moneta 3: [On Hit] Inflict 1 [Lust Fragility] (once per turn)

#### Umiejętność 7 (×0): La Demande

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          5 |         +5 |      2 |           +3 |    1 |

*Od ulepszenia 3:* [Unclashable]  
[Noble Dignity] exclusive Skill  
This Skill does not trigger Defense Skills  
  
Deal +5% damage for every 3 [Bleed] on target (max 30%)  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Remove all [L'Abject] on target and inflict 1 [Lust Fragility] next turn (once per turn)

*Od ulepszenia 4:* [Unclashable]  
[Noble Dignity] exclusive Skill  
This Skill does not trigger Defense Skills  
  
Deal +5% damage for every 3 [Bleed] on target (max 30%)  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Remove all [L'Abject] on target and inflict 2 [Lust Fragility] next turn (once per turn)

#### Umiejętność 8 (×0): Le Manque-à-être

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Pierce |          7 |         +8 |      1 |           +3 |    1 |

*Od ulepszenia 3:* [Unclashable]  
[Target Fixed]  
[Duality]  
External effects cannot trigger this Skill to be Reused  
  
[On Use] Gain 5 [Bind] next turn  
Moneta 1: [Current Coin Attack End] Recover target from Stagger

*Od ulepszenia 4:* [Unclashable]  
[Target Fixed]  
[Duality]  
External effects cannot trigger this Skill to be Reused  
Moneta 1: [Current Coin Attack End] Recover target from Stagger  
Moneta 1: [Current Coin Attack End] Heal target equal to 15% of target's max HP

#### Umiejętność 9 (×0): La Voracité

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          5 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [Noble Dignity] exclusive Skill  
Turn Start: At 150 [Relentless Hunger], replace this Skill with "La Castration" (once per turn)  
  
[On Use] When in [Uncontrollable Rampage] state, convert all Coins to [Unbreakable Coin]s  
- At 10+ [Pulsation] Count, consume up to 10 [Pulsation] Count to gain +2 Atk Weight and Coin Power +1  
  
[Before Attack] Consume 15% of their max HP on 3 other allies  
- Prioritize "Le Rouge" allies; selected in descending order of current HP  
- Deal +10% damage for every ally whose HP was consumed  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 1: [On Hit] If it is the main target, inflict 1 additional [L'Abject] for every excess Atk Weight beyond the # of actual targets  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [On Hit] Activate [Bleed] on target once. Target loses 1 [Bleed] Count

*Od ulepszenia 4:* [Noble Dignity] exclusive Skill  
Turn Start: At 150 [Relentless Hunger], replace this Skill with "La Castration" (once per turn)  
  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 2)  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
  
[On Use] When in [Uncontrollable Rampage] state, convert all Coins to [Unbreakable Coin]s  
- At 10+ [Pulsation] Count, consume up to 10 [Pulsation] Count to gain +2 Atk Weight and Coin Power +1  
[On Use] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)  
  
[Before Attack] Consume 15% of their max HP on 3 other allies  
- Prioritize "Le Rouge" allies; selected in descending order of current HP  
- Deal +10% damage for every ally whose HP was consumed  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 1: [On Hit] If it is the main target, inflict 1 additional [L'Abject] for every excess Atk Weight beyond the # of actual targets  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [On Hit] Activate [Bleed] on target once. Target loses 1 [Bleed] Count

#### Umiejętność 10 (×0): La Castration

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          4 |         +3 |      5 |           +5 |    3 |

*Od ulepszenia 3:* [Noble Dignity] exclusive Skill  
[Before Use] At fewer than 150 [Relentless Hunger], replace this Skill with "La Voracité"  
  
[Combat Start] Consume HP on all other "Le Rouge" allies equal to 50% of their respective current HP to apply 3 [Uncontrollable Rampage] on them  
  
[On Use] Final Power +1 for every 4 [Bleed] on the main target (max 2)  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
[Attack End] Consume all [Relentless Hunger]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 1: [On Hit] If it is the main target, inflict 1 additional [L'Abject] for every excess Atk Weight beyond the # of actual targets  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [On Hit] Remove all [L'Abject] on target and inflict ([L'Abject] removed) [Lust Fragility] next turn (max 3)  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [On Hit] Activate [Bleed] on target once. Target loses 1 [Bleed] Count

*Od ulepszenia 4:* [Noble Dignity] exclusive Skill  
[Before Use] At fewer than 150 [Relentless Hunger], replace this Skill with "La Voracité"  
  
[Combat Start] Consume HP on all other "Le Rouge" allies equal to 50% of their respective current HP to apply 3 [Uncontrollable Rampage] on them  
  
[On Use] Final Power +1 for every 4 [Bleed] on the main target (max 2)  
[On Use] At 3+ [Pulsation] Potency, Coin Power +1  
[On Use] When in [Uncontrollable Rampage] state, Coin Power +1  
[On Use] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)  
  
[Attack End] Consume all [Relentless Hunger]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 1: [On Hit] If it is the main target, inflict 1 additional [L'Abject] for every excess Atk Weight beyond the # of actual targets  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [On Hit] Remove all [L'Abject] on target and inflict ([L'Abject] removed) [Lust Fragility] next turn (max 3)  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [Coin Start] Consume up to 15 [Pulsation] Count on self and deal +([Pulsation] Count consumed x 3)% damage  
Moneta 5: [On Hit] Activate [Bleed] on target once. Target loses 1 [Bleed] Count

#### Obrona: La Fuite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Lust    | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Combat Start] If this unit does not have [Uncontrollable Rampage], and is at fewer than 15 [Pulsation] Count, consume (15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15 (once per turn)  
  
[On Evade] Gain +2 [Pulsation] Count (2 times per turn)

*Od ulepszenia 4:* [Combat Start] If this unit does not have [Uncontrollable Rampage], and is at fewer than 15 [Pulsation] Count, consume (15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15 (once per turn)  
  
[On Evade] Gain +2 [Pulsation] Count (2 times per turn)

#### Obrona: La Garde

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: blok |          2 |         +7 |      1 |           +0 |    1 |

[Clashable Guard]  
This Skill counts as Assist Defense only for the unit that uses the Skill  
When the user is hit while using this Skill, Haute Couture::The Crimson God of Le Rouge Sinclair gains 2 [Relentless Hunger]  
  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 3)  
Moneta 1: [Unbreakable Coin]

#### Obrona: Le Trait unaire

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Lust   | obrona: kontra |          5 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 3:* [Clashable Counter]  
[Noble Dignity] exclusive Skill  
[Combat Start] If this unit does not have [Uncontrollable Rampage], and is at fewer than 15 [Pulsation] Count, consume (15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15 (once per turn)  
  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 2)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [L'Abject]

*Od ulepszenia 4:* [Clashable Counter]  
[Noble Dignity] exclusive Skill  
[Combat Start] If this unit does not have [Uncontrollable Rampage], and is at fewer than 15 [Pulsation] Count, consume (15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15 (once per turn)  
  
[On Use] Final Power +1 for every 4 [Bleed] on target (max 2)  
[On Use] At 3+/5+ [Pulsation] Potency, Coin Power +1/+2  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [L'Abject]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [L'Abject]  
Moneta 2: [On Hit] When in [Uncontrollable Rampage] state, inflict 1 [L'Abject]

#### Pasywka bojowa: La Moisson

*od ulepszenia 1*

When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.  
  
Combat End: At 3+ Lust Reson., apply [Desperate Hunger] next turn on (Lust Reson. / 3) other allies (rounded up)  
- Prioritizes "Le Rouge" allies, in Deployment order  
  
When using a [Duality] Skill on an ally, apply 1 [Attending the Divine] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)  
At Base Attack End by another allied [Charge ID], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 1*

Gain 1 [Pulsation] Count every time [Bleed] is activated in this Encounter (10 times per turn)  
  
Combat End: At 15+ [Pulsation] Count, if this unit is not in [Uncontrollable Rampage] state, consume all [Pulsation] Count to gain 3 [Uncontrollable Rampage] next turn  
- Heal SP equal to (3 x [Pulsation] Count consumed beyond 15) (max 15)  
  
When [Uncontrollable Rampage] expires, consume all [Pulsation] Count on self to heal HP equal to ([Pulsation] Count consumed x 2)  
  
Gain 1 [Pulsation] Potency for every 10 cumulative [Pulsation] Count this unit consumes in this Encounter  
  
This unit's Base Attack Skills and Clashable Counter Skills are considered as Skills that gain [Charge] Count

#### Pasywka bojowa: La Moisson

*od ulepszenia 2*

When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.  
  
Combat End: At 3+ Lust Reson., apply [Desperate Hunger] next turn on (Lust Reson. / 3) other allies (rounded up)  
- Prioritizes "Le Rouge" allies, in Deployment order  
  
When using a [Duality] Skill on an ally, apply 1 [Attending the Divine] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)  
At Base Attack End by another allied [Charge ID], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 2*

Gain 1 [Pulsation] Count every time [Bleed] is activated in this Encounter (10 times per turn)  
  
Combat End: At 15+ [Pulsation] Count, if this unit is not in [Uncontrollable Rampage] state, consume all [Pulsation] Count to gain 3 [Uncontrollable Rampage] next turn  
- Heal SP equal to (3 x [Pulsation] Count consumed beyond 15) (max 15)  
  
When [Uncontrollable Rampage] expires, consume all [Pulsation] Count on self to heal HP equal to ([Pulsation] Count consumed x 2)  
  
Gain 1 [Pulsation] Potency for every 10 cumulative [Pulsation] Count this unit consumes in this Encounter  
  
This unit's Base Attack Skills and Clashable Counter Skills are considered as Skills that gain [Charge] Count

#### Pasywka bojowa: La Fin de l'Enfance

*od ulepszenia 3*

Gain [Relentless Hunger] based on the following conditions (50 per turn):  
- When this unit consumes [Pulsation] Count, gain Stack equal to [Pulsation] Count consumed  
- When this unit's Base Skills heal other allies' HP, gain Stack equal to actual amount healed  
- Gain 1 Stack for every 10 cumulative HP allies lost  
- On Base Attack Hit by another "Le Rouge" allied Identity, gain 2 Stacks  
- Turn End: Gain 5 Stacks for every other "Le Rouge" allied Identity on the field  
  
Turn End: At 100+ [Relentless Hunger], and if this unit does not have [Noble Dignity], replace the Skill on the leftmost Skill Slot's bottom row with "La Voracité" at the next Turn Start  
  
Combat Start: If this unit equipped "La Voracité" or "La Castration" for the first time in this Encounter, gain [Desperate Hunger] and [Noble Dignity]; then, remove this unit's Stagger Threshold  
- Replace equipped Base Skills with [Noble Dignity] exclusive Skills  
- Base Skills that targeted allies activate Unopposed Attack against random enemies  
- At Attack End of the Skill activated by the said effect, consume all [Relentless Hunger]  
  
Turn End: At 150 [Relentless Hunger], if this unit has [Noble Dignity], and if this unit does not have "La Voracité" on its Dashboard at the next Turn Start, replace a Base Skill with "La Voracité" (prioritizes the Skill on the leftmost Slot's bottom row)

#### Pasywka bojowa: La Moisson

*od ulepszenia 3*

When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.  
  
Combat End: At 3+ Lust Reson., apply [Desperate Hunger] next turn on (Lust Reson. / 3) other allies (rounded up)  
- Prioritizes "Le Rouge" allies, in Deployment order  
- If this unit has [Noble Dignity], apply this effect to +1 more ally (max 4 allies)  
  
If this unit does not have [Noble Dignity],  
- When using a [Duality] Skill on an ally, apply 1 [Attending the Divine] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)  
- At Base Attack End by another allied [Charge ID], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)  
  
If this unit has [Noble Dignity],  
- Gain [Crimson Cradle]  
- Activate [Buffet] on the current battlefield  
- Turn End: Gain [Desperate Hunger] next turn  
- Combat Start: Apply 1 [Attending the Divine] to the non-immobilized "Le Rouge" ally with the highest current HP  
- At Attack End of a Base Attack Skill against enemies, if the main target has 5 [L'Abject], use "La Demande" (once per turn)

#### Pasywka bojowa: La Jouissance phallique

*od ulepszenia 3*

Gain 1 [Pulsation] Count every time [Bleed] is activated in this Encounter (10 times per turn)  
  
Combat End: At 15+ [Pulsation] Count, if this unit is not in [Uncontrollable Rampage] state, consume all [Pulsation] Count to gain 3 [Uncontrollable Rampage] next turn  
- Heal SP equal to (3 x [Pulsation] Count consumed beyond 15) (max 15)  
  
When [Uncontrollable Rampage] expires, consume all [Pulsation] Count on self to heal HP equal to ([Pulsation] Count consumed x 2)  
  
Gain 1 [Pulsation] Potency for every 10 cumulative [Pulsation] Count this unit consumes in this Encounter  
  
This unit's Base Attack Skills and Clashable Counter Skills are considered as Skills that gain [Charge] Count

#### Pasywka bojowa: Les Pouvoirs de la vie

*od ulepszenia 3; posiadane 2× Lust, posiadane 2× Glut.*

When a "Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per turn, excluding forced Stagger)  
  
If this unit does not have [Noble Dignity],  
- When a non-"Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per Encounter, excluding forced Stagger)  
  
If this unit has [Noble Dignity],  
- When another "Le Rouge" ally takes damage that brings its HP down to 0, HP does not drop below 1, and the said ally heals 50% HP (rounded up, once per Encounter per Identity)

#### Pasywka wsparcia: Voracious Overindulgence

*od ulepszenia 3; rezonans 3× Lust*

Combat Start: Apply 2 [Offense Level Up] to the ally with the lowest HP  
The said ally heals 5% HP at Attack Skill End (min 1, once per turn)

#### Kwestie

- **Identity Acquisition:** Memories. Experiences. What could be the proof of "me," I wonder? I've made the climb again to find the answer no one's been able to give me.
- **Morning Greeting:** A season begins again, and before long, it comes to an end. Then when one season ends, another begins. Season after season, the events within remain the same; but they are, in truth, trapped in a greater cycle: the cycle of the Voices—or, rather, the "Giants."
- **Afternoon Greeting:** I thought the sunlight, the alien Voice... held the answer to my question. But... the sunlight gave me no answers, instead offering only encouragement... Maybe I don't yet have anything that I... truly desire...
- **Evening Greeting:** Off-season... sale...? But why keep these piled here? I don't get it. If they don't sell, just eat them up. Start with the nearest dish, then move on to the next one until there's none left.
- **Chatter #1:** Watching everything unfold exactly as I'd known it would is... such a scary feeling. So why does the Obsidian God keep trying to decide how everything must end? What worth could there be in a hollow cycle... that only spins in place...?
- **Chatter #2:** ... The longer the adventure gets, the more I find words and expressions that I can't share with others. And even when I do, they don't seem to understand me. Maybe that's why I've begun talking to myself more and more frequently. At least the hunger subsides a little when I'm chewing on something.
- **Chatter #3:** Why does everything have to end with death? Why can't we just start from the beginning again? I... don't get it. I don't like it. Why can't we just start over after we die? That way, we wouldn't ever have to hesitate before making a choice... That way, we could keep experiencing...
- **Post-Uptie Chat 1:** As I uncovered more and more of the unknown world, the cold retreated to an unseen corner of my mind; the hunger beneath my notice as the hollow of my heart filled. But now that I have learned all there is to be learned... I feel only the cold... and the loneliness.
- **Post-Uptie Chat 2:** This insatiable emptiness... this unquenchable thirst... Neither of these is mine, yet I cannot help but think they are. Every thread that comprises my being is... a wish of another, nailed into the sense of hunger. Then, this instinctive, unbearable voracity has to be... my nature, my fate to bear.
- **Idle:** Undo only the silkiest threads... Grow tall and strong...
- **Uptying:** At long last, the Buffet is served. We—I—shall devour this department store from foundation to apex, so that none among you shall ever scrape an empty plate again.
- **Deployment:** I can't stop if I'm going to reach what I desire.
- **Stage Entry:** I don the virtues and ascend.
- **Viewed in Battle 1:** ... Why did you call me?
- **Viewed in Battle 2:** ... If you have questions to ask, raise your hand and wait. I will answer them one at a time.
- **Commencing Attack 1:** I can't stop myself anymore.
- **Commencing Attack 2:** Pour forth.
- **Enemy Staggered 1:** Move...
- **Enemy Staggered 2:** I drink when my throat burns with thirst.
- **Staggered 1:** It hurts...
- **Staggered 2:** It hurts...
- **On Kill 1:** ... To the rock bottom you fall.
- **On Kill 2:** I eat when I'm hungry, no more, no less.
- **Death #1:** Next time... I'll... climb higher...
- **Death #2:** ... I didn't want to... hurt anymore...
- **Check Passed:** I just happened to know the answer ahead of time. It wasn't... a divine prophecy or anything.
- **Check Failed:** There is no better way to escape our fate.
- **Victory Cry:** I am a being woven from threads of fathomless hunger... This paltry "feast" cannot fill me. Bring me more. Scour for the Obsidian God's delicacies and present them before me—I should like to devour all that comes within my sight.
- **Extra Conditions Fulfilled:** Mark my words, Obsidian God. At the end of this adventure... I *will* wrest free of my fate as you have gazed it.
- **Defeat Wail:** ... I am once again reduced to an experience. I am still nothing more than an experience that ravenously devours...

### 000 Wedge Office Fixer — Sinclair
Walpurgisnacht - X

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Walpurgisnacht - X                                        |
| HP                        | 72 (+2,52 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 60% / 30%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Fixer, Wedge Office                                       |
| Słowa kluczowe            | Poise, Tremor                                             |
| Data aktualizacji         | 20261112                                                  |

#### Umiejętność 1 (×3): Collision

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Pierce |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Glut.  | Pierce |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain 1 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +1  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Reuse the final Coin once  
Moneta 1: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Reuse - On Hit] Inflict 1 [Wedge - Don Quixote]

*Od ulepszenia 2:* [On Use] Final Power +1 for every 4 ([Poise] Potency on self + [Tremor] Potency on target) (max 2)  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +2  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Reuse the final Coin once  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Reuse - On Hit] Inflict 1 [Wedge - Don Quixote]

*Od ulepszenia 4:* [On Use] Final Power +1 for every 4 ([Poise] Potency on self + [Tremor] Potency on target) (max 3)  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +2  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Reuse the final Coin once  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Reuse - On Hit] Inflict 1 [Wedge - Don Quixote]

#### Umiejętność 2 (×2): Riding the Tide of the Offensive

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Sloth  | Pierce |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain 2 [Poise]  
Moneta 1: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Inflict +2 [Tremor] Count

*Od ulepszenia 2:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 3 [Poise]  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict +2 [Tremor] Count  
Moneta 3: Deal +5% damage for every [Field Analysis] on self (max 15%)

*Od ulepszenia 4:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 3 [Poise]  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict +2 [Tremor] Count  
Moneta 3: Deal +5% damage for every [Field Analysis] on self (max 20%)

#### Umiejętność 3 (×1): Speared Sweep

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          3 |         +3 |      4 |           +3 |    1 |
|          4 | Pride  | Pierce |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +1  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Deal +20% damage  
Moneta 2: [On Hit] Gain 4 [Poise]  
Moneta 3: [On Hit] Inflict +3 [Tremor] Count  
Moneta 4: Deal +10% damage for every [Field Analysis] on self (max 40%)  
Moneta 4: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, deal +20% damage  
Moneta 4: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 4: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +3  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Deal +30% damage  
Moneta 2: [On Hit] Gain 4 [Poise]  
Moneta 3: [On Hit] Inflict +3 [Tremor] Count  
Moneta 4: Deal +10% damage for every [Field Analysis] on self (max 40%)  
Moneta 4: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, deal +30% damage  
Moneta 4: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 4: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Umiejętność 4 (×0): I'll Run You Through Quick & True

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          4 |         +5 |      3 |           +4 |    1 |
|          4 | Pride  | Pierce |          5 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 3:* This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects  
Clash Power +1 for every 2 [Wedge - Don Quixote] on target (max 4)  
[On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +1  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Deal +20% damage  
[Attack End] Remove all [Wedge - Don Quixote] on target  
[Attack End] Allied Wedge Office Rep Outis Identity gains 3 [Momentum]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Gain 4 [Poise]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict +3 [Tremor] Count  
Moneta 3: [Unbreakable Coin]  
Moneta 3: Deal +10% damage for every [Field Analysis] on self (max 40%)  
Moneta 3: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, deal +30% damage  
Moneta 3: [On Hit] Reuse this Coin (once per Skill)  
Moneta 3: [Reuse - On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 3: [Reuse - On Hit] Deal Pierce damage equal to ([Wedge - Don Quixote] on target x 6)% of this Coin's final damage (max 48%)  
Moneta 3: [Reuse - On Hit] Trigger [Tremor Burst] 2 times; then, reduce target's [Tremor] Count by 2

*Od ulepszenia 4:* This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects  
Clash Power +1 for every 2 [Wedge - Don Quixote] on target (max 4)  
[On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain 2 [Poise]  
[Joint Combo]: Upon Reson. with Wedge Office Fixer Don Quixote's Skills, gain the following effects (once per turn):  
- [On Use] Clash Power +3  
- [On Use] Gain 1 [Field Analysis]  
- [On Use] Deal +30% damage  
[Attack End] Remove all [Wedge - Don Quixote] on target  
[Attack End] Allied Wedge Office Rep Outis Identity gains 3 [Momentum]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Gain 4 [Poise]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict +3 [Tremor] Count  
Moneta 3: [Unbreakable Coin]  
Moneta 3: Deal +10% damage for every [Field Analysis] on self (max 40%)  
Moneta 3: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, deal +30% damage  
Moneta 3: [On Hit] Reuse this Coin (once per Skill)  
Moneta 3: [Reuse - On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 3: [Reuse - On Hit] Deal Pierce damage equal to ([Wedge - Don Quixote] on target x 6)% of this Coin's final damage (max 48%)  
Moneta 3: [Reuse - On Hit] Trigger [Tremor Burst] 2 times; then, reduce target's [Tremor] Count by 2

#### Obrona: Catch Breath

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | obrona: unik |          3 |        +10 |      1 |           +2 |    1 |
|          4 | Pride  | obrona: unik |          4 |        +10 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] At 6+ [Poise] Potency, Coin Power +1  
[On Evade] Gain 1 [Poise] (3 times per turn)  
[Combat End] If this unit could not gain [Field Analysis] from Skill effects this turn, gain 1 [Field Analysis] (once per turn)

*Od ulepszenia 3:* [Combat Start] If target has 4+ [Wedge - Don Quixote], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)  
[On Use] At 6+ [Poise] Potency, Coin Power +1  
[On Evade] Gain 2 [Poise] (3 times per turn)  
[Combat End] If this unit could not gain [Field Analysis] from Skill effects this turn, gain 1 [Field Analysis] (once per turn)

*Od ulepszenia 4:* [Combat Start] If target has 4+ [Wedge - Don Quixote], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)  
[On Use] At 6+ [Poise] Potency, Coin Power +1  
[On Evade] Gain 2 [Poise] (3 times per turn)  
[On Evade] Gain 1 [Haste] next turn (once per turn)  
[Combat End] If this unit could not gain [Field Analysis] from Skill effects this turn, gain 1 [Field Analysis] (once per turn)

#### Pasywka bojowa: Don Quixote... Please focus on the task at hand.

*od ulepszenia 1*

In the Team Loadout menu:  
- Equipping Wedge Office Fixer Sinclair automatically equips Don Quixote's Identity as Wedge Office Fixer Don Quixote  
- When Wedge Office Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't Wedge Office Fixer Sinclair (If Wedge Office Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)  
  
From Turn Start ~ before Combat Start: If this unit's Speed is slower than allied Wedge Office Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)

#### Pasywka bojowa: Wedge Drive

*od ulepszenia 1*

Turn Start: Gain 1 [Field Analysis]  
  
If any of the following conditions are met, inflict 1 [Wedge - Sinclair] on the main target (once per turn)  
- On final Coin Hit using an Attack Skill against the main target  
- Upon using this unit's Evade Skill to successfully evade all of the attacker's Coins

#### Pasywka bojowa: Back-to-back in Dawnbreak's Light

*od ulepszenia 1*

When the allied Dawn Office Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 2 gains the following effects (once per turn):  
- [Joint Combo]: Wedge Office Fixer Sinclair  
  · [On Hit] Inflict 2 [Burn] and +2 [Burn] Count  
  · [On Hit] Inflict 2 [Tremor]  
  · [On Hit] Inflict 1 [Wedge - Sinclair]  
  · [On Hit] Allied Wedge Office Rep Outis Identity gains 1 [Dawn's Camaraderie]

#### Pasywka bojowa: Don Quixote... Please focus on the task at hand.

*od ulepszenia 2*

In the Team Loadout menu:  
- Equipping Wedge Office Fixer Sinclair automatically equips Don Quixote's Identity as Wedge Office Fixer Don Quixote  
- When Wedge Office Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't Wedge Office Fixer Sinclair (If Wedge Office Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)  
  
From Turn Start ~ before Combat Start: If this unit's Speed is slower than allied Wedge Office Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)

#### Pasywka bojowa: Wedge Drive

*od ulepszenia 2*

Turn Start: Gain 1 [Field Analysis]  
  
If any of the following conditions are met, inflict 1 [Wedge - Sinclair] on the main target (once per turn)  
- On final Coin Hit using an Attack Skill against the main target  
- Upon using this unit's Evade Skill to successfully evade all of the attacker's Coins

#### Pasywka bojowa: Back-to-back in Dawnbreak's Light

*od ulepszenia 2*

When the allied Dawn Office Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 2 gains the following effects (once per turn):  
- [Joint Combo]: Wedge Office Fixer Sinclair  
  · [On Hit] Inflict 2 [Burn] and +2 [Burn] Count  
  · [On Hit] Inflict 2 [Tremor]  
  · [On Hit] Inflict 1 [Wedge - Sinclair]  
  · [On Hit] Allied Wedge Office Rep Outis Identity gains 1 [Dawn's Camaraderie]

#### Pasywka bojowa: Hunters of the City

*od ulepszenia 2; posiadane 2× Sloth, posiadane 2× Pride*

Combat End: At 10+ [Poise] Potency, gain 1 [Haste] next turn  
  
At more than 20 [Poise] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 15%)

#### Pasywka bojowa: Don Quixote... Please focus on the task at hand.

*od ulepszenia 4*

In the Team Loadout menu:  
- Equipping Wedge Office Fixer Sinclair automatically equips Don Quixote's Identity as Wedge Office Fixer Don Quixote  
- When Wedge Office Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't Wedge Office Fixer Sinclair (If Wedge Office Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)  
  
From Turn Start ~ before Combat Start: If this unit's Speed is slower than allied Wedge Office Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)

#### Pasywka bojowa: Wedge Drive

*od ulepszenia 4*

Turn Start: Gain 1 [Field Analysis]  
  
If any of the following conditions are met, inflict 1 [Wedge - Sinclair] on the main target (once per turn)  
- On final Coin Hit using an Attack Skill against the main target  
- Upon using this unit's Evade Skill to successfully evade all of the attacker's Coins

#### Pasywka bojowa: Back-to-back in Dawnbreak's Light

*od ulepszenia 4*

When the allied Dawn Office Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 2 gains the following effects (once per turn):  
- [Joint Combo]: Wedge Office Fixer Sinclair  
  · [On Hit] Inflict 2 [Burn] and +2 [Burn] Count  
  · [On Hit] Inflict 2 [Tremor]  
  · [On Hit] Inflict 1 [Wedge - Sinclair]  
  · [On Hit] Allied Wedge Office Rep Outis Identity gains 1 [Dawn's Camaraderie]

#### Pasywka bojowa: Hunters of the City

*od ulepszenia 4; posiadane 2× Sloth, posiadane 2× Pride*

Combat End: At 10+ [Poise] Potency, gain 1 [Haste] next turn  
  
At more than 20 [Poise] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 25%)

#### Pasywka wsparcia: Keeping Pace

*od ulepszenia 3; posiadane 4× Pride*

Turn End: Apply 1 [Haste] next turn on the allied Identity with the slowest Speed (prioritize "Fixer" Identities)  
- If the said Identity is a "Fixer", apply 1 [Offense Level Up] and 1 [Haste] next turn instead

#### Kwestie

- **Identity Acquisition:** 'Twas my spear that skewered the foe's throat last! Surely that kill is mine to claim? That leaves thee with two, young Sinclair. Fair's fair. What kind of logic is that? We *both* ran that one through—so that's two and a half each. Seriously, how do you say that with a straight face?
- **Morning Greeting:** Young Sinclair!! Come thee to the cupboard...! Prithee, fetch down the cereal...! Who saw fit to place it at such a lofty height?! ... I did. When I used to be able to reach it. Now I can't. W-well, that's... You know, if you'd actually bothered to read the fine print on the insurance, I wouldn't have been stuck like this...
- **Afternoon Greeting:** "Tangsu*yuk*". "Yukgae*jang*"! "Jambon-beur*re*". Re... "Reblochon on potato gra*tin*"! Ugh... Tang... "Tangba*o*"...? O... "Omuri*ce*"! What sayest thou to that? Heh. "Smørre*brød*". Ehhhh?! "Ble"? "Bro"? What manner of food is that?! It's an open-faced sandwich. All right, then. Guess you're buying lunch today. *groan* Very well. I shall fetch some omurice... to go.
- **Evening Greeting:** Nnngh...! *huff* *huff* Every evening... 'tis the same nightmare—those wretches tearing young Sinclair limb from limb, again and again... ...? Did you call me? Ah, n-nay! 'Tis nothing, nothing at all!
- **Chatter #1:** ... Don Quixote, please tell me you haven't forgotten the upcoming insurance renewal. Hm?! N-nay, of course not...! ... And go over the add-ons. I swear, if you forget to get the clone body's growth shots covered again, I'm gonna... *sigh* 'Twas my fault, forsooth... Have I not admitted my guilt often enough...?
- **Chatter #2:** Ugh... You know, you're getting *insufferable*. Nobody said you were wrong or anything. Verily, we ought to give him some space, young Sinclair... He hath yet to recover... No, enough is enough. All we said was we'll work together on this one job 'cause Fixers who think like you aren't a good fit for our Office, simple as that. And you had to be a miserable ass about it out of the blue! Could you please... never mind. Look, you little—stop frowning already, would you?
- **Chatter #3:** A wedge, thou seest, is a weapon most divorced from cleaving and crushing. Behold the pinpoint-keen tip of this spear mine: dost thou see?! 'Tis a weapon of unparalleled efficiency! A strike most singular and focus most fine requireth little strength to execute. Such is the work befitting a "Wedge!" Consequently! Those who seek our Office with a quest in their bosom expect no brute strength, nay; 'tis swiftness and precision... founded upon the bedrock of shrewd and precise situational assessment! Heh heh, *that* is what our Office is!
- **Post-Uptie Chat 1:** Not exactly the kind of situation where we can afford to be polite. I'll get to skewering you right away. As a Fixer, I can scarce afford proper etiquette when lives stand at stake! Surely thou canst understand!
- **Post-Uptie Chat 2:** Our Office has particularly low tolerance for dickheads who like to dress themselves up as "selfless." Doubly so when the most selfish of them don't seem to realize that himself.
- **Idle:** ... How long is that punk going to leech on our Office? Prithee, practice patience! Thou recallest Lady Outis's reassurance, dost thou not? He shall depart anon following this contract's completion.
- **Uptying:** Hey, don't glare at us now. We just poked you to make sure. Heh heh, I had heard that thou wert supposed to be "nice"—I expect naught else but the maximum generosity from thee!
- **Deployment:** ... Are you trying to pick a fight with me?
- **Stage Entry:** I'll skewer you all.
- **Viewed in Battle:** ... Don Quixote told you to talk to me, didn't she? Tell her I don't have time for chit-chat either!
- **Commencing Attack:** Skewer!
- **Enemy Stagger:** Let's make this quick.
- **Staggered:** Tsk, no help at all...
- **Enemy Killed:** You guys always end up on a skewer, anyway.
- **Death:** What an... idiotic move...
- **Check Passed:** ... All in a day's work.
- **Check Failed:** ... Heard you the first time! C'mon, this *has* to be right...
- **Victory Cry:** Phew... That be one quest behind us! What sayest thou, young Sinclair, to a moment's respite? We still have some headaches to deal with, but... Eh, it's whatever at this point, right?
- **Extra Conditions Fulfilled:** They gave us some trouble, but— —verily, once accepted, no contract is beyond us! Yeah, this contract was also— —settled in the Wedgiest fashion! ARRRGH!!!!! Holy shit, can you stop cutting me off for one damn second?!
- **Defeat Wail:** Damn punk... I knew he'd hightail it the moment shit hit the fan... Alas... 'twas an expected outcome, was it not...? Tsk, don't talk...! You're gonna lose more blood than insurance's willing to cover...
