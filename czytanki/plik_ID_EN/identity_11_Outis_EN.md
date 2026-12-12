# Limbus Company — Outis: Identity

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

> This Sinner could serve as an excellent advisor depending on your capability.
> However, she also has a meddlesome tendency, so it is recommended to keep her satisfied with short replies of agreement.
> She is an expert when it comes to tactics and various pearls of wisdom about life,
> making her advice all the more valuable for your mission.
> In addition, she possesses a vast knowledge of workshop technologies;
> you could trust her with simple repairs of the bus.
> [NOTICE]: Unlike the other Sinners, accessing records pertaining to the past of this Sinner is not permitted.
> [WARNING]: Keep an eye on this Sinner and beware that she does not exercise her cunning intellect
> for purposes other than completing our company's mission.

## Katalog Identity

| Rzadkość | Identity                                     | Sezon                                   | Grzech wyróżniony | Tagi                                       | Słowa kluczowe  |
| -------: | -------------------------------------------- | --------------------------------------- | ----------------- | ------------------------------------------ | --------------- |
|        0 | LCB Sinner                                   | Standard                                | Sloth             | Limbus Company, LCB                        | Rupture         |
|       00 | Blade Lineage Salsu                          | Standard                                | Wrath             | Syndicate, Blade Lineage                   | Poise           |
|       00 | G Corp. Head Manager                         | Season 1: Orientation                   | Sloth             | G Corp.                                    | Sinking         |
|      000 | Seven Assoc. South Section 6 Director        | Standard                                | Glut.             | Fixer, Seven Association                   | Rupture         |
|      000 | Molar Office Fixer                           | Season 2: Reminiscence [Special         | Sloth             | Fixer, Molar Office                        | Tremor          |
|          |                                              |   Attendance Check Event]               |                   |                                            |                 |
|       00 | Cinq Assoc. South Section 4                  | Standard                                | Pride             | Fixer, Cinq Association                    | Poise           |
|      000 | Lobotomy E.G.O::Magic Bullet                 | Walpurgisnacht - II                     | Pride             | Lobotomy Corp. Headquarters, E.G.O Gear, L | Burn            |
|          |                                              |                                         |                   |   Corp.                                    |                 |
|      000 | Wuthering Heights Chief Butler               | Season 4: Clear All Cathy               | Pride             | Fixer, Wuthering Heights                   | Sinking         |
|       00 | The Ring Pointillist Student                 | Standard                                | Lust              | The Fingers, Student, School of            | Bleed           |
|          |                                              |                                         |                   |   Pointillism, The Ring                    |                 |
|      000 | W Corp. L3 Cleanup Captain                   | Standard                                | Pride             | W Corp.                                    | Charge, Rupture |
|      000 | The Barber of La Manchaland                  | Season 5: Oblivion                      | Glut.             | Bloodfiend, Third Kindred, La Manchaland   | Bleed           |
|      000 | Heishou Pack - Mao Branch                    | Season 5: Oblivion [Nocturnal Sweeping] | Sloth             | Heishou Pack, Heishou Pack - Mao Branch, H | Rupture         |
|          |                                              |                                         |                   |   Corp.                                    |                 |
|      000 | T Corp. Class 3 VDCU Staff                   | Season 6: Zàng Huā Yín [Timekilling     | Pride             | T Corp.                                    | Tremor          |
|          |                                              |   Time BokGak]                          |                   |                                            |                 |
|      000 | LCA Udjat Vanguard Team 3 Leader             | Season 7: Kumo no ito · oti on akA      | Pride             | Limbus Company, LCA                        | Tremor, Sinking |
|      000 | The House of Spiders: The Middle Nursefather | Season 7: Kumo no ito · oti on akA      | Lust              | The Fingers, Great Sister, The House of    | Burn, Bleed     |
|          |                                              |                                         |                   |   Spiders, The Middle                      |                 |
|      000 | Wedge Office Rep                             | Walpurgisnacht - X                      | Lust              | Fixer, Wedge Office                        | Tremor, Poise   |

## Profile

