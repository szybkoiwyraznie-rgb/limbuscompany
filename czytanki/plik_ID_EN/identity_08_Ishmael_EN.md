# Limbus Company — Ishmael: Identity

*Profil postaci: dane liczbowe z tabel gry, opisy z plików lokalizacji.*

## Zakres i zasady odczytu

- Teksty w wersji `en`; liczby z `StaticData` (wartości bazowe, bez E.G.O i bonusów).
- **Ulepszenie** = Uptie (gaksung) 1–4; tabela umiejętności pokazuje tylko wiersze, w których coś się zmienia. Moc ataku = moc bazowa + moc monety za każdą wyrzuconą reszkę/orła wg reguł gry.
- **Poziom ataku/obrony** to korekta względem poziomu postaci.
- **Wiersz pod tytułem** = przydział w grze, po angielsku jak w grze: `Standard`, `Season N: nazwa` (z `[Event]` dla wydarzeń sezonu), `Walpurgisnacht - N`.
- **Tagi** — cechy Tożsamości pokazywane w grze (przynależność, grupa, np. Palce, Środkowy); warunki niektórych umiejętności i pasywek odwołują się do nich.
- **Odporności**: mnożnik obrażeń danego typu (×2 = Fatal, ×0,5 = Endure).
- Elementy bez opisu w danych są oznaczone „—”, nie zgadywane.

## Akta więźnia

> You may be disheartened by the defective state of many of your Sinners,
> but do not worry; this Sinner is one of the few who can carry out most missions without much complaint.
> She is likely to make reasonable judgements, so it is a good idea to start conversations
> while looking her way if you're seeking sound advice.
> However, you mustn't forget: this Sinner has survived an absurd voyage in a far and wide body of water.
> Her patience may run deep, but once you take a wrong turn with her,
> it will be a difficult task to regain her trust.

## Katalog Identity

| Rzadkość | Identity                                    | Sezon                                      | Grzech wyróżniony | Tagi                                   | Słowa kluczowe     |
| -------: | ------------------------------------------- | ------------------------------------------ | ----------------- | -------------------------------------- | ------------------ |
|        0 | LCB Sinner                                  | Standard                                   | Wrath             | Limbus Company, LCB                    | Tremor             |
|      000 | R Corp. 4th Pack Reindeer                   | Standard                                   | Gloom             | R Corp.                                | Charge, Sinking    |
|       00 | Shi Assoc. South Section 5                  | Standard                                   | Envy              | Fixer, Shi Association                 | Poise              |
|       00 | LCCB Assistant Manager                      | Season 1: Orientation                      | Glut.             | Limbus Company, LCC                    | Tremor, Rupture    |
|       00 | Lobotomy E.G.O::Sloshing                    | Season 2: Reminiscence                     | Glut.             | E.G.O Gear, Technology Liberation      | Tremor, Rupture    |
|          |                                             |                                            |                   |   Alliance                             |                    |
|      000 | Liu Assoc. South Section 4                  | Standard                                   | Lust              | Fixer, Liu Association                 | Burn               |
|      000 | Molar Boatworks Fixer                       | Season 2: Reminiscence [Event]             | Sloth             | Fixer, Molar Office                    | Sinking, Tremor    |
|      000 | The Pequod Captain                          | Season 3: Bon Voyage                       | Pride             | The Pequod                             | Bleed, Burn, Poise |
|       00 | Edgar Family Butler                         | Season 4: Clear All Cathy                  | Pride             | Fixer, Edgar Family                    | Poise, Sinking     |
|      000 | Zwei Assoc. West Section 3                  | Standard                                   | Pride             | Fixer, Zwei Association                | Tremor             |
|      000 | Kurokumo Clan Captain                       | Season 5: Oblivion [Event]                 | Envy              | Syndicate, Kurokumo Clan               | Bleed              |
|      000 | Family Hierarch Candidate                   | Season 6: Zàng Huā Yín                     | Gloom             | Family Hierarch Candidate, Jia Family, | Rupture, Poise     |
|          |                                             |                                            |                   |   H Corp.                              |                    |
|      000 | Jeong's Office Rep                          | Walpurgisnacht - VII                       | Wrath             | Fixer, Jeong's Office, Associate       | Tremor, Sinking    |
|          |                                             |                                            |                   |   Office - Öufi                        |                    |
|      000 | The House of Spiders: The Middle Apprentice | Season 7: Kumo no ito · oti on akA         | Lust              | The Fingers, The Middle, The House of  | Bleed, Burn        |
|          |                                             |                                            |                   |   Spiders                              |                    |
|      000 | LCD OSIR Team                               | Season 7: Kumo no ito · oti on akA [Event] | Wrath             | Syndicate, Limbus Company, LCD, Blade  | Bleed, Poise       |
|          |                                             |                                            |                   |   Lineage                              |                    |
|      000 | Haute Couture:: Boutique du Rouge           | Season 8: Punctum                          | Wrath             | Le Rouge, Sisyphe                      | Bleed, Charge      |

## Profile

