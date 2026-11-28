# Undertaker (phaneb26), Depth 3+: Team Trance Chains

> Run 2026-11-27 with `python3 -I scripts/undertaker_depth.py --build team --weapon hammer|dual`, on `phaneb26-relicdb.json` (864 active relics). It uses Matt's tables from [`scripts/undertaker_successive.py`](../../scripts/undertaker_successive.py) (see [undertaker-successive.md](../undertaker-successive.md) for that model), plus the depth overrides below. Every loadout carries rally, and **Glass Necklace (R00818) is locked in**.
>
> **Build:** the meta hammer loop for random or coordinated trios.
> - Loathsome Hex closes the gap and starts the +14% Art buff. With `Executing Art readies Character Skill`, Trance comes back right away.
> - Inside Trance (30% negation, hyperarmor), keep light-attack chains going: they ramp the Necklace's `Successive Attacks Boost Attack Power`.
> - Rally +2 heals back what Trance tanks.
> - Allies split aggro and can revive you, so this build takes **the most offense that keeps 85% of the vessel's best sustain**, not the most sustain.
>
> Siblings: [incantation buff](undertaker-depth-incant.md), [solo](undertaker-depth-solo.md); [index](README.md).

| Model input (differs from Matt's) | Value | Note |
|---|---|---|
| Fight HP budget | 2.5 bars (Matt: 3.0) | Guess. Deep of Night scales only enemy HP and damage, and depth 4–5 is about base-game NG+7 ([mobalytics](https://mobalytics.gg/elden-ring-nightreign/guides/deep-of-night), [wiki.gg](https://eldenring.wiki.gg/wiki/Nightreign:Deep_of_Night)). Each heal bar counts for more |
| `All Resistances Down` | −5 (Matt: −3) | Harder status procs at depth (guess) |
| `Taking Damage Causes Poison/Rot/Frost/Blood Loss/Madness Buildup` | −8 (Matt: −6) | Same reason. Death and Sleep stay disqualifying |
| Selection | best (damage + utility + penalties) with sustain ≥ 0.85 × the vessel's best sustain | Judgment call. `--pick total` gives the plain best score |
| Ally factor | 0.5 per ally, 2 allies | Matt's value |

## Results

The recommended loadout per vessel (single hammer). **Dual hammers give the same loadouts and scores**: the stance-breaking and `3+ Hammers` effects they reward don't make the cut.

| Vessel | Total | Damage | Sustain | Utility | Penalties | Colors |
|---|---|---|---|---|---|---|
| Sealed Undertaker's Urn (Fextralife: G G B / Y R R) | 76.8 | 19.2 | 60.3 | 4.3 | −7.0 | disputed |
| **Sealed Undertaker's Urn** (wiki.gg: G B B / Y R R) | **76.2** | 16.9 | 59.0 | 7.3 | −7.0 | disputed |
| Undertaker's Chalice | 72.2 | 14.4 | 56.3 | 4.0 | −2.5 | normal disputed |
| **Undertaker's Urn** (starter) | 72.0 | 18.4 | 56.5 | 4.0 | −7.0 | sources agree |
| Spirit Shelter Grail | 60.0 | 19.3 | 51.2 | 4.0 | −14.5 | sources agree |

The other vessels have no normal Green or White slot, so the Necklace can't go in. The two Sealed Urn rows share the same deep row, and both colorings give a good loadout: **check the normal row in Relic Rites** and use whichever matches.

**Damage vs sustain front, Sealed Urn (wiki.gg colors).** The floor is 59.0.

| Total | Damage (×) | Sustain | What changes |
|---|---|---|---|
| 73.0 | 8.4 (×1.21) | 69.4 | Max sustain: physical negation +2 in place of Physical Attack Up +4 |
| 78.5 | 13.8 (×1.35) | 62.2 | Hex→Trance (R00273) + rally R00291. Best total with the cleaner curse set |
| **76.2** | **16.9 (×1.42)** | **59.0** | **Recommended:** PA +2 (R00483) in place of Hex→Trance |
| 70.0 | 22.4 (×1.56) | 54.3 | Chain-finisher (R00846) in place of Vigor/Str/CDR. Below the floor |
| 60.2 | 23.7 | 42.0 | Glass cannon: sustain collapses |

## Best: Sealed Undertaker's Urn, wiki.gg colors (Normal G B B / Deep Y R R)

**Score 76.2:** damage 16.9 (×1.42 total damage), sustain 59.0, utility 7.3, penalties −7.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00818** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00359** Grand Drizzly Scene | Vigor +3; Strength +3; Character Skill Cooldown Reduction +1 |
| Deep Y | **R00483** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; Slowly restore HP for self and nearby allies when HP is low *(duplicate of R00565, 0)*; Physical Attack Up +2 |
| Deep R | **R00515** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Improved Damage Negation at Low HP; Increased Maximum FP *(curse: Reduced Intelligence and Dexterity)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Curses: 3.**
  - Reduced Faith and Strength (−5) is the real cost on a Str/Faith hammer. Strength +3 on R00359 offsets part of it.
  - Reduced Intelligence and Dexterity ×2: near-free, but stacked twice (flagged per CLAUDE.md).
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** R00515 (+2).
- **No Hex→Trance.** Its slot holds R00483 for Physical Attack Up +2. If Hex→Trance matters more to you than +5% damage, take the 78.5 row of the front: put **R00273** Deep Grand Luminous Scene ([Undertaker] Executing Art readies Character Skill; Opaline Hardtear in possession at start of expedition; Poise +3) in the deep Y slot, and **R00291** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)*; Holy Attack Power Up +2) in place of R00515. That drops the Str/Faith curse too. **This is the swap I'd try first** if Trance downtime is what kills you.

### Fextralife colors (Normal G G B), 76.8

Replace R00359 with **R00242** Grand Tranquil Scene ([Undertaker] Attack power increased by landing the final blow of a chain attack; Strength +2; Faith +2). Replace R00483 with **R00548** Deep Grand Luminous Scene (Flask Also Heals Allies; Poise +3; Improved Sleep Resistance *(0)*). The rest is the same. This version carries the chain-finisher tag and a team flask heal.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter, colors verified

**Score 72.0:** damage 18.4 (×1.46), sustain 56.5, utility 4.0, penalties −7.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R00818** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal G | **R00242** Grand Tranquil Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Strength +2; Faith +2 |
| Deep B | **R00457** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self *(wasted)*; HP restored when using medicinal boluses, etc. +1; Flask Also Heals Allies |
| Deep G | **R00349** Deep Grand Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Dexterity and Faith)*; Windy Crystal Tear in possession at start of expedition; Magic Attack Power Up +2 *(off-focus, 0)* |
| Deep G | **R00767** Deep Polished Tranquil Scene | Physical Attack Up +3 *(curse: Continuous HP Loss)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 3.** Reduced Dexterity and Faith, Continuous HP Loss, Reduced Intelligence and Dexterity.
- **Dormant Powers:** none. **Flags:** none. **Rally:** R00349 (+1).
- Rally is only +1 and there's no Hex→Trance. Use this until you've checked the Sealed Urn's colors.

