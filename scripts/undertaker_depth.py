"""Undertaker loadouts for Deep of Night depth 3+ (phaneb26): team, incantation, solo.

Usage: python3 -I scripts/undertaker_depth.py --build team|incant|solo [--weapon hammer|dual]
       [--db FILE] [--vessel NAME] [--lock NAME ...] [--budget BARS]
       [--min-sustain-frac F] [--top N] [--per-slot N] [--keep N]

Reuses Matt's tables in scripts/undertaker_successive.py (coverage, weights,
curses, vessels) and the scoring engine in scripts/raider_charged.py, then
applies per-build overrides. Builds:

  team    Trance light chains with Glass Necklace locked (Art buff, Successive
          Attacks, Auto Charge +3). Matt's trance model with a depth-tuned fight
          model.
  incant  Hammer + sacred seal. Leather Monocle Case locked: a self-buff
          incantation (Golden Vow, Flame Grant Me Strength...) turns on the
          [Undertaker] incantation-assist (+20% physical, post-1.03.2). Hammer only.
  solo    Trance with Glass Necklace locked, no allies: team effects are worth 0,
          Confluence (ally Arts) is gone so Art-gauge effects weigh more, and the
          fight HP budget is tighter (no revives, no ally heals).

Depth 3+ (all builds): enemies only scale HP and damage, and depth 4-5 is about
NG+7 of the base game, so status curses and `All Resistances Down` cost more.

Selection: for each vessel the script keeps the damage/sustain trade-off. Among
loadouts whose sustain is at least --min-sustain-frac of the best sustain any
rally-carrying loadout reaches in that vessel, it recommends the best by --pick:
"total" (the full score) or "offense" (total minus sustain: damage, utility and
penalties). It also prints the max-damage and max-sustain ends of the front.
Fronts are tracked in 0.5-point sustain buckets to keep memory flat.
"""
import argparse
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
import raider_charged as rc  # noqa: E402
import undertaker_successive as us  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NECKLACE = "Glass Necklace"
MONOCLE = "Leather Monocle Case"
INCANT_ASSIST = "[Undertaker] Physical attacks boosted while assist effect from incantation is active for self"

# Fight HP budget (max-HP bars absorbed per fight) and ally factor per build.
# Matt's reference is 3.0 / 0.5. All guesses.
BUILDS = {
    # Depth 3+: bigger hits, so fewer bars per fight before a flask runs dry.
    # Team picks lean offensive: allies split aggro and can revive, so take the
    # most offense that keeps 85% of the vessel's best sustain.
    "team": dict(lock=(NECKLACE,), budget=2.5, ally=0.5, frac=0.85, pick="offense"),
    "incant": dict(lock=(MONOCLE,), budget=2.5, ally=0.5, frac=0.85, pick="offense"),
    # Solo: no ally revives, no ally flasks or heals. Plain best total, higher floor.
    "solo": dict(lock=(NECKLACE,), budget=2.2, ally=0.0, frac=0.9, pick="total"),
}
BUCKET = 0.5  # sustain resolution of the tracked front


