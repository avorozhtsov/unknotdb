# Four shorter crossing-change sequences · 13 December 2026

The arrows compare complete RF Knots paths on the same ordered diagrams.
The first three rows start from double-six-reduction-v1. The Lissajous
row starts from a direct six-change proof in triangle-lift-v1.
Each replacement has a verified predecessor. The two October fields
and v8 upper field were empty for each record. All intervals are open.
See the [exact switch counts on fixed projections](fixed/README.md)
for the effect of allowing earlier Reidemeister moves.

| Record | PD size | v8 lower | Independently checked | CC proofs | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [kf122_sh-1_tw-2.5](kf122_sh-1_tw-2.5.json) | 30 | 2 | 2 ≤ u ≤ 5 | [6](history/kf122_sh-1_tw-2.5-initial.txt) → [5](../../certs/unknotting_number_le/f1bcbdc1ef7c7dce.cert) | 32 → 37 | 92 → 87 | 6,032 → 5,037 |
| [kf308_helix_twist_t-3.75](kf308_helix_twist_t-3.75.json) | 32 | 4 | 4 ≤ u ≤ 8 | [9](history/kf308_helix_twist_t-3.75-initial.txt) → [8](../../certs/unknotting_number_le/50b7076206417636.cert) | 32 → 34 | 122 → 114 | 9,032 → 8,034 |
| [st_dn4_s150_x5z2d55](st_dn4_s150_x5z2d55.json) | 42 | 6 | 5 ≤ u ≤ 7 | [8](history/st_dn4_s150_x5z2d55-initial.txt) → [7](../../certs/unknotting_number_le/28563ebb07ad5026.cert) | 45 → 42 | 125 → 112 | 8,045 → 7,042 |
| [lj_4_7_11_ph0p785_1p571_0p000](lj_4_7_11_ph0p785_1p571_0p000.json) | 28 | 2 | 2 ≤ u ≤ 5 | [6](fixed/lj4711.txt) → [5](../../certs/unknotting_number_le/76711464e060267b.cert) | 26 → 45 | 86 → 95 | 6,026 → 5,045 |

For kf122, suffix-cc-v1 first reached five changes in [40 moves](history/kf122_sh-1_tw-2.5-6d433fa.txt).
In triangle-lift-v1 a learned ranking of route edits found a 39-move
path. Removing a redundant bigon insertion and deletion reduced it to 37.
The Lissajous five-change path starts with a triangle slide and an
insertion. Its direct six-change path costs less under L10. Both paths
are retained. The other two unrestricted paths come from suffix-cc-v1.

For kf122 and the Lissajous diagram the Fox coloring space over the field of three elements
has dimension three. A crossing change can reduce the dimension by
at most one, and the unknot has dimension one. For kf308 and st_dn4
the absolute signature is eight on both checkerboards, giving four
by the signature bound. See the [proof methods and replay instructions](../README.md).
For st_dn4, v8 lists six from the slice genus and tau. The checker
confirms that field in the snapshot and does not recompute tau.
Using that external lower bound gives the narrower interval [6, 7].

The source for kf308 is the member ending in
`S_32_d9_D3_chiral_m__m01_complete_invariants.json`. Its internal name
identifies this realization. Each record pins the full member, digest
and ordered diagram. The number of crossings describes that diagram.
No assertion of priority or identification under other names is made.

Source data by Werner Alois Stanggassinger and Claude Code (Anthropic),
[October corpus](https://knot-structures.stainlesssteel4u.de/downloads/knot-corpus_2026-10-31.zip)
and [Zenodo v8](https://doi.org/10.5281/zenodo.24628415),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RF Knots
relabeled edges, found sequences and checked bounds.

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

For [st_dn4](isotopy/st_dn4_s150_x5z2d55.txt), apply the formula
directly to the new orientation convention without reflecting the
diagram. This gives s at least 10 and independently certifies u ≥ 5.
The v8 entry reports a stronger bound of six from other methods.
