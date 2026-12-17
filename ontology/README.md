# Ontology

Draft v0.1 of the OEM ontology (Task 2), started after the work-plan defence of December 2026.

| File | What it is |
|---|---|
| `oem.ttl` | Classes and properties of OEM, aligned with PROV-O and kept inside OWL 2 RL: sources (S), records (R), capture and transformation activities (P), and the vocabularies for τ, Φ and κ |
| `shapes.ttl` | SHACL shapes for the conditions checked at the edge: Φ1 provenance completeness, Φ3 temporal consistency, Φ4 device attestation. Every message names its condition, so a report maps straight onto the rule applications of κ |
| `examples/valid.ttl` | A camera and a lidar on the tower, and an AI fusion alert derived from both: conforms |
| `examples/invalid.ttl` | One violation of each condition: Φ1, Φ3 and Φ4 all fire |

Φ2 (no trust amplification) and the trust function τ are not SHACL: they need the whole provenance graph and are written as extended logic programming rules with QoI/DoC annotations (Task 2.2). SHACL-SPARQL stays as the baseline they are benchmarked against.

```sh
pip install -e .[ontology]
python -m unittest tests.test_ontology -v
```

Next: τ and Φ2 rules in QoI/DoC (Q2 2027), alignment review with the supervisors, ontology v1 (Q1 2027).
