# How the move alphabet changes the choice between L10 and L1000

Use the same 63 selected four-strand inputs, prices and inverse pair
allowance as in [Braid growth](BRAID_GROWTH.md). Permit removal of
either outermost strand when its outer generator occurs exactly once.
See [the reflection argument](FIFTH_STRAND.md). No stabilization.
Rotations cost zero. Other moves cost one, plus 10 or 1000 for a switch.

The earlier right-end-only study certified at least 46 disagreements.
With both ends available, **exactly six** words require three switches
for L10 and two for L1000. They are 11a_44, 13a_118, 13a_200, 13a_254,
13a_3162 and 13a_3246. Both objectives require two switches on the
remaining 57. Two-switch solutions got shorter for 60 inputs, saving
616 moves in total. Of the 63 stored shortest two-switch paths, 57
use no insertion. These counts refer to this finite graph and a
selected sample. They give no frequency estimate for arbitrary knots.

For 13a_118, a shortest two-switch solution takes 33 moves and costs
53 or 2033. A shortest three-switch solution takes 14 moves and costs
44 or 3014. The preferred CC count still depends on the price.

## Reproduction

Run from the UnknotDB root with Python 3 and Rust installed.

    python3 -I findings/projection-gap-2026-12/reprice.py

[Checker](reprice.py) · [Traces](reprice.jsonl) · [Search](bounded.rs)

The checker replays 73 witnesses and runs 136 searches. For each input
it rules out one or fewer switches and verifies the two-switch minimum
length. A word of length n needs three destabilizations and at least
(n - 3) / 2 cancellations. Thus k switches cost at least (n + 3) / 2
+ 11k under L10. This eliminates all higher counts directly for 53
inputs. For ten, the checker also verifies the shortest path under
a three-switch cap, then excludes four or more by the same bound.
All two-switch witnesses cost less than 3000 under L1000.
