# Verified findings

Each entry concerns the knot represented by the specified ordered planar diagram (PD).
The Rust verifier checks the upper bound by replaying the linked certificate to one
crossing-free circle. The [companion checker](../tools/check_findings.py) computes
the lower bound separately. Equality determines the unknotting number.
The comparisons refer to specific source records. They make no claim of priority,
minimal crossing number or identification under other names.

| Record and source PD | Prior recorded upper | Result | Verified path | Moves | L10 | L1000 |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| [kf340_spiral_amp0.1_freq1](kf340.json) | 4 | **u = 2** | [2 CC](../certs/unknotting_number_le/96732226a6629753.cert) | 33 | 53 | 2,033 |
| [lj_5_7_9_ph0p785_1p571_0p000](lj-579.json) | 3 | **u = 2** | [2 CC](../certs/unknotting_number_le/5f7e8190ed124b3f.cert) | 49 | 69 | 2,049 |
| [cosmic-love](cosmic-love.json) | absent | **u = 6** | [6 CC](../certs/unknotting_number_le/9ff477b990596447.cert) | 21 | 81 | 6,021 |
| [double-6](double-6.json) | withdrawn | **6 ≤ u ≤ 11** | [11 CC](../certs/unknotting_number_le/1eae4d90d50d8c07.cert) | 85 | 195 | 11,085 |

[Twenty-three uniform-sign diagrams](flat-2026-12/README.md) have exact
unknotting numbers. On 18 of them the certified paths also minimize total
moves, L10 and L1000 from the supplied diagram. The largest of the other
five projections has 151 crossings and a 188-move proof of **u = 70**.

[Four improved RF upper bounds](rerouted-2026-12/README.md) reduce
the number of crossing changes from 6 to 5 on kf122, from 9 to 8 on
kf308, from 8 to 7 on st_dn4_s150_x5z2d55 and from 6 to 5
on the 28-crossing Lissajous diagram. For kf122 and that Lissajous
diagram the [fixed-projection minimum](rerouted-2026-12/fixed/README.md)
is six, proving that earlier Reidemeister moves can save a change.

[Six large mixed-sign diagrams](large-2026-12/README.md) include
a 127-change path on the 595-crossing UEBER_k3_s1p5 projection,
a 23-change path on UEBER_k3_s4 and verified intervals of 2 to 6
for ac_k3 and 2 to 8 for st121_k4.

[Linking forms and two-change proofs](linking-2026-12/README.md) give
**u = 2** on ten ordered diagrams. For the 21-crossing Lissajous record
`lj_2_7_11_ph1p571_1p571_0p000` this closes the [1, 2] interval in v8.
The 37-move path starts by changing rows 9 and 15.

[Mixed-sign diagrams from 13 December](mixed-2026-12/README.md) add 58 records
with matching signature bounds and verified sequences. This includes
[gl_k4m2](mixed-2026-12/gl_k4m2.json) at u = 6 and
[gl_k4m3](mixed-2026-12/gl_k4m3.json) at u = 7, along with tw_k4 and tw_k5
at u = 3 and 52 related fleet records. Two further diagrams,
[kf373](mixed-2026-12/kf373_sh-0.625_tw+1.625.json) and
[st_dn5_s102](mixed-2026-12/st_dn5_s102_x4z3d55.json), both have u = 6.
Both source snapshots lack numerical
upper bounds for these records.

