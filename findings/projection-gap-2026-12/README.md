# 137 diagrams where two changes suffice only after allowing diagram moves

For each supplied ordered braid projection, the minimum number of crossing
changes made entirely on that projection is **three**. With Reidemeister
moves allowed before or between changes, **two suffice**. For 68 closures
the absolute signature is four, so u = 2. For the other 69 the two-change
path is an upper bound. These are examples about specified diagrams.
The historical table already lists u = 2 for these names.

[Proof pairs](proofs.jsonl) include the literal braid word and both
standalone verifier inputs per row. These are research comparisons outside
the certificate corpus. The names and workbook rows are provenance labels.
The mathematical claims depend only on the given closures. The source is
the RF Knots extract of [KnotInfo](https://knotinfo.org/) with SHA-256
`a4757b3767542d99d462944fd3efa81c42835a7aad09e162ff4b4bf1d3df9478`.
The extract hash refers to heldout-braids-v1/workbook.json. RF Knots
blind-span-v1, reverse-slide-v1 and twist-place-v1 selected successful paths retrospectively across all candidate
orders, with additional suffix shortening. No claim of discovery priority,
optimal total length or policy success rate follows from this subset.

## Reproduction

Run from the UnknotDB repository root with Python 3.12 and Rust.

```sh
cargo build --release --locked --manifest-path verifier/Cargo.toml
python3 -I findings/projection-gap-2026-12/check.py
```

The output columns give the name, absolute half-signature, direct and
mixed move counts, both L10 costs and both L1000 costs. The checker
requires the same ordered PD as the verifier produces from the braid,
checks the two witness hashes and replays both paths with the verifier.
It verifies that the direct path begins with three distinct changes.
For each subset of zero, one or two crossings it computes the Fox
determinant after changing signs. There are 16,983 such subsets.
For the 83 with determinant one, the checker evaluates the Kauffman
bracket of the closure at A = 2 and its inverse modulo 1,000,003 using
Temperley–Lieb multiplication. A kink contributes a signed monomial and
its factor cancels in the product. The product for a single circle is one.
Each of the 83 products differs from one. This obstruction applies even
if arbitrary isotopies are allowed after all direct changes.

| Example | Direct moves | Mixed moves | Direct L10 | Mixed L10 | Direct L1000 | Mixed L1000 |
|---|---:|---:|---:|---:|---:|---:|
| 13n_4866 | 13 | 20 | 43 | 40 | 3,013 | 2,020 |
| 13a_4463 | 15 | 26 | 45 | 46 | 3,015 | 2,026 |
| 13a_182 | 14 | 48 | 44 | 68 | 3,014 | 2,048 |
| 13a_2221 | 17 | 35 | 47 | 55 | 3,017 | 2,035 |
| 13n_370 | 13 | 30 | 43 | 50 | 3,013 | 2,030 |

The mixed path wins all 137 comparisons on L1000. It wins 95 on L10,
ties 12 and loses 30. These are comparisons of explicit witnesses.