### 0 LCB Sinner — Ishmael
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 0                                                         |
| Sezon                     | Standard                                                  |
| HP                        | 78 (+2,69 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 5–6 / 5–7 / 5–8 / 5–8                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 60% / 30%                                                 |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | Limbus Company, LCB                                       |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Loggerhead

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          2 |         +7 |      1 |           −1 |    1 |
|          3 | Wrath  | Blunt |          3 |         +7 |      1 |           −1 |    1 |
|          4 | Wrath  | Blunt |          4 |         +7 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict +1 [Tremor] Count

#### Umiejętność 2 (×2): Slide

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          4 |         +8 |      1 |           −1 |    1 |
|          3 | Glut.  | Blunt |          5 |         +8 |      1 |           −1 |    1 |
|          4 | Glut.  | Blunt |          6 |         +9 |      1 |           −1 |    1 |

*Od ulepszenia 1:* [Clash Win] Inflict 1 Defense Power Down

*Od ulepszenia 2:* [Clash Win] Inflict 3 Defense Power Down

*Od ulepszenia 4:* [Clash Win] Inflict 3 Defense Power Down  
Moneta 1: [On Hit] Inflict 3 [Tremor]

#### Umiejętność 3 (×1): Shield Bash

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Blunt |          7 |        +12 |      1 |           −1 |    1 |
|          4 | Gloom  | Blunt |          8 |        +12 |      1 |           −1 |    1 |

Moneta 1: [On Hit] Trigger [Tremor Burst]; Inflict 1 Blunt Fragility

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          7 |         +3 |      1 |           +0 |    1 |
|          4 | Wrath   | obrona: blok |          7 |         +3 |      1 |           +0 |    1 |

#### Pasywka bojowa: Last-ditch Struggle

*od ulepszenia 1; posiadane 3× Wrath*

At less than 25% HP, gain +1 clash Power in a clash.

#### Pasywka wsparcia: Determination to Survive

*od ulepszenia 3; posiadane 6× Wrath*

1 ally with the least HP and less than 50% of Max HP gains +1 Clash Power in a clash.

#### Kwestie

- **Identity Acquisition:** Call me Ishmael, if you please.
- **Morning Greeting:** Yeah, another day has begun. Let’s get sailing.
- **Afternoon Greeting:** We’re halfway through the day. Are you spending your time efficiently?
- **Evening Greeting:** It’s time to wrap up the day. Let’s finish our remaining tasks and get some rest.
- **Chatter #1:** I do think it’s fortunate that we have you on our side. Better to have two people who can think straight than just one.
- **Chatter #2:** I can take care of most orders without much difficulty, provided that they’re based on rational and efficient judgement.
- **Chatter #3:** I suppose it’s your job to use this motley ensemble of Sinners appropriately.
- **Chatter #4:** Just to be clear, the remarks I say to you are meant to assist you to ensure the success of our mission. I’m not just saying them with any hard feelings towards you.
- **Chatter #5:** In my previous occupation, a tiny mistake could compromise all of our safety. My sensitive tendencies come from that experience. Oh… No, I’m not trying to ask for your understanding.
- **Idle:** Manager? Sigh… I’ll be off then.
- **Deployment:** Sure, no problem.
- **Stage Entry:** I’ll follow your orders, as long as they’re efficient.
- **Viewed in Battle:** I’m busy at the moment, so please keep it brief.
- **Commencing Attack:** Sounds like a plan. Let’s go.
- **Enemy Stagger:** The enemy has been stranded.
- **Staggered:** Nghk…!
- **Enemy Killed:** Down they sink.
- **Ally Death:** Looks like you’ve got work to do, Manager.
- **Check Passed:** Despite it all… I managed somehow.
- **Check Failed:** You should’ve had someone else deal with it. Don’t blame me for this.
- **Victory Cry:** I tend not to make a big deal out of such things.
- **Extra Conditions Fulfilled:** Hmm… If I can be honest here, we did a pretty good job, right?
- **Defeat Wail:** …Who’s the one that ignored my words and bolted headfirst into the fray?

### 000 R Corp. 4th Pack Reindeer — Ishmael
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 79 (+2,69 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 30%                                                 |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | R Corp.                                                   |
| Słowa kluczowe            | Charge, Sinking                                           |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Mind Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          2 |         +5 |      2 |           +1 |    1 |
|          3 | Gloom  | Blunt |          3 |         +5 |      2 |           +1 |    1 |
|          4 | Gloom  | Blunt |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 [Sinking]  
Moneta 2: [Heads Hit] Inflict 1 [Sinking]

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 1 [Sinking]  
Moneta 1: [Heads Hit] Gain +2 Charge Count  
Moneta 2: [On Hit] Inflict 1 [Sinking]  
Moneta 2: [Heads Hit] Gain +2 Charge Count

*Od ulepszenia 4:* [On Use] Gain +2 Charge Count  
Moneta 1: [On Hit] Inflict 1 [Sinking]  
Moneta 1: [On Hit] Gain +2 Charge Count  
Moneta 2: [On Hit] Inflict 1 [Sinking]  
Moneta 2: [On Hit] Gain +2 Charge Count

#### Umiejętność 2 (×2): Flaying Surge

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          5 |        +10 |      1 |           +1 |    1 |
|          3 | Envy   | Blunt |          6 |        +10 |      1 |           +1 |    1 |
|          4 | Envy   | Blunt |          6 |        +12 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict +3 [Sinking] Count

*Od ulepszenia 2:* [On Use] Gain +5 Charge Count  
Moneta 1: [Heads Hit] Inflict +3 [Sinking] Count

*Od ulepszenia 4:* [On Use] Gain +7 Charge Count  
Moneta 1: [On Hit] Inflict +3 [Sinking] Count

#### Umiejętność 3 (×1): Mind Whip

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Blunt |          2 |         +5 |      4 |           +1 |    1 |
|          4 | Wrath  | Blunt |          2 |         +6 |      4 |           +1 |    1 |

*Od ulepszenia 3:* [Combat Start] Spend all Charge Count  
If at less than 10 Charge Count at Combat Start, target a random unit for an unopposed attack  
Moneta 1: [On Hit] Inflict 1 [Sinking]  
Moneta 1: [On Hit] Raise Stagger Threshold by 40% of damage dealt  
Moneta 2: [On Hit] Inflict 1 [Sinking]  
Moneta 2: [On Hit] Raise Stagger Threshold by 30% of damage dealt  
Moneta 3: [On Hit] Inflict 1 [Sinking]  
Moneta 3: [On Hit] Raise Stagger Threshold by 20% of damage dealt  
Moneta 4: [On Hit] Inflict 1 [Sinking]  
Moneta 4: [On Hit] Raise Stagger Threshold by 10% of damage dealt

*Od ulepszenia 4:* [Combat Start] Spend 8 Charge Count  
If at less than 8 Charge Count at Combat Start, target a random unit for an unopposed attack  
Moneta 1: [On Hit] Inflict 1 [Sinking]  
Moneta 1: [On Hit] Raise Stagger Threshold by 40% of damage dealt  
Moneta 2: [On Hit] Inflict 1 [Sinking]  
Moneta 2: [On Hit] Raise Stagger Threshold by 30% of damage dealt  
Moneta 3: [On Hit] Inflict 1 [Sinking]  
Moneta 3: [On Hit] Raise Stagger Threshold by 20% of damage dealt  
Moneta 4: [On Hit] Inflict 1 [Sinking]  
Moneta 4: [On Hit] Raise Stagger Threshold by 10% of damage dealt

#### Obrona: Evade

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Gloom   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 4:* [On Evade] Gain +1 Charge Count

#### Pasywka bojowa: Brainwave Focus

*od ulepszenia 2; rezonans 3× Gloom*

At the start of the combat phase, lose 15 SP.  
Gain (Gloom Res / 3) Attack Power Up next turn.

#### Pasywka bojowa: Brainwave Focus

*od ulepszenia 4; rezonans 3× Gloom*

At the start of the combat phase, gain (Gloom Reson. / 3) Attack Power Up.  
If this unit fails to deal damage this turn, lose 15 SP at the end of the turn.

#### Pasywka wsparcia: Tenacity

*od ulepszenia 3; posiadane 5× Gloom*

1 ally with the least SP deals +10% Blunt damage.

#### Kwestie

- **Identity Acquisition:** Huff, let’s skip the formalities. What do I need to do?
- **Morning Greeting:** I normally spend my morning in meditation. I have to cleanse my mind of distractions.
- **Afternoon Greeting:** Haah, why is everyone so noisy around noon? Can’t they have their meals quietly?
- **Evening Greeting:** Phew… I can finally have some peace and quiet. Please don’t talk to me. I need the rest.
- **Chatter #1:** Knh… Give me a moment. My—my head, it’s splitting… Ahh… I’m better now. It’s been happening a lot recently.
- **Chatter #2:** I must remain focused at all times. In other words, I cannot afford to engage in unimportant chitchats with you.
- **Chatter #3:** Unh… If you see my antlers vibrating like they’re about to break, tell everyone to evacuate…
- **Post-Uptie Chat 1:** Manager, hypothetically speaking… in the slightest chance that I lose my mind… If that does occur… can your clock reverse that, too?
- **Post-Uptie Chat 2:** Keeping tight reins on my sanity… entails maintaining conscious control even in my sleep. I don’t remember what deep sleep feels like anymore.
- **Idle:** You’re doing one of my least favorite things: calling me here only to leave me behind.
- **Uptying:** Hngh… Haah, I feel my power has grown more potent… but my headache’s gotten worse, too…
- **Deployment:** Kngh… I’m—ready.
- **Stage Entry:** Let’s hurry up and get to it.
- **Viewed in Battle:** I’m in my right mind… for now.
- **Commencing Attack:** Huff… Engaging in combat.
- **Enemy Stagger:** Your mind… is too easy to blow.
- **Staggered:** Argh!
- **Enemy Killed:** Huff… The noise is reduced a little.
- **Ally Death:** Urgh… My head… Too much noise…
- **Check Passed:** Task… complete.
- **Check Failed:** Apologies. …Nrh, my head is pounding.
- **Victory Cry:** How… fortunate… We managed to end this while I was sane.
- **Extra Conditions Fulfilled:** Hngh… The electric discharge was too intense. It hurts, but… at least it’s over.
- **Defeat Wail:** Gah… My head… Are everyone else’s psyches alright?

### 00 Shi Assoc. South Section 5 — Ishmael
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Standard                                                  |
| HP                        | 82 (+2,82 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                     |
| Poziom obrony             | poziom +1                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 80% / 60%                                                 |
| Grzech wyróżniony         | Envy                                                      |
| Tagi                      | Fixer, Shi Association                                    |
| Słowa kluczowe            | Poise                                                     |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Flying Sword

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Pierce |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Envy   | Pierce |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Heads Hit] Gain 2 [Poise]

*Od ulepszenia 2:* At less than 50% HP, this skill gives 1 additional [Poise]  
Moneta 2: [On Hit] Gain 2 [Poise]

*Od ulepszenia 4:* At less than 50% HP, this skill gives 3 additional [Poise]  
Moneta 2: [On Hit] Gain 2 [Poise]

#### Umiejętność 2 (×2): Flashing Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Slash |          4 |         +4 |      2 |           +1 |    1 |
|          3 | Lust   | Slash |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Gain +1 [Poise] Count  
Moneta 2: [Heads Hit] Gain +1 [Poise] Count

*Od ulepszenia 2:* [On Use] At less than 50% HP, use Coin 1 and 2 an additional time  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Gain +1 [Poise] Count

*Od ulepszenia 4:* [On Use] At less than 50% HP, use Coin 1 and 2 an additional time  
Moneta 1: [On Hit] Gain +2 [Poise] Count  
Moneta 2: [On Hit] Gain +2 [Poise] Count

#### Umiejętność 3 (×1): Catch Breath

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          6 |         +4 |      2 |           +1 |    1 |
|          4 | Wrath  | Slash |          6 |         +6 |      2 |           +1 |    1 |

*Od ulepszenia 3:* Moneta 1: [Heads Hit] Gain 2 [Poise]  
Moneta 2: [On Crit] At less than 25% HP, heal 100% of damage dealt

*Od ulepszenia 4:* At 5+ [Poise] Count, +50% Critical Damage  
Moneta 1: [Heads Hit] Gain 2 [Poise]  
Moneta 2: [On Crit] At less than 25% HP, heal 100% of damage dealt

#### Obrona: Counter

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          8 |         +5 |      1 |           +1 |    1 |
|          4 | Envy   | obrona: kontra |          8 |         +8 |      1 |           +1 |    1 |

*Od ulepszenia 4:* At 5+ [Poise] Count, +50% Critical Damage  
Moneta 1: [On Hit] Gain +1 [Poise] Count

#### Pasywka bojowa: Walking the Line of Death

*od ulepszenia 2; posiadane 2× Envy*

At less than 50% HP, gain 1 additional Poise from skills.

#### Pasywka wsparcia: Strife

*od ulepszenia 3; rezonans 2× Envy*

1 ally with the least HP gains +2 counter skill final Power.

#### Kwestie

- **Identity Acquisition:** With impeccable swiftness… I will render them silent.
- **Morning Greeting:** The morning is always quiet. It’s also a surprisingly viable time for assassination due to the lack of passersby.
- **Afternoon Greeting:** Is there anything you want to say? I can afford a moment to hear it.
- **Evening Greeting:** The moonlight scatters… This is an opportune day for blending into the shade.
- **Chatter #1:** I’m always watching, Manager. Just call when you need something.
- **Chatter #2:** Give me my next target. I’ll make quick work of them.
- **Chatter #3:** Heathcliff has been irritating me lately… Though, I can’t deny that he brings serviceable results with him. This note? …It’s nothing to worry about.
- **Post-Uptie Chat 1:** Where I used to be… would things have gone differently if you were there with us? Could that hell have been… somewhat bearable?
- **Post-Uptie Chat 2:** I favor the color red. A deeper hue bespeaks an unstopping hemorrhage and briskly arriving demise. …Plus, it’s the color of your head, too.
- **Idle:** Executive Manager…? Do you really think you can hide from me?
- **Uptying:** I’ll repay the favor with my performance, now that it’s more reliable and efficient.
- **Deployment:** An equal fate to all.
- **Stage Entry:** Is that my target? Should be easy.
- **Viewed in Battle:** You aren’t supposed to visit me in the middle of a mission…
- **Commencing Attack:** Unseen by any.
- **Enemy Stagger:** I’ll render you silent next.
- **Staggered:** Ah!
- **Enemy Killed:** Total silence.
- **Ally Death:** Huff… You’d have been fine if you stayed hidden.
- **Check Passed:** Wouldn’t even count as a low rank mission.
- **Check Failed:** I’m sure I told you the likelihood of success for this mission…
- **Victory Cry:** A predetermined conclusion. What’s my next mission?
- **Extra Conditions Fulfilled:** That was a smooth battle. I was able to see through all the enemy’s weaknesses.
- **Defeat Wail:** Was I too fast for everyone else to follow?

### 00 LCCB Assistant Manager — Ishmael
Season 1: Orientation

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 1: Orientation                                     |
| HP                        | 82 (+2,82 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–5 / 1–5 / 2–6 / 2–6                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 55% / 20%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Limbus Company, LCC                                       |
| Słowa kluczowe            | Tremor, Rupture                                           |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Shove

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Glut.  | Blunt |          4 |         +6 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 Paralyze

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 3 Paralyze

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
If target has 8+ [Tremor], Skill Power +2  
Moneta 1: [On Hit] Inflict 3 Paralyze

#### Umiejętność 2 (×2): Quake Rounds

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          4 |         +2 |      3 |           −1 |    1 |
|          3 | Gloom  | Blunt |          4 |         +3 |      3 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 Attack Power Down  
Moneta 2: Spend 1 Ammo  
[On Hit] Inflict 4 [Tremor]  
Moneta 3: Spend 1 Ammo  
[On Hit] Inflict 4 [Tremor]

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 1 Attack Power Down  
Moneta 2: Spend 1 Ammo  
[On Hit] Inflict 8 [Tremor]; Inflict +2 [Tremor] Count  
Moneta 3: Spend 1 Ammo  
[On Hit] Inflict 8 [Tremor]; Inflict +2 [Tremor] Count

#### Umiejętność 3 (×1): Suppress

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Blunt |          4 |         +2 |      4 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 1: [On Hit] Trigger [Tremor Burst]  
Moneta 2: Spend 1 Ammo  
[On Hit] Inflict 4 Rupture; Inflict +2 Rupture Count  
Moneta 3: Spend 1 Ammo  
[On Hit] Inflict 4 Rupture; Inflict +2 Rupture Count  
Moneta 4: Spend 1 Ammo  
[On Hit] Inflict 5 Fragile

*Od ulepszenia 4:* If target has 5+ [Tremor] Count, Coin Power +1  
Moneta 1: [On Hit] Trigger [Tremor Burst]  
Moneta 2: Spend 1 Ammo  
[On Hit] Inflict 4 Rupture; Inflict +2 Rupture Count  
Moneta 3: Spend 1 Ammo  
[On Hit] Inflict 4 Rupture; Inflict +2 Rupture Count  
Moneta 4: Spend 1 Ammo  
[On Hit] Inflict 5 Fragile

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +5 |      1 |           +5 |    1 |
|          4 | Glut.   | obrona: blok |         10 |         +8 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
At 0 Ammo, gain 2 more Aggro

#### Pasywka bojowa: Eye for Weakness

*od ulepszenia 2; rezonans 3× Glut.*

Attacks inflict 1 Tremor in a won clash.

#### Pasywka wsparcia: By the Manual

*od ulepszenia 3; rezonans 2× Glut.*

1 ally with the slowest Speed gains +2 guard skill final Power.

#### Kwestie

- **Identity Acquisition:** Ishmael speaking. Is there anything I can help you with?
- **Morning Greeting:** Ah, I was… doing my morning routine. I need to warm up my body for what’s to come.
- **Afternoon Greeting:** I make sure to have a balanced diet at all times. True professionals are not picky eaters.
- **Evening Greeting:** Did you have an untroubled day, Manager? It looks like I can finally rest.
- **Chatter #1:** I know better than anyone about efficient mission planning and reconnaissance.
- **Chatter #2:** One of the key qualities a manager must possess is the ability to utilize the ace members of their team.
- **Chatter #3:** When carrying out missions, there’s nothing worse than charging in without a thought—like a certain someone. You need to anticipate every variable.
- **Post-Uptie Chat 1:** I know—I know I can be obsessive about preplanning at times. In my defense, however, you should be well aware that even a small mistake can lead to discordance and consequently a total wipeout.
- **Post-Uptie Chat 2:** Occasionally… your capabilities reassure me, Manager. But at the same time, it leaves me with this empty feeling. Thinking about my old teammates—they couldn’t even be given a proper burial…
- **Uptying:** A promotion? Yes, I was aware of it. …I do suppose I owe you some thanks.
- **Idle:** Sigh… Have you gone off to clean up after the others again?
- **Deployment:** Mission confirmed, now on stand-by.
- **Stage Entry:** Preparations are complete. Awaiting orders.
- **Viewed in Battle:** …Wilco.
- **Commencing Attack:** Engaging the target.
- **Enemy Stagger:** Target incapacitated.
- **Staggered:** Ah!
- **Enemy Killed:** Target neutralization confirmed.
- **Ally Death:** …Medic, don’t we have a medical team?
- **Check Passed:** Ahem, reporting in that we’re all clear.
- **Check Failed:** Mission status… failure.
- **Victory Cry:** Mission complete. Returning to base per procedure. Out.
- **Extra Conditions Fulfilled:** This could earn me a medal… Ah, disregard this transmission! Mission complete. I-Ishmael, out!
- **Defeat Wail:** My methodology was flawless. If you’re looking for a reason we failed, kindly search elsewhere.

### 00 Lobotomy E.G.O::Sloshing — Ishmael
Season 2: Reminiscence

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 2: Reminiscence                                    |
| HP                        | 90 (+3,1 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 1–6 / 2–6 / 2–7 / 2–7                                     |
| Poziom obrony             | poziom +5                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 50% / 20%                                                 |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | E.G.O Gear, Technology Liberation Alliance                |
| Słowa kluczowe            | Tremor, Rupture                                           |
| Data aktualizacji         | 20230615                                                  |

#### Umiejętność 1 (×3): It's Heavy...!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Gloom  | Blunt |          4 |         +6 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* Moneta 1: [Heads Hit] Inflict 1 [Tremor]  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
[Clash Lose] Inflict 2 [Tremor] and 2 Rupture  
Moneta 1: [Heads Hit] Inflict 1 [Tremor]  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count

#### Umiejętność 2 (×2): It's Churning...!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          4 |         +4 |      2 |           −1 |    1 |
|          3 | Wrath  | Blunt |          5 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 [Tremor]  
Moneta 2: [Heads Hit] Inflict 2 [Tremor]

*Od ulepszenia 2:* Moneta 1: [On Hit] Inflict 1 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
[Clash Lose] Inflict 3 [Tremor] and 3 Rupture  
Moneta 1: [On Hit] Inflict 1 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]

#### Umiejętność 3 (×1): Corrosive Splash

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Blunt |          6 |        +16 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Trigger [Tremor Burst]  
After triggering [Tremor Burst], reduce [Tremor] Count by 4. Inflict 5 Rupture

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn  
[Clash Lose] Inflict 5 [Tremor] and 5 Rupture  
Moneta 1: [On Hit] Trigger [Tremor Burst]  
After triggering [Tremor Burst], reduce [Tremor] Count by 4. Inflict 5 Rupture

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Gloom   | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 4:* [On Use] Gain +4 Aggro to this Skill Slot next turn

#### Pasywka bojowa: Filling Fluid

*od ulepszenia 2; posiadane 3× Gloom*

If this unit fails to deal HP damage using attack skills in a turn, gain a Shield equal to 5% of Max HP next turn. (Max 30)

#### Pasywka bojowa: Filling Fluid

*od ulepszenia 4; posiadane 3× Gloom*

If this unit fails to deal HP damage using attack skills in a turn, gain a Shield equal to 10% of Max HP next turn. (Max 30)

#### Pasywka wsparcia: Corrosive Slime

*od ulepszenia 3; posiadane 4× Gloom*

When 1 ally with the fastest Speed triggers Tremor Burst, they inflict 2 Rupture.

#### Kwestie

- **Identity Acquisition:** Haah... Please hold that laughter. Does it look like I wore this because I liked it?
- **Morning Greeting:** It's morning, and I already feel like ass... Oh, sorry, did you hear that? But... it really is true.
- **Afternoon Greeting:** You know, this sticky thing tastes awful. How do I know...? I couldn't be bothered to take it off during lunchtime, and... let's stop here.
- **Evening Greeting:** Upsides, you ask... Check this out. The wings glow. Don't have to turn on the lights at night. I guess that's the one upside it has.
- **Chatter #1:** Weirdly enough... while it drags my mood down to the bottom of the barrel, it's not actually as heavy as it looks.
- **Chatter #2:** Ahah! ...L-Leave me alone, please... Haah, I keep laughing like drunkards ever since I put this on. It sucks.
- **Chatter #3:** ...How many times do you have to ask? I can't fly. I mean, look how small these wings are, and... Haah, forget it.
- **Post-Uptie Chat 1:** Mmm... A glass of fairy wine... What makes me keep saying this stuff? Manager! You know the answer, right?!
- **Post-Uptie Chat 2:** I still don't know why I have to use this thing... but, it does get more familiar as I keep using it. No! I am NOT talking about this jelly-like thing, I specifically mean the weapon!
- **Uptying:** Oh, joy... I get recognition for this nonsense... Not sure how I should feel about it.
- **Idle:** Haah... I don't even feel like sitting, this thing sticks to chairs if I try...
- **Deployment:** Let's go free some technology. I'm not too used to this, so... I might be a bit slow.
- **Stage Entry:** Ugh... It's gooey.
- **Viewed in Battle:** Not in the mood, please make it short.
- **Commencing Attack:** Here I go!
- **Enemy Stagger:** A toast! ...I mean, a clean hit, right?
- **Staggered:** Bwegh...
- **Enemy Killed:** Knocked out by the booze.
- **Ally Death:** Bah... You had to keep being sticky... to the bitter end...
- **Check Passed:** Observing with gluey tenacity paid off.
- **Check Failed:** Ugh, it's this thing's fault for getting in the way.
- **Victory Cry:** Phew. That's dealt with somehow. ...This will help free more technologies, right?
- **Extra Conditions Fulfilled:** Ahah! Now that that's done, let's drink some fairy... Oh, there I go again with the twaddle... Let's get back.
- **Defeat Wail:** Damn it... We've failed to liberate. Nothing is working out.

### 000 Liu Assoc. South Section 4 — Ishmael
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 79 (+2,73 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | Fixer, Liu Association                                    |
| Słowa kluczowe            | Burn                                                      |
| Data aktualizacji         | 20230706                                                  |

#### Umiejętność 1 (×3): Red Kick

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lust   | Blunt |          4 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn

*Od ulepszenia 2:* If target has 3+ [Burn], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn

*Od ulepszenia 4:* Coin Power +1 for every 3 Burn on target (Max 2)  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn

#### Umiejętność 2 (×2): Frontal Assault

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          4 |         +2 |      3 |           +2 |    1 |
|          3 | Wrath  | Blunt |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [On Hit] If target has 6+ [Burn], inflict 2 Burn Count

*Od ulepszenia 2:* If target has 6+ [Burn], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [On Hit] If target has 6+ [Burn], inflict 2 Burn Count

*Od ulepszenia 4:* Coin Power +1 for every 6 Burn on target (Max 2)  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [On Hit] If target has 6+ [Burn], inflict 2 Burn Count

#### Umiejętność 3 (×1): Inner Gate Elbow Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          3 |         +3 |      4 |           +2 |    1 |

*Od ulepszenia 1:* If target has 6+ Burn and Burn Count, deal +30% damage  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [On Hit] Inflict +2 Burn Count  
Moneta 4: [Attack End] If target is Staggered or defeated, gain 1 Plus Coin Boost next turn

*Od ulepszenia 4:* If target has 6+ Burn and Burn Count, deal +50% damage  
Moneta 1: [On Hit] Inflict 1 Burn  
Moneta 2: [On Hit] Inflict 1 Burn  
Moneta 3: [On Hit] Inflict +2 Burn Count  
Moneta 4: [Attack End] If target is Staggered or defeated, gain 1 Plus Coin Boost next turn

#### Obrona: Counter

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | obrona: kontra |          9 |         +7 |      1 |           +2 |    1 |

Moneta 1: [On Hit] Inflict +1 Burn Count

#### Pasywka bojowa: Intense Blaze

*od ulepszenia 2; rezonans 3× Wrath*

Deal +10% Blunt damage for every 3 Burn Count on target. (Max 30%)

#### Pasywka wsparcia: Intense Blaze

*od ulepszenia 3; posiadane 6× Wrath*

1 ally with the slowest Speed deals +5% Blunt damage for every 3 Burn Count on target. (Max 15%)

#### Kwestie

- **Identity Acquisition:** You called me? Ow, my tongue's burning... Right, how can I help?
- **Morning Greeting:** As often as we get physical... we still have paperwork to take care of in the morning. There are meetings, too.
- **Afternoon Greeting:** Alright~ Let's go eat something first. You aren't gonna follow along if it's beef noodles again? I mean, what other place around here serves meals that good?
- **Evening Greeting:** Haah... Maybe I should wear sunglasses for night training. All the flickering flames are hard on my eyes.
- **Chatter #1:** This venue? Sure, I go often. I'm a regular.
- **Chatter #2:** This clothing's embroidery was made with moonlight stones. I heard higher sections get more of these fancyworks.
- **Chatter #3:** We look like we get along fine? Well... I see how you get that impression. We gather up and rub shoulders with each other pretty much all the time, after all. Hmph, and yet they won't join me to dine nearly as often.
- **Post-Uptie Chat 1:** Liu Association offers opportunities to learn all kinds of martial arts and techniques, Bajiquan was my personal favorite.
- **Post-Uptie Chat 2:** Ah... You wanna know how we deal with sharp weapons? Heh, this jacket isn't easily penetrated by the likes of them. The fabric used by my coworkers in higher sections can stop even more, I think?
- **Uptying:** ...I see. I'll get busier, won't I. Well, I'll be training myself to prepare for it.
- **Idle:** Hmm... Should I look up... what to eat next?
- **Deployment:** I'm with you.
- **Stage Entry:** I'll take the front.
- **Viewed in Battle:** Keep your distance. You'll get yourself hurt.
- **Commencing Attack:** I'll end this in a moment.
- **Enemy Stagger:** That's one...
- **Staggered:** Kgh...
- **Enemy Killed:** Down the gutter!
- **Death:** Agh... I could... really use... a bowl of beef... noodles.
- **Check Passed:** This is no trouble at all.
- **Check Failed:** Tch... I've failed.
- **Victory Cry:** This... wasn't too bad, don't you think?
- **Extra Conditions Fulfilled:** Whew~ That was a job well done. Wanna have some beef noodles on the way back?
- **Defeat Wail:** I'll need... more experience and training, it seems...

### 000 Molar Boatworks Fixer — Ishmael
Season 2: Reminiscence [Event]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 2: Reminiscence [Event]                            |
| HP                        | 70 (+2,4 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–6 / 3–6 / 3–6                                     |
| Poziom obrony             | poziom −2                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×0,5 (Endure), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | Fixer, Molar Office                                       |
| Słowa kluczowe            | Sinking, Tremor                                           |
| Data aktualizacji         | 20230727                                                  |

#### Umiejętność 1 (×3): Ready to Crush

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Pierce |          3 |         +3 |      2 |           +3 |    1 |
|          3 | Pride  | Pierce |          4 |         +3 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Gain +3 Tremor Count  
Moneta 2: [Heads Hit] Inflict +2 Sinking Count

*Od ulepszenia 2:* [On Use] Gain +3 Tremor Count  
Moneta 1: [On Hit] Gain +3 Tremor Count  
Moneta 2: [Heads Hit] Inflict +2 Sinking Count

*Od ulepszenia 4:* [On Use] Gain +3 Tremor Count  
Moneta 1: [On Hit] Gain +3 Tremor Count  
Moneta 2: [On Hit] Inflict +2 Sinking Count

#### Umiejętność 2 (×2): Explosive Blast

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Sloth  | Pierce |          5 |         +5 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict +2 Tremor Count  
Moneta 2: [On Hit] Inflict 6 Sinking  
Moneta 2: [Heads Hit] Inflict 2 Defense Level Down next turn

*Od ulepszenia 2:* At 5+ Tremor Count, Coin Power +1  
Moneta 1: [On Hit] Inflict +3 Tremor Count  
Moneta 1: [On Hit] Gain +2 Tremor Count  
Moneta 2: [On Hit] Inflict 6 Sinking  
Moneta 2: [On Hit] Inflict 3 Defense Level Down next turn

*Od ulepszenia 4:* At 5+ Tremor Count, Coin Power +1  
Moneta 1: [On Hit] Inflict +3 Tremor Count  
Moneta 1: [On Hit] Gain +2 Tremor Count  
Moneta 2: [On Hit] Inflict 6 Sinking  
Moneta 2: [On Hit] Inflict 4 Defense Level Down next turn

#### Umiejętność 3 (×1): Risky Judgement

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Pierce |          3 |         +5 |      3 |           +5 |    1 |

*Od ulepszenia 3:* At 5+ Tremor Count, Coin Power +1  
If target has 6+ Sinking, deal +20% damage  
Moneta 1: [On Hit] Inflict +5 Sinking Count  
Moneta 2: [On Hit] Inflict 3 Sinking  
Moneta 2: [On Hit] Spend 5 Tremor Count to inflict 1 Fragile next turn  
Moneta 3: [On Hit] Inflict 3 Sinking  
Moneta 3: [On Hit] Spend 5 Tremor Count to inflict 2 Fragile next turn

*Od ulepszenia 4:* Coin Power +1 for every 5 Tremor Count on self (Max 2)  
If target has 6+ Sinking, deal +40% damage  
Moneta 1: [On Hit] Inflict +5 Sinking Count  
Moneta 2: [On Hit] Inflict 3 Sinking  
Moneta 2: [On Hit] Spend 5 Tremor Count to inflict 1 Fragile next turn  
Moneta 3: [On Hit] Inflict 3 Sinking  
Moneta 3: [On Hit] Spend 5 Tremor Count to inflict 2 Fragile next turn

#### Obrona: Nimble Steps

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |         10 |         +4 |      1 |           −2 |    1 |
|          4 | Pride   | obrona: unik |         10 |         +4 |      1 |           −2 |    1 |

[On Use] Gain 2 Rupture Protection (6 times per turn)

#### Pasywka bojowa: Crushin' Crabs

*od ulepszenia 2; posiadane 3× Pride*

On Hit against a target that has [Tremor], inflict +1 Sinking Count

#### Pasywka wsparcia: Crab Driver

*od ulepszenia 3; posiadane 4× Pride*

When an ally that has the lowest Max HP hits with Heads Coins, they inflict +1 Sinking Count when inflicting Tremor Count on their target with Coin effects.

#### Kwestie

- **Identity Acquisition:** Haah, keep your distance. I still have loads of crabs to hunt. Plus... you do NOT want crab guts on you.
- **Morning Greeting:** Early bird gets the worm, you know. And the dinner. And the time for drinking.
- **Afternoon Greeting:** Phew... It's sweltering. Seriously. Wanna know what's more? Come midday, this place gets awful humid and begins to reek of fish. It's infuriating.
- **Evening Greeting:** Well, the sun's gone down, and it's about time I went home for the day. And guess what? Today I pop the cork off my secret wine! Hehe.
- **Chatter #1:** If only the weather was a bit cooler. Ugh...
- **Chatter #2:** Hey... Be careful with that crab driver. It's got a makeshift mod with scraps, so it could break your bones if you're not careful.
- **Chatter #3:** Oh, what am I doing? Uh, we have to pull the scraps off the trash crabs first before processing them... That's how we make new stuff with the scrap, run the workshop, and cook us up dinner.
- **Post-Uptie Chat 1:** Now that I think about it... the big one once crawled all the way up to our workshop. It killed everyone that helped us get started and... just left. I don't harbor any hatred against it, though. The big guy, me, we're both just fighting to survive. ...I don't even know if it's the same one, either.
- **Post-Uptie Chat 2:** Hmph~ Quit being a teetotaler and join us sometimes, huh?
- **Uptying:** Hup... I made a few modifications to the crab driver. I might try using this one to get the big guy.
- **Idle:** Whew... it's so hot out here...
- **Deployment:** Grab your tools, everyone.
- **Stage Entry:** Ready to dive.
- **Viewed in Battle:** What's up?
- **Commencing Attack:** I'll harpoon and crack you open.
- **Enemy Stagger:** How's that? Painful, I'm sure.
- **Staggered:** Oww...
- **Enemy Killed:** Crushed it.
- **Death:** Ah... Haa... Is this... the end?
- **Check Passed:** Nice, I did it!
- **Check Failed:** Man, I'm not sure about this...
- **Victory Cry:** Come on, let's go home 'n clean and rest up.
- **Extra Conditions Fulfilled:** Hmm... This'll be pretty lucrative. How about we barbecue some land animal for once?
- **Defeat Wail:** Sigh... Now I gotta pay the penalty fees, don't I?

### 000 The Pequod Captain — Ishmael
Season 3: Bon Voyage

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 3: Bon Voyage                                      |
| HP                        | 68 (+2,3 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 4–5 / 4–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom −3                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | The Pequod                                                |
| Słowa kluczowe            | Bleed, Burn, Poise                                        |
| Data aktualizacji         | 20240208                                                  |

#### Umiejętność 1 (×3): To Me!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Pierce |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Envy   | Pierce |          3 |         +4 |      2 |           +3 |    1 |
|          4 | Envy   | Pierce |          4 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] Next turn, the leftmost Skill Slot of 1 other ally with the highest Max HP gains +(highest Reson.) [Aggro] (Once per turn)  
Moneta 2: [Heads Hit] Inflict 2 Bleed

*Od ulepszenia 2:* [On Use] Next turn, the leftmost Skill Slot of 1 other ally with the highest Max HP gains +(highest Reson.) [Aggro] (Once per turn)  
- At 4+ highest A-Reson., apply 1 Protection to the ally next turn when they gain Aggro (Once per turn)  
Moneta 2: [On Hit] Inflict 2 Bleed

*Od ulepszenia 4:* [Combat Start] Apply 2 Defense Level Up to 2 allies adjacent to this unit on the Dashboard  
[On Use] Next turn, the leftmost Skill Slot of 1 other ally with the highest Max HP gains +(highest Reson.) [Aggro] (Once per turn)  
- At 4+ highest A-Reson., apply 1 Protection to the ally next turn when they gain Aggro (Once per turn)  
Moneta 2: [On Hit] Inflict 2 Bleed

#### Umiejętność 2 (×2): Pursue Them to the End!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Pierce |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] Every Reson. of the highest Reson. adds 10% chance that this unit orders the ally on its immediate right(on the Dashboard) to use [Assist Attack] this turn.  
Moneta 2: [Heads Hit] Inflict 1 Bleed  
Moneta 3: [Heads Hit] Inflict 1 Burn

*Od ulepszenia 2:* [On Use] Every Reson. of the highest Reson. adds 15% chance that this unit orders the ally on its immediate right(on the Dashboard) to use [Assist Attack] this turn.  
- At 4+ highest A-Reson., apply 1 Damage Up to the ally  
- At 4+ Pride A-Reson., apply 1 additional Pride Power Up  
Moneta 2: [On Hit] Inflict 1 Bleed  
Moneta 3: [On Hit] Inflict 1 Burn

*Od ulepszenia 4:* [Combat Start] Apply 3 Offense Level Up to 2 allies adjacent to this unit on the Dashboard  
[On Use] Every Reson. of the highest Reson. adds 20% chance that this unit orders the ally on its immediate right(on the Dashboard) to use [Assist Attack] this turn.  
- At 4+ highest A-Reson., apply 2 Damage Up to the ally  
- At 4+ Pride A-Reson., apply 2 additional Pride Power Up  
Moneta 2: [On Hit] Inflict 2 Bleed  
Moneta 3: [On Hit] Inflict 1 Burn

#### Umiejętność 3 (×1): Harpoon of Obsession

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Pierce |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* Deal more damage based on target's missing HP (+0.2% damage per 1% missing HP, max +20%)  
[Attack End] If target is Staggered or defeated, (1+(highest A-Reson./2)) allies with the least SP heal 10 SP, gain 2 Poise, and +4 Poise Count. (2 times max. Max # of allies that can be healed: 4)  
Moneta 2: [On Hit] Inflict +1 Bleed Count  
Moneta 3: [On Hit] Inflict 2 Bleed  
Moneta 4: [On Hit] Inflict +1 Burn Count

*Od ulepszenia 4:* Deal more damage based on target's missing HP (+0.3% damage per 1% missing HP, max +30%)  
Coin Power +1 for every 5 [Bleed] on target (Max 2)  
[Attack End] If target is Staggered or defeated, (1+(highest A-Reson./2)) allies with the least SP heal 10 SP, gain 2 Poise, and gain +4 Poise Count. (4 times max. Max # of allies that can be healed: 4)  
Moneta 2: [On Hit] Inflict +1 Bleed Count  
Moneta 3: [On Hit] Inflict 2 Bleed  
Moneta 4: [On Hit] Inflict +1 Burn Count

#### Obrona: Do Not Fear

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |
|          4 | Pride   | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [On Use] Heal 3 SP for 2 allies adjacent to this unit on the Dashboard (2 times max)

*Od ulepszenia 4:* [On Use] Heal 5 SP for 2 allies adjacent to this unit on the Dashboard (2 times max)

#### Pasywka bojowa: Hour of the Hunt

*od ulepszenia 1*

If the target is a \<Lake Entity>, deal +10% damage

#### Pasywka bojowa: Hour of the Hunt

*od ulepszenia 2*

If the target is a \<Lake Entity>, deal +10% damage

#### Pasywka bojowa: Captain of the Pequod

*od ulepszenia 2; rezonans 3× Pride*

Attack End: If the enemy is defeated after this unit's attack,  
- gain [Heated Gas Harpoon] next turn.  
- 1 other ally with the least SP heals 7 SP.  
- If the ally is from The Pequod, heal an additional 5 SP.

#### Pasywka bojowa: Hour of the Hunt

*od ulepszenia 4*

If the target is a \<Lake Entity>, deal +10% damage

#### Pasywka bojowa: Captain of the Pequod

*od ulepszenia 4; rezonans 3× Pride*

- Attack End: If the enemy is defeated after this unit's attack,  
- gain 4 Poise, +2 Poise Count. Then, gain [Overheated Gas Harpoon] next turn.  
- 2 other allies with the least SP heal 7 SP and gain 4 Poise.  
- If the allies are from The Pequod, heal an additional 5 SP. Then, once per turn, apply 1 Pierce Power Up next turn.

#### Pasywka wsparcia: Captain's Orders

*od ulepszenia 3; rezonans 3× Pride*

1 ally with the highest SP gains 2 Poise when the target is defeated after that unit's attack (2 times per turn)

#### Pasywka wsparcia: Captain's Orders

*od ulepszenia 4; rezonans 3× Pride*

Attack End: 1 ally with the highest SP gains 2 Poise and +2 Poise Count when the target is defeated after that unit's attack (2 times per turn)

#### Kwestie

- **Identity Acquisition:** Welcome aboard, greenhorn! You are able-bodied and ready for the voyage, I trust?
- **Morning Greeting:** Do not dilly-dally! If I see one slacker among you, I'll tie them to the mast myself! It's a morning, not a mourning; look alive, men!
- **Afternoon Greeting:** How do you like the taste of that Mermaid fin jerky? You better enjoy it. It'll be our main source of sustenance for a good while. Heh.
- **Evening Greeting:** The hour may be late, but do not let your guard down. The Waves can come crashing in at any moment—day or night. Keep your eyes wide open, am I clear?
- **Chatter #1:** We do not fear the unfathomable horrors of the sea! Stand tall! Give them a toothy grin and a wild guffaw! That is what it means to be a crew of the Pequod!
- **Chatter #2:** None shall enter the Captain's quarters! If you have something to share—share it with the navigator. I grow tired of listening to fools whining, cowering at the Waves of the Great Lake.
- **Chatter #3:** Whales are... magnificent yet mysterious monsters. Consider it a great honor that you are allowed to hunt them beside me... Hah, I daresay that my fervor for Whaling is unmatched!
- **Post-Uptie Chat 1:** Harpooneers! Fasten your harpoons! Helmsmen, right hard rudder! OARSMEN!! Pull yourselves together and ROW!!!
- **Post-Uptie Chat 2:** All hands, heed my command! ... Our finest hour is upon us! Tonight, we hunt the Whale! Tonight, we hunt the All-Withering Crimson Whale!
- **Uptying:** Thunder and lightning... Yes, the battle of our lifetimes will soon be upon us! We will hunt the Whale of all evils! Hahahahahaha!
- **Idle:** Haah... These are good winds. I enjoy this particular calm before the storm.
- **Deployment:** Set course toward the Whale.
- **Stage Entry:** Light the gases and fire up the engines!
- **Viewed in Battle:** Focus on the Whale if you have the time to flap your gums!
- **Commencing Attack:** All hands! CHARGE!
- **Enemy Stagger:** Our foes cower! This is our opportunity to turn the tide!
- **Staggered:** Hngh...! Hold your stations! The foe has its eyes on me—use this opportunity to strike them!
- **Enemy Killed:** Good! Do not stop until we have slaughtered every last one of them! We shall seek no respite until it is done!
- **Death:** I-I am Captain Ishmael! I will not fall... here...!
- **Check Passed:** Of course. Has my compass ever led you astray?
- **Check Failed:** Dammit... The fault lies with you, Manager!
- **Victory Cry:** Hail not at this mediocre outcome! Set your sights beyond this puerile victory; our Whale is greater, more evil than this!
- **Extra Conditions Fulfilled:** Not bad, not bad at all... But we are still yet to reach the Whale! Fire the gas turbines again, men! And—
- **Defeat Wail:** You useless wretches! You dare fall to your knees here? I do not recall ordering any of you to be defeated!

### 00 Edgar Family Butler — Ishmael
Season 4: Clear All Cathy

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 4: Clear All Cathy                                 |
| HP                        | 73 (+2,51 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom −1                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Fixer, Edgar Family                                       |
| Słowa kluczowe            | Poise, Sinking                                            |
| Data aktualizacji         | 20240418                                                  |

#### Umiejętność 1 (×3): Sweeping Redirection

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Blunt |          2 |         +4 |      2 |           +1 |    1 |
|          3 | Sloth  | Blunt |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 2:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +1  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [On Crit] Gain 1 [Haste] next turn

#### Umiejętność 2 (×2): Housekeeping

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Slash |          3 |         +5 |      2 |           +1 |    1 |
|          3 | Glut.  | Slash |          4 |         +5 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 1 [Haste] next turn  
Moneta 1: [On Hit] Inflict 2 [Defense Level Down]  
Moneta 2: [On Hit] Inflict 4 [Sinking]

*Od ulepszenia 2:* [On Use] Gain +2 [Poise] Count  
[Clash Win] Gain 2 [Poise]  
Moneta 1: [On Hit] Gain 1 [Haste] next turn  
Moneta 1: [On Hit] Inflict 2 [Defense Level Down]  
Moneta 2: [On Hit] Inflict 4 [Sinking]

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +1  
[On Use] Gain +2 [Poise] Count  
[Clash Win] Gain 2 [Poise]  
Moneta 1: [On Hit] Gain 1 [Haste] next turn  
Moneta 1: [On Crit] Inflict 1 [Bind] next turn  
Moneta 1: [On Hit] Inflict 2 [Defense Level Down]  
Moneta 2: [On Hit] Inflict 4 [Sinking]

#### Umiejętność 3 (×1): Restraining Technique

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Slash |          4 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [On Use] Gain 6 [Poise]  
Moneta 1: [On Hit] Inflict +3 [Sinking] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 1 [Bind] next turn  
Moneta 3: [On Hit] Inflict 1 [Slash Fragility] next turn

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +1  
[On Use] Gain 6 [Poise]  
Moneta 1: [On Hit] Inflict +3 [Sinking] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Bind] next turn  
Moneta 3: [On Hit] Inflict 1 [Slash Fragility] next turn

#### Obrona: Evade

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          2 |        +10 |      1 |           −1 |    1 |
|          4 | Gloom   | obrona: unik |          3 |        +10 |      1 |           −1 |    1 |

*Od ulepszenia 4:* [On Evade] Heal 5 SP (once per turn)

#### Pasywka bojowa: Deep Cleaning

*od ulepszenia 2; posiadane 5× Gloom*

If this unit Critically Hits against targets with Slower Speed than this unit's, inflict 1 additional Potency for negative effects using its Skills (3 times per turn)

#### Pasywka wsparcia: Loyal Supporter

*od ulepszenia 3; posiadane 5× Gloom*

When 1 ally with the fastest Speed attacks a target that has [Sinking], deal +0.5% damage for every 1 [Sinking] on target (max 10%)

#### Pasywka wsparcia: Loyal Supporter

*od ulepszenia 4; posiadane 5× Gloom*

When 1 ally with the fastest Speed attacks a target that has [Sinking], deal +1% damage for every 1 [Sinking] on target (max 20%)

#### Kwestie

- **Identity Acquisition:** Oh, there's some dust left here. Remember. Our Master has respiratory issues, so... No, I'll do it myself.
- **Morning Greeting:** Good morning, Master. I hope you had a restful sleep. Remember, you have an appointment to attend to after breakfast. Make sure to partake in every meal to keep yourself energized.
- **Afternoon Greeting:** As per your orders, we focused on cleaning the front gate in anticipation of the guests arriving for the luncheon. Oh, that red stain on the gravel are just leftover marks from dealing with last night's uninvited gue— I'll take care of it right away.
- **Evening Greeting:** I'm on the night watch duty tonight. I can assure you that any issues that may arise will be quickly and silently taken care of. I will try my utmost so that you may have a restful night, Master.
- **Chatter #1:** Perhaps you could indulge less... in drinking. Should Lady Ryōshū find out about this, she'll confiscate every bottle of liquor in the manor. If you're having trouble with going to sleep, I will give word to the kitchen staff to prepare a hearty late night snack.
- **Chatter #2:** Lady Ryōshū's been on edge as of late... probably because the hunt is coming up so soon. I've polished my knives and forks so many times that I can practically use them like mirrors.
- **Chatter #3:** I know it's pretty cold outside, but do keep your windows open when the winds aren't as wild. You need as much fresh air as you can get, Master. Your health won't ever improve otherwise. ... If it is all right with you, would you mind spending a short while in the reception room? I will warm the room in your absence.
- **Post-Uptie Chat 1:** They won't even have the time to look away. Any interloper who dares to tread our Master's land... I'll slice & dice them to pieces like a nice plate of steak bites.
- **Post-Uptie Chat 2:** We're gathering for the hunt, huh... Of course, I'll join. For our Master's safety, for the success of the hunt... I will see my mission to the end through the wuthering storm.
- **Uptying:** I am a Butler in the employment of your household. What else could I possibly provide other than the utmost competence? I will clean up every fool who seeks to take advantage of your sickness.
- **Idle:** ... Master? Would you please consider standing elsewhere? It's... difficult to clean the room with you standing in the middle. This way, please...
- **Deployment:** Housekeeping time.
- **Stage Entry:** Butler dimensional attache case at the ready.
- **Viewed in Battle:** Yes? Is there anything I can help you with?
- **Commencing Attack:** I'll dust them.
- **Enemy Stagger:** Even the old, crusty dirt...
- **Staggered:** Hah...!
- **Enemy Killed:** ... Gets dusted in the end.
- **Death:** Apolo...gies... Master. I failed... my mission...
- **Check Passed:** But of course. I am a competent Butler.
- **Check Failed:** T-this is... my apologies.
- **Victory Cry:** We made a bit of a ruckus, but we put them all in the bin. Though I'm not sure if this will be to Lady Ryōshū's satisfaction.
- **Extra Conditions Fulfilled:** Didn't even leave a speck of dust behind. I'm sure Master won't even notice what happened overnight.
- **Defeat Wail:** Guess I'm due for another scolding from Lady Ryōshū. Well, what can I do?

### 000 Zwei Assoc. West Section 3 — Ishmael
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 93 (+3,21 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–5 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +5                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 55%                                                       |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Fixer, Zwei Association                                   |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20241003                                                  |

#### Umiejętność 1 (×3): Zwei Knight's Greatsword Form

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          3 |         +3 |      2 |           +0 |    1 |
|          3 | Pride  | Blunt |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 4 [Tremor] Count on self (max 2)  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Gain 1 [Defense Level Up] next turn  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Gain 1 [Defense Level Up] next turn

*Od ulepszenia 2:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 3 [Tremor] Count on self (max 2)  
[On Use] At 4+ [Defense Level Up], Base Power +1  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Gain 2 [Defense Level Up] next turn  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Gain 2 [Defense Level Up] next turn

*Od ulepszenia 4:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 3)  
[On Use] Base Power +1 for every 4 [Defense Level Up] (max 2)  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Gain 2 [Defense Level Up] next turn  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Gain 2 [Defense Level Up] next turn

#### Umiejętność 2 (×2): Can't Let You Through.

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          3 |         +3 |      3 |           +1 |    1 |
|          3 | Envy   | Blunt |          4 |         +3 |      3 |           +1 |    1 |
|          4 | Envy   | Blunt |          4 |         +4 |      3 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 3)  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Gain 3 [Defense Level Up] next turn  
Moneta 3: [On Hit] Inflict [Tremor] equal to (([Tremor] Count on self)/2) (max 2)  
Moneta 3: [On Hit] At 10+ [Defense Level Up], inflict 1 [Attack Power Down]

*Od ulepszenia 2:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 4)  
[On Use] At 5+ [Defense Level Up], Coin Power +1  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [On Hit] Inflict 3 [Tremor]  
Moneta 2: [On Hit] Gain 3 [Defense Level Up] next turn  
Moneta 3: [On Hit] Inflict [Tremor] equal to (([Tremor] Count on self)/2) (max 3)  
Moneta 3: [On Hit] At 10+ [Defense Level Up], inflict 1 [Attack Power Down]

*Od ulepszenia 4:* [On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 5)  
[On Use] At 4+ [Defense Level Up], Coin Power +1  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [On Hit] Inflict 4 [Tremor]  
Moneta 2: [On Hit] Gain 4 [Defense Level Up] next turn  
Moneta 3: [On Hit] Inflict [Tremor] equal to (([Tremor] Count on self)/2) (max 4)  
Moneta 3: [On Hit] At 8+ [Defense Level Up], inflict 1 [Attack Power Down]

#### Umiejętność 3 (×1): Ward

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Blunt |          4 |         +4 |      3 |           +2 |    1 |
|          4 | Glut.  | Blunt |          5 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 3:* [On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 3)  
[On Use] If this unit is in [Defensive Stance], deal +50% damage  
[On Use] Coin Power +1 for every 4 [Defense Level Up] on self (max 2)  
[On Use] Gain +8 [Aggro] to this Skill Slot next turn  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Consume all [Tremor] Count on self, and inflict the value of the Count consumed as [Tremor] on target. (max 10)  
- Deal +(excess [Tremor] x 1.5)% damage (max 30%)  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit is in [Defensive Stance], trigger [Tremor Burst]; then, reduce the target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] Gain 1 [Defense Level Up] for every 2 [Tremor] Count on self (max 5)  
[On Use] If this unit is in [Defensive Stance], deal +70% damage  
[On Use] Coin Power +1 for every 4 [Defense Level Up] on self (max 4)  
[On Use] Gain +10 [Aggro] to this Skill Slot next turn  
[Clash Win] Gain +3 [Tremor] Count  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Consume all [Tremor] Count on self, and inflict the value of the Count consumed as [Tremor] on target. (max 20)  
- Deal +(excess [Tremor] x 5)% damage (max 50%)  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit is in [Defensive Stance], trigger [Tremor Burst]; then, reduce the target's [Tremor] Count by 1

#### Obrona: Your Shield

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          3 |         +8 |      1 |           +5 |    1 |
|          4 | Pride   | obrona: blok |          3 |        +12 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
[Combat Start] Gain 2 [Defensive Stance]. (once per turn)  
[On Use] Gain +10 [Tremor] Count (once per turn)  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
[Combat Start] Gain 2 [Defensive Stance]. (once per turn)  
[On Use] Gain +10 [Tremor] Count (once per turn)  
[Clash Win] Trigger [Tremor Burst]  
Moneta 1: [Unbreakable Coin]

#### Pasywka bojowa: Shock-nullifying Greatsword

*od ulepszenia 2; posiadane 5× Pride*

At Combat Start, gain [Defense Level Up] equal to [Tremor] Count on self (max 5)

#### Pasywka bojowa: Shock-nullifying Greatsword

*od ulepszenia 4; posiadane 5× Pride*

At Combat Start, gain [Defense Level Up] equal to [Tremor] Count on self (max 5)  
- If this unit is in [Defensive Stance], double the amount of [Defense Level Up] gained from the above effect.

#### Pasywka wsparcia: Emergency Protection

*od ulepszenia 3; posiadane 3× Pride*

At Combat Start, compare each Identity's current HP to their HP at the start of the previous turn. Then, apply 2 [Defense Level Up] to the Identity that has the greatest disparity of HP values between turns.

#### Kwestie

- **Identity Acquisition:** Zip it and get in line. I'd prefer it if we didn't have to sit through a scolding in the morning assembly.
- **Morning Greeting:** ... Why aren't morning jogs optional? I don't mind the running, but... I don't like running in a group. Especially through the streets...
- **Afternoon Greeting:** Maybe we can use these greatswords as tables or chairs during lunch break. How's that for an idea?
- **Evening Greeting:** Of course, we're always keeping up our patrols in each of our designated zones even during nighttime... but you should still be careful. Even the shield's shadow grows dim under the moonlight.
- **Chatter #1:** Wow... Do you seriously think this greatsword and a full suit of armor are heavy, unwieldy, and clunky? You know that misconception was debunked forever ago, right? These things are lighter than they look. They're workshop-made, so it should be obvious.
- **Chatter #2:** Chivalry, really...? Take that to one of those Knight-errant troublemakers. We're just shields working for the Zwei Association, not noble knights from your fairy tales.
- **Chatter #3:** This is more fulfilling than that insanity that was Whaling, and more exciting than working for a Wing, but... I don't think I'll be here forever. I can't stand the irony of making my living by protecting people... when I live to get my revenge on that bastard.
- **Post-Uptie Chat 1:** Low-key protection job, pretending like they're not even there... now that's how the southern branch does it. Our job is to stand imposingly next to our clients with these huge swords and intimidate any assailants before they even dare to attack.
- **Post-Uptie Chat 2:** Don't put too much faith in those 'Knight Orders' of the west unless they're part of a Wing like M Corp.'s Order of the Lunar Visage. Otherwise, they're no different from your usual Fixer Offices, so don't get your hopes up. If you want a proper protection job, always hire experts like the Zwei and stay away from those amateurs.
- **Uptying:** Don't worry. Not even a single arrow will get through as long as I stand between you and your enemies.
- **Idle:** Hey, where are you slinking off to? Not thinking of skipping the morning assembly, are you?
- **Deployment:** Disruption in the territory protection zone confirmed.
- **Stage Entry:** Advancing to the target location.
- **Viewed in Battle:** We're mid-battle. Keep it short.
- **Commencing Attack:** Potentially dangerous individual identified. Moving in to suppress.
- **Enemy Stagger:** Should've contracted the Zwei...
- **Staggered:** Wh— huh...?
- **Enemy Killed:** ... or your head wouldn't have been crushed by my greatsword.
- **Death:** Dammit, they got us... We need to call for reinforcements...
- **Check Passed:** Ahem, ahem. I'd say our performance might just warrant a bonus for going above and beyond.
- **Check Failed:** Not my client anyway.
- **Victory Cry:** We had some collateral damage... I guess it'll get deducted from the performance review. Hey, at least we managed to protect our client.
- **Extra Conditions Fulfilled:** No casualties, minimum collateral damage... that was perfect. Hey, if this story gets out, who knows? Maybe some important folks of the City might be hiring us for those dominion protection jobs.
- **Defeat Wail:** Territory protection failed... Haah... looks like I'll be leaving a mark on the honor of the Zwei.

### 000 Kurokumo Clan Captain — Ishmael
Season 5: Oblivion [Event]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 5: Oblivion [Event]                                |
| HP                        | 93 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–4 / 3–5 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Envy                                                      |
| Tagi                      | Syndicate, Kurokumo Clan                                  |
| Słowa kluczowe            | Bleed                                                     |
| Data aktualizacji         | 20250206                                                  |

#### Umiejętność 1 (×3): Clean Up

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Slash |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Envy   | Slash |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Offense Level Down]

*Od ulepszenia 2:* If target has 6+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Offense Level Down]

*Od ulepszenia 4:* Coin Power +1 for every 6 [Bleed] on target (max 2)  
Deal +10% damage for every type of negative effect on target (max 30%)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Offense Level Down]

#### Umiejętność 2 (×2): Sharpened Blade

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          3 |         +6 |      2 |           +3 |    1 |
|          3 | Pride  | Slash |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] On 2 other allied Kurokumo Clan Identities with the fastest Speed: apply 1 [Damage Up] (once per turn)  
- If there are 6+ Kurokumo Clan allies, including this unit, apply 2 [Damage Up] to 5 allies instead  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count