[Seifert graph bounds](seifert-2026-12/README.md) give **u = 5** for
`kf106_sh-1_tw-2` and **u = 54** for `T_13_9_2_6`. The same group
includes 8 ≤ u ≤ 9 for `kf121_sh-1_tw-3` and intervals for 13 related
`flip` records, including **11 ≤ u ≤ 35** for [flip_n13_p5_s4](seifert-2026-12/README.md#narrower-interval-for-flip_n13_p5_s4). A [revision of the reduction sequences](seifert-2026-12/README.md#reordering-diagram-reductions-after-c9e5e30)
lowers eleven of the thirteen flip upper bounds relative to c9e5e30.
The 16 records have no upper listed in either snapshot
in the fields checked.

[Eight more flip diagrams](flip-2026-12/README.md) have verified upper
bounds from 5 to 29 where both snapshots lack an upper. These include
a reduction from 16 to 15 changes for [flip_n13_p3_s2](flip-2026-12/README.md#one-fewer-change-for-flip_n13_p3_s2).
For the
[132-crossing diagram](seifert-2026-12/README.md#lower-costs-after-2b22276)
`flip_n25_p3_s3` the RF upper bound dropped from 37 to 36.

[Isotopies and signed Seifert graphs](seifert-2026-12/README.md#lower-bounds-after-changing-the-projection)
strengthen four flip lower bounds by one, including
[flip_n13_p5_s3](flip-2026-12/README.md#lower-bounds-after-changing-the-projection).
The [st_dn4 calculation](rerouted-2026-12/README.md#lower-bounds-after-changing-the-projection)
independently gives five, below the published six.

Each move costs one. A crossing change (CC) also costs the weight in L10 or L1000.
These lengths describe the recorded paths. The graph release has its own version
and import process. These entries can be verified directly from this checkout.

## kf340 · a strict improvement

The [October 2026 corpus](https://knot-structures.stainlesssteel4u.de/downloads/knot-corpus_2026-10-31.zip)
lists a strict upper bound of four for the [record also labeled S_20_d45_Z2_chiral](https://knot-structures.stainlesssteel4u.de/curve_viewer/knots/kf340_spiral_amp0.1_freq1.html).
Its historical search covered a different presentation with 40 crossings.
Our witness starts on the published 20-crossing PD. Four Reidemeister III moves
precede the switches at current indices 0 and 13. Replaying those slides is essential.

For the lower bound, the [Gordon–Litherland signature calculation](https://homepages.math.uic.edu/~kauffman/KFI.pdf)
gives absolute signature four with either checkerboard coloring. The checker
uses exact rational symmetric elimination and the oriented correction term.
[Murasugi's signature bound, Theorem 10.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/murasug2.pdf)
gives 2u ≥ |σ|. Thus the two-change witness is sharp.

## A 30-crossing Lissajous diagram with different CC and L10 preferences

The [October record](lj-579.json) for `lj_5_7_9_ph0p785_1p571_0p000`
lists three as its strict upper. Three other files under the same
`S_26_d1849_Z2_amphi` label already list two. The
[Zenodo v8 table](https://zenodo.org/records/24628415/files/u_bounds_data.json)
also gives two for the representative with phases 2p356 and 1p571.
This proof improves the specific October entry and requires no assumption
that the four diagrams represent the same knot. There is no claim of
a new best bound for the group.

| Path on this PD | CC | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: |
| [Switch original rows 1, 3, 6](lj-579-direct.txt) | 3 | 28 | **58** | 3,028 |
| [Insert two bigons first](../certs/unknotting_number_le/5f7e8190ed124b3f.cert) | 2 | 49 | 69 | **2,049** |

Indices start at zero. The second path adds two Reidemeister II pairs.
It switches crossing 30 at step 3 and current crossing 27 at step 14.
The latter is crossing 33 in the enlarged diagram. The path uses 28
slides and 17 bigon deletions, saving a move over the
[previous path](lj-579-ea1f26a.txt). These paths illustrate different rankings.
Only the CC minima below are proved. The direct trace is kept here as
a comparison because both paths have the same subject and certificate ID.

For each PD crossing X[a,b,c,d] impose b = d and c − b = q(a − b) on
edge colors in a prime field. Use q = t if d immediately precedes b and
q = 1/t otherwise. These are Alexander quandle relations. At t = −1
they are Fox colorings. For nonzero t the operation x * y = t x + (1−t)y
is idempotent, invertible in x and right self-distributive. These identities
give color-preserving bijections for the three Reidemeister moves. Equating
the incoming colors costs at most one dimension and makes all four colors
equal, giving a common subspace across a switch. At t = −1 over the field
of order 43, the original coloring dimension is three. The unknot admits
only constant colors, of dimension one. Thus two switches are necessary.

If all switches must precede the first Reidemeister move, three are necessary
and sufficient on this PD. The checker tries all 435 distinct pairs in
lexicographic order. The array in the JSON supplies a prime for each Fox
test. Four zeros select t = 2 modulo 11 instead. Each switched diagram has
coloring dimension at least two, ruling out the unknot. Switching the same
row twice returns the original knot. The direct path attains three.

## cosmic-love · a matching upper bound

The [v8 data](https://zenodo.org/records/24628415/files/u_bounds_data.json)
list a lower bound of six and no upper. All 21 crossings on the
[sculpture PD](https://knot-structures.stainlesssteel4u.de/curve_viewer/downloads/cosmic-love_complete_invariants.json)
are positive. Oriented smoothing gives ten circles. By
[Rasmussen, Theorems 1 and 4 and §5.2](https://arxiv.org/pdf/math/0402131),
the smooth slice genus is (21 − 10 + 1)/2 = 6. Each crossing change gives a
genus-one cobordism via two saddles. Stacking and capping gives smooth slice
genus at most u. The certificate attains six.

## double-6 · an open interval

The [authors' account of the withdrawal](https://zenodo.org/records/24628415/files/README.md)
explains why the historical value two was removed on 11 August 2026.
The search log counted 42 singletons and 861 pairs, its diagram field said
12, and the [deposited PD](https://zenodo.org/records/24628415/files/pd_codes.json)
has 78 crossings. The authors attributed the search block to a different knot.
The current comparison uses an empty upper-bound field.

For GF(4) with t²+t+1=0, assign colors to edges of each oriented X[a,b,c,d].
Require b=d and c+b=q(a+b) in color coordinates, with q=t when b precedes d
along the overpass and q=t⁻¹ otherwise. The Alexander quandle relations are
invariant under Reidemeister moves by idempotence, invertibility and
self-distributivity. Equating the two incoming colors at one crossing costs
at most one dimension and gives a common coloring subspace before and after a
switch. The diagram has dimension seven, including one constant dimension.
The unknot has dimension one, so six changes are necessary on any diagram.
The shortest witness retained here uses eleven changes. Its optimality is open.

The [85-move witness](../certs/unknotting_number_le/1eae4d90d50d8c07.cert)
uses 18 R1 deletions, 30 R2 deletions and 26 R3 moves alongside the 11
crossing changes. It saves one move relative to the
[previous proof](history/double-6-edb519d.txt), reducing L10 from 196 to
195 and L1000 from 11,086 to 11,085. The interval for u is unchanged.
The control search in RF Knots grow-rank-v1 kept the first two changes
and evaluated both proposed edits without neural ranking or R2 additions.
It reached this path at iteration 16,125 of 18,000 with seed 7805.

## Verify or add a finding

From the repository root, with Rust and Python 3.9 or later, run

```sh
cargo build --release --locked --manifest-path verifier/Cargo.toml
python3 -I tools/check_findings.py
```

The offline check also invokes rustc for the [fixed projection proof](seifert-2026-12/fixed/README.md). It recomputes each certificate ID, verifies its SHA-256,
compares the full ordered PD after the documented cyclic edge shift, runs the
Rust verifier and checks both bounds. For a source audit, put the original
files named by the JSON URLs into one directory under their URL basenames.
Run `python3 -I tools/check_findings.py --sources DIRECTORY`. This additionally
checks source hashes, archive members, diagrams and earlier bounds. A later
upstream edit can change a source hash.

1. Follow [CONTRIBUTING](../CONTRIBUTING.md) to file a content-addressed upper
   certificate. Retain superseded proofs. Use a source record identifier when
   a KnotInfo identity has not been proved.
2. Add one JSON entry alongside this index with source hashes, baseline,
   literal ordered PD, cyclic edge shift, lower-bound method and proof link.
   The shift subtracts a constant modulo twice the crossing count with labels
   starting at one. Record hypotheses separately. The checker here accepts
   unconditional proofs only.
3. Explain the comparison and lower-bound argument here, link the proof,
   and run the checks. Keep model training, timing and unsuccessful searches
   in the research repository.

Source diagrams and baseline data by Werner Alois Stanggassinger and Claude Code
(Anthropic), [Knot Structures](https://knot-structures.stainlesssteel4u.de/data/)
and [Zenodo v8](https://doi.org/10.5281/zenodo.24628415), under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This register extracts
records and relabels edges. RF Knots supplied the move sequences on 12 and 13 December
2026. The JSON retains each original certificate hash. The repository copies
clarify the record and claim attribution while preserving the moves.

[137 fixed braid projections](projection-gap-2026-12/README.md)
require three direct changes but admit two with diagram moves.
The signature bound certifies u = 2 for 68 of the closures.
The accompanying checker replays 274 paths and rules out 16,983 subsets.

[489 fourteen-crossing projections](projection-gap-2026-12/CENSUS14.md)
include K14a13867, where the direct minimum is four and the
unrestricted minimum is two. The other 488 require three direct
changes and have verified two-change paths with diagram moves.

[63 four-strand inputs](projection-gap-2026-12/BRAID_GROWTH.md)
require three changes under non-growing braid moves. One inverse-pair
insertion brings this to two. For 46 inputs the L10 optimum spends
more changes than the L1000 optimum in the enlarged graph.

[Temporary fifth strands](projection-gap-2026-12/FIFTH_STRAND.md)
resolve 11 cases at a switch budget unreachable with one inverse
pair. A twelfth witness uses both operations. Its 11-letter
unknot resists up to three inverse pair insertions.

[1,200 reversible braid pairs](gordian-2026-12/README.md) have certified
Gordian distance two through five. The 720 pairs involving the
unknot include a seven-move connector to the empty braid.
