"""The OEM ontology and its SHACL shapes (Phi1, Phi3, Phi4 and the Phi2 baseline) on worked examples."""

import re
import unittest
from pathlib import Path

try:
    from pyshacl import validate
    from rdflib import Graph
except ImportError:  # pragma: no cover - optional dependency
    validate = None

ROOT = Path(__file__).resolve().parent.parent / "ontology"


def _check(example: str):
    data = Graph().parse(ROOT / "examples" / example)
    ok, _, text = validate(
        data,
        shacl_graph=Graph().parse(ROOT / "shapes.ttl"),
        ont_graph=Graph().parse(ROOT / "oem.ttl"),
        inference="rdfs",
        advanced=True,
    )
    return ok, set(re.findall(r"Message: (.*)", text))


@unittest.skipIf(validate is None, "pip install -e .[ontology] to run the ontology tests")
class OntologyTest(unittest.TestCase):
    def test_valid_example_conforms(self):
        ok, messages = _check("valid.ttl")
        self.assertTrue(ok, messages)

    def test_each_condition_fires_on_invalid_example(self):
        ok, messages = _check("invalid.ttl")
        self.assertFalse(ok)
        fired = {m.split(":")[0] for m in messages}
        self.assertEqual(fired, {"Phi1", "Phi2", "Phi3", "Phi4"})

    def test_ontology_parses_and_declares_four_trust_levels(self):
        g = Graph().parse(ROOT / "oem.ttl")
        q = """PREFIX oem: <https://github.com/ricdanyalgil/operational-evidence-model/ontology/oem#>
               SELECT ?l ?r WHERE { ?l a oem:TrustLevel ; oem:rank ?r } ORDER BY ?r"""
        ranks = [int(r) for _, r in g.query(q)]
        self.assertEqual(ranks, [0, 1, 2, 3])


if __name__ == "__main__":
    unittest.main()
