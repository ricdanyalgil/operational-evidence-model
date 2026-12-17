# Publication plan

One publication per phase at least, so that every DSR cycle ends with a peer-reviewed result. The approved work plan (v5, December 2026, Table 2) fixes four journal articles (J1–J4) and two conference papers (C1–C2), with at least two in Q1/Q2 journals (SO7). This page adds an early doctoral-symposium paper (P0) that can be written with what already exists, and the joint paper agreed with the SPRITZ group in Padova (X1). Venues are proposals to agree with the supervisors. **Quality bar (Dec 2026):** only ICORE A*/A conferences and Q1 journals (JCR or SJR) count as targets; ARES (B), DCAI (national), CISTI (unranked), WorldCIST (C), IEEE ICBC (C) and *Logic J. IGPL* (Q2–Q3) were dropped after checking ICORE2026 and JCR. An extra resource paper (R1: the OEM ontology and SHACL shapes) targets the ISWC 2027 Resource Track (ICORE A). Deadlines marked *est.* are estimated from the previous edition and must be confirmed when the call opens.

Every submission, acceptance and DOI is also appended to the signed research ledger.

## Overview

| ID | Phase | Paper | Main content | Target venue (proposal) | Submit by | Status |
|---|---|---|---|---|---|---|
| **P0** | T1→T2 | *Evidential status before anchoring: the Operational Evidence Model* | Problem, OEM = ⟨S,P,R,τ,Φ,κ⟩, Φ2, three-layer architecture, v0.2 ontology and SHACL shapes, evaluation design | CAiSE 2027 Doctoral Consortium (ICORE A host, Seville, 7–11 Jun 2027, Springer LNBIP) | ~Mar 2027 *est.* | ✍️ drafting |
| **J1** | T1 (M1) | Systematic review (PRISMA 2020): digital evidence architectures, provenance, algorithmic auditability, distributed traceability | Research gap; precedents for Φ2 | *ACM Computing Surveys* (Q1); alternative *Blockchain: Research and Applications* (JCR Q1) | Feb 2027 (plan: Y2 S1) | ⏳ protocol now |
| **C1** | T2 | Reference architecture and engineering patterns | Three layers; Verifiable Credentials, hash chaining, Merkle batching, off-chain/on-chain | ACSAC 2027 (ICORE A, ~26 May 2027 *est.*); extended version to *FGCS* (Q1) | Mar–Sep 2027 (plan: Y2 S2) | ⏳ |
| **J2** | T2 (M2) | The formal model | OWL 2 RL + PROV-O ontology, SHACL Φ1/Φ3/Φ4, τ and Φ2 in QoI/DoC; benchmark vs SHACL-SPARQL; in silico results vs B1–B4 | *Knowledge-Based Systems* (Q1) or *Expert Systems with Applications* (Q1) | Mar–Sep 2027 (plan: Y2 S2) | ⏳ |
| **X1** | T2 | Joint paper with the SPRITZ group, University of Padova (Erasmus+ MIND PhD25, 1 Feb–30 Jul 2027, carried out remotely) | Threat model of the evidence pipeline; remote attestation of the edge node; pre-anchoring validation vs oracle consensus | ESORICS 2027 (ICORE A, spring cycle ~Apr 2027 *est.*), to agree with Prof. Mauro Conti; journal version *Computers & Security* (Q1) | During or right after the stay (2027) | ⏳ work plan agreed in the letter of acceptance |
| **J3** | T3 (M3) | In vivo validation, ≥ 12 months | H1–H4 on live tower data, expert panel | *IEEE Internet of Things Journal* (Q1) or *IEEE TDSC* (Q1) | Mar–Sep 2028 (plan: Y3 S2) | ⚪ |
| **C2** | T3→T4 | Lessons from the living lab / design principles | Refinement v3, sensitivity analyses | DSN 2029 (ICORE A, ~Dec 2028 *est.*) or ACSAC 2029 | Oct 2028–Feb 2029 (plan: Y4 S1) | ⚪ |
| **J4** | T4 (M4) | Generalisation (H5): health data provenance and smart-city governance | Transfer effort; AI Act Arts. 12, 17, 26 | *Computer Law & Security Review* or *Information Fusion* | Mar–Sep 2029 (plan: Y4 S2) | ⚪ |

