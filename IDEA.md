# Idea: Caught Mid-Disco

## The joke (readable in two seconds, at thumbnail size)
You opened the fridge at 3 a.m. and interrupted the party. A cheese wedge is
the DJ (headphones, hands frozen on two vinyl records over a cracker table),
a pickle in a party hat and an egg in a cracked-shell tutu freeze mid-dance,
a disco ball and string lights hang over the shelf-turned-dance-floor, music
notes hang in the air, the wall clock reads exactly 3:00 — and every food,
including the jam, milk, ketchup and mustard watching from the top shelf, is
staring wide-eyed straight at the viewer with a little "o" mouth and panic
sweat drops. The viewer is the human who just opened the door; that is the
story, told by the food itself with zero words.

## Why this scores
- On-subject instantly: fridge frame, shelves, crisper drawer, bulb light
  cone against dark teal night interior.
- One frame, one joke: "caught partying" needs no caption; big saturated
  silhouettes (green pickle / yellow cheese / cream egg) survive thumbnail
  shrinking.
- Concrete fridge-night detail only food would live: cheese DJing on
  crackers, egg's shell as a tutu, pickle's party hat, condiments as the
  audience on the shelf above.
- Deliberate light: single warm bulb cone spotlights the dance floor while
  the corners stay dark — the 3 a.m. door-open moment.
- Originality vs. the brief's examples: not a meeting, not a guard, not a
  cake in denial — a disco the viewer personally interrupts.

## Alternatives rejected
- Leftovers' board meeting: named in the brief, likely crowded in the field,
  and a table of seated foods reads slowly at thumbnail size.
- Milk standing guard / cake pretending untouched: also brief examples;
  single-character gags with weaker silhouettes.
- Pickles' poker game: named in the judge brief; cards/chips are small
  details that die at thumbnail size.
- Fridge as a tiny apartment with many rooms: collage-like, splits focus,
  violates the one-joke rule.

## Craft notes
Stdlib-only renderer (no PIL on the grader): shapes are scanline-filled at
2x supersampling and box-downsampled for anti-aliasing, then PNG-encoded via
zlib/struct. Flat colors keep the file ~49 KB, far under the 1 MiB gate, and
the output is byte-deterministic across runs.