*Od ulepszenia 2:* If target has 6+ [Bleed], Coin Power +1  
[Combat Start] On 2 other allied Kurokumo Clan Identities with the fastest Speed: apply 2 [Damage Up] (once per turn)  
- If there are 6+ Kurokumo Clan units, including this unit, apply 3 [Damage Up] to 5 allies instead  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 1: [Heads Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Gain 1 [Slash Power Up] next turn (once per turn)

*Od ulepszenia 4:* Coin Power +1 for every 6 [Bleed] on target (max 2)  
Deal +10% damage for every type of negative effect on target (max 50%)  
[Combat Start] On 2 other allied Kurokumo Clan Identities with the fastest Speed: apply 2 [Damage Up] (once per turn)  
- If there are 6+ Kurokumo Clan units, including this unit, apply 4 [Damage Up] to 5 allies instead  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 1: [Heads Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 1: - If there are 6+ Kurokumo Clan units, including this unit, inflict 2 [Fragile] instead  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Gain 1 [Slash Power Up] next turn (2 times per turn)

#### Umiejętność 3 (×1): Ink Over

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Slash |          4 |         +4 |      3 |           +5 |    1 |
|          4 | Lust   | Slash |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* If target has 6+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: [On Hit] Activate [Bleed] on target 3 times; then, reduce their [Bleed] Count by 3

*Od ulepszenia 4:* Coin Power +1 for every 6 [Bleed] on target (max 2)  
[On Kill] Gain 2 [Slash Power Up] next turn (once per turn)  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: Deal +10% damage for every type of negative effect on target (max 100%)  
Moneta 3: [On Hit] Activate [Bleed] on target 3 times; then, reduce their [Bleed] Count by 3

#### Obrona: Scattering Slash

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +1 |    1 |
|          4 | Lust    | obrona: unik |          4 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain 1 [Protection] (once per turn)

*Od ulepszenia 4:* [Combat Start] Gain 1 [Protection] (once per turn)  
[Combat Start] On (2 + highest Reson.) allied Kurokumo Clan Identities, including this unit, with the fastest Speed: apply 2 [Defense Power Up] (once per turn)

#### Pasywka bojowa: Battle Ready

*od ulepszenia 1*

When a Kurokumo Clan ally dies, gain 1 [Slash Power Up] for this Encounter  
  
When 3 or more Kurokumo Clan allies are defeated, gain [Battle Ready] for this Encounter

#### Pasywka bojowa: Battle Ready

*od ulepszenia 2*

When a Kurokumo Clan ally dies, gain 1 [Slash Power Up] for this Encounter  
  
When 3 or more Kurokumo Clan allies are defeated, gain [Battle Ready] for this Encounter

#### Pasywka bojowa: Gathering Dark Clouds

*od ulepszenia 2; rezonans 3× Lust*

Combat Start: if there are 2+ allied Kurokumo Clan Identities in this Encounter, including this unit, gain 1 [Dark Cloud Blade]  
  
Combat Start: apply 1 [Dark Cloud] to Kurokumo Clan Identities adjacent to this unit on the Dashboard

#### Pasywka bojowa: Battle Ready

*od ulepszenia 4*

When a Kurokumo Clan ally dies, gain 1 [Slash Power Up] for this Encounter  
  
When 3 or more Kurokumo Clan allies are defeated, gain [Battle Ready] for this Encounter

#### Pasywka bojowa: Gathering Dark Clouds

*od ulepszenia 4; rezonans 3× Lust*

Combat Start: if there are 2+ allied Kurokumo Clan Identities in this Encounter, including this unit, gain 1 [Dark Cloud Blade]  
  
Combat Start: apply 1 [Dark Cloud] to Kurokumo Clan Identities adjacent to this unit on the Dashboard  
- At 4+ Lust Reson., apply 1 [Dark Cloud] to all other Kurokumo Clan allies

#### Pasywka wsparcia: Cloud Workshop Blade

*od ulepszenia 3; rezonans 3× Lust*

1 ally with the fastest Speed inflicts +1 more [Bleed] Potency or Count with Skill and Coin effects against enemies

#### Kwestie

- **Identity Acquisition:** I would like to ask you to save business until later. I'd like to clean my blade in peace.
- **Morning Greeting:** Good morning. A bit busy, though... Today, we have the Syndicate gathering to attend and payments to make for the Thumb. Haah, my head's starting to hurt, having to deal with scheduling on top of my other responsibilities. I guess this is what I get for getting shoved into this position last minute.
- **Afternoon Greeting:** Ah... yeah, the former Captain used to enjoy having lunches with the underlings from time to time. I don't, because I don't really agree with that philosophy. It's exhausting that I have to deal with them at all.
- **Evening Greeting:** If you've got nothing better to do, quit loitering out here and get your ass—oh. Apologies, I thought you were one of my underlings. When they get drunk and make a mess, it can be a real headache to deal with. Especially when I'm already swamped with work...
- **Chatter #1:** Kokuuntō... I didn't think I'd receive it so soon. The last we heard of our former Captain was that she got dragged into some Library or something, and... she's been gone ever since. So... Well, I guess the Patriarch also realized that the Captain's seat shouldn't remain vacant for too long. Makes sense he was so anxious to fill it quick.
- **Chatter #2:** Our Patriarch, he's... well, he's old now and had to replace one of his wrists with a prosthetic, but he used to be someone, you know? One of the Ten Blades of the East. He's a pretty jolly old guy, but when he gets serious... I can feel the chill running down my spine just from looking at him.
- **Chatter #3:** Haaah… this is the pits. I don’t even get to draw my blade often unless it’s for something important, and I always have to babysit my underlings. I miss the good old times, cutting off the tongues of bastards who thought they were hot shit…
- **Post-Uptie Chat 1:** Please tell me you didn't involve me in this mess just to deal with these small fries. This is no street brawl, know what I mean? This is a Syndicate Showdown. So... ... you should understand that I can't let this go without seeing your boss's mug.
- **Post-Uptie Chat 2:** You should get familiar with the rules of the Backstreets. And the rules don't take kindly to people trying to sweet-talk their way out of trouble. ...It’s rather infuriating now that I think about it. I'll be taking your arm as well. ... Oh, huh. I guess the former Captain's habits are rubbing off on me.
- **Uptying:** My name is Ishmael, thirty-fourth Captain of the Kurokumo Clan... And I accept your Showdown challenge.
- **Idle:** Stop hesitating and say it straight. You're starting to get on my nerves.
- **Deployment:** You want *me* to make a move?
- **Stage Entry:** Nice.
- **Viewed in Battle:** Anything left to say?
- **Commencing Attack:** Here I go.
- **Enemy Stagger:** My, didn't you know? You've been cut.
- **Staggered:** Ngh...
- **Enemy Killed:** How are you keeping up with me this well...?
- **Death:** ... Kuh. So this... is where the thirty-fourth Captain falls...
- **Check Passed:** Hah. Are you running short on people to do these chores?
- **Check Failed:** ... These cleanups are underlings' jobs anyway.
- **Victory Cry:** Let's go, Heathcliff. Clean up this mess, will you? And cut off their heads—about three would do. We'll need something to report back, after all.
- **Extra Conditions Fulfilled:** That was disappointing... Now that your leader's dead, looks like our Syndicate will be absorbing yours. ... You won't be a part of our family, though, so know your place.
- **Defeat Wail:** ... Be honest. Which one of you idiots started this ridiculous fight? I *clearly* remember asking all of you not to get into any trouble...

### 000 Family Hierarch Candidate — Ishmael
Season 6: Zàng Huā Yín

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 6: Zàng Huā Yín                                    |
| HP                        | 70 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 40% / 15%                                           |
| Grzech wyróżniony         | Gloom                                                     |
| Tagi                      | Family Hierarch Candidate, Jia Family, H Corp.            |
| Słowa kluczowe            | Rupture, Poise                                            |
| Data aktualizacji         | 20250605                                                  |

#### Umiejętność 1 (×3): Crimson Strike

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Gloom  | Blunt |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] If target has 5+ types of negative effects, Clash Power +1  
[Clash Win] Gain 1 [Poise] and +1 [Poise] Count  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
Moneta 2: [On Crit] Gain 1 [Offense Level Up] next turn (once per turn)

*Od ulepszenia 2:* [On Use] If target has 5+ types of negative effects, Clash Power +1  
[On Use] If target has 3+ [Rupture], Coin Power +1  
[Clash Win] Gain 2 [Poise] and +1 [Poise] Count  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
Moneta 2: [On Crit] Gain 1 [Offense Level Up] next turn (once per turn)

*Od ulepszenia 4:* [On Use] If target has 5+ types of negative effects, Clash Power +1  
[On Use] Coin Power +1 for every 3 [Rupture] on target (max 2)  
[Clash Win] Gain 3 [Poise] and +2 [Poise] Count  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict 2 [Rupture]  
Moneta 2: [On Crit] Gain 1 [Offense Level Up] next turn (2 times per turn)

#### Umiejętność 2 (×2): Crimson Phoenix

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          2 |         +2 |      4 |           +3 |    1 |
|          3 | Glut.  | Blunt |          2 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] If target has 5+ types of negative effects, Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count  
Moneta 3: [On Hit] Gain [Poise] equal to [Rupture] on target (max 5)  
Moneta 3: [Heads Hit] Gain [Poise] Count equal to [Rupture] Count on target (max 3)  
Moneta 4: Deal +(20 + [Poise] on self + [Rupture] on target)% damage on Critical Hit (max 50%)

