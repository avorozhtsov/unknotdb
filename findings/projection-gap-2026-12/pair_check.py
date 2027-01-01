"""Check the two paths and exhaust every non-growing prefix through two switches."""

import sys, json, itertools, hashlib, subprocess
from pathlib import Path
from collections import Counter

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
import check as old


def norm(x):
    return min(x[i:] + x[:i] for i in range(len(x))) if x else ()


def rewrite(y, n, kind):
    a = y[0]
    if kind == 0:
        assert abs(abs(a) - abs(y[1])) > 1
        return (y[1], a) + y[2:], n
    if kind == 1:
        a, b, c = y[:3]
        assert abs(a) == abs(c) and abs(abs(a) - abs(b)) == 1
        assert a * c < 0 or a * b > 0
        sign = lambda z: 1 if z > 0 else -1
        return (sign(c) * abs(b), sign(b) * abs(a), sign(a) * abs(b)) + y[3:], n
    if kind == 2:
        return (-a,) + y[1:], n
    if kind == 3:
        assert y[1] == -a
        return y[2:], n
    if kind == 4:
        assert abs(a) == n - 1 and all(abs(z) < n - 1 for z in y[1:])
        return y[1:], n - 1
    assert 5 <= kind <= 10
    g = (kind - 5) // 2 + 1
    assert g < n
    if kind % 2 == 0:
        g = -g
    return (g, -g) + y, n


def replay(word, path, cap, growth):
    u = norm(tuple(word))
    n = 4
    cc = 0
    count = 0
    at = None
    assert max(map(abs, u)) == 3 and all(1 <= abs(x) <= 3 for x in u)
    for t in path:
        assert isinstance(t, int) and 0 <= t < 220
        k, i = divmod(t, 20)
        assert i < len(u)
        if k >= 5:
            count += 1
            at = cc
        v, n = rewrite(u[i:] + u[:i], n, k)
        cc += k == 2
        u = norm(v)
        assert max(map(abs, u), default=0) == n - 1
    assert (n, u, cc, count) == (1, (), cap, growth)
    return at


def same_orbit(start):
    # Free cyclic rotations. Cancellation or removal of the unique
    # outermost letter can reduce size at any stage.
    seen = set(start)
    q = sorted(seen)
    for w in q:
        assert w
        high = max(map(abs, w))
        single = sum(abs(x) == high for x in w) == 1
        for i, a in enumerate(w):
            y = w[i:] + w[:i]
            v = None
            if single and abs(a) == high:
                v = norm(y[1:])
                if v not in seen:
                    seen.add(v)
                    q.append(v)
            if len(y) < 2:
                continue
            b = y[1]
            if b == -a:
                v = norm(y[2:])
            elif abs(abs(a) - abs(b)) == 2:
                v = norm((b, a) + y[2:])
            elif (
                len(y) >= 3
                and abs(abs(a) - abs(b)) == 1
                and (a == -y[2] or (a == y[2] and a * b > 0))
            ):
                c = y[2]
                v = norm(
                    (
                        abs(b) if c > 0 else -abs(b),
                        abs(a) if b > 0 else -abs(a),
                        abs(b) if a > 0 else -abs(b),
                    )
                    + y[3:]
                )
            if v is not None and v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def changes(words):
    return {norm(w[:i] + (-a,) + w[i + 1 :]) for w in words for i, a in enumerate(w)}


def prove(word):
    # One representative per identical signed cyclic word suffices.
    zero = same_orbit([norm(tuple(word))])
    first = same_orbit(changes(zero))
    final = changes(first)
    survivors = set()
    for w in zero | first | final:
        n = max(map(abs, w)) + 1
        if old.fox(w, n) == 1:
            survivors.add(w)
    p = 1000003
    unresolved = set()
    for w in survivors:
        n = max(map(abs, w)) + 1
        if old.bracket(w, n, 2, p) * old.bracket(w, n, pow(2, -1, p), p) % p == 1:
            unresolved.add(w)
    extra = same_orbit(unresolved) if unresolved else set()
    return [len(zero), len(first), len(final), len(survivors), len(unresolved), len(extra)]


def check(path, write=False):
    assert __debug__
    rows = [json.loads(l) for l in path.read_text().splitlines()]
    assert len(rows) == len({r["name"] for r in rows}) == 63
    counts = Counter()
    for r in rows:
        w = r["word"]
        at = replay(w, r["growing"], 2, 1)
        replay(w, r["fixed"], 3, 0)
        assert old.fox(w, 4) == r["det"]
        arg = "braid:4:" + ",".join(map(str, w))
        pd = old.diagram(subprocess.check_output([old.cli, "pd", arg], text=True).strip())
        sig = old.signature(pd)
        assert sig <= 2
        data = prove(w)
        if write:
            r.update(half_signature=sig, audit=data)
        assert r["half_signature"] == sig and r["audit"] == data
        counts["before_last"] += int(data[4] == 0)
        counts["exact"] += int(sig == 2)
        counts["both"] += int(sig == 2 and not data[4])
        counts["at" + str(at)] += 1
        print(r["name"], sig, len(r["fixed"]), len(r["growing"]), at, data, flush=True)
    if write:
        path.write_text("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows))
    assert counts == Counter(exact=30, at1=24, at0=20, at2=19, before_last=5, both=1)
    print(counts)


if __name__ == "__main__":
    check(D / "braid_growth.jsonl")
