# Undertaker (phaneb26), Depth 3+: Solo Trance

> Run 2026-11-27 with `python3 -I scripts/undertaker_depth.py --build solo --weapon hammer|dual`, on `phaneb26-relicdb.json`. Same base model as the [team build](undertaker-depth-team.md), with the solo overrides below. Every loadout carries rally, and **Glass Necklace (R00818) is locked in**.
>
> **Build:** solo, nobody revives you, nobody splits aggro, and Confluence never fires. Confluence is her best trait in a group and is "effectively muted" solo ([timesaver, patch 1.03.5](https://timesaver.gg/blog/elden-ring-nightreign-undertaker-guide)).
> - Hex is your only invulnerability window and your only way back into Trance, so it comes from the gauge alone: Auto Charge and kill-gauge effects are worth more.
> - Team heals are worth nothing.
> - This build takes **the best total score with sustain ≥ 90% of the vessel's best**: survive first, then deal damage.
>
> Siblings: [team](undertaker-depth-team.md), [incantation buff](undertaker-depth-incant.md); [index](README.md).

| Model input (differs from team) | Value | Note |
|---|---|---|
| Ally factor | **0** | `Flask Also Heals Allies`, the Hex ally-heal tag and every other team effect score 0 |
| Fight HP budget | 2.2 bars (team 2.5) | Guess: no ally revive and no ally flask, so every heal bar counts for more |
| `Ultimate Art Auto Charge` +1/+2/+3 | 3 / 4.5 / 6 (team 2 / 3 / 4) | Hand-weighted: no Confluence |
| `Defeating enemies fills more of the Art gauge` base/+1 | 3 / 4.5 | Hand-weighted. One guide calls it mandatory for Deep of Night |
| `Critical hits fill more of the Art gauge` base/+1 | 1.5 / 2.25 | Hand-weighted |
| `[Undertaker] Executing Art readies Character Skill` | 5% all-damage negation (team 4%) | Guess. Hex (invulnerable) → Trance (30% negation) is the solo reset; Fextralife calls it "by far one of the best buffs" ([guide](https://fextralife.com/elden-ring-nightreign-undertaker-guide/)) |
| Poise +1/+2/+3; knockback poise & negation | 1.5 / 2.25 / 3; 2.5 | Hand-weighted: nobody else draws aggro |
| Selection | best total with sustain ≥ 0.9 × best | Judgment call |

**Sustain points here are not comparable with the team and incant files.** The smaller budget makes each heal worth more on the same 0.4-per-1% scale. Compare damage multipliers across files, not sustain points.

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Colors |
|---|---|---|---|---|---|---|
| **Sealed Undertaker's Urn** (wiki.gg: G B B / Y R R) | **90.5** | 13.8 | 74.4 | 9.3 | −7.0 | disputed |
| **Undertaker's Chalice** | 86.8 | 20.2 | 69.2 | 6.0 | −8.5 | normal disputed |
| Sealed Undertaker's Urn (Fextralife: G G B) | 85.1 | 11.3 | 74.5 | 6.3 | −7.0 | disputed |
| Undertaker's Urn (starter) | 79.7 | 14.9 | 68.8 | 7.5 | −11.5 | sources agree |
| Spirit Shelter Grail | 66.8 | 13.9 | 59.8 | 7.5 | −14.5 | sources agree |

Dual hammers give the same loadouts and scores. The other vessels have no normal Green or White slot for the Necklace.

**Damage vs sustain front, Sealed Urn (wiki.gg colors).** The floor is 71.0.

| Total | Damage (×) | Sustain | What changes |
|---|---|---|---|
| 84.6 | 8.4 (×1.21) | 78.9 | Max sustain: physical negation +2 (R00149) for Physical Attack Up +4 |
| **90.5** | **13.8 (×1.35)** | **74.4** | **Recommended** |
| 84.1 | 15.7 (×1.39) | 69.1 | Chain-finisher (R00846) for Vigor/Str/CDR. Below the floor |
| 84.0 | 19.9 (×1.50) | 65.8 | PA +4 / Rot-buildup (R00771) in place of Hex→Trance. Below the floor |

## Best: Sealed Undertaker's Urn, wiki.gg colors (Normal G B B / Deep Y R R)

**Score 90.5:** damage 13.8 (×1.35), sustain 74.4, utility 9.3, penalties −7.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00818** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00359** Grand Drizzly Scene | Vigor +3; Strength +3; Character Skill Cooldown Reduction +1 |
| Deep Y | **R00273** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; Opaline Hardtear in possession at start of expedition *(0)*; Poise +3 |
| Deep R | **R00515** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Improved Damage Negation at Low HP; Increased Maximum FP *(curse: Reduced Intelligence and Dexterity)* |
| Deep R | **R00795** Deep Grand Burning Scene | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*; Magic Damage Negation Up |

- **Curses: 3.** Reduced Faith and Strength (−5, partly offset by Strength +3). Reduced Intelligence and Dexterity ×2 (near-free, stacked twice).
- **Dormant Powers:** none. **Flags:** none. **Rally:** R00515 (+2).
- **Near-tie, 89.5:** R00291 (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)*; Holy Attack Power Up +2) in place of R00515. No Str/Faith cut, but no low-HP negation. Continuous HP Loss nibbles at you between fights, and solo there's no one to heal it.
- **Fextralife colors (G G B), 85.1:** R00359 is replaced by **R00662** Dark Night of the Miasma (Frostbite in Vicinity Conceals Self *(0)*; Starting armament inflicts frost *(small, guess)*; Improved Physical Damage Negation).

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y)

**Score 86.8:** damage 20.2 (×1.51), sustain 69.2, utility 6.0, penalties −8.5. This is the damage-leaning solo option: the only vessel where a Night Invader relic fits next to the Necklace.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R00818** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R00386** Grand Luminous Scene | [Undertaker] Physical attacks boosted while assist effect from incantation is active for self *(0 here, live if you cast a buff)*; Max HP Up with 3+ Medium Shields Equipped *(0)*; Attack power increased for each Night Invader defeated |
| Normal W | **R00565** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R00235** Deep Delicate Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)* |
| Deep G | **R00767** Deep Polished Tranquil Scene | Physical Attack Up +3 *(curse: Continuous HP Loss)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |
| Deep Y | **R00273** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; Opaline Hardtear in possession at start of expedition *(0)*; Poise +3 |

- **Curses: 3.** Poison Buildup When Below Max HP is the one to watch: rally keeps you topped up, but chip damage starts poison. Continuous HP Loss. Reduced Intelligence and Dexterity.
- **Dormant Powers:** none. **Flags:** none. **Rally:** R00235 (+2).
- **Colors disputed:** Fextralife has the Chalice's normal row as R Y Y, with no Green slot, so the Necklace wouldn't fit at all. Check Relic Rites first.
- Night Invader kills are run-dependent. Whether invaders show up as often solo is **unverified**.

## Loop and trade-offs

**Loop:**
1. Fight from Trance. When it ends, step out and let the Fathom regen and low-HP negation buy time.
2. When the boss commits to a big string, **Hex through it**: invulnerable, +14% Art buff.
3. Hex→Trance puts you straight back into hyperarmor to chain lights. Rally +2 pays back the chip damage.
4. Auto Charge +3 and kills refill Hex.
5. Dodge grabs when you can: that grants a Confluence-style bonus Art even solo ([Lootbar](https://www.lootbar.com/blog/en/strongest-undertaker-builds-in-elden-ring-nightreign.html)).

**Trade-offs:**
- The lowest damage of the three builds (×1.35). Solo boss fights run longer, so this leans on rally and regen ticking through them.
- If the Chalice's colors check out, it's the better solo pick for depth 3: ×1.51 damage with Hex→Trance, at somewhat lower sustain.
- At depth 5, stay on the Sealed Urn.