*Od ulepszenia 2:* [On Use] If target has 5+ types of negative effects, Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 1: [On Crit] Inflict 1 [Defense Level Down] next turn  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Crit] Inflict 1 [Defense Level Down] next turn  
Moneta 3: [On Hit] Gain [Poise] equal to [Rupture] on target (max 5)  
Moneta 3: [Heads Hit] Gain [Poise] Count equal to [Rupture] Count on target (max 3)  
Moneta 4: Deal +(20 + [Poise] on self + [Rupture] on target)% damage on Critical Hit (max 50%)  
Moneta 4: [On Crit Kill Against Enemy] Gain 3 [Offense Level Up] next turn (once per turn)

*Od ulepszenia 4:* [On Use] If target has 5+ types of negative effects, Coin Power +1  
[On Use] If target has 4+ [Rupture], Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 1: [On Crit] Inflict 2 [Defense Level Down] next turn  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: [On Crit] Inflict 2 [Defense Level Down] next turn  
Moneta 3: [On Hit] Gain [Poise] equal to [Rupture] on target (max 5)  
Moneta 3: [Heads Hit] Gain [Poise] Count equal to [Rupture] Count on target (max 3)  
Moneta 4: Deal +(20 + [Poise] on self + [Rupture] on target)% damage on Critical Hit (max 50%)  
Moneta 4: [On Crit Kill Against Enemy] Gain 3 [Offense Level Up] next turn (once per turn)