def configure(build, weapon):
    b = BUILDS[build]
    rc.FIGHT_HP_BUDGET = b["budget"]  # read by rc.heal / sustain_points at call time
    rc.ALLY_FACTOR = b["ally"]  # read by rc.team at call time
    us.configure(weapon)
    damage, sustain, utility = (rc.CATEGORIES[k] for k in ("damage", "sustain", "utility"))
    # Depth 3+: status procs come from harder-hitting enemies (all builds; guesses).
    rc.CURSE_PENALTY["All Resistances Down"] = -5
    for s in ("Poison", "Rot", "Frost", "Blood Loss", "Madness"):
        rc.CURSE_PENALTY[f"Taking Damage Causes {s} Buildup"] = -8
    if build == "incant":
        # +20% physical for 60 s after a self-buff incantation. Buffed in 1.03.2
        # (patch notes: "increased"); 15% -> 20% per eldenring.wiki.gg
        # Nightreign:Effects and a solo Depth 5 video (unverified). Availability
        # ~0.6 (a seal and a buff incantation must drop; guess). Uptime ~0.85
        # because the locked Case's Extended Spell Duration doubles the buff's
        # length (guess). Copies assumed not to stack (unverified).
        damage[INCANT_ASSIST] = rc.pct([20 * 0.6 * 0.85])
        damage["Faith"] = [0, 1.5, 2.5, 3.5]  # buffs and Marika's Hammer scale with Faith (guess)
        damage[us.MIND_SWAP] = [-3]  # Mind +9 / Faith +12 pay for casting; Str -15 still hurts
        utility["Mind"] = [0, 0.5, 0.8, 1]  # FP for buff casts (guess)
        # Already on the locked Case, and its value is folded into the uptime above.
        utility["Extended Spell Duration"] = [0]
        rc.DORMANT_OK["Sacred Seals"] = 0  # on-build: the seal is the casting tool
        # Every owned `Changes compatible armament's incantation to ...` is an attack
        # spell (Dragonfire, Lightning Spear, O Flame!, Wrath of Gold), not a self-buff,
        # so they stay at 0 via PREFIX_WEIGHTS.
    elif build == "solo":
        # Confluence needs allies, so Hex only comes from the gauge: gauge effects
        # weigh 1.5x Matt's (hand-weighted).
        utility["Ultimate Art Auto Charge"] = [0, 3, 4.5, 6]
        utility["Defeating enemies fills more of the Art gauge"] = [3, 4.5]
        utility["Critical hits fill more of the Art gauge"] = [1.5, 2.25]
        # Hex -> Trance is the solo reset: Hex is invulnerable, then Trance tanks.
        # ~+0.13 Trance uptime x 30% (guess; Matt's team value is 4).
        sustain[us.HEX_TRANCE] = rc.negation([5], "all")
        # No one else to pull aggro, so poise matters more (hand-weighted).
        sustain["Poise"] = [0, 1.5, 2.25, 3]
        sustain["Improved Poise & Damage Negation When Knocked Back by Damage"] = [2.5]
    rc.WEIGHTS = {fam: v for fams in rc.CATEGORIES.values() for fam, v in fams.items()}
    rc.CATEGORY = {fam: cat for cat, fams in rc.CATEGORIES.items() for fam in fams}


