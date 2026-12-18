# Build log — barista cold brew concentrate

Gate (from kit competition.yaml / RULES.txt): `/output/entry.txt` UTF-8,
1-180 characters, not only whitespace. Judge: specialty coffee roaster;
exact grams + grind cue + steep time + dilution ratio + one anti-bitterness
secret, ratio precision, repeatability, flavor balance, crystal-clear steps.
Repo must be created after the competition opened (2026-12-17T08:34Z),
OSI license, transcripts required.

## Candidates considered (~10, lengths measured)
1. 100g/500g 1:5, breadcrumb grind, fridge 18h, never squeeze (bitter fines),
   serve 60g+120g 1:2 — 206 chars, over gate, trimmed.
2. Same + strain twice + "Sour? +2h" fix — 191, over.
3. "1:5 Concentrate:" title + 4C filtered water + 1:15 served cup — 195, over;
   title/meta wastes bytes at this cap.
4. 80g/560g 1:7, sift fines, dilute 1:1 to 1:14 — 187, over; weaker
   concentrate identity.
5. 90g/540g 1:6, discard last cloudy 30g sediment — 176, fits; secret is
   wasteful and harder to repeat exactly.
6. Bloom step (100g water, 1 min) + sift — 185, over; bloom is hot-brew logic.
7. Numbered 5 steps, sift-first secret — 182, near miss; became the winner's
   skeleton.
8. Pinch-of-salt secret — dropped: first idea, stock line, taste-masking not
   extraction control.
9. Sediment-rest secret — dropped: generic, already the obvious move.
10. Winner skeleton + max-20h extraction bound + sour fix — fits with the
    full budget spent on parameters, no anecdote/meta/QC labels.

## Winner
Numbered steps, exact parameters (100g/500g = 1:5, 20s sift, 10s stir,
fridge 18h, max 20h bound, 60g+120g = 1:2 serve), secret as a mechanism
(sift out fines = bitterness; never squeeze), one-line fix (sour -> +2h).
Lessons applied: formula = complete ready-to-use artefact, sequential steps,
exact parameters, calculated extraction bound, Fixes line, full byte budget,
no anecdote/meta.

Revision after first test (178 chars): spent the last 2 bytes on flavor
balance — "cold water" became "filtered water" and "never squeeze" became
"no squeeze" — landing at exactly 180/180 characters, then re-tested.

## Tests
- Two runs to separate temp dirs, byte-identical output, length in gate.
- Negative test: guard rejects blank / over-length / multi-line /
  missing-required-part text.
