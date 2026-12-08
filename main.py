#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: one vivid sentence (at most 180
characters) naming the single best real-world upgrade that turns a packet
of instant noodles into a restaurant-grade bowl.

The upgrade: white miso and cold butter whisked into the broth off the
heat — a real emulsion trick a chef respects, past the obvious egg.

Writes the sentence to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 180

# Facts the sentence is built on, kept as constants so the line and the
# check below cannot drift apart: the two ingredients, the off-heat step
# and the place the steam should remind the reader of.
INGREDIENTS = ("white miso", "cold knob of butter")
STEP = "Off the heat"
PLACE = "Sapporo ramen bar"

LINE = (
    "Off the heat, whisk a spoon of white miso and a cold knob of butter "
    "into the broth until it turns glossy and nutty, and the steam smells "
    "like a Sapporo ramen bar at midnight."
)


def main() -> None:
    if not all(i in LINE for i in INGREDIENTS) or STEP not in LINE or PLACE not in LINE:
        sys.exit("sentence no longer matches the stated upgrade")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"sentence must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
