# Limbus Company — 6. Noc Walpurgii — deploymenty misji

Dla każdego etapu: fale przeciwników, a pod nimi pełne karty (statystyki, opis, umiejętności z mocami monet, pasywki; Anomalie z częściami). Dane celowo powtarzają się między etapami. „poz.” = poziom jednostki w etapie; „(wsparcie)” = jednostka towarzysząca; „×N” = liczba sztuk. Wartości bazowe z StaticData. Walki z Anomaliami bez przypisanego etapu (lochy) → sekcja „Spotkania z Anomalią”.

## Część: Część `wp6`

### Etap 5-66

- **Fala 1:** The Knight of Despair ×1 (poz. 55); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie)

#### The Knight of Despair

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 3 · maks. 4    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr           | Wartość                           |
| ------------------ | --------------------------------- |
| Poziom             | —                                 |
| HP                 | 783 (+27 za poziom)               |
| Szybkość           | 2–4                               |
| Progi oszołomienia | 90% / 10%                         |
| Odporności         | Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Part

##### Umiejętność: Cascading Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      3 |    1 |

##### Umiejętność: Sharp Teardrops

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      3 |    1 |

##### Umiejętność: River of Despairing Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      5 |    1 |

##### Umiejętność: Shared Sorrow, Dulled

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +11 |      1 |    1 |

