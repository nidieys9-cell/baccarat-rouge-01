#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt."""

import os

TEXT = """Baccarat Rouge 540 at home - original, from public notes, on a saffron-amberwood-fir balsam spine.

Concentrate, 10 ml (1 part = 0.1 ml):
Top: safranal 1% 3 parts; jasmine absolute 10% 6.
Heart: Hedione (jasmine air) 20; Iso E Super (amberwood) 42; Ambrox Super (ambergris) 12.
Base: fir balsam absolute 5; Virginia cedarwood 4; ethyl maltol 10% (sugar cane) 5; Evernyl (oakmoss substitute) 1; dipropylene glycol 2. Total 100 parts.

Warm fir balsam/ethyl maltol until fluid; add cedar, Evernyl, Ambrox, then Iso E Super/Hedione; jasmine/safranal last. Rest 7 days, balsam anchoring amberwood.

Dilute 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml, 20% parfum (safranal ends at 0.006%). Macerate 4-6 weeks in dark glass, shake daily week 1, then weekly. Strip-test: settled when saffron softens, alcohol fades, one sweet amber cloud remains. Chill 24 h; coffee-filter if cloudy.

Wear 2-3 sprays on pulse points, unrubbed. Patch-test first. Store cool/dark; use within a year."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