### 0 LCB Sinner — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 0                                                         |
| Sezon                     | Standard                                                  |
| HP                        | 60 (+2,07 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −4                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | Limbus Company, LCB                                       |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Pulled Blade

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          3 |         +1 |      3 |           +3 |    1 |
|          3 | Sloth  | Pierce |          3 |         +2 |      3 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 2: [Heads Hit] Inflict 2 Rupture

*Od ulepszenia 2:* Moneta 2: [On Hit] Inflict 2 Rupture

*Od ulepszenia 4:* Moneta 2: [On Hit] Inflict 2 Rupture  
Moneta 3: [Heads Hit] Inflict 1 Rupture

#### Umiejętność 2 (×2): Backslash

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          3 |         +4 |      2 |           +3 |    1 |
|          3 | Pride  | Slash |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Pride  | Slash |          5 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: If user’s Speed is faster than target’s, +10% Damage  
Moneta 2: If user’s Speed is faster than target’s, +10% Damage

*Od ulepszenia 2:* Moneta 1: If user’s Speed is faster than target’s, +20% Damage  
Moneta 2: If user’s Speed is faster than target’s, +20% Damage

#### Umiejętność 3 (×1): Piercing Thrust

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Pierce |          6 |        +14 |      1 |           +3 |    1 |
|          4 | Gloom  | Pierce |          7 |        +14 |      1 |           +3 |    1 |

*Od ulepszenia 3:* If target’s HP is above 50%, deal +20% damage

*Od ulepszenia 4:* If target’s HP is above 50%, deal +20% damage  
Moneta 1: [On Hit] Inflict +1 Rupture Count

#### Obrona: Evade

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |
|          4 | Sloth   | obrona: unik |          2 |        +10 |      1 |           −3 |    1 |

#### Pasywka bojowa: Executor

*od ulepszenia 1; posiadane 4× Sloth*

If target’s SP is below 0, deal +10% damage.

#### Pasywka wsparcia: Military Mindset

*od ulepszenia 3; posiadane 5× Sloth*

1 ally with the most HP deals +30% damage to enemies below 0 SP.

#### Kwestie

- **Identity Acquisition:** My name is Outis. I hope you’ll remember it well, Executive Manager.
- **Morning Greeting:** A fine morning, Executive Manager! Have you had your breakfast? You seem concerningly feeble; allow me to remind you that it’s important to have a balanced diet!
- **Afternoon Greeting:** An outstanding leader such as yourself should not be subject to the pathetic humiliation of eating all alone! I shall join you at your table!
- **Evening Greeting:** I advise you to sleep early in order to take on tomorrow’s tasks in good shape.
- **Chatter #1:** While I am busy, I am fully willing to pause all my ongoing tasks if you summon me.
- **Chatter #2:** How much are you ready to sacrifice for victory, Executive Manager? How much of yourself are you willing to let go if it means you can win…?
- **Chatter #3:** The absurdity of having to carry out missions with rookies who haven’t even set foot on a real battlefield… Ah, I am most definitely not referring to you, Executive Manager.
- **Idle:** Executive Manager? It’s dangerous to go out alone, especially for someone who is as incapable of combat as you are!
- **Deployment:** I will make a sortie right away.
- **Stage Entry:** Outis, joining the battle.
- **Viewed in Battle:** Do you have any business with me, Executive Manager?
- **Commencing Attack:** As you order.
- **Enemy Stagger:** The plan is going smoothly.
- **Staggered:** Ugh!
- **Enemy Killed:** A sound strategy.
- **Ally Death:** Rookies.
- **Check Passed:** This victory can only be attributed to your excellent planning.
- **Check Failed:** The fault is mine…
- **Victory Cry:** Splendid as always, Executive Manager!
- **Extra Conditions Fulfilled:** This was 99% your brilliant leadership and 1% my competence!
- **Defeat Wail:** In any case, it’s neither of our faults, Executive Manager.

### 00 Blade Lineage Salsu — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Standard                                                  |
| HP                        | 82 (+2,82 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 1–4 / 1–5 / 2–5 / 2–5                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Wrath                                                     |
| Tagi                      | Syndicate, Blade Lineage                                  |
| Słowa kluczowe            | Poise                                                     |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Draw of the Sword

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          3 |         +6 |      1 |           +1 |    1 |
|          3 | Wrath  | Slash |          4 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Gain 2 [Poise]

*Od ulepszenia 2:* Moneta 1: [Heads Hit] Gain 4 [Poise]

*Od ulepszenia 4:* At 5+ [Poise], Coin Power +1  
Moneta 1: [On Hit] Gain 4 [Poise]

#### Umiejętność 2 (×2): Acupuncture

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Pierce |          4 |         +4 |      2 |           +1 |    1 |
|          3 | Lust   | Pierce |          5 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* Moneta 2: [Heads Hit] Gain 1 Slash DMG Up next turn

*Od ulepszenia 2:* [Clash Win] Gain +1 [Poise] Count  
Moneta 2: [Heads Hit] Gain 2 Slash DMG Up next turn

*Od ulepszenia 4:* [Clash Win] Gain +2 [Poise] Count  
Moneta 2: [Heads Hit] Gain 2 Slash DMG Up next turn

#### Umiejętność 3 (×1): Decisive Dive

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Slash |          6 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 3:* If target’s HP is below 25%, Final Power +2  
Moneta 2: [On Crit] Raise first Stagger Threshold by 20% of damage dealt

*Od ulepszenia 4:* If target’s HP is below 50%, Final Power +2  
Moneta 2: [On Crit] Raise first Stagger Threshold by 20% of damage dealt

#### Obrona: Evade

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |
|          4 | Pride   | obrona: unik |          3 |        +10 |      1 |           +1 |    1 |

*Od ulepszenia 4:* At 6+ [Poise], Coin Power +3

#### Pasywka bojowa: Levelheaded

*od ulepszenia 2; rezonans 2× Pride*

Deal +20% damage to targets below 25% HP.

#### Pasywka wsparcia: Double Tap

*od ulepszenia 3; posiadane 4× Pride*

1 ally with the most SP deals +30% damage to enemies below 25% HP.

#### Kwestie

- **Identity Acquisition:** I’ve followed the flow to this place, and I’ll cut down all that impedes it.
- **Morning Greeting:** I normally rise early in the morning. Watching the sun on the horizon gives me the feeling that the day has begun.
- **Afternoon Greeting:** Rodion… She kept on insisting that she take me to a restaurant. Though the concept is foreign to me, it would seem that some people derive joy from eating.
- **Evening Greeting:** When you wish to clear your mind, admiring the moonlight can help.
- **Chatter #1:** You shouldn’t restrain yourself from cutting down whatever obstructs your way, even if it is to wound your heart as well.
- **Chatter #2:** I dislike long conversation. No words hold more weight than those of clashing blades.
- **Chatter #3:** Bearing a sword naturally makes your mind calm and your actions swift.
- **Post-Uptie Chat 1:** To become a leader is to sail a vast sea. It is a wide-spanning ordeal, with no destination in clear sight… yet there is nowhere to fall back to.
- **Post-Uptie Chat 2:** To what extents are you willing to go for the sake of your goal, Executive Manager? Alongside that… how much of yourself can you withstand to forfeit?
- **Idle:** These days, advanced technology makes erasing bloodstains a trivial task, as though it were only right that we forget about death that easily.
- **Uptying:** If you so wish… I shall serve you.
- **Deployment:** I will dispatch them.
- **Stage Entry:** It’s time to have blades meet.
- **Viewed in Battle:** I’d appreciate it if you could keep it simple.
- **Commencing Attack:** I won’t stand back.
- **Enemy Stagger:** I should be able to slay them with ease.
- **Staggered:** Mmpf!
- **Enemy Killed:** A result earned through calmness.
- **Ally Death:** That must be tough to recover, Executive Manager.
- **Check Passed:** I see you know your way around a sword.
- **Check Failed:** It was my fault for neglecting to train.
- **Victory Cry:** I only followed the path I saw.
- **Extra Conditions Fulfilled:** I slew them all, dancing along with the flow.
- **Defeat Wail:** I hold no regrets.

### 00 G Corp. Head Manager — Outis
Season 1: Orientation

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Season 1: Orientation                                     |
| HP                        | 76 (+2,6 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 4–6 / 4–7 / 4–8 / 4–8                                     |
| Poziom obrony             | poziom +2                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 65% / 35%                                                 |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | G Corp.                                                   |
| Słowa kluczowe            | Sinking                                                   |
| Data aktualizacji         | 20230227                                                  |

#### Umiejętność 1 (×3): Order

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          3 |         +6 |      1 |           −1 |    1 |
|          3 | Sloth  | Pierce |          4 |         +6 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [On Hit] Apply 1 Protection to the ally with the slowest Speed

*Od ulepszenia 2:* Moneta 1: [On Hit] Apply 2 Protection to the ally with the slowest Speed

*Od ulepszenia 4:* If target has 5+ [Sinking], Coin Power +2  
Moneta 1: [On Hit] Apply 2 Protection to the ally with the slowest Speed

#### Umiejętność 2 (×2): Onslaught Command

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          4 |        +10 |      1 |           −1 |    1 |
|          3 | Glut.  | Blunt |          5 |        +10 |      1 |           −1 |    1 |
|          4 | Glut.  | Blunt |          6 |        +10 |      1 |           −1 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Apply 1 Damage Up to the ally with the slowest Speed

*Od ulepszenia 2:* [On Use] Apply 1 Attack Power Up to the ally with the slowest Speed  
Moneta 1: [Heads Hit] Apply 2 Damage Up to the ally with the slowest Speed

*Od ulepszenia 4:* [On Use] Apply 1 Attack Power Up to the ally with the slowest Speed  
Moneta 1: [On Hit] Apply 2 Damage Up to the ally with the slowest Speed

#### Umiejętność 3 (×1): Focus

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Blunt |          6 |        +16 |      1 |           −1 |    1 |

*Od ulepszenia 3:* Moneta 1: [On Hit] Inflict 5 [Sinking]  
Moneta 1: [On Hit] Inflict 2 Attack Power Down

*Od ulepszenia 4:* Moneta 1: [On Hit] Inflict 5 [Sinking]  
Moneta 1: [On Hit] Inflict 2 Attack Power Down  
Moneta 1: [Heads Hit] Inflict 4 [Sinking]

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |
|          4 | Sloth   | obrona: blok |          9 |         +4 |      1 |           +2 |    1 |

#### Pasywka bojowa: Morale Boost

*od ulepszenia 2; rezonans 2× Sloth*

Next turn, apply 2 [Haste] to self and allies who are adjacent to this unit on the Dashboard this turn.

#### Pasywka wsparcia: Valor

*od ulepszenia 3; posiadane 4× Sloth*

1 ally with the most HP randomly gains 1 Attack Power Up, 1 Defense Power Up, or 1 Protection at the start of the combat phase.

#### Kwestie

- **Identity Acquisition:** As of this moment, anyone who frowns at me will be dishonorably discharged.
- **Morning Greeting:** Oversleeping is not tolerated on my watch. Such tardiness in wartime is flat out asking to be killed.
- **Afternoon Greeting:** Look at those slackers, getting ready to roam about looking for a place to eat… I suggest we stock rations on the bus.
- **Evening Greeting:** I haven’t had the luxury of proper sleep for a long time. I saw firsthand the devastation that awaited me after a moment of rest.
- **Chatter #1:** I never quite expected to meet the man here—our wartime hero who had vanished as soon as the war was over…
- **Chatter #2:** A swarm of insects never knows retreat. They rush out without a hint of reservation, and their jaws gnaw even the dead.
- **Chatter #3:** My old subordinates… They would charge ahead at a single gesture of my hand, advancing until nothing but empty husks remained in their wake. A stark contrast to what I have here.
- **Post-Uptie Chat 1:** I am still unaccustomed to the blue sky, as well as the fact that I can freely breathe this air… and the absence of shouts and cries that would break the dawn.
- **Post-Uptie Chat 2:** Receiving commands from someone with zero experience in combat was unfathomable to me. However… I’m learning here that every rule has its exceptions.
- **Idle:** Perhaps a squad-wide roll call will knock some sense into them…
- **Uptying:** Salutations. I shall do my utmost to serve.
- **Deployment:** Ready to sortie!
- **Stage Entry:** I’m counting on your command.
- **Viewed in Battle:** Do you need my advice?
- **Commencing Attack:** Charging in.
- **Enemy Stagger:** I spotted a vulnerability.
- **Staggered:** Tch!
- **Enemy Killed:** Where do I go next?
- **Ally Death:** There will be full-on roll call tonight.
- **Check Passed:** Excellent command.
- **Check Failed:** I can’t expect every order to be flawless.
- **Victory Cry:** You’re worse than pests.
- **Extra Conditions Fulfilled:** I must acknowledge that your leadership rivals mine.
- **Defeat Wail:** If only I had assumed total command…

### 000 Seven Assoc. South Section 6 Director — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 86 (+2,96 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 5–6 / 5–7 / 5–8 / 5–8                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×1 (Normal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 60%                                                       |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Fixer, Seven Association                                  |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20230406                                                  |

#### Umiejętność 1 (×3): Predictive Analysis

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Blunt |          5 |         +4 |      1 |           +0 |    1 |
|          3 | Glut.  | Blunt |          6 |         +4 |      1 |           +0 |    1 |

*Od ulepszenia 1:* In a clash, opponent has -1 Clash Power  
Moneta 1: [Heads Hit] Inflict 1 Paralyze next turn

*Od ulepszenia 2:* In a clash, opponent has -2 Clash Power  
Moneta 1: [On Hit] Inflict 1 Paralyze next turn

*Od ulepszenia 4:* In a clash, opponent has -2 Clash Power  
Moneta 1: [On Hit] Inflict 1 Paralyze next turn  
Moneta 1: [On Hit] Inflict 1 Rupture

#### Umiejętność 2 (×2): Field Command

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Slash |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Sloth  | Slash |          5 |         +5 |      2 |           +0 |    1 |

*Od ulepszenia 1:* In a clash, opponent has -1 Clash Power  
Moneta 1: [Heads Hit] Inflict +1 Rupture Count  
Moneta 1: [Heads Hit] Inflict 2 Defense Level Down next turn  
Moneta 2: [Heads Hit] Inflict +1 Rupture Count  
Moneta 2: [Heads Hit] Inflict 2 Defense Level Down next turn

*Od ulepszenia 2:* In a clash, opponent has -2 Clash Power  
Moneta 1: [On Hit] Inflict +1 Rupture Count  
Moneta 1: [On Hit] Inflict 2 Defense Level Down next turn  
Moneta 2: [On Hit] Inflict +1 Rupture Count  
Moneta 2: [On Hit] Inflict 2 Defense Level Down next turn

*Od ulepszenia 4:* In a clash, opponent has -2 Clash Power  
Moneta 1: [On Hit] Inflict +1 Rupture Count  
Moneta 1: [On Hit] Inflict 2 Defense Level Down next turn  
Moneta 2: [On Hit] Inflict +2 Rupture Count  
Moneta 2: [On Hit] Inflict 2 Defense Level Down next turn

#### Umiejętność 3 (×1): Exploit the Gap

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Blunt |          6 |         +2 |      3 |           +0 |    1 |

*Od ulepszenia 3:* In a clash, opponent has -2 Clash Power  
Moneta 1: [On Hit] Inflict 2 Offense Level Down next turn  
Moneta 3: [On Hit] Deal bonus Slash damage by 15% of damage dealt  
Moneta 3: [On Hit] Inflict Weakness Analyzed next turn

*Od ulepszenia 4:* In a clash, opponent has -2 Clash Power  
If target has 7+ [Rupture], Coin Power +2  
Moneta 1: [On Hit] Inflict 2 Offense Level Down next turn  
Moneta 3: [On Hit] Deal bonus Slash damage by 15% of damage dealt  
Moneta 3: [On Hit] Inflict Weakness Analyzed next turn

#### Obrona: I'll Take the Lead

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         13 |         +4 |      1 |           +5 |    1 |
|          4 | Glut.   | obrona: blok |         13 |         +7 |      1 |           +5 |    1 |

[On Use] Gain 1 Haste and 1 Defense Power Up next turn

#### Pasywka bojowa: Grasping Vulnerabilities

*od ulepszenia 2; rezonans 3× Glut.*

When attacking a target with a damage type the target is “Weak” or “Fatal” to, deal +10% damage.

#### Pasywka wsparcia: Relay Intelligence

*od ulepszenia 3; posiadane 4× Glut.*

1 ally with the fastest Speed deals +10% damage when attacking a target with a damage type the target is “Weak” or “Fatal” to.

#### Kwestie

- **Identity Acquisition:** Hm, it’s Outis. What brings you here?
- **Morning Greeting:** Work is under prep at this time of day, so I can do little for you even if you visit me now… Well, I suppose I can hear what you have to say.
- **Afternoon Greeting:** Lunch? Ah, you can leave it there. I’m rather busy with this document… Oh, you were asking to eat out? Sorry, I can’t make time for that.
- **Evening Greeting:** You can leave the office before I do—I’ll be fine. It’s only right that superiors take on difficult matters.
- **Chatter #1:** Could you get me some black tea? Here’s the money you need. Get something for yourself too.
- **Chatter #2:** Although I can’t spare much time… I can’t keep someone waiting forever. What is your business?
- **Chatter #3:** While fieldwork isn’t all too bad… It just doesn’t compare to the comfort of sitting at a desk.
- **Post-Uptie Chat 1:** Section 6 may be on the bottom rung, but it does have its share of valuable individuals. I’ve been noticing more of them lately… Their taste in drinks matches mine, too.
- **Post-Uptie Chat 2:** …with all that said, I’ve been meaning to hear the thoughts of someone I know I can trust. …re you dozing off? Hm, work must have worn you out. I’ll give you half a day off, so go get the rest you need. We can talk after you’ve recovered.
- **Idle:** This is Outis, Director of the Southern Branch’s Section 6. I’m away right now, so if you have any important matters to share, leave a message after the beep.
- **Uptying:** This means more fieldwork for me, doesn’t it… Well, fine. I won’t turn down additional experience.
- **Deployment:** Need a field commander?
- **Stage Entry:** …Let’s go.
- **Viewed in Battle:** Do you have an opinion you want to voice?
- **Commencing Attack:** I’ll take charge.
- **Enemy Stagger:** You’re full of gaps.
- **Staggered:** Kgh…
- **Enemy Killed:** There goes one.
- **Death:** As I feared… I’m not fit for the field…
- **Check Passed:** Just as predicted.
- **Check Failed:** This was… not quite what I predicted.
- **Victory Cry:** That was a fine constitutional. Let’s get back to the office.
- **Extra Conditions Fulfilled:** Ran riot a little harder than I thought… It would be a waste to confine these capabilities to a desk.
- **Defeat Wail:** Tch… I’ve rusted all too soon, haven’t I?

### 000 Molar Office Fixer — Outis
Season 2: Reminiscence [Special Attendance Check Event]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 2: Reminiscence [Special Attendance Check Event]   |
| HP                        | 68 (+2,39 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −3                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | Fixer, Molar Office                                       |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20231004                                                  |

#### Umiejętność 1 (×3): Wait Up!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Slash |          4 |         +6 |      1 |           +1 |    1 |
|          3 | Wrath  | Slash |          4 |         +7 |      1 |           +1 |    1 |

*Od ulepszenia 1:* If this Skill is Discarded, gain +3 Tremor Count  
Moneta 1: [Heads Hit] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)

*Od ulepszenia 2:* If this Skill is Discarded, gain +4 Tremor Count  
[On Use] Gain +2 Tremor Count  
At 6+ Tremor Count, gain Final Power +1  
Moneta 1: [On Hit] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)

*Od ulepszenia 4:* If this Skill is Discarded, gain +4 Tremor Count  
[On Use] Gain +2 Tremor Count  
At 6+ Tremor Count, gain Final Power +2  
Moneta 1: [On Hit] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)

#### Umiejętność 2 (×2): Slice

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |          2 |         +5 |      3 |           +4 |    1 |
|          3 | Lust   | Blunt |          3 |         +5 |      3 |           +4 |    1 |

*Od ulepszenia 1:* [On Use] Discard the Skill of lowest rank in all of this unit's Skill Slots  
Moneta 1: [Heads Hit] Inflict 1 Tremor  
Moneta 2: [Heads Hit] Inflict 1 Tremor  
Moneta 3: [On Hit] At 6+ Tremor Count, trigger Tremor Burst. Reduce target's Tremor Count by 1

*Od ulepszenia 2:* If this Skill is Discarded, gain 1 [Offense Level Up]  
[On Use] Discard the Skill of lowest rank in all of this unit's Skill Slots  
Moneta 1: [On Hit] Inflict 1 Tremor  
Moneta 2: [On Hit] Inflict 1 Tremor  
Moneta 3: [On Hit] At 6+ Tremor Count, trigger Tremor Burst. Reduce target's Tremor Count by 1

*Od ulepszenia 4:* If this Skill is Discarded, gain 1 [Offense Level Up]  
[On Use] Discard the Skill of lowest rank in all of this unit's Skill Slots  
Moneta 1: [On Hit] Inflict 2 Tremor  
Moneta 2: [On Hit] Inflict 2 Tremor  
Moneta 3: [On Hit] At 6+ Tremor Count, trigger Tremor Burst. Reduce target's Tremor Count by 1

#### Umiejętność 3 (×1): Daring Decision

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Sloth  | Blunt |          4 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* [On Use] Discard this unit's Skills in descending order of ranks from all of its Skill Slots  
Spend 10 Tremor Count to gain Coin Power +1  
Moneta 1: [On Hit] Inflict 4 Tremor  
Moneta 1: [On Hit] If the Skill spent Tremor Count, inflict +3 Tremor Count  
Moneta 2: [Heads Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1  
Moneta 3: [Heads Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1  
Moneta 4: [Heads Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1

*Od ulepszenia 4:* [On Use] Discard this unit's Skills in descending order of ranks from all of its Skill Slots  
Spend 10 Tremor Count to gain Coin Power +2  
Moneta 1: [On Hit] Inflict 4 Tremor  
Moneta 1: [On Hit] If the Skill spent Tremor Count, inflict +3 Tremor Count  
Moneta 2: [On Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1  
Moneta 3: [On Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1  
Moneta 4: [On Hit] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1

#### Obrona: Hangover Cure

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +5 |      1 |           +0 |    1 |
|          4 | Sloth   | obrona: blok |         12 |         +5 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] Discard the Skill of lowest rank in all of this unit's Skill Slots

*Od ulepszenia 4:* [On Use] Discard the Skill of lowest rank in all of this unit's Skill Slots

#### Pasywka bojowa: Drinking Boast

*od ulepszenia 2; posiadane 5× Sloth*

Upon triggering Tremor Burst on an enemy, inflict 30% of Raised Stagger Threshold as Sloth damage (Max 20; rounded down)

#### Pasywka wsparcia: Carrot & Stick

*od ulepszenia 3; posiadane 3× Sloth*

1 ally that has the most Tremor Count gains +1 more Tremor Count from Skill effects

#### Kwestie

- **Identity Acquisition:** Ah... What is it? Slowly, I've got a hell of a hangover.
- **Morning Greeting:** Ugh... Damn hangovers... Ah, a contract? I'm sorry, but please go talk to the other— Hurk.
- **Afternoon Greeting:** Phew, I'm finally starting to feel a bit better. I think I'll skip wine this lunch.
- **Evening Greeting:** Ah, I'm meeting someone for dinner tonight, so if you'll excuse me... ... Am I going out for drinks again? Well, it's not like I have a choice in the matter! It's for a meeting with a very important client, I'll have you know.
- **Chatter #1:** Sometimes, what you need is a daring decision.
- **Chatter #2:** Keep your friends close. You never know when or where they'll come in handy. ... I'm too materialistic? Don't be so obtuse. I'm not talking about money... exclusively.
- **Chatter #3:** Haah... I'm already nervous. We're going to have to take the WARP train for this contract, but every time I ride one of those things I feel like I'm about to hurl. Ugh, it's not because I'm drunk!
- **Post-Uptie Chat 1:** I can be pretty crafty when it comes to fighting. Now, observe. Instead of going in straight for an attack, create an opening through a parry first!... Before taking them out.
- **Post-Uptie Chat 2:** These scuffles were around every corner when I lived in the Backstreets. That's why, if it's not anything too challenging, I'd rather leave it to the other two... But things don't always work out the way I want them to, do they?
- **Idle:** Water... I need some water...
- **Uptying:** Do I really need to get involved in this...? But since you're asking nicely, sure.
- **Deployment:** Ah... Heading out?
- **Stage Entry:** W—wait up, slow down a sec...
- **Viewed in Battle:** What, something wrong?
- **Commencing Attack:** Let's get this party started.
- **Enemy Stagger:** Ah~ Did I hit ya too hard?
- **Staggered:** Tsk.
- **Enemy Killed:** Phew! Hmph, you could’ve tried dodging that.
- **Death:** Suppose... I went in too deep... without a good backup... That was foolish... of me.
- **Check Passed:** Huh? That's it...?
- **Check Failed:** Dammit... Should've sobered up first.
- **Victory Cry:** I wasn't even trying that hard. Not bad though, huh?
- **Extra Conditions Fulfilled:** Another tale to share with my drinking buddies. Huhu, excellent.
- **Defeat Wail:** No... way...! Haah, was it my fault...?

### 00 Cinq Assoc. South Section 4 — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Standard                                                  |
| HP                        | 82 (+2,82 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–6 / 3–7 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×2 (Fatal), Pierce ×0,5 (Endure), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 50%                                                       |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Fixer, Cinq Association                                   |
| Słowa kluczowe            | Poise                                                     |
| Data aktualizacji         | 20231221                                                  |

#### Umiejętność 1 (×3): Marche

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Pierce |          2 |         +4 |      2 |           −1 |    1 |
|          3 | Pride  | Pierce |          3 |         +4 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [On Use] Gain 2 [Haste] next turn  
Moneta 1: [Heads Hit] Gain +1 [Poise] Count  
Moneta 2: [Heads Hit] Gain +1 [Poise] Count

*Od ulepszenia 2:* [On Use] Gain 2 [Haste] next turn  
[On Use] This slot gains 1 [Aggro] next turn  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Gain +1 [Poise] Count

*Od ulepszenia 4:* [On Use] Gain 2 [Haste] next turn  
[On Use] This slot gains 3 [Aggro] next turn  
Moneta 1: [On Hit] Gain +1 [Poise] Count  
Moneta 2: [On Hit] Gain +1 [Poise] Count

#### Umiejętność 2 (×2): Punition

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Pierce |          3 |         +5 |      2 |           −1 |    1 |
|          3 | Gloom  | Pierce |          4 |         +5 |      2 |           −1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [Heads Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 1 [Bind] next turn

*Od ulepszenia 2:* If this unit's Speed is faster than the target's, Coin Power +1  
[On Use] Gain +2 [Poise] Count  
[On Use] This Skill Slot gains 2 [Aggro] next turn  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Bind] next turn

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, Coin Power +2  
[On Use] Gain +2 [Poise] Count  
[On Use] This Skill Slot gains 4 [Aggro] next turn  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Bind] next turn

#### Umiejętność 3 (×1): Balestra Fente

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Pierce |          8 |        +14 |      1 |           −1 |    1 |

*Od ulepszenia 3:* At 7+ [Poise], Final Power +2  
[Clash Win] Gain [Poise] based on Clash count (Max 10)  
Moneta 1: [On Hit] Inflict [Declared Duel - Outis]  
Moneta 1: [On Hit] Apply 1 Haste next turn to 2 allies with the slowest Speed  
Moneta 1: [On Crit] +50% Damage on Critical Hit

*Od ulepszenia 4:* At 7+ [Poise], Final Power +4  
[Clash Win] Gain [Poise] based on Clash Count (Max 10)  
Moneta 1: [On Hit] Inflict [Declared Duel - Outis]  
Moneta 1: [On Hit] Apply 2 Haste next turn to 2 allies with the slowest Speed  
Moneta 1: [On Crit] +70% Damage on Critical Hit

#### Obrona: Retraite

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |
|          4 | Pride   | obrona: unik |          5 |        +10 |      1 |           +5 |    1 |

*Od ulepszenia 1:* If this unit's Speed is faster than the target's, Coin Power +1  
[On Evade] Gain 1 [Poise] (Max 5)

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, gain Coin Power based on Speed difference (Coin Power +1 for every Speed difference; max 3)  
[On Evade] Gain 1 [Poise] (Max 10)

#### Pasywka bojowa: Redirect

*od ulepszenia 2; posiadane 3× Pride*

On Evade, gain 1 [Haste] next turn (Max 3)

#### Pasywka bojowa: Redirect

*od ulepszenia 4; posiadane 3× Pride*

On Evade, gain 1 [Haste] next turn; lower this unit's Stagger Threshold by 5 (Max 3)

#### Pasywka wsparcia: Mentor's Counsel

*od ulepszenia 3; rezonans 3× Pride*

If the fastest ally's Speed is faster than Speed of all enemies, the fastest ally gains Clash Power +1

#### Pasywka wsparcia: Mentor's Counsel

*od ulepszenia 4; rezonans 3× Pride*

If the fastest ally's Speed is faster than Speed of all enemies, the fastest ally gains Clash Power +1  
If the said ally is a Cinq Association Fixer, the fastest ally deals +10% Pierce Damage

#### Kwestie

- **Identity Acquisition:** Now, accept the duel. Or flee like the dirty coward you are.
- **Morning Greeting:** I hope you had a pleasant night. I must apologize for my curt greeting. I have business to attend to.
- **Afternoon Greeting:** Aha, so you plan to dine here. This place is well known for its simple, quick, yet high-quality à la carte meals. Now, if you will excuse me, I must take my leave.
- **Evening Greeting:** Turning in for the night, I see. Rest well.
- **Chatter #1:** I wouldn't call this a patrol... no. The alleys are rife with those who seek us to duel in their stead. I am simply in search of potential clients.
- **Chatter #2:** In combat, every move is critical indeed... But I am of the opinion that there is one move that holds paramount importance. A single clash, a determined thrust to impale my opponent.
- **Chatter #3:** Fighting multiple enemies at once is antithetical to the way we duel, yes. But if they were to be corralled into a narrow alleyway, I am rather confident that I should have no trouble making short work of them.
- **Post-Uptie Chat 1:** One cannot twirl their sword through every battle. Sometimes we face foes that prefer close-quarters combat, so close that our blades become unwieldy. I would need to keep a trick up my sleeve in case of such instances.
- **Post-Uptie Chat 2:** A duelist's greatest opportunity is when the opponent attempts a furious charge. I can redirect that very force against them without spending much of my own energy.
- **Idle:** I will take my leave, if you have no further business to discuss.
- **Uptying:** Yes, it is an honor to be acknowledged by you. I will not disappoint.
- **Deployment:** I'm always ready.
- **Stage Entry:** Step forth, my opponent!
- **Viewed in Battle:** ... I'm a bit preoccupied at the moment.
- **Commencing Attack:** A perfect distance.
- **Enemy Stagger:** Hmph, predictable.
- **Staggered:** Agh...
- **Enemy Killed:** Ah, my victory.
- **Death:** Gah... what... a shame...
- **Check Passed:** Hm, that was rather straightforward.
- **Check Failed:** ... I wasn't expecting to duel something like this...
- **Victory Cry:** A fair duel. All fell silent before this blade.
- **Extra Conditions Fulfilled:** I can say with certainty that a painting of this duel would become nothing short of a masterpiece.
- **Defeat Wail:** I suppose a proper duelist must accept when she is... beaten.

### 000 Lobotomy E.G.O::Magic Bullet — Outis
Walpurgisnacht - II

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Walpurgisnacht - II                                       |
| HP                        | 66 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −3                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Lobotomy Corp. Headquarters, E.G.O Gear, L Corp.          |
| Słowa kluczowe            | Burn                                                      |
| Data aktualizacji         | 20240111                                                  |

#### Umiejętność 1 (×3): Ignition

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Blunt |          2 |         +4 |      2 |           +3 |    1 |
|          3 | Wrath  | Blunt |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 [Dark Flame] next turn  
Moneta 2: [On Hit] Inflict [Burn] equal to [Dark Flame] on target

*Od ulepszenia 2:* Coin Power +1 for every 3 [Burn] on target (Max 2)  
Moneta 1: [Heads Hit] Inflict 1 [Dark Flame] next turn  
Moneta 2: [On Hit] Inflict [Burn] equal to [Dark Flame] on target

*Od ulepszenia 4:* Coin Power +1 for every 3 [Burn] on target (Max 3)  
Moneta 1: [On Hit] Inflict 1 [Dark Flame] next turn  
Moneta 2: [On Hit] Inflict [Burn] equal to [Dark Flame] on target

#### Umiejętność 2 (×2): Detonate Magic Bullet

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Pride  | Blunt |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* If target has 6+ [Burn], Coin Power +1  
Moneta 1: [On Hit] At less than 4 [Magic Bullet], gain 1 [Magic Bullet]; then, inflict [Dark Flame] equal to [Magic Bullet] next turn  
Moneta 2: [Heads Hit] Inflict [Burn] equal to [Dark Flame] on target

*Od ulepszenia 2:* Coin Power +1 for every 6 [Burn] on target (Max 2)  
Moneta 1: [On Hit] At less than 4 [Magic Bullet], gain 1 [Magic Bullet]; then, inflict [Dark Flame] equal to [Magic Bullet] next turn  
Moneta 2: [On Hit] Inflict [Burn] equal to [Dark Flame] on target

*Od ulepszenia 4:* Coin Power +1 for every 6 [Burn] on target (Max 3)  
Moneta 1: [On Hit] At less than 4 [Magic Bullet], gain 1 [Magic Bullet]; then, inflict [Dark Flame] equal to [Magic Bullet] next turn  
Moneta 2: [On Hit] Inflict [Burn] equal to [Dark Flame] on target

#### Umiejętność 3 (×1): Magic Bullet Fire

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |         15 |         +4 |      1 |           +5 |    1 |

*Od ulepszenia 3:* Deal +0.5% damage for every [Burn] on target (Max 15%)  
  
[Before Attack] Gain 1 [Magic Bullet]  
- Lose (([Magic Bullet] -1)x5) SP  
- Atk Weight becomes equal to [Magic Bullet] value  
- At 10 or less SP, 50% chance to attack indiscriminately  
  
[Attack End] If at 7 [Magic Bullet], reset to 0 (Counts as spending the last Ammo)  
Moneta 1: [On Hit] Inflict [Dark Flame] equal to [Magic Bullet] next turn

*Od ulepszenia 4:* Deal +1% damage for every [Burn] on target (Max 30%)  
  
[Before Attack] Gain 1 [Magic Bullet]  
- Lose (([Magic Bullet] -1)x5) SP  
- Atk Weight becomes equal to [Magic Bullet] value  
- At 10 or less SP, 50% chance to attack indiscriminately  
  
[Attack End] If at 7 [Magic Bullet], reset to 0 (Counts as spending the last Ammo)  
Moneta 1: [On Hit] Inflict [Dark Flame] equal to [Magic Bullet] next turn

#### Obrona: The Price of a Bullet

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |
|          4 | Pride   | obrona: blok |         10 |         +4 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [On Use] Gain 1 [Magic Bullet] (Once per turn)  
[Skill End] Lose SP equal to [Magic Bullet]

*Od ulepszenia 4:* [On Use] Gain 1 [Magic Bullet] (Once per turn)  
[On Use] Gain Final Power equal to ([Magic Bullet] x2)  
[Skill End] Lose SP equal to [Magic Bullet]

#### Pasywka bojowa: The Marksman's Smoking Pipe

*od ulepszenia 2; posiadane 3× Pride*

If the main target's Defense Level is currently lowered by 4 or more, gain ([Burn] on main target/2) [Poise] Before Attack (Max 20 per turn)

#### Pasywka bojowa: The Marksman's Smoking Pipe

*od ulepszenia 4; posiadane 3× Pride*

If the main target's Defense Level is currently lowered by 4 or more, gain ([Burn] on main target) [Poise] Before Attack (Max 20 per turn)

#### Pasywka wsparcia: Request Work

*od ulepszenia 3; rezonans 3× Pride*

1 ally with the most SP deals +10% damage with E.G.O Skills

#### Pasywka wsparcia: Request Work

*od ulepszenia 4; rezonans 3× Pride*

1 ally with the most SP deals +10% damage with E.G.O Skills  
If the E.G.O Skill consumes 7+ E.G.O resources, deal additional +5% damage

#### Kwestie

- **Identity Acquisition:** Don't step into my line of fire. Unless you'd like to be made a target of the Devil's Bullet, that is.
- **Morning Greeting:** Don't get too used to the tranquility of this morning. A stray bullet will soon shatter through the windows of a containment unit.
- **Afternoon Greeting:** It seems that other departments wear their cuts and bruises like medals. A most meaningless posturing. In our department... survival alone is more than enough of a recognition.
- **Evening Greeting:** We must be at full alert if the light goes out. That thing... must be watching us through its sights. Even in the dark.
- **Chatter #1:** Had I not found my home here, perhaps I would have become a soldier of a different Wing. When all personnel began fleeing in terror, I held my firearm fast, its muzzle glowing red-hot, and sought my target in the dull gloom of the chemical smoke.
- **Chatter #2:** As Captain of the Training Team, I have but one advice. You must NOT place your faith in human rationality here. Not even mine.
- **Chatter #3:** Some of my team look up to me as a hero. Some fear me, thinking me a cold-blooded killer. Ridiculous, isn't it? All I have ever done was to follow the manager's orders to the letter.
- **Post-Uptie Chat 1:** I used to hesitate about... the 'definition' of what I killed. Because if I were to define my targets in certain ways... the thought of the bullet puncturing their hearts and breaking their skulls caused my aim to waver... So I went to Ms. Hod for her counsel. There, I came to an understanding that they're all just... targets. Nothing more, nothing less.
- **Post-Uptie Chat 2:** Yes, I am aware. That at the bottom of this magazine awaits a bullet with my name on it. It will strike me down with a painless precision. ... As I have done so to all that I have set my sights on.
- **Idle:** One must wonder if this bullet is taxed as well. Are they an exception, as they were generated by an Abnormality? Or is the Lobotomy Corporation taxed for them regardless?
- **Uptying:** I remember the day when it offered me the contract.
- **Deployment:** I am always ready.
- **Stage Entry:** Time to let the shells hit the floor.
- **Viewed in Battle:** I have them in my sights. State your business, quickly.
- **Commencing Attack:** For the perfect shot.
- **Enemy Stagger:** Bullseye.
- **Staggered:** Ach...
- **Enemy Killed:** Worry not. There won't be any pain.
- **Death:** ... The contract won't end here...
- **Check Passed:** Indeed. These bullets are infallible.
- **Check Failed:** Though you may see a missed shot, I see an inevitability. For that is the nature of the contract.
- **Victory Cry:** The bullets will continue to regenerate, and I will continue to pull the trigger.
- **Extra Conditions Fulfilled:** Should the Manager order me to fire... the bullet will penetrate the target. Wherever it is, whichever it is, or whoever it is. Even... the loved ones.
- **Defeat Wail:** Perhaps a certain hesitation remained still in my sights.

### 000 Wuthering Heights Chief Butler — Outis
Season 4: Clear All Cathy

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 4: Clear All Cathy                                 |
| HP                        | 66 (+2,28 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom −3                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Fixer, Wuthering Heights                                  |
| Słowa kluczowe            | Sinking                                                   |
| Data aktualizacji         | 20240328                                                  |

#### Umiejętność 1 (×3): Knocking

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          2 |         +4 |      2 |           +2 |    1 |
|          3 | Pride  | Blunt |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* Moneta 2: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 2:* [On Use] If target has 7+ Sinking, Coin Power +1  
Moneta 2: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 4:* [On Use] If target has 5+ [Sinking], Coin Power +1  
Moneta 2: [On Hit] Inflict 2 [Sinking]

#### Umiejętność 2 (×2): Dusting

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Gloom  | Blunt |          3 |         +4 |      3 |           +2 |    1 |
|          3 | Gloom  | Blunt |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [Clash Win] Inflict +1 [Sinking] Count  
Moneta 2: [On Hit] Inflict 3 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 2:* [Clash Win] Inflict +2 [Sinking] Count  
Moneta 2: [On Hit] Inflict 3 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Sinking]

*Od ulepszenia 4:* [On Use] If target has 5+ [Sinking], Coin Power +1  
[Clash Win] Inflict +2 [Sinking] Count  
Moneta 2: [On Hit] Inflict 3 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Sinking]

#### Umiejętność 3 (×1): As Mistress Commands

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Blunt |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* [Clash Win] Inflict +3 [Sinking] Count  
Moneta 4: [On Hit] Inflict 3 [Echoes of the Manor] next turn  
Moneta 4: [On Hit] If target has [Echoes of the Manor], inflict Gloom Affinity damage equal to half of [Sinking] Potency on target (max 20)

*Od ulepszenia 4:* [On Use] If target has 7+ [Sinking], Coin Power +1  
[Clash Win] Inflict +3 [Sinking] Count  
Moneta 4: [On Hit] Inflict 3 [Echoes of the Manor] next turn  
Moneta 4: [On Hit] If target has [Echoes of the Manor], inflict Gloom Affinity damage equal to [Sinking] Potency on target (max 30)

#### Obrona: Insolent Fool...!

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          3 |        +10 |      1 |           −3 |    1 |
|          4 | Gloom   | obrona: unik |          4 |        +10 |      1 |           −3 |    1 |

*Od ulepszenia 1:* [On Evade] Inflict 1 [Sinking] (3 times per turn)

*Od ulepszenia 4:* [On Evade] Inflict 1 [Sinking] (6 times per turn)

#### Pasywka bojowa: The Mistress's Voice...!

*od ulepszenia 2; rezonans 3× Gloom*

- When clashing against targets that have less than -25 SP, Clash Power +1 and deal +10% damage  
- Deal +15% damage against targets that have [Echoes of the Manor]  
- When winning a Clash without losing a single Coin, heal 10 SP. If this unit is already at max SP, gain 2 [Offense Level Up] next turn (2 times per turn)

#### Pasywka bojowa: The Mistress's Voice...!

*od ulepszenia 4; rezonans 3× Gloom*

- When clashing against targets that have less than 0 SP, Clash Power +1 and deal +20% damage  
- Deal +30% damage against targets that have [Echoes of the Manor]  
- When winning a Clash without losing a single Coin, heal 10 SP. If this unit is already at max SP, gain 3 [Offense Level Up] next turn (2 times per turn)

#### Pasywka wsparcia: Butler Training

*od ulepszenia 3; posiadane 4× Gloom*

Clash Power +1 to 1 ally that has the most SP when Clashing against targets that have less than -25 SP

#### Kwestie

- **Identity Acquisition:** Did you make sure to clean the dirt from your boots? I implore you to not touch a single thing, even furniture, in this manor without my explicit permission.
- **Morning Greeting:** It's time to let the manor breathe. Open the curtains. Let the rushing gale and the pale ray of sunlight breathe through the manor's lungs!
- **Afternoon Greeting:** Warm yourself by this hearth should you feel the chill in your bones. It is the only place in this manor where you may feel any degree of warmth.
- **Evening Greeting:** The tempest howls... I shall open the windows. So that... so that the voice of my Mistress grow clearer to my ears.
- **Chatter #1:** Do not hesitate to ask me if you are looking for something. I know this manor like the back of my hand; I know every location of every item in this house, from furniture to the smallest utensil.
- **Chatter #2:** Two and a half spoons of syrup, temperature moderately yet pleasantly warm. Documents waiting for your review have been placed on the desk. ... The hunt for the frenzied wolf is nigh, and our preparation cannot be more complete.
- **Chatter #3:** My ancestors are all laid to rest beneath this manor. Though the end of this contract lies in an ineffably far future... I know that its terms shall one day come to be.
- **Post-Uptie Chat 1:** There are times when I would feel this insatiable, hypogean thirst... But I endure, for I await the day when this suffering would be rewarded. When that single swill of the waters graces my parched throat... oh, it shall be so ecstatic...
- **Post-Uptie Chat 2:** We are contracted with the earth that this manor is built upon. No wuthering tempest, no lightning, no accursed wolf shall stand in our way until the contract is fulfilled.
- **Idle:** She's noticed your presence the moment you stepped foot in this manor. You cannot hide from the Mistress, no matter where you are.
- **Uptying:** Ah, a gift from the Mistress of the manor. I most graciously accept her offering.
- **Deployment:** Time to receive the uninvited guests.
- **Stage Entry:** I shall return before the next luncheon.
- **Viewed in Battle:** Is something not to your liking?
- **Commencing Attack:** If anyone even dares to lay their hands on this land, on the Mistress...
- **Enemy Stagger:** Leave now or suffer, uninvited guest.
- **Staggered:** Oh, I hear it. The rush of the hypogean waters... it beckons me...
- **Enemy Killed:** Every uninvited thing must be removed from the premises.
- **Death:** No, I can't... not before I drink from the waters...
- **Check Passed:** I have done as you commanded.
- **Check Failed:** This was my fault. My deepest apologies... Mistress.
- **Victory Cry:** Now, let us return to Wuthering Heights. There are many tasks at hand.
- **Extra Conditions Fulfilled:** Ah, you have witnessed me, my Mistress. I thank for your commendations; every single uninvited guest has been dealt with.
- **Defeat Wail:** My deepest apologies, Mistress. We were... underprepared.

### 00 The Ring Pointillist Student — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 00                                                        |
| Sezon                     | Standard                                                  |
| HP                        | 69 (+2,26 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 2–5 / 3–6 / 3–6                                     |
| Poziom obrony             | poziom −2                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | The Fingers, Student, School of Pointillism, The Ring     |
| Słowa kluczowe            | Bleed                                                     |
| Data aktualizacji         | 20240516                                                  |

#### Umiejętność 1 (×3): Dotting

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Pierce |          2 |         +4 |      2 |           +0 |    1 |
|          3 | Lust   | Pierce |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 1: [Heads Hit] Inflict 1 [Bleed]  
Moneta 2: [Heads Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* If target has 6+ [Bleed], Clash Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 4:* If target has 6+ [Bleed], Clash Power +1  
If target has 10+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

#### Umiejętność 2 (×2): Sanguine Painting

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Wrath  | Pierce |          4 |         +4 |      2 |           +0 |    1 |
|          3 | Wrath  | Pierce |          5 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* Moneta 2: [On Hit] 20% chance to Reuse Coin once. +20% more chance to Reuse Coin for every type of negative effect on target  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count

*Od ulepszenia 2:* If target has 6+ [Bleed], Clash Power +1  
Moneta 2: [On Hit] 20% chance to Reuse Coin once. +20% more chance to Reuse Coin for every type of negative effect on target  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
When Reusing Coin with this unit's Coin effects, inflict +1 more [Bleed] Count

*Od ulepszenia 4:* If target has 6+ [Bleed], Clash Power +2  
Moneta 2: [On Hit] 40% chance to Reuse Coin. +20% more chance to Reuse Coin for every type of negative effect on target (2 times max per Skill)  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
When Reusing Coin with this unit's Coin effects, inflict +1 more [Bleed] Count

#### Umiejętność 3 (×1): Artwork Inspection

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Glut.  | Pierce |          4 |         +6 |      2 |           +2 |    1 |

*Od ulepszenia 3:* Deal +10% damage for every type of negative effect on target (max 30%)  
[On Use] Apply 1 [Haste] next turn to 2 allies adjacent to this unit on the Dashboard  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict 3 Potency for 1 of the following effects: [Burn], [Bleed], [Tremor], [Rupture], or [Sinking]. Effect selected at random.  
Moneta 2: [Attack End] If target is Staggered or defeated, apply 1 [Pierce DMG Up] next turn to 1 other ally with the highest SP

*Od ulepszenia 4:* If target has 6+ [Bleed], Coin Power +1  
Deal +12.5% damage for every type of negative effect on target (max 50%)  
[On Use] Apply 1 [Haste] next turn to 2 allies adjacent to this unit on the Dashboard  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict 3 Potency for 1 of the following effects: [Burn], [Bleed], [Tremor], [Rupture], or [Sinking]. Effect selected at random.  
Moneta 2: [Attack End] If target is Staggered or defeated, apply 1 [Pierce DMG Up] next turn to 1 other ally with the highest SP. If the affected ally is a member of the Ring, apply 1 [Pierce Power Up] as well

#### Obrona: Guard

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |
|          4 | Lust    | obrona: blok |          7 |         +6 |      1 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] If target has 10+ [Bleed], Coin Power +3

*Od ulepszenia 4:* [On Use] If target has 10+ [Bleed], Coin Power +7

#### Pasywka bojowa: Sanguine Pointillist

*od ulepszenia 1*

This Identity only counts as an "Identity that inflicts [Bleed]". This Identity's Skills that randomly inflict [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] do not count as Skills that inflict each respective Keyword

#### Pasywka bojowa: Sanguine Pointillist

*od ulepszenia 2*

This Identity only counts as an "Identity that inflicts [Bleed]". This Identity's Skills that randomly inflict [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] do not count as Skills that inflict each respective Keyword

#### Pasywka bojowa: Multitude of Dots

*od ulepszenia 2; posiadane 4× Lust*

Combat Start: Inflict 2 Potency for 1 of the following effects on 1 enemy that has the least types of negative effects: [Burn], [Bleed], [Tremor], [Rupture], or [Sinking]. Effect selected at random.  
(In Focused Encounters, a Part)

#### Pasywka bojowa: Sanguine Pointillist

*od ulepszenia 4*

This Identity only counts as an "Identity that inflicts [Bleed]". This Identity's Skills that randomly inflict [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] do not count as Skills that inflict each respective Keyword

#### Pasywka bojowa: Multitude of Dots

*od ulepszenia 4; posiadane 4× Lust*

Combat Start: Inflict 2 Potency for 1 of the following effects on 2 enemies that have the least types of negative effects: [Burn], [Bleed], [Tremor], [Rupture], or [Sinking]. Effect selected at random.  
(In Focused Encounters, Parts)

#### Pasywka wsparcia: Rough Sketch

*od ulepszenia 3; posiadane 4× Lust*

1 ally that has the least SP heals 4 SP when defeating an enemy that has [Bleed].  
Heal 1 additional SP for every type of negative effect on the target. (max 4. Once per turn)

#### Pasywka wsparcia: Rough Sketch

*od ulepszenia 4; posiadane 4× Lust*

1 ally that has the least SP heals 4 SP when defeating an enemy that has [Bleed].  
Heal 1 additional SP for every type of negative effect on the target. (max 4. 3 times per turn)

#### Kwestie

- **Identity Acquisition:** You're getting an 'F', end of story. No, I don't accept appeals.
- **Morning Greeting:** It's only morning. Keep it down.
- **Afternoon Greeting:** This won't do. This won't do at all. Haah... Why don't we go out for some air? I just seem to lose all momentum at this time of day.
- **Evening Greeting:** None of us are going to sleep until we deal with this task, understood? I don't care if we have to work through the night—just get it done.
- **Chatter #1:** Now, brief me on your capabilities. 'Command' and 'consultations'...? I... okay. I see. Still, contribute as much as you are able to the production of this work. We're doing a group project—I won't accept any freeloaders.
- **Chatter #2:** We wear white not because we're stupid and don't know that it stains easily. We wear white because clothes stained with all kinds of color at the end of the grueling artistic process is, in of itself, a piece of art that deserves appreciation.
- **Chatter #3:** As a rule, one out of five participants in most group projects are unsalvageable scum who have nothing to contribute to the team effort. Going by that rule, I bet this group has at least two or three such members.
- **Post-Uptie Chat 1:** There are more 'dots' to this world than the ones drawn with a brush. A hole. A wound. A gaze. Barbed wires. The possibilities are endless.
- **Post-Uptie Chat 2:** You there, wait. Stand still. Hm... would you allow me to puncture three little holes in your heart? I must say, it should make for a rather fascinating— ... Why are they running? Team! Get over here and seize them, stat!
- **Idle:** Are your eyes glazing over? Focus.
- **Uptying:** Do you understand the allure of contours of light and shadow? The beauty born from countless collections of dots? No? Then allow me to enlighten you.
- **Deployment:** If you wish to have me on your team, then the rest of the group better be up to my standards.
- **Stage Entry:** Gather around, everyone. It's time to discuss our project.
- **Viewed in Battle:** I'm still in the conceptualization phase. Be quick about it.
- **Commencing Attack:** A sound opinion. Let's go with that.
- **Enemy Stagger:** The rough sketch is complete. Now be quick and paint over it.
- **Staggered:** Agh...
- **Enemy Killed:** This artwork is complete. Let us critique it once we return.
- **Death:** I should've gotten... better teammates...
- **Check Passed:** I expect that our group project will receive a commendable review. And it's all thanks to me.
- **Check Failed:** ... Such tribulations are but an expected part of pursuing the path of art.
- **Victory Cry:** I'll give this performance a 'B'. Not bad, not great.
- **Extra Conditions Fulfilled:** A+. What an artful battle that was.
- **Defeat Wail:** If you consider this mess you call 'command' an art... then I have to flunk you.

### 000 W Corp. L3 Cleanup Captain — Outis
Standard

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Standard                                                  |
| HP                        | 70 (+2,32 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–6 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×2 (Fatal), Blunt ×1 (Normal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | W Corp.                                                   |
| Słowa kluczowe            | Charge, Rupture                                           |
| Data aktualizacji         | 20240725                                                  |

#### Umiejętność 1 (×3): Ripple

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          3 |         +3 |      2 |           +0 |    1 |
|          3 | Pride  | Blunt |          3 |         +4 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] At 4+ [Charge] Count, Clash Power +1  
[On Use] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Gain +1 [Charge] Count

*Od ulepszenia 2:* [On Use] At 4+ [Charge] Count, Base Power +1  
[On Use] At 6+ [Charge] Count, Clash Power +1  
[On Use] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Gain +1 [Charge] Count

*Od ulepszenia 4:* [On Use] At 4+ [Charge] Count, Base Power +1  
[On Use] Clash Power +1 for every 5 [Charge] Count on self (max 2)  
[On Use] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Gain +2 [Charge] Count

#### Umiejętność 2 (×2): Charged Leap

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          4 |         +5 |      2 |           +0 |    1 |
|          3 | Envy   | Blunt |          5 |         +5 |      2 |           +0 |    1 |
|          4 | Envy   | Blunt |          5 |         +6 |      2 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] Consume 6 [Charge] Count on self to gain Base Power +1  
[On Use] Gain +2 [Charge] Count  
Moneta 1: [On Hit] Gain +1 [Charge] Count  
Moneta 2: [On Hit] Gain +1 [Charge] Count  
Moneta 2: [On Hit] Inflict 1 [Bind] next turn

*Od ulepszenia 2:* [On Use] Consume 6 [Charge] Count on self to gain Base Power +1  
- If this unit consumed [Charge] Count, apply ([Charge] + 1) [Charge Barrier] to self and 2 other allies that have the least [Charge] Count. (Max 7 [Charge Barrier] per ally. Activates once per turn max)  
[On Use] Gain +2 [Charge] Count  
Moneta 1: [On Hit] Gain +1 [Charge] Count  
Moneta 2: [On Hit] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Inflict 1 [Bind] next turn  
Moneta 2: [Heads Hit] If this Skill consumed [Charge] Count on use, inflict 2 [Bind] next turn

*Od ulepszenia 4:* [On Use] Consume 6 [Charge] Count on self to gain Coin Power +1  
- If this unit consumed [Charge] Count, apply ([Charge] + 2) [Charge Barrier] to self and 2 other allies that have the least [Charge] Count. (Max 8 [Charge Barrier] per ally. Activates 2 times per turn max)  
[On Use] Gain +2 [Charge] Count  
Moneta 1: [On Hit] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Gain +2 [Charge] Count  
Moneta 2: [On Hit] Inflict 1 [Bind] next turn  
Moneta 2: [On Hit] If this Skill consumed [Charge] Count on use, inflict 2 [Bind] next turn

#### Umiejętność 3 (×1): Rip Dimension

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Slash |          4 |         +3 |      4 |           +0 |    1 |

*Od ulepszenia 3:* [Combat Start] To self and (highest Reson.) allies that have [Charge]: apply [Load] equal to [Charge] on self  
(Max 5 other allies)  
[On Use] At 2+ [Charge] and 7~14 [Charge] Count, consume all [Charge] Count on self to gain Coin Power +1  
[On Use] Consume 15 [Charge] Count to gain Coin Power +1  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 4: [On Hit] If this Skill consumed 15 [Charge] Count on use, inflict 2 [Rupture]  
Moneta 4: [On Hit] Gain (5 - [Charge]) [Charge] Count (Min 0)

*Od ulepszenia 4:* [Combat Start] To self and (highest Reson.) allies that have [Charge]: apply [Load] equal to [Charge] on self  
(Max 5 other allies)  
[On Use] At 2+ [Charge] and 7~14 [Charge] Count, consume all [Charge] Count on self to gain Coin Power +2  
[On Use] Consume 15 [Charge] Count to gain Coin Power +2  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 4: [On Hit] If this Skill consumed 15 [Charge] Count on use, inflict 3 [Rupture]  
Moneta 4: [On Hit] Gain (5 - [Charge]) [Charge] Count (Min 0)

#### Obrona: Deploy Plasma

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         10 |         +4 |      1 |           +0 |    1 |
|          4 | Pride   | obrona: blok |         10 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] Base Power +1 for every 2 [Charge] Count on self (max 5)  
[On Use] Gain +2 [Charge] Count (2 times per turn)

*Od ulepszenia 4:* [On Use] Base Power +1 for every [Charge] Count on self (max 10)  
[On Use] Gain +2 [Charge] Count (3 times per turn)

#### Pasywka bojowa: Overcharge / Cleanup Order

*od ulepszenia 2; posiadane 3× Envy*

Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter  
Turn End: Apply 1 [Clash Power Up] next turn to ([Charge]) W Corp. employees, including this unit, in reverse Deployment order (max: 5 allies)

#### Pasywka wsparcia: Refraction

*od ulepszenia 3; rezonans 4× Envy*

1 ally who has the most [Charge] Count at Turn Start: deal +10% damage with Skills that consumed 7+ [Charge] Count (once per turn)

#### Kwestie

- **Identity Acquisition:** Commencing train cleanup mission. Let's bring those passengers back to their seats.
- **Morning Greeting:** I prefer to keep an empty stomach in the morning. I can get used to the sight of our passengers, but the smell... The smell is quite difficult to acclimate to.
- **Afternoon Greeting:** For lunch, I usually eat the premium boxed lunch sold at each WARP train station platform. From what I hear, the boxed lunch sold at the station located in the headquarters is the best of them all. I suggest that you seek it out if you ever have the chance.
- **Evening Greeting:** Don't mind me, Executive Manager. You may return to your quarters. Once again, my shift extends to the last train of the day... I mean, the first train of tomorrow. I'll be here for a while...
- **Chatter #1:** I suppose the ticket price cuts and economy car ticket expansion caused by certain... unfortunate events are to blame for multiplying our workload by several magnitudes.
- **Chatter #2:** Now observe. If the passengers have barricaded themselves inside the car, then... rip the space to tear open the door before entering. A word of warning, however: do that only after the train has come to a complete stop.
- **Chatter #3:** Our mission is to properly recognize and match the correct genomes, put the parts back together, and bring the passengers back to their seats. Passenger neutralization is not our primary objective; it's just a part of the process.
- **Post-Uptie Chat 1:** Some Cleanup Agents believe that they are unfit for this line of work, but... a leader should know how to make use of unmotivated subordinates as well. There may come a moment in which they show their usefulness, as they usually don't hold certain unnecessary ideations.
- **Post-Uptie Chat 2:** Please, don't let the sights of the train disturb you. I am quite certain that this is business as usual for most Wings. If you find it difficult to stomach the sight, then I suggest coming back later. Because you'll be seeing these chunks of meat throughout the entire cleanup process.
- **Idle:** ... I can't seem to return. No matter how many trains I board day after day.
- **Uptying:** The homeward journey is...! Agh... it's still tumultuous.
- **Deployment:** All Cleanup personnel to positions. Your shift's about to begin.
- **Stage Entry:** Dimensional Ripple Gauntlets charged and at the ready.
- **Viewed in Battle:** Please wait until this train is cleaned up. Then I'll answer your questions.
- **Commencing Attack:** Testing gear charges. Let's clean them up in one fell swoop.
- **Enemy Stagger:** Passenger neutralization confirmed.
- **Staggered:** Hup...
- **Enemy Killed:** Neutralization complete. Passenger reconstruction procedure, ready to commence.
- **Death:** So this is how I... in this wandering path with no end in sight...
- **Check Passed:** I made sure that everyone on the team read the manual to the letter. This is but an expected result.
- **Check Failed:** ... The manual needs an update.
- **Victory Cry:** Cleanup complete. Now, since we're with the passengers, pretend what you saw didn't happen. Not a word of anything you saw or heard.
- **Extra Conditions Fulfilled:** We wrapped that up much earlier than expected. Rest up while we wait for the next train. I'll deal with the report in the meantime.
- **Defeat Wail:** ... Cleanup failed. Gear charge at... zero. I can't... go back...

### 000 The Barber of La Manchaland — Outis
Season 5: Oblivion

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 5: Oblivion                                        |
| HP                        | 73 (+2,23 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 3–7 / 3–7                                     |
| Poziom obrony             | poziom +0                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 65% / 35% / 15%                                           |
| Grzech wyróżniony         | Glut.                                                     |
| Tagi                      | Bloodfiend, Third Kindred, La Manchaland                  |
| Słowa kluczowe            | Bleed                                                     |
| Data aktualizacji         | 20241017                                                  |

#### Umiejętność 1 (×3): Sewing

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Slash |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Glut.  | Slash |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* On Hit with this Skill: heal 10% of the HP damage dealt (max 10)  
[On Use] Consume up to 40 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 8 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain +2 [Bleed] Count  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* On Hit with this Skill: heal 10% of the HP damage dealt (max 10)  
[On Use] Consume up to 40 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 8 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain +2 [Bleed] Count  
[On Use] If target has 6+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] If target has [Sewing Target], inflict +1 [Bleed] Count  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If target has [Sewing Target], inflict +1 [Bleed] Count

*Od ulepszenia 4:* On Hit with this Skill: heal 10% of the HP damage dealt (max 10)  
[On Use] Consume up to 40 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 8 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain +2 [Bleed] Count  
[On Use] Coin Power +1 for every 6 [Bleed] on target (max 2)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] If target has [Sewing Target], inflict +1 [Bleed] Count  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If target has [Sewing Target], inflict +1 [Bleed] Count

#### Umiejętność 2 (×2): Scission

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Slash |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Lust   | Slash |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* On Hit with this Skill: heal 10% of the HP damage dealt (max 20)  
[On Use] Consume up to 60 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 6 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain 5 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 3: [On Hit] At 10+ [Blood-tinged Scissorblades], inflict 1 [Sewing Target] on target next turn

*Od ulepszenia 2:* On Hit with this Skill: heal 20% of the HP damage dealt (max 20)  
[On Use] Consume up to 60 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 6 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain 5 [Bleed]  
[On Use] If target has 6+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 3: [On Hit] At 10+ [Blood-tinged Scissorblades], inflict 1 [Sewing Target] on target next turn

*Od ulepszenia 4:* On Hit with this Skill: heal 20% of the HP damage dealt (max 20)  
[On Use] Consume up to 60 [Bloodfeast] and gain 1 [Blood-tinged Scissorblades] for every 6 [Bloodfeast] this unit consumed  
- If this unit failed to consume [Bloodfeast], gain 5 [Bleed]  
[On Use] If target has 6+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If target has [Sewing Target], inflict 2 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Sewing Target] on target next turn

#### Umiejętność 3 (×1): I'll Make You a New Dress!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Wrath  | Slash |          3 |         +3 |      4 |           +5 |    1 |

*Od ulepszenia 3:* On Hit with this Skill: heal 30% of the HP damage dealt (max 20)  
[Before Attack] At 10+ [Blood-tinged Scissorblades], Atk Weight +1  
[On Use] If target has 5+ [Bleed], Coin Power +1  
[On Use] Clash Power +1 for every 6 [Bleed] on target (max 2)  
[Attack End] Consume 15 [Blood-tinged Scissorblades] for every Atk Weight gained  
[Attack End] If target is killed, increase [Bloodfeast] by 10. Regain half of [Blood-tinged Scissorblades] consumed by this Skill (once per turn)  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 4: [On Hit] At 10+ [Blood-tinged Scissorblades], deal +([Blood-tinged Scissorblades] x 2)% damage (max 38%)  
- At 20+ [Blood-tinged Scissorblades], deal +([Blood-tinged Scissorblades] x 3)% damage instead (max 90%)

*Od ulepszenia 4:* On Hit with this Skill: heal 30% of the HP damage dealt (max 20)  
[Before Attack] At 10+ [Blood-tinged Scissorblades], Atk Weight +1  
- At 20+ [Blood-tinged Scissorblades], replace the above effect with Atk Weight +2 instead  
[On Use] If target has 5+ [Bleed], Coin Power +1  
[On Use] Clash Power +1 for every 6 [Bleed] on target (max 2)  
[Attack End] Consume 10 [Blood-tinged Scissorblades] for every Atk Weight gained  
[Attack End] If target is killed, increase [Bloodfeast] by 20. Regain half of [Blood-tinged Scissorblades] consumed by this Skill (once per turn)  
- If target is [Sewing Target], additionally increase [Bloodfeast] by 20 more, and gain 5 [Blood-tinged Scissorblades] (once per turn)  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [On Hit] At 10+ [Blood-tinged Scissorblades], deal +([Blood-tinged Scissorblades] x 3)% damage (max 57%)  
- At 20+ [Blood-tinged Scissorblades], deal +([Blood-tinged Scissorblades] x 4)% damage instead (max 120%)

#### Obrona: Quite Discourteous!

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: kontra |          5 |         +6 |      1 |           +0 |    1 |
|          4 | Glut.  | obrona: kontra |          7 |         +6 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [On Use] At 10+ [Blood-tinged Scissorblades], Base Power +1  
[On Use] At 5+ [Bleed], Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Bleed] Count

*Od ulepszenia 4:* [On Use] At 10+ [Blood-tinged Scissorblades], Base Power +1  
- At 20+ [Blood-tinged Scissorblades], gain Base Power +2 instead  
[On Use] Coin Power +1 for every 5 [Bleed] on self (max 3)  
Moneta 1: [On Hit] Inflict +1 [Bleed] Count

#### Pasywka bojowa: Bloodfeast

*od ulepszenia 1*

If this unit is on field, or is one of the units that can appear on this Stage, increase [Bloodfeast] value by the amount of [Bleed] damage collectively received by every unit.   
When this unit enters the field, the sleeping blood drenching the battlefield will rise above the surface.

#### Pasywka bojowa: Bloodfeast

*od ulepszenia 2*

If this unit is on field, or is one of the units that can appear on this Stage, increase [Bloodfeast] value by the amount of [Bleed] damage collectively received by every unit.   
When this unit enters the field, the sleeping blood drenching the battlefield will rise above the surface.

#### Pasywka bojowa: WRONG COSTUME!!!

*od ulepszenia 2; rezonans 3× Lust*

On Hit, deal +1% damage for every 10 [Bloodfeast Consumed] by self (max 20%)

#### Pasywka bojowa: Bloodfeast

*od ulepszenia 4*

If this unit is on field, or is one of the units that can appear on this Stage, increase [Bloodfeast] value by the amount of [Bleed] damage collectively received by every unit.   
When this unit enters the field, the sleeping blood drenching the battlefield will rise above the surface.

#### Pasywka bojowa: WRONG COSTUME!!!

*od ulepszenia 4; rezonans 3× Lust*

In a Clash against [Sewing Target], Clash Power +1.  
On Hit, deal +1.5% damage for every 10 [Bloodfeast Consumed] by self (max 30%)  
On Hit, deal +0.5% damage for every [Bleed] on the target (max 10%)

#### Pasywka wsparcia: Don Quixote Hardblood Arts 8: Scissors

*od ulepszenia 3; posiadane 5× Lust*

1 ally with the fastest Speed: If the enemy is killed at Attack End, heal 10 HP (2 times per turn)  
1 ally with the fastest Speed: If the enemy is killed at Attack End, inflict +1 [Bleed] Count when inflicting [Bleed] Potency with Skill or Coin effects for the next turn (3 times per turn)

#### Kwestie

- **Identity Acquisition:** Welcome. I'll show you what it means to really 'dress up'... You may look forward to it.
- **Morning Greeting:** Don't laze around just because the Parade doesn't start until nightfall. You there, your seams are tearing. Stand still and I'll fix you right up—and you're skipping breakfast today.
- **Afternoon Greeting:** Hemobars... I'd rather starve than chew on that piece of cardboard. Ah! Why don't you help me test the shooting range? No one's managed to best my score just yet.
- **Evening Greeting:** Mm... very well. Positively dashing. Feasting my eyes on the costumes and the masks of my creation walking the night streets does wonders for alleviating my fatigue. ... Hold on, that fool's worn his outfit inside-out again...
- **Chatter #1:** I'm not THE Barber for nothing. Though I am but a Third Kindred, my skill with the art of cutting is second to none in our Familia... ... This is not a challenge against the Father, so I would prefer if you didn't misconstrue my claims.
- **Chatter #2:** I need sturdy, durable string to sew these onto the skin... hm, no. I suppose leather straps would work better for that purpose. Haah... I suppose I can't use just any leather. I'll go find it myself.
- **Chatter #3:** Wait... which one of you was responsible for the attraction maintenance yesterday?! You saw me hit the target, yes? Did you see it go down? No! Don't tell me you're slacking because Father isn't here to watch your every move!
- **Post-Uptie Chat 1:** Snip, snip. Every thread of fabric hanging like hangnails must be snipped off. Same goes for guests who do not mesh so well with the Carnival, those lesser than even my scraps of leftover fabric.
- **Post-Uptie Chat 2:** Ha! Hahahaha! The sheer audacity makes me laugh! How dare you saunter in here with clothes so unbecoming of my attraction?! I'll kill— No. Sit still, and I'll cut you up and teach you what it means to dress for the occasion!
- **Idle:** This is my home. I was on my journey home, when— no. This is where my Family is. This is where my Father and Children are.
- **Uptying:** How are the preparations for the Parade going? Costumes? Stage prop? Haah... you lazy bums. I will take over the final review of the preparations!
- **Deployment:** You called?
- **Stage Entry:** Carnival time.
- **Viewed in Battle:** Hm? Did the strap for your mask fall off?
- **Commencing Attack:** I'll snip off the carbage!
- **Enemy Stagger:** Huh. Did the seams burst?
- **Staggered:** Tsk...
- **Enemy Killed:** Not even worth a patchwork. Fall apart where you stand.
- **Death:** A-at least let me keep the mask on...! ... Then... kill me...
- **Check Passed:** Heh. I knew I'd be coming first.
- **Check Failed:** ... Why won't this ride start?
- **Victory Cry:** The Parade itself went off without a hitch... but I saw some of you wearing outfits not up to my uniform regulations. Haven't I told you that I will not tolerate anyone wearing the clothes of my own making in such slovenly manners?
- **Extra Conditions Fulfilled:** That was a Parade worthy of the Carnival... Heh. The Lady of the Parade wears a particularly dazzling dress... I needn't tell you whose design it is, must I?
- **Defeat Wail:** Are! You! Seeing! This! Mess! I'm almost ashamed to return home in this state... Oh... But... to what home will I return? Is it even there, still?

### 000 Heishou Pack - Mao Branch — Outis
Season 5: Oblivion [Nocturnal Sweeping]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 5: Oblivion [Nocturnal Sweeping]                   |
| HP                        | 69 (+2,34 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom −3                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Sloth                                                     |
| Tagi                      | Heishou Pack, Heishou Pack - Mao Branch, H Corp.          |
| Słowa kluczowe            | Rupture                                                   |
| Data aktualizacji         | 20250320                                                  |

#### Umiejętność 1 (×3): Blinkstep [瞬步]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Slash |          3 |         +3 |      2 |           +2 |    1 |
|          3 | Sloth  | Slash |          4 |         +3 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] If target has 6+ [Rupture], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Rupture]

