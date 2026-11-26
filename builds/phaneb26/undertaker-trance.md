# Undertaker (phaneb26): Trance Light Chains / Survivability

> Run 2026-11-26 with `scripts/undertaker_successive.py --db phaneb26-relicdb.json --weapon hammer|dual`, the default `trance` archetype. It uses the same weights, coverage and fight model as Matt's [undertaker-successive.md](../undertaker-successive.md); read that file for the full model table. The inventory is `phaneb26-relicdb.json` (802 active relics).
>
> **What's different from Matt's build:** you don't own **Glass Necklace**, the only relic with `Successive Attacks Boost Attack Power`, so nothing is locked in and every vessel is searched. The loop is the meta Str/Faith hammer loop:
> - Trance (30% negation, hyperarmor) and light-chain finishers
> - Hex to close distance and trigger the Art attack buff
> - rally to heal back whatever Trance tanks
>
> Every loadout must carry rally.
>
> Variants: [twinblade](undertaker-trance-twinblade.md), [curved sword](undertaker-trance-curved.md) (no valid loadout), [fist](undertaker-trance-fist.md). Related archetypes: [incantation-buff hammer](undertaker-incant.md), [status hammer](undertaker-status.md). Character reference: [characters/undertaker.md](../../characters/undertaker.md).

## Results

Best loadout per vessel (single hammer). All of them carry rally.

| Vessel | Total | Damage | Sustain | Utility | Penalties | Slot colors |
|---|---|---|---|---|---|---|
| Decrepit Undertaker's Goblet | **68.2** | 16.8 | 52.9 | 3.0 | −4.5 | normal **unverified** (wiki.gg R B B, Fextralife G B B) |
| Sealed Undertaker's Urn | 66.6 | 13.6 | 56.7 | 3.3 | −7.0 | normal **unverified** (wiki.gg G B B, Fextralife G G B) |
| Forgotten Undertaker's Goblet | 66.2 | 23.1 | 44.1 | 3.5 | −4.5 | **unverified** |
| Undertaker's Chalice | 65.6 | 21.6 | 52.5 | 0.0 | −8.5 | normal **unverified** (Fextralife R Y Y) |
| Soot-Covered Undertaker's Urn | **65.3** | 13.8 | 52.2 | 6.3 | −7.0 | sources agree |
| Sealed Undertaker's Urn (Fextralife colors) | 64.3 | 12.6 | 52.4 | 6.3 | −7.0 | |
| Undertaker's Goblet | 63.6 | 16.3 | 49.0 | 3.8 | −5.5 | sources agree |
| Scadutree Grail | 63.4 | 13.8 | 53.6 | 0.5 | −4.5 | sources agree |
| Giant's Cradle Grail | 60.4 | 5.0 | 53.4 | 6.0 | −4.0 | sources agree |
| Undertaker's Urn | 60.0 | 17.0 | 46.5 | 6.0 | −9.5 | sources agree (starter) |
| Sacred Erdtree Grail | 53.9 | 25.6 | 29.3 | 3.0 | −4.0 | |
| Spirit Shelter Grail | 51.6 | 17.0 | 36.6 | 6.0 | −8.0 | |

**Dual hammers:** every score and every loadout is identical. The stance-breaking and `3+ Hammers` effects they reward don't make the cut from your relics.

**Compared with Matt's build:** his best is 76.0 on the Sealed Urn. You're about 8 points lower for three reasons:
- no Glass Necklace (Art buff + Successive Attacks + Auto Charge +3 on one relic)
- your only Hex→Trance relics carry nothing else useful
- your best rally relics carry Str-cutting or poison curses

The top four vessels are within 3 points of each other, and all four have slot colors the sources disagree on. **Check the Decrepit Goblet's colors on the Relic Rites screen before using the top pick.** If it really is G B B, use the Soot-Covered Urn, whose colors both sources agree on.

## Best: Decrepit Undertaker's Goblet (Normal R B B / Deep R B B), colors unverified

