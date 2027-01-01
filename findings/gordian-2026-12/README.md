# Certified crossing-change distances on closed braids

[Witnesses](distances.jsonl) · [Independent checker](gordian.py)

These are 1,200 selected pairs of presentations of knots on four
strands. Each has a verified path in each direction. The two words
differ even after forgetting signs and quotienting by cyclic rotation.
Each path includes at least two braid rewrites. For pairs with an
unknot endpoint, a further seven moves reach the empty braid. Reverse
that connector to start at the empty braid.

| Minimum CC | One endpoint trivial | Both nontrivial |
|---:|---:|---:|
| 2 | 240 | 120 |
| 3 | 240 | 120 |
| 4 | 240 | 120 |
| 5 | 0 | 120 |

One crossing change alters the ordinary signature by at most two
([Feller, Lemma 11](https://msp.org/agt/2014/14-2/agt-v14-n2-p05-p.pdf#page=15)).
Every recorded path uses exactly half the absolute difference of its
endpoint signatures. This certifies its crossing-change count even
when intermediate knot diagrams are unrestricted. In particular the
720 entries with an explicit reduction have u equal to the listed
count for the other closure. No unrestricted minimum length, L10 or
L1000 is asserted.

These examples come from the held-out e18 graph in RF Knots. Selection
used graph distances to 48 single presentations and a signature screen.
The 1,200 starting words are distinct, but many represent the same
knot. Only 55 different pairs of (determinant, signed signature) occur
up to simultaneous sign reversal and endpoint exchange. They are a
challenge set for bidirectional routing, with no claim of new catalogue
bounds or representative sampling. The reference paths come from
enumeration independent of the learned policies.

## How to check

From the root of UnknotDB with Python 3.10+ and Rust installed, run

    cargo build --release --manifest-path verifier/Cargo.toml
    python3 -I findings/gordian-2026-12/gordian.py

The verifier converts the signed words to planar diagrams. The checker
computes signed signatures by both checkerboard choices and rational
congruences, checks that each closure has one component, and replays
all operations in both directions. No neural network or search graph
is needed to verify these distances.

Each JSON line contains signed Artin words a and b with generators
1 through 3, two signed signatures, the CC count, the forward and
reverse sequences and the optional reduction of b. Each operation has
a zero-based cyclic index. In path and reverse, use the least cyclic
rotation (signed integer order) after every operation. The xc operation
negates one letter, commute exchanges two distant generators, and
braid replaces xyx with yxy on same-sign adjacent generators. In
reduce_b keep the remaining order after deleting an adjacent inverse
pair (cancel) or the unique occurrence of the outer generator
(destabilize). Reduce the strand count after each destabilization.

[Neural search witnesses](NEURAL.md) record both directions with separate
L10 and L1000 runs. The independent checker validates minimum CC.
