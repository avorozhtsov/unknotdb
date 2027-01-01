"""Package only allow-listed release data and tracked sources from a clean revision."""

import argparse
import gzip
import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

from research_lookup import PANEL, RUNS, checked

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "unknotdb-atlas-v1"
SOURCES = [
    "certs",
    "findings",
    "verifier",
    "runtime",
    "LICENSE-MIT",
    "LICENSE-APACHE",
    "CONTRIBUTING.md",
    "docs/atlas.md",
    "docs/research-lookup.md",
    "schema/routing-sidecar-v1.md",
    "tools/check_findings.py",
    "tools/atlas.py",
    "tools/check_atlas.py",
    "tools/audit_research_lookup.py",
    "tools/unknotdb_cli.py",
    "tools/build_graph_identification_sidecar.py",
    "tools/research_lookup.py",
    "tools/prepare_atlas.py",
    "tools/package_atlas.py",
    "tools/tests/test_research_lookup.py",
]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode().strip()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("data", "lane", "output"):
        cli.add_argument(field, type=Path)
    args = cli.parse_args()
    if git("status", "--porcelain", "--", *SOURCES):
        raise ValueError("Uncommitted sources")
    files = {
        f: (ROOT / f).read_bytes() for f in git("ls-files", "--", *SOURCES).splitlines()
    }
    files["README.md"] = files["docs/atlas.md"]
    for name in ("proof", "routing", "names", "research"):
        files[name + ".sqlite"] = (args.data / (name + ".sqlite")).read_bytes()
    for path, digest in (("tasks.json", PANEL), ("final-evaluations.json.gz", RUNS)):
        files["lane/" + path] = checked(args.lane / path, digest)
    files["manifest.json"] = (
        json.dumps(
            {
                "edition": PREFIX,
                "source_commit": git("rev-parse", "HEAD"),
                "rf_knots_commit": "1651711ebb60077e8c47d4d1156e6390e729194f",
                "sha256": {
                    f: hashlib.sha256(data).hexdigest() for f, data in files.items()
                },
            },
            sort_keys=True,
            indent=2,
        )
        + "\n"
    ).encode()
    args.output.mkdir(parents=True, exist_ok=True)
    artifact = args.output / (PREFIX + ".tar.gz")
    with (
        artifact.open("xb") as raw,
        gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6
        ) as gz,
        tarfile.open(fileobj=gz, mode="w|") as tar,
    ):
        for name, data in sorted(files.items()):
            if name not in {"tools/package_atlas.py", "tools/prepare_atlas.py"} and (
                b"/Users/" in data or b"/home/" in data
            ):
                raise ValueError("Check paths: " + name)
            info = tarfile.TarInfo(PREFIX + "/" + name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
    (args.output / "SHA256SUMS").write_text(f"{digest}  {artifact.name}\n")
    print(artifact, digest)


if __name__ == "__main__":
    main()
