"""Audit the two paths and rule out every direct subset of at most two."""

from pathlib import Path
from itertools import combinations
import hashlib, sys, json, tempfile, subprocess
from collections import defaultdict, Counter

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "tools"))
from check_findings import diagram, signature, determinant, require

cli = root / "verifier/target/release/unknotdb"
folder = Path(__file__).resolve().parent


def fox(w, n):
    rows = [[int(i == j) for j in range(n - 1)] for i in range(n)]
    for g in w:
        a, b = abs(g) - 1, abs(g)
        if g < 0:
            a, b = b, a
        rows[a], rows[b] = [2 * x - y for x, y in zip(rows[a], rows[b])], rows[a]
    for i in range(n - 1):
        rows[i][i] -= 1
    return abs(determinant(rows[:-1]))


def bracket(w, n, a, p):
    """Temperley-Lieb closure with one free circle valued at 1."""
    loop = (-a * a - pow(a, -2, p)) % p
    identity = tuple(list(range(n, 2 * n)) + list(range(n)))
    states = {identity: 1}
    for g in w:
        i = n + abs(g) - 1
        j = i + 1
        u = pow(a, 1 if g > 0 else -1, p)
        v = pow(u, -1, p)
        out = defaultdict(int)
        for match, value in states.items():
            out[match] += u * value
            x, y = match[i], match[j]
            if x == j:
                out[match] += v * value * loop
            else:
                z = list(match)
                z[x], z[y] = y, x
                z[i], z[j] = j, i
                out[tuple(z)] += v * value
        states = {k: x % p for k, x in out.items() if x % p}
    result = 0
    for match, value in states.items():
        unseen = set(range(2 * n))
        rings = 0
        while unseen:
            rings += 1
            i = min(unseen)
            while i in unseen:
                unseen.remove(i)
                unseen.remove(match[i])
                i = identity[match[i]]
        result += value * pow(loop, rings - 1, p)
    return result % p


def obstruction(word, n):
    count = 0
    for k in range(3):
        for sites in combinations(range(len(word)), k):
            w = word.copy()
            for j in sites:
                w[j] *= -1
            if fox(w, n) != 1:
                continue
            # A framing change multiplies the bracket by a signed monomial.
            # Its product with the reciprocal evaluation is unchanged.
            p = 1000003
            a = 2
            require(
                bracket(w, n, a, p) * bracket(w, n, pow(a, -1, p), p) % p != 1, "unresolved subset"
            )
            count += 1
    return count


def verify(data, pd, expected, tmp):
    raw = data["text"].encode("ascii")
    require(hashlib.sha256(raw).hexdigest() == data["sha256"], "witness hash")
    tmp.write_bytes(raw)
    subprocess.run([cli, "verify", tmp], check=True, stdout=subprocess.PIPE)
    head, body = data["text"].split("\n---\n")
    fields = dict(z.strip().split(": ", 1) for z in head.splitlines() if ": " in z)
    require(
        fields["assumes"] == "[]"
        and fields["claim"] == "unknotting_number_le"
        and fields["alphabet"] == "X",
        "claim",
    )
    require(diagram(json.loads(fields["pd"])) == pd, "ordered PD")
    moves = body.splitlines()
    xc = [j for j, m in enumerate(moves) if m.startswith("XC ")]
    require(len(xc) == expected == int(fields["value"]), "cost")
    if expected == 3:
        require(xc == [0, 1, 2] and len(set(moves[:3])) == 3, "direct prefix")
    return len(moves)


if __name__ == "__main__":
    stats = Counter()
    names = set()
    with tempfile.TemporaryDirectory() as td:
        for line in (folder / "proofs.jsonl").read_text().splitlines():
            r = json.loads(line)
            n = r["strands"]
            word = r["word"]
            require(r["name"] not in names, "duplicate")
            names.add(r["name"])
            arg = f"braid:{n}:" + ",".join(map(str, word))
            pd = diagram(subprocess.check_output([cli, "pd", arg], text=True).strip())
            h = signature(pd)
            require(h == r["half_signature"] <= 2, "signature")
            d = verify(r["direct"], pd, 3, Path(td) / "direct.txt")
            m = verify(r["mixed"], pd, 2, Path(td) / "mixed.txt")
            stats["brackets"] += obstruction(word, n)
            stats["subsets"] += 1 + len(word) + len(word) * (len(word) - 1) // 2
            stats["exact"] += int(h == 2)
            stats["L10 better" if m < d + 10 else "L10 tie" if m == d + 10 else "L10 worse"] += 1
            require(m < d + 1000, "L1000")
            print(r["name"], h, d, m, d + 30, m + 20, d + 3000, m + 2000)
    require(len(names) == 137 and stats["exact"] == 68, "coverage")
    print(len(names), stats)
