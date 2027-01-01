#!/usr/bin/env python3
"""Replay curated findings and recompute their lower bounds using Python 3.9+."""

import argparse
import atexit
import functools
import hashlib
import json
import re
import subprocess
import tempfile
import zipfile
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def diagram(text):
    text = text.replace(" ", "")
    require(re.fullmatch(r"PD\[X\[\d+(?:,\d+){3}\](?:,X\[\d+(?:,\d+){3}\])*\]", text), "PD syntax")
    entries = list(map(int, re.findall(r"\d+", text)))
    pd = [tuple(entries[i : i + 4]) for i in range(0, len(entries), 4)]
    n = 2 * len(pd)
    for a, b, c, d in pd:
        require(a % n + 1 == c and (b % n + 1 == d or d % n + 1 == b), "orientation")
    require(sorted(x for row in pd for x in row) == sorted(list(range(1, n + 1)) * 2), "PD labels")
    return pd


def inertia(matrix):
    """Signature by symmetric elimination over Q. These inputs use scalar pivots."""
    a = [list(map(Fraction, row)) for row in matrix]
    result = 0
    while a:
        k = next((i for i, row in enumerate(a) if row[i]), None)
        require(k is not None, "unsupported symmetric pivot")
        a[0], a[k] = a[k], a[0]
        for row in a:
            row[0], row[k] = row[k], row[0]
        p = a[0][0]
        result += 1 if p > 0 else -1
        a = [[r[j] - r[0] * a[0][j] / p for j in range(1, len(a))] for r in a[1:]]
    return result


def goeritz(pd):
    """Gordon–Litherland form for both checkerboard color choices."""
    slots = defaultdict(list)
    for i, row in enumerate(pd):
        for j, edge in enumerate(row):
            slots[edge].append((i, j))
    turn = {}
    for a, b in slots.values():
        for (i, j), (k, h) in [(a, b), (b, a)]:
            turn[i, j] = k, (h - 1) % 4
    face = {}
    for start in turn:
        point = start
        while point not in face:
            face[point] = start
            point = turn[point]
        require(point == start, "face cycle")
    regions = set(face.values())
    require(len(regions) == len(pd) + 2, "Euler characteristic")
    colors = {face[0, 0]: 0}
    for _ in regions:
        for (i, j), a in face.items():
            if a in colors:
                colors[face[i, (j + 1) % 4]] = 1 - colors[a]
    require(
        colors.keys() == regions
        and all(colors[v] != colors[face[i, (j + 1) % 4]] for (i, j), v in face.items()),
        "checkerboard",
    )
    values = []
    for white in (0, 1):
        nodes = sorted(v for v in colors if colors[v] == white)
        matrix = [[0] * len(nodes) for _ in nodes]
        correction = 0
        for i, (_, b, _, d) in enumerate(pd):
            j = int(colors[face[i, 0]] != white)
            sign = 1 - 2 * j
            if (d % (2 * len(pd)) + 1 == b) == (j == 0):
                correction += sign
            u, v = [nodes.index(face[i, k]) for k in (j, j + 2)]
            matrix[u][u] += sign
            matrix[v][v] += sign
            matrix[u][v] -= sign
            matrix[v][u] -= sign
        values.append(([row[1:] for row in matrix[1:]], correction))
    return values


def signature(pd):
    values = [inertia(matrix) - correction for matrix, correction in goeritz(pd)]
    require(values[0] == values[1] and values[0] % 2 == 0, "signature mismatch")
    return abs(values[0]) // 2


def determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    value = Fraction(1)
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            value = -value
        value *= rows[i][i]
        for j in range(i + 1, len(rows)):
            factor = rows[j][i] / rows[i][i]
            for k in range(i + 1, len(rows)):
                rows[j][k] -= factor * rows[i][k]
    if value.denominator != 1:
        raise ValueError("nonintegral determinant")
    return int(value)