#### Umiejętność 3 (×1): Crimson Spring

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Slash |          6 |        +12 |      1 |           +5 |    1 |
|          4 | Envy   | Slash |          8 |        +14 |      1 |           +5 |    1 |

*Od ulepszenia 3:* [Before Attack] If main target has 6+ types of negative effects, Atk Weight +1  
[On Use] Coin Power +2 for every 3 types of negative effect on the main target (max 4)  
[On Use] Coin Power +1 for every 7 ([Rupture] + [Rupture] Count) on the main target (max 3)  
[Clash Win] Gain 4 [Poise]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: Deal +(20 + [Poise] on self + [Rupture] on the main target)% damage (max 40%)  
Moneta 1: Deal +(45 + [Poise] on self + [Rupture] on the main target)% damage on Critical Hit (max 65%)  
Moneta 1: +5% Damage on Critical Hit for every [Launcher [始]] on self (max 30%)  
Moneta 1: [On Hit] Inflict 5 [Rupture]  
Moneta 1: [On Crit] Gain 2 [Poise] and +1 [Poise] Count  
Moneta 1: [On Crit Kill Against Enemy] Gain +2 [Poise] Count (3 times per turn)

*Od ulepszenia 4:* [Before Attack] If main target has 5+ types of negative effects, Atk Weight +1  
[Before Attack] At 3+ [Launcher [始]], Atk Weight +1  
[On Use] Coin Power +2 for every 3 types of negative effect on the main target (max 6)  
[On Use] Coin Power +1 for every 7 ([Rupture] + [Rupture] Count) on the main target (max 5)  
[Clash Win] Gain 4 [Poise]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: Deal +(50 + [Poise] on self + [Rupture] on the main target)% damage (max 75%)  
Moneta 1: Deal +(80 + [Poise] on self + [Rupture] on the main target)% damage on Critical Hit (max 105%)  
Moneta 1: +5% Damage on Critical Hit for every [Launcher [始]] on self (max 30%)  
Moneta 1: [On Hit] Inflict 5 [Rupture]  
Moneta 1: [On Crit] Inflict +1 [Rupture] Count  
Moneta 1: [On Crit] Gain 2 [Poise] and +1 [Poise] Count  
Moneta 1: [On Crit Kill Against Enemy] Gain +2 [Poise] Count (3 times per turn)

#### Umiejętność 4 (×0): Crimson Strike - Launcher [始]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          2 |         +2 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [Unclashable]  
[On Use] Gain 5 [Poise] and +2 [Poise] Count  
[Before Attack] Consume all [Ready [待]] on self to gain +([Ready [待]] on self x 2) Atk Weight (max 5)  
Moneta 2: [On Hit] Inflict 1 [Rupture]

*Od ulepszenia 2:* [Unclashable]  
[On Use] Gain 5 [Poise] and +2 [Poise] Count  
[On Use] At 3+ [Ready [待]], Coin Power +1  
[Before Attack] Consume all [Ready [待]] on self to gain +([Ready [待]] on self x 2) Atk Weight (max 5)  
Moneta 2: [On Hit] Inflict 1 [Rupture]

*Od ulepszenia 4:* [Unclashable]  
[On Use] Gain 5 [Poise] and +2 [Poise] Count  
[On Use] At 3+ [Ready [待]], Coin Power +2  
[Before Attack] Consume all [Ready [待]] on self to gain +([Ready [待]] on self x 2) Atk Weight (max 5)  
Moneta 2: [On Hit] Inflict 1 [Rupture]

#### Obrona: Adept Evasion

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |         +8 |      1 |           +0 |    1 |
|          4 | Gloom   | obrona: unik |          4 |        +10 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Combat Start] At 3+ [Launcher [始]], perform a [Battlefield Retreat] at Turn End.  
- Upon Retreat, move to the frontmost place in the Backup units' Deployment order (Returns first before the other Backup units Substitute in)  
[On Evade] Gain 2 [Poise] (2 times per turn)

*Od ulepszenia 4:* [Combat Start] At 3+ [Launcher [始]], perform a [Battlefield Retreat] at Turn End.  
- Upon Retreat, move to the frontmost place in the Backup units' Deployment order (Returns first before the other Backup units Substitute in)  
[On Use] Gain +1 [Poise] Count (2 times per turn)  
[On Evade] Gain 2 [Poise] (2 times per turn)

#### Pasywka bojowa: Launching Maneuver [始動]

*od ulepszenia 1*

Upon Retreat: apply 1 Offense Level Up next turn to allies in their Deployment order  
- Number of affected allies = [Launcher [始]] Stack on self  
- If the affected ally is a "Jia Family" unit, apply 2 Offense Level Up next turn instead  
- Does not affect allies that either Return or Substitute next turn  
  
On the turn this unit Substituted or Returned to the field, gain [Ready [待]]; then, at Combat Start, as the very first Skill in the Skill order, use 'Crimson Strike - Launcher【始】' against a random target.

#### Pasywka bojowa: Launching Maneuver [始動]

*od ulepszenia 2*

Upon Retreat: apply 1 Offense Level Up next turn to allies in their Deployment order  
- Number of affected allies = [Launcher [始]] Stack on self  
- If the affected ally is a "Jia Family" unit, apply 2 Offense Level Up next turn instead  
- Does not affect allies that either Return or Substitute next turn  
  
On the turn this unit Substituted or Returned to the field, gain [Ready [待]]; then, at Combat Start, as the very first Skill in the Skill order, use 'Crimson Strike - Launcher【始】' against a random target.

#### Pasywka bojowa: Rupture-breathing Resolve [破吸自桓]

*od ulepszenia 2; posiadane 5× Glut.*

When killing the target with this unit's Attack Skills, gain [Poise] equal to [Rupture] on target (3 per 1 enemy; once per turn)  
- If this unit gained 3 [Poise] with the above effect, gain [Poise] Count equal to [Rupture] Count on target (2 per 1 enemy; once per turn)  
  
In a Clash, if this unit's Offense Level is higher than the target's, Clash Power +1  
  
In a Clash, if this unit's Offense Level is higher than the target's, inflict +1 more [Rupture] Potency or [Rupture] Count with this unit's Base Attack Skills (2 times per turn)

#### Pasywka wsparcia: Lingering Resolve [餘桓]

*od ulepszenia 3; rezonans 4× Glut.*

If this unit is defeated in an Encounter, apply [Assist [援]] to the subsequently Substituting Identity (the fastest Backup Unit in the Deployment Order) next turn  
  
In Chain Battles, if this unit is a Backup unit or has Retreated, activate the following:  
- Combat Start: Among the Identities who 1) are at 50% HP or lower, and 2) used a Defense Skill, choose the Identity with the earliest Deployment order. At Turn End, that Identity recovers from Stagger due to damage and performs a [Battlefield Retreat] (2 times per Encounter)

#### Kwestie

- **Identity Acquisition:** No flower ever endures the fall... or so they say. Hongyuan's certainly not changed one bit. Except for its roads, I suppose.
- **Morning Greeting:** That was one crazy night... I'm almost surprised to see you in the sun this morning, unharmed. Must've gotten lucky. But you better keep your guard up. Sunshine isn't much of a deterrent for assassins.
- **Afternoon Greeting:** Manners are learned when the storehouses are made abundant. Let's not waste any money on food, okay? The morale and health of my clan is more important than that.
- **Evening Greeting:** Haah... pitch-black darkness, huh? We should probably say goodbye to proper sleep from here on out. Wonder how many uninvited 'guests' we'll get tonight.
- **Chatter #1:** I am Ishmael of the Jia family, candidate for the seat of Family Hierarch of Hongyuan. I have found my clue, and I have returned to Hongyuan. Uh... what... what do you mean, that's weird...? ... Yeah, no. There isn't anything weird about that. Of course I'm a Jia, I was born and raised by the Jia family.
- **Chatter #2:** They won't even bat an eye at mediocre offerings, but... waters of river Lethe will be sure to get even the venerable Jia Mu's attention. Pretty sure I'm the only candidate who's brought anything from a river in the deep place.
- **Chatter #3:** My motivation for wanting to become a Family Hierarch? Well that's... I... hm. I never gave it much thought, if I'm being honest. But it's what everyone and the family seniors want? Because I'm a Jia family child? Well, hopefully I'll find out by the time the Evaluation is over. My motivation, separate from that of the family.
- **Post-Uptie Chat 1:** I've been hearing these strange songs from the Backstreets... I suppose it won't be long before he returns. I just hope I won't ever have to run into him, but... It's inevitable that we'd come to blows sooner or later.
- **Post-Uptie Chat 2:** Heishou Packs will make for really, really powerful hands in the Family Hierarch Evaluation, but... I don't really have any sponsors, which means that I've only held their leash twice in my life. The first time, I relinquished my leashes to free *** ***. And the other time, well... I lost it thanks to some dumbass from a different family.
- **Uptying:** Didn't even have the courtesy of showing up to my banquet, but now you're here... at my Nuanxiangwu. Itching for a chance to cut off my head, huh?
- **Idle:** ... If you've got something to say, say it. Don't just stand there spacing out.
- **Deployment:** Hm. Good eye. I'm a rare talent around here, you know?
- **Stage Entry:** Hooh... I just need to do exactly as I prepared...
- **Viewed in Battle:** Please, I don't need any unnecessary fussing. I prefer the silence.
- **Commencing Attack:** Let's take them all out. No need to waste our time here.
- **Enemy Stagger:** Hmph. You're open!
- **Staggered:** Agh! What the hell—
- **Enemy Killed:** Nice try.
- **Death:** What a... short-lived spring this is...
- **Check Passed:** This is easier than pulling something from my pocket.
- **Check Failed:** ... Wait, let me try that again. Come on, I said let me try that again!
- **Victory Cry:** I wouldn't have participated in the Family Hierarch Evaluation if I was someone who'd let this little victory get to my head. Well... why don't you help me out a little more? I'll double, triple, quintuple your rewards should I become the next Hierarch.
- **Extra Conditions Fulfilled:** Huh, didn't think it'd be that easy. Guess I could afford to be a bit more generous with the bonuses for my clan today... Hey, this is what money's for. To celebrate good tidings.
- **Defeat Wail:** ... My clan... destroyed...? They didn't... even stand a chance... Haah, it's... ngh, it's nothing. This is all my fault. I... should've been better prepared.

### 000 Jeong's Office Rep — Ishmael
Walpurgisnacht - VII

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Walpurgisnacht - VII                                      |
| HP                        | 88 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–6 / 2–6 / 3–7 / 3–8                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 65% / 35%                                                 |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | Fixer, Jeong's Office, Associate Office - Öufi            |
| Słowa kluczowe            | Tremor, Sinking                                           |
| Data aktualizacji         | 20251106                                                  |

#### Umiejętność 1 (×3): Tsuru-giri [鶴斬り]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Wrath  | Slash |          3 |         +4 |      2 |           +2 |    1 |
|          4 | Wrath  | Slash |          4 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] If target has 6+ ([Tremor] + [Sinking]), Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [Heads Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [Heads Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 4:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] Coin Power +1 for every 6 ([Tremor] + [Sinking]) on target (max 2)  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [Heads Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [Heads Hit] Inflict +1 [Tremor] Count

#### Umiejętność 2 (×2): Susuki Misdirection

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Slash |          4 |         +3 |      3 |           +3 |    1 |
|          3 | Sloth  | Slash |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
Moneta 1: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 2:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] If target has 6+ ([Tremor] + [Sinking]), Coin Power +1  
Moneta 1: [On Hit] Inflict 2 [Sinking]  
Moneta 1: [Heads Hit] Inflict 1 [Sinking]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Heads Hit] Inflict 1 [Tremor]

*Od ulepszenia 4:* [On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] Coin Power +1 for every 6 ([Tremor] + [Sinking]) on target (max 2)  
Moneta 1: [On Hit] Inflict 2 [Sinking]  
Moneta 1: [Heads Hit] Inflict 1 [Sinking]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Heads Hit] Inflict 1 [Tremor]  
Moneta 3: [On Hit] Heal 5 SP

