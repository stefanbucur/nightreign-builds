# Undertaker (phaneb26): Trance Light Chains / Survivability, Twinblade

> Twinblade variant of [undertaker-trance.md](undertaker-trance.md). Run 2026-11-26 with `scripts/undertaker_successive.py --db phaneb26-relicdb.json --weapon twinblade`. The model is the same as Matt's [twinblade variant](../undertaker-successive-twinblade.md): twinblade coverage 0.5 and starting hammer 0.2; Dex swap +12% on twinblade hits (guess) for −3.2 in stat costs. Every loadout must carry rally and a **Twinblades Dormant Power**, scored neutral.
>
> Twinblades Dormant Powers you own: 5 deep, 1 standard.

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Decrepit Undertaker's Goblet (colors unverified) | **68.7** | 11.0 | 63.2 | 3.0 | −8.5 |
| Soot-Covered Undertaker's Urn | **66.1** | 13.8 | 63.9 | 0.0 | −11.5 |
| Scadutree Grail | 65.6 | 13.8 | 61.3 | 0.5 | −10.0 |
| Sealed Undertaker's Urn (colors unverified) | 63.7 | 5.0 | 64.4 | 3.3 | −9.0 |
| Forgotten Undertaker's Goblet (colors unverified) | 63.7 | 16.3 | 50.8 | 3.5 | −7.0 |
| Sealed Undertaker's Urn (Fextralife colors) | 62.3 | 12.6 | 55.7 | 0.0 | −6.0 |
| Undertaker's Goblet | 58.0 | 12.9 | 47.6 | 0.5 | −3.0 |
| Undertaker's Urn | 53.4 | 11.9 | 42.5 | 0.0 | −1.0 |
| Undertaker's Chalice | 48.0 | 8.0 | 47.0 | 0.0 | −7.0 |

**Twinblade scores about the same as the hammer here (68.7 vs 68.2), unlike in Matt's inventory.** The reason is **R00411**. It's your best Hex→Trance relic, and it also carries `Improved Physical Damage Negation +2` and a **Twinblades** Dormant Power. In a hammer build that Dormant Power counts against the loadout (−8), but here it's the required one. So the twinblade variant gets Hex→Trance and +2 physical negation for free. The Dex swap doesn't make the cut on any vessel.

## Best: Decrepit Undertaker's Goblet (Normal R B B / Deep R B B), colors unverified

**Score 68.7:** damage 11.0, sustain 63.2, utility 3.0, penalties −8.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00631** Grand Burning Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Attack power increased for each Night Invader defeated; Increased rune acquisition for self and allies |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00359** Grand Drizzly Scene | Vigor +3; Strength +3; Character Skill Cooldown Reduction +1 |
| Deep R | **R00411** Deep Grand Burning Scene | [Undertaker] Executing Art readies Character Skill; Dormant Power Helps Discover Twinblades; Improved Physical Damage Negation +2 *(curse: Near Death Reduces Max HP)* |
| Deep B | **R00216** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Fire Damage Negation +1 *(curse: Reduced Faith and Strength)* |
| Deep B | **R00791** Deep Polished Drizzly Scene | HP Restoration upon Twinblade Attacks; Improved Damage Negation at Low HP |

- **Damage:** Night Invader (+20%) and Strength +3. There's no Physical Attack Up, because both deep Blue slots go to sustain.
- **Sustain:** rally +2 (R00216), Improved Physical Damage Negation +2, Fire Damage Negation +1, max HP +10% and Vigor +3, continuous regen, low-HP team regen, negation at low HP, HP Restoration upon Twinblade Attacks, and an extra Trance after every Hex (R00411).
- **Curses: 3.**
  - `Near Death Reduces Max HP` (mild).
  - `Reduced Damage Negation for Flask Usages`: drink between enemy strings.
  - `Reduced Faith and Strength` (−3 here: twinblades scale less on Str).
- **Dormant Powers: Twinblades (R00411)**, the only one. **Flags:** none.

## Alternative: Soot-Covered Undertaker's Urn (Normal R R B / Deep R R B), colors agreed

**Score 66.1:** damage 13.8, sustain 63.9, utility 0.0, penalties −11.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00631** Grand Burning Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Attack power increased for each Night Invader defeated; Increased rune acquisition for self and allies |
| Normal R | **R00705** Grand Burning Scene | HP Restoration upon Twinblade Attacks; Vigor +3; Fire Attack Power Up |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00411** Deep Grand Burning Scene | [Undertaker] Executing Art readies Character Skill; Dormant Power Helps Discover Twinblades; Improved Physical Damage Negation +2 *(curse: Near Death Reduces Max HP)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep B | **R00216** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Fire Damage Negation +1 *(curse: Reduced Faith and Strength)* |

- **Damage:** Night Invader × Physical Attack Up +4, plus a little fire from R00705 on fire-infused hits (scored 0).
- **Sustain:** the highest of any vessel here. Rally +2, +2 physical and +1 fire negation, magic negation, max HP with Vigor +3, Great Church max HP, regen, twinblade heals, and Hex→Trance.
- **Curses: 4:** `Near Death Reduces Max HP`, `Reduced Intelligence and Dexterity`, `Reduced Damage Negation for Flask Usages`, `Reduced Faith and Strength`.
- **Dormant Powers: Twinblades (R00411).** **Flags:** none.

**Loop:** play the hammer loop until a twinblade drops (the Dormant Power raises the odds), then switch. Twinblade light strings are long and sweep wide, so they keep Trance chains landing. Hex puts you straight back into Trance through R00411.

**Trade-offs:** almost all of the score is sustain. Damage is the lowest of your Trance builds until a twinblade drops, and you're a hammer Undertaker without Physical Attack Up until then (on the Decrepit pick).
