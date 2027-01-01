# Research lookup pilot · 2027-01-01

The terminal proof graph stays immutable. This supplement indexes signed closed braid pairs and separately indexes findings by source name and exact ordered PD. No type identifications are inferred from these words, signatures or fingerprint matches.

## What changed for queries

* The signed-word index covers 3,200 pairs in both directions, 5,246 distinct endpoints and 6,400 paths. The signature lower bound equals the replayed crossing-change count (2 through 5). Of 1,200 short B4 pairs, 720 have a verified reduction of endpoint B to the empty braid. The connector is separate from the priced pair path. The other 2,000 pairs are from Lane v2. These counts describe selected examples. They do not measure general search accuracy.
* Only 14 endpoints appeared in the 106,310-vertex candidate, even allowing either mirror and cyclic rotation. No pair had both endpoints present. The same comparison with the 247,044-row embedding pairs v4 representation table gave 14 and zero. This tests literal addressability only. Equivalent representations can exist elsewhere.
* Among the 4,000 Lane directions, choosing a shortest recorded witness at certified CC saved 16,504 moves on 3,842 directions versus the supplied reference. Most savings came from existing controls. Allowing nine new models in addition to the best per-query reference, cyclic Hamming and Lane v1 saved **134 moves on 41 directions**. This is retrospective selection from a path library. No new CC bound follows. Equal lengths favor existing controls. Each L value prices the selected witness, without claiming unrestricted optimality.
* There are 129 named ordered PDs, 96 with matching lower and upper bounds and 33 with intervals. Certificate and record paths resolve under the findings checkout. The builder pins the audited inputs by SHA-256, checks certificates by digest and replays selected braid paths. The upstream checkers independently verify signatures, lower bounds, reductions and certificates. Preserve their source data.
* Direct v6 CLI lookups expose 88,037 graph mappings covering 6,356 identifiers, including 3,669 verified mappings for 60 identifiers. The other 84,368 are attested. Including source rows yields 91,521 postings for 6,398 identifiers with overlap between namespaces. Node 23077 and its source are excluded from effective names in both directions. Hard disputes block the entire CC0 component. Inconclusive checks leave independently verified CC0 mappings intact. The v6 snapshot digest is returned on direct hits. Cross-database commands still reject v6.

## Routing

Rust validated all 160,443 edges. Building the existing routing sidecar reduced the number of semantic moves at fixed graph minimum CC on 80,925 vertices by 221,444 in aggregate, versus following active graph pointers. This comparison changes the route choice only. Every L1000 score agreed with CC first, then shortest length. Reverse Dijkstra over the full graph found six strict L10 tradeoffs. For vertex 5953, the CC-first route uses (2,102) and the L10 optimum uses (5,10), priced at 122 and 60 respectively. The latter is outside the cached U through U+2 frontier. A future L10 command must use full routing or its own precomputed next steps. None of these graph optima proves unrestricted minimality.

## Reproduction

Use Python 3.12 with the RF Knots environment. Run from the UnknotDB checkout. Set FINDINGS to the root of UnknotDB at 39400e4fc8adc1d8c2a959dfd7df120298bf423a, RF to RF Knots at 1651711ebb60077e8c47d4d1156e6390e729194f, and OUT to a fresh directory. The graph and v6 inputs have the [September candidate digests](release-preparation-2026-09-21.md). The pairs file SHA-256 is 297e420f7a97aefb15615419176102ddd31ac492acc130218c8c2e236a4bceea.

```bash
mkdir -p "$OUT"
lane="$RF/research/lane-distribution-v2"
v="$RF/artifacts/public-discovery-20261212-v1"
g="$v/unknotdb-embedding-shortcut-13n984-v2.sqlite"
ids="$v/unknotdb-graph-identification-snappy-v6.sqlite"
idx="$OUT/research.sqlite"
python -I -B "$FINDINGS/tools/check_findings.py"
python -I -B "$FINDINGS/findings/gordian-2026-12/gordian.py"
python -I -B "$lane/verify.py" | diff - "$lane/verified.json"
python -I -B "$lane/reproduce.py"
python tools/research_lookup.py "$idx" build "$FINDINGS" "$lane"
python tools/research_lookup.py "$idx" finding kf340_spiral_amp0.1_freq1
python tools/research_lookup.py "$idx" distance 4 '[-2,-1,-2,-1,-2,-1,-2,-1,-2,3,-1]' '[-2,1,-1,-1,1,-1,2,-1,1,-2,3]'
python tools/unknotdb_cli.py --identifications "$ids" --json representations-for-knot 3_1 --limit 1
python tools/unknotdb_cli.py --identifications "$ids" --json identification-for-graph 23077
cargo build --release --locked --manifest-path runtime/Cargo.toml
runtime/target/release/unknotdb-runtime validate "$g"
runtime/target/release/unknotdb-runtime build-routing-sidecar "$g" "$OUT/routing.sqlite"
python tools/audit_research_lookup.py "$idx" "$g" "$OUT/routing.sqlite" outputs/unknotdb-embedding-pairs-v4.sqlite
python -m unittest discover -s tools/tests
```

For distance lookup, use the strand count and two signed JSON arrays. Each witness uses zero-based positions in the lexicographically least cyclic rotation, restored after each move. Independent mirroring is deliberately excluded. An empty result means unknown. Keep this panel out of training and out of future claims about unseen queries.

The published release remains unchanged. Before packaging, rebuild the five metadata components against the candidate, verify provenance and pinned digests, run the frozen B4 regression and compare on blinded queries outside this index. Separate name lookup precision and coverage, verified representations per knot, and path success under equal search budgets. Include free unknotting against Zero Graph and count strict verified improvements of known upper bounds separately.
