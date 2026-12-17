"""Phi2 benchmark: QoI/DoC rule engine vs the SHACL-SPARQL baseline.

Generates random provenance DAGs in which some derived records claim more trust
than their inputs, then runs both Phi2 checks on the same graphs and records:

* agreement: both engines must flag exactly the same records;
* latency: wall-clock time of each engine per graph.

This is a first, synthetic measurement for H3 (latency budget at the gateway).
It is not the H3 result: H3 is measured on the edge node with real traces.

    pip install -e .[ontology]
    python bench/phi2_bench.py --sizes 50 200 800 --reps 5 --out bench/results/phi2.csv
"""

from __future__ import annotations

import argparse
import csv
import random
import statistics
import time
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, URIRef
from rdflib.namespace import XSD
from pyshacl import validate

from oem.qoi import amplification_violations

ROOT = Path(__file__).resolve().parent.parent
OEM = Namespace("https://github.com/ricdanyalgil/operational-evidence-model/ontology/oem#")
EX = Namespace("https://example.org/bench/")
LEVELS = [OEM.Unverified, OEM.SignedAtCapture, OEM.DeviceAttested, OEM.Corroborated]


def random_dag(n: int, p_amplify: float, rng: random.Random):
    """Return (claimed ranks, inputs) for n records; ~30% captured, the rest derived."""
    claimed: dict[str, int] = {}
    inputs: dict[str, list[str]] = {}
    ids = [f"r{i}" for i in range(n)]
    for i, rid in enumerate(ids):
        if i < max(2, n * 3 // 10):
            claimed[rid] = rng.randint(0, 3)
            continue
        k = rng.randint(1, min(3, i))
        ins = rng.sample(ids[:i], k)
        inputs[rid] = ins
        ceiling = min(claimed[x] for x in ins)
        if rng.random() < p_amplify and ceiling < 3:
            claimed[rid] = rng.randint(ceiling + 1, 3)
        else:
            claimed[rid] = rng.randint(0, ceiling)
    return claimed, inputs


def to_rdf(claimed, inputs) -> Graph:
    g = Graph()
    for rid, rank in claimed.items():
        node = EX[rid]
        g.add((node, RDF.type, OEM.DerivedRecord if rid in inputs else OEM.CapturedRecord))
        g.add((node, OEM.assertedTrust, LEVELS[rank]))
    for rid, ins in inputs.items():
        for i in ins:
            g.add((EX[rid], OEM.derivedFrom, EX[i]))
    return g


def shacl_phi2(data: Graph, shapes: Graph, ont: Graph) -> set[str]:
    _, report, _ = validate(data, shacl_graph=shapes, ont_graph=ont,
                            inference="none", advanced=True)
    SH = Namespace("http://www.w3.org/ns/shacl#")
    flagged = set()
    for res in report.subjects(RDF.type, SH.ValidationResult):
        msg = str(report.value(res, SH.resultMessage))
        if msg.startswith("Phi2"):
            flagged.add(str(report.value(res, SH.focusNode)).rsplit("/", 1)[-1])
    return flagged


def phi2_shapes_only() -> Graph:
    """Only the Phi2 baseline shape, so the timing measures Phi2 alone."""
    full = Graph().parse(ROOT / "ontology" / "shapes.ttl")
    g = Graph()
    for t in full:
        g.add(t)
    for shape in (OEM.Phi1RecordShape, OEM.Phi1DerivedShape, OEM.Phi3TemporalShape, OEM.Phi4AttestationShape):
        g.remove((shape, RDF.type, None))
    return g


def run(sizes, reps, p_amplify, seed, out: Path | None):
    rng = random.Random(seed)
    shapes = phi2_shapes_only()
    ont = Graph().parse(ROOT / "ontology" / "oem.ttl")
    rows = []
    for n in sizes:
        t_rules, t_shacl, agree = [], [], 0
        for _ in range(reps):
            claimed, inputs = random_dag(n, p_amplify, rng)
            t0 = time.perf_counter()
            a = amplification_violations(claimed, inputs)
            t_rules.append(time.perf_counter() - t0)
            data = to_rdf(claimed, inputs)
            t0 = time.perf_counter()
            b = shacl_phi2(data, shapes, ont)
            t_shacl.append(time.perf_counter() - t0)
            agree += a == b
        row = {
            "records": n,
            "reps": reps,
            "agreement": f"{agree}/{reps}",
            "rules_ms_median": round(statistics.median(t_rules) * 1000, 3),
            "shacl_ms_median": round(statistics.median(t_shacl) * 1000, 3),
        }
        rows.append(row)
        print(row)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sizes", type=int, nargs="+", default=[50, 200, 800])
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--p-amplify", type=float, default=0.2)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args()
    run(a.sizes, a.reps, a.p_amplify, a.seed, a.out)
