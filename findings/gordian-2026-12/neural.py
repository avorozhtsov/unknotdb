"""Verify the saved neural paths against the signed, certified endpoints."""

import sys, json
from pathlib import Path

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from gordian import run, verify
from collections import Counter


def check():
    assert __debug__
    verify(D / "distances.jsonl")
    rows = list(map(json.loads, (D / "distances.jsonl").read_text().splitlines()))
    found = list(map(json.loads, (D / "neural.jsonl").read_text().splitlines()))
    assert len({r["id"] for r in found}) == len(found)
    for price, expected in [(1000, (1826, 784)), (10, (1827, 786))]:
        counts = Counter()
        total = both = different = 0
        for r in found:
            i = r["id"]
            assert 0 <= i < len(rows) and set(r) <= set(
                ["id", "10-ab", "10-ba", "1000-ab", "1000-ba"]
            )
            p = rows[i]
            count = 0
            for direction, key in [("ab", "path"), ("ba", "reverse")]:
                ops = r.get(f"{price}-{direction}")
                if ops is None:
                    continue
                assert run(p[direction[0]], p[direction[1]], ops) == p["cc"]
                assert len(ops) <= 17
                if i == 743 and price == 1000:
                    assert p["signature"] == [-2, 8] and len(ops) == 15 and p["cc"] == 5
                different += int(ops != p[key])
                count += 1
                counts[p["cc"]] += 1
            both += count == 2
            total += count
        assert (total, both) == expected
        print(
            price,
            total,
            "paths,",
            both,
            "bidirectional,",
            different,
            "differ from reference",
            counts,
        )


if __name__ == "__main__":
    check()
