# Exact switch counts on four supplied projections

Let d(D) be the fewest crossing changes on the supplied diagram D
that yield an unknot, with all changes **before** any Reidemeister moves.
Every such witness gives an upper bound on u(K). Allowing Reidemeister
moves earlier can strictly improve that bound. Rows are zero-based in
the ordered PD. The crossing counts describe the input projections.

| Record | Crossings | d(D) and proof | Best interleaved CC | Subsets excluded | Fox survivors | Bracket tests |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [kf122](../kf122_sh-1_tw-2.5.json) | 30 | [6](kf122.txt) | 5 | 174,437 | 620 | 114 |
| [kf308](../kf308_helix_twist_t-3.75.json) | 32 | [8](kf308.txt) | 8 | 4,514,873 | 57,105 | 174 |
| [Lissajous 4,7,11](../lj_4_7_11_ph0p785_1p571_0p000.json) | 28 | [6](lj4711.txt) | 5 | 122,438 | 578 | 70 |
| [st_dn4](../st_dn4_s150_x5z2d55.json) | 42 | [7](stdn4.txt) | 7 | 6,220,768 | 12,097 | 328 |

The first and third examples prove u(K) < d(D). The second and fourth
leave open whether there is a gap. In particular, the seven changes
on st_dn4 are minimal for this projection. A six-change path using
earlier Reidemeister moves remains possible.

## Proof and replay

The four .txt files use the standard X certificate syntax. Each starts
with the indicated number of distinct switches followed only by
Reidemeister moves. The [checker](../../../tools/check_findings.py)
compares its ordered subject with the main proof and replays it to
one circle. The edge shift preserves row order.

Each site can be switched twice with no effect. Switches at distinct
sites commute. It therefore suffices to enumerate subsets. The
[enumerator](direct.rs) visits every subset of sizes zero through
d(D) − 1, including both signs, with one count check per size against
the binomial coefficient. It uses the [same two coloring arguments
and bracket normalization](../../seifert-2026-12/fixed/README.md)
as the earlier 48-crossing calculation. Here the Fox minor has
2N − 1 rows for an N-crossing diagram. No sign restriction or
published lower bound enters the enumeration.

The [coloring code](../../seifert-2026-12/fixed/colorings.rs)
checks that every required pivot is odd, works modulo 2⁶⁴ for the
first filter and checks every two-site update against a freshly
rebuilt matrix. Survivors are checked at t = 2 modulo 65,537.
The [bracket code](../../seifert-2026-12/fixed/bracket.rs) evaluates
the remaining cases at A = 3 modulo 65,537 without a state cutoff
or diagram deduplication. Every remaining case fails both unknot
normalizations. The successful switch set passes all three filters
as a positive control.

Follow the [repository replay instructions](../../README.md).
Per-size counts in each JSON file are triples in the same order as
the last three columns. They count every tested subset, including
the empty set, then those passing the Fox filter and then those
requiring a bracket calculation.
