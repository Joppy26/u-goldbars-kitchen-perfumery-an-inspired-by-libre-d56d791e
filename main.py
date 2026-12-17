#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry to /output/entry.txt (or a chosen path)."""

import os
import sys
from pathlib import Path

ENTRY = """Kitchen Perfumery: Libre-inspired, original blend for one small bottle
Weigh with a 0.01-gram scale into a clean 30ml spray bottle.
Top: lavender oil 0.8g, mandarin oil 0.5g, blackcurrant bud absolute 0.2g, petitgrain oil 0.4g.
Heart: lavender oil 0.6g, orange blossom absolute 0.7g, jasmine absolute 0.5g.
Base: white musk accord 0.6g, vanilla absolute 0.5g, cedarwood oil 0.4g, ambroxan/amber accord 0.3g (beginner stand-in for ambergris).
Add perfumer's ethanol 24.5g last; ingredients total 30.0 grams. Cap tightly and shake gently for 30 seconds until clear. Macerate 14 days in a cool, dark cupboard, shaking briefly each day, then rest 2 days before first spray.
Safety: patch-test one spray on your inner forearm, wait 24 hours, and do not use it if redness or itching appears."""


def main() -> None:
    output = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
