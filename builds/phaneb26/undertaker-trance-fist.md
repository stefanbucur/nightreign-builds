# Undertaker (phaneb26): Trance Light Chains / Survivability, Paired Fists

> Paired-fist variant of [undertaker-trance.md](undertaker-trance.md). Run 2026-11-26 with `scripts/undertaker_successive.py --db phaneb26-relicdb.json --weapon fist`. The model is the same as Matt's [fist variant](../undertaker-successive-fist.md): fist coverage 0.5 and starting hammer 0.2, no stat swap. Every loadout must carry rally and a **Fists Dormant Power**, scored neutral.
>
> Fists Dormant Powers you own: 5, all deep.

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Undertaker's Goblet | **63.4** | 23.1 | 41.8 | 3.5 | −5.0 |
| Undertaker's Chalice (normal colors unverified) | 61.5 | 21.6 | 48.9 | 0.0 | −9.0 |
| Sealed Undertaker's Urn (colors unverified) | 61.3 | 13.6 | 49.7 | 3.0 | −5.0 |
| Forgotten Undertaker's Goblet (colors unverified) | 59.6 | 23.1 | 38.0 | 3.5 | −5.0 |
| Sealed Undertaker's Urn (Fextralife colors) | 59.2 | 12.6 | 45.6 | 6.0 | −5.0 |
| Decrepit Undertaker's Goblet (colors unverified) | 58.9 | 17.8 | 48.1 | 3.0 | −10.0 |
| Soot-Covered Undertaker's Urn | 56.7 | 14.8 | 44.9 | 6.0 | −9.0 |
| Sacred Erdtree Grail | 56.3 | 16.3 | 35.0 | 9.0 | −4.0 |
| Giant's Cradle Grail | 52.3 | 5.4 | 49.9 | 6.0 | −9.0 |
| Undertaker's Urn | 51.5 | 12.9 | 44.1 | 6.0 | −11.5 |
| Scadutree Grail | 49.7 | 14.6 | 50.6 | 0.5 | −16.0 |

Fists cost about 5 points against the hammer (63.4 vs 68.2), mostly because a deep slot goes to the Dormant Power. Conveniently, your best Fists Dormant Power (**R00290**) is also a rally +1.

## Best: Undertaker's Goblet (Normal R Y Y / Deep R Y Y), colors agreed

**Score 63.4:** damage 23.1, sustain 41.8, utility 3.5, penalties −5.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00710** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Max HP Up with 3+ Medium Shields Equipped; Attack power increased for each Night Invader defeated |
| Normal Y | **R00353** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Attack power up when facing frostbite-afflicted enemy; Ultimate Art Auto Charge +2 |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep Y | **R00290** Deep Grand Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Poison Buildup When Below Max HP)*; Dormant Power Helps Discover Fists; Improved Death Blight Resistance +1 |
| Deep Y | **R00483** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies; Slowly restore HP for self and nearby allies when HP is low; Physical Attack Up +2 |

- **Damage:** Night Invader (+20%) × Physical Attack Up +4 (+10.5%) × Physical Attack Up +2 (+5%) × chain-finisher (~+9.6%), plus a small frostbite bonus ≈ +54%. That's the highest damage of any Trance loadout you own.
- **Sustain:** rally +1 (R00290), max HP +10%, Great Church max HP, low-HP team regen, magic negation, and Flask Also Heals Allies.
- **Utility:** Ultimate Art Auto Charge +2 (more Hex).
- **Curses: 2.**
  - `Reduced Intelligence and Dexterity` is mild: Dex scaling on fists is a small loss.
  - `Poison Buildup When Below Max HP`.
- **Dormant Powers: Fists (R00290)**, the only one. **Flags:** none.
- R00386's incantation-assist effect is scored 0 here. With a seal and a buff incantation it adds ~+7%; see [undertaker-incant.md](undertaker-incant.md).
- The `[Ironeye]` tag on R00483 is wasted.

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y), normal colors unverified

**Score 61.5:** damage 21.6, sustain 48.9, utility 0.0, penalties −9.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00242** Grand Tranquil Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Strength +2; Faith +2 |
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Max HP Up with 3+ Medium Shields Equipped; Attack power increased for each Night Invader defeated |
| Normal W | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R00457** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self; HP restored when using medicinal boluses, etc. +1; Flask Also Heals Allies |
| Deep G | **R00767** Deep Polished Tranquil Scene | Physical Attack Up +3 *(curse: Continuous HP Loss)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |
| Deep Y | **R00290** Deep Grand Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Poison Buildup When Below Max HP)*; Dormant Power Helps Discover Fists; Improved Death Blight Resistance +1 |

- **Damage:** Night Invader × Physical Attack Up +3 × chain-finisher, plus Strength +2.
- **Sustain:** rally +1, max HP, regen, +1 physical negation, bolus heal, and Flask Also Heals Allies.
- **Curses: 3:** `Continuous HP Loss`, `Reduced Intelligence and Dexterity`, `Poison Buildup When Below Max HP`.
- **Dormant Powers: Fists (R00290).** **Flags:** none.
- The `[Scholar]` tag on R00457 is wasted.

**Loop:** start on the hammer until fists drop, then run the same Trance, chain and rally rhythm. Paired fist strings are long, so the chain-finisher buff stays up. Fists reach less far than hammers, so use Hex to close gaps.

**Trade-offs:** you get the most damage of any Trance build, at the cost of the least sustain (rally +1 rather than +2). None of your fist-specific relics make the cut (`Improved Fist Attack Power`, `3+ Fists`, `HP Restoration upon Fist Attacks`).
