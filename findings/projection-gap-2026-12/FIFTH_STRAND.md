# A fifth strand can do more than one inverse pair

[The 12 inputs and paths](fifth.jsonl) · [Replay](strand_check.py) ·
[Independent finite search](bounded.rs)

All 12 starting words are closed four-strand braids with 13 letters.
Each record has an assigned CC budget c of two or three. Free rotation,
commutation, signed braid relations, cancellation and destabilization
at **either** outermost strand are available throughout. Every operation
except rotation costs one move. Compare two separate extensions.

* With at most one insertion of an adjacent inverse pair and no
  stabilization, all 12 have minimum CC equal to c + 1.
* With at most one stabilization from four to five strands and no
  insertion, 11 have minimum CC equal to c. The twelfth, 13a_3301,
  still has minimum c + 1. A path with both operations reaches c.

The comparison applies to these alphabets on the literal inputs.
There is no claim that five strands are necessary when other
transformations are allowed. These are controls selected from the
historical KnotInfo extract used in [the projection study](README.md).
The computed absolute half-signature matches the shorter CC count for
seven of the twelve, including 13a_3301. The
[signature inequality](https://arxiv.org/pdf/1710.10530#page=1)
and the witnesses certify u = 2 in those seven cases.
Their catalogue values were already known.

## The small hard unknot

For 13a_3301, two switches and a cancellation leave the word

    -3 -3 2 -1 -1 2 -1 3 2 -3 2

The 36 remaining moves prove this represents the unknot. They include
one inverse pair insertion and one stabilization. With no further
switches, the shortest path from this residual word under these two
allowances has exactly 36 moves. The total witness uses 39 moves.
Optimality for the residual does not imply optimality from the original
diagram with both allowances.

| Allowed increases on the residual | Result | States expanded |
|---|---|---:|
| One stabilization | Exhausted | 799 |
| Two inverse pair insertions | Exhausted | 43,737 |
| Three inverse pair insertions | Exhausted | 2,282,204 |
| One pair and one stabilization | Solved in 36 moves | 187,319 |

The allowance counts insertions over the entire path. A bound on
maximum word length alone would be a different question.

## Switches versus total moves

For each of the 11 successes with stabilization alone, the route is
shortest at its CC budget c. The supplied relaxed path takes c + 1
changes and saves more than ten moves. Every path with c + 2 or more
changes costs at least 8 + 11(c + 2) under L10, since three
destabilizations and five cancellations are necessary even without
growth. The checker compares that bound with every relaxed path.
Consequently L10 prefers exactly c + 1 changes and L1000 prefers c
in this graph. For 13n_3854 the three-change path takes 46 moves,
while a four-change witness takes 14. Their L10 costs are 76 and 54.
The 14-move witness is an upper bound on length at four changes.

## Replay rules

Use the least cyclic rotation in ordinary signed integer order at
the start and after each move. Divide each code by 20. The remainder
is the starting position, numbered from zero. Rotate to put it first.
The quotient specifies the move using [the previous format](BRAID_GROWTH.md)
with these extensions.

| Quotient | Action |
|---|---|
| 0 through 4 | Commute, signed braid relation, switch, cancel, right destabilization |
| 5 through 12 | Insert g then its inverse for g = 1, −1, 2, −2, 3, −3, 4, −4, when present in the alphabet |
| 13 or 14 | Prepend 4 or −4 at four strands |
| 15 | Remove the sole letter with absolute value one and reduce every remaining generator index by one, retaining its sign |
| 16 or 17 | Increase each generator index by one, retaining sign, and prepend 1 or −1 at four strands |

Reversal of the numbering of n strands sends each generator index
i to n − i by conjugation with the half twist. The checker verifies
this identity and the signed relations using the Artin action on
free groups up to five strands. Thus either-end stabilization and
destabilization use the usual [Markov moves](https://arxiv.org/pdf/math/0112207#page=1).
This extends the earlier right-only comparison. A right-only path
remains valid, but its optimality may change.

## Verify from the UnknotDB root

    cargo build --release --locked --manifest-path verifier/Cargo.toml
    python3 -I findings/projection-gap-2026-12/strand_check.py 13a_3301

Use Python 3.12 with assertions and Rust. Omit the name for summary
output. The script checks all 24 paths, derives the ordered input PD,
recomputes signatures, then runs 40 independent breadth-first
searches. The Rust traversal chooses the greatest cyclic rotation,
retains the switch and growth counters in each state and checks the
closure determinant when spending the last switch. No cutoff is
accepted. Modes 1 and 3 test one pair or a single stabilization.
Modes 4 through 6 test two pairs, one pair with stabilization, and
three pairs respectively. The unrestricted proof database is unchanged.