#### Umiejętność 3 (×1): Sakura-sen [桜閃]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Slash |          4 |         +4 |      3 |           +4 |    1 |
|          4 | Gloom  | Slash |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 3:* Deal +5% damage for every [Bright【光】] Potency on self  
[On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] If target has 6+ ([Tremor] + [Sinking]), Coin Power +1  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 1: [Heads Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict 3 [Tremor]  
Moneta 2: [On Hit] Inflict 3 [Sinking]  
Moneta 2: [Heads Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]

*Od ulepszenia 4:* Deal +10% damage for every [Bright【光】] Potency on self  
[On Use] If the other Skill in the same Skill Slot is a different Skill, [Discard] that Skill  
[On Use] Coin Power +1 for every 6 ([Tremor] + [Sinking]), on target (max 3)  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 1: [Heads Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict 3 [Tremor]  
Moneta 2: [On Hit] Inflict 3 [Sinking]  
Moneta 2: [Heads Hit] Inflict +1 [Tremor] Count  
Moneta 3: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, this Coin deals +48% damage  
Moneta 3: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]

#### Umiejętność 4 (×0): Kōzan [光斬]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Slash |          4 |         +4 |      1 |           +5 |    1 |
|          4 | Envy   | Slash |          4 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* [Unclashable]  
This Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused  
  
[On Use] At less than 3 [Bright【光】] Potency, cancel the Skill and gain 2 [Attack Power Up] next turn  
[On Use] At 3+ [Bright【光】] Potency, gain the following effects based on Potency:  
- Per 1 Potency: this Skill deals +10% damage  
- At 4+ Potency: Base Power +1  
- At 5 Potency: On Hit with the final Reuse Coin, trigger [Tremor Burst] 2 times; then, reduce target's [Tremor] Count by 1  
[Skill End] Lose [Bright【光】] on self  
[Skill End] Next turn, convert the Suit in this unit's Hand to a random Suit that corresponds to one of this unit's Base Attack Skills (once per turn)  
[Skill End] Gain [Bright【光】] Potency next turn equal to the # of Coins that weren't used  
Moneta 1: Reuse this Coin ([Bright【光】] Potency - 1) times (4 times max)  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count

*Od ulepszenia 4:* [Unclashable]  
This Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused  
  
[On Use] At less than 3 [Bright【光】] Potency, cancel the Skill and gain 2 [Attack Power Up] next turn  
[On Use] At 3+ [Bright【光】] Potency, gain the following effects based on Potency:  
- Per 1 Potency: this Skill deals +10% damage  
- At 4+ Potency: Base Power +1  
- At 5 Potency: On Hit with the final Reuse Coin, trigger [Tremor Burst] 2 times; then, reduce target's [Tremor] Count by 1  
[Skill End] Lose [Bright【光】] on self  
[Skill End] Next turn, convert the Suit in this unit's Hand to a random Suit that corresponds to one of this unit's Base Attack Skills (once per turn)  
[Skill End] Gain [Bright【光】] Potency next turn equal to the # of Coins that weren't used  
Moneta 1: Reuse this Coin ([Bright【光】] Potency - 1) times (4 times max)  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [Heads Hit] Inflict 1 [Defense Level Down]

#### Obrona: Shuffle Hands - Floral Deck

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | obrona: kontra |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Pride  | obrona: kontra |          5 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Clashable Counter]  
[Combat Start] [Discard] 2 Skills of the lowest rank in all of this unit's Skill Slots (once per turn)  
[Combat Start] If this Skill was equipped on this unit's leftmost Skill Slot, convert the Suit in this unit's Hand to a random Suit that corresponds to one of this unit's Base Attack Skills next turn. (once per turn; excluding the Suit already in this unit's Hand)  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 4:* [Clashable Counter]  
[Combat Start] [Discard] 2 Skills of the lowest rank in all of this unit's Skill Slots (once per turn)  
[Combat Start] If this Skill was equipped on this unit's leftmost Skill Slot, convert the Suit in this unit's Hand to a random Suit that corresponds to one of this unit's Base Attack Skills next turn. (once per turn; excluding the Suit already in this unit's Hand)  
[Combat Start] 50% chance to gain 1 [Bright【光】] Potency (once per turn)  
[On Use] Coin Power +1 for every 2 [Bright【光】] Potency on self (max 2)  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict 2 [Tremor]

#### Pasywka bojowa: Koi-Koi [こいこい]

*od ulepszenia 1*

Turn Start: if this unit does not have [Bright【光】], gain 0 [Bright【光】] Potency and 3 [Bright【光】] Count  
  
Turn Start: if this unit does not have a Suit in Hand, gain a random Suit([Hand - Pine Crane Suit], [Hand - Susuki Grass Suit], or [Hand - Blue Sakura Suit]) that corresponds to a Base Attack Skill on this unit's leftmost Skill Slot  
  
Combat Start: when this unit uses a Base Attack Skill or an E.G.O Skill equipped on its leftmost Skill Slot, activate the following (once per turn):  
- Next turn, convert the Hand on self to the one corresponding to the used Skill's Affinity  
- If the Skill was either "Sakura-sen" or an E.G.O Skill, gain 1 [Bright【光】] Potency  
- If the Skill's Affinity matches the Affinity on the current Hand's description(thus "forming a Hand"), activate the following:  
  · Gain 1 [Bright【光】] Potency  
  · If this unit formed a Hand last turn and this turn in succession, gain 1 [Bright【光】] Potency  
  · On Hit with the said Skill: trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
  · 25% chance to gain 1 E.G.O Resource corresponding to the Skill's Affinity  
- At the Skill's Skill End: at 5 [Bright【光】] Potency, or at 0 [Bright【光】] Count, use "Kōzan"

#### Pasywka bojowa: Koi-Koi [こいこい]

*od ulepszenia 2*

Turn Start: if this unit does not have [Bright【光】], gain 0 [Bright【光】] Potency and 3 [Bright【光】] Count  
  
Turn Start: if this unit does not have a Suit in Hand, gain a random Suit([Hand - Pine Crane Suit], [Hand - Susuki Grass Suit], or [Hand - Blue Sakura Suit]) that corresponds to a Base Attack Skill on this unit's leftmost Skill Slot  
  
Combat Start: when this unit uses a Base Attack Skill or an E.G.O Skill equipped on its leftmost Skill Slot, activate the following (once per turn):  
- Next turn, convert the Hand on self to the one corresponding to the used Skill's Affinity  
- If the Skill was either "Sakura-sen" or an E.G.O Skill, gain 1 [Bright【光】] Potency  
- If the Skill's Affinity matches the Affinity on the current Hand's description(thus "forming a Hand"), activate the following:  
  · Gain 1 [Bright【光】] Potency  
  · If this unit formed a Hand last turn and this turn in succession, gain 1 [Bright【光】] Potency  
  · On Hit with the said Skill: trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
  · 25% chance to gain 1 E.G.O Resource corresponding to the Skill's Affinity  
- At the Skill's Skill End: at 5 [Bright【光】] Potency, or at 0 [Bright【光】] Count, use "Kōzan"

#### Pasywka bojowa: Stacking the Deck

*od ulepszenia 2; posiadane 2× Sloth, posiadane 2× Gloom*

On Tails Hit, heal 5 SP (once per turn)  
Deal +10% damage against targets in either Low Morale or Panic states

#### Pasywka wsparcia: Relay

*od ulepszenia 3; posiadane 3× Sloth, posiadane 3× Gloom*

Combat Start: when 1 ally that has the least SP uses a Base Attack Skill to Heads Hit, it heals 5 SP (2 times per turn; excluding allies at -40 or lower SP)

#### Kwestie

- **Identity Acquisition:** You know what they say—sometimes in life, you gotta stop and smell the flowers. Hah, too bad people we deal with often end up pushing daisies.
- **Morning Greeting:** I know it's a strange question for someone working in this line of business to be asking, but... I wonder how they bankroll themselves? I'm talking about gamblers like those guys over there whose asses are parked in gambling dens all day, all night. ... Well, I guess that explains why they spend most of their days chasing after that one life-changing win before people like us deal with them.
- **Afternoon Greeting:** Games played with any of those flower cards—Hwatu, Hanafuda—are our specialty. Find different specialists if you're looking for someone to observe games played with other stuff, like poker or mahjong. Well, I guess we *could* take your contract for those games too, but... it's common sense to have a specialist present for high-roller games. Even if you're just playing ddakji with these cards.
- **Evening Greeting:** Hey, what are you doing loitering around here at night? Don't get yourself in trouble and go someplace safer—it's like a powder keg in here right now. And especially steer clear of those two over there, got that? Yeah, that guy with dead eyes, and that one over there who's just got a hand chopped off.
- **Chatter #1:** If you feel like you're on a lucky streak that's too good to be true... You might want to pause and see if you're the "sucker" in that game.
- **Chatter #2:** Well, you know the type. People who accuse their opponents of cheating because they can't admit they lost... You know, sore losers. Our Office's job usually entails making sure they don't kick up a fuss. Yeah, kinda like how Öufi oversees contracts... Which is why we're working under their umbrella, I suppose.
- **Chatter #3:** One day, I'd like to oversee a Blue Diamond game that takes place way up on the top floor. You know, the Diamond games where only the highest of high-rollers get to participate. Sure, a good payday's nice, but... sometimes, it's not all about the money. It's just that in this business, there's no better acknowledgment of my career than getting called to oversee a game that only employs the best of the best.
- **Post-Uptie Chat 1:** Had a feeling this game wasn't going to waste any time turning into a shitshow. Alright, you! Stop right there. Anyone who tries to leave this table, touch a card, or so much as even sneeze... I'll chop off your hands.
- **Post-Uptie Chat 2:** "Low at Night, High at Day." For night games, the smallest draw goes first; for day games, the highest draw. We've been sitting through the daybreak the whole time, folks. Why are we still arguing about this? You lost, so quit arguing and cough it up. Oh, by the way... according to the rules of this game as observed by us, you can also choose to cough up your entrails. Let me know if you need a hand.
- **Uptying:** Nope. The card's out in the open... there's no forfeiting once the die is cast. No matter how screwed you are.
- **Idle:** ... *whistle* Gokō? Hard to believe that wasn't a sleight of hand.
- **Deployment:** Let's head out. Are we attending as observers to a Hwatu Card game for this contract?
- **Stage Entry:** Alright, bets on the table.
- **Viewed in Battle:** I'm already carrying out my duties as an observer. Chatting me up is a rule violation.
- **Commencing Attack:** Hey now, that makes a matching hand!
- **Enemy Stagger:** Let's go! Koi-koi!
- **Staggered:** What a shitty hand...
- **Enemy Killed:** Hmph. You went all-in, didn't you?
- **Death:** Never thought I'd be cornered like this...
- **Check Passed:** Hmm. Jangttaeng.
- **Check Failed:** ... Mangtong? Shit, that's the worst possible hand...
- **Victory Cry:** Couldn't you have just enjoyed the game without losing your cool? Seriously, you only have yourself to blame for this mess... *sigh* These notes will be processed as per the game rules observed by our party. I should've raised the observer's cut for unclaimed cash in the contract... If only I'd known.
- **Extra Conditions Fulfilled:** I see now why they hired us for the whole gambling den... This hole's full of cheating bottom dealers. Whew... we should be set for the next month even if we don't pick up a single contract. Hell yeah.
- **Defeat Wail:** I think I'll... fold this round. Can't finish the contract if I'm too dead to carry it out, right? Hah, I've got to get reinforcements from the office.

### 000 The House of Spiders: The Middle Apprentice — Ishmael
Season 7: Kumo no ito · oti on akA

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 7: Kumo no ito · oti on akA                        |
| HP                        | 92 (+3,05 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom +4                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 50% / 30%                                                 |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | The Fingers, The Middle, The House of Spiders             |
| Słowa kluczowe            | Bleed, Burn                                               |
| Data aktualizacji         | 20260122                                                  |

#### Umiejętność 1 (×3): Totally Badass Ass-kicking

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Lust   | Blunt |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Deal 5 Blunt bonus damage

*Od ulepszenia 4:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Deal 5 Blunt bonus damage  
Moneta 2: [On Hit] If this unit has [The Middle Styled Augmentation Tattoos], inflict +1 [Bleed] Count

#### Umiejętność 2 (×2): Crossing Dervish

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Wrath  | Blunt |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] This Skill gains Offense Level by (highest Reson./2) (max 3; rounded down)  
[On Use] Gain +5 [Aggro] to this Slot next turn  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count

*Od ulepszenia 2:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[Combat Start] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)  
[On Use] Gain +5 [Aggro] to this Slot next turn  
[On Use] If this unit has [Thermal Blades], On Hit with 1st and 2nd Coins, inflict [Burn] by the base amount of [Bleed] the Skill inflicts  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Hit] Deal 5 Blunt bonus damage

*Od ulepszenia 4:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[Combat Start] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)  
- If there was an A-Reson. in the Reson. chain, double the amount of Offense Level gained from the above effect  
[On Use] Gain +5 [Aggro] to this Slot next turn  
[On Use] If this unit has [Thermal Blades], On Hit with 1st and 2nd Coins, inflict [Burn] by the base amount of [Bleed] the Skill inflicts  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Hit] Deal 5 Blunt bonus damage  
Moneta 3: [On Hit] If this unit has [The Middle Styled Augmentation Tattoos], inflict 1 [Paralyze] and 1 [Bind] next turn (2 times per turn)

#### Umiejętność 3 (×1): Violet~ Breaking Slam

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          4 |         +3 |      4 |           +3 |    1 |

*Od ulepszenia 3:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[Combat Start] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)  
[On Use] If this unit has [Thermal Blades], On Hit with 1st, 2nd, and 4th Coins, inflict [Burn] by the base amount of [Bleed] this Skill inflicts  
[On Use] At 5+ [The Middle - Grudge], Final Power +1  
[Attack End] Consume all [The Middle - Grudge] on self  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 4: [On Hit] Deal (Envy Reson. x 5)% of this Coin's final damage as Slash bonus damage (max 30%)  
Moneta 4: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* If target has 6+ ([Burn] + [Bleed]), Coin Power +1  
[Combat Start] This Skill gains Offense Level by (highest Reson. / 2) (max 3; rounded down)  
- If there was an A-Reson. in the Reson. chain, double the amount of Offense Level gained from the above effect  
[On Use] If this unit has [Thermal Blades], On Hit with 1st, 2nd, and 4th Coins, inflict [Burn] by the base amount of [Bleed] this Skill inflicts  
[On Use] Final Power +1 for every 5 [The Middle - Grudge] on self (max 3)  
[Attack End] Consume all [The Middle - Grudge] on self  
[Attack End] If this Skill was activated as a Counter Skill, gain 1 [Blunt DMG Up] next turn (once per turn)  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count  
Moneta 4: [On Hit] Deal (Envy Reson. x 5)% of this Coin's final damage as Slash bonus damage (max 30%)  
Moneta 4: [On Hit] Inflict 1 [Bleed]

#### Obrona: I'll Get You Back for This, Man

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          4 |         +5 |      2 |           +4 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain 25% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Lower user's Stagger Threshold by 6  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* [Combat Start] At 6+ sum of Envy A-Reson., use 'Violet~ Breaking Slam' as Counter  
(Activates from the leftmost Skill Slot. Activates 2 times per turn)  
[Combat Start] Gain 25% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Lower user's Stagger Threshold by 6  
Moneta 2: [On Hit] Inflict 1 [Bleed]

#### Obrona: 1081405

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | obrona: kontra |          4 |         +3 |      4 |           +3 |    1 |

#### Pasywka bojowa: Thermal Weapon

*od ulepszenia 2*

This unit is considered as an "Identity that inflicts [Burn] and [Bleed]"  
If this unit has [Thermal Blades], Skills that inflict [Bleed] are considered as Skills that inflict both [Burn] and [Bleed]

#### Pasywka bojowa: The Middle Never Forgets, Y'know?

*od ulepszenia 2; posiadane 3× Envy*

Turn End: Inflict [Vengeance Mark] to the enemy that dealt the most Skill damage to an ally this turn  
  
Every time this unit is hit by an enemy, gain 2 [The Middle - Grudge] (2 times per turn)  
When another The Middle-faction ally is hit by an enemy, gain 1 [The Middle - Grudge] (once per turn per Identity)  
  
Gain 1 [The Middle Styled Augmentation Tattoos] every time this unit consumes 5 [The Middle - Grudge] (2 times per turn)  
  
Combat Start: If this unit does not have [Thermal Blades], and at 3+ Envy Reson., gain 2 [Thermal Blades] next turn  
Combat Start: If this unit has [Thermal Blades], gain (Envy Reson. / 3) [Thermal Blades] at Turn End (max 2)

#### Pasywka bojowa: Thermal Weapon

*od ulepszenia 4*

This unit is considered as an "Identity that inflicts [Burn] and [Bleed]"  
If this unit has [Thermal Blades], Skills that inflict [Bleed] are considered as Skills that inflict both [Burn] and [Bleed]

#### Pasywka bojowa: The Middle Never Forgets, Y'know?

*od ulepszenia 4; posiadane 3× Envy*

Turn End: Inflict [Vengeance Mark] to the enemy that dealt the most Skill damage to an ally this turn  
  
Every time this unit is hit by an enemy, gain 2 [The Middle - Grudge] (2 times per turn)  
When another The Middle-faction ally is hit by an enemy, gain 1 [The Middle - Grudge] (once per turn per Identity)  
- If the target that attacked this unit or an ally has [Vengeance Mark], gain 1 more [The Middle - Grudge]  
- Combat Start: If the Dashboard has Envy A-Reson., double the amount of [The Middle - Grudge] gained this turn  
  
Gain 1 [The Middle Styled Augmentation Tattoos] every time this unit consumes 5 [The Middle - Grudge] (2 times per turn)  
  
Combat Start: If this unit does not have [Thermal Blades], and at 3+ Envy Reson., gain 2 [Thermal Blades] next turn  
Combat Start: If this unit has [Thermal Blades], gain (Envy Reson. / 3) [Thermal Blades] at Turn End (max 2)

#### Pasywka wsparcia: Hey, Are Ya Into Fixers, Too?

*od ulepszenia 3; rezonans 3× Envy*

