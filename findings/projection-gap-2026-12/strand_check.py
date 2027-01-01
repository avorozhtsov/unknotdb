"""Check fifth-strand proofs, using only the standard library for replay."""

from pathlib import Path
import sys, json, subprocess, tempfile, itertools

D = Path(__file__).resolve().parent


def artin(n, word):
    def inverse(w):
        return tuple(-a for a in reversed(w))

    def reduced(w):
        stack = []
        for g in w:
            if stack and stack[-1] == -g:
                stack.pop()
            else:
                stack.append(g)
        return tuple(stack)

    out = [(i + 1,) for i in range(n)]
    for a in word:
        i = abs(a) - 1
        u, v = out[i : i + 2]
        out[i : i + 2] = (
            (reduced(u + v + inverse(u)), u) if a > 0 else (v, reduced(inverse(v) + u + v))
        )
    return out


def algebra():
    for n in range(2, 6):
        delta = [i for j in range(n - 1, 0, -1) for i in range(1, j + 1)]
        for i in range(1, n):
            for sign_i in (1, -1):
                g = sign_i * i
                assert artin(n, delta + [g]) == artin(n, [sign_i * (n - i)] + delta)
                assert artin(n, [g, -g]) == artin(n, [])
            for j in range(1, n):
                if abs(i - j) != 1:
                    continue
                for a, b, c in itertools.product((1, -1), repeat=3):
                    if a != c or a == b:
                        assert artin(n, [a * i, b * j, c * i]) == artin(n, [c * j, b * i, a * j])


def norm(x):
    return min(x[i:] + x[:i] for i in range(len(x))) if x else ()


def sign(t):
    return 1 if t > 0 else -1


def reflect(w, n):
    return norm(tuple(sign(g) * (n - abs(g)) for g in w))


