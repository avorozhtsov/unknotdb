"""Re-evaluate the original 63 pairs under both-end destabilization."""

from pathlib import Path
import json, sys, subprocess, tempfile

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S))
from strand_check import replay


def run(data, code):
    with tempfile.TemporaryDirectory() as td:
        exe = Path(td) / "verify"
        subprocess.run(
            ["rustc", "--edition=2021", "-O", "-C", "overflow-checks=yes", code, "-o", exe],
            check=True,
        )
        out = subprocess.check_output(
            [exe], input="".join(" ".join(map(str, row)) + "\n" for row in data), text=True
        )
    records = {}
    for line in out.splitlines():
        k, mode, c, z, n, d, *cc = line.split()
        assert (
            mode == "1" and z in ("solved", "empty") and int(n) > 0 and (k, int(c)) not in records
        )
        records[k, int(c)] = (z, int(d), list(map(int, cc)))
    assert len(records) == len(data)
    return records


def check(root=S, old="braid_growth.jsonl"):
    assert __debug__
    prev = {r["name"]: r for r in map(json.loads, (root / old).read_text().splitlines())}
    now = {r["name"]: r for r in map(json.loads, (root / "reprice.jsonl").read_text().splitlines())}
    assert set(prev) == set(now) and len(prev) == 63
    jobs = []
    for k, r in prev.items():
        m = now[k]
        for c in [1, 2, 3] if "three" in m else [1, 2]:
            jobs.append([1, k, c, r["det"], *r["word"]])
    results = run(jobs, S / "bounded.rs")
    reduced = saved = free = 0
    higher = []
    for k, r in prev.items():
        a = now[k]
        b = replay(r["word"], a["two"])
        assert b["pair"] <= 1 and b["CC"] == 2 and not b["stab"]
        assert results[k, 1][0] == "empty" and results[k, 2] == ("solved", b["moves"], [2])
        reduced += int(b["moves"] < len(r["growing"]))
        saved += len(r["growing"]) - b["moves"]
        free += int(b["pair"] == 0)
        # The universal cost lower bound counts reductions and switches.
        floor = (len(r["word"]) + 3) // 2
        if "three" in a:
            t = replay(r["word"], a["three"])
            assert t["CC"] == 3 and t["pair"] <= 1 and not t["stab"]
            assert results[k, 3] == ("solved", t["moves"], [3])
            assert t["L10"] < floor + 44 and t["L10"] != b["L10"]
            if t["L10"] < b["L10"]:
                higher.append(k)
            if k == "13a_118":
                assert (b["moves"], t["moves"]) == (33, 14)
        else:
            assert b["L10"] < floor + 33
        assert b["L1000"] < 3000
    assert (reduced, saved, free) == (60, 616, 57)
    assert sorted(higher) == ["11a_44", "13a_118", "13a_200", "13a_254", "13a_3162", "13a_3246"]
    print(len(results), "searches,", reduced, "shorter two-switch paths,", saved, "moves saved")
    print("L10 strictly requires three changes for", sorted(higher))


if __name__ == "__main__":
    check()