*Od ulepszenia 2:* [On Use] If target has 4+ [Rupture], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] At 12+ Speed, Reuse Coin once (once per Skill)

*Od ulepszenia 4:* If this unit's Speed is faster than the target's by 3 or more, Coin Power +1  
[On Use] If target has 4+ [Rupture], Coin Power +1  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 2: [On Hit] At 10+ Speed, Reuse Coin once (once per Skill)

#### Umiejętność 2 (×2): Perforating Kill [刺殺]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | Slash |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Glut.  | Slash |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] If target has 6+ [Rupture], Coin Power +1  
Moneta 2: At 10+ Speed, deal +10% damage  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count

*Od ulepszenia 2:* [On Use] If target has 4+ [Rupture], Coin Power +1  
[On Unopposed Attack] Inflict +1 [Rupture] Count  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 2: At 10+ Speed, deal +20% damage  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count

*Od ulepszenia 4:* If this unit's Speed is faster than the target's by 3 or more, Coin Power +1  
[On Use] If target has 4+ [Rupture], Coin Power +1  
[On Unopposed Attack] Inflict +1 [Rupture] Count  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count  
Moneta 1: [On Hit] Gain 1 [Haste] next turn (2 times per turn)  
Moneta 2: At 10+ Speed, deal +30% damage  
Moneta 2: [On Hit] Inflict +1 [Rupture] Count

