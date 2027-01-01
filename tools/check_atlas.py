"""Check both graph snapshots and signed braid distances in a downloaded Atlas."""

import argparse
import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "findings/gordian-2026-12")]
from audit_research_lookup import costs, coverage, read
from build_graph_identification_sidecar import file_sha256
from check_findings import diagram, goeritz, require
from gordian import inertia, reduce_zero
from research_lookup import key


def signed(item):
    n, word = item
    w = json.loads(word)
    require(key(w) == word and all(abs(i) < n for i in w), "noncanonical endpoint")
    perm = list(range(n))
    for i in map(abs, w):
        perm[i - 1], perm[i] = perm[i], perm[i - 1]
    j = 0
    for k in range(1, n + 1):
        j = perm[j]
        require((j == 0) == (k == n), "multiple components")
    command = [
        ROOT / "verifier/target/release/unknotdb",
        "pd",
        f"braid:{n}:" + ",".join(map(str, w)),
    ]
    pd = diagram(subprocess.check_output(command, text=True).strip())
    values = [inertia(m) - corr for m, corr in goeritz(pd)]
    require(
        len(values) == 2 and values[0] == values[1] and values[0] % 2 == 0,
        "signature mismatch",
    )
    return values[0]


def paths(idx):
    require(__debug__, "Run without -O")
    endpoints = list(idx.execute("SELECT DISTINCT n,a FROM paths ORDER BY n,a"))
    with ProcessPoolExecutor(4) as pool:
        sig = dict(
            zip(endpoints, pool.map(signed, endpoints, chunksize=16), strict=True)
        )
    connectors = {}
    for line in (
        (ROOT / "findings/gordian-2026-12/distances.jsonl").read_text().splitlines()
    ):
        row = json.loads(line)
        if row["reduce_b"]:
            reduce_zero(row["b"], row["reduce_b"])
            connectors[key(row["a"]), key(row["b"])] = "b"
            connectors[key(row["b"]), key(row["a"])] = "a"
    require(len(connectors) == 1440, "connector count")
    for n, a, b, moves, ops, values, zero in idx.execute(
        "SELECT n,a,b,moves,witness,signatures,unknot_endpoint FROM paths"
    ):
        require(len(json.loads(ops)) == moves, "moves")
        require(json.loads(values) == [sig[n, a], sig[n, b]], "incorrect signature")
        require(zero == connectors.pop((a, b), None), "unknot endpoint")
    require(not connectors, "missing connector")
    print(
        "Recomputed", len(sig), "signed endpoint signatures and verified 720 reductions"
    )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path, nargs="?", default=ROOT)
    folder = cli.parse_args().directory
    proof = folder / "proof.sqlite"
    idx, g, r, names = [
        read(folder / (name + ".sqlite"))
        for name in ("research", "proof", "routing", "names")
    ]
    for db in (idx, g, r, names):
        require(
            db.execute("pragma integrity_check").fetchall() == [("ok",)],
            "SQLite integrity",
        )
        require(not db.execute("pragma foreign_key_check").fetchall(), "foreign key")
    sha = file_sha256(proof)
    for db in r, names:
        require(
            dict(db.execute("select key,value from meta"))["proof_sha256"] == sha,
            "wrong graph",
        )
    keys = dict(g.execute("select node_id,rep_key from node_keys"))
    excluded = {n for (n,) in names.execute("select node_id from withheld")}
    require(23077 in excluded, "disputed mapping")
    for node, k in names.execute("select node_id,rep_key from names"):
        require(keys[node] == k and node not in excluded, "wrong identity join")
    require(
        names.execute("select count(*),count(distinct knot_id) from names").fetchone()
        == (88037, 6356),
        "names",
    )
    for name, pd, low, high, moves, cert, digest, record in idx.execute(
        "select * from records"
    ):
        obj = json.loads((ROOT / record).read_bytes())
        require(
            (name, pd, low)
            == (obj["record"], obj["ordered_pd"], obj["lower_bound"]["value"]),
            "record",
        )
        require(
            obj["upper_bound"]
            == {"value": high, "moves": moves, "certificate": cert, "sha256": digest},
            "upper bound",
        )
        require(file_sha256(ROOT / cert) == digest, "certificate")
    require(
        idx.execute("select count(*),sum(u_lower=u_upper) from records").fetchone()
        == (129, 96),
        "findings",
    )
    require(len(costs(g, r)) == 6, "route regressions")
    counts = coverage(idx, g)
    require(
        counts["directions"] == 6400 and counts["endpoints"] == 5246,
        "distance coverage",
    )
    print("Graph joins, 129 findings and 6400 directions checked", flush=True)
    paths(idx)


if __name__ == "__main__":
    main()