def normal_locked(pool, colors, locked, per_slot, keep):
    """Best normal triples that contain every relic in `locked`, in every slot arrangement."""
    out, seen = [], set()
    slots = range(len(colors))
    for pos in itertools.permutations(slots, len(locked)):
        if not all(r.fits(colors[i]) for r, i in zip(locked, pos)):
            continue
        free = [i for i in slots if i not in pos]
        cands = [sorted((r for r in pool if r.fits(colors[i]) and r not in locked), key=lambda r: -r.solo)[:per_slot]
                 for i in free]
        for fill in itertools.product(*cands):
            combo = [None] * len(colors)
            for r, i in zip(locked, pos):
                combo[i] = r
            for r, i in zip(fill, free):
                combo[i] = r
            key = frozenset(r.id for r in combo)
            if len(key) < len(colors) or key in seen:
                continue
            seen.add(key)
            out.append((rc.score(combo), tuple(combo)))
    out.sort(key=lambda t: -t[0])
    with_rally = [t for t in out if us.has(t[1], rc.RALLY)]
    without = [t for t in out if not us.has(t[1], rc.RALLY)]
    return with_rally[: keep // 2] + without[: keep // 2]


def search(relics, normal, deep, locked, per_slot, keep):
    """Per sustain bucket: the best loadout by total and the best by damage (rally only)."""
    std = [r for r in relics if r.kind == "standard" and r.solo > rc.DISQUALIFY / 2]
    dp = [r for r in relics if r.kind == "deep" and r.solo > rc.DISQUALIFY / 2]
    nt = normal_locked(std, normal, locked, per_slot, keep)
    if not nt:
        return None
    dt = rc.top_triples(dp, deep, per_slot, keep, 99)
    by_total, by_damage = {}, {}
    for _, n in nt:
        for _, d in dt:
            rs = n + d
            if not us.has(rs, rc.RALLY):  # rally is non-negotiable for melee
                continue
            p = rc.breakdown(rs)
            total = sum(p.values())
            k = int(p["sustain"] // BUCKET)
            if k not in by_total or total > by_total[k][0]:
                by_total[k] = (total, p, n, d)
            if k not in by_damage or (p["damage"], total) > (by_damage[k][1]["damage"], by_damage[k][0]):
                by_damage[k] = (total, p, n, d)
    return by_total, by_damage


def front(by_damage):
    """Damage/sustain front: walking down from max sustain, keep strictly higher damage."""
    out, best = [], float("-inf")
    for k in sorted(by_damage, reverse=True):
        e = by_damage[k]
        if e[1]["damage"] > best:
            out.append(e)
            best = e[1]["damage"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", choices=BUILDS, required=True)
    ap.add_argument("--weapon", choices=("hammer", "dual"), default="hammer")
    ap.add_argument("--db", type=Path, default=ROOT / "phaneb26-relicdb.json")
    ap.add_argument("--vessel")
    ap.add_argument("--lock", action="append", help="relic name to lock into a normal slot (repeatable; replaces the build's default)")
    ap.add_argument("--budget", type=float, help="override the fight HP budget (max-HP bars per fight)")
    ap.add_argument("--min-sustain-frac", type=float, help="sustain floor as a fraction of the vessel's best sustain")
    ap.add_argument("--pick", choices=("total", "offense"), help="what to maximize above the floor (default per build)")
    ap.add_argument("--top", type=int, default=2, help="loadouts printed per vessel (recommended + next ones)")
    ap.add_argument("--per-slot", type=int, default=60)
    ap.add_argument("--keep", type=int, default=1500)
    args = ap.parse_args()
    if args.build == "incant" and args.weapon != "hammer":
        ap.error("--build incant needs --weapon hammer (the seal takes the off-hand)")
    b = BUILDS[args.build]
    if args.budget:
        b["budget"] = args.budget
    frac = args.min_sustain_frac if args.min_sustain_frac is not None else b["frac"]
    pick = args.pick or b["pick"]
    key = (lambda e: -e[0]) if pick == "total" else (lambda e: (-(e[0] - e[1]["sustain"]), -e[0]))
    rc.DB = args.db.resolve()
    configure(args.build, args.weapon)
    relics = rc.load()
    locked = []
    for name in args.lock or b["lock"]:
        found = [r for r in relics if r.name == name]
        if not found:
            sys.exit(f"{name} not in {args.db.name}")
        locked.append(max(found, key=lambda r: r.solo))
    print(f"build {args.build}, weapon {args.weapon}, budget {rc.FIGHT_HP_BUDGET}, ally factor {rc.ALLY_FACTOR}, "
          f"sustain floor {frac:.2f} x best, pick {pick}; locked: {', '.join(f'{r.id} {r.name}' for r in locked)}\n")
    summary, skipped = [], []
    for name, (normal, deep) in us.VESSELS.items():
        if args.vessel and args.vessel != name:
            continue
        res = search(relics, normal, deep, locked, args.per_slot, args.keep)
        if not res:
            skipped.append(name)
            continue
        by_total, by_damage = res
        top_sustain = max(e[1]["sustain"] for e in by_total.values())
        floor = frac * top_sustain
        ok = sorted((e for e in by_total.values() if e[1]["sustain"] >= floor), key=key)
        rec = ok[0]
        summary.append((rec[0], name, rec[1], floor))
        print(f"=== {name}  normal {normal} / deep {deep}  (sustain floor {floor:.1f})")
        for i, (total, _, n, d) in enumerate(ok[: args.top]):
            print(("RECOMMENDED " if i == 0 else "next: ") + rc.describe(total, n, d, normal, deep))
        print("  front (damage vs sustain):")
        for total, p, n, d in front(by_damage):
            mark = "  <- floor" if p["sustain"] >= floor else ""
            print(f"    {total:6.1f}  {rc.format_parts(p)}  [{' '.join(r.id for r in n + d)}]{mark}")
        print()
    print(f"=== summary ({args.build} {args.weapon}; recommended = best {pick} with sustain >= floor)")
    for s, name, parts, floor in sorted(summary, key=lambda t: -t[0]):
        print(f"  {s:6.1f}  {name:44}  {rc.format_parts(parts)}  floor {floor:.1f}")
    for name in skipped:
        print(f"  ----  {name:44}  locked relics don't fit the normal slots")


if __name__ == "__main__":
    main()
