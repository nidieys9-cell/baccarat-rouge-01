#!/usr/bin/env python3
"""Round 2: three polished variants of round-1 winner A, re-scored.

Criteria as in candidates.py: recipe, arithmetic, originality,
practical finish, clarity (each 1-5).
"""

V1_SPINE = """Baccarat Rouge 540 at home - original, from public notes, on a saffron-amberwood-fir balsam spine.

Concentrate, 10 ml (1 part = 0.1 ml):
Top: safranal 1% 3 parts; jasmine absolute 10% 6.
Heart: Hedione (jasmine air) 20; Iso E Super (amberwood) 42; Ambrox Super (ambergris) 12.
Base: fir balsam absolute 5; Virginia cedarwood 4; ethyl maltol 10% (sugar cane) 5; Evernyl (oakmoss substitute) 1; dipropylene glycol 2. Total 100 parts.

Warm fir balsam/ethyl maltol until fluid; add cedar, Evernyl, Ambrox, then Iso E Super/Hedione; jasmine/safranal last. Rest 7 days, balsam anchoring amberwood.

Dilute 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml, 20% parfum (safranal ends at 0.006%). Macerate 4-6 weeks in dark glass, shake daily week 1, then weekly. Strip-test: settled when saffron softens, alcohol fades, one sweet amber cloud remains. Chill 24 h; coffee-filter if cloudy.

Wear 2-3 sprays on pulse points, unrubbed. Patch-test first. Store cool/dark; use within a year."""

V2_BEGINNER = """Baccarat Rouge 540, mixed at home (original, from public notes)

1) Make 10 ml concentrate (1 part = 0.1 ml). Top: safranal 1% 3 parts, jasmine absolute 10% 6. Heart: Hedione 20, Iso E Super (amberwood) 42, Ambrox Super 12. Base: fir balsam absolute 5, Virginia cedarwood 4, ethyl maltol 10% 5, Evernyl (oakmoss substitute) 1, dipropylene glycol 2. Parts add to 100.
2) Warm the fir balsam and ethyl maltol until they pour. Stir in cedar, Evernyl and Ambrox, then the amberwood materials; add jasmine and saffron last. Cap and rest 7 days.
3) Mix 2 ml concentrate with 8 ml perfumer's alcohol: 10 ml of 20% parfum. Macerate 4-6 weeks in a dark bottle, shaking daily at first, then weekly.
4) It is ready when a test strip smells of soft saffron and jasmine over sweet amberwood, not sharp alcohol. Filter through coffee paper if cloudy.

Spray 2-3 times on pulse points; do not rub. Patch-test first, keep cool and dark, use within a year."""

V3_PRECISE = """Home Baccarat Rouge 540: an original saffron-amberwood-balsam blend

Concentrate percentages (make 10 ml, 1% = 0.1 ml): Iso E Super (amberwood) 42, Hedione 20, Ambrox Super (ambroxan/ambergris) 12, jasmine absolute 10% 6, fir balsam absolute 5, ethyl maltol 10% (sugar-cane sweetness) 5, Virginia cedarwood 4, safranal 1% 3, dipropylene glycol 2, Evernyl (oakmoss substitute) 1. Sum: 100%.

Order matters: liquefy fir balsam with ethyl maltol, add cedar/Evernyl/Ambrox, then Iso E Super/Hedione, finally jasmine/safranal for the bright top. Rest 7 days capped.

Dilute to 20%: 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml. Trace check: safranal ends at 3% x 1% x 20% = 0.006% of the spray, ethyl maltol at 0.1% - present, not harsh. Macerate 4-6 weeks in dark glass, shake daily week 1 then weekly; settled when strip tests show one sweet amber cloud under soft saffron-jasmine.

Apply 2-3 sprays, unrubbed, to pulse points. Patch-test first. Store cool/dark; best within 12 months."""

VARIANTS = {"V1_spine": V1_SPINE, "V2_beginner": V2_BEGINNER, "V3_precise": V3_PRECISE}
SCORES = {
    "V1_spine": (5, 5, 5, 5, 4),
    "V2_beginner": (5, 4, 4, 4, 5),
    "V3_precise": (5, 5, 4, 4, 4),
}

# --- Arithmetic verification (asserts) ---
PARTS = {"safranal_1pct": 3, "jasmine_10pct": 6, "hedione": 20, "iso_e_super": 42,
         "ambrox_super": 12, "fir_balsam": 5, "cedarwood": 4,
         "ethyl_maltol_10pct": 5, "evernyl": 1, "dpg": 2}
assert sum(PARTS.values()) == 100
assert abs(2 / (2 + 8) - 0.20) < 1e-12                      # 20% parfum dilution
assert abs(0.03 * 0.01 * 0.20 - 0.00006) < 1e-12           # safranal 0.006% final
assert abs(0.05 * 0.10 * 0.20 - 0.001) < 1e-12             # ethyl maltol 0.1% final
assert abs(0.06 * 0.10 * 0.20 - 0.0012) < 1e-12            # jasmine absolute 0.12% final

if __name__ == "__main__":
    print(f"{'variant':<14} {'chars':>5}  recipe arith orig finish clarity  total")
    for name, text in VARIANTS.items():
        assert 1 <= len(text) <= 1000, (name, len(text))
        s = SCORES[name]
        print(f"{name:<14} {len(text):>5}  {s[0]:>6} {s[1]:>5} {s[2]:>4} {s[3]:>6} {s[4]:>7}  {sum(s):>5}")
    best = max(VARIANTS, key=lambda n: sum(SCORES[n]))
    print(f"\nWinner: {best} ({sum(SCORES[best])}/25, {len(VARIANTS[best])} chars)")
    print("V1 keeps A's exact measured formula, names the saffron-amberwood-balsam")
    print("spine and every public note's material, adds the final-safranal safety")
    print("figure and strip-test settling cue, and stays compact. V2 is friendlier")
    print("but drops note mapping; V3 is precise but denser for a first blender.")