##### Umiejętność: Violent Cascade of Hollow Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arcana: Tear and Pierce

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **The Knight of Despair** — Takes -50% damage from [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] (rounded down)
If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect (does not consume Count either)
- **River of Helpless Tears** — Turn Start: if none of the swords on the field have [Helpless Tears], apply [Helpless Tears] to 1 random sword (once per turn; does not activate if a sword has [Helpless Tears])
- **Shared Sorrow** — When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn
Summon a Forgotten Knight's Sword next turn
- **Weathered Knight** — Every time a sword pierces this unit, gain 1 [Crumbled Pride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100
At 3 [Crumbled Pride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [Weathered Knight]
- **Hollow Pride** — Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [Cold, Black Tears], uses an AoE Skill next turn
Turn End after getting Staggered for the first time: if all Sinners have [Cold, Black Tears], gain [Blessing of Despair] next turn
- **One Last Justice** — When this unit is hit by ARCANA SLAVE while it has [Weathered Knight]: does not lose HP below 5%, and kills itself at Turn End

#### Sword of a Forgotten Knight

*Wystąpienia: ×3 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 42 (+1,45 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                           |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                 |
| HP         | 42 (+1,45 za poziom)                                                                                                              |
| Szybkość   | 1–3                                                                                                                               |
| Odporności | Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          3 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

### Etap 5-67

- **Fala 1:** The Knight of Despair ×1 (poz. 55); Heart-breaking Sword ×1 (poz. 55) (wsparcie); Heart-tearing Sword ×1 (poz. 55) (wsparcie); Heart-piercing Sword ×1 (poz. 55) (wsparcie)

#### The Knight of Despair

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 4 · maks. 4    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr           | Wartość                           |
| ------------------ | --------------------------------- |
| Poziom             | —                                 |
| HP                 | 783 (+27 za poziom)               |
| Szybkość           | 2–4                               |
| Progi oszołomienia | 90% / 10%                         |
| Odporności         | Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Part

##### Umiejętność: Cascading Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      3 |    1 |

##### Umiejętność: Sharp Teardrops

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      3 |    1 |

##### Umiejętność: River of Despairing Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      5 |    1 |

##### Umiejętność: Shared Sorrow, Dulled

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +11 |      1 |    1 |

##### Umiejętność: Violent Cascade of Hollow Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arcana: Tear and Pierce

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **The Knight of Despair** — Takes -50% damage from [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] (rounded down)
If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect (does not consume Count either)
- **River of Helpless Tears** — Turn Start: if none of the swords on the field have [Helpless Tears], apply [Helpless Tears] to 1 random sword (once per turn; does not activate if a sword has [Helpless Tears])
- **Shared Sorrow** — When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn
Summon Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword next turn
- **Weathered Knight** — Every time a sword pierces this unit, gain 1 [Crumbled Pride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100
At 3 [Crumbled Pride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [Weathered Knight]
- **Hollow Pride** — Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [Cold, Black Tears], uses an AoE Skill next turn
Turn End after getting Staggered for the first time: if all Sinners have [Cold, Black Tears], gain [Blessing of Despair] next turn
- **One Last Justice** — When this unit is hit by ARCANA SLAVE while it has [Weathered Knight] and is at less than 600 HP: does not lose HP below 5%, and kills itself at Turn End

#### Heart-breaking Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×0,1; Pierce ×0,1; Blunt ×2; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

#### Heart-tearing Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×2; Pierce ×0,1; Blunt ×0,1; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

#### Heart-piercing Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×0,1; Pierce ×2; Blunt ×0,1; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

### Etap 5-68

- **Fala 1:** The Knight of Despair ×1 (poz. 55); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie); Sword of a Forgotten Knight ×1 (poz. 55) (wsparcie)

#### The Knight of Despair

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 3 · maks. 4    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr           | Wartość                           |
| ------------------ | --------------------------------- |
| Poziom             | —                                 |
| HP                 | 783 (+27 za poziom)               |
| Szybkość           | 2–4                               |
| Progi oszołomienia | 90% / 10%                         |
| Odporności         | Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Part

##### Umiejętność: Cascading Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      3 |    1 |

##### Umiejętność: Sharp Teardrops

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      3 |    1 |

##### Umiejętność: River of Despairing Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      5 |    1 |

##### Umiejętność: Shared Sorrow, Dulled

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +11 |      1 |    1 |

##### Umiejętność: Violent Cascade of Hollow Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arcana: Tear and Pierce

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **The Knight of Despair** — Takes -50% damage from [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] (rounded down)
If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect (does not consume Count either)
- **River of Helpless Tears** — Turn Start: if none of the swords on the field have [Helpless Tears], apply [Helpless Tears] to 1 random sword (once per turn; does not activate if a sword has [Helpless Tears])
- **Shared Sorrow** — When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn
Summon a Forgotten Knight's Sword next turn
- **Weathered Knight** — Every time a sword pierces this unit, gain 1 [Crumbled Pride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100
At 3 [Crumbled Pride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [Weathered Knight]
- **Hollow Pride** — Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [Cold, Black Tears], uses an AoE Skill next turn
Turn End after getting Staggered for the first time: if all Sinners have [Cold, Black Tears], gain [Blessing of Despair] next turn
- **One Last Justice** — When this unit is hit by ARCANA SLAVE while it has [Weathered Knight]: does not lose HP below 5%, and kills itself at Turn End

#### Sword of a Forgotten Knight

*Wystąpienia: ×3 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 42 (+1,45 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                           |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                 |
| HP         | 42 (+1,45 za poziom)                                                                                                              |
| Szybkość   | 1–3                                                                                                                               |
| Odporności | Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          3 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

### Etap 5-69

- **Fala 1:** The Knight of Despair ×1 (poz. 55); Heart-breaking Sword ×1 (poz. 55) (wsparcie); Heart-tearing Sword ×1 (poz. 55) (wsparcie); Heart-piercing Sword ×1 (poz. 55) (wsparcie)

#### The Knight of Despair

*Wystąpienia: ×1 (poz. 55).*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 783 (+27 za poziom)   |
| Sloty akcji | start: 4 · maks. 4    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr           | Wartość                           |
| ------------------ | --------------------------------- |
| Poziom             | —                                 |
| HP                 | 783 (+27 za poziom)               |
| Szybkość           | 2–4                               |
| Progi oszołomienia | 90% / 10%                         |
| Odporności         | Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Part

##### Umiejętność: Cascading Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      3 |    1 |

##### Umiejętność: Sharp Teardrops

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      3 |    1 |

##### Umiejętność: River of Despairing Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +3 |      5 |    1 |

##### Umiejętność: Shared Sorrow, Dulled

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +11 |      1 |    1 |

##### Umiejętność: Violent Cascade of Hollow Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          6 |        +10 |      1 |   10 |

##### Umiejętność: Arcana: Tear and Pierce

| Poz. | Grzech | Typ            | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | -------------- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | obrona: kontra |          4 |         +4 |      5 |   10 |

**Pasywki:**

- **The Knight of Despair** — Takes -50% damage from [Burn], [Bleed], [Tremor], [Rupture], and [Sinking] (rounded down)
If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect (does not consume Count either)
- **River of Helpless Tears** — Turn Start: if none of the swords on the field have [Helpless Tears], apply [Helpless Tears] to 1 random sword (once per turn; does not activate if a sword has [Helpless Tears])
- **Shared Sorrow** — When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn
Summon Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword next turn
- **Weathered Knight** — Every time a sword pierces this unit, gain 1 [Crumbled Pride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100
At 3 [Crumbled Pride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [Weathered Knight]
- **Hollow Pride** — Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [Cold, Black Tears], uses an AoE Skill next turn
Turn End after getting Staggered for the first time: if all Sinners have [Cold, Black Tears], gain [Blessing of Despair] next turn
- **One Last Justice** — When this unit is hit by ARCANA SLAVE while it has [Weathered Knight] and is at less than 600 HP: does not lose HP below 5%, and kills itself at Turn End

#### Heart-breaking Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×0,1; Pierce ×0,1; Blunt ×2; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Blunt |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

#### Heart-tearing Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×2; Pierce ×0,1; Blunt ×0,1; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ   | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ----- | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Slash |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP

#### Heart-piercing Sword

*Wystąpienia: ×1 (poz. 55) · też jako wsparcie.*

| Parametr    | Wartość               |
| ----------- | --------------------- |
| Poziom      | —                     |
| HP          | 63 (+2,17 za poziom)  |
| Sloty akcji | start: 1 · maks. 2    |
| Odporności  | wszystkie ×1 (Normal) |

*Opis:* Enemy Unit

**Części (anatomia):**

##### Body

| Parametr   | Wartość                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Poziom     | —                                                                                                                                                                    |
| HP         | 63 (+2,17 za poziom)                                                                                                                                                 |
| Szybkość   | 1–3                                                                                                                                                                  |
| Odporności | Slash ×0,1; Pierce ×2; Blunt ×0,1; Wrath ×0,8; Lust ×0,8; Sloth ×0,8; Glut. ×0,8; Gloom ×1,1; Pride ×1,5 (Weak); Envy ×1,5 (Weak); Mad. ×2 (Fatal); Angst ×2 (Fatal) |

*Opis:* KoD Sword Part

##### Umiejętność: Faded Faith

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +4 |      2 |    1 |

##### Umiejętność: Weathered Pride

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          4 |         +5 |      2 |    1 |

##### Umiejętność: Endless Despair

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |         +5 |      2 |    1 |

##### Umiejętność: Sword Sharpened with Tears

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          5 |        +10 |      1 |    1 |

##### Umiejętność: Sword Laced with Grief

| Poz. | Grzech | Typ    | Moc bazowa | Moc monety | Monety | Cele |
| ---: | ------ | ------ | ---------: | ---------: | -----: | ---: |
|    1 | Gloom  | Pierce |          8 |         +8 |      1 |    1 |

**Pasywki:**

- **Despair-piercing Sword** — If a sword with [Helpless Tears] reaches 0 HP, it stabs the Knight of Despair; then, transfers its Fatal Resistance value to 1 other random Sword next turn
- **Sword of a Forgotten Knight** — If this unit hits with a Cracked [Unbreakable Coin], it does not activate the target's [Sinking] effect
- **The Sword Points Toward Those Who Could Not be Protected** — If there is an enemy with [Chanting - Arcana Slave], prioritizes that unit
- **Respite** — This unit's HP does not drop below 1 when it does not have [Helpless Tears]
Turn End: if this unit's HP drops to 1 when it does not have [Helpless Tears], heals back to full HP
