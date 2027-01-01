import sqlite3
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import atlas
import research_lookup
import unknotdb_cli


class ResearchTests(unittest.TestCase):
    def test_rotation_and_signs(self):
        self.assertEqual(
            research_lookup.key([1, -2, 1]), research_lookup.key([-2, 1, 1])
        )
        self.assertNotEqual(
            research_lookup.key([1, -2, 1]), research_lookup.key([-1, 2, -1])
        )
        research_lookup.replay(3, [1, 2, 1], [2, 1, 2], [("braid", 1)])
        with self.assertRaises(ValueError):
            research_lookup.replay(3, [1, 2, 1], [2, 1, 2], [("commute", 1)])
        with self.assertRaises(ValueError):
            research_lookup.replay(3, [1, 2, 1], [2, 1, 2], [])

    def test_route_tradeoff(self):
        db = sqlite3.connect(":memory:")
        db.executescript("""
            ATTACH ':memory:' AS routing;
            CREATE TABLE nodes(node_id INTEGER PRIMARY KEY,u_upper_bound);
            CREATE TABLE edges(edge_id INTEGER PRIMARY KEY,source_node,target_node,cc_cost);
            CREATE TABLE routing.edge_costs(edge_id INTEGER PRIMARY KEY,semantic_moves);
            INSERT INTO nodes VALUES(1,1),(2,1),(3,0);
            INSERT INTO edges VALUES(1,1,3,1),(2,1,2,1),(3,2,3,1),(4,2,1,0);
            INSERT INTO routing.edge_costs VALUES(1,20),(2,1),(3,1),(4,1);
        """)
        for objective in ("CC", "L1000"):
            self.assertEqual(atlas.route(db, 1, objective)["edge_ids"], [1])
        self.assertEqual(atlas.route(db, 1, "L10")["edge_ids"], [2, 3])
        self.assertEqual(atlas.route(db, 3, "L10")["moves"], 0)
        self.assertIsNone(atlas.route(db, 999, "CC"))
        db.close()

    def test_quarantine(self):
        with TemporaryDirectory() as root:
            path = Path(root) / "v6.sqlite"
            db = sqlite3.connect(path)
            db.executescript("""
            CREATE TABLE meta(key,value);
            INSERT INTO meta VALUES('schema','unknotdb-graph-identification-v6');
            CREATE TABLE graph_vertices(rep_key,cc0_component_key);
            INSERT INTO graph_vertices VALUES(1,1),(2,1),(3,3),(4,4),(5,5);
            CREATE TABLE snappy_prior_label_agreement(cc0_component_key,verdict);
            INSERT INTO snappy_prior_label_agreement VALUES(1,'disagree');
            CREATE TABLE snappy_quarantine(rep_key,reason);
            INSERT INTO snappy_quarantine VALUES(3,'computation-error'),(4,'invariant-disagreement'),
                (5,'ambiguous-census-match');
            CREATE TABLE graph_vertex_knot_map(rep_key,evidence_class,mapping_status);
            INSERT INTO graph_vertex_knot_map
            SELECT rep_key,'verified','verified-cc0-equivalent' FROM graph_vertices;
            UPDATE graph_vertex_knot_map SET evidence_class='attested' WHERE rep_key=5;
            CREATE TABLE representations(representation_id,stopping_key);
            INSERT INTO representations VALUES('source2',2);
            CREATE VIEW effective_representation_knot_map AS SELECT * FROM representations;
            CREATE VIEW representation_knot_candidates AS SELECT * FROM representations;
            CREATE VIEW knot_representation_postings AS
            SELECT 'graph' representation_namespace,rep_key,NULL representation_ref FROM graph_vertices
            UNION ALL SELECT 'source',NULL,representation_id FROM representations;
            """)
            db.close()
            with self.assertRaises(ValueError):
                unknotdb_cli.identification_connection(path)
            db = unknotdb_cli.identification_connection(path, standalone=True)
            for view in ("graph_vertex_knot_map", "knot_representation_postings"):
                self.assertEqual(
                    db.execute("SELECT rep_key FROM " + view).fetchall(), [(3,)]
                )
            for view in (
                "effective_representation_knot_map",
                "representation_knot_candidates",
            ):
                self.assertEqual(db.execute("SELECT * FROM " + view).fetchall(), [])
            self.assertEqual(
                db.execute(
                    "SELECT count(*) FROM main.graph_vertex_knot_map"
                ).fetchone(),
                (5,),
            )
            with self.assertRaises(sqlite3.OperationalError):
                db.execute("DELETE FROM main.graph_vertices")
            db.close()