**Score 68.2:** damage 16.8, sustain 52.9, utility 3.0, penalties −4.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00631** Grand Burning Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Attack power increased for each Night Invader defeated; Increased rune acquisition for self and allies |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00359** Grand Drizzly Scene | Vigor +3; Strength +3; Character Skill Cooldown Reduction +1 |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep B | **R00235** Deep Delicate Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep B | **R00457** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self; HP restored when using medicinal boluses, etc. +1; Flask Also Heals Allies |

- **Damage:** Night Invader (+20%) × Physical Attack Up +4 (+10.5%), plus Strength +3 ≈ +34%. None of your chain-finisher or Art-buff relics fit these colors (they're all Green or Yellow). R00631's `[Revenant]` tag is wasted on Undertaker.
- **Sustain:** rally +2 (R00235), max HP +10% with Vigor +3 and the Great Church bonus, continuous regen, low-HP team regen, Flask Also Heals Allies, and bolus heal +1.
- **Utility:** Character Skill Cooldown Reduction +1 (more Trance).
- **Curses: 2.**
  - `Reduced Intelligence and Dexterity` is near-free.
  - `Poison Buildup When Below Max HP` builds poison whenever you're hurt. Rally tops you up quickly, so it's bearable.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.

## Alternative: Soot-Covered Undertaker's Urn (Normal R R B / Deep R R B), colors agreed

**Score 65.3:** damage 13.8, sustain 52.2, utility 6.3, penalties −7.0. This is the safest pick, since both sources agree on its colors.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00631** Grand Burning Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Attack power increased for each Night Invader defeated; Increased rune acquisition for self and allies |
| Normal R | **R00338** Grand Burning Scene | [Recluse] Activating Ultimate Art raises Max HP; Character Skill Cooldown Reduction +3; Poise +1 |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00515** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Improved Damage Negation at Low HP; Increased Maximum FP *(curse: Reduced Intelligence and Dexterity)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep B | **R00457** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self; HP restored when using medicinal boluses, etc. +1; Flask Also Heals Allies |

- **Damage:** Night Invader × Physical Attack Up +4 ≈ +33%.
- **Sustain:** rally +2 (R00515), max HP, regen, Flask Also Heals Allies, bolus +1, negation at low HP, and magic negation.
- **Utility:** Character Skill Cooldown Reduction +3 (R00338), the best Trance uptime of any loadout here. R00338's `[Recluse]` tag is wasted.
- **Curses: 3.**
  - `Reduced Faith and Strength` (−5) is the real cost, since Strength is her A stat. R00515 is still your best Red rally +2.
  - `Reduced Intelligence and Dexterity` appears twice (near-free, and listed as a duplicate).
- **Dormant Powers:** none. **Flags:** none.

## Other picks worth knowing

- **Undertaker's Goblet (63.6, colors agreed)** is the only top loadout that runs your Hex→Trance (**R00273**: [Undertaker] Executing Art readies Character Skill; Opaline Hardtear in possession at start of expedition; Poise +3). It also runs the chain-finisher **R00353** and the incantation-assist **R00386**. It plays closest to the meta loop. Its rally is R00515 (Faith/Strength curse).
- **Undertaker's Chalice (65.6)** is the same loadout as the [incantation-buff build](undertaker-incant.md)'s best pick. If you can run a seal, use that file: the same six relics score 70.5 there.

**Loop:** Trance, light chains to the finisher, rally heals the chip damage, and Hex closes gaps and buffs. Without Hex→Trance on the top vessels, wait out the Trance cooldown (14 s, shortened by cooldown reduction) after Hex.

**Trade-offs:** sustain is strong (rally +2, max HP, regen), but damage leans almost entirely on Night Invader and Physical Attack Up. Your `[Undertaker]` damage tags (chain-finisher ×2, Art buff ×2) sit on Green and Yellow relics, so only the Chalice, Goblet and Forgotten Goblet can fit them.

## Unknowns

- Slot colors for the Decrepit, Sealed, Forgotten and Chalice vessels: see the table.
- All the model guesses from [Matt's base build](../undertaker-successive.md#unknowns), unchanged.