Clash Power +1 for #1 Deployed Identity's Base Attack Skills (once per turn)  
If the Dashboard has Envy A-Reson., #1 Deployed Identity deals +10% damage with Base Skills

#### Kwestie

- **Identity Acquisition:** *sigh* C'mon, Mama! I thought I asked you to knock before barging into my room! I mean, it's not like I hate you coming in or anything, just... I was just flipping through some *Fixers Monthly* pages. ... Wanna come read with me and see who our next kill's gonna be, if you're not busy?
- **Morning Greeting:** Bruh, this show was rad as hell. I binged the whole season overnight. I think I'm gonna crash in a bit 'til... *yawn* mama gets home. Gee, 24-episode marathon really takes a lot outta ya.
- **Afternoon Greeting:** Go out to eat? Eugh, no thankee. I've got all the food I need in my room. Got nachos, cup noodles... Oh, and bop-tarts, every flavor. Just ignore the trash pile—shove it aside and take a seat.
- **Evening Greeting:** Mama's gotta carry out the Vengeances solo unlike the other bigger Brothers and Sisters, so she always gets home late. What do I do when I'm alone...? Well, same stuff as always. Watch a Fixer livestream, read some comic books, and... if I see some cool tech, well... Guess I'll try to replicate it?
- **Chatter #1:** Oh yeah, Fixers are peak radical. Duking it out with a badass Fixer, beating the crap outta each other 'till I pop their head off—nothing tops that, right? There's a buncha other stuff ya gotta consider too, like their fighting styles or gear. Like, are they with an Association, the Wings, or running a private Office? Also gotta consider which Workshop they're partnered with, whether they rely on techy stuff or pure physical grind, and wheth—oh c'mon, don't dip halfway through! You asked, didn'tcha?
- **Chatter #2:** Aw man... I've been tryna sell it to everyone, but apparently they're all too busy to read it. One of 'em's training all day, one of 'em's got "places to be," one of 'em's busy with "art,"... Hah, how come no one's interested in peak fiction? Hey, what about you? What? "Verily, the concept of Fixers of Justice is a self-contradictory logical fallacy"? Bro, who gives a shit if it doesn't make sense? It's a comic book!
- **Chatter #3:** Strongest Fixer in the City? You mean, excluding the Red Mist's god-tier era? Maaaybe the Indigo Elder, I'd say... Oh, but not Siegfried. Real talk, Athos or the Jade Qilin, sure, but does Siegfried even belong in this convo? Hmm... Siegfried, huh. The clips make him look kinda OP, but... I'm not sold that he's actually in that league.
- **Post-Uptie Chat 1:** My Brothers and Sisters in The Middle are super chill with me... until they check the Book, and their vibes do a total 180. Like there's some invisible wall between them and me. It's probably 'cuz I'm not one of their Sisters yet, even though I'm mama's daughter, so... yeah. Whatever. I'm good. Mama's all I need. Besides, I'll belong in The Middle with them someday.
- **Post-Uptie Chat 2:** Duels are cool, sure, but full-on brawls are so much more peak. Like, just look at the Fixer Associations—I mean, come on, Liu farms way more aura than Cinq ever could, no contest. Someday, once I've mastered everything mama teaches me... Maybe I'll get to jump the Liu Association with my Brothers and Sisters in the Middle fam!
- **Uptying:** Nahh, he folded way too quick. Was tryna see every single move he'd flexed about in interviews and video streams—dude looked exactly like that protagonist from *City Fighter 3* and all... Ugh, I really should've gotten an autograph before I kicked his ass into the afterlife.
- **Idle:** Leaping across rooftops of the City~ To protect its peace and safety~
- **Deployment:** Yep, saw this coming a mile away. Was chilling in wait mode for this.
- **Stage Entry:** Five... Four... Threetwoone! Here I go!
- **Viewed in Battle:** Didya see that move just now? That detail, man, that was just insane... Is this the way to move? Or—nah, like *this*?
- **Commencing Attack:** This is gonna be so dope!
- **Enemy Stagger:** Teehee. You malding, bro? Whatchagonna do about it?
- **Staggered:** Argh!
- **Enemy Killed:** Hah! In your dreams, dumbass~
- **Death:** Ma... ma...
- **Check Passed:** Hey, I'm my mama's daughter. 'Course I can handle this.
- **Check Failed:** This totally worked in the comic books... Why's it not working?
- **Victory Cry:** Ugh... you guys are so lame. I was tryna get home before mama finished work, and now I'm late 'cuz you sad losers kept running away. Looks like I'll only get to watch as far as that Dieci Fixers special episode today in that interview series...
- **Extra Conditions Fulfilled:** Hello, Mister and Miss Fixerinos, don't feel too bad about getting folded. It's not that you guys were weak or unprepared, I'm just that rad, mmkay? Phew... Well, that takes care of the last of the "Up-and-Coming Fixer Offices" featured in *Fixers Monthly*.
- **Defeat Wail:** Huh...? Huhhh...!? But mama said... this strat should work for all enemy types... Why...?

### 000 LCD OSIR Team — Ishmael
Season 7: Kumo no ito · oti on akA [Event]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 7: Kumo no ito · oti on akA [Event]                |
| HP                        | 85 (+2,96 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 40%                                                       |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | Syndicate, Limbus Company, LCD, Blade Lineage             |
| Słowa kluczowe            | Bleed, Poise                                              |
| Data aktualizacji         | 20260611                                                  |

#### Umiejętność 1 (×3): Rending Arts

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Wrath  | Slash |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
[Attack End] If this unit has [Haste], gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] (once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* [On Use] At 3+ [Haste], Clash Power +1  
[On Use] Gain +2 [Poise] Count  
[Attack End] If this unit has [Haste], gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] (once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* [On Use] At 5+ [Poise], Coin Power +1  
[On Use] Clash Power +1 for every 5 [Bleed] on target (max 2)  
[On Use] At 3+ [Haste], Clash Power +1  
[On Use] Gain +2 [Poise] Count  
[Attack End] If this unit has [Haste], gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] (once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Gain 1 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If this unit has [Dokkaebi Arms] and 3+ [Haste], Reuse this Coin (once per turn)

#### Umiejętność 2 (×2): Acupuncture

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Slash |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Gloom  | Slash |          3 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] Gain +3 [Poise] Count  
[Attack End] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every [Haste] on self (max 2, once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Crit] Gain 2 [Haste] next turn (once per turn)

*Od ulepszenia 2:* [On Use] At 3+ [Haste], Clash Power +2  
[On Use] Gain +3 [Poise] Count  
[Attack End] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every [Haste] on self (max 2, once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Crit] Gain 2 [Haste] next turn (once per turn)

*Od ulepszenia 4:* [On Use] At 5+ [Poise], Coin Power +1  
[On Use] Clash Power +1 for every 5 [Bleed] on target (max 2)  
[On Use] At 3+ [Haste], Clash Power +2  
[On Use] Gain +3 [Poise] Count  
[Attack End] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every [Haste] on self (max 2, once per turn)  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Hit] If this unit has [Dokkaebi Arms] and 3+ [Haste], Reuse this Coin (once per turn)  
Moneta 3: [On Crit] Gain 2 [Haste] next turn (once per turn)

#### Umiejętność 3 (×1): Lucent Rippling Flame

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Slash |          5 |         +4 |      3 |           +4 |    1 |

*Od ulepszenia 1:* Deal +1.5% damage on Critical Hit for every [Poise] on self (max 30%)  
[On Use] Final Power +1 for every 2 [Haste] on self (max 2)  
[On Use] At 10+ [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire], convert all Coins into [Unbreakable Coin]s  
[On Use] Gain 3 [Poise]  
[On Use] Gain 2 [Haste] next turn (once per turn)  
[Attack End] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every [Haste] on self (max 3, once per turn)  
Moneta 1: [On Hit] Gain +3 [Poise] Count  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 3: Deal +2% damage on Critical Hit for every [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self (max 20%)  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Slash Fragility] (once per turn)

*Od ulepszenia 4:* Deal +1.5% damage on Critical Hit for every [Poise] on self (max 30%)  
[On Use] Final Power +1 for every 2 [Haste] on self (max 2)  
[On Use] Coin Power +1 for every 6 ([Poise] on self + [Bleed] on target) (max 2)  
[On Use] At 10+ [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire], convert all Coins into [Unbreakable Coin]s  
[On Use] Gain 3 [Poise]  
[On Use] Gain 2 [Haste] next turn (once per turn)  
[Attack End] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every [Haste] on self (max 3, once per turn)  
Moneta 1: [On Hit] Gain +3 [Poise] Count  
Moneta 1: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]  
Moneta 2: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]  
Moneta 3: Deal +2% damage on Critical Hit for every [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self (max 20%)  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 3: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]

#### Umiejętność 4 (×0): To Claim Their Bones

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          5 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Unclashable]  
This Skill does not trigger Defense Skills  
Deal +0.5% damage for every 1% missing HP on self (max 20%)  
Deal +3% damage on Critical Hit for every [Haste] on self (max 15%)  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Paralyze] next turn

*Od ulepszenia 2:* [Unclashable]  
This Skill does not trigger Defense Skills  
Deal +0.5% damage for every 1% missing HP on self (max 20%)  
Deal +3% damage on Critical Hit for every [Haste] on self (max 15%)  
[On Use] Deal +1% damage for every [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self (max 15%)  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Paralyze] next turn

*Od ulepszenia 4:* [Unclashable]  
This Skill does not trigger Defense Skills  
Deal +0.5% damage for every 1% missing HP on self (max 20%)  
Deal +3% damage on Critical Hit for every [Haste] on self (max 15%)  
[On Use] Deal +1% damage for every [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self (max 15%)  
[On Use] Deal +1.5% damage on Critical Hit for every [Poise] on self (max 30%)  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Hit] Inflict 1 [Slash Fragility] (once per turn)  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Paralyze] next turn

#### Umiejętność 5 (×0): Even the Balance - Lucent Rippling Flame

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          5 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 1:* [Unclashable]  
This Skill does not trigger Defense Skills  
Deal +1.5% damage on Critical Hit for every [Poise] on self (max 30%)  
[On Use] Gain +3 [Poise] Count  
[Attack End] Consume all [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 4: At more than 15 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire], deal +5% damage on Critical Hit for every excess Stack (max 25%)  
Moneta 4: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [On Crit] At 5+ [Haste], Reuse this Coin (once per Skill)

*Od ulepszenia 4:* [Unclashable]  
This Skill does not trigger Defense Skills  
Deal +1.5% damage on Critical Hit for every [Poise] on self (max 30%)  
Deal +5% damage on Critical Hit for every [Haste] on self (max 25%)  
[On Use] Gain +3 [Poise] Count  
[Attack End] Consume all [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] on self  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 1: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Crit] Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire]  
Moneta 4: At more than 15 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire], deal +5% damage on Critical Hit for every excess Stack (max 25%)  
Moneta 4: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [On Crit] At 5+ [Haste], Reuse this Coin (once per Skill)

#### Obrona: I'll Light the Path Forward

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          5 |         +8 |      1 |           +2 |    1 |
|          4 | Pride   | obrona: blok |          5 |         +8 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
[Combat Start] Gain 1 [Assist Defense] (once per turn)  
[On Use] Gain 2 [Haste] next turn (once per turn)  
[On Use] Gain +2 [Poise] Count (once per turn)  
[Clash Win] Gain 3 [Poise]  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
[Combat Start] Gain 1 [Assist Defense] (once per turn)  
[On Use] Gain 2 [Haste] next turn (once per turn)  
[On Use] Gain +2 [Poise] Count (once per turn)  
[Clash Win] Gain 3 [Poise]  
[Skill End] If this unit has [Haste], gain 2 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] (once per turn)  
Moneta 1: [Unbreakable Coin]

#### Obrona: Observing the Stones on the Board

| Ulepszenie | Grzech | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | obrona: blok |          4 |         +9 |      1 |           +2 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
[Assist Defense] Exclusive Skill  
  
[On Use] Gain 3 [Poise]  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
[Assist Defense] Exclusive Skill  
[On Use] Heal 5 SP on target this unit guarded using [Assist Defense]  
[On Use] Gain 3 [Poise]  
Moneta 1: [Unbreakable Coin]

#### Pasywka bojowa: Demonfire Spinecleaver

*od ulepszenia 1*

On Defense Skill Clash Lose, if this unit has 3+ [Haste], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)

#### Pasywka bojowa: To Where I Must Return

*od ulepszenia 1*

Upon entering the Encounter for the first time, this unit gains [Bearing of a Salsu] for every Blade Lineage Identity on the field excluding this unit (max 3)  
  
If 3 or more Blade Lineage Identities, excluding this unit, are defeated in this Encounter:  
- Before Skill Use, if this unit did not have [Swordplay of the Homeland], gain [Swordplay of the Homeland]  
- When this unit gains [Poise] Potency and [Poise] Count with its Skill or Coin effects, gain 1 additional [Poise] Potency and [Poise] Count  
- If 5 or more Blade Lineage Identities are defeated, gain 2 additional [Poise] Potency and [Poise] Count instead

#### Pasywka bojowa: Demonfire Spinecleaver

*od ulepszenia 2*

On Defense Skill Clash Lose, if this unit has 3+ [Haste], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)

#### Pasywka bojowa: To Where I Must Return

*od ulepszenia 2*

Upon entering the Encounter for the first time, this unit gains [Bearing of a Salsu] for every Blade Lineage Identity on the field excluding this unit (max 3)  
  
If 3 or more Blade Lineage Identities, excluding this unit, are defeated in this Encounter:  
- Before Skill Use, if this unit did not have [Swordplay of the Homeland], gain [Swordplay of the Homeland]  
- When this unit gains [Poise] Potency and [Poise] Count with its Skill or Coin effects, gain 1 additional [Poise] Potency and [Poise] Count  
- If 5 or more Blade Lineage Identities are defeated, gain 2 additional [Poise] Potency and [Poise] Count instead

#### Pasywka bojowa: Limbus Company Specialized Custom Prosthetic Prototype mk5 - Dokkaebi Arms

*od ulepszenia 2; rezonans 3× Pride*

Combat Start: Gain [Dokkaebi Arms] and heal (Pride Reson.) SP for Blade Lineage allied Identities excluding this unit  
  
Combat Start: If there is an allied Identity at less than 50% HP on the field excluding this unit, gain 1 [Assist Defense] (once per turn)  
  
Skill End: Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every 3 [Poise] Potency on self (max 5, 2 times per turn)

#### Pasywka bojowa: Demonfire Spinecleaver

*od ulepszenia 3*

On Base Attack Skill End, if this unit has 15+ [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire], activate "Even the Balance - Lucent Rippling Flame" (once per turn)  
  
On Defense Skill Clash Lose, if this unit has 3+ [Haste], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)

#### Pasywka bojowa: To Where I Must Return

*od ulepszenia 3*

Upon entering the Encounter for the first time, this unit gains [Bearing of a Salsu] for every Blade Lineage Identity on the field excluding this unit (max 3)  
  
If 3 or more Blade Lineage Identities, excluding this unit, are defeated in this Encounter:  
- Before Skill Use, if this unit did not have [Swordplay of the Homeland], gain [Swordplay of the Homeland]  
- When this unit gains [Poise] Potency and [Poise] Count with its Skill or Coin effects, gain 1 additional [Poise] Potency and [Poise] Count  
- If 5 or more Blade Lineage Identities are defeated, gain 2 additional [Poise] Potency and [Poise] Count instead

#### Pasywka bojowa: Limbus Company Specialized Custom Prosthetic Prototype mk5 - Dokkaebi Arms

*od ulepszenia 3; rezonans 3× Pride*

Combat Start: Gain [Dokkaebi Arms] and heal (Pride Reson.) SP for Blade Lineage allied Identities excluding this unit  
  
Combat Start: If there is an allied Identity at less than 50% HP on the field excluding this unit, gain 1 [Assist Defense] (once per turn)  
  
Skill End: Gain 1 [Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire] for every 3 [Poise] Potency on self (max 5, 2 times per turn)

#### Pasywka wsparcia: Cut Down What Must Be Felled

*od ulepszenia 3; rezonans 3× Pride*

1 ally with the fastest Speed deals +10% damage using Slash Skills  
- If the said ally has [Haste], deal +15% damage using Slash Skills instead

#### Kwestie

