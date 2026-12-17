# Benchmarks

## Φ2: QoI/DoC rule engine vs SHACL-SPARQL baseline

`phi2_bench.py` generates random provenance DAGs in which some derived records claim more trust than their inputs, and runs two Φ2 checks on the same graphs: the rule engine (`oem.qoi.amplification_violations`) and the SHACL-SPARQL shape `oem:Phi2BaselineShape` (pySHACL). It records whether both flag the same records and how long each takes.

```bash
pip install -e .[ontology]
python bench/phi2_bench.py --sizes 50 200 800 --reps 5 --out bench/results/phi2-YYYY-MM-DD.csv
```

### Run of 17 Dec 2026 (`results/phi2-2026-12-17.csv`)

| Records | Agreement | Rule engine, median | SHACL-SPARQL, median |
|---|---|---|---|
| 50 | 5/5 | 0.009 ms | 716 ms |
| 200 | 5/5 | 0.030 ms | 2 991 ms |
| 800 | 5/5 | 0.106 ms | 11 254 ms |

Limits: one 2-core cloud machine, Python 3, an interpreted SHACL engine, synthetic graphs, seed 2026. This is a first sanity check of the design choice in the work plan (rules at the gateway, SHACL-SPARQL as baseline), not the H3 latency result, which is measured on the edge node with real traces.