def obstruction(matrix, proof, order):
    """One diagonal entry cannot be a multiple-square of either ±2/D."""
    i = proof["index"]
    if proof["size"] != len(matrix) or not 0 <= i < len(matrix):
        raise ValueError("cofactor index")
    d = determinant(matrix)
    if abs(d) != order or d != proof["det"] or order <= 1:
        raise ValueError("Goeritz determinant")
    minor = [row[:i] + row[i + 1:] for j, row in enumerate(matrix) if i != j]
    m = determinant(minor)
    if m != proof["cofactor"]:
        raise ValueError("Goeritz cofactor")
    for x in range(order):
        if (m - 2 * x * x) % order == 0 or (m + 2 * x * x) % order == 0:
            raise ValueError("residue does not exclude one change")


def linking_bound(matrices, lower):
    """Check the two shadings independently, with both sign conventions."""
    if len(lower["forms"]) != 2 or len(matrices) != 2:
        raise ValueError("checkerboard count")
    for matrix, proof in zip(matrices, lower["forms"]):
        obstruction(matrix, proof, lower["determinant"])
    return 2


def seifert_data(pd):
    """Return writhe, Seifert circles and component counts with each edge sign."""
    n = len(pd)
    joins = []
    crossings = []
    for a, b, c, d in pd:
        positive = d % (2 * n) + 1 == b
        if not positive:
            b, d = d, b
        require(a % (2 * n) + 1 == c and d % (2 * n) + 1 == b, "orientation")
        # Incoming a leaves on b. Incoming d leaves on c.
        joins.extend(((a, b), (d, c)))
        crossings.append((a, d, 1 if positive else -1))
    require(sorted(x for x, y in joins) == list(range(1, 2 * n + 1)), "incoming arcs")
    require(sorted(y for x, y in joins) == list(range(1, 2 * n + 1)), "outgoing arcs")

    def components(sign):
        parent = list(range(2 * n + 1))

        def find(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for a, b in joins:
            parent[find(a)] = find(b)
        for a, b, _ in crossings:
            require(find(a) != find(b), "crossing on a single Seifert circle")
        for a, b, value in crossings:
            if value == sign:
                parent[find(a)] = find(b)
        return len({find(i) for i in range(1, 2 * n + 1)})

    w = sum(z for _, _, z in crossings)
    circles, plus, minus = (components(i) for i in (0, 1, -1))
    lo = w - circles + 2 * plus - 1
    hi = w + circles - 2 * minus + 1
    require(lo <= hi and lo % 2 == hi % 2 == 0, "invalid Rasmussen interval")
    return dict(
        writhe=w,
        circles=circles,
        positive_components=plus,
        negative_components=minus,
        s_interval=[lo, hi],
    )


def mirror_collari(pd, *, mirror=True):
    """Collari, Theorem 3, on a connected knot diagram or its mirror."""
    # Use the least incoming arc label as each circle's stable identifier.
    n = 2 * len(pd)
    adj = defaultdict(set)
    signed = []
    for a, b, c, d in pd:
        positive = d % n + 1 == b
        if not positive:
            b, d = d, b
        for i, j in [(a, b), (d, c)]:
            adj[i].add(j)
            adj[j].add(i)
        signed.append((a, d, -1 if positive == mirror else 1))
    circle = {}
    for i in range(1, n + 1):
        if i in circle:
            continue
        stack = [i]
        while stack:
            x = stack.pop()
            if x not in circle:
                circle[x] = i
                stack.extend(adj[x])
    edges, incident = defaultdict(set), defaultdict(set)
    for a, b, z in signed:
        i, j = sorted((circle[a], circle[b]))
        require(i != j, "loop on Seifert graph")
        edges[i, j].add(z)
        incident[i].add(z)
        incident[j].add(z)
    neutral = {i for i, signs in incident.items() if len(signs) == 2}
    candidates = sorted([i, j] for (i, j), signs in edges.items()
                        if signs == {-1} and {i, j} <= neutral)
    v = len(incident)
    neg = sum(s == {-1} for s in incident.values())
    # The entire Seifert graph is connected since the subject is a knot.
    ell = int(v == neg)
    delta = int(bool(candidates))
    w = sum(z for _, _, z in signed)
    s = w - v + 2 * (neg - ell + delta) + 1
    require(s % 2 == 0, "odd bound for a knot")
    return dict(writhe=w, circles=v, negative_vertices=neg,
                all_negative_components=ell, delta_minus=delta,
                negative_edges_between_neutral_vertices=candidates, s_lower=s)


def seifert_bound(pd):
    lo, hi = seifert_data(pd)["s_interval"]
    return max(0, lo, -hi) // 2


def positive_smoothing(pd):
    nxt = {}
    for a, b, c, d in pd:
        require(d % (2 * len(pd)) + 1 == b, "expected a positive diagram")
        nxt[a] = b
        nxt[d] = c
    require(len(nxt) == 2 * len(pd) and set(nxt) == set(nxt.values()), "smoothing permutation")
    circles = 0
    while nxt:
        start = next(iter(nxt))
        x = start
        while x in nxt:
            x = nxt.pop(x)
        require(x == start, "bad smoothing")
        circles += 1
    return (len(pd) + 1 - circles) // 2


def gf4_coloring(pd):
    """GF(4) = GF(2)[t]/(t²+t+1). Use two binary coordinates per edge."""
    n = 2 * len(pd)

    def x(i):
        return 1 << (2 * i - 2)

    def y(i):
        return 1 << (2 * i - 1)

    pivots = {}
    for a, b, c, d in pd:
        # Equality of overpass colors and c+b = q(a+b), q=t or t inverse.
        u, v = x(a) ^ x(b), y(a) ^ y(b)
        h, k = (v, u ^ v) if b % n + 1 == d else (u ^ v, u)
        for row in (x(b) ^ x(d), y(b) ^ y(d), x(c) ^ x(b) ^ h, y(c) ^ y(b) ^ k):
            while row:
                j = row.bit_length()
                if j not in pivots:
                    pivots[j] = row
                    break
                row ^= pivots[j]
    require(len(pivots) % 2 == 0, "odd binary rank")
    return n - len(pivots) // 2 - 1


def coloring_dimension(pd, prime, t):
    """Dimension of Alexander quandle colorings on the oriented edge labels."""
    require(prime >= 2 and all(prime % k for k in range(2, int(prime**0.5) + 1)), "prime")
    require(t % prime != 0, "nonzero quandle parameter")
    n = 2 * len(pd)
    pivots = {}
    for a, b, c, d in pd:
        q = t if d % n + 1 == b else pow(t, -1, prime)
        for equation in (((b, 1), (d, -1)), ((c, 1), (a, -q), (b, q - 1))):
            row = {}
            for x, k in equation:
                row[x] = (row.get(x, 0) + k) % prime
            row = {x: k for x, k in row.items() if k}
            while row:
                x = min(row)
                if x not in pivots:
                    inv = pow(row[x], -1, prime)
                    pivots[x] = {i: k * inv % prime for i, k in row.items()}
                    break
                factor = row[x]
                for i, k in pivots[x].items():
                    v = (row.get(i, 0) - factor * k) % prime
                    if v:
                        row[i] = v
                    else:
                        row.pop(i, None)
    return n - len(pivots)


def fox43(pd):
    return coloring_dimension(pd, 43, -1) - 1


def fixed_pairs(pd, info):
    """Check a nonconstant coloring after every pair of switches on the source projection."""
    from itertools import combinations

    n = 2 * len(pd)
    pairs = list(combinations(range(len(pd)), 2))
    require(len(pairs) == len(info["primes"]), "all pairs")
    for index, (i, j) in enumerate(pairs):
        p = info["primes"][index]
        changed = list(pd)
        for k in (i, j):
            a, b, c, d = pd[k]
            changed[k] = (b, c, d, a) if b % n + 1 == d else (d, a, b, c)
        prime, t = (p, -1) if p else (11, 2)
        require(coloring_dimension(changed, prime, t) > 1, f"pair {i},{j}")


def sparse_form(matrix):
    """Eliminate a minimum-degree scalar pivot or an indefinite two by two block."""
    a = {i: {j: Fraction(x) for j, x in enumerate(r) if x} for i, r in enumerate(matrix)}
    sig = 0
    det = Fraction(1)

    def change(i, j, x):
        val = a[i].get(j, 0) - x
        if val:
            a[i][j] = val
        else:
            a[i].pop(j, None)

    while a:
        i = min((k for k in a if k in a[k]), key=lambda k: (len(a[k]), k), default=None)
        if i is None:
            i = next(iter(a))
            j = next(iter(a[i]))
            p = a[i][j]
            det *= -p * p
            r = a.pop(i)
            s = a.pop(j)
            r.pop(j)
            s.pop(i)
            for u in r:
                a[u].pop(i)
                for v in s:
                    change(u, v, r[u] * s[v] / p)
                    change(v, u, r[u] * s[v] / p)
            for u in s:
                a[u].pop(j)
        else:
            r = a.pop(i)
            p = r.pop(i)
            sig += 1 if p > 0 else -1
            det *= p
            for u, x in r.items():
                a[u].pop(i)
                for v, y in r.items():
                    change(u, v, x * y / p)
    require(det.denominator == 1 and det, "degenerate checkerboard form")
    return abs(int(det)), sig


def large_bound(pd, lower):
    results = []
    for matrix, correction in goeritz(pd):
        det, sig = sparse_form(matrix)
        results.append((det, sig - correction))
    require(results[0] == results[1], "checkerboard disagreement")
    det, sig = results[0]
    require(det == lower["determinant"] and abs(sig) == lower["signature_abs"], "invariants")
    require(sig % 2 == 0, "odd knot signature")
    dim = coloring_dimension(pd, lower["prime"], -1)
    require(dim == lower["fox_dimension"], "Fox coloring dimension")
    return max(abs(sig) // 2, dim - 1)


def check_sources(folder, record):
    def pinned(info, field="sha256"):
        f = folder / info["url"].split("/")[-1]
        require(digest(f.read_bytes()) == info[field], str(f))
        return f

    source = record["source"]
    name = record["record"]
    baseline = record["baseline"]
    if "member" in source:
        with zipfile.ZipFile(pinned(source, "archive_sha256")) as z:
            raw = z.read(source["member"])
        require(digest(raw) == source["sha256"], "archive member")
        data = json.loads(raw)
        if "url" in baseline:
            algebra = data["pflichtliste"]["ALGEBRA"]
            for key in ("unknotting_number_upper_bound", "unknotting_number_strict_upper"):
                require(algebra.get(key) is None, "archived upper")
        else:
            old = data
            for key in baseline["field"].split("."):
                old = old[key]
            require(old == baseline["upper"], "prior upper")
            if record["lower_bound"]["method"] == "linking_form":
                require(data["pflichtliste"]["ALGEBRA"]["unknotting_number_strict_lower"]
                        == baseline["lower"], "prior lower")
    else:
        data = json.loads(pinned(source).read_bytes())
    if "url" in baseline:
        rows = json.loads(pinned(baseline).read_bytes())["knots"]
        matches = [r for r in rows if r["stem"] == name]
        if record["lower_bound"]["method"] == "signature_and_fox" and not baseline["listed"]:
            require(not matches and baseline["lower"] is None and baseline["upper"] is None,
                    "unexpected v8 entry")
        else:
            require(
                len(matches) == 1
                and all(matches[0]["u_" + k] == baseline[k] for k in ("lower", "upper")),
                "prior interval",
            )
    if "pflichtliste" in data:
        if record["lower_bound"]["method"] == "signature_and_fox" or "internal_name" in source:
            require(source["member"] == f"knots/{name}_complete_invariants.json", "archive stem")
            require(data["name"] == source["internal_name"], "internal source name")
        else:
            require(data["name"] == name, "source name")
        pd = data["pflichtliste"]["DIAGRAMM"]["pd_code"]
    else:
        pd = data[name]["pd_code"]
    require(pd == record["ordered_pd"], "source diagram")


def first_crossing_count(record):
    previous = record["previous_proof"]
    while "previous_proof" in previous:
        previous = previous["previous_proof"]
    return previous["value"]


def check_fixed_projection(file, data, header, pd, cli):
    fixed = data["fixed_projection"]
    cost = fixed["minimum"]
    sites = fixed["switches"]
    require(cost == len(sites) == len(set(sites)), "distinct direct sites")
    require(all(isinstance(i, int) and 0 <= i < len(pd) for i in sites), "direct site")
    ref = fixed["upper_bound"]
    path = ROOT / ref["certificate"]
    raw = path.read_bytes()
    require(digest(raw) == ref["sha256"], "direct proof digest")
    head, body = raw.decode("ascii").split("\n---\n")
    expected = [line for line in header.splitlines() if not line.startswith("supersedes: ")]
    expected = [f"value: {cost}" if line.startswith("value: ") else line for line in expected]
    require(head.splitlines() == expected, "same diagram and source")
    ops = body.splitlines()
    require(ops[:cost] == [f"XC c={i}" for i in sites], "direct sequence")
    require(len(ops) == ref["moves"] and cost == ref["value"] and
            sum(op.startswith("XC ") for op in ops) == cost, "direct cost")
    require(data["upper_bound"]["value"] <= cost, "unrestricted bound")
    subprocess.run([cli, "verify", path], check=True)
    source = file.parent / "fixed/direct.rs"
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "direct"
        entry = Path(tmp) / "entry.rs"
        # Only checked integer constants enter the driver. The diagram goes via stdin.
        det = fixed["determinant"]
        require(type(det) is int and all(type(i) is int for i in sites), "integer controls")
        entry.write_text(
            f'const N: usize = {len(pd)}; const CAP: usize = {len(sites)-1};\n'
            f'include!({json.dumps(str(source), ensure_ascii=False)});\n'
            f'fn main() {{ verify({sites}, {det}) }}\n'
        )
        subprocess.run(["rustc", "--edition=2021", "-O", "-C", "overflow-checks=yes",
                        entry, "-o", exe], check=True)
        out = subprocess.check_output([exe], input=json.dumps(pd), text=True)
    require(json.loads(out) == fixed["counts_by_size"], "direct enumeration")


@functools.lru_cache(maxsize=1)
def flat_program():
    tmp = tempfile.TemporaryDirectory()
    exe = Path(tmp.name) / "flat"
    source = ROOT / "findings/flat-2026-12/flat.rs"
    subprocess.run(["rustc", "--edition=2021", "-C", "overflow-checks=yes",
                    "-O", source, "-o", exe], check=True)
    atexit.register(tmp.cleanup)
    return exe


def check_uniform(record, pd, cc, ops):
    graph = seifert_data(pd)
    require(abs(graph["writhe"]) == len(pd), "expected uniform sign")
    require(record["seifert_graph"] == graph, "smoothing data mismatch")
    bound = record["lower_bound"]
    require(bound["method"] == "kawamura_lobb", "Seifert bound")
    require(2 * cc == len(pd) + 1 - graph["circles"] == 2 * bound["value"],
            "expected sharp genus bound")
    require(record["baseline"]["upper"] is None, "expected empty v8 upper")
    require(record["baseline"]["lower"] <= cc, "baseline lower exceeds witness")
    require(record["prior_rf"]["cc"] == cc and record["prior_rf"]["moves"] >= len(ops),
            "RF comparison mismatch")
    proof = record.get("minimum_moves")
    if proof is None:
        require(len(pd) > 96, "missing move proof")
        return
    require(len(pd) <= 96, "flat checker capacity")
    raw = subprocess.check_output([flat_program()], input=json.dumps(pd), text=True)
    residual, possible, states, edges, trials = raw.split()
    require(int(residual) > 0 and possible in ("true", "false"), "flat reduction")
    minimum = len(pd) + (1 if possible == "true" else 2)
    require(proof == dict(value=minimum, residual=int(residual),
                          at_most_one_slide=possible == "true", states=int(states),
                          deletions=int(edges), trials=int(trials)), "flat proof mismatch")
    require(len(ops) == minimum and ops.count("R3") == minimum - len(pd),
            "move lower bound not attained")


def check_isotopic_bound(data, subject, cli):
    """Replay an alphabet R equivalence before computing the signed bound."""
    lower = data["lower_bound"]
    require(lower["method"] == "collari_after_moves", "expected alternate diagram")
    proof = ROOT / lower["certificate"]
    raw = proof.read_bytes()
    require(digest(raw) == lower["sha256"], "isotopy digest")
    header, body = raw.decode("ascii").split("\n---\n")
    keys = [line.split(":", 1)[0] for line in header.splitlines()]
    require(keys == ["---", "claim", "value", "subject", "  canon", "  pd", "  record",
                     "target", "  pd", "alphabet", "chirality", "assumes", "claim_source",
                     "witness_author", "witness_date"], "isotopy fields")
    source, rest = header.split("\ntarget:\n")
    require(source.startswith("---\nclaim: equivalent\nvalue: 0\nsubject:\n"), "isotopy claim")
    h = dict(x.strip().split(": ", 1) for x in source.splitlines() if ": " in x)
    require(json.loads(h["record"]) == data["record"], "isotopy record")
    require(diagram(json.loads(h["pd"])) == subject, "isotopy subject")
    target, fields = rest.split("\n", 1)
    require(target.startswith("  pd: "), "target PD field")
    require(fields.startswith("alphabet: R\nchirality: unknotdb\nassumes: []\n"), "isotopy rules")
    require(all(m.split()[0] in ("R3", "R2+") for m in body.splitlines()), "unexpected move")
    subprocess.run([cli, "verify", proof], check=True)
    pd = diagram(json.loads(target[6:]))
    require(type(lower["mirror"]) is bool, "expected mirror flag")
    counts = mirror_collari(pd, mirror=lower["mirror"])
    require(counts == lower["counts"], "alternate Seifert graph mismatch")
    require(counts["s_lower"] == 2 * lower["value"], "Collari bound mismatch")
    return lower["value"]


def check(file, cli, folder):
    data = json.loads(file.read_bytes())
    if folder:
        check_sources(folder, data)
    pd = diagram(data["ordered_pd"])
    upper = data["upper_bound"]
    cert = ROOT / upper["certificate"]
    raw = cert.read_bytes()
    require(digest(raw) == upper["sha256"], "certificate hash")
    expected = subprocess.check_output([cli, "id", cert], text=True).strip()
    require(expected == upper["certificate"], "certificate id")
    subprocess.run([cli, "verify", cert], check=True)
    header, trace = raw.decode("ascii").split("\n---\n")
    fields = dict(line.strip().split(": ", 1) for line in header.splitlines() if ": " in line)
    require(fields["claim"] == "unknotting_number_le" and fields["assumes"] == "[]", "claim")
    require(json.loads(fields["record"]) == data["record"], "record")
    shift = data["edge_shift"]
    shifted = [tuple((x - shift - 1) % (2 * len(pd)) + 1 for x in row) for row in pd]
    require(diagram(json.loads(fields["pd"])) == shifted, "ordered PD mismatch")
    ops = [line.split()[0] for line in trace.splitlines()]
    cc = ops.count("XC")
    require(
        cc == int(fields["value"]) == upper["value"] and len(ops) == upper["moves"], "trace cost"
    )
    lower = data.get("lower_on_input", data["lower_bound"])
    methods = {
        "linking_form": lambda p: linking_bound([a for a, _ in goeritz(p)], lower),
        "kawamura_lobb": seifert_bound,
        "mirror_collari": lambda p: mirror_collari(p)["s_lower"] // 2,
        "signature": signature,
        "signature_and_fox": lambda p: large_bound(p, lower),
        "fox43": fox43,
        "fox_prime": lambda p: coloring_dimension(p, lower["prime"], -1) - 1,
        "gf4_coloring": gf4_coloring,
        "positive_smoothing": positive_smoothing,
    }
    bound = methods[lower["method"]](pd)
    require(bound == lower["value"] and bound <= cc, "lower bound mismatch")
    if file.parent.name == "seifert-2026-12":
        if data["record"] == "flip_n13_p5_s4":
            require(lower["method"] == "mirror_collari", "expected mirror calculation")
            require(data["mirror_collari"] == mirror_collari(pd), "Collari graph mismatch")
            require(seifert_bound(pd) == 9 and bound == 10, "expected sharper lower bound")
        else:
            require(lower["method"] == "kawamura_lobb", "expected Seifert graph bound")
        require(data["baseline"]["upper"] is None, "expected no prior upper")
        require(data["baseline"]["lower"] <= bound, "regression in lower bound")
        require(data["seifert_graph"] == seifert_data(pd), "Seifert graph mismatch")
    if file.parent.name == "flat-2026-12":
        check_uniform(data, pd, cc, ops)
    if file.parent.name == "linking-2026-12":
        require(lower["method"] == "linking_form" and bound == cc == 2, "sharp linking bound")
        require((data["baseline"]["lower"], data["baseline"]["upper"]) == (1, 2), "prior bounds")
    rerouted = file.parent.name == "rerouted-2026-12"
    if rerouted:
        check_fixed_projection(file, data, header, pd, cli)
        require(data["baseline"]["upper"] is None, "unexpected archived upper")
        require(data["baseline"]["lower"] <= cc < first_crossing_count(data),
                "expected fewer crossing changes")
    if (rerouted or file.parent.name in {"seifert-2026-12", "flip-2026-12", "large-2026-12"}
            or file.name in {"lj-579.json", "double-6.json"}):
        previous = data.get("previous_proof")
        last_cost = (cc, len(ops))
        successor = fields
        while previous is not None:
            old = ROOT / previous["certificate"]
            saved = old.read_bytes()
            require(digest(saved) == previous["sha256"], "historical proof hash")
            require(successor.get("supersedes") == "[" + digest(saved) + "]", "supersedes")
            old_head, old_body = saved.decode("ascii").split("\n---\n")
            require(fields["pd"] in old_head and fields["record"] in old_head, "previous subject")
            old_steps = old_body.splitlines()
            prior = (sum(op.startswith("XC ") for op in old_steps), len(old_steps))
            require(prior == (previous["value"], previous["moves"]), "historical cost")
            require(last_cost < prior, "expected a better path")
            last_cost = prior
            successor = dict(line.strip().split(": ", 1) for line in old_head.splitlines()
                             if ": " in line)
            previous = previous.get("previous_proof")
            subprocess.run([cli, "verify", old], check=True)
        require("supersedes" not in successor, "incomplete proof history")
    if file.parent.name == "seifert-2026-12":
        if data["record"] == "kf121_sh-1_tw-3":
            fixed = data["fixed_projection"]
            indices = [28, 1, 4, 5, 6, 16, 17, 38, 39]
            require(fixed["minimum"] == cc == 9 and fixed["switches"] == indices, "direct cost")
            require(trace.splitlines()[:9] == [f"XC c={i}" for i in indices], "switch order")
            require(data["seifert_graph"]["s_interval"] == [-24, -16], "initial s bounds")
            source = file.parent / "fixed/direct.rs"
            with tempfile.TemporaryDirectory() as tmp:
                exe = Path(tmp) / "fixed"
                subprocess.run(
                    ["rustc", "--edition=2021", "-O", "-C", "overflow-checks=yes",
                     source, "-o", exe], check=True
                )
                subprocess.run([exe], input=json.dumps(pd), text=True, check=True)
    if lower["method"] == "fox43":
        require(bound == cc == 2 and len(pd) == 30, "expected sharp Fox bound")
        fixed = data["fixed_projection"]
        fixed_pairs(pd, fixed)
        reference = fixed["upper_bound"]
        direct = ROOT / reference["certificate"]
        saved = direct.read_bytes()
        require(digest(saved) == reference["sha256"], "fixed trace hash")
        other, body = saved.decode("ascii").split("\n---\n")
        base = "\n".join(line for line in header.splitlines() if not line.startswith("supersedes: "))
        require(other == base.replace("value: 2", "value: 3"), "same diagram and record")
        actions = [line.split()[0] for line in body.splitlines()]
        require(actions[:3] == ["XC"] * 3 and actions.count("XC") == 3, "direct switches")
        require(reference["value"] == 3 and len(actions) == reference["moves"], "direct cost")
        subprocess.run([cli, "verify", direct], check=True)
    if file.parent.name == "flip-2026-12":
        require(data["baseline"]["upper"] is None, "expected no prior upper")
        require(data["baseline"]["lower"] == bound, "prior lower")
    if data["record"] == "flip_n15_p5_s3":
        alt = data["alternative_L10"]
        other = ROOT / alt["certificate"]
        saved = other.read_bytes()
        require(digest(saved) == alt["sha256"], "alternative proof hash")
        head, moves = saved.decode("ascii").split("\n---\n")
        info = dict(l.strip().split(": ", 1) for l in head.splitlines() if ": " in l)
        for key in ("pd", "record", "claim", "assumes", "canon"):
            require(info[key] == fields[key], "alternative subject or claim")
        count = sum(line.startswith("XC ") for line in moves.splitlines())
        steps = len(moves.splitlines())
        require(count == int(info["value"]) == alt["value"], "alternative changes")
        require(steps == alt["moves"] and count > cc, "alternative length")
        prior = data["previous_proof"]
        while prior["revision"] != "c630a7c7bf39dab3676e9e4fb6de5bf6efc577d4":
            prior = prior["previous_proof"]
        require(10 * count + steps == 460, "historical alternative L10")
        require(10 * cc + len(ops) < 460, "improvement over alternative")
        require(10 * prior["value"] + prior["moves"] > 460, "prior L10")
        subprocess.run([cli, "verify", other], check=True)
    if file.parent.name == "large-2026-12":
        prior = data["baseline"]
        require(lower["method"] == "signature_and_fox", "large diagram obstruction")
        require(prior["upper"] is None and len(pd) > 80, "large diagram without a listed upper")
        require(file.stem == data["record"], "archive stem")
        if prior["listed"]:
            require(prior["lower"] <= bound, "regression in lower bound")
        else:
            require(prior["lower"] is None, "unexpected prior lower")
    if file.parent.name == "mixed-2026-12":
        require(bound == cc == data["baseline"]["lower"], "expected sharp signature bound")
        require(data["baseline"]["upper"] is None and lower["method"] == "signature", "batch")
    if "lower_on_input" in data:
        result = check_isotopic_bound(data, shifted, cli)
        require(bound < result <= cc, "alternate lower bound")
        bound = result
    print(
        f"{data['record']}  {bound} <= u <= {cc}  moves {len(ops)}  "
        f"L10 {len(ops) + 10 * cc}  L1000 {len(ops) + 1000 * cc}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier", type=Path, default=ROOT / "verifier/target/release/unknotdb")
    parser.add_argument(
        "--sources", type=Path, help="Check original files downloaded under their URL basenames"
    )
    args = parser.parse_args()
    files = sorted((ROOT / "findings").rglob("*.json"))
    require(files, "empty findings directory")
    for path in files:
        check(path, args.verifier, args.sources)