- **Identity Acquisition:** "A mass outbreak of Distortion shares a common"... uh, common... Tsk. I know I read this part in the manual. Common... Ah... It's gone—I can't remember.
- **Morning Greeting:** ... I still can't get used to waking at an hour this late, after idling in bed through the early hours of the day. Back during my life in the Blade Lineage, I would rise before daybreak and set out as my feet would carry me. Here in the LCD, though, one of my seniors seems averse to the idea of getting to work so early in the morning—so I make sure to report in right on the dot.
- **Afternoon Greeting:** I know well enough that excess food dulls the body, so I always try to watch what I'm eating... But it seems rather inappropriate to refuse every sweet treat my seniors offer me. ... Besides, I've never had the chance to taste anything so sweet and scrumptious back home. That's another reason that it's not easy for me to say "No, thank you."
- **Evening Greeting:** Oh... No, I'm done with work. I was simply committing what I'd learned today to memory—learning something new tends to keep me awake at night. The way of a Salsu, who carves out the path forward by the force of one's blade, is nothing like this company's directive... I suspect the forthcoming lessons won't be easy to digest for me.
- **Chatter #1:** My mentor's mind... is yet to regain its former tranquility. I've much to discuss with him regarding the Blade Lineage and S Corp., but he doesn't seem eager to broach the subject, so I have no choice but to wait indefinitely for his recovery. Until then, I'll do what I must, remaining by his side to offer him what assistance I can. As for what comes after... that's another mystery.
- **Chatter #2:** Resting in warm quarters surrounded by kind and caring seniors... It's a frightening amazement how fast complacency sets in. I'd thought my resolve to return to S Corp. was unshakable, but even that rock-ribbed determination seems to falter as I spend more days in comfort. In times like this, I must remind myself... not to forget. To try all the harder to hold onto the purpose I carried in my heart when I left S Corp.
- **Chatter #3:** Those who sought only the liberty to brandish their swords with abandon have deserted us, while those who shared with us the commitment to someday return to S Corp. had their lives cut short by none other than the sword of their very own mentor. Only I alone... remain unashamed to use the name "Blade Lineage."
- **Post-Uptie Chat 1:** These prosthetic arms the Phenomena Deciphering Team provided me were already more than what I could have asked for, and now they've even gifted me such a fine sword... I never thought I'd be shown such generosity when I'm already relying on their hospitality. I intend to make myself useful and earn everything they've given me—and more. I refuse to be the sort of person who takes kindness for granted.
- **Post-Uptie Chat 2:** My battle prowess falls short of that of my seniors, nor am I as perceptive or intelligent as the Lady Team Leader. I draw the arc of my blade along the trajectory of my life, I cut down what must be felled, and spill the lifeblood of that which must be killed—human and Distortion alike. For no other reason than that this is how a Salsu must carry herself.
- **Uptying:** The winds may wear me down, and the rains may weather me hollow, but the edge of my blade shall never dull. Therefore, I will take up my burden as I am bidden to carry myself. *exhale* LCD On-site Investigative Reasoning Team Ishmael—now commencing Distortion capture as directed.
- **Idle:** Would you mind keeping a little distance when you speak? I was told that pacing about distractedly and crowding around the monitor in confusion are strictly forbidden.
- **Deployment:** ... We're leaving already? Oh, but I haven't finished perusing the manual—Ah, coming!
- **Stage Entry:** *exhale* Light the lantern and open the path ahead.
- **Viewed in Battle:** ... Step back, please. You are inviting undue danger by coming close.
- **Commencing Attack:** Draw the sword... and fell!
- **Enemy Stagger:** When a foe's points of liberty are all chained...
- **Staggered:** This may be the time to fall back...
- **Enemy Killed:** Trap the stones and capture them all!
- **Death:** Straight and true... was my blade. That alone... is enough.
- **Check Passed:** It's all thanks to your teachings, seniors.
- **Check Failed:** I still have much to learn...
- **Victory Cry:** Suppression complete. This should fulfill the terms of the contract, but now we will never know how that soul Distorted into such a form.
- **Extra Conditions Fulfilled:** ... They're coming back. Back from the Distorted form to that of a human. The way of a Salsu would never have achieved this outcome. I finally understand what I must learn here in the OSIR Team before I depart for S Corp.
- **Defeat Wail:** Our stones on the board are driven to fatal positions, cornered on every side. We ought to devise a proper strategem to counter this... Oh. A Letter of Explanation and Apology? Oh, no, I'll write it, but it's just that... I... I've never had to write one before... Um, all right. I'll submit it at once if you give me the format.

### 000 Haute Couture:: Boutique du Rouge — Ishmael
Season 8: Punctum

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 8: Punctum                                         |
| HP                        | 85 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 4–6 / 4–6                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 50%                                                       |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | Le Rouge, Sisyphe                                         |
| Słowa kluczowe            | Bleed, Charge                                             |
| Data aktualizacji         | 20260917                                                  |

#### Umiejętność 1 (×3): Ahh... You Can't Hear It, Can You?

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Pierce |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Wrath  | Pierce |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] At 80%+ HP, gain +3 [Pulsation] Count  
Moneta 1: [On Hit] Gain +2 [Pulsation] Count  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count

*Od ulepszenia 2:* At 2+ [Pulsation], Coin Power +1  
[On Use] At 80%+ HP, gain +3 [Pulsation] Count  
Moneta 1: [On Hit] Gain +3 [Pulsation] Count  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count

*Od ulepszenia 4:* At 2+ [Pulsation], Coin Power +1  
[On Use] At 80%+ HP, gain +5 [Pulsation] Count  
[On Use] Clash Power +1 for every 3 [Bleed] on target (max 2)  
Moneta 1: [On Hit] Gain +3 [Pulsation] Count  
Moneta 2: [On Hit] Inflict +2 [Bleed] Count

#### Umiejętność 2 (×2): Indeed, the Silence of the Voice Did Not Signify Its Absence!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Pierce |          4 |         +5 |      2 |           +2 |    1 |
|          3 | Envy   | Pierce |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Gain +2 [Pulsation] Count  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: If this unit has [Full Makeover], Reuse this Coin once (once per Skill)  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [Reuse - On Hit] Heal ([Pulsation] Potency x 2)% HP (max 10%)

*Od ulepszenia 2:* Final Power +1 for every 2 [Pulsation] (max 2)  
[On Use] At fewer than 10 [Pulsation] Count, consume 3(10 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 10  
[On Use] Consume 10 [Pulsation] Count to gain Coin Power +1  
[On Use] If target has 6+ [Bleed], Coin Power +1  
[Before Attack] If this unit has [Full Makeover], deal +20% damage  
- If this unit does not have [Full Makeover], consume 20% HP on self to activate the above effect  
Moneta 1: [On Hit] Gain +4 [Pulsation] Count  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: If this unit has [Full Makeover], Reuse this Coin once (once per Skill)  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] At 3+ [Pulsation], inflict 1 [Lust Fragility] next turn (once per turn)  
Moneta 2: [Reuse - On Hit] Heal ([Pulsation] Potency x 3)% HP (max 15%)

*Od ulepszenia 4:* Final Power +1 for every 2 [Pulsation] (max 2)  
[On Use] At fewer than 10 [Pulsation] Count, consume 3(10 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 10  
[On Use] Consume 10 [Pulsation] Count to gain Coin Power +1  
[On Use] If target has 6+ [Bleed], Coin Power +1  
[Before Attack] If this unit has [Full Makeover], deal +40% damage  
- If this unit does not have [Full Makeover], consume 20% HP on self to activate the above effect  
Moneta 1: [On Hit] Gain +4 [Pulsation] Count  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: If this unit has [Full Makeover], Reuse this Coin once (once per Skill)  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] At 2+ [Pulsation], inflict 1 [Lust Fragility] next turn (once per turn)  
Moneta 2: [Reuse - On Hit] Heal ([Pulsation] Potency x 3)% HP (max 15%)

#### Umiejętność 3 (×1): Scrape It Out, Rip It Off, and Nail It Down!

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          4 |         +3 |      3 |           +3 |    1 |
|          4 | Lust   | Pierce |          5 |         +3 |      3 |           +3 |    1 |

*Od ulepszenia 3:* Deal +5% damage for every [Pulsation] (max 25%)  
[Combat Start] At lower than 50% HP, or if this unit has [Full Makeover], convert all Coins on this Skill to [Unbreakable Coin]s  
[On Use] At fewer than 15 [Pulsation] Count, consume 3(15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15  
[On Use] Consume 15 [Pulsation] Count to gain Coin Power +3  
[On Use] Coin Power +1 for every 6 [Bleed] on target (max 2)  
[Before Attack] If this unit has [Full Makeover], deal +40% damage  
- If this unit does not have [Full Makeover], consume 20% HP on self to activate the above effect  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: If this unit has [Full Makeover], Reuse this Coin once (once per Skill)  
Moneta 3: [On Hit] Deal Lust damage equal to ([Pulsation] Potency on self x 10)% of this Coin's final damage (max 30%)  
Moneta 3: [Reuse - On Hit] Heal ([Pulsation] Potency x 4)% HP (max 20%)

*Od ulepszenia 4:* Deal +10% damage for every [Pulsation] on self (max 50%)  
[Combat Start] At lower than 50% HP, or if this unit has [Full Makeover], convert all Coins on this Skill to [Unbreakable Coin]s  
[On Use] At fewer than 15 [Pulsation] Count, consume 3(15 - current [Pulsation] Count)% HP to raise [Pulsation] Count to 15  
[On Use] Consume 15 [Pulsation] Count to gain Coin Power +3  
[On Use] Coin Power +1 for every 6 [Bleed] on target (max 2)  
[Before Attack] If this unit has [Full Makeover], deal +40% damage  
- If this unit does not have [Full Makeover], consume 20% HP on self to activate the above effect  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 4 [Bleed]  
Moneta 3: If this unit has [Full Makeover], Reuse this Coin once (once per Skill)  
Moneta 3: [On Hit] Deal Lust damage equal to ([Pulsation] Potency on self x 10)% of this Coin's final damage (max 30%)  
Moneta 3: [Reuse - On Hit] Heal ([Pulsation] Potency x 4)% HP (max 20%)

#### Obrona: Of Course... There was Meaning to this World After All

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | obrona: kontra |          4 |         +4 |      2 |           +2 |    1 |
|          4 | Lust   | obrona: kontra |          4 |         +5 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [Clashable Counter]  
[Combat Start] At 10% or lower HP, gain 2 [Changing Room] and enter [Changing Room] (once per Encounter)  
[Combat Start] If this unit does not have [Full Makeover], consume 20% HP on self and gain +10 [Aggro] to this Skill Slot next turn (once per turn)  
Moneta 1: [On Hit] Gain +4 [Pulsation] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]

*Od ulepszenia 4:* [Clashable Counter]  
[Combat Start] At 10% or lower HP, gain 2 [Changing Room] and enter [Changing Room] (once per Encounter)  
[Combat Start] If this unit does not have [Full Makeover], consume 20% HP on self and gain +10 [Aggro] to this Skill Slot next turn (once per turn)  
[On Use] Final Power +1 for every 2 [Pulsation] Potency (max 2)  
[On Use] Deal +10% damage for every 4 [Bleed] on target (max 40%)  
Moneta 1: [On Hit] Gain +4 [Pulsation] Count  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] If this unit has [Full Makeover], heal 10% HP (once per turn)

#### Obrona: As the Voice Says, I Gladly Withdraw into Myself

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          6 |         +9 |      1 |           +3 |    1 |
|          4 | Lust    | obrona: blok |          6 |         +9 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Changing Room] exclusive Skill  
[Clashable Guard]  
[Combat Start] At 10+ [Pulsation] Count, consume 10 [Pulsation] Count to apply 1 [Power Up] next turn to 2 allies with the earliest Deployment orders (once per turn)  
[Combat Start] Heal 50% HP (once per turn)  
[Clash Win] Gain +5 [Pulsation] Count (4 times per turn)  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Changing Room] exclusive Skill  
[Clashable Guard]  
[Combat Start] At 10+ [Pulsation] Count, consume 10 [Pulsation] Count to apply 1 [Power Up] next turn to 2 allies with the earliest Deployment orders (once per turn)  
- If the affected ally is a Rouge Identity, gain +5 [Pulsation] Count next turn and additionally apply 1 [Damage Up] on the said ally  
[Combat Start] Heal 100% HP (once per turn)  
[Clash Win] Remove 1 random removable negative effect applied to self (once per turn)  
[Clash Win] Gain +5 [Pulsation] Count (4 times per turn)  
Moneta 1: [Unbreakable Coin]

#### Pasywka bojowa: Into the Changing Room...

*od ulepszenia 1*

Gain 1 [Pulsation] for every 10 cumulative [Pulsation] Count this unit consumes in this Encounter  
  
HP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1  
(At 1 HP, Base Skill effects that consume HP will be activated for free)  
  
In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [Changing Room] and enter the [Changing Room] state (once per Encounter)  
- If this unit entered [Changing Room] state via its Defense Skill effects, the above effect will not trigger for the rest of the Encounter  
  
When entering [Changing Room] state, gain Shield equal to this unit's max HP  
- Shield gained from this effect does not expire at Turn End  
- When [Changing Room] state expires, Shield gained from the above effect expires  
  
- While in the [Changing Room] state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills  
  
Turn End: At 0 [Changing Room] Stack, leave [Changing Room] state and enter [Full Makeover] state; then, gain +5 [Pulsation] Count

#### Pasywka bojowa: Into the Changing Room...

*od ulepszenia 2*

Gain 1 [Pulsation] for every 10 cumulative [Pulsation] Count this unit consumes in this Encounter  
  
HP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1  
(At 1 HP, Base Skill effects that consume HP will be activated for free)  
  
In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [Changing Room] and enter the [Changing Room] state (once per Encounter)  
- If this unit entered [Changing Room] state via its Defense Skill effects, the above effect will not trigger for the rest of the Encounter  
  
When entering [Changing Room] state, gain Shield equal to this unit's max HP  
- Shield gained from this effect does not expire at Turn End  
- When [Changing Room] state expires, Shield gained from the above effect expires  
  
- While in the [Changing Room] state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills  
  
Turn End: At 0 [Changing Room] Stack, leave [Changing Room] state and enter [Full Makeover] state; then, gain +5 [Pulsation] Count

#### Pasywka bojowa: Cradle of Change

*od ulepszenia 2; posiadane 1× Wrath, posiadane 1× Lust, posiadane 2× Envy*

On Base Skill Use, at fewer than 10 [Pulsation] Count, Clash Power +2  
  
If this unit is in [Full Makeover] state, heal 8% HP On Hit using Base Skills (5 times per turn)

#### Pasywka wsparcia: [Actrice Haute Couture du Rouge] - Robes

*od ulepszenia 3; rezonans 3× Lust*

#1 and #2 Deployed allies heal +20% more HP from Passive, Skill, and Coin effects  
  
On Lust A-Reson., #1 and #2 allies take -10% damage from Skills for the turn

#### Kwestie

- **Identity Acquisition:** Have you found an outfit to your liking? *chuckle* Go ahead and see how it feels to the touch. They say you can't appreciate the true value of Rouge fashion until you've laid your fingertips on the material.
- **Morning Greeting:** The Noir side has been enjoying rather warm sunshine as of late. Maybe this is the season to scrape and rip out the Golden Hide those miserable hoarders are keeping to themselves.
- **Afternoon Greeting:** We use most of the flesh and hide taken from our customers for clothing. But every now and then... I like to sample some myself. Sometimes, the only way to get a better feel for the material... is to personally experience the sensation of having them ground between your teeth... and land on your tongue.
- **Evening Greeting:** When I take a quick stroll during the off seasons, I often see pieces of the Golden Hide scattered throughout the department store—in the cracks on the walls, lodged inside mannequins... Clothes fashioned from the Golden Hide tend to be the trailblazers of each trend, often becoming so influential that they characterize the whole season.
- **Chatter #1:** There's a limit to how many eyeballs you can rake in with simplistic metrics like high sales volume. The lower floors can scramble to clear out their stock before the season ends and call it a day, but up here... we ask the questions that really matter: *who* buys our product, and *how* do they buy it? Those stupid Noirs on the other side of the floor don't seem to get that, so I have that over them.
- **Chatter #2:** Dear customer, surely you don't think this dress is overpriced? As it should be obvious to discerning eyes like yours, apparel of my design contains a more generous proportion of the Golden Hide. They're in an entirely different class from the clothes downstairs, which only include paltry dregs just so they can mark up their items with false advertising.
- **Chatter #3:** It's not that I don't sympathize with those madmen who wander my shop and their plights. The Voice that the sunshine whispered into my ears was... so warm... and kind... I felt as though it could embrace every last one of my pains.
- **Post-Uptie Chat 1:** Though that Voice was my faith, it was never my god. I prayed and prayed, but it only returned the same canned phrases, stretched thin by endless repetition. But our new God, the cherished one... never leaves our prayers unanswered—and never fails to return questions.
- **Post-Uptie Chat 2:** When I first heard the Voice whispering in my ears... when the cherished one so graciously accepted the handkerchief I made... I felt like I was about to burst with joy. I have faith that the cherished one will lead us, the flock, in our grief... And eventually bring us Rouges to tear off every last bit of the Golden Hide in the Grand Magasin, so that we would be comforted under its cozy blanket.
- **Uptying:** Yearn...! Consume...! The Golden Hide is wasted in the hoarding hands of the Noirs—tear them out of the walls! Every last scrap!
- **Idle:** Don... Desire... The Voice may have faded, but I can't seem to forget it.
- **Deployment:** By my own hand, I will fell anything that dares stand in the cherished one's path.
- **Stage Entry:** If this be my calling...!
- **Viewed in Battle:** Hm... Most places'll turn you away if you show up in that getup. Why don't you stop by my shop sometime?
- **Commencing Attack:** Whisper your Voice to me again!
- **Enemy Stagger:** Stupid...
- **Staggered:** Nailed down... once again...
- **Enemy Killed:** And... to the exit you go!
- **Death:** Ah... I collapse to the ground again...
- **Check Passed:** The cherished one's awakening at the Cradle has enabled this success.
- **Check Failed:** ... My faith isn't so weak as to be shaken by this setback.
- **Victory Cry:** Le Rouge... has surpassed Le Noir in sales for this season. But this is not nearly enough to satisfy the cherished one. This campaign will never end, not until we've torn away every last piece of the Noirs' Golden Hide and claimed it for ourselves...
- **Extra Conditions Fulfilled:** It took many Seasons, but thanks to the cherished one's blessing, the Noirs on this floor will finally be shown to the exit. All right, then. It's high time for a renovation—let's do away with this sad, depressingly Noir interior and replace it all with the flamboyant, Rouge beauty. We'll have even more customers clamoring for the fashion only Le Rouge can offer!
- **Defeat Wail:** Arrgh... The Voice, I—the Voice is gone...! Why have you abandoned me?! No, no, no...! I have to... I have to recite the mantra once again. Remember the Voice... remember the Words...!