#### Umiejętność 3 (×1): Cursewrit Butcherblade [刻呪殺劍]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Slash |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* If this unit's Speed is faster than the target's, deal +(Speed difference x [Rupture] Potency on target)% damage (max 50%)  
If this unit's Speed is faster than the target's by 2 or more, Coin Power +1  
[On Use] Gain 3 [Strider【Mao】]  
[On Unopposed Attack] Inflict +2 [Rupture] Count  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 1: [On Hit] Inflict [Deathrite【Haste】]  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] At 10+ Speed, Reuse Coin once (once per Skill)

*Od ulepszenia 4:* If this unit's Speed is faster than the target's, deal +(Speed difference x [Rupture] Potency on target)% damage (max 50%)  
If this unit's Speed is faster than the target's, gain Coin Power based on Speed difference (Coin Power +1 for every 2 Speed difference; max 2)  
[On Use] If target has 15+ [Rupture], Coin Power +1  
[On Use] Gain 3 [Strider【Mao】]  
[On Unopposed Attack] Inflict +2 [Rupture] Count  
Moneta 1: [On Hit] Inflict 1 [Rupture]  
Moneta 1: [On Hit] Inflict [Deathrite【Haste】]  
Moneta 2: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] Inflict 1 [Rupture]  
Moneta 3: [On Hit] At 10+ Speed, Reuse Coin once (once per Skill)  
Moneta 3: [Reuse - On Hit] Inflict [Deathrite【Haste】]

