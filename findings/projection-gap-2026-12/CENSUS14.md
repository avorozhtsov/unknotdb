# A four-to-two projection gap and 488 three-to-two gaps

For the supplied **K14a13867** diagram the fixed-projection minimum
is four crossing changes. With diagram moves the minimum is two.
The signed Goeritz calculation gives absolute signature four, so the
two-change path attains the signature lower bound on u. This diagram
is at CSV row 13868 counting the header in the release below. The
published table already reports u = 2. The result here concerns
positions of the changes on this projection.

| Path on K14a13867 | Changes | All moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: |
| Direct on original projection | 4 | 14 | 54 | 4,014 |
| Interleaved | 2 | 26 | 46 | 2,026 |

The direct path changes zero-based crossings 9, 4, 1 and 0 before
simplification. Repeated changes at one site cancel in pairs. For the
470 subsets of at most three sites the minimum absolute Fox determinant
by subset size 0, 1, 2 and 3 is 297, 51, 5 and 3, respectively.
An unknot must have determinant one. This exhausts possible direct
changes even allowing arbitrary diagram moves after the changes.

[Proof pairs](pairs14.jsonl) include another 488 projections with fixed
minimum three and interleaved paths using two. For 236 of all 489 closures
the signature bound certifies u = 2. For the rest we certify u at most two.
The mixed witnesses cost less on L1000 in every pair. On L10 they win
312 times, tie 25 and lose 152. These compare explicit paths, with cost
equal to all moves plus the price times the number of changes. No claim
of shortest move count, novelty or improvement of a catalogue bound follows.

## Reproduction

From the repository root with Python 3.12 and Rust run

    cargo build --release --locked --manifest-path verifier/Cargo.toml
    python3 -I findings/projection-gap-2026-12/check14.py

The checker requires the same ordered PD up to cyclic edge relabelling.
It hashes and replays 978 standalone paths with UnknotDB, checks the
direct prefixes and tests all 52,198 subsets below the claimed direct
minima. For the 65 subsets with determinant one, an independent Kauffman
bracket state sum evaluates at 2 and its inverse modulo 1,000,003. The
product cancels the signed monomial for a kink and differs from the circle
value one in each case. Output columns are name, absolute half-signature,
direct changes, direct and mixed moves, then both L10 and both L1000 costs.

## Provenance and scope

RF Knots arc-relay-v1 selected these examples retrospectively across
multiple searches. They are a separate research collection outside the
main certificate corpus. Names are provenance labels. Claims refer to
the supplied closures. The [supporting archive](https://github.com/andras-juhasz/slice-genus-unknotting-rl/releases/tag/v1.0-preprint)
has SHA-256 2561693f09fcf7ca408c0bfbeb48ff543b0196610ccb9e60fbbe90766befea8e.
Source member knots14_final_with_band_paths.csv has SHA-256
b46c96e654494fa0bf9630bb6386861e09e08514f66fd88f89e917433319ea6a.
Each edge label in the input PD was incremented by one. No rows
were permuted. The checker needs only the embedded data.
