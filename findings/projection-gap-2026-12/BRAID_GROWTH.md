# A temporary increase in braid length changes the optimal CC count

[Data and both traces](braid_growth.jsonl) · [Braid replay and obstruction](pair_check.py) · [Independent distances](audit_lift.py)

For these 63 specified four-strand words, the minimum is three crossing
changes if length can never increase. Allowing one insertion of an
inverse pair brings it to two. In 46 cases every L10 minimizer in this
enlarged graph spends at least three changes. In all 63 cases every
L1000 minimizer spends two. These are finite move systems defined below.
Unrestricted u is independently two for 30 closures by signature and
the two-change witnesses. The historical controls already list two.
The examples are selected successes. No new catalogue record is claimed.

## The 13a_118 example

The literal word is [1, -2, -2, -2, -2, -2, 1, 3, -2, -2, 3, 3, -2].
Its closure has determinant 161 and absolute signature four. The
[signature bound](https://arxiv.org/pdf/1710.10530#page=1) and the
two-change witness give u = 2. In the enlarged graph the following
minima are attained.

| Changes | Minimum moves | L10 | L1000 |
|---|---:|---:|---:|
| 2 | 35 | 55 | **2035** |
| 3 | 16 | **46** | 3016 |

The distance checker finds the shortest path with a cap of two and
then three. Four changes would require at least four switches, three
destabilizations and five cancellations, giving L10 at least 52.
Thus both preferences are strict. The solution minimizing L10 spends
an extra switch to save 19 moves. For the other 45 strict preferences
a verified three-change route beats the best two-change cost. The
minimum at higher switch counts is left open for those examples.

For this input even an arbitrary final isotopy cannot help if no length
increase precedes the second change. The checker enumerates two zero-change
states and 359 states after one change and further non-growing moves.
Every one of the 4,109 distinct second-change outputs has determinant
different from one. The same obstruction succeeds on 13a_200, 13a_254,
13a_3162 and 13a_3246. For the other 58 inputs the result concerns
reduction to the empty word under the named moves only.

## Rules and certificate format

Start with the literal four-strand Artin word. Before the first move
and after every move choose the least cyclic rotation in signed integer
order, at no charge. Decode each integer with divmod(t,20), giving a
kind and a zero-based index. Rotate to put that letter first. Each move
costs one, and each switch additionally costs the chosen penalty.

| Kind | Operation |
|---|---|
| 0 | Commute adjacent letters on disjoint strands |
| 1 | Signed three-letter braid relation, reversing the sign sequence while exchanging generator indices |
| 2 | Negate the first letter |
| 3 | Remove an adjacent inverse pair |
| 4 | Remove the unique occurrence of the highest generator in either sign and drop one strand |
| 5 through 10 | Insert g followed by its inverse at the chosen gap for g in 1, −1, 2, −2, 3, −3 respectively |

The three-letter relation requires adjacent generator indices and equal
outer indices. If the two outer signs agree, all signs must agree.
With opposite outer signs these are the conjugation forms of the same
braid relation. All operations preserve the closure except a charged
switch. Use no insertion for the fixed trace and exactly one for the
growing trace. No stabilization or exchange move is included. A length
increase can occur after earlier reductions, so it need not exceed the
initial length. This is a braid move count. It need not equal the cost
of translation into a different elementary alphabet.

## Audit

From the UnknotDB root with Rust and Python 3.12, assertions enabled

    cargo build --release --locked --manifest-path verifier/Cargo.toml
    d=findings/projection-gap-2026-12
    python3 -I "$d/pair_check.py"
    python3 -I "$d/audit_lift.py"

The Python replay uses the local UnknotDB CLI to derive the ordered PD
and both Goeritz forms for the signature. It checks the braid traces
directly. The audit array gives sizes of the free orbit, the free closure
after one switch, the set immediately after two, the union surviving
determinant one, the reciprocal bracket product test survivors and
their non-growing closure. The last closure excludes the empty word.
The bracket filter is the same as in [the projection study](README.md).
A surviving value alone does not establish triviality.

The independent Rust BFS counts each elementary move by level. It keeps
the word, number of switches and insertion flag in the visited key.
It selects greatest cyclic rotations for traversal and only filters by
determinant when spending the last allowed switch. The determinant of
a closure that can still reduce for free must be one at that point.
A cap-one exhaustion and a cap-two minimum are checked for each input.
All two-switch traces are much shorter than a 1,000-move price unit.

Names and row offsets follow the historical KnotInfo extract pinned
in [the projection study](README.md) and the RF Knots blind-span-v1
subset. The claims concern the literal closures. These files belong
to the research register, outside the general-purpose proof database.

[Follow-up with both outer destabilizations](TWO_ENDS.md) rechecks all 63 inputs under the enlarged move set. Exactly six then require different switch counts.
