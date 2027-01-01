"""Certify fixed-projection minima and replay both paths for 14-crossing records."""

import sys, json, hashlib, subprocess, tempfile
from pathlib import Path
from collections import Counter
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor

folder = Path(__file__).resolve().parent
root = folder.parents[1]
sys.path.insert(0, str(root / "tools"))
from check_findings import diagram, signature, require

cli = root / "verifier/target/release/unknotdb"


def fox(pd, changed):
    # Walk the oriented component. A variable is constant between underpasses.
    n = len(pd)
    visits = [None] * (2 * n)
    for i, (a, b, c, d) in enumerate(pd):
        j = d if d % (2 * n) + 1 == b else b
        visits[a - 1] = (i, i in changed)
        visits[j - 1] = (i, i not in changed)
    coeff = [[0] * n for i in range(n)]
    t = 0
    for j, over in visits:
        if over:
            coeff[j][t] += 2
        else:
            coeff[j][t] -= 1
            t = (t + 1) % n
            coeff[j][t] -= 1
    # The minor is computed by fraction-free elimination.
    n -= 1
    prev = 1
    for i in range(n - 1):
        p = next((k for k in range(i, n) if coeff[k][i]), None)
        if p is None:
            return 0
        coeff[i], coeff[p] = coeff[p], coeff[i]
        row = coeff[i]
        pivot = row[i]
        for k in range(i + 1, n):
            r = coeff[k]
            u = r[i]
            for j in range(i + 1, n):
                r[j] = (r[j] * pivot - u * row[j]) // prev
        prev = pivot
    return abs(coeff[n - 1][n - 1])


def bracket_product(pd, changed):
    # Kauffman state sum at A=2 and A=1/2 modulo the same prime.
    # A switch exchanges the two smoothing weights. The product removes framing.
    p = 1000003
    a = 2
    b = pow(a, -1, p)
    delta = (-a * a - b * b) % p
    n = len(pd)
    signs = [-1 if j in changed else 1 for j in range(n)]

    def visit(i, links, loops):
        if i == n:
            q = pow(delta, loops - 1, p)
            return q, q
        x, y, z, w = pd[i]
        pos = neg = 0
        for h, edges in enumerate((((x, y), (z, w)), ((x, w), (y, z)))):
            v = links.copy()
            c = loops
            for s, t in edges:
                # Open ends paired by the previously processed smoothings.
                u = v.pop(s, s)
                if u == t:
                    v.pop(t)
                    c += 1
                    continue
                j = v.pop(t, t)
                v[u] = j
                v[j] = u
            plus, minus = visit(i + 1, v, c)
            f, g = (a, b) if (h == 0) == (signs[i] > 0) else (b, a)
            pos += f * plus
            neg += g * minus
        return pos % p, neg % p

    x, y = visit(0, {}, 0)
    return x * y % p


def verify(data, source, k, tmp, direct):
    raw = data["text"].encode("ascii")
    require(hashlib.sha256(raw).hexdigest() == data["sha256"], "hash")
    tmp.write_bytes(raw)
    subprocess.run([cli, "verify", tmp], check=True, stdout=subprocess.PIPE)
    head, body = data["text"].split("\n---\n")
    h = dict(s.strip().split(": ", 1) for s in head.splitlines() if ": " in s)
    require(
        h["claim"] == "unknotting_number_le"
        and h["alphabet"] == "X"
        and h["assumes"] == "[]"
        and int(h["value"]) == k,
        "claim",
    )
    pd = diagram(json.loads(h["pd"]))
    # Cyclic relabelling is allowed. Keep every crossing and slot in place.
    require(
        len(pd) == len(source) == 14
        and len({(a - b) % 28 for row, ref in zip(pd, source) for a, b in zip(row, ref)}) == 1,
        "ordered PD",
    )
    moves = body.splitlines()
    xc = [j for j, m in enumerate(moves) if m.startswith("XC ")]
    require(len(xc) == k, "CC")
    if direct:
        require(xc == list(range(k)) and len(set(moves[:k])) == k, "initial switches")
    return len(moves)


def check(r):
    pd = diagram(r["pd"])
    h = signature(pd)
    require(h == r["half_signature"] <= 2, "signature")
    k = r["direct_cc"]
    require(k in (3, 4), "direct cap")
    with tempfile.TemporaryDirectory() as t:
        d = verify(r["direct"], pd, k, Path(t) / "direct.txt", True)
        m = verify(r["mixed"], pd, 2, Path(t) / "mixed.txt", False)
    cnt = Counter()
    for j in range(k):
        for sites in combinations(range(14), j):
            cnt["subsets"] += 1
            if fox(pd, sites) != 1:
                continue
            cnt["brackets"] += 1
            require(bracket_product(pd, sites) != 1, "unresolved subset")
    cnt["exact"] += int(h == 2)
    cnt["four"] += int(k == 4)
    cnt[
        "L10 better" if m + 20 < d + k * 10 else "L10 tie" if m + 20 == d + k * 10 else "L10 worse"
    ] += 1
    require(m + 2000 < d + k * 1000, "L1000")
    return (r["name"], h, k, d, m, d + k * 10, m + 20, d + k * 1000, m + 2000), cnt


if __name__ == "__main__":
    rows = list(map(json.loads, (folder / "pairs14.jsonl").read_text().splitlines()))
    require(len({r["name"] for r in rows}) == len(rows) == 489, "coverage")
    total = Counter()
    with ProcessPoolExecutor(5) as pool:
        for row, c in pool.map(check, rows):
            print(*row, flush=True)
            total.update(c)
    require(total["exact"] == 236 and total["four"] == 1 and total["subsets"] == 52198, "summary")
    print(len(rows), total)
