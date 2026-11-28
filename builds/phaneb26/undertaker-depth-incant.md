# Undertaker (phaneb26), Depth 3+: Incantation-Buff Hammer

> Run 2026-11-27 with `python3 -I scripts/undertaker_depth.py --build incant --weapon hammer`, on `phaneb26-relicdb.json`. Same depth model as the [team build](undertaker-depth-team.md), plus the overrides below. Every loadout carries rally, and **Leather Monocle Case (R00841) is locked in**.
>
> **Build:** a hammer in one hand and a sacred seal in the other.
> - Cast a self-buff incantation (Golden Vow, Flame, Grant Me Strength…), then fight inside the `[Undertaker]` incantation-assist window. The Case's own `Extended Spell Duration` doubles the buff's length.
> - Trance chains, Hex and rally sit on top as in the team build.
> - Single hammer only: the seal takes the off-hand.
> - In the top vessel, the search also picks **Glass Necklace**, so this is the "both Remembrance relics" build.
>
> Siblings: [team](undertaker-depth-team.md), [solo](undertaker-depth-solo.md); [index](README.md).

| Model input (differs from team) | Value | Note |
|---|---|---|
| `[Undertaker] Physical attacks boosted while assist effect from incantation is active for self` | +20% × 0.6 availability × 0.85 uptime = **10.2%** | **Buffed in 1.03.2** ([patch notes summary](https://finalweapon.net/2026/01/15/elden-ring-nightreign-update-1-03-patch-notes/)). 15% → 20% per [wiki.gg Effects](https://eldenring.wiki.gg/wiki/Nightreign:Effects) and a [solo Depth 5 video](https://www.youtube.com/watch?v=MlYH7o2DP_U) **(unverified)**. Availability (a seal and a buff incantation must drop) and uptime are guesses. Copies assumed not to stack **(unverified)** |
| `Extended Spell Duration` | 0 | Already on the locked Case and folded into the 0.85 uptime |
| Faith +1/+2/+3 | 1.5 / 2.5 / 3.5 points | Buffs and Marika's Hammer scale with Faith (guess) |
| `[Undertaker] Improved Mind and Faith, Reduced Strength` | −3 (team: −8) | Str −15 still hurts the hammer |
| Sacred Seals Dormant Power | 0 (on-build) | You own one, R00237, and it wasn't picked |
| `Changes compatible armament's incantation to …` | 0 | The ones you own (Dragonfire, Lightning Spear, O, Flame!, Wrath of Gold) are attack spells, not self-buffs |

Guides disagree on this archetype. Lootbar, mobalytics and Sportskeeda recommend the Case with Golden Vow ([Lootbar](https://www.lootbar.com/blog/en/strongest-undertaker-builds-in-elden-ring-nightreign.html), [mobalytics](https://mobalytics.gg/elden-ring-nightreign/builds/undertaker-general-build)). Game8 lists incantations as "not recommended", which predates the 1.03.2 buff.

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Colors |
|---|---|---|---|---|---|---|
| **Sealed Undertaker's Urn** (wiki.gg: G B B / Y R R) | **77.0** | 19.4 | 60.3 | 4.3 | −7.0 | disputed |
| Decrepit Undertaker's Goblet | 71.2 | 22.8 | 60.4 | 0.0 | −12.0 | normal disputed |
| **Soot-Covered Undertaker's Urn** | 69.6 | 15.5 | 58.1 | 0.5 | −4.5 | sources agree |
| Giant's Cradle Grail | 68.9 | 12.5 | 56.9 | 3.5 | −4.0 | sources agree |
| Sealed Undertaker's Urn (Fextralife: G G B) | 68.2 | 19.4 | 51.5 | 4.3 | −7.0 | disputed |
| Undertaker's Chalice | 65.2 | 25.7 | 51.6 | 0.0 | −12.0 | normal disputed |
| Undertaker's Urn | 61.6 | 19.4 | 54.2 | 4.0 | −16.0 | sources agree |

Undertaker's Goblet, the Forgotten Goblet and the Erdtree, Spirit Shelter and Scadutree grails have no normal Blue or White slot for the Case.

**Damage vs sustain front, Sealed Urn (wiki.gg colors).** The floor is 59.0.

| Total | Damage (×) | Sustain | What changes |
|---|---|---|---|
| 71.4 | 12.8 (×1.32) | 65.2 | Frost-starting-hammer relic (R00662) instead of the Necklace, plus Hex→Trance |
| **77.0** | **19.4 (×1.49)** | **60.3** | **Recommended:** Necklace + Case |
| 71.9 | 21.9 (×1.55) | 60.7 | Chain-finisher R00242 for the Necklace, physical negation R00275 in deep Y. More damage, but it loses Auto Charge +3 and adds a Continuous HP Loss curse |
| 72.4 | 28.7 (×1.72) | 54.3 | + PA +4 / Rot-buildup relic R00771 in deep Y. Below the floor |
| 63.4 | 32.9 | 37.2 | Glass cannon |

## Best: Sealed Undertaker's Urn, wiki.gg colors (Normal G B B / Deep Y R R)

**Score 77.0:** damage 19.4 (×1.49), sustain 60.3, utility 4.3, penalties −7.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00818** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00841** Leather Monocle Case | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Extended Spell Duration; Physical Attack Up +2 |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R00548** Deep Grand Luminous Scene | Flask Also Heals Allies; Poise +3; Improved Sleep Resistance *(0)* |
| Deep R | **R00515** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Improved Damage Negation at Low HP; Increased Maximum FP *(curse: Reduced Intelligence and Dexterity)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Curses: 3.**
  - Reduced Faith and Strength hurts twice here: Faith also drives the buff incantations.
  - Reduced Intelligence and Dexterity ×2: near-free, stacked twice.
- **Dormant Powers:** none. **Flags:** none. **Rally:** R00515 (+2).
- **Curse swap:** R00291 (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)*; Holy Attack Power Up +2) in place of R00515 removes the Faith/Str cut. That scores 76.4 (sustain 57.6, penalties −4.5), because you lose low-HP negation.
- **Increased Maximum FP** on R00515 actually helps here, for recasting. The model scores it 0.
- **Fextralife colors (G G B):** the Case and Necklace still fit (B + G). The third slot takes **R00567** Blessed Iron Coin ([Duchess] Defeating enemies while Art is active ups attack power *(wasted)*; Continuous HP Recovery; Vigor +3) in place of the Fathom, for 68.2.

## Alternative: Soot-Covered Undertaker's Urn (Normal R R B / Deep R R B), colors verified

**Score 69.6:** damage 15.5 (×1.39), sustain 58.1, utility 0.5, penalties −4.5. No Necklace: this vessel has no Green slot.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00710** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal R | **R00654** Grand Burning Scene | Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP; Vigor +3 |
| Normal B | **R00841** Leather Monocle Case | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self; Extended Spell Duration; Physical Attack Up +2 |
| Deep R | **R00291** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)*; Holy Attack Power Up +2 |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |
| Deep B | **R00286** Deep Polished Drizzly Scene | Critical Hits Earn Runes *(0)*; Physical Attack Up +2 |

- **Curses: 2,** both mild: Continuous HP Loss, Reduced Intelligence and Dexterity.
- **Dormant Powers:** none. **Flags:** none. **Rally:** R00291 (+2).
- No Hex→Trance and no Art buff. Hex is only a gap-closer here.

## Loop and trade-offs

**Loop:**
1. Before the boss, cast the self-buff. With the Case's Extended Spell Duration it lasts about 2 minutes.
2. Hex in: +14% Art buff from the Necklace.
3. Trance chains as in the team build.
4. Recast the buff in the first safe window after it drops.

**Trade-offs:**
- It depends on drops: no seal plus buff incantation means no assist (the model's 0.6 availability).
- Casting costs a seal in the off-hand and recast windows, which are scarcer at depth 4–5.
- In exchange it has the highest damage of the three builds at the same sustain floor (×1.49).
- No Hex→Trance in the recommended loadout. The deep Y slot went to Flask Also Heals Allies / Poise +3. **Swap in R00273** (Hex→Trance; Opaline Hardtear *(0)*; Poise +3) for it: 76.9, only 0.1 less, trading the team flask heal for Trance right after every Hex. **I'd take that swap.**