#### Obrona: Partial Heishou Mutation

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Glut.  | obrona: kontra |          5 |         +7 |      1 |           +0 |    1 |

*Od ulepszenia 1:* [Clashable Counter]  
[On Use] Gain 3 [Strider【Mao】]  
[On Use] If this unit's Speed is faster than the target's by 2 or more, Base Power +1  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count

*Od ulepszenia 4:* [Clashable Counter]  
[On Use] Gain 3 [Strider【Mao】]  
[On Use] If this unit's Speed is faster than the target's, gain Base Power based on Speed difference (Base Power +1 for every 2 Speed difference; max 2)  
Moneta 1: [On Hit] Inflict +1 [Rupture] Count

#### Pasywka bojowa: Heishou Mutation [Mao]

*od ulepszenia 2; posiadane 3× Glut.*

If this unit has [Strider【Mao】] and the target has [Deathrite【Haste】], deal +5% damage for every [Strider【Mao】] (max 15%)

#### Pasywka wsparcia: A Husk of Hares

*od ulepszenia 3; rezonans 3× Glut.*

1 ally with the fastest Speed: when attacking targets with [Rupture], deal +10% damage  
Gain 1 [Haste] next turn (once per turn)

#### Kwestie

- **Identity Acquisition:** The hare has no name. I am nothing but an animal lurking in the shadows.
- **Morning Greeting:** Without your calling, the shadow dissipates under the sun. You may focus on your business of the day, my lord.
- **Afternoon Greeting:** Your luncheon is prepared. Now, I retreat into the shadows to ready myself for the assault you foresaw would unfold over this meal.
- **Evening Greeting:** All in position. Give us but the smallest signal, and this husk of hares shall descend and blot out the very moon—the very last light your foes shall ever see.
- **Chatter #1:** Impertinent as it may be, I must impart to you a word of advice. Hold us close as tools in your hands, my lord, but never close to your heart. The loyalty of beasts lurking in the umbra lies with the title, not the one who wears it.
- **Chatter #2:** Where a shadow falls, two shall spring from whence it fell. Were we to be captured, we will dissipate like the traceless dust; we will have never heard nor seen of you, my lord.
- **Chatter #3:** I have no interest in the other Heishou, for I already know all that I must know about them. You needn't inform me of which Pack you wield, or the individualities of whom you wield. Were you to regale me of them nonetheless, it shall be but the ephemeral play of shadows, to be forgotten soon since.
- **Post-Uptie Chat 1:** There is no more to be done here, my lord. The other hares are scouring the building in search of more to graze on. If you have no remaining commands, I will excuse myself... but I will remain vigilant of other lurking beasts.
- **Post-Uptie Chat 2:** The cover of darkness provides a great advantage to the beasts... Do you understand? Your life was forfeit the moment this hare locked its eyes upon you.
- **Idle:** …….
- **Uptying:** Your foe has been eliminated. To where must I hop next?
- **Deployment:** I accept your command.
- **Stage Entry:** Through the dead of night.
- **Viewed in Battle:** My lord, to be present here in your person is— No, my lord. Please, do speak your will.
- **Commencing Attack:** I will cut them down.
- **Enemy Stagger:** What a pathetic cry.
- **Staggered:** ... Kah.
- **Enemy Killed:** You're finished.
- **Death:** I may die here... but... the Mao branch shall...
- **Check Passed:** Effortlessly handled.
- **Check Failed:** ... Let us find a hare better suited to handle this.
- **Victory Cry:** I have carried out your command. The Mao branch has suffered significant losses, yet it is not for you to worry. More of us shall appear to fill the void.
- **Extra Conditions Fulfilled:** They are now in the shadows. Once the Sweepers finish their night's labor, once the day breaks anew, those seeking traces of the departed shall leave empty-handed. The umbra dissipates in the sun's light.
- **Defeat Wail:** My failure is not the failure of our Heishou Pack. I am but one of many beasts... for I am nobody, nothing at all. More will arrive in droves to erase this failure.

### 000 T Corp. Class 3 VDCU Staff — Outis
Season 6: Zàng Huā Yín [Timekilling Time BokGak]

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 6: Zàng Huā Yín [Timekilling Time BokGak]          |
| HP                        | 73 (+2,39 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom +2                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure) |
| Progi Przełamania (HP)    | 70% / 40% / 20%                                           |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | T Corp.                                                   |
| Słowa kluczowe            | Tremor                                                    |
| Data aktualizacji         | 20250731                                                  |

#### Umiejętność 1 (×3): Prepare To Collect

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Blunt |          2 |         +3 |      2 |           +1 |    1 |
|          3 | Pride  | Blunt |          3 |         +3 |      2 |           +1 |    1 |
|          4 | Pride  | Blunt |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +1 [Tremor] Count  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* [On Use] Gain +2 [Tremor] Count  
[On Use] If target has 6+ [Tremor], Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 4:* [On Use] Gain +3 [Tremor] Count  
[On Use] If target has 6+ [Tremor], Coin Power +1  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count

#### Umiejętność 2 (×2): T Corp. Microcavity Module

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Blunt |          3 |         +4 |      3 |           +3 |    1 |
|          3 | Sloth  | Blunt |          3 |         +5 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Tremor] Count  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] If target has 3+ [Tremor] Count, trigger [Tremor Burst] once; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 2:* [On Use] Gain +3 [Tremor] Count  
[On Use] If target has 6+ [Tremor], Coin Power +1  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] If target has 10+ [Tremor], consume 4 [Tremor] on target to apply +2 [Tremor] Count to both the target and self  
Moneta 3: [On Hit] If the target isn't in [Amplitude Conversion] or [Amplitude Entanglement] states, consume 3 [Tremor] Count on self to trigger [Amplitude Conversion] into [Tremor - Chain]  
Moneta 3: [On Hit] If target has 3+ [Tremor] Count, trigger [Tremor Burst] once; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* [On Use] Gain +4 [Tremor] Count  
[On Use] If target has 6+ [Tremor], Coin Power +1  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [On Hit] If target has 10+ [Tremor], consume 4 [Tremor] on target to apply +2 [Tremor] Count to both the target and self  
Moneta 3: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, this Coin deals +60% damage  
Moneta 3: [On Hit] If the target isn't in [Amplitude Conversion] or [Amplitude Entanglement] states, consume 3 [Tremor] Count on self to trigger [Amplitude Conversion] into [Tremor - Chain]  
Moneta 3: [On Hit] If target has 3+ [Tremor] Count, trigger [Tremor Burst] once; then, reduce target's [Tremor] Count by 1

#### Umiejętność 3 (×1): T-3 Collector Mace Max Activation

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Lust   | Blunt |          5 |         +4 |      3 |           +5 |    1 |

*Od ulepszenia 3:* If target has [Time Moratorium], deal +30% damage  
[On Use] If target has 6+ [Tremor], Coin Power +1  
[Attack End] Lose [Borrowed Time] on self  
[Attack End] Gain [Violent Collections] (once per Encounter)  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Consume up to 3 [Tremor] on target  
- Gain +([Tremor] consumed x 2) [Tremor] Count  
- Inflict ([Tremor] consumed - 1) [Bind] next turn  
Moneta 2: [On Hit] If target has 3+ [Tremor] Count, trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [Coin Start] Consume all [Tremor] Count on self  
- Coin Power +1 for every 5 [Tremor] Count consumed (max 5)  
- Deal +1% damage for every 1 [Tremor] Count consumed (max 50%)  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit has [Borrowed Time], trigger [Tremor Burst]  
Moneta 3: [On Hit] If this unit has [Borrowed Time], inflict 2 [Time Moratorium]

*Od ulepszenia 4:* If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, deal +30% damage  
If target has [Time Moratorium], deal +30% damage  
[On Use] Coin Power +1 for every 6 [Tremor] on target (max 2)  
[On Use] If target has [Bind] Clash Power +1  
[Attack End] Lose [Borrowed Time] on self  
[Attack End] Gain [Violent Collections] (once per Encounter)  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Consume up to 3 [Tremor] on target  
- Gain +([Tremor] consumed x 2) [Tremor] Count  
- Inflict ([Tremor] consumed - 1) [Bind] next turn  
Moneta 2: [On Hit] If target has 3+ [Tremor] Count, trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [Coin Start] Consume all [Tremor] Count on self  
- Coin Power +1 for every 4 [Tremor] Count consumed (max 5)  
- Deal +2% damage for every 1 [Tremor] Count consumed (max 100%)  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If this unit has [Borrowed Time], trigger [Tremor Burst]  
Moneta 3: [On Hit] If this unit has [Borrowed Time], inflict 2 [Time Moratorium]

#### Obrona: Borrowed Time - Microcavity

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |          2 |         +8 |      1 |           +3 |    1 |
|          4 | Sloth   | obrona: blok |          3 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Clashable Guard]  
[Combat Start] If this unit is not in a [Borrowed Time] state, gain 4 [Borrowed Time] at Turn End (once per turn)  
[Clash Win] Apply +2 [Tremor] Count to both the target and self  
[Clash Lose] Gain +4 [Tremor] Count  
Moneta 1: [Unbreakable Coin]

*Od ulepszenia 4:* [Clashable Guard]  
[Combat Start] If this unit is not in a [Borrowed Time] state, gain 4 [Borrowed Time] at Turn End (once per turn)  
[Clash Win] Apply +2 [Tremor] Count to both the target and self  
[Clash Lose] Gain +4 [Tremor] Count  
Moneta 1: [Unbreakable Coin]

#### Pasywka bojowa: Golden Time - Microcavity

*od ulepszenia 2; posiadane 5× Sloth*

Turn End: If this unit's HP is between 10% ~ 20%, instantly heal 80% of this unit's max HP, and recover from Stagger. (once per Encounter)  
  
If this unit has [Borrowed Time], its Skills gain Final Power +1

#### Pasywka wsparcia: Expeditious Execution of Official Duties

*od ulepszenia 3; posiadane 5× Sloth*

1 ally with the fastest Speed deals +10% damage when attacking a Staggered target.

#### Kwestie

- **Identity Acquisition:** You have thirty-one T Corp. central clock tower seconds to present your defense. No additional time will be allocated.
- **Morning Greeting:** It's pointless to divide your days into mornings, days, and afternoons. My morning has to be longer than the sum of all of you significant defaulters' days anyway.
- **Afternoon Greeting:** Part of the reason I enjoy a three-hour-and-twenty-minute lunch is to give myself a minimum allotted socializing time in midst of this busy hustle of a life. Though, for some, it could be breakfast while it may be dinnertime for others.
- **Evening Greeting:** Don't worry. I have long nights. Coming out on the wrong side of the nighttime wealth disparity in a meritocracy is a personal failure. Learn to be frugal.
- **Chatter #1:** Hey. Have you been keeping up with deposits into an installment savings account like I told you to? Don't waste your time on insignificant fancies like sleeping in, am I understood? There is never enough time when you need it.
- **Chatter #2:** Organized time trafficking efforts require a more specialized collection methodology. That is why the Violent Defaulter Collections Unit exists. Elite Collection Staff who can handily withstand and wipe the floor with whoever dares to come at us with their ill-gotten time... that's us.
- **Chatter #3:** This hat's a status symbol... the higher we rise in the employee Class hierarchy, the taller the hat gets, just like our statuses. Of course, therein exists a double meaning—that higher-ranking employees with proper class possess the finesse to conduct their collection efforts without losing their hats.
- **Post-Uptie Chat 1:** ... Indeed. This could only mean that I do have some room for improvement. I'm far from struggling, but... to drop my hat? At least this mission'll make it worth my time.
- **Post-Uptie Chat 2:** Hah, time vault? Did you really think that behind a picture frame was an inconspicuous place to hide it? I didn't even need to break out the Time-space Counter. And using such a cheap, shoddy vault for precious time...? I suppose it's that same *extraordinary* intellect that led them to break Taboos.
- **Idle:** Pay no mind. I'm still working on various responsibilities even in lieu of your commentary. Hm. Tally's already at four collections.
- **Uptying:** You made me drop my hat... impressive. T-3 Repossessor Model - Mace, engage max activation.
- **Deployment:** Let's leave right away. We're wasting time milling around.
- **Stage Entry:** Collection time.
- **Viewed in Battle:** *It'sHardToCommunicateWhenI'mInAcceleratedTime.*
- **Commencing Attack:** This is a warranted execution of official duties.
- **Enemy Stagger:** Slowed to a crawl already?
- **Staggered:** Hnngh... The time...
- **Enemy Killed:** Hmmm, came to a full stop, did you? No matter. Your time debt's been collected.
- **Death:** Impossible... But... I saved up so much time... for that day... I never got... to...
- **Check Passed:** You know how to work smart. I saved some time thanks to you.
- **Check Failed:** What a waste of time... If only it could be rewound.
- **Victory Cry:** All necessary time has been collected. Ah, I'm off to my next collection. Oh, forgot to tell you this earlier, but I'll leave the report to you. No, never mind. Here's the report. I thought the time wasted worrying about whether you'd write a good report was better used for writing the report myself.
- **Extra Conditions Fulfilled:** Success is all about time management; winners wisely manage their time, while losers get pushed around by time. Read it in the morning paper I picked up on the way to work. I certainly lived up to it, didn't I?
- **Defeat Wail:** You... don't have a tomorrow... When the Class 4 Future Severance Unit arrives... they'll rip your tomorrows away...!

### 000 LCA Udjat Vanguard Team 3 Leader — Outis
Season 7: Kumo no ito · oti on akA

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Season 7: Kumo no ito · oti on akA                        |
| HP                        | 73 (+2,85 za poziom)                                      |
| Szybkość (ulepszenia 1–4) | 2–5 / 3–6 / 4–7 / 4–7                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×0,5 (Endure), Pierce ×1 (Normal), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 50%                                                       |
| Grzech wyróżniony         | Pride                                                     |
| Tagi                      | Limbus Company, LCA                                       |
| Słowa kluczowe            | Tremor, Sinking                                           |
| Data aktualizacji         | 20251231                                                  |

#### Umiejętność 1 (×3): Khopesh Swordplay

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Pride  | Slash |          3 |         +3 |      2 |           +1 |    1 |
|          3 | Pride  | Slash |          3 |         +4 |      2 |           +1 |    1 |

*Od ulepszenia 1:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Coin Power +1 for every 6 ([Sinking] + [Tremor]) on target (max 2)  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count

*Od ulepszenia 4:* [On Use] Gain +3 [Aggro] to this Skill Slot next turn  
[On Use] Coin Power +1 for every 6 ([Sinking] + [Tremor]) on target (max 2)  
[On Use] If this unit has [The Udjat [Vanguard]], Clash Power +1  
[Clash Win] Inflict 2 [Sheut Fracture]  
Moneta 1: [On Hit] Inflict +1 [Sinking] Count  
Moneta 1: [On Hit] Inflict +1 [Tremor] Count  
Moneta 2: [On Hit] Gain 1 [Protection] next turn (once per turn)

#### Umiejętność 2 (×2): Mirage Incision

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Slash |          4 |         +3 |      3 |           +2 |    1 |
|          3 | Sloth  | Slash |          4 |         +4 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain +5 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 2:* [On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Coin Power +1 for every 6 ([Sinking] + [Tremor]) on target (max 2)  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Tremor]

