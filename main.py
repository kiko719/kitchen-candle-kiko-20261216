#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Stdlib only. Writes one recipe (1-1000 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output. Built only from the public notes (rich mahogany, black
teakwood, dark oak, frosted lavender); this is my own blend, never the
proprietary formula.
"""
import os
from pathlib import Path

# --- Weighable amounts (grams) -------------------------------------------
WAX_G = 200            # soy container wax
FRAGRANCE_G = 20       # total fragrance oil = 10% load on the wax weight
# Fragrance split by public note; must sum exactly to FRAGRANCE_G.
BLEND_G = [
    ("rich mahogany oil", 7),
    ("black teakwood oil", 6),
    ("frosted lavender oil", 4),
    ("dark oak oil", 3),
]
WICK = "one tabbed CD-12 cotton wick (~1 g)"
JAR = "a 240 ml heat-safe jar (~7 cm wide)"

assert sum(g for _, g in BLEND_G) == FRAGRANCE_G, "blend must sum to load"
assert FRAGRANCE_G * 10 == WAX_G, "fragrance load must be exactly 10% of wax"
TOTAL_G = WAX_G + FRAGRANCE_G  # 220 g pour


def build_text() -> str:
    blend = ", ".join(f"{g} g {name}" for name, g in BLEND_G)
    lines = [
        "Frost Over Dark Wood - an inspired-by Mahogany Teakwood candle",
        "",
        "My own blend from the public notes only, not the proprietary "
        "formula: frosted lavender opens cold, then rich mahogany, black "
        "teakwood and dark oak settle warm and dry.",
        "",
        f"You need {WAX_G} g soy container wax and {FRAGRANCE_G} g "
        f"fragrance oil, a 10% load on the wax: {blend} (parts add up to "
        f"{FRAGRANCE_G} g). Plus {WICK} and {JAR}. Total pour: {WAX_G} + "
        f"{FRAGRANCE_G} = {TOTAL_G} g.",
        "",
        "1. Stick the wick at the jar's centre; hold it straight with a "
        "clothespin on the rim.",
        "2. Melt wax in a jug in simmering water to 75 C, never direct "
        "flame.",
        "3. Off heat, cool to 65 C; stir in the oils slowly for 2 "
        "minutes to bind.",
        "4. Pour near 57 C, slowly down the side; tap out bubbles, leave "
        "overnight.",
        "5. Cure 7-10 days before first burn, so the woods deepen.",
        "",
        "Safety: trim wick to 6 mm before each burn, max 4 hours, never "
        "leave it unattended.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build_text()
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, cap is 1000"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
