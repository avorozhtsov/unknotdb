# Eight more flip diagrams

The October corpus and Zenodo v8 snapshots have no numerical upper
bound in the fields checked. Each path runs from the given ordered
diagram to one circle. Seven lower bounds reproduce the v8 values. One improves on v8.
These intervals leave the exact unknotting numbers open.

| Source | PD size | Method | Lower | Upper and proof | Moves | L10 | L1000 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| [flip_n5_p3_s2](flip_n5_p3_s2.json) | 20 | Fox mod 61 | 2 | [5](../../certs/unknotting_number_le/009815d173a53bb7.cert) | 23 | 73 | 5023 |
| [flip_n9_p3_s3](flip_n9_p3_s3.json) | 51 | Seifert graph | 3 | [11](../../certs/unknotting_number_le/1c6a309c4459c3f8.cert) | 57 | 167 | 11057 |
| [flip_n13_p3_s2](flip_n13_p3_s2.json) | 56 | Fox mod 51169 | 2 | [15](../../certs/unknotting_number_le/a45e1ffcef71a03a.cert) | 59 | 209 | 15059 |
| [flip_n17_p3_s2](flip_n17_p3_s2.json) | 72 | Fox mod 67 | 2 | [21](../../certs/unknotting_number_le/002778d78a6c78d0.cert) | 64 | 274 | 21064 |
| [flip_n19_p3_s2](flip_n19_p3_s2.json) | 79 | Fox mod 7634353 | 2 | [24](../../certs/unknotting_number_le/10055ebdd9c04e31.cert) | 71 | 311 | 24071 |
| [flip_n13_p5_s2](flip_n13_p5_s2.json) | 87 | Fox mod 79 | 2 | [27](../../certs/unknotting_number_le/d28b9ced6f35e69d.cert) | 81 | 351 | 27081 |
| [flip_n13_p5_s3](flip_n13_p5_s3.json) | 100 | [Isotopy](isotopy/flip_n13_p5_s3.txt) | 5 | [29](../../certs/unknotting_number_le/0c7b5d21015a4afd.cert) | 109 | 399 | 29109 |
| [flip_n23_p3_s2](flip_n23_p3_s2.json) | 95 | Fox mod 137 | 2 | [29](../../certs/unknotting_number_le/bf3d66d52ffe4f34.cert) | 86 | 376 | 29086 |

For each s2 record, the dimension of the Fox coloring space over
the indicated prime field is three. Reidemeister moves preserve the
dimension. Equating the two incoming colors gives a common subspace
of codimension at most one before and after a crossing change. The
unknot has dimension one, so at least two changes are necessary.
The [checker](../../tools/check_findings.py) tests primality and
computes rank over the field by elimination.

For the s3 diagrams use the [Seifert graph calculation](../seifert-2026-12/README.md)
on the input diagrams to obtain three and four. The search generated reduction
schedules and assigned crossing changes to make every move legal.
Both learned and random choices were tried. Only the signed paths
are needed for these upper bounds. See the [index](../README.md)
for sources, attribution and reproduction instructions.


## Shorter witness for flip_n9_p3_s3

The [previous path](history/flip_n9_p3_s3-d219f84.txt) used 11 changes
in 58 moves. Ranking alternative reduction schedules gave a path of
57 moves with the same CC, L10 of 167 and L1000 of 11,057. A separate
local search matched these costs. The upper bound remains 11.

## One fewer change for flip_n13_p3_s2

The [previous proof](history/flip_n13_p3_s2-c630a7c.txt) used 16
changes in 50 moves. The new path uses **15 changes in 59 moves**.
L10 falls from 210 to 209 and L1000 from 16,050 to 15,059. This
gives **2 ≤ u ≤ 15** for the knot represented by the 56-crossing PD.

Two models trained on immediate cost ranked the successful starting
schedule second and fourth out of 32. Ranking by actual starting
cost put it seventh. Continuing this 21-change candidate gave 15
changes in 60 moves. A further local search removed one move.

## Three more upper bounds

The new paths for flip_n13_p5_s2, flip_n13_p5_s3 and flip_n23_p3_s2
cost 27, 29 and 29 changes respectively. On flip_n13_p5_s3, continuing
a schedule selected by a learned model gave a path with 29 changes,
one fewer than the best of the shorter searches. Schedule selection
is only a search heuristic. The proofs require no neural network.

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

For [flip_n13_p5_s3](isotopy/flip_n13_p5_s3.txt), three triangle
slides give a diagram whose mirror has s at least 10. This raises
the lower bound on u from four to five.