## P0: why it can be written now

Enough exists for a doctoral-symposium or short paper, which judges a research problem, method and early artefacts, not finished results:

- an approved work plan (v5, defended 11 Dec 2026, highest grade), with RQ1–RQ5, H1–H5, baselines B1–B4 and the DSR method (Peffers, FEDS, MEDS);
- the model and the Φ2 rule, verified against the 2026 literature (closest work: pre-chain admission with learned scores, Zhang, Li et al., 2026), so the novelty claim is defensible;
- a working artefact: signed ledger, executable τ/Φ/κ sketch, the OEM ontology v0.1 and SHACL shapes with tests (this repository, v0.2.0);
- the security tower as the in-vivo setting (patent PT 119572 A), presented at Prototypes for Humanity 2026.

What P0 cannot claim yet: empirical results. It presents the problem, the model, the artefact and the evaluation design.

## Cadence

- **Every 15 days** (1st and 16th of each month): research session. Literature update for the systematic review, one concrete advance in the repository, progress on the paper in writing, and a signed ledger entry for anything that changed.
- **Before each "submit by" date**: a main checkpoint four to six weeks ahead — venue confirmed, draft complete, supervisors' review requested.
- **After each decision**: acceptance, rejection or revision is logged in the ledger, and a rejected paper gets its next venue within two weeks.

## Extended portfolio (decided 17 Dec 2026): the whole thesis published

Nineteen top-tier submissions in total (9 in 2027, 7 in 2028, 3 in 2029), so that every part of the thesis appears in a peer-reviewed venue. The UMinho academic regulation (RAUM, art. 178) allows a thesis by compilation of articles; the EEUM/PDInf rules must be confirmed with the supervisors.

| Id | Paper | Venue | Submission | Unique contribution |
|----|-------|-------|------------|---------------------|
| **S1** | SoK: trust before anchoring (oracles, attestation, evidential status) | IEEE EuroS&P 2028 (ICORE A) | ~Nov 2027 *est.* | Attack taxonomy and comparison of security guarantees, with SPRITZ (J1 maps the literature; S1 compares guarantees) |
| **C3** | Dependability of the evidence pipeline under faults | DSN 2028 (ICORE A) | ~Dec 2027 *est.* | Fault injection in sensors, gateway and ledger vs B1–B4 |
| **C4** | Design principles for evidence-aware information systems | CAiSE 2028 (ICORE A) | ~Nov 2027 *est.* | DSR artefact evaluated with an expert panel |
| **J5** | AI Act art. 12 record-keeping with evidential status | *Computers & Security* (Q1) | Mar 2028 | Bridge between the legal duty and technical verification |
| **C5** | κ justifications for AI inferences on surveillance video | ECAI 2028 (ICORE A) | ~Apr 2028 *est.* | Explainable AI and propagated trust on UCF-Crime / XD-Violence |
| **C7** | Mechanised proof of Φ2 non-amplification | IEEE CSF 2028 (ICORE A) | 2028, rolling deadlines | Machine-checked proof, distinct from J2's logic programming |
| **C6** | The evidence gateway as a service, at scale | ICSOC 2028 (ICORE A) | ~Jul 2028 *est.* | Multi-tenant throughput and cost under real load |
| **D1** | Living-lab dataset of anonymised evidential records | *Scientific Data* (Q1) | Nov 2028 | First open dataset of cyber-physical evidential status |
| **J6** | Multi-sensor fusion with trust propagation | *Information Fusion* (Q1) | Mar 2029 | Φ2 applied to camera, LiDAR and radio fusion |
| **J7** | Security and dependability of the OEM (journal version) | *IEEE TDSC* (Q1) | May 2029 | Consolidates X1 and C3 with substantial new material |

An early peer-reviewed entry point: **DF1**, a 2-page Doctoral Forum paper at DSN 2027 (ICORE A, Berlin, IEEE Xplore supplemental volume), drafted 17 Dec 2026; the 2026 deadline was 23 March, so the 2027 one is expected around March.

Thesis awards to aim for: CAiSE PhD Award and SWSA Distinguished Dissertation Award.
