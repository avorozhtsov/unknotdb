"""Query an unpacked UnknotDB Atlas. All searches are local and read-only."""

import argparse
import heapq
import json
import sqlite3
from pathlib import Path

from build_graph_identification_sidecar import decode_representation, file_sha256
from research_lookup import research_query
from unknotdb_cli import canonical_knot_id


def open_graph(folder):
    proof = folder / "proof.sqlite"
    db = sqlite3.connect(proof.resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    sha = file_sha256(proof)
    for alias in ("routing", "names"):
        db.execute(
            f"ATTACH DATABASE ? AS {alias}",
            ((folder / (alias + ".sqlite")).resolve().as_uri() + "?mode=ro",),
        )
        if (
            db.execute(
                f"SELECT value FROM {alias}.meta WHERE key='proof_sha256'"
            ).fetchone()[0]
            != sha
        ):
            raise ValueError(f"Incorrect proof graph for {alias}")
    db.execute("PRAGMA query_only=ON")
    return db


def node_info(db, node):
    row = db.execute(
        """SELECT k.node_id,lower(hex(k.rep_key)) AS rep_key,r.encoding,
        x.min_cc AS graph_u_upper,x.shortest_at_min_cc_semantic_moves AS moves_at_graph_min_cc,
        m.knot_id,m.mirror_bit,m.source_evidence_class,m.mapping_status,m.evidence_kind
        FROM node_keys k JOIN representations r USING(node_id)
        JOIN routing.routes x USING(node_id) LEFT JOIN names.names m USING(node_id,rep_key)
        WHERE k.node_id=?""",
        (node,),
    ).fetchone()
    if row is None:
        return None
    result = dict(row)
    n, band, w = decode_representation(result.pop("encoding"))
    result.update(strands=n, cyclic_band=band, word=w)
    if db.execute("SELECT 1 FROM names.withheld WHERE node_id=?", (node,)).fetchone():
        result["mapping_status"] = "withheld"
    return result


def route(db, node, objective):
    # Positive action costs. Search the full graph, including paths beyond U+2.
    best = {node: (0, 0)}
    prev = {}
    queue = [(0, 0, node)]
    while queue:
        score, tie, v = heapq.heappop(queue)
        if (score, tie) != best[v]:
            continue
        row = db.execute(
            "SELECT u_upper_bound FROM nodes WHERE node_id=?", (v,)
        ).fetchone()
        if row is None:
            return None
        if row[0] == 0:
            break
        for edge, t, c, m in db.execute(
            """SELECT e.edge_id,e.target_node,e.cc_cost,x.semantic_moves
            FROM edges e JOIN routing.edge_costs x USING(edge_id)
            WHERE e.source_node=? ORDER BY e.edge_id""",
            (v,),
        ):
            delta = (c, m) if objective == "CC" else (int(objective[1:]) * c + m, c)
            cost = score + delta[0], tie + delta[1]
            if t not in best or cost < best[t]:
                best[t] = cost
                prev[t] = (v, edge, c, m)
                heapq.heappush(queue, (*cost, t))
    else:
        return None
    terminal = v
    edges = []
    cc = moves = 0
    while v != node:
        v, e, c, m = prev[v]
        cc += c
        moves += m
        edges.append(e)
    return {
        "node": node,
        "terminal": terminal,
        "objective": objective,
        "graph_cc": cc,
        "moves": moves,
        "L10": 10 * cc + moves,
        "L1000": 1000 * cc + moves,
        "edge_ids": edges[::-1],
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--directory", type=Path, default=Path(__file__).resolve().parents[1]
    )
    sub = cli.add_subparsers(dest="command", required=True)
    knot = sub.add_parser("knot", help="Return name postings and evidence levels")
    knot.add_argument("name")
    knot.add_argument("--limit", type=int, default=5)
    knot.add_argument("--offset", type=int, default=0)
    knot.add_argument("--verified-only", action="store_true")
    sub.add_parser("node").add_argument("node", type=int)
    path = sub.add_parser(
        "route", help="Find a shortest route to a certified zero in this graph"
    )
    path.add_argument("node", type=int)
    path.add_argument(
        "objective", choices=["CC", "L10", "L1000"], default="CC", nargs="?"
    )
    sub.add_parser("finding").add_argument("name_or_ordered_pd")
    distance = sub.add_parser("distance")
    distance.add_argument("strands", type=int)
    distance.add_argument("a", type=json.loads)
    distance.add_argument("b", type=json.loads)
    args = cli.parse_args()
    if args.command in ("distance", "finding"):
        args.index = args.directory / "research.sqlite"
        return research_query(args)
    db = open_graph(args.directory)
    if args.command == "knot":
        if not (1 <= args.limit <= 1000 and args.offset >= 0):
            cli.error("Use limit 1..1000 and a nonnegative offset")
        name = canonical_knot_id(args.name)
        sql = "FROM names.names WHERE knot_id=?"
        if args.verified_only:
            sql += " AND source_evidence_class='verified'"
        count = db.execute("SELECT count(*) " + sql, (name,)).fetchone()[0]
        ids = db.execute(
            "SELECT node_id " + sql + " ORDER BY node_id LIMIT ? OFFSET ?",
            (name, args.limit, args.offset),
        )
        result = {
            "name": name,
            "matches": count,
            "representations": [node_info(db, x[0]) for x in ids],
        }
    elif args.command == "node":
        result = node_info(db, args.node)
    else:
        result = route(db, args.node, args.objective)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
