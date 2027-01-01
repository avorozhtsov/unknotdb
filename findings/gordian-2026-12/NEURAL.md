# Independently replayable paths found by the neural search

[Traces](neural.jsonl) · [Checker](neural.py) · [Reference pairs](README.md)

The RF Knots cyclic attention model uses an 11-letter raster and strand
graph, with soft alignment to rotations of the target before pooling
the comparisons. Each of the 1,200 certified pairs was tested in both
directions. Beam width four, at most 64 expansions, 17 layers, one
target repeated across four slots. Search used no reference distance.

| Search price | Paths attaining minimum CC out of 2,400 | Both directions out of 1,200 | At CC 5 out of 240 |
|---|---:|---:|---:|
| L1000 | 1,826 | 784 | 160 |
| L10 | 1,827 | 786 | 159 |

Pair 743 (zero based) has signatures −2 and +8. At L1000 the model
found a 15-move path with five changes in each direction. The stored
paths use the same operation format as distances.jsonl. Keys ab and
ba refer to direction. The numeric prefix is the search price.
The seven moves connecting a trivial endpoint to the empty braid are
stored once in the matching reference record.

    python3 -I findings/gordian-2026-12/neural.py

The checker rebuilds the endpoint proofs, then replays the successful
minimum-CC paths. This file certifies positive outcomes. It cannot
verify search provenance, unsuccessful runs or shortest lengths. The
full ledgers and model are in the RF Knots cyclic attention kit.
Inference weights SHA-256
087d18c5629b4497a486abd7306fa7077c683857dcb8bd142658f4d899dec8e8.
Full single-target ledger SHA-256
e34155dafcbbda6267e4642096b2dccb05783d8ed5bdb4d6683687db263c027f.
These examples are selected by signature tightness and do not
establish a new catalogue upper bound.
