# Large mixed-sign diagrams · 13 December 2026

The table gives upper bounds from complete sequences ending in one circle.
The size is the number of crossings in the supplied projection. All six
intervals remain open. A dash in v8 means there is no matching archive
stem in the table. For the two matching stems the v8 upper field is null.
The [October archive](https://knot-structures.stainlesssteel4u.de/downloads/knot-corpus_2026-10-31.zip)
has no numerical upper in the two checked fields of any of the six files.
These comparisons are limited to those snapshots. We make no claim of
priority or of identification with knots catalogued under other names.

| Archive stem | Size | v8 lower | Verified interval | CC proof | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [UEBER_k3_s1p5](UEBER_k3_s1p5.json) | 595 | — | 2 ≤ u ≤ 127 | [127](../../certs/unknotting_number_le/7f240cec75cc9adf.cert) | 856 | 2,126 | 127,856 |
| [UEBER_k3_s3](UEBER_k3_s3.json) | 262 | — | 3 ≤ u ≤ 33 | [33](../../certs/unknotting_number_le/25abd32732517c53.cert) | 274 | 604 | 33,274 |
| [UEBER_k3_s4](UEBER_k3_s4.json) | 174 | — | 3 ≤ u ≤ 23 | [23](../../certs/unknotting_number_le/4bc65969aecd18b4.cert) | 168 | 398 | 23,168 |
| [ac_k3](ac_k3.json) | 96 | 2 | 2 ≤ u ≤ 6 | [6](../../certs/unknotting_number_le/e27b4c3761af6fd5.cert) | 68 | 128 | 6,068 |
| [gitter_d3_k6_s3p5_g0p1](gitter_d3_k6_s3p5_g0p1.json) | 226 | — | 9 ≤ u ≤ 26 | [26](../../certs/unknotting_number_le/55d368fb030738d6.cert) | 213 | 473 | 26,213 |
| [st121_k4](st121_k4.json) | 128 | 2 | 2 ≤ u ≤ 8 | [8](../../certs/unknotting_number_le/8e324320fc7c827a.cert) | 72 | 152 | 8,072 |

## Identity and verification

UEBER_k3_s3, UEBER_k3_s4 and gitter_d3_k6_s3p5_g0p1 all have the internal
name `myknot`. Each record is identified by the ZIP member, its SHA-256
and its full ordered PD. The archive flags st121_k4 as inconsistent.
We use its supplied diagram directly. Exact elimination on both
checkerboards gives determinant 30387272063039313409, matching the
corrected field. No other invariant supplied by the archive is needed.

The [checker](../../tools/check_findings.py) computes the absolute signature
and determinant on both checkerboards by rational symmetric elimination.
It combines the [signature bound](https://arxiv.org/pdf/1710.10530#page=1)
with a [Fox coloring](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398458/)
calculation. The coloring dimension over the indicated prime field is
invariant under Reidemeister moves. Requiring equal incoming colors at
one crossing costs at most one dimension and gives a common subspace
on either side of a crossing change. The unknot has dimension one.
The lower bound is the larger of half the absolute signature and the
coloring dimension minus one. See the [general instructions](../README.md)
for replay and source checks.

RF Knots large-pd-v1 first searches orders of deletions and triangle moves,
then assigns crossing changes. For UEBER_k3_s1p5 the width-128 ranking
found the schedule and integer optimization reduced 150 changes to 148
while preserving all 745 Reidemeister moves. The last search used L10.
For UEBER_k3_s4 the width-16 ranking first reached 23 changes in 201
moves. Further search shortened that path to 175 moves. A random selector
also reached 175 from the same 23-change start.

A later RF Knots search (suffix-cc-v1) delayed groups of deletions,
performed independent moves earlier and searched the remaining diagrams.
It shortened the UEBER paths in table order from 893, 282 and 175 moves
to 890, 279 and 173. The gitter path fell from 225 to 217. The four
CC counts are unchanged. The [original proofs](history/) are replayed
along with their replacements. Each JSON file links the previous proof
by hash and repository revision.

RF Knots sign-dp-v1 changed the order of moves on small groups of
crossings and optimized the placement of crossing changes by variable
elimination. For UEBER_k3_s1p5 this lowered the RF upper bound from
148 to 143. The new proof has 143 changes, 25 R1 deletions, 285 R2
deletions and 453 R3 moves. L10 fell from 2,370 to 2,336 and L1000
from 148,890 to 143,906. The lower bound remains two. See the
[prior path](history/UEBER_k3_s1p5-7a88d72.txt) for comparison.
At the same CC counts, UEBER_k3_s3, UEBER_k3_s4 and gitter now take
277, 169 and 212 moves, saving 2, 4 and 5 respectively.

In stride-v1 the search rerouted short groups of moves around earlier
triangle slides and recomputed the signs for each candidate. The RF
upper bound fell from [143](history/UEBER_k3_s1p5-cbf009e.txt) to 131 on
UEBER_k3_s1p5, from [34](history/UEBER_k3_s3-cbf009e.txt) to 33 on
UEBER_k3_s3 and from [28](history/gitter_d3_k6_s3p5_g0p1-cbf009e.txt)
to 26 on gitter. The new sequences use 869, 275 and 214 moves.
All three lower both L10 and L1000. For gitter two additional moves
save two crossing changes. The lower bounds are unchanged.
The exact sign optimization applies to each particular order of moves.
No claim of minimum CC follows from it.

The graft-v1 search shortened four sequences at fixed CC. The
UEBER_k3_s1p5 path saves 13 triangle moves against the
[869-step path](history/UEBER_k3_s1p5-99e1e2c.txt). It has 131 changes,
285 bigon deletions, 25 monogon deletions and 415 triangle moves.
UEBER_k3_s3, UEBER_k3_s4 and gitter each save one step.
Those paths lowered both L10 and L1000. The intervals for u stay
unchanged. See the [history](history/) for all four previous sequences.

The switch-time-v1 search improved the upper bound on UEBER_k3_s1p5
from [131](history/UEBER_k3_s1p5-0098eab.txt) to 128. A width-16
network ranked pairs of modified move orders by simulating where to
change crossings. Exact optimization assigned the changes for the
selected order. Seed 39117 first reached 128 changes in 871 moves.
Further edits produced the 859-move certificate.
L10 fell from 2,166 to 2,139 and L1000 from 131,856 to 128,859.
The lower bound remains two. The comparison is to our earlier proof.

Source data by Werner Alois Stanggassinger and Claude Code (Anthropic),
October corpus above and [Zenodo v8](https://doi.org/10.5281/zenodo.24628415),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RF Knots extracted
and relabeled diagrams, searched for paths and calculated bounds.

## Shorter path after c197331

The commute-v1 search rebuilt part of the schedule and then shortened it
again. Both stages evaluated both proposed orders. At 128 changes,
UEBER_k3_s1p5 went from [the previous 859
moves](history/UEBER_k3_s1p5-c197331.txt) to 857. L10 fell from 2,139 to
2,137 and L1000 from 128,859 to 128,857. The interval for u is unchanged.

## Lower upper bound after 7f4fa66

The route-mix-v1 search recombined local parts of reduction schedules and
recalculated the crossing changes. For UEBER_k3_s1p5, seed 71882 shortened
the 128-change route to 853 moves. Seed 75203 restarted there and reached
127 changes in 857 moves. The current certificate uses 127 changes and 856
moves. Compared with [the previous
certificate](history/UEBER_k3_s1p5-7f4fa66.txt), L10 fell from 2,137 to
2,126 and L1000 from 128,857 to 127,856. The verified interval is now 2 ≤ u
≤ 127.
