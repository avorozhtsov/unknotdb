"""Export the Atlas proof graph and a separate, evidence-labelled name index."""

import argparse
import hashlib
import json
import shutil
import sqlite3
from pathlib import Path

from build_graph_identification_sidecar import file_sha256
from unknotdb_cli import identification_connection

GRAPH = "de54cc3d2f36758c05915781559af8f00cc993f2770a914f66b965916d30b726"
IDENTITY = "dd78ca4c391857d3bbc739c70079831f380bb0daedf4cd98d9a96002287b47d3"


def export_proof(src, dest):
    if dest.exists() or file_sha256(src) != GRAPH:
        raise ValueError("Expected the audited proof input and a fresh output")
    shutil.copyfile(src, dest)
    db = sqlite3.connect(dest)
    db.execute("PRAGMA secure_delete=ON")
    with db:
        rows = db.execute(
            "SELECT certificate_id, certificate FROM planar_certificates WHERE instr(certificate, '/Users/')"
        ).fetchall()
        if len(rows) != 1785:
            raise ValueError("Unexpected module path count")
        for old, raw in rows:
            obj = json.loads(raw)
            module = obj["engine"]["spherogram_module"]
            if (
                not module.endswith("/spherogram/__init__.py")
                or raw.count(module.encode()) != 1
            ):
                raise ValueError("Unexpected module path")
            redacted = raw.replace(module.encode(), b"spherogram/__init__.py")
            new = hashlib.sha256(redacted).digest()
            db.execute(
                "UPDATE planar_certificates SET certificate_id=?,certificate=? WHERE certificate_id=?",
                (new, redacted, old),
            )
            db.execute(
                "UPDATE edges SET certificate_id=? WHERE certificate_id=?", (new, old)
            )
    db.execute("VACUUM")
    db.close()
    if any(marker in dest.read_bytes() for marker in (b"/Users/", b"/home/")):
        raise ValueError("Path remaining in proof")
    print("Relocated", len(rows), "module paths", file_sha256(dest))


def export_names(src, proof, dest):
    if file_sha256(src) != IDENTITY or dest.exists():
        raise ValueError("Expected the audited v6 input and a fresh output")
    ids = identification_connection(src, standalone=True)
    g = sqlite3.connect(proof.resolve().as_uri() + "?mode=ro", uri=True)
    vertices = dict(g.execute("SELECT node_id, encoding FROM representations"))
    keys = dict(g.execute("SELECT node_id,rep_key FROM node_keys"))
    for node, k, enc in ids.execute(
        "SELECT node_id,rep_key,encoding FROM graph_vertices"
    ):
        if keys.pop(node) != k or vertices.pop(node) != enc:
            raise ValueError("Representation or key mismatch")
    if keys or vertices:
        raise ValueError("Inconsistent vertex sets")
    db = sqlite3.connect(dest)
    db.executescript("""
        CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT);
        CREATE TABLE names(node_id INTEGER PRIMARY KEY,rep_key BLOB UNIQUE,knot_id TEXT,mirror_bit INTEGER,
            source_evidence_class TEXT, mapping_status TEXT, evidence_id BLOB,evidence_kind TEXT);
        CREATE INDEX by_name ON names(knot_id,node_id);
        CREATE TABLE withheld(node_id INTEGER PRIMARY KEY);
    """)
    with db:
        db.executemany(
            "INSERT INTO meta VALUES(?,?)",
            [
                ("schema", "atlas-names-v1"),
                ("proof_sha256", file_sha256(proof)),
                ("source_index_sha256", IDENTITY),
                (
                    "source_graph_sha256",
                    ids.execute(
                        "SELECT value FROM meta WHERE key='graph_snapshot_sha256'"
                    ).fetchone()[0],
                ),
            ],
        )
        db.executemany(
            "INSERT INTO names VALUES(?,?,?,?,?,?,?,?)",
            ids.execute("""
            SELECT v.node_id,m.rep_key,m.knot_id,m.mirror_bit,m.evidence_class,m.mapping_status,m.evidence_id,e.evidence_kind
            FROM graph_vertex_knot_map m JOIN graph_vertices v USING(rep_key)
            JOIN identification_evidence e USING(evidence_id) ORDER BY v.node_id"""),
        )
        db.executemany(
            "INSERT INTO withheld VALUES(?)",
            ids.execute(
                "SELECT v.node_id FROM blocked JOIN graph_vertices v USING(rep_key) ORDER BY v.node_id"
            ),
        )
        if db.execute(
            "SELECT count(*),count(distinct knot_id),sum(node_id=23077) FROM names"
        ).fetchone() != (88037, 6356, 0):
            raise ValueError("Unexpected name coverage")
    db.close()
    print("Names", file_sha256(dest))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("graph", "identity", "output"):
        cli.add_argument(field, type=Path)
    args = cli.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    proof = args.output / "proof.sqlite"
    export_proof(args.graph, proof)
    export_names(args.identity, proof, args.output / "names.sqlite")
