# Related work

A working list for the systematic review of Task 1. It records where OEM borrows and where it differs; it is not the review.

## Tamper-evident logs

- Haber & Stornetta (1991), time-stamping; Schneier & Kelsey (1999), secure audit logs; Crosby & Wallach (2009), history trees.
- Certificate Transparency, RFC 6962 and RFC 9162: Merkle-tree logs with external auditors. OEM uses the RFC 6962 tree hash for its checkpoints.

## Agent flight recorders

- **Tracekit** (Ghosh, 2026; github.com/Cygnux-Labs/Tracekit, MIT): signs every tool call and policy decision of an AI agent into a hash chain, with witnesses and an offline verifier. Ideas adopted in OEM: self-report as testimony and checks as evidence; no silent repair of a log; published limits. Difference: Tracekit governs what an agent does; OEM decides what operational data is worth before it is recorded.
- Similar tools found in October 2026: TraceVault, Retrace, Mnestiq, BLACKBOX, Agentmetry. None assigns an evidential status to sensor data.

## Pre-anchoring validation (nearest competitors)

- Zhang, Li, Qin, Wang & Chen (2026), *Applied Sciences* 16(18), 9011: continuous trust scoring for three-level pre-chain admission of IoT streams. Closest to OEM. Differences: a learned score instead of rules, no per-record justification, provenance and single-source settings out of scope.
- Bigiotti, Mostarda & Navarra (2026), IoTrust, AINA 2026.
- Yuan (2026), preprint: blockchain anchoring proves post-capture continuity only.

## Provenance and validation

- W3C PROV-O; SHACL; Oudshoorn et al. (2026) on SHACL validation with ontologies (Horn DLs); Sharma & Kunkel (2026), OWL–SHACL–PROV-O compliance stack (preprint).
- University of Minho line on reasoning under incomplete information: Lima et al. (2011), Neves et al. (2015), Machado, Sousa et al. (2024).

## Precedents for Φ2 (found 17 Dec 2026)

Φ2 is not new as an *idea*: several recent works cap downstream trust by upstream trust. OEM's claim must therefore rest on what they lack: cyber-physical evidence (sensors, devices, calibration), an ordinal scale tied to attestation, a per-record justification κ, and the check placed *before* anchoring.

- *Causality Laundering: Denial-Feedback Leakage in Tool-Calling LLM Agents*, arXiv 2604.04035 (2026): effective trust of a tool call is the minimum trust of any data ancestor in a provenance graph ("Minimum Reachable Trust"). Same monotone rule as Φ2, applied to LLM agent taint, not to sensor evidence.
- Maheshwari et al., *Dependency-Aware Confidence Propagation in Sequential Multi-Agent LLM Pipelines* (2026, preprint): "upstream dependency caps" stop downstream confidence inflation over a DAG. Numeric confidence, no evidential status, no device attestation.
- *Confidence Reasoning Graphs*, arXiv 2610.07948 (Oct 2026): confidence aggregated over a claim–evidence graph for LLM agents.
- PaTAS (arXiv 2511.20586): trust propagation in neural networks with subjective logic. Candidate for comparison with QoI/DoC.
- Older line: provenance-based propagation of confidence with PROV-O and truth maintenance (arXiv 2011.04016).

## Pre-chain validation, new in 2026

- *PoA-TG Chain*: behaviour-based trust-gating that pre-filters transactions from untrusted nodes before Proof-of-Authority consensus (Springer, 20 Aug 2026, vol. 6, art. 129). Gates *nodes*, not records; no provenance of derived data.
- *ChainGuards* (arXiv 2603.20769, Mar 2026): rule-driven chaincode that verifies sensor-derived supply-chain data on a permissioned ledger. Rules run on-chain; OEM decides status before anchoring and keeps flagged records.
- Tsai, Hsieh & Chang (2026), *Sensors* 26(19), 6262, doi 10.3390/s26196262: tamper-evident provenance for IoT edge actuation with on-chain commitments; the authors note that stronger physical assurance would need remote attestation and calibrated sensor chains, which is exactly Φ4.
- Heiss, Busse & Tai (ICSOC 2021): trustworthy pre-processing of sensor data with ZKPs and TEEs. Earlier precedent for the gateway layer.

## AI Act record-keeping (Article 12)

- Bisht (SSRN, Sep 2026): an event architecture for Article 12, compared with a plain log, a PROV-DM graph and an anchored Merkle tree.
- Brömme, *A Black Box for Agentic Processes* (arXiv 2609.04017, 2026): blockchain-anchored evidence for agent communication and GRC audits.
- *NovaFabric* (arXiv 2609.12582, 2026): tamper-evident, replayable evidence for AI agent runs.
- Dates: a vendor white paper (AgentOracle, Jul 2026) states that the Digital Omnibus (Regulation (EU) 2026/1744) moved Article 12 for Annex III systems to 2 Dec 2027. To confirm in the Official Journal before citing in J5.

## Remote attestation (link to SPRITZ)

- Collective and swarm attestation for pub-sub IoT (SCRAPS, USENIX Security 2022; ESAU, arXiv 2610.20047, 2026) and SARA (IEEE TIFS). Starting point for the X1 threat model with the Padua group.

## To search

Fuzzy and Bayesian trust propagation through provenance from the 2010s; QoI/DoC normalisation in Neves et al. (2015).