*Od ulepszenia 4:* [On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[On Use] Coin Power +1 for every 6 ([Sinking] + [Tremor]) on target (max 2)  
[On Use] If this unit has [The Udjat [Vanguard]], Clash Power +2 and deal +30% damage  
[Clash Win] Inflict 2 [Sheut Fracture]  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 2: [On Hit] Inflict +1 [Tremor] Count  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Gain 1 [Protection] next turn (once per turn)

#### Umiejętność 3 (×1): The Vanguard will See it Done

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Gloom  | Pierce |          6 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 3:* [On Use] Gain +8 [Aggro] to this Skill Slot next turn  
[On Use] Base Power +1 for every [LCA Fracture Round] about to be spent by this Skill  
[Attack End] Gain 2 [Protection] next turn (once per turn)  
[Attack End] At 2 or fewer [LCA Fracture Round], [Reload] (5 times per Encounter)  
Moneta 1: Spend 2 [LCA Fracture Round]  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [On Hit] Inflict 3 [Blue Sand] next turn  
Moneta 2: [On Hit] Inflict 1 [Gloom Resist Down] (once per turn)  
Moneta 3: Spend 2 [LCA Fracture Round]  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* If this unit has [The Udjat [Vanguard]], deal +50% damage  
[On Use] Gain +8 [Aggro] to this Skill Slot next turn  
[On Use] At 6+ ([Sinking] + [Tremor]) on target, Coin Power +1  
[On Use] Base Power +1 for every [LCA Fracture Round] about to be spent by this Skill  
[Attack End] Gain 2 [Protection] next turn (once per turn)  
[Attack End] At 2 or fewer [LCA Fracture Round], [Reload] (5 times per Encounter)  
Moneta 1: Spend 2 [LCA Fracture Round]  
Moneta 1: Deal +([LCA Fracture Round] spent x 30)% damage  
Moneta 1: [On Hit] Inflict +2 [Sinking] Count  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 2: [On Hit] Inflict 2 [Sinking]  
Moneta 2: [On Hit] Inflict 3 [Blue Sand] next turn  
Moneta 2: [On Hit] Inflict 1 [Gloom Resist Down] (once per turn)  
Moneta 3: Spend 2 [LCA Fracture Round]  
Moneta 3: Deal +([LCA Fracture Round] spent x 30)% damage  
Moneta 3: [On Hit] Inflict 2 [Sinking]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] If target is a SP Unit, trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
If target has less than 0 SP, inflict 1 [Gloom Fragility] (once per turn)

#### Obrona: Composure

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: blok |         12 |         +5 |      1 |           +5 |    1 |
|          4 | Gloom   | obrona: blok |         15 |         +5 |      1 |           +5 |    1 |

*Od ulepszenia 1:* When hit while this unit has Shield, inflict 3 [Sinking] against the attacker (3 times per turn)  
[On Use] For every [Protection] on self, gain Shield equal to 5% of this unit's max HP (max 15%; once per turn)

*Od ulepszenia 4:* When hit while this unit has Shield, inflict 3 [Sinking] against the attacker (3 times per turn)  
[On Use] If this unit has [The Udjat [Vanguard]], gain 1 [Protection] (once per turn)  
[On Use] For every [Protection] on self, gain Shield equal to 5% of this unit's max HP (max 15%; once per turn)

#### Pasywka bojowa: The Scepter of Horus - Replica

*od ulepszenia 1*

Turn Start: If an enemy has any of the Panic type changing effects, gain 1 [The Udjat [Vanguard]]  
  
If this unit has [The Udjat [Vanguard]], inflict 1 [Sheut Fracture] On Hit with a Base Attack Skill (15 per turn)  
  
[Protection] Stack gained from this unit's Base Skills and [The Udjat [Vanguard]] effect is capped at 5 per turn

#### Pasywka bojowa: The Scepter of Horus - Replica

*od ulepszenia 2*

Turn Start: If an enemy has any of the Panic type changing effects, gain 1 [The Udjat [Vanguard]]  
  
If this unit has [The Udjat [Vanguard]], inflict 1 [Sheut Fracture] On Hit with a Base Attack Skill (15 per turn)  
  
[Protection] Stack gained from this unit's Base Skills and [The Udjat [Vanguard]] effect is capped at 5 per turn

#### Pasywka bojowa: Vanguard Team

*od ulepszenia 2; rezonans 3× Gloom*

Deal +5% damage for every [Protection] on self (max 15%)  
  
Combat Start: gain 2 [The Udjat [Vanguard]]

#### Pasywka bojowa: The Scepter of Horus - Replica

*od ulepszenia 3*

Turn Start: If an enemy has any of the Panic type changing effects, gain 1 [The Udjat [Vanguard]]  
  
If this unit has [The Udjat [Vanguard]], inflict 1 [Sheut Fracture] On Hit with a Base Attack Skill (15 per turn)  
- If [LCA Fracture Round] was spent, inflict additional [Sheut Fracture] per [LCA Fracture Round] spent  
  
[Protection] Stack gained from this unit's Base Skills and [The Udjat [Vanguard]] effect is capped at 5 per turn

#### Pasywka bojowa: Vanguard Team

*od ulepszenia 3; rezonans 3× Gloom*

Deal +5% damage for every [Protection] on self (max 15%)  
  
Combat Start: gain 2 [The Udjat [Vanguard]]

#### Pasywka wsparcia: Eagle Eye

*od ulepszenia 3; rezonans 3× Gloom*

Combat Start: apply 1 [Protection] next turn to 1 ally with the lowest HP percentage

#### Kwestie

- **Identity Acquisition:** EM interceptor... faulty. Emergency shielding alloy... faulty. Rifle pressure regulator... hah. Faulty.
- **Morning Greeting:** I received the report first thing in the morning. The Recon team walked right into the Spiders' web and was subsequently annihilated, I hear. We must begin preparations as soon as possible. Let's think... We need to lure those clever Spiders out of their den somehow.
- **Afternoon Greeting:** Training complete. I've just received a report that the Chief Executive Director has sent us special gourmet meals packaged in a stasis preservation box. Those who insist on dining outside regardless, raise your hands now. ... Very well. I'll report today's tally of meal skippers as 0.
- **Evening Greeting:** Feel free to remove your helmets when on standby at night, but remain fully geared and armed otherwise. You never know what kind of unscrupulous forces might try to destabilize our company during its period of expansion.
- **Chatter #1:** Furusiyya refers to the series of combat training manuals containing various battlefield situations that may be encountered in the City, and the appropriate countermeasures for each of them. Commit every single letter of it to your memory—both muscle and brain—and it will be of great boon to our future operations. I, your team leader, has... heh, wasted no more than 3 days memorizing every piece of information in the entire series.
- **Chatter #2:** I've done more than my share of commanding entire armies and reading the grand currents of war. So... I wished to move on from that. I'm more comfortable leading a small squad like this now, anyway. I won't be entitled to as much compensation, but... it also means that I'll have less to be responsible for.
- **Chatter #3:** Should you have need of something for a mission, don't worry about the costs; simply compile a list of items and report—ahem. No, no need to report them. Just compile a list and leave it in my office. *sigh* I can't seem to shake the lingo from back then.
- **Post-Uptie Chat 1:** When members of Limbus Company encounter a problem that cannot be resolved independently, and if the nature of the "problem" is something that can be resolved through force—whether it be Sweepers, Fingers, or Taboo Hunters of Wings—we are called to *address* the issue.
- **Post-Uptie Chat 2:** Udjat Office approached me with a job during my itinerant years following the Smoke War, when I was unable to find a footing for myself. I had no reason to refuse their offer, especially when it came coupled with a massive salary and... the promise of aid when I eventually embark on my homeward journey.
- **Idle:** ... Looks like we're having an unusually easy day today. Maybe I can— ... Tsk, never should've said anything.
- **Uptying:** Udjat Khamsa, Sitta, maneuver to our left with me. Udjat Talata, Ashara, circumnavigate the building to its back entrance. Remaining units, hold this position. Maintain pressure at will on the target.
- **Deployment:** *static* This is LCA Vanguard Team, Udjat. Radio check, over.
- **Stage Entry:** Ready for assault, over.
- **Viewed in Battle:** No need. I've already spotted a gap. The Eye of Udjat... never misses faults in allied defensive positions.
- **Commencing Attack:** Encircle the target.
- **Enemy Stagger:** As predicted...
- **Staggered:** Dammit, this pattern...
- **Enemy Killed:** Enemy unit neutralized... Kill confirmed.
- **Death:** This is... *sigh* Disregard. All units, continue to... engage...
- **Check Passed:** Position captured. Moving on to the next.
- **Check Failed:** Failed to capture position... But our objective remains the same.
- **Victory Cry:** The recon team suffered some losses... but the plan went off without a hitch. All clear. Commencing extraction. We'll leave the rest to the Clearance Department.
- **Extra Conditions Fulfilled:** Once, a terrifying officer of a Finger and a Star of the City... Now, nothing but an embarrassing has-been. ... This is LCA Vanguard Team, Udjat. Objective completed. Will retrieve the target's remains for handover to the research department.
- **Defeat Wail:** But I checked every piece of equipment for failure... How did these—dammit! We can't handle these targets with faulty equipment! Alerting all Udjat stations! Obstacle insurmountable! Extract, extract now!

### 000 The House of Spiders: The Middle Nursefather — Outis
Season 7: Kumo no ito · oti on akA

| Parametr                  | Wartość bazowa                                              |
| ------------------------- | ----------------------------------------------------------- |
| Rzadkość                  | 000                                                         |
| Sezon                     | Season 7: Kumo no ito · oti on akA                          |
| HP                        | 91 (+3,24 za poziom)                                        |
| Szybkość (ulepszenia 1–4) | 3–5 / 3–6 / 4–7 / 4–7                                       |
| Poziom obrony             | poziom +5                                                   |
| Odporności                | Slash ×1 (Normal), Pierce ×2 (Fatal), Blunt ×0,5 (Endure)   |
| Progi Przełamania (HP)    | 75%                                                         |
| Grzech wyróżniony         | Lust                                                        |
| Tagi                      | The Fingers, Great Sister, The House of Spiders, The Middle |
| Słowa kluczowe            | Burn, Bleed                                                 |
| Data aktualizacji         | 20260528                                                    |

#### Umiejętność 1 (×3): Stomping

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Blunt |          3 |         +2 |      2 |           +2 |    1 |
|          3 | Lust   | Blunt |          3 |         +3 |      2 |           +2 |    1 |
|          4 | Lust   | Blunt |          3 |         +4 |      2 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict +1 [Bleed] Count  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 3:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[Before Use] If this unit has [Lævateinn], activate as "I'll Gut You Like a Fish"  
[On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bind] next turn (once per turn)

*Od ulepszenia 4:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[Before Use] If this unit has [Lævateinn], activate as "I'll Gut You Like a Fish"  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], convert Coin 2 into [Unbreakable Coin]  
[On Use] Heal 5 SP  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Raise Stagger Threshold by 5  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bind] next turn (once per turn)

#### Umiejętność 2 (×2): Don't Let Somethin' Like This Break You!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          3 |         +3 |      3 |           +3 |    1 |
|          3 | Envy   | Blunt |          3 |         +4 |      3 |           +3 |    1 |
|          4 | Envy   | Blunt |          4 |         +4 |      3 |           +3 |    1 |

*Od ulepszenia 1:* [On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] If this unit's sword is at [First Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 2:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] If this unit's sword is at [First Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [Bind] next turn (once per turn)  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Bleed]

*Od ulepszenia 3:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[Before Use] If this unit has [Lævateinn], activate as "Gut Stab"  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] If this unit's sword is at [First Seal Removed] or [Second Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [Bind] next turn (once per turn)  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], deal Blunt damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 20%)

*Od ulepszenia 4:* Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[Before Use] If this unit has [Lævateinn], activate as "Gut Stab"  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] Convert this Skill's Coins equal to [The Middle - Vengeance Tattoo [Great Sister]] on this unit into [Unbreakable Coin]s, beginning with Coin 3  
[On Use] If this unit's sword is at [First Seal Removed] or [Second Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
Moneta 1: [On Hit] Inflict 1 [Bleed]  
Moneta 1: [On Hit] Inflict 1 [Bind] next turn (once per turn)  
Moneta 2: [On Hit] Inflict 1 [Bleed]  
Moneta 2: [On Hit] Inflict 1 [Paralyze] next turn (once per turn)  
Moneta 3: [On Hit] Inflict 1 [Bleed]  
Moneta 3: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], deal Blunt damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 20%)

#### Umiejętność 3 (×1): Stamp of Vengeance

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Envy   | Blunt |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 3:* Final Power +1 for every 4 ([Burn] + [Bleed]) on target (max 3)  
[Before Use] If this unit has [Lævateinn], activate as "Complete and Total Extermination"  
[On Use] This Skill gains Offense Level equal to (highest Reson.) (max 6)  
[On Use] Final Power +1 for every [The Middle - Vengeance Tattoo [Great Sister]] on self (max 3)  
[On Use] If this unit's sword is at [First Seal Removed] or [Second Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[Attack End] Consume all [The Middle - Grudge] on self  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +1 [Bleed] Count

*Od ulepszenia 4:* Final Power +1 for every 4 ([Burn] + [Bleed]) on target (max 3)  
At 6+ Envy A-Reson., Coin Power +1  
[Before Use] If this unit has [Lævateinn], activate as "Complete and Total Extermination"  
[On Use] This Skill gains Offense Level equal to (highest Reson.) (max 6)  
[On Use] Final Power +1 for every [The Middle - Vengeance Tattoo [Great Sister]] on self (max 3)  
[On Use] Convert this Skill's Coins into [Unbreakable Coin]s equal to [The Middle - Vengeance Tattoo [Great Sister]] on this unit, beginning with Coin 3  
[On Use] If this unit's sword is at [First Seal Removed] or [Second Seal Removed] stage, inflict [Burn] by the base amount of [Bleed] the Skill inflicts On Coin Hit  
[Attack End] Consume all [The Middle - Grudge] on self  
[Attack End] If this Skill was activated as a Counter Skill, gain 1 [Blunt DMG Up] next turn (once per turn)  
Moneta 1: [On Hit] Inflict 3 [Bleed]  
Moneta 2: [On Hit] Inflict +1 [Bleed] Count  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +1 [Bleed] Count

#### Umiejętność 4 (×0): I'll Gut You Like a Fish

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          3 |         +3 |      2 |           +3 |    1 |
|          4 | Envy   | Blunt |          3 |         +4 |      2 |           +3 |    1 |

*Od ulepszenia 3:* [Lævateinn] Exclusive Skill  
Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[Before Attack] Gain [Burn] equal to the number of Coins in this Skill  
[Attack End] Lose 5 SP  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Raise Stagger Threshold by 5  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 4 [Burn] and +2 [Burn] Count  
Moneta 2: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bind] next turn (once per turn)

*Od ulepszenia 4:* [Lævateinn] Exclusive Skill  
Coin Power +1 for every 6 ([Burn] + [Bleed]) on target (max 2)  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bleed] On Coin Hit  
[Before Attack] Gain [Burn] equal to the number of Coins in this Skill  
[Attack End] Lose 5 SP  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict +2 [Bleed] Count  
Moneta 1: [On Hit] Raise Stagger Threshold by 10  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 4 [Burn] and +2 [Burn] Count  
Moneta 2: [On Hit] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bind] and 1 [Paralyze] next turn (once per turn)

#### Umiejętność 5 (×0): Gut Stab [Lævateinn]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          2 |         +3 |      5 |           +4 |    1 |
|          4 | Envy   | Blunt |          3 |         +3 |      5 |           +4 |    1 |

*Od ulepszenia 3:* [Lævateinn] Exclusive Skill  
If target has 4+ ([Burn] + [Bleed]), Final Power +1  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[Before Attack] Gain [Burn] equal to the number of Coins in this Skill  
[Attack End] Lose 5 SP  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 2 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 2 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict +1 [Burn] Count  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +2 [Bleed] Count  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [On Hit] Inflict 1 [Bind] next turn (once per turn)

*Od ulepszenia 4:* [Lævateinn] Exclusive Skill  
If target has 4+ ([Burn] + [Bleed]), Final Power +1  
[On Use] This Skill gains Offense Level equal to (highest Reson. / 2) (max 3, rounded down)  
[On Use] Gain +5 [Aggro] to this Skill Slot next turn  
[Before Attack] Gain [Burn] equal to the number of Coins in this Skill  
[Attack End] Lose 5 SP  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 4 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 4 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict +1 [Burn] Count  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +2 [Bleed] Count  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [On Hit] Inflict 1 [Bind] and 1 [Paralyze] next turn (once per turn)

#### Umiejętność 6 (×0): Complete and Total Extermination [Lævateinn]

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |          3 |         +3 |      5 |           +5 |    1 |
|          4 | Envy   | Blunt |          4 |         +3 |      5 |           +5 |    1 |

*Od ulepszenia 3:* [Lævateinn] Exclusive Skill  
Final Power +1 for every 4 ([Burn] + [Bleed]) on target (max 3)  
Deal +1% damage for every 1 ([Burn] + [Bleed]) on target (max 20%)  
[On Use] This Skill gains Offense Level equal to (highest Reson.) (max 6)  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], Coin Power +1  
[Before Attack] Gain [Burn] equal to the number of Coins of this Skill  
[Attack End] Lose 5 SP  
[Attack End] Consume all [The Middle - Grudge] on self  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 2 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict +2 [Burn] Count  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict 2 [Bleed]  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +2 [Bleed] Count  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [On Hit] Deal Pierce damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 25%)  
Moneta 5: [On Hit] Deal Blunt damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 25%)

*Od ulepszenia 4:* [Lævateinn] Exclusive Skill  
Final Power +1 for every 4 ([Burn] + [Bleed]) on target (max 3)  
Deal +1% damage for every 1 ([Burn] + [Bleed]) on target (max 40%)  
[On Use] This Skill gains Offense Level equal to (highest Reson.) (max 6)  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], Coin Power +1  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], inflict 1 [Bleed] Potency On Coin Hit  
[Before Attack] Gain [Burn] equal to the number of Coins of this Skill  
[Attack End] Lose 5 SP  
[Attack End] Consume all [The Middle - Grudge] on self  
[Attack End] If this Skill was activated as a Counter Skill, gain 1 [Blunt DMG Up] next turn (once per turn)  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 4 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict +2 [Burn] Count  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Inflict 4 [Bleed]  
Moneta 3: [On Hit] Deal Slash damage equal to (([Burn] on target + [Bleed] on target) x 2)% of this Coin's final damage (max 50%)  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict +2 [Bleed] Count  
Moneta 4: [On Hit] Deal Slash damage equal to (([Burn] on target + [Bleed] on target) x 2)% of this Coin's final damage (max 50%)  
Moneta 5: [Unbreakable Coin]  
Moneta 5: [On Hit] Deal Pierce damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 25%)  
Moneta 5: [On Hit] Deal Blunt damage equal to ([Burn] on target + [Bleed] on target)% of this Coin's final damage (max 25%)

