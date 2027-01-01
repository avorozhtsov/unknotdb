"""Audit proof routing and check whether research endpoint pairs were already addressable."""

import argparse
import heapq
import json
import sqlite3
from collections import defaultdict
from pathlib import Path

from build_graph_identification_sidecar import decode_representation, file_sha256
from research_lookup import key, replay


def read(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def solve(adj, rows, price):
    best = {k: (0, 0) for k, (cc, m, _) in rows.items() if cc == 0 and m == 0}
    q = [(0, 0, k) for k in best]
    heapq.heapify(q)
    while q:
        d, c, t = heapq.heappop(q)
        if best[t] != (d, c):
            continue
        for s, cc, m in adj[t]:
            alt = (d + price * cc + m, c + cc)
            if s not in best or alt < best[s]:
                best[s] = alt
                heapq.heappush(q, (*alt, s))
    if best.keys() != rows.keys():
        raise ValueError("Incomplete routing")
    return best


def costs(g, r):
    adj = defaultdict(list)
    for (eid, s, t, c), (edge, cc, moves) in zip(
        g.execute(
            "select edge_id,source_node,target_node,cc_cost from edges order by edge_id"
        ),
        r.execute(
            "select edge_id,cc_cost,semantic_moves from edge_costs order by edge_id"
        ),
        strict=True,
    ):
        if eid != edge or c != cc or cc not in (0, 1) or moves < 0:
            raise ValueError("Invalid edge cost")
        adj[t].append((s, cc, moves))
    rows = {
        k: (c, m, score)
        for k, c, m, score in r.execute(
            "select node_id,min_cc,shortest_at_min_cc_semantic_moves,l1000_score from routes"
        )
    }
    if {k: c for k, (c, _, _) in rows.items()} != dict(
        g.execute("select node_id,u_upper_bound from nodes")
    ):
        raise ValueError("Graph and routes disagree")
    best = solve(adj, rows, 1000)
    if not all(
        best[k] == (p, c) and p == 1000 * c + m for k, (c, m, p) in rows.items()
    ):
        raise ValueError("Expected L1000 and CC-first equality on frozen graph")
    best = solve(adj, rows, 10)
    return [
        {
            "node": k,
            "cc_first": [c, m],
            "L10": [best[k][1], best[k][0] - 10 * best[k][1]],
        }
        for k, (c, m, _) in rows.items()
        if 10 * c + m > best[k][0]
    ]


def coverage(index, db):
    endpoints = set()
    pairs = set()
    lengths = set()
    for n, a, b, cc, ops, sig in index.execute(
        "select n,a,b,exact_cc,witness,signatures from paths"
    ):
        w = json.loads(a)
        ops = json.loads(ops)
        x, y = json.loads(sig)
        if abs(x - y) != cc * 2 or sum(t == "xc" for t, _ in ops) != cc:
            raise ValueError("Invalid count")
        replay(n, w, json.loads(b), ops)
        endpoints.add((n, a))
        pairs.add((n, a, b))
        lengths.add(len(w))
    if any((n, b, a) not in pairs for n, a, b in pairs):
        raise ValueError("Missing reverse")
    matches = set()
    for (enc,) in db.execute("select encoding from representations"):
        n, _, w = decode_representation(enc)
        if len(w) in lengths:
            for word in (w, [-x for x in w]):
                if (n, key(word)) in endpoints:
                    matches.add((n, key(word)))
    return {
        "endpoints": len(endpoints),
        "matched_allowing_mirror": len(matches),
        "directions": len(pairs),
        "both_present": sum(
            (n, a) in matches and (n, b) in matches for n, a, b in pairs
        ),
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("index", "proof", "routing", "pairs"):
        cli.add_argument(name, type=Path)
    args = cli.parse_args()
    idx, g, r, d = map(read, (args.index, args.proof, args.routing, args.pairs))
    if dict(r.execute("select key,value from meta"))["proof_sha256"] != file_sha256(
        args.proof
    ):
        raise ValueError("Wrong proof SHA")
    print(
        json.dumps(
            {
                "graph": coverage(idx, g),
                "pairs": coverage(idx, d),
                "tradeoffs": costs(g, r),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
