"""QoI/DoC annotations, Phi2 as monotonicity, and agreement with the SHACL baseline."""

import random
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from oem.evidence import Attestation, Record, Trust
from oem.qoi import amplification_violations, annotate, doc_from_qoi

T0 = datetime(2026, 12, 17, 10, 0, tzinfo=timezone.utc)
CAL = Attestation("cam01", True, T0 + timedelta(days=60))
DIG = "sha256:" + "ab" * 32


def captured(rid, source="cam01", signed=True, att=CAL, digest=DIG):
    return Record(rid, source, T0, digest, signature_valid=signed, attestation=att)


def derived(rid, inputs, transformation="ai:detector-v3"):
    return Record(rid, "gateway", T0 + timedelta(seconds=1), DIG, signature_valid=True,
                  derived_from=tuple(inputs), transformation=transformation)


class DocTest(unittest.TestCase):
    def test_doc_bounds_and_monotone(self):
        self.assertEqual(doc_from_qoi(1.0), 1.0)
        self.assertEqual(doc_from_qoi(0.0), 0.0)
        values = [doc_from_qoi(q / 10) for q in range(11)]
        self.assertEqual(values, sorted(values))


class AnnotateTest(unittest.TestCase):
    def test_complete_captured_record_has_full_confidence(self):
        r = captured("r1")
        a = annotate(r, {"r1": r})
        self.assertEqual(a.qoi, 1.0)
        self.assertEqual(a.doc, 1.0)
        self.assertEqual(a.tau, Trust.DEVICE_ATTESTED)

    def test_missing_attestation_lowers_qoi_and_doc(self):
        r = captured("r1", att=None)
        a = annotate(r, {"r1": r})
        self.assertLess(a.qoi, 1.0)
        self.assertLess(a.doc, 1.0)

    def test_phi2_ai_output_never_exceeds_weakest_input(self):
        strong, weak = captured("s"), captured("w", att=None)
        out = derived("alert", ["s", "w"])
        g = {"s": strong, "w": weak, "alert": out}
        a = annotate(out, g)
        self.assertLessEqual(a.doc, annotate(weak, g).doc)
        self.assertLessEqual(a.tau, annotate(weak, g).tau)
        self.assertTrue(any(t.startswith("phi2") for t in a.trace))

    def test_phi2_holds_along_a_chain(self):
        g = {"c0": captured("c0", att=None)}
        prev = "c0"
        for i in range(1, 6):
            g[f"d{i}"] = derived(f"d{i}", [prev])
            prev = f"d{i}"
        docs = [annotate(g[k], g).doc for k in ["c0", "d1", "d2", "d3", "d4", "d5"]]
        self.assertEqual(docs, sorted(docs, reverse=True))

    def test_missing_input_gives_zero_confidence(self):
        out = derived("alert", ["ghost"])
        a = annotate(out, {"alert": out})
        self.assertEqual(a.doc, 0.0)
        self.assertEqual(a.tau, Trust.UNVERIFIED)

    def test_contradiction_sets_digest_unknown(self):
        r = captured("r1")
        a = annotate(r, {"r1": r}, claims={"r1": ["sha256:" + "cd" * 32]})
        self.assertLess(a.qoi, 1.0)
        self.assertLessEqual(a.tau, Trust.SIGNED_AT_CAPTURE)
        self.assertIn("contradiction", " ".join(a.trace))

    def test_kappa_is_serialisable(self):
        r = captured("r1")
        k = annotate(r, {"r1": r}).as_kappa()
        self.assertEqual(set(k), {"record", "qoi", "doc", "tau", "trace"})


try:
    import pyshacl  # noqa: F401
    HAVE_SHACL = True
except ImportError:  # pragma: no cover
    HAVE_SHACL = False


@unittest.skipUnless(HAVE_SHACL, "pip install -e .[ontology] to compare with the SHACL baseline")
class BaselineAgreementTest(unittest.TestCase):
    def test_rule_engine_and_shacl_flag_the_same_records(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bench"))
        import phi2_bench as b

        rng = random.Random(7)
        shapes = b.phi2_shapes_only()
        from rdflib import Graph
        ont = Graph().parse(b.ROOT / "ontology" / "oem.ttl")
        for _ in range(10):
            claimed, inputs = b.random_dag(40, 0.3, rng)
            self.assertEqual(
                amplification_violations(claimed, inputs),
                b.shacl_phi2(b.to_rdf(claimed, inputs), shapes, ont),
            )


if __name__ == "__main__":
    unittest.main()
