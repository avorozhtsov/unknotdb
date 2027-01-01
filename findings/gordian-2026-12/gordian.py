"""Independent verifier for 1200 reversible Gordian-distance witnesses."""

import functools
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent
root = folder.parents[1] if len(sys.argv) == 1 else Path(sys.argv[1])
sys.path.insert(0, str(root / "tools"))
from check_findings import goeritz, diagram
from fractions import Fraction


def inertia(matrix):
    m = [list(map(Fraction, row)) for row in matrix]
    result = 0
    while m:
        if not m[-1][-1]:
            # Add an integer multiple of a nonorthogonal basis vector
            # to the last vector. At most one nonzero multiplier fails.
            i = next(i for i, a in enumerate(m[-1]) if a)
            c = 1 if 2 * m[i][-1] + m[i][i] else 2
            m[-1] = [a + c * b for a, b in zip(m[-1], m[i])]
            for row in m:
                row[-1] += c * row[i]
        pivot = m[-1][-1]
        assert pivot
        result += 1 if pivot > 0 else -1
        m = [[a - row[-1] * b / pivot for a, b in zip(row[:-1], m[-1][:-1])] for row in m[:-1]]
    return result


@functools.cache
def signed(word):
    assert len(word) == 11 and set(map(abs, word)) == {1, 2, 3}
    perm = list(range(4))
    for a in word:
        i = abs(a)
        perm[i - 1], perm[i] = perm[i], perm[i - 1]
    i = 0
    for j in range(1, 5):
        i = perm[i]
        assert (i == 0) == (j == 4)
    args = [root / "verifier/target/release/unknotdb", "pd", "braid:4:" + ",".join(map(str, word))]
    pd = diagram(subprocess.check_output(args, text=True).strip())
    values = [inertia(m) - t for m, t in goeritz(pd)]
    assert len(values) == 2 and values[0] == values[1] and values[0] % 2 == 0
    return values[0]


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def run(source, dest, steps):
    w = list(source)
    changes = 0
    for op, pos in steps:
        assert 0 <= pos < 11
        w = w[pos:] + w[:pos]
        a, b, c = w[:3]
        if op == "xc":
            w[0] = -a
            changes += 1
        elif op == "commute":
            assert abs(abs(a) - abs(b)) > 1
            w[:2] = [b, a]
        else:
            assert op == "braid" and a == c and a * b > 0 and abs(a - b) == 1
            w[:3] = [b, a, b]
        w = canon(w)
    assert w == dest
    return changes


def reduce_zero(w, steps):
    n = 4
    for op, i in steps:
        assert 0 <= i < len(w)
        if op == "cancel":
            j = (i + 1) % len(w)
            assert w[i] == -w[j]
            w = [a for k, a in enumerate(w) if k not in (i, j)]
        else:
            assert op == "destabilize" and abs(w[i]) == n - 1
            assert sum(abs(x) == n - 1 for x in w) == 1
            w = w[:i] + w[i + 1 :]
            n -= 1
    assert not w and n == 1 and len(steps) == 7


def verify(data):
    assert __debug__
    rows = list(map(json.loads, data.read_text().splitlines()))
    assert len(rows) == len({tuple(p["a"]) for p in rows}) == 1200
    counts = Counter()
    for p in rows:
        a, b = p["a"], p["b"]
        assert a == canon(a) and b == canon(b)
        assert canon(list(map(abs, a))) != canon(list(map(abs, b)))
        x, y = signed(tuple(a)), signed(tuple(b))
        assert [x, y] == p["signature"] and abs(x - y) == 2 * p["cc"] and x
        assert run(a, b, p["path"]) == run(b, a, p["reverse"]) == p["cc"]
        assert len(p["path"]) == len(p["reverse"]) >= p["cc"] + 2
        if p["reduce_b"]:
            assert not y
            reduce_zero(b, p["reduce_b"])
        else:
            assert y
        counts[bool(p["reduce_b"]), p["cc"]] += 1
    assert counts == {
        (z, c): 240 if z else 120 for z in [True, False] for c in range(2, 5 if z else 6)
    }
    print("Checked signed endpoint signatures, 2400 paths and 720 reductions", counts)


if __name__ == "__main__":
    verify(folder / "distances.jsonl")
