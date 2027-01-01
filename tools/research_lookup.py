#!/usr/bin/env python3
"""Read-only queries over a frozen research supplement. No proof graph writes.

Build only from the audited inputs listed in docs/research-lookup.md.
CC is certified by signature and replay. Prices describe one recorded witness.
"""

import argparse
import gzip
import hashlib
import json
import sqlite3
from collections import Counter
from pathlib import Path

PANEL = "f454800ea03f40b5ea953e5735fa5b7222d7c25eb0dd4401faaec6b88166ec52"
RUNS = "a1967cd18bda09fcf450ae74f097065e07e83df22d89d523b320261cfe2948c1"
B4 = "e4517152ec47fd0844c7023776e778d61cd86146264a7708cd5bad2e9af59ba9"
FINDINGS = "bc6ff089ad468f52bfb2ec38dbc1982353be65a114c702807311b0f9f16f6893"
ACTIONS = ("xc", "commute", "braid")


def checked(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected input {path}")
    return data


def rotate(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def key(word):
    if (
        not isinstance(word, (list, tuple))
        or not word
        or not all(type(x) is int and x for x in word)
    ):
        raise ValueError("Expected a nonempty signed braid word")
    return json.dumps(rotate(word))


def replay(n, start, target, ops):
    word = rotate(start)
    if any(not 0 < abs(x) < n for x in word):
        raise ValueError("Invalid generator")
    for action, i in ops:
        if not 0 <= i < len(word):
            raise ValueError("Invalid position")
        word = word[i:] + word[:i]
        x, y, z = word[:3]
        if action == "xc":
            word[0] = -x
        elif action == "commute" and abs(abs(x) - abs(y)) >= 2:
            word[:2] = [y, x]
        elif action == "braid" and x == z and x * y > 0 and abs(x - y) == 1:
            word[:3] = [y, x, y]
        else:
            raise ValueError("Illegal move")
        word = rotate(word)
    if word != rotate(target):
        raise ValueError("Wrong endpoint")


def add_path(db, n, row, direction, ops, source, reference):
    a, b = direction
    replay(n, row[a], row[b], ops)
    cc = row["cc"]
    signatures = row.get("signature", row.get("sigma"))
    zero = None
    if row.get("reduce_b"):
        zero = "b" if direction == "ab" else "a"
    if direction == "ba":
        signatures = signatures[::-1]
    if (
        abs(signatures[0] - signatures[1]) != 2 * cc
        or sum(x[0] == "xc" for x in ops) != cc
    ):
        raise ValueError("CC mismatch")
    db.execute(
        "INSERT INTO paths VALUES (?,?,?,?,?,?,?,?,?,?)",
        (
            n,
            key(row[a]),
            key(row[b]),
            cc,
            len(ops),
            reference,
            source,
            json.dumps(ops),
            json.dumps(signatures),
            zero,
        ),
    )


def populate(db, findings, lane):
    db.executescript("""
    CREATE TABLE paths(n INTEGER, a TEXT, b TEXT, exact_cc INTEGER, moves INTEGER,
        reference_moves INTEGER, source TEXT, witness TEXT, signatures TEXT, unknot_endpoint TEXT,
        PRIMARY KEY(n,a,b)) WITHOUT ROWID;
    CREATE TABLE records(name TEXT PRIMARY KEY, ordered_pd TEXT, u_lower INTEGER,
        u_upper INTEGER, moves INTEGER, certificate TEXT, sha256 TEXT, record_path TEXT);
    CREATE INDEX by_pd ON records(ordered_pd);
    """)
    digest = hashlib.sha256()
    for f in sorted((findings / "findings").rglob("*.json")):
        data = f.read_bytes()
        digest.update(hashlib.sha256(data).digest())
        obj = json.loads(data)
        u = obj["upper_bound"]
        checked(findings / u["certificate"], u["sha256"])
        db.execute(
            "INSERT INTO records VALUES (?,?,?,?,?,?,?,?)",
            (
                obj["record"],
                obj["ordered_pd"],
                obj["lower_bound"]["value"],
                u["value"],
                u["moves"],
                u["certificate"],
                u["sha256"],
                str(f.relative_to(findings)),
            ),
        )
    if digest.hexdigest() != FINDINGS:
        raise ValueError("Unreviewed findings set")
    raw = checked(findings / "findings/gordian-2026-12/distances.jsonl", B4)
    for line in raw.splitlines():
        row = json.loads(line)
        for direction, field in [("ab", "path"), ("ba", "reverse")]:
            ops = row[field]
            add_path(db, 4, row, direction, ops, "gordian", len(ops))

    results = json.loads(
        gzip.decompress(checked(lane / "final-evaluations.json.gz", RUNS))
    )
    methods = ["hamming", "v1"] + [
        f"{a}-{s}" for a in range(3) for s in range(2026123101, 2026123104)
    ]
    cursor = Counter()
    stats = Counter()
    for row in json.loads(checked(lane / "tasks.json", PANEL)):
        n = row["n"]
        for direction in ("ab", "ba"):
            candidates = [(len(row[direction]), "reference", row[direction])]
            # For this frozen study the two prices yielded identical outcomes.
            for method in methods:
                best = results[f"{method}-{n}-1000.json"]["results"][cursor[n]]["best"]
                if best is not None and best[0] == 1000 * row["cc"] + len(best[1]):
                    candidates.append((len(best[1]), method, best[1]))
            cursor[n] += 1
            length, source, encoded = min(candidates, key=lambda x: x[0])
            ref = len(row[direction])
            control = min(
                m for m, s, _ in candidates if s in ("reference", "v1", "hamming")
            )
            stats["shorter_than_reference"] += length < ref
            stats["saved_vs_reference"] += ref - length
            stats["shorter_than_best_control"] += length < control
            stats["saved_vs_best_control"] += control - length
            ops = [(ACTIONS[x % 3], x // 3) for x in encoded]
            add_path(db, n, row, direction, ops, source, ref)
    return dict(stats)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("index", type=Path)
    sub = cli.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build")
    build.add_argument("findings_root", type=Path)
    build.add_argument("lane", type=Path)
    sub.add_parser("finding").add_argument("name_or_ordered_pd")
    distance = sub.add_parser("distance")
    distance.add_argument("strands", type=int)
    distance.add_argument("a", type=json.loads)
    distance.add_argument("b", type=json.loads)
    args = cli.parse_args()
    if args.command == "build":
        # Validate before creating the output. Refuse to overwrite a prior build.
        with sqlite3.connect(":memory:") as db:
            stats = populate(db, args.findings_root, args.lane)
        with args.index.open("xb") as f:
            f.write(db.serialize())
        print(json.dumps(stats))
        return
    research_query(args)


def research_query(args):
    db = sqlite3.connect(args.index.resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    if args.command == "finding":
        rows = db.execute(
            "SELECT * FROM records WHERE name=? OR ordered_pd=?",
            (args.name_or_ordered_pd,) * 2,
        )
    else:
        rows = db.execute(
            "SELECT * FROM paths WHERE n=? AND a=? AND b=?",
            (args.strands, key(args.a), key(args.b)),
        )
    answers = []
    for row in rows:
        item = dict(row)
        if "exact_cc" in item:
            for col in ("a", "b", "witness", "signatures"):
                item[col] = json.loads(item[col])
            cc = item["exact_cc"]
        else:
            cc = item["u_upper"]
        for price in (10, 1000):
            item[f"witness_L{price}"] = cc * price + item["moves"]
        answers.append(item)
    print(json.dumps(answers, indent=2))


if __name__ == "__main__":
    main()
