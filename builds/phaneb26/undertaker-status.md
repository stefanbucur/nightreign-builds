# Undertaker (phaneb26): Status Hammer

> Run 2026-11-26 with `scripts/undertaker_successive.py --db phaneb26-relicdb.json --archetype status --status frost|poison|bleed --weapon hammer|dual`. Everything matches the [Trance build](undertaker-trance.md) except the overrides below.
>
> **Build:** keep the starting Undertaker's Hammer and give it a status with `Starting armament inflicts X`, which every loadout must carry. Fast Trance chains build the status, and `Attack power up when facing X-afflicted enemy` pays off while the target is afflicted. Guides do suggest Undertaker for status (fast chains) ([Lootbar](https://www.lootbar.com/blog/en/strongest-undertaker-builds-in-elden-ring-nightreign.html), [mobalytics](https://mobalytics.gg/elden-ring-nightreign/builds/undertaker-general-build)), but it's a niche: the meta is a plain Str/Faith hammer.
>
> | Model input (differs from Trance) | Value | Note |
> |---|---|---|
> | Starting hammer's share of damage | 0.6 single, 0.4 dual | Guess. The status only rides on the starting hammer |
> | `Starting armament inflicts X` cost | −15% damage on the starting weapon | [wiki.gg Nightreign:Effects](https://eldenring.wiki.gg/wiki/Nightreign:Effects): 35 buildup for frost and poison, 25 for blood loss |
> | Status's own value (proc damage, debuff) | frost 10%, poison 4%, bleed 10% of total damage at full share | **Guesses (unverified).** Base-game frostbite: max-HP burst and +20% damage taken; Nightreign numbers unconfirmed |
> | Afflicted uptime | frost 0.4, poison 0.6 | Guess |
> | `Attack power up when facing X-afflicted enemy` base/+1/+2 | 10 / 16 / 20% × uptime | Sizes from wiki.gg Nightreign:Effects. Highest tier only (CLAUDE.md, **unverified**). No such effect exists for blood loss |
> | `Status Ailment Gauges Slowly Increase Attack Power`, `Poison & Rot in Vicinity Increases Attack Power` (poison) | 3% | Guess |
>
> Status relics you own: frost ×4, poison ×5, blood loss ×9 (all standard). Sleep, madness and rot have no `Starting armament inflicts` relic in your inventory.

## Results

Best vessel per status (single hammer). With dual hammers, frost and bleed pick the same relics and score 0.1–0.2 lower; poison's best dual vessel is the Decrepit Goblet (57.7):

| Status | Best vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|---|
| **Frost** | Sealed Undertaker's Urn (colors unverified) | **65.9** | 8.2 | 61.4 | 3.3 | −7.0 |
| Frost | Sealed Undertaker's Urn (Fextralife colors) | 63.2 | 13.1 | 56.8 | 0.3 | −7.0 |
| **Bleed** | Forgotten Undertaker's Goblet (colors unverified) | **63.7** | 17.6 | 44.1 | 6.5 | −4.5 |
| Bleed | Sealed Undertaker's Urn (colors unverified) | 62.8 | 9.7 | 56.7 | 3.3 | −7.0 |
| **Poison** | Soot-Covered Undertaker's Urn | **58.1** | 17.2 | 46.4 | 0.0 | −5.5 |

**Status is your weakest archetype.** Even the best (frost, 65.9) sits below a plain Trance hammer (68.2) and the incantation build (70.5). The `Starting armament inflicts` relic costs a normal slot and 15% damage on the starting hammer. Meanwhile your best rally and Physical Attack Up relics are already in every loadout, so the status can't buy much. Frost wins because **R00662** Dark Night of the Miasma also carries physical negation. Poison is held back because its `Attack power up when facing poison` copies mostly sit on deep relics whose curses hurt.

## Best: Frost on the Sealed Undertaker's Urn (Normal G B B / Deep Y R R), normal colors unverified

**Score 65.9:** damage 8.2, sustain 61.4, utility 3.3, penalties −7.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00662** Dark Night of the Miasma | Frostbite in Vicinity Conceals Self; Starting armament inflicts frost; Improved Physical Damage Negation |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00359** Grand Drizzly Scene | Vigor +3; Strength +3; Character Skill Cooldown Reduction +1 |
| Deep Y | **R00548** Deep Grand Luminous Scene | Flask Also Heals Allies; Poise +3; Improved Sleep Resistance |
| Deep R | **R00515** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Improved Damage Negation at Low HP; Increased Maximum FP *(curse: Reduced Intelligence and Dexterity)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Damage:** Night Invader isn't in this loadout: your three Night Invader relics are Red or Yellow, and this vessel's normal slots are G B B. The damage comes from Physical Attack Up +4, Strength +3, and frostbite procs on the starting hammer, against the −15% inflict cost on that hammer.
- **Sustain:** rally +2 (R00515), base physical negation (R00662), max HP +10% with Vigor +3 and Great Church max HP, continuous regen, low-HP team regen, negation at low HP, magic negation, Poise +3, and Flask Also Heals Allies.
- **Utility:** Character Skill Cooldown Reduction +1.
- **Curses: 3.**
  - `Reduced Faith and Strength` (−5, Str A).
  - `Reduced Intelligence and Dexterity` twice (near-free, listed as a duplicate).
- **Dormant Powers:** none. **Flags:** none.
- None of your `Attack power up when facing frostbite-afflicted enemy` relics (21 owned) make the cut. Under this model, their uptime-discounted value loses to sustain.

## Alternative: Bleed on the Forgotten Undertaker's Goblet (Normal Y Y R / Deep B Y W), colors unverified

**Score 63.7:** damage 17.6, sustain 44.1, utility 6.5, penalties −4.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00632** Polished Luminous Scene | Starting armament inflicts blood loss; Character Skill Cooldown Reduction +3 |
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Max HP Up with 3+ Medium Shields Equipped; Attack power increased for each Night Invader defeated |
| Normal R | **R00710** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep B | **R00235** Deep Delicate Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep Y | **R00483** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies; Slowly restore HP for self and nearby allies when HP is low; Physical Attack Up +2 |
| Deep W | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Damage:** Night Invader × Physical Attack Up +4 × Physical Attack Up +2, plus blood-loss procs on the starting hammer.
- **Sustain:** rally +2, max HP, Great Church max HP, low-HP team regen, magic negation, and Flask Also Heals Allies.
- **Utility:** Character Skill Cooldown Reduction +3 (R00632).
- **Curses: 2:** `Poison Buildup When Below Max HP`, `Reduced Intelligence and Dexterity`.
- **Dormant Powers:** none. **Flags:** none.
- R00386's incantation-assist effect is scored 0 here. The `[Ironeye]` tag on R00483 is wasted.

## Poison, for reference: Soot-Covered Undertaker's Urn (Normal R R B / Deep R R B), colors agreed

**Score 58.1:** damage 17.2, sustain 46.4, utility 0.0, penalties −5.5. This is the only status pick on a vessel both sources agree on.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00725** Polished Burning Scene | Improved Dragon Communion Incantations; Starting armament inflicts poison |
| Normal R | **R00631** Grand Burning Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Attack power increased for each Night Invader defeated; Increased rune acquisition for self and allies |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00397** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Attack power up when facing poison-afflicted enemy +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep B | **R00457** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self; HP restored when using medicinal boluses, etc. +1; Flask Also Heals Allies |

- **Curses: 3:** `Reduced Rune Acquisition`, `Poison Buildup When Below Max HP` (ironic on a poison build), `Reduced Intelligence and Dexterity`.
- R00397 pairs rally +1 with `Attack power up when facing poison-afflicted enemy +2`. R00725's Dragon Communion and R00631's `[Revenant]` effects are wasted, and R00457's `[Scholar]` effect too.

**Loop:** stay on the starting hammer all run, since a dropped hammer loses the status. Trance chains build frost or bleed quickly. Rally and the deep sustain carry you through.

**Trade-offs:**
- You're locked to the starting hammer, so Marika's Hammer and other upgrades are off the table.
- The inflict relic's −15% damage is certain, while the status payoff is guessed.
- Under this model you're better off on the [Trance](undertaker-trance.md) or [incantation](undertaker-incant.md) build. Pick status mainly for a Nightlord weak to frost or bleed.
