#!/usr/bin/env python3
"""Round 1: three distinct drafts, scored 1-5 on the five judge criteria.

Criteria: (1) DIY recipe completeness, (2) proportions/steps add up,
(3) original inspired-by handling of the public notes,
(4) practical finish, (5) clear compact wording.
"""

DRAFT_A = """Baccarat Rouge 540 at home (original, from public notes)

Make 10 ml concentrate by volume (1 part = 0.1 ml):
Top: safranal 1% in perfumer's alcohol 3 parts; jasmine absolute 10% 6.
Heart: Hedione 20; Iso E Super (amberwood) 42; Ambrox Super 12.
Base: fir balsam absolute 5; Virginia cedarwood 4; ethyl maltol 10% (sugar-cane sweetness) 5; Evernyl (oakmoss substitute) 1; dipropylene glycol 2. Total 100 parts.

Warm fir balsam and ethyl maltol until fluid. Add cedar, Evernyl, Ambrox, then Iso E Super and Hedione; jasmine and safranal last. Rest capped 7 days.

Dilute 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml at 20% parfum. Macerate 4-6 weeks in a dark bottle; shake daily in week 1, then weekly. Settled when saffron softens, alcohol fades and sweet amberwood reads as one warm cloud. Chill 24 h and coffee-filter if cloudy.

Use 2-3 sprays on pulse points; do not rub. Patch-test first (saffron/jasmine can sensitise). Store cool/dark; use within a year."""

DRAFT_B = """A saffron-amber home blend inspired by Baccarat Rouge 540

Count 100 drops of concentrate into a dropper bottle: Iso E Super 40, Hedione 22, Ambrox Super 12, jasmine absolute 10% 7, fir balsam absolute 5, Virginia cedarwood 4, ethyl maltol 10% 5, safranal 1% 3, Evernyl (oakmoss substitute) 1, dipropylene glycol 1.

Warm the thick fir balsam in your hand first. Add cedar, Evernyl, ethyl maltol and Ambrox; swirl. Add Iso E Super and Hedione, then jasmine, safranal last so the bright saffron top is not buried. Rest capped 1 week: the balsam spine should hum under the amberwood.

For a wearable spray mix 1 part concentrate with 4 parts perfumer's alcohol (20%). Macerate 4-6 weeks away from light, shaking every few days. Judge on a paper strip, not the bottle: ready when saffron and jasmine melt into sweet woody amber instead of smelling separate.

Spray twice on wrists or neck; never rub. Patch-test first. Keep cool, dark and tightly capped; best within a year."""

DRAFT_C = """Recreating the Baccarat Rouge 540 idea at home

Three layers, from its public notes. Top: saffron over jasmine. Heart: airy amberwood and ambergris warmth. Base: fir balsam, cedar, sugar-cane sweetness, ambroxan, a mossy shadow.

Blend 10 g concentrate by weight: Iso E Super 4.2 g, Hedione 2.0 g, Ambrox Super 1.2 g, jasmine absolute 10% 0.6 g, fir balsam absolute 0.5 g, ethyl maltol 10% 0.5 g, Virginia cedarwood 0.4 g, safranal 1% 0.3 g, Evernyl (oakmoss substitute) 0.1 g, dipropylene glycol 0.2 g. Total 10.0 g, 100%.

Melt fir balsam into cedar and Evernyl, stir in sweet and amber materials, finish with jasmine and safranal. Dilute 2 g concentrate in 8 g perfumer's alcohol: a 20% parfum. Macerate 4-6 weeks in dark glass; the rest fuses balsam with ambroxan and tames the saffron.

Apply 2-3 sprays to pulse points; let dry untouched. Patch-test first. Store cool and dark. Ready when saffron-jasmine sparkle opens into a smooth sweet-amber trail, no harsh alcohol."""

DRAFTS = {
    "A_parts_by_volume": DRAFT_A,
    "B_drops_small_batch": DRAFT_B,
    "C_layers_by_weight": DRAFT_C,
}

# Scores: recipe, arithmetic, originality, practical finish, clarity
SCORES = {
    "A_parts_by_volume": (5, 5, 4, 5, 4),
    "B_drops_small_batch": (4, 4, 4, 4, 5),
    "C_layers_by_weight": (4, 5, 5, 4, 4),
}

# Arithmetic checks for the three proportion schemes.
assert 3 + 6 + 20 + 42 + 12 + 5 + 4 + 5 + 1 + 2 == 100          # A parts
assert 40 + 22 + 12 + 7 + 5 + 4 + 5 + 3 + 1 + 1 == 100           # B drops
assert abs(4.2 + 2.0 + 1.2 + 0.6 + 0.5 + 0.5 + 0.4 + 0.3 + 0.1 + 0.2 - 10.0) < 1e-9  # C grams
assert 2 / (2 + 8) == 0.20 and 1 / (1 + 4) == 0.20               # 20% dilution

if __name__ == "__main__":
    print(f"{'draft':<24} {'chars':>5}  recipe arith orig finish clarity  total")
    for name, text in DRAFTS.items():
        assert 1 <= len(text) <= 1000, (name, len(text))
        s = SCORES[name]
        print(f"{name:<24} {len(text):>5}  {s[0]:>6} {s[1]:>5} {s[2]:>4} {s[3]:>6} {s[4]:>7}  {sum(s):>5}")
    best = max(DRAFTS, key=lambda n: sum(SCORES[n]))
    print(f"\nRound-1 best: {best} ({sum(SCORES[best])}/25, {len(DRAFTS[best])} chars)")
    print("A wins on measured parts, explicit totals and the fullest practical finish;")
    print("C is more lyrical, B friendlier, but A is easiest to mix exactly.")
