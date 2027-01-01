"""Regenerate all bounded-length distance certificates and the L10 contrast."""

from pathlib import Path
import sys, json, subprocess, tempfile

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))


def verify(path, src):
    assert __debug__
    rows = [json.loads(s) for s in path.read_text().splitlines()]
    assert len({r["name"] for r in rows}) == len(rows) == 63
    data = []
    for r in rows:
        for cap in [1, 2, 3] if r["name"] == "13a_118" else [1, 2]:
            data.append(" ".join(map(str, [r["name"], cap, r["det"], *r["word"]])))
    with tempfile.TemporaryDirectory() as td:
        exe = Path(td) / "lift"
        subprocess.run(
            ["rustc", "--edition=2021", "-O", "-C", "overflow-checks=yes", src, "-o", exe],
            check=True,
        )
        raw = subprocess.check_output([exe], input="\n".join(data) + "\n", text=True)
    hits = {}
    for l in raw.splitlines():
        k, c, z, expanded, dep, *tail = l.split()
        assert (k, int(c)) not in hits and z in ("solved", "empty") and int(expanded) > 0
        hits[k, int(c)] = (z, int(dep), list(map(int, tail)))
    assert len(hits) == len(data)
    cross = 0
    for r in rows:
        k = r["name"]
        assert hits[k, 1][0] == "empty"
        assert hits[k, 2] == ("solved", len(r["growing"]), [2])
        cross += int(len(r["growing"]) > len(r["fixed"]) + 10)
    r = next(r for r in rows if r["name"] == "13a_118")
    assert hits["13a_118", 3] == ("solved", 16, [3])
    assert (len(r["fixed"]), len(r["growing"]), r["half_signature"], r["audit"][3:]) == (
        16,
        35,
        2,
        [0, 0, 0],
    )
    assert cross == 46
    print(
        "Checked 127 searches, 63 two-change minima, 46 strict preferences for extra changes at L10."
    )
    print("13a_118 L10 = 46 at 3 changes, L1000 = 2035 at 2 changes.")


if __name__ == "__main__":
    verify(D / "braid_growth.jsonl", D / "lift.rs")