#### Umiejętność 7 (×0): Time to Unpack!

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | Blunt |          4 |         +3 |      4 |           +4 |    1 |

*Od ulepszenia 1:* External effects cannot trigger this Skill to be Reused  
[Attack End] Remove a seal from the sword  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 3 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Raise Stagger Threshold by 10  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict 2 [Envy Fragility] next turn

*Od ulepszenia 3:* External effects cannot trigger this Skill to be Reused  
[On Use] If this unit has [The Middle - Vengeance Tattoo [Great Sister]], deal Slash damage equal to (25% of each Coin's final damage) On Coin Hit  
[Attack End] Remove a seal from the sword  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 3 [Burn]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 3 [Bleed]  
Moneta 3: [Unbreakable Coin]  
Moneta 3: [On Hit] Raise Stagger Threshold by 10  
Moneta 4: [Unbreakable Coin]  
Moneta 4: [On Hit] Inflict 2 [Envy Fragility] next turn

#### Umiejętność 8 (×0): Good Girl. Your Sacrifice for the Family Won't Be Forgotten.

| Ulepszenie | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ----- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | Blunt |         16 |         +2 |      1 |           +4 |    2 |

[Lævateinn] Exclusive Skill  
[Unclashable]  
[Target Fixed]  
External effects cannot trigger this Skill to be Reused, and this Skill does not trigger Defense Skills  
Final Power +1 for every 4 ([Burn] + [Bleed]) on the main target (max 3)  
[On Use] Final Power +1 and deal +10% damage for every [The Middle - Vengeance Tattoo [Great Sister]] on self (max 3, max 100%)  
[On Use] If The House of Spiders: The Middle Apprentice Ishmael is among targets, deal +100% damage  
[Attack End] Consume all [The Middle - Grudge] on self and gain 5 [The Middle - Grudge]  
[Attack End] If a targeted ally is killed, gain 10 [The Middle - Grudge]  
Moneta 1: [Unbreakable Coin]  
Moneta 1: If target's Blunt Res. is below "Normal" (1.0), treat it as "Normal" (1.0)  
Moneta 1: [On Hit] Inflict 3 [Burn] and +2 [Burn] Count  
Moneta 1: [On Hit] Inflict 3 [Bleed] and +2 [Bleed] Count  
Moneta 1: [On Hit] Deal Blunt damage equal to (100% of this Coin's final damage)

#### Umiejętność 9 (×0): 1111510

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | obrona: kontra |          3 |         +3 |      4 |           +4 |    1 |
|          4 | Envy   | obrona: kontra |          4 |         +3 |      4 |           +4 |    1 |

#### Umiejętność 10 (×0): 1111511

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Envy   | obrona: kontra |          3 |         +3 |      5 |           +5 |    1 |
|          4 | Envy   | obrona: kontra |          4 |         +3 |      5 |           +5 |    1 |

#### Obrona: Rule Violation

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          4 |         +4 |      2 |           +3 |    1 |
|          4 | Envy   | obrona: kontra |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain 15% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Lower user's Stagger Threshold by 5

*Od ulepszenia 4:* [Combat Start] At 6+ sum of Envy A-Reson., use "Stamp of Vengeance" or "Complete and Total Extermination" as Counter (activates from the leftmost Skill Slot; activates 2 times per turn)  
[Combat Start] Gain 30% of missing HP as Shield (once per turn)  
Moneta 1: [On Hit] Inflict 2 [Bleed]  
Moneta 2: [On Hit] Lower user's Stagger Threshold by 10

#### Pasywka bojowa: Smell of Blood and Fire

*od ulepszenia 1*

This unit is considered as an "Identity that inflicts [Burn] and [Bleed]"  
If this unit's sword has [First Seal Removed] or [Second Seal Removed], Skills that inflict [Bleed] are considered as Skills that inflict both [Burn] and [Bleed]

#### Pasywka bojowa: Sealed Sword [Lævateinn]

*od ulepszenia 1*

Upon entering the Encounter for the first time, gain [Sealed Sword]  
  
At less than 80% HP, use "Time to Unpack!" as an Unopposed Attack at Skill End, converting [Sealed Sword] into [First Seal Removed]

#### Pasywka bojowa: Parenting

*od ulepszenia 1*

If The House of Spiders: The Middle Apprentice Ishmael is on the field alongside this unit, activate the following effects:  
- On Clash Win, gain 1 [Check This Out, Kiddo!] (once per turn; if it was the first Skill this unit used in that turn, gain 1 additional [Check This Out, Kiddo!])  
- On Hit using a Skill, gain 1 [Check This Out, Kiddo!] (once per turn; does not gain [Check This Out, Kiddo!] from using Cracked Coins)  
  
【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】  
- When Ishmael wins a Clash, Ishmael gains 1 [I Got Praised!] (once per turn; if it was the first Skill Ishmael used in that turn, Ishmael gains 1 additional [I Got Praised!])  
- On Hit using Ishmael's Skill, Ishmael gains 1 [I Got Praised!] (once per turn; does not gain [I Got Praised!] from using Cracked Coins; if the Skill that hit was Skill 3 activated as a Counter, gain 1 additional [I Got Praised!])

#### Pasywka bojowa: Saikai [再会] - The Middle

*od ulepszenia 1*

If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:  
- Gain 1 [Entanglement]  
- Take -20% damage  
- When hit, gain 1 [Offense Level Up] (2 times per turn)

#### Pasywka bojowa: Smell of Blood and Fire

*od ulepszenia 2*

This unit is considered as an "Identity that inflicts [Burn] and [Bleed]"  
If this unit's sword has [First Seal Removed] or [Second Seal Removed], Skills that inflict [Bleed] are considered as Skills that inflict both [Burn] and [Bleed]

#### Pasywka bojowa: Sealed Sword [Lævateinn]

*od ulepszenia 2*

Upon entering the Encounter for the first time, gain [Sealed Sword]  
  
At less than 80% HP, use "Time to Unpack!" as an Unopposed Attack at Skill End, converting [Sealed Sword] into [First Seal Removed]

#### Pasywka bojowa: Parenting

*od ulepszenia 2*

If The House of Spiders: The Middle Apprentice Ishmael is on the field alongside this unit, activate the following effects:  
- On Clash Win, gain 1 [Check This Out, Kiddo!] (once per turn; if it was the first Skill this unit used in that turn, gain 1 additional [Check This Out, Kiddo!])  
- On Hit using a Skill, gain 1 [Check This Out, Kiddo!] (once per turn; does not gain [Check This Out, Kiddo!] from using Cracked Coins)  
  
【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】  
- When Ishmael wins a Clash, Ishmael gains 1 [I Got Praised!] (once per turn; if it was the first Skill Ishmael used in that turn, Ishmael gains 1 additional [I Got Praised!])  
- On Hit using Ishmael's Skill, Ishmael gains 1 [I Got Praised!] (once per turn; does not gain [I Got Praised!] from using Cracked Coins; if the Skill that hit was Skill 3 activated as a Counter, gain 1 additional [I Got Praised!])

#### Pasywka bojowa: Saikai [再会] - The Middle

*od ulepszenia 2*

If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:  
- Gain 1 [Entanglement]  
- Take -20% damage  
- When hit, gain 1 [Offense Level Up] (2 times per turn)

#### Pasywka bojowa: Book of Vengeance - The House of Spiders Special Clause

*od ulepszenia 2; posiadane 3× Envy*

Turn End:  
- Apply [Vengeance Mark] on the unit that dealt the most Skill damage to an ally  
- Apply [Book of Vengeance [The House of Spiders]] on the unit that dealt the most Skill damage to this unit  
  
Combat Start: Gain 1 [The Middle - Grudge] for every Envy Reson. (max 7)  
  
If the following conditions are met during the Combat Phase, gain 2 [The Middle - Grudge]  
- When this unit is hit by another unit's Skill (2 times per turn)  
- When The House of Spiders: The Middle Apprentice Ishmael is hit by another unit's Skill (once per turn)  
  
If the following conditions are met during the Combat Phase, gain 1 [The Middle - Grudge] (this unit and The House of Spiders: The Middle Apprentice Ishmael getting hit do not count toward either conditional below)  
- When a The Middle ally is hit by another unit's Skill (once per turn per Identity)  
- When a The House of Spiders ally is hit by another unit's Skill (once per turn per Identity)  
  
When this unit gains [The Middle - Grudge], if the target has [Vengeance Mark], gain an additional Stack of [The Middle - Grudge]  
  
Gain 1 [The Middle - Vengeance Tattoo [Great Sister]] every time this unit consumes 5 [The Middle - Grudge]  
  
【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】  
When The House of Spiders: The Middle Nursefather Outis is hit by another unit's Skill, Ishmael gains 2 [The Middle - Grudge] (once per turn)

#### Pasywka bojowa: Smell of Blood and Fire

*od ulepszenia 3*

This unit is considered as an "Identity that inflicts [Burn] and [Bleed]"  
If this unit's sword has [First Seal Removed] or [Second Seal Removed], Skills that inflict [Bleed] are considered as Skills that inflict both [Burn] and [Bleed]

#### Pasywka bojowa: Sealed Sword [Lævateinn]

*od ulepszenia 3*

Upon entering the Encounter for the first time, gain [Sealed Sword]  
  
When each Seal is removed from the sword, gain [Rising Fever] corresponding to the unsealing stage  
- [Sealed Sword]: Gain 1 [Rising Fever]  
- [First Seal Removed]: Gain 2 [Rising Fever]  
- [Second Seal Removed]: Gain 2 [Rising Fever]  
  
When the following conditions are met, lose 1 [Rising Fever] (once per turn)  
- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)  
- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End  
  
At 0 [Rising Fever] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End  
- Turn End: At 0 [Rising Fever] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start  
- While this unit's sword has [Sealed Sword], at less than 80% HP, use "Time to Unpack!" regardless of [Rising Fever] Stack  
  
At 50%- HP, gain 3 [Ridiculous Grit] (once per Encounter)  
  
When Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [The Middle - Grudge] (excluding forced Staggers)  
  
Turn Start: At 15 [The Middle - Grudge], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)  
- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard  
- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot

#### Pasywka bojowa: Parenting

*od ulepszenia 3*

If The House of Spiders: The Middle Apprentice Ishmael is on the field alongside this unit, activate the following effects:  
- On Clash Win, gain 1 [Check This Out, Kiddo!] (once per turn; if it was the first Skill this unit used in that turn, gain 1 additional [Check This Out, Kiddo!])  
- On Hit using a Skill, gain 1 [Check This Out, Kiddo!] (once per turn; does not gain [Check This Out, Kiddo!] from using Cracked Coins)  
  
【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】  
- When Ishmael wins a Clash, Ishmael gains 1 [I Got Praised!] (once per turn; if it was the first Skill Ishmael used in that turn, Ishmael gains 1 additional [I Got Praised!])  
- On Hit using Ishmael's Skill, Ishmael gains 1 [I Got Praised!] (once per turn; does not gain [I Got Praised!] from using Cracked Coins; if the Skill that hit was Skill 3 activated as a Counter, gain 1 additional [I Got Praised!])

#### Pasywka bojowa: Saikai [再会] - The Middle

*od ulepszenia 3*

If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:  
- Gain 1 [Entanglement]  
- Take -20% damage  
- When hit, gain 1 [Offense Level Up] (2 times per turn)

#### Pasywka bojowa: Thanks... Kiddo.

*od ulepszenia 3*

When this unit has [Lævateinn]: When an ally that has less than 20% HP loses a Clash against an enemy, use "Good Girl. Your Sacrifice for the Family Won't Be Forgotten." Skill that targets the enemy as the main target and the said ally as the sub-target (once per Encounter)  
- The House of Spiders: The Middle Apprentice Ishmael has a 30% HP conditional instead of 20%  
  
If this Skill killed an ally in The Middle, gain 1 [Envy DMG Up] next turn  
- If this Skill killed The House of Spiders: The Middle Apprentice Ishmael, gain [Avenging My Family] next turn instead

#### Pasywka bojowa: Book of Vengeance - The House of Spiders Special Clause

*od ulepszenia 3; posiadane 3× Envy*

Turn End:  
- Apply [Vengeance Mark] on the unit that dealt the most Skill damage to an ally  
- Apply [Book of Vengeance [The House of Spiders]] on the unit that dealt the most Skill damage to this unit  
  
Combat Start: Gain 1 [The Middle - Grudge] for every Envy Reson. (max 7)  
  
If the following conditions are met during the Combat Phase, gain 2 [The Middle - Grudge]  
- When this unit is hit by another unit's Skill (2 times per turn)  
- When The House of Spiders: The Middle Apprentice Ishmael is hit by another unit's Skill (once per turn)  
  
If the following conditions are met during the Combat Phase, gain 1 [The Middle - Grudge] (this unit and The House of Spiders: The Middle Apprentice Ishmael getting hit do not count toward either conditional below)  
- When a The Middle ally is hit by another unit's Skill (once per turn per Identity)  
- When a The House of Spiders ally is hit by another unit's Skill (once per turn per Identity)  
  
When this unit gains [The Middle - Grudge], if the target has [Vengeance Mark], gain an additional Stack of [The Middle - Grudge]  
  
Gain 1 [The Middle - Vengeance Tattoo [Great Sister]] every time this unit consumes 5 [The Middle - Grudge]  
  
【Effects apply only to The House of Spiders: The Middle Apprentice Ishmael】  
When The House of Spiders: The Middle Nursefather Outis is hit by another unit's Skill, Ishmael gains 2 [The Middle - Grudge] (once per turn)

#### Pasywka wsparcia: Someone Mess With the Family?

*od ulepszenia 3; rezonans 4× Envy*

Combat Start: Apply 1 [Damage Up] and 1 [Protection] on allies that equipped Counter Skills (2 times per Encounter; excluding Clashable Counters)  
- If the affected ally is in The Middle, apply 2 [Envy DMG Up] and 2 [Protection] instead

#### Kwestie

- **Identity Acquisition:** Kiddo, remember what Mama told you? You ever find anything you don't like, you can talk to me about it!
- **Morning Greeting:** You free today, Princess? Wha? Watching Fixer clips...? Well, can't you tape 'em and watch 'em later? Hm... We'll be playing "Kriegsspiel" today. Can you set the board up with miniatures and maps for Mama, so we can get to it as soon as I return from executing Vengeance? Bwahahaha! That's my girl! Never says no to her Mama.
- **Afternoon Greeting:** Frankly, I was dreading having to bother myself with homework after so long... But working on them with my princess isn't so bad. Should be able to wrap that up in a minute.  Hm... Got the Fixer mag and comic books Kiddo asked for, and some healthy fruits for my precious buddy—that should help chase the sickies away. Heh, I can already see her bouncing with joy.
- **Evening Greeting:** ... Mama's still watching. Ah, you wanna watch a live Fixer broadcast? Hm. Sure thing, as soon as Mama's done with this one, you can watch whatever you want. It only runs for an extra hour, that good with you?
- **Chatter #1:** Devious and craven? Guess she never once mentioned me, huh? Did you really expect the Middle to fight you one-on-one like the Cinq or something? Bwahahaha! Sucks to be you, 'cuz I'm all for these chaotic, all-out brawls!
- **Chatter #2:** That one's a Ferrum Scrapus minifig. The legs have their own unique design, but yes, it still counts as part of the Iron Host series. ... Kiddo. We've been over this. Ferrum Meteoris may *look* like other Iron Host figs, and sure, people lump them in all the time, but they are absolutely, categorically *not* part of the series. *sigh* Put that one on the opposite shelf.
- **Chatter #3:** The South? Aren't they practically choking on Vengeances too tricky to deal with? Some of them even seem weighty enough to be classified as Labors. ... That *incident* must've left that part of the family without anyone capable enough to undertake the Pilgrimage of Loyalty... Hah. A sorry state of affairs, but what can I do? Time for the Great Sister to personally step up for the family.
- **Post-Uptie Chat 1:** Hmm... they have no physical evidence, nor did I make any contradictions in my testimony. And yet... they continue to suspect me? Hah. What's a couple of pointed fingers when this sword of legends... is resting all snug and sweet in my hands?
- **Post-Uptie Chat 2:** A little sacrifice ain't a thing if it's for your own family. I've been standing by the family with my whole damn heart—my Brothers and Sisters, and even my little girl, shouldn't mind a bit of sacrifice when their turn comes, right? I mean... what is loyalty, if not that?
- **Idle:** One, two, three... Tsk. They must be mad to send this chump change to line my pockets. Don't they know I'm still their Great Sister? Should've packed it fat with at *least* ten fresh, crisp bills.
- **Uptying:** ... Good girl!
- **Deployment:** Let's see... According to the Special Clause on the House of Spiders...
- **Stage Entry:** Goes without reading—of course it's complete and total extermination!
- **Viewed in Battle:** That unsettling noise... Got a bad feeling about this. Don't let your guard down.
- **Commencing Attack:** Welcome to the kill zone!
- **Enemy Stagger:** Alright, out of phases, or do you have more surprises up your sleeve?
- **Staggered:** Haha! It's been so long. I'm actually kinda winded!
- **Enemy Killed:** Game over!
- **Death:** ... Won't let you... take my sword. Not ever...
- **Check Passed:** Heh. Why work with your brains when you've got the brawn?
- **Check Failed:** This setback ain't a big deal in the City.
- **Victory Cry:** This is quickly spiraling down to a lackluster endgame. I wouldn't have bothered humoring you had I known your strategem was this pathetic. Let's wrap this up. It's getting boring.
- **Extra Conditions Fulfilled:** Hahahaha! Having a good time, Kiddo? Mama's the best, huh?
- **Defeat Wail:** That's one cheap shot of a gimmick! Tsk. Got my hands full right now, so I'll make a note in the Book and come back to it. Don't think you've gotten away with this.

### 000 Wedge Office Rep — Outis
Walpurgisnacht - X

| Parametr                  | Wartość bazowa                                            |
| ------------------------- | --------------------------------------------------------- |
| Rzadkość                  | 000                                                       |
| Sezon                     | Walpurgisnacht - X                                        |
| HP                        | 85 (+3,1 za poziom)                                       |
| Szybkość (ulepszenia 1–4) | 3–7 / 3–8 / 4–8 / 4–8                                     |
| Poziom obrony             | poziom +3                                                 |
| Odporności                | Slash ×1 (Normal), Pierce ×0,5 (Endure), Blunt ×2 (Fatal) |
| Progi Przełamania (HP)    | 55%                                                       |
| Grzech wyróżniony         | Lust                                                      |
| Tagi                      | Fixer, Wedge Office                                       |
| Słowa kluczowe            | Tremor, Poise                                             |
| Data aktualizacji         | 20261112                                                  |

