#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (make.fun judged-artifact entry).

Candidate selection: about ten drafts were compared against the judge brief
(exact grams, grind cue, steep time, dilution ratio, one anti-bitterness
secret, repeatability, plain ordered steps) inside the 180-character gate.
Generic drafts (salt pinch, sediment rest, squeeze-only warning) were dropped
as the first ideas thousands of entries would use. The winner spends the full
byte budget on numbered steps with exact parameters (100g/500g = 1:5, 20s
sift, 10s stir, fridge 18h with a max-20h extraction bound, 60g+120g = 1:2
serve) and a concrete mechanism for the secret: sifting out the fines that
cause bitterness, reinforced by never squeezing the filter, plus a one-line
fix (sour -> steep 2h longer). No anecdote or meta text.
"""
import os
import sys

ENTRY = (
    "1) Sift 100g breadcrumb-coarse coffee 20s (fines=bitter)+500g "
    "filtered water (1:5), stir 10s. 2) Fridge 18h, max20h. 3) Strain, "
    "no squeeze. 4) Serve 60g+120g water (1:2). Sour?+2h."
)

REQUIRED = ("100g", "500g", "1:5", "18h", "1:2", "breadcrumb-coarse")


def validate(text):
    """Gate guard: 1-180 chars, non-blank, single line, required parts."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1..180")
    for token in REQUIRED:
        if token not in text:
            raise ValueError(f"entry missing required part: {token}")
    return text


def main():
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"gate guard: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline
    return 0


if __name__ == "__main__":
    sys.exit(main())
