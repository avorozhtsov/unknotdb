# Seifert graph bounds and verified paths

**The knot in the 24-crossing diagram `kf106_sh-1_tw-2` has u = 5.**
The archived entry also carries the label `S_24_d1215_D3_chiral`. The
[Zenodo v8 table](https://doi.org/10.5281/zenodo.24628415) recorded a lower
bound of five and no upper. The linked sequence gives the matching upper.

**The knot in the 120-crossing diagram `T_13_9_2_6` has u = 54.**
Here the tabulated lower was 34. The remaining 14 entries also strengthen
their recorded lower bounds and provide full upper-bound sequences.
Neither snapshot lists a numerical upper in the fields checked. These comparisons concern the supplied diagrams and
records. They imply no priority claim, identification with another knot
or minimality of diagram size or path length.

| Record | PD size | v8 lower | Verified lower | Upper and proof | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [kf106_sh-1_tw-2](kf106_sh-1_tw-2.json) | 24 | 5 | 5 | [5](../../certs/unknotting_number_le/1f28b5ac9e9b0335.cert) | 31 | 81 | 5031 |
| [kf121_sh-1_tw-3](kf121_sh-1_tw-3.json) | 48 | 4 | 8 | [9](../../certs/unknotting_number_le/dd2bb160e0018256.cert) | 57 | 147 | 9057 |
| [T_13_9_2_6](T_13_9_2_6.json) | 120 | 34 | 54 | [54](../../certs/unknotting_number_le/83ca76b89bf18b7f.cert) | 147 | 687 | 54147 |
| [flip_n11_p3_s3](flip_n11_p3_s3.json) | 61 | 3 | 4 | [15](../../certs/unknotting_number_le/30eef3306951c069.cert) | 61 | 211 | 15061 |
| [flip_n11_p3_s4](flip_n11_p3_s4.json) | 74 | 6 | 9 | [19](../../certs/unknotting_number_le/ae8f7ab77bf249bd.cert) | 82 | 272 | 19082 |
| [flip_n13_p3_s3](flip_n13_p3_s3.json) | 71 | 4 | 5 | [18](../../certs/unknotting_number_le/e9899ea3725daee0.cert) | 68 | 248 | 18068 |
| [flip_n13_p3_s4](flip_n13_p3_s4.json) | 86 | 6 | 11 | [23](../../certs/unknotting_number_le/50dc59ddbdaf6ec4.cert) | 97 | 327 | 23097 |
| [flip_n13_p5_s4](flip_n13_p5_s4.json) | 116 | 6 | [11](isotopy/flip_n13_p5_s4.txt) | [35](../../certs/unknotting_number_le/b28d1751fc984156.cert) | 138 | 488 | 35138 |
| [flip_n15_p3_s3](flip_n15_p3_s3.json) | 81 | 3 | 6 | [21](../../certs/unknotting_number_le/1c02996f00395614.cert) | 84 | 294 | 21084 |
| [flip_n15_p5_s3](flip_n15_p5_s3.json) | 114 | 3 | [6](isotopy/flip_n15_p5_s3.txt) | [34](../../certs/unknotting_number_le/55f7566208025a2d.cert) | 112 | 452 | 34112 |
| [flip_n17_p3_s3](flip_n17_p3_s3.json) | 91 | 4 | 7 | [24](../../certs/unknotting_number_le/a11fa5c9b894dbcd.cert) | 89 | 329 | 24089 |
| [flip_n19_p3_s3](flip_n19_p3_s3.json) | 105 | 5 | [8](isotopy/flip_n19_p3_s3.txt) | [27](../../certs/unknotting_number_le/0124b682215b3e17.cert) | 106 | 376 | 27106 |
| [flip_n19_p3_s4](flip_n19_p3_s4.json) | 122 | 10 | 17 | [35](../../certs/unknotting_number_le/86cc6fdd014e1c39.cert) | 133 | 483 | 35133 |
| [flip_n21_p3_s4](flip_n21_p3_s4.json) | 136 | 12 | 19 | [40](../../certs/unknotting_number_le/bf15a4468aadd2d7.cert) | 149 | 549 | 40149 |
| [flip_n23_p3_s3](flip_n23_p3_s3.json) | 122 | 5 | 10 | [33](../../certs/unknotting_number_le/9c2c2b8f3493872f.cert) | 121 | 451 | 33121 |
| [flip_n25_p3_s3](flip_n25_p3_s3.json) | 132 | 6 | 11 | [36](../../certs/unknotting_number_le/2c8cbcc929a050f6.cert) | 141 | 501 | 36141 |

## A 34-change path with lower L10 for flip_n15_p5_s3

The [34-change certificate](../../certs/unknotting_number_le/55f7566208025a2d.cert)
takes 112 moves. It saves 19 moves relative to the [c630a7c path](history/flip_n15_p5_s3-c630a7c.txt).
L1000 falls from 34,131 to 34,112. At L10 the new path costs 452,
below both the previous 471 and the [35-change alternative](alternatives/flip_n15_p5_s3-L10.txt)
at 460. The checker retains and verifies all three paths.

The promising path was found by trying all 32 continuations.
None of the four learned rankings put it among their first four.
The search took a 45-change candidate down to 34 changes in 116
moves. Local reordering then removed another four moves.

## Shorter witness for flip_n15_p5_s3

The [previous proof](history/flip_n15_p5_s3-d219f84.txt) took 133
moves. Reordering reductions near a selected pair or triangle reduced
that to 131 moves with the same 34 changes. This gives L10 of 471 and
L1000 of 34,131. The [35-change alternative](alternatives/flip_n15_p5_s3-L10.txt)
won at L10 with 460 at c630a7c. No change to the upper bound follows.

## Lower costs after 2b22276

For the 132-crossing diagram `flip_n25_p3_s3` the new interval is
**11 ≤ u ≤ 36**. Starting from an older 39-change schedule, a learned
ranking trained on the outcome of short continuations found a path
with 36 changes in 143 moves. Further search removed two moves.
On `flip_n21_p3_s4` a ranking trained on immediate cost saved one move.
The [former certificates](history/) retain the full proof history.

| Record | CC | Moves | ΔL10 | ΔL1000 |
| --- | ---: | ---: | ---: | ---: |
| [flip_n21_p3_s4](flip_n21_p3_s4.json) | 40 → 40 | 150 → 149 | -1 | -1 |
| [flip_n25_p3_s3](flip_n25_p3_s3.json) | 37 → 36 | 133 → 141 | -2 | -992 |

The [alternative path](alternatives/flip_n15_p5_s3-L10.txt) for
`flip_n15_p5_s3` uses 35 changes in 110 moves. Its L10 is **460**
compared with 473 for the 34-change certificate at d219f84. The latter had
the stronger upper bound and lower L1000 (34,133 versus 35,110).
The checker replays both on the same ordered diagram. These are
verified costs without a claim of optimality.

## Shorter witnesses after d5c221b

Six reductions at 2b22276 took 13 fewer moves in total. All six upper
bounds stay the same. Each omitted move saves one at both prices.
The [history](history/) directory retains the exact signed paths
used in the comparison.

| Record | CC | Moves | ΔL10 | ΔL1000 |
| --- | ---: | ---: | ---: | ---: |
| [flip_n11_p3_s3](flip_n11_p3_s3.json) | 15 → 15 | 62 → 61 | -1 | -1 |
| [flip_n11_p3_s4](flip_n11_p3_s4.json) | 19 → 19 | 83 → 82 | -1 | -1 |
| [flip_n13_p3_s4](flip_n13_p3_s4.json) | 23 → 23 | 100 → 97 | -3 | -3 |
| [flip_n13_p5_s4](flip_n13_p5_s4.json) | 36 → 36 | 127 → 125 | -2 | -2 |
| [flip_n15_p3_s3](flip_n15_p3_s3.json) | 21 → 21 | 86 → 85 | -1 | -1 |
| [flip_n25_p3_s3](flip_n25_p3_s3.json) | 37 → 37 | 138 → 133 | -5 | -5 |

For flip_n11_p3_s3 a learned ranking chose between two local edits
of the previous schedule. The other five paths came from exploratory
searches mixing learned decisions with random changes to the order
of reductions. Four of those also tried different starting schedules
and reused compatible moves from other paths on the same diagram.
These are feasibility results. The search does not prove minimal length.

## Reordering diagram reductions after c9e5e30

Eleven upper bounds decreased and two witnesses became shorter at the
same number of changes. The table compares the same ordered diagrams
with their [previous proofs](history/). Negative deltas mean lower costs.

| Record | CC | Moves | ΔL10 | ΔL1000 |
| --- | ---: | ---: | ---: | ---: |
| [flip_n11_p3_s3](flip_n11_p3_s3.json) | 15 → 15 | 70 → 62 | -8 | -8 |
| [flip_n11_p3_s4](flip_n11_p3_s4.json) | 20 → 19 | 91 → 83 | -18 | -1008 |
| [flip_n13_p3_s3](flip_n13_p3_s3.json) | 19 → 18 | 66 → 68 | -8 | -998 |
| [flip_n13_p3_s4](flip_n13_p3_s4.json) | 24 → 23 | 100 → 100 | -10 | -1000 |
| [flip_n13_p5_s4](flip_n13_p5_s4.json) | 38 → 36 | 137 → 127 | -30 | -2010 |
| [flip_n15_p3_s3](flip_n15_p3_s3.json) | 21 → 21 | 98 → 86 | -12 | -12 |
| [flip_n15_p5_s3](flip_n15_p5_s3.json) | 35 → 34 | 123 → 133 | +0 | -990 |
| [flip_n17_p3_s3](flip_n17_p3_s3.json) | 26 → 24 | 97 → 89 | -28 | -2008 |
| [flip_n19_p3_s3](flip_n19_p3_s3.json) | 28 → 27 | 109 → 106 | -13 | -1003 |
| [flip_n19_p3_s4](flip_n19_p3_s4.json) | 37 → 35 | 125 → 133 | -12 | -1992 |
| [flip_n21_p3_s4](flip_n21_p3_s4.json) | 42 → 40 | 162 → 150 | -32 | -2012 |
| [flip_n23_p3_s3](flip_n23_p3_s3.json) | 34 → 33 | 119 → 121 | -8 | -998 |
| [flip_n25_p3_s3](flip_n25_p3_s3.json) | 38 → 37 | 144 → 138 | -16 | -1006 |

We changed when triangles slide and when crossings disappear. During
search we first considered only the projection, then placed crossing
changes to make each slide and deletion legal. Every proof specifies the
actual moves on the signed diagram. The checker replays the entire
sequence from the source PD, including the crossing renumbering after
each deletion. No optimality or priority claim follows from this search.

For flip_n15_p3_s3 revision d5c221b shortened the earlier neural path
at 21 changes from 98 to 86 moves. Its L10 was 296, below both the prior 308 and the
304 of the 22-change path. For flip_n15_p5_s3 the reduction from 35 to
34 changes costs ten extra moves, leaving L10 unchanged on the two
registered paths. The original data sources have no numerical upper
for these thirteen records in the fields checked.

## Wider search after 93400d0

The following upper bounds improved relative to the preceding RF proofs.
The source snapshots list no numerical upper for these diagrams.

| Record | Old CC | New CC | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [flip_n11_p3_s3](flip_n11_p3_s3.json) | 16 | 15 | 70 | 220 | 15070 |
| [flip_n15_p3_s3](flip_n15_p3_s3.json) | 22 | 21 | 98 | 308 | 21098 |
| [flip_n15_p5_s3](flip_n15_p5_s3.json) | 37 | 35 | 123 | 473 | 35123 |

Another 9 records kept their CC counts with shorter paths.
Each change preserves the prior certificate in [history](history/).
The verifier follows the chain of hashes back to the first path.

We tested 32 matching seeds with and without a learned crossing policy
on twelve related diagrams. For each seed, the two searches used a
beam of 42 and up to five slide phases per switch. Only the learned
search reached 21 changes for flip_n15_p3_s3 in this comparison.
Its seed 524 supplied the accepted 98-move trace verbatim. The cost
fell from 22,084 to 21,098 at L1000 but rose from 304 to 308 at L10.
The final refinement pooled prefixes from both methods and the previous
certificates. This comparison covers one family and a finite search
budget. It does not imply optimality or literature priority.

## Narrower interval for flip_n13_p5_s4

The 116-crossing diagram has **10 ≤ u ≤ 35**. The
[35-change certificate](../../certs/unknotting_number_le/b28d1751fc984156.cert)
uses 12 R1 deletions, 52 R2 deletions and 39 R3 moves in addition to
the 35 crossing changes. It ends at one circle in 138 moves.
L1000 drops from 36,125 to 35,138. For L10 the
[previous certificate](history/flip_n13_p5_s4-bf54568.txt)
remains cheaper at 485 versus 488. The verifier checks both.

The search tried all 32 continuations of an older path. At seed 4202
candidate 09 went from 42 to 35 crossing changes after 1,900 trials.
None of the twelve learned rankings selected it among their first four
at L1000. A separate search shortened the result from 144 moves to 138
without changing CC.

The previous interval was 10 to 36. RF revision 877f241 gave
9 to 39 and c9e5e30 gave 10 to 38. The source table listed a lower bound of six
and no upper. The earlier 38-change path took 137 moves. Both a learned
policy and a size-based search reached 38 changes. A further search
starting from prefixes of both sets of paths shortened the witness.
The previous certificates remain in [history](history/).

The Kawamura–Lobb interval for this diagram is [−32, −18]. Apply
[Collari, Theorem 3](https://arxiv.org/pdf/1707.03424#page=3) to the
mirror. Its writhe is −26. Of 59 Seifert circles, 51 have only negative
crossings and eight see both signs. The connected graph has no entirely
negative component. Merge parallel edges, retaining a negative edge
only when all its crossings are negative. There is such an edge between
two neutral vertices, the circles containing arcs 13 and 122 of the
source PD. Hence δ₋ = 1. The mirror satisfies

    s ≥ −26 − 59 + 2 × 51 − 2 × 0 + 2 × 1 + 1 = 20.

Thus u ≥ 10 by the slice genus bound below. Mirroring preserves the
number of switches required. The upper certificate starts on the
original diagram after cyclic arc relabeling.

## Revisions after d89c9ae

The [fixed projection proof for kf121](fixed/README.md) certifies that
nine changes are necessary and sufficient when all switches come first.
The new direct path uses 57 moves, down from 85. The unrestricted
interval remains 8 to 9.

Four previous RF upper bounds fell. They were 23, 20, 27 and 39 on
flip_n11_p3_s4, flip_n13_p3_s3, flip_n17_p3_s3 and flip_n25_p3_s3,
respectively. At 877f241 they became 20, 19, 26 and 38. Nine other records retained
their CC counts with shorter paths. Because a certificate ID depends
on its subject and claim, the active path keeps its filename. The
[previous certificates](history/) are preserved byte for byte. Each
replacement names the prior SHA-256 in its supersedes field. The checker
replays every version. Some older paths still have a lower L10.

## Lower bounds

Smooth every crossing coherently with the orientation. Let V count the
resulting circles and w be the signed writhe. Form a graph on these circles
with one edge per original crossing, carrying its sign. Let P and M count
connected components retaining only positive or only negative edges,
respectively. Count isolated vertices in both graphs. The
[Kawamura–Lobb inequalities, Lobb Theorem 1.10](https://arxiv.org/pdf/0908.2745#page=3)
and the Rasmussen slice genus bound give

    w − V + 2P − 1 ≤ s(K) ≤ w + V − 2M + 1
    |s(K)| ≤ 2 g₄(K) ≤ 2 u(K).

Each crossing change gives a genus-one cobordism by two saddles. Stack
these cobordisms and cap the unknot to obtain the last inequality.
Reversing the crossing sign convention reflects the interval about zero
and preserves the bound on u.

For kf106 the counts (w, V, P, M) are (−12, 5, 4, 2), giving s = −10.
For `T_13_9_2_6` they are (−118, 11, 10, 1), giving −110 ≤ s ≤ −108.
The path uses 54 changes in 147 moves. Hence the slice genus and
unknotting number both equal 54 and s = −108 in this convention.
This proof uses only the PD. It needs no identification with a twisted
torus braid or classification of that family.

For kf121 the counts are (−20, 9, 3, 3), giving −24 ≤ s ≤ −16. In particular
8 ≤ u ≤ 9 for the literal 48-crossing diagram, even though its archive
filename starts with S_45. The 13 flip records form one related group
for train/test separation.

## Verification

Follow the [offline checks and source audit](../README.md). The checker
rebuilds each graph, verifies the diagram against the certificate with
only a cyclic arc shift, and runs the Rust move verifier through the last
circle. Each move costs one, with an extra 10 or 1,000 per switch.
The register selects a path by CC then length. A different path may give
a smaller L10.

Source diagrams and reference data by Werner Alois Stanggassinger and
Claude Code (Anthropic), [October corpus](https://knot-structures.stainlesssteel4u.de/data/)
and [Zenodo v8](https://doi.org/10.5281/zenodo.24628415), under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RF Knots
extracted the diagrams, relabeled arcs, computed the bounds and produced
the move sequences.

## Shorter path after c197331

The commute-v1 search restarted from a historical 22-change sequence. The
bigon heuristic, neural ranking and exact evaluation of both proposals all
reached these costs. At 21 changes, flip_n15_p3_s3 went from [the previous
85 moves](history/flip_n15_p3_s3-c197331.txt) to 84. L10 fell from 295 to
294 and L1000 from 21,085 to 21,084. The interval for u is unchanged.

## Lower bounds after changing the projection

The isotopy files use the same initial diagram as each upper certificate.
Every move has zero crossing-change cost. The verifier checks the full
sequence against the target PD. For this target or its mirror the checker
reconstructs the signed Seifert graph. We use [Collari, Theorem 3](https://arxiv.org/pdf/1707.03424#page=3)
and the [slice genus bound](https://arxiv.org/pdf/math/0402131).

    2u ≥ s ≥ w − V + 2(V₋ − ℓ₋ + δ₋) + 1

Here V counts smoothing circles, V₋ counts vertices incident only to
negative edges and ℓ₋ counts components made entirely of such vertices.
Each graph is connected. Merge parallel edges, calling the result negative
only if every crossing is negative. A negative edge joining two neutral
vertices sets δ₋ to one, otherwise it is zero. Mirroring preserves u.
The JSON records retain the original lower calculation under
`lower_on_input` and give all target counts under `lower_bound`.

The bound on the mirror of the new diagram rises to 22 for
[flip_n13_p5_s4](isotopy/flip_n13_p5_s4.txt), 12 for
[flip_n15_p5_s3](isotopy/flip_n15_p5_s3.txt) and 16 for
[flip_n19_p3_s3](isotopy/flip_n19_p3_s3.txt).
The three resulting lower bounds on u are 11, 6 and 8.
The calculations on the original projections above still hold.
