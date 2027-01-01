# UnknotDB Atlas v1

Download [the archive and SHA256SUMS](https://github.com/avorozhtsov/unknotdb/releases/tag/atlas-v1). This standalone edition focuses on replayable paths, diagram bounds and signed braid distances. The [full catalogue](https://github.com/avorozhtsov/unknotdb#full-catalogue-quickstart) remains available separately for federated and invariant searches.

## Try it locally

From the download directory, use Python 3.11 or later. Queries need only the standard library.

```sh
shasum -a 256 -c SHA256SUMS
tar -xzf unknotdb-atlas-v1.tar.gz
cd unknotdb-atlas-v1
python3 tools/atlas.py finding kf340_spiral_amp0.1_freq1
python3 tools/atlas.py knot 9_19 --limit 2
python3 tools/atlas.py node 81
python3 tools/atlas.py route 5953 CC
python3 tools/atlas.py route 5953 L10
python3 tools/atlas.py distance 4 '[-2,-1,-2,-1,-2,-1,-2,-1,-2,3,-1]' '[-2,1,-1,-1,1,-1,2,-1,1,-2,3]'
```

* **Finding** accepts a record name or exact ordered PD. For kf340 the bounds meet at 2. Follow the returned certificate and source record for the diagram and proof. Of 129 diagrams, 96 have matching bounds and 33 have intervals. Several diagrams can represent the same knot.
* **Knot** returns 11 matches for 9_19. Paginate with `--limit` and `--offset`. Use `--verified-only` to select names marked verified by the source index. A name is an identification claim. Only the concrete representation carries the graph witness.
* **Node** returns the strand count, word, cyclic band flag, name evidence if available and graph upper bound. Graph keys use mirror orbits. A null mirror bit leaves orientation unresolved. An empty answer is a coverage gap.
* **Route** returns edge IDs in traversal order. CC minimizes crossing changes then semantic moves. L10 and L1000 minimize price times CC plus semantic moves, including crossing changes. Node 5953 takes 2 CC in 102 moves under CC or L1000, and 5 CC in 10 moves under L10. All optima here are relative to the stored directed graph and its 3,610 certified zero vertices.
* **Distance** uses signed ordinary braid words up to cyclic rotation. The example has exact Gordian distance 4. The 3,200 pairs cover distances 2 through 5 with witnesses in both directions. Their signatures give matching lower bounds. Moves use zero-based positions after restoring the least cyclic rotation at each step. The prices describe the included path. Minimal move count and price are open in general. A marked unknot endpoint has a separate connector in `findings/gordian-2026-12/distances.jsonl`. The panel is selected and must be kept separate from training.

## Data and scope

| SQLite file | Contents |
| --- | --- |
| proof.sqlite | 106,310 representations and 160,443 replayed edges. Local module paths in 1,785 planar certificates were shortened and the certificate hashes and references rebuilt. |
| routing.sqlite | Distances and moves at minimum graph CC and L1000. The CLI searches the full graph for L10 as the stored frontier can miss an optimum. |
| names.sqlite | 88,037 name postings for 6,356 identifiers. The v6 source classified 3,669 postings as verified and 84,368 as attested. |
| research.sqlite | Tables `records` and `paths` for 129 ordered diagrams and 6,400 directed witnesses. |

The v6 source pointed to an earlier graph. The export required equality of every representation key, encoding and node ID. It retains source evidence IDs, methods and snapshot hashes, omits source upper bounds and suppresses disputed mappings including node 23077. The names table is a search aid. It cannot certify an identity or improve a bound. The package omits legacy federation, invariant and policy data. Do not mix sidecars across releases.

## Verify independently

Use a current stable Rust toolchain. The verifier has no external dependencies. The graph runtime uses Cargo dependencies from its lockfile. Run in the unpacked directory without Python optimization flags.

```sh
python3 -c 'import hashlib,json,pathlib,sys; m=json.load(open("manifest.json")); sys.exit(any(hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h for f,h in m["sha256"].items()))'
cargo build --locked --release --manifest-path verifier/Cargo.toml
python3 -I tools/check_findings.py
python3 -I tools/check_atlas.py
cargo build --locked --release --manifest-path runtime/Cargo.toml
runtime/target/release/unknotdb-runtime validate proof.sqlite
python3 -m unittest discover -s tools/tests -p test_research_lookup.py
```

The checkers recompute mathematical bounds, test the joins, replay the signed paths, recompute endpoint signatures and verify the graph. For the signature argument see [the distance panel](https://github.com/avorozhtsov/unknotdb/blob/atlas-v1/findings/gordian-2026-12/README.md). Rebuild the signed path index with `python3 tools/research_lookup.py rebuilt.sqlite build . lane`. Compare table contents across SQLite versions. The included manifest records exact release bytes and source revisions. The original development inputs and selected-panel comparisons are described in [the pilot audit](https://github.com/avorozhtsov/unknotdb/blob/atlas-v1/docs/research-lookup.md).

## Attribution

Source diagrams and baseline records by Werner Alois Stanggassinger and Claude Code (Anthropic), [Knot Structures](https://knot-structures.stainlesssteel4u.de/data/) and [Zenodo v8](https://doi.org/10.5281/zenodo.24628415), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Records were selected and edge labels normalized. See the individual finding files for original references, transformations and checksums. Paths and evaluations include work from [RF Knots](https://github.com/avorozhtsov/rf-knots/tree/1651711ebb60077e8c47d4d1156e6390e729194f/research/lane-distribution-v2). See [UnknotDB sources](https://github.com/avorozhtsov/unknotdb/blob/atlas-v1/README.md#data-and-research-foundations) for the graph background. UnknotDB code is dual licensed under MIT or Apache 2.0. Upstream attribution and terms continue to apply.