def move(u, n, t):
    assert type(t) == int and 0 <= t < 360
    k, j = divmod(t, 20)
    assert j < len(u)
    w = u[j:] + u[:j]
    a = w[0]
    if k == 0:
        assert abs(abs(a) - abs(w[1])) >= 2
        w = (w[1], a) + w[2:]
    elif k == 1:
        b, c = w[1:3]
        assert abs(a) == abs(c) and abs(abs(a) - abs(b)) == 1 and (a * c < 0 or a * b > 0)
        w = (abs(b) * sign(c), abs(a) * sign(b), abs(b) * sign(a)) + w[3:]
    elif k == 2:
        w = (-a,) + w[1:]
    elif k == 3:
        assert a == -w[1]
        w = w[2:]
    elif k == 4:
        assert abs(a) == n - 1 and all(abs(z) < n - 1 for z in w[1:])
        w = w[1:]
        n -= 1
    elif k <= 12:
        g = (1 if k % 2 else -1) * ((k - 5) // 2 + 1)
        assert abs(g) < n
        w = (g, -g) + w
    elif k == 15:
        assert abs(a) == 1 and all(abs(z) > 1 for z in w[1:])
        w = tuple(z - sign(z) for z in w[1:])
        n -= 1
    else:
        assert n == 4
        if k in (13, 14):
            w = (4 if k == 13 else -4,) + w
        else:
            w = (1 if k == 16 else -1,) + tuple(z + sign(z) for z in w)
        n += 1
    assert n >= 1 and all(0 < abs(z) < n for z in w) and set(map(abs, w)) == set(range(1, n))
    return norm(w), n


def replay(word, ops, trace=False):
    u = norm(tuple(word))
    n = 4
    assert all(0 < abs(t) < n for t in u)
    cc = pair = stab = left = 0
    for j, t in enumerate(ops, 1):
        k = t // 20
        cc += k == 2
        pair += 5 <= k <= 12
        stab += k in (13, 14, 16, 17)
        left += k == 15
        u, n = move(u, n, t)
        if trace:
            print(j, t, n, " ".join(map(str, u)))
    assert n == 1 and not u
    return dict(
        CC=cc,
        moves=len(ops),
        pair=pair,
        stab=stab,
        left=left,
        L10=10 * cc + len(ops),
        L1000=1000 * cc + len(ops),
    )


def trials(rows, src):
    tasks = []
    for r in rows:
        for mode, cap in [(1, r["cap"]), (3, r["cap"]), (3, r["cap"] - 1)]:
            tasks.append([mode, r["name"], cap, r["det"], *r["word"]])
    tail = next(r["residual"] for r in rows if r["name"] == "13a_3301")
    for mode in range(3, 7):
        tasks.append([mode, "residual", 0, 1, *tail])
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "bfs"
        subprocess.run(
            ["rustc", "--edition=2021", "-O", "-C", "overflow-checks=yes", src, "-o", exe],
            check=True,
        )
        lines = subprocess.check_output(
            [exe], input="".join(" ".join(map(str, t)) + "\n" for t in tasks), text=True
        )
    hits = {}
    for line in lines.splitlines():
        name, mode, cap, status, n, d, *cc = line.split()
        key = name, int(mode), int(cap)
        assert key not in hits and status in ("solved", "empty") and int(n) > 0
        hits[key] = (status, int(n), int(d), list(map(int, cc)))
    assert len(hits) == len(tasks)
    for r in rows:
        name = r["name"]
        c = r["cap"]
        assert hits[name, 1, c][0] == hits[name, 3, c - 1][0] == "empty"
        z, _, d, coins = hits[name, 3, c]
        if name == "13a_3301":
            assert z == "empty"
        else:
            assert z == "solved" and d == len(r["route"]) and coins == [c]
        print(name, hits[name, 1, c], hits[name, 3, c])
    for k in [3, 4, 6]:
        assert hits["residual", k, 0][0] == "empty"
    assert hits["residual", 6, 0][1] == 2282204
    assert hits["residual", 5, 0][2:] == (36, [0])
    print("Residual", [hits["residual", k, 0] for k in range(3, 7)])
    return hits


def check(root=D, src=D, cli=False, trace=""):
    assert __debug__
    algebra()
    rows = [json.loads(l) for l in (root / "fifth.jsonl").read_text().splitlines()]
    assert len({r["name"] for r in rows}) == len(rows) == 12
    if cli:
        sys.path.insert(0, str(D))
        import check as old
    for r in rows:
        k = r["name"]
        c = r["cap"]
        costs = replay(r["word"], r["route"], k == trace)
        high = replay(r["word"], r["relaxed"])
        assert c in [2, 3] and high["CC"] == c + 1 and high["pair"] == high["stab"] == 0
        assert costs["CC"] == c and costs["stab"] == 1 and costs["pair"] == int(k == "13a_3301")
        assert costs == r["costs"]
        assert len(r["word"]) == 13 and len(r["relaxed"]) + 10 < len(r["route"])
        assert high["L10"] < 10 * (c + 2) + 8 + (c + 2)
        if k == "13a_3301":
            assert r["route"][0] // 20 == r["route"][1] // 20 == 2 and r["route"][2] // 20 == 3
            u = norm(tuple(r["word"]))
            n = 4
            for t in r["route"][:3]:
                u, n = move(u, n, t)
            assert list(u) == r["residual"] and n == 4 and len(u) == 11 and len(r["route"]) == 39
        if cli:
            pd = old.diagram(
                subprocess.check_output(
                    [old.cli, "pd", "braid:4:" + ",".join(map(str, r["word"]))], text=True
                ).strip()
            )
            assert (
                old.fox(r["word"], 4) == r["det"] and old.signature(pd) == r["half_signature"] <= c
            )
    assert sum(r["half_signature"] == r["cap"] for r in rows) == 7
    return trials(rows, src / "bounded.rs")


if __name__ == "__main__":
    check(cli=True, trace=sys.argv[1] if len(sys.argv) > 1 else "")