## Loop and trade-offs

**Loop:**
1. Open with Hex: invulnerable gap-close, +14% Art buff for 40 s.
2. Trance and chain lights. Successive Attacks ramps, chain finishers land, and hyperarmor eats the boss string.
3. Rally +2 pays the HP back on the next chain.
4. Between Trances, the Fathom's regen ticks.
5. In trios, Confluence (an ally's Art) grants a bonus Hex. Auto Charge +3 does the rest.

**Trade-offs:**
- Damage is moderate (×1.42). The inventory's best rally +2 relics carry Str curses or eat a deep slot. The front shows that past ~×1.45, sustain falls fast.
- No Night Invader relic. All four of yours (R00386, R00636 Yellow; R00631, R00824 Red) are normal relics in colors that only the Chalice's normal Y slot can take alongside the Necklace. The [solo build](undertaker-depth-solo.md#alternative-undertakers-chalice-normal-g-y-w--deep-b-g-y) uses that slot.

## Unknowns

- Post-1.03.2 size of `Successive Attacks Boost Attack Power`. It was nerfed and no source publishes the new numbers ([patch notes summary](https://finalweapon.net/2026/01/15/elden-ring-nightreign-update-1-03-patch-notes/), [wiki.gg Glass Necklace](https://eldenring.wiki.gg/wiki/Nightreign:Glass_Necklace)). The model keeps 6%. It's locked, so this moves scores, not rankings.
- Sealed Urn normal colors (above). Chalice normal colors (wiki.gg G Y W, Fextralife R Y Y).
- Fight budget and sustain floor are judgment calls. Re-run with `--budget` / `--min-sustain-frac` / `--pick total` to see how they move the pick.
