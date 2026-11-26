# Undertaker (phaneb26): Incantation-Buff Hammer

> Run 2026-11-26 with `scripts/undertaker_successive.py --db phaneb26-relicdb.json --archetype incant --weapon hammer`. Everything matches the [Trance build](undertaker-trance.md) except the overrides below.
>
> **Build:** a hammer in one hand and a sacred seal in the other. Cast a self-buff incantation (Golden Vow, Flame, Grant Me Strength, …), and the `[Undertaker]` incantation-assist effect adds +15% physical damage for 60 s. On top of that sit the usual Trance chains, Hex and rally. Single hammer only, since the seal takes the off-hand.
>
> | Model input (differs from Trance) | Value | Note |
> |---|---|---|
> | `[Undertaker] Physical attacks boosted while assist effect from incantation is active for self` | +15% × 0.6 availability × 0.75 uptime = **6.75%** | +15% / 60 s per [eldenring.wiki.gg Nightreign:Undertaker](https://eldenring.wiki.gg/wiki/Nightreign:Undertaker); wiki.gg's Effects page says +20% (conflict, **unverified**). Availability (a seal and a buff incantation have to drop) and uptime are guesses. Copies assumed not to stack (**unverified**). Guides say any self-buff incantation counts ([mobalytics](https://mobalytics.gg/elden-ring-nightreign/guides/undertaker-character-overview)) |
> | Faith +1/+2/+3 | 1.5 / 2.5 / 3.5 points | Guess: buffs scale with Faith |
> | Mind +1/+2/+3 | 0.5 / 0.8 / 1 points (utility) | Guess: FP for casts |
> | `[Undertaker] Improved Mind and Faith, Reduced Strength` | −3 (Trance: −8) | Str −15 still hurts the hammer |
> | `Extended Spell Duration` | 3 points (hand-weighted) | +100% spell duration ([wiki.gg Nightreign:Effects](https://eldenring.wiki.gg/wiki/Nightreign:Effects)). **You own none** |
> | Sacred Seals Dormant Power | 0 (on-build) | You own one: R00237 (deep Yellow; HP restored when using medicinal boluses, etc. +1; Improved Dragon Communion Incantations) |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Undertaker's Chalice (normal colors unverified) | **70.5** | 26.6 | 52.5 | 0.0 | −8.5 |
| Forgotten Undertaker's Goblet (colors unverified) | **70.4** | 27.3 | 44.1 | 3.5 | −4.5 |
| Decrepit Undertaker's Goblet (colors unverified) | 68.2 | 16.8 | 52.9 | 3.0 | −4.5 |
| Sealed Undertaker's Urn (colors unverified) | 67.6 | 14.6 | 56.7 | 3.3 | −7.0 |
| Undertaker's Goblet | 67.4 | 20.1 | 49.0 | 3.8 | −5.5 |
| Sealed Undertaker's Urn (Fextralife colors) | 65.3 | 13.6 | 52.4 | 6.3 | −7.0 |
| Soot-Covered Undertaker's Urn | 65.3 | 13.8 | 52.2 | 6.3 | −7.0 |
| Scadutree Grail | 63.4 | 13.8 | 53.6 | 0.5 | −4.5 |
| Undertaker's Urn | 61.0 | 18.0 | 46.5 | 6.0 | −9.5 |
| Giant's Cradle Grail | 60.5 | 8.1 | 53.4 | 3.0 | −4.0 |
| Sacred Erdtree Grail | 58.4 | 30.0 | 29.3 | 3.0 | −4.0 |
| Spirit Shelter Grail | 52.6 | 18.0 | 36.6 | 6.0 | −8.0 |

**This is your highest-scoring Undertaker archetype**, 2.3 points above the best Trance loadout. It needs no extra relics. **R00386** already carries the incantation-assist effect *and* Night Invader, so the Trance loadouts on the Chalice and the Goblets simply gain about 5 points once a seal and a buff incantation turn up in the run. The Mind/Faith swaps (R00176, R00546, R00751) don't make the cut: two of them carry bad curses (`Taking Damage Causes Death Buildup`, `Taking Damage Causes Poison Buildup`) and the third gives up a deep slot for Faith.

## Best: Undertaker's Chalice (Normal G Y W / Deep B G Y), normal colors unverified

**Score 70.5:** damage 26.6, sustain 52.5, utility 0.0, penalties −8.5. These are the same six relics as the Chalice in the [Trance build](undertaker-trance.md) (65.6 there).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00242** Grand Tranquil Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Strength +2; Faith +2 |
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Max HP Up with 3+ Medium Shields Equipped; Attack power increased for each Night Invader defeated |
| Normal W | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R00235** Deep Delicate Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep G | **R00767** Deep Polished Tranquil Scene | Physical Attack Up +3 *(curse: Continuous HP Loss)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |
| Deep Y | **R00548** Deep Grand Luminous Scene | Flask Also Heals Allies; Poise +3; Improved Sleep Resistance |

- **Damage:** Night Invader (+20%) × chain-finisher (~+9.6%) × Physical Attack Up +3 (+6%) × incantation-assist (~+6.75%), plus Strength +2 and Faith +2 ≈ +50%.
- **Sustain:** rally +2 (R00235), max HP +10%, continuous regen, low-HP team regen, +1 physical negation, Poise +3, and Flask Also Heals Allies.
- **Curses: 3.**
  - `Poison Buildup When Below Max HP`.
  - `Continuous HP Loss` (−4): a steady drain that rally and regen offset.
  - `Reduced Intelligence and Dexterity` (near-free).
- **Dormant Powers:** none. **Flags:** none.
- **Chalice normal colors are disputed:** wiki.gg says G Y W, Fextralife R Y Y. Under R Y Y, R00242 and R00565 wouldn't fit, so check in-game.

## Alternative: Forgotten Undertaker's Goblet (Normal Y Y R / Deep B Y W), colors unverified

**Score 70.4:** damage 27.3, sustain 44.1, utility 3.5, penalties −4.5. It has the most damage and the fewest curses, but less sustain.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Max HP Up with 3+ Medium Shields Equipped; Attack power increased for each Night Invader defeated |
| Normal Y | **R00353** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Attack power up when facing frostbite-afflicted enemy; Ultimate Art Auto Charge +2 |
| Normal R | **R00710** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep B | **R00235** Deep Delicate Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep Y | **R00483** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies; Slowly restore HP for self and nearby allies when HP is low; Physical Attack Up +2 |
| Deep W | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Damage:** Night Invader × Physical Attack Up +4 × Physical Attack Up +2 × chain-finisher × incantation-assist ≈ +65%, plus a small frostbite bonus.
- **Sustain:** rally +2, max HP +10%, Great Church max HP, low-HP team regen, magic negation, and Flask Also Heals Allies.
- **Utility:** Ultimate Art Auto Charge +2.
- **Curses: 2:** `Poison Buildup When Below Max HP`, `Reduced Intelligence and Dexterity`.
- **Dormant Powers:** none. **Flags:** none.
- The `[Ironeye]` tag on R00483 is wasted.
- **Colors unverified on both rows.** If wiki.gg's Y Y R / B Y W is wrong, the **Undertaker's Goblet** (67.4, both sources agree on its colors) runs most of these same relics.

**Loop:** buff with the seal before the boss (and again when the 60 s run out), then Trance and light chains, with Hex to close gaps. Rally heals back the hits Trance takes.

**Trade-offs:**
- Everything depends on the run supplying a seal and a self-buff incantation. Without them this is simply the Trance build, scoring about 65.6.
- Buffing costs time and FP mid-fight.
- An Extended Spell Duration relic, which you don't own yet, would double the buff's uptime.
- A Sacred Seals Dormant Power would raise the odds of a seal, but your only one (R00237, deep Yellow) doesn't make the cut.