#### Umiejętność 1 (×3): High-speed Stabbing

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Lust   | Pierce |          2 |         +2 |      3 |           +2 |    1 |
|          3 | Lust   | Pierce |          2 |         +3 |      3 |           +2 |    1 |

*Od ulepszenia 1:* [On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Crit] Inflict +1 [Tremor] Count

*Od ulepszenia 2:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Crit] Inflict +1 [Tremor] Count

*Od ulepszenia 4:* [On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] At 3 [Wedge Office], Final Power +1  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Crit] Inflict +1 [Tremor] Count

#### Umiejętność 2 (×2): Sparking Spear

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Sloth  | Pierce |          4 |         +5 |      2 |           +3 |    1 |
|          3 | Sloth  | Pierce |          4 |         +6 |      2 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] Apply 1 [Pierce DMG Up] to all allied "Wedge Office" Identities, including this unit (once per turn)  
[On Use] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor] and +1 [Tremor] Count  
Moneta 2: [On Crit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 2:* [Combat Start] Apply 1 [Pierce DMG Up] to all allied "Wedge Office" Identities, including this unit (once per turn)  
[On Use] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill  
[On Use] At 6+ ([Poise] Potency on self + [Tremor] Potency on target), Coin Power +1  
[On Use] Final Power +1 for every [Wedge Office] on self (max 3)  
[On Use] Gain +2 [Poise] Count  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor] and +1 [Tremor] Count  
Moneta 2: [On Crit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

*Od ulepszenia 4:* [Combat Start] Apply 1 [Pierce DMG Up] to all allied "Wedge Office" Identities, including this unit (once per turn)  
[On Use] If the other Skill in the same Skill Slot is "High-speed Stabbing", Discard that Skill  
[On Use] Coin Power +1 for every 6 ([Poise] Potency on self + [Tremor] Potency on target) (max 2)  
[On Use] Final Power +1 for every [Wedge Office] on self (max 3)  
[On Use] Gain +3 [Poise] Count  
Moneta 1: [On Hit] Gain 3 [Poise]  
Moneta 2: [On Hit] Inflict 2 [Tremor] and +1 [Tremor] Count  
Moneta 2: [On Crit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Umiejętność 3 (×1): Transpierce

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          8 |        +10 |      1 |           +4 |    1 |
|          4 | Pride  | Pierce |         10 |        +12 |      1 |           +4 |    1 |

*Od ulepszenia 3:* [On Use] Final Power +1 for every 4 ([Poise] Potency on self + [Tremor] Potency on target) (max 3)  
[On Use] Gain 2 [Poise]  
[On Use] Gain +3 [Poise] Count  
  
[Joint Combo]: Dawn Office Rep Gregor  
- [On Use] Gain 1 [Dawn's Camaraderie] (once per Skill)  
Moneta 1: [Unbreakable Coin]  
Moneta 1: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, this Coin deals +50% damage  
Moneta 1: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 1: [On Hit] Deal Pierce damage equal to 100% of this Coin's final damage  
Moneta 1: [Joint Combo]: Dawn Office Rep Gregor  
- Deal +30% damage  
- [On Hit] Inflict +2 [Tremor] Count

*Od ulepszenia 4:* [On Use] Deal +([Tremor] Potency x [Tremor] Count on target)% damage (max 100%)  
[On Use] Deal +([Poise] Potency x [Poise] Count on self)% damage on Critical Hit (max 100%)  
[On Use] Final Power +1 for every 4 ([Poise] Potency on self + [Tremor] Potency on target) (max 5)  
[On Use] At 3 [Wedge Office], Clash Power +6  
[On Use] Gain 2 [Poise]  
[On Use] Gain +3 [Poise] Count  
  
[Joint Combo]: Dawn Office Rep Gregor  
- [On Use] Gain 1 [Dawn's Camaraderie] (once per Skill)  
Moneta 1: [Unbreakable Coin]  
Moneta 1: If target is in either [Amplitude Conversion] or [Amplitude Entanglement] states, this Coin deals +50% damage  
Moneta 1: [On Hit] If target isn't in an [Amplitude Conversion] state, trigger [Amplitude Conversion] into [Tremor - Decay]  
Moneta 1: [On Hit] Inflict 2 [Tremor]  
Moneta 1: [On Hit] Inflict +2 [Tremor] Count  
Moneta 1: [On Hit] Inflict 2 [Pierce Fragility] (once per turn)  
Moneta 1: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 1: [On Hit] Deal Pierce damage equal to 100% of this Coin's final damage  
Moneta 1: [Joint Combo]: Dawn Office Rep Gregor  
- Deal +30% damage  
- [On Hit] Inflict +2 [Tremor] Count

#### Umiejętność 4 (×0): Assume Wedge Formation

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          5 |         +3 |      3 |           +5 |    1 |

[Unclashable]  
[On Use] At 8+ [Poise] Potency, Coin Power +1  
[On Use] If target has 8+ [Tremor] Potency, Final Power +1  
[On Use] Gain +3 [Poise] Count  
[Attack End]  
- Consume 25 [Momentum] on self  
- Apply 1 [Pierce Power Up] next turn to other allied "Wedge Office" Identities  
- Gain 1 [Dawn's Camaraderie]  
Moneta 1: [On Hit] Inflict +3 [Tremor] Count  
Moneta 1: [Joint Combo]: Wedge Office Fixer Don Quixote  
- Deal +30% damage  
- On final Coin Hit, trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 2: [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Joint Combo]: Wedge Office Fixer Sinclair  
- Deal +30% damage  
- On final Coin Hit, trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: Deal +30% damage on Critical Hit  
Moneta 3: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1

#### Umiejętność 5 (×0): ... All units, engage for collision.

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          8 |         +4 |      3 |           +6 |    1 |

[On Use] Coin Power +1 for every 8 [Poise] Potency on self (max 2)  
[On Use] Final Power +1 for every 8 [Tremor] Potency on target (max 2)  
[On Use]  
- Gain +3 [Poise] Count  
- Gain Atk Weight equal to the number of other non-immobilized allied "Wedge Office" Identities (max 2)  
[On Use] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)  
[Attack End]  
- Consume all [Dawn's Camaraderie] on self  
Moneta 1: [On Hit] Inflict +3 [Tremor] Count  
Moneta 1: [On Hit] Trigger [Amplitude Entanglement] into [Tremor - Decay]  
Moneta 1: [On Hit] Deal Pierce damage equal to 15% of this Coin's final damage  
Moneta 1: [Joint Combo]: Dawn Office Fixer Faust  
- Deal +20% damage  
- [On Hit] Inflict 3 [Burn]  
- [On Hit] Trigger [Amplitude Conversion] into [Tremor - Scorch]  
Moneta 2: [On Hit] Inflict 1 [Tremor]  
Moneta 2: [On Hit] Deal Pierce damage equal to 15% of this Coin's final damage  
Moneta 2: [Joint Combo]: Wedge Office Fixer Don Quixote  
- Deal +20% damage on Critical Hit  
- [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Joint Combo]: Wedge Office Fixer Sinclair  
- Deal +20% damage on Critical Hit  
- [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] Deal Pierce damage equal to 15% of this Coin's final damage  
Moneta 3: [Joint Combo]: Dawn Office Rep Gregor  
- Deal +20% damage  
- [On Hit] Inflict 2 [Burn]  
- [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
- [On Hit] Activate [Burn] on target. Target loses 1 [Burn] Count

#### Umiejętność 6 (×0): The Wedge in the Wake of Dawnbreak

| Ulepszenie | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | ------ | ---------: | ---------: | -----: | -----------: | ---: |
|          3 | Pride  | Pierce |          8 |         +4 |      3 |           +6 |    1 |

[On Use] Coin Power +1 for every 8 [Poise] Potency on self (max 2)  
[On Use] Final Power +1 for every 8 [Tremor] Potency on target (max 2)  
[On Use]  
- Gain +3 [Poise] Count  
- Gain Atk Weight equal to the number of other non-immobilized allied "Wedge Office" Identities (max 2)  
[On Use] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)  
[Clash Win] Trigger [Amplitude Entanglement] into [Tremor - Decay]  
[Attack End]  
- Consume all [Dawn's Camaraderie] on self  
Moneta 1: [On Hit] Inflict +3 [Tremor] Count  
Moneta 1: [On Hit] Deal Pierce damage equal to 20% of this Coin's final damage  
Moneta 1: [Joint Combo]: Dawn Office Fixer Faust  
- Deal +20% damage  
- [On Hit] Inflict 3 [Burn]  
- [On Hit] Trigger [Amplitude Conversion] into [Tremor - Scorch]  
Moneta 1: [Joint Combo]: Dawn Office Rep Gregor  
- Deal +20% damage  
- [On Hit] Inflict 2 [Burn]  
- [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
- [On Hit] Activate [Burn] on target. Target loses 1 [Burn] Count  
Moneta 2: [On Hit] Inflict 1 [Tremor]  
Moneta 2: [On Hit] Deal Pierce damage equal to 20% of this Coin's final damage  
Moneta 2: [Joint Combo]: Wedge Office Fixer Don Quixote  
- Deal +20% damage on Critical Hit  
- [On Hit] Inflict 2 [Tremor]  
Moneta 2: [Joint Combo]: Wedge Office Fixer Sinclair  
- Deal +20% damage on Critical Hit  
- [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: Deal +100% damage on Critical Hit  
Moneta 3: [On Hit] Inflict 2 [Tremor]  
Moneta 3: [On Hit] Trigger [Tremor Burst]; then, reduce target's [Tremor] Count by 1  
Moneta 3: [On Hit] Deal Pierce damage equal to 20% of this Coin's final damage

#### Obrona: Catch Breath

| Ulepszenie | Grzech  | Typ          | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------- | ------------ | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Neutral | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |
|          4 | Pride   | obrona: unik |          4 |        +10 |      1 |           +3 |    1 |

*Od ulepszenia 1:* [Combat Start] Gain 1 [Assist Defense] (2 times per turn)  
[On Evade]   
- Gain 2 [Poise] (3 times per turn)  
- Gain 2 [Haste] next turn (once per turn)

*Od ulepszenia 4:* [Combat Start] Gain 1 [Assist Defense] (2 times per turn)  
[On Use] Coin Power +1 for every 3 [Poise] Potency on self (max 2)  
[On Evade]   
- Gain 2 [Poise] (3 times per turn)  
- Gain 2 [Haste] next turn (once per turn)

#### Obrona: Step Aside.

| Ulepszenie | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
| ---------: | ------ | -------------- | ---------: | ---------: | -----: | -----------: | ---: |
|          1 | Envy   | obrona: kontra |          5 |         +4 |      2 |           +3 |    1 |

[Clashable Counter]  
[Assist Defense] Exclusive Skill  
[On Use] Clash Power +1 for every 20% missing HP on self (max 4)  
[On Use]  
- This unit and the ally this unit used [Assist Defense] on heal 5 SP  
- Gain Shield equal to 15% HP (once per turn)  
Moneta 1: [Unbreakable Coin]  
Moneta 1: [On Hit] Inflict 1 [Tremor]  
Moneta 1: [On Hit] Gain 2 [Poise]  
Moneta 2: [Unbreakable Coin]  
Moneta 2: [On Hit] Inflict 1 [Tremor]  
Moneta 2: [On Hit] Gain 2 [Poise]

#### Pasywka bojowa: Unrelenting

*od ulepszenia 1*

In this Encounter, when this unit takes damage that brings its HP down to 0, apply the following effects (once per Encounter):  
- Nullify that damage; then, this unit's HP cannot drop below 1 for the turn  
- Turn End: Heal 50% HP  
- Take -20% damage for this Encounter

#### Pasywka bojowa: Wedge Office

*od ulepszenia 1*

Turn Start: If there are 2+ allied "Wedge Office" Identities (including this unit) on the field, apply [Wedge Office] Stack on all allied "Wedge Office" Identities equal to the number of the said Identities on the field

#### Pasywka bojowa: Unrelenting

*od ulepszenia 2*

In this Encounter, when this unit takes damage that brings its HP down to 0, apply the following effects (once per Encounter):  
- Nullify that damage; then, this unit's HP cannot drop below 1 for the turn  
- Turn End: Heal 50% HP  
- Take -20% damage for this Encounter

#### Pasywka bojowa: Wedge Office

*od ulepszenia 2*

Turn Start: If there are 2+ allied "Wedge Office" Identities (including this unit) on the field, apply [Wedge Office] Stack on all allied "Wedge Office" Identities equal to the number of the said Identities on the field

#### Pasywka bojowa: Wedge-style Spearmanship

*od ulepszenia 2; rezonans 3× Pride*

Increase the Stagger Threshold raise by +10% for [Tremor Burst] triggered by this unit's Skills  
Combat Start: Gain 1 [Pierce Power Up] and 1 [Pierce DMG Up]

#### Pasywka bojowa: Unrelenting

*od ulepszenia 3*

In this Encounter, when this unit takes damage that brings its HP down to 0, apply the following effects (once per Encounter):  
- Nullify that damage; then, this unit's HP cannot drop below 1 for the turn  
- Turn End: Heal 50% HP  
- Take -20% damage for this Encounter

#### Pasywka bojowa: Wedge Office

*od ulepszenia 3*

Turn Start: If there are 2+ allied "Wedge Office" Identities (including this unit) on the field, apply [Wedge Office] Stack on all allied "Wedge Office" Identities equal to the number of the said Identities on the field

#### Pasywka bojowa: Assistance of the Wedge

*od ulepszenia 3*

On Skill Use by an allied Identity (including this unit), gain 1 [Momentum] (once per turn per Identity)  
On Clash Win by an allied "Wedge Office" or "Dawn Office" Identity, gain 2 [Momentum] (once per turn per Identity)  
  
At this unit's Attack End, if this unit has 25+ [Momentum], use "Assume Wedge Formation" (once per turn)

#### Pasywka bojowa: Dawn - Wedge

*od ulepszenia 3*

Apply the following when allied Dawn Office Rep Gregor Identity uses the "Crack of Dawn" Skill:  
- [Joint Combo]: Wedge Office Rep Outis  
 · [On Use] Deal +30% damage  
 · [On Use] Allied Wedge Office Rep Outis gains 1 [Dawn's Camaraderie]  
  
Turn Start: Convert one of this unit's Base Skills based on [Dawn's Camaraderie] Stack on self  
 · At 4 [Dawn's Camaraderie], convert the said Skill into "... All units, engage for collision."  
 · At 5 [Dawn's Camaraderie], convert the said Skill into "The Wedge in the Wake of Dawnbreak"  
(prioritizes the Skill on the leftmost Slot's bottom row on this unit's Dashboard. If this unit already has one of the Skills above, the said Skill will not be duplicated; instead, the said Skill will be replaced by the Skill corresponding to the [Dawn's Camaraderie] Stack condition)

#### Pasywka bojowa: Wedge-style Spearmanship

*od ulepszenia 3; rezonans 3× Pride*

Increase the Stagger Threshold raise by +10% for [Tremor Burst] triggered by this unit's Skills  
Combat Start: Gain 1 [Pierce Power Up] and 1 [Pierce DMG Up]

#### Pasywka wsparcia: Acceleration Lance

*od ulepszenia 3; rezonans 4× Pride*

All allies' Pierce Skills deal +5% damage

#### Kwestie

- **Identity Acquisition:** That old friend left me with quite the troublesome little fellow...
- **Morning Greeting:** Just as he said... You certainly are masterful at making a fine cup of ssanghwa-cha. ... Now, if only you could prove useful in any other capacity.
- **Afternoon Greeting:** Life runs more smoothly when people lend one another a hand, does it not? It need not be some grand gesture. When you step out for lunch, bring something back for the colleague buried in work. Cooperation begins with learning to spare someone that much consideration.
- **Evening Greeting:** Is it nightfall already...? Lately, I've been spending so much time clearing contracts in the gloom that the hour alone is enough to set my nerves on edge.
- **Chatter #1:** Don Quixote. Sinclair. If you have the time to waste gawking at that greenhorn, I'm sure you can spare some for your equipment. You know the drill—check that the power comes on, make sure nothing catches when you swing your arms... You both know by now that the smallest inattention can cost lives on the battlefield.
- **Chatter #2:** You want to storm the Library this instant and reclaim the books of your colleagues? I don't think so. It's a shame your judgment has yet to catch up to what promise you have in combat. Take a few deep breaths while the kids finish preparing. And remember this before we depart: as soon as I see your impatience starting to trip us up on the battlefield... you'll be the first one I stab dead.
- **Chatter #3:** The Associations, the Wings, the Fingers...  For all their reach, they proved to be clueless about what to make of the Distortions. Even the phenomenon's supposed connection to the Library has nothing behind it but guesswork... Hmm... The Distortion Detective—I should have questioned that suspicious individual while I had the chance.
- **Post-Uptie Chat 1:** ... Don't flatter yourself—truly selfless people don't exist. Even self-sacrifice is ultimately a self-serving excuse. You seem utterly convinced that you're acting for the good of your Office... That foolish conviction will slowly eat away at your peers and lead them to damnation.
- **Post-Uptie Chat 2:** That was the first time I had ever seen the Circus in person. Their lair was mysterious and terrifyingly bleak, enough to make my skin crawl. The performance that followed could have passed for a festival in hell, for lack of a better word—their movements followed no specific pattern, and every prediction fell apart. I was forced to run afresh the numbers of possible outcomes at every turn.
- **Idle:** ... A welcome quiet spell, you say? Hah. A Fixer Office starved of work is nothing to be pleased about.
- **Uptying:** Rather generous with your intel, aren't you? An unwise habit when facing a hunter of the City. There are no more possible scenarios left to calculate—just a swift, sure thrust to stab you through.
- **Deployment:** Hey, kids. Preparations complete, I trust? Of course. Aye, 'tis all in order!
- **Stage Entry:** We can't afford to bother with courtesy when our very lives are at risk.
- **Viewed in Battle:** As discussed, we will communicate by hand signals. Keep your distance and your focus on the enemies.
- **Commencing Attack:** Engage for collision!
- **Enemy Stagger:** Still wet behind the ears.
- **Staggered:** Tsk. I used to be sharper.
- **Enemy Killed:** This is the price of your uncertain actions.
- **Death:** ... Perhaps the years... have caught up with me, too...
- **Check Passed:** Stabbed right through the heart of it.
- **Check Failed:** Did thinking it through never occur to you?
- **Victory Cry:** They've slipped away already... The 8 o'clock Circus is more trouble than I accounted for. Couldn't put an end to the case, but we've sized up the job pretty well. Let's settle the outstanding business another day.
- **Extra Conditions Fulfilled:** It seems I haven't lost my edge after all—not one of them proved to be a proper match in the end. Heh... I may even have the better of that old friend of mine by now. Kids, wrap things up if you're done securing the books. We're heading back. You can scuffle all you like once we're back in the Office.
- **Defeat Wail:** ... The escape apparatus worked... Hah, can't believe I've gotten this soft... Guess age finally caught up with us... my old friend... and I both.
