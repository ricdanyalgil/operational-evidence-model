"""Quality-of-Information (QoI) and Degree-of-Confidence (DoC) for tau and Phi2.

The work plan (v5, sec. 5.2) writes tau and Phi2 as rules in extended logic
programming with QoI and DoC annotations, the formalism developed at the
University of Minho for reasoning with incomplete, unknown or contradictory
information (Lima et al., 2011; Neves et al., 2015; Machado, Sousa, et al., 2024).
In the plan's words, QoI says how complete the provenance supporting a record is,
and DoC how far the record can be relied upon.

This module is the executable sketch of those rules, used to test them before
they are written as a logic program. It is *provisional*:

* each provenance attribute is either known (one value), unknown (no value), or
  one of n admissible values (a disjunction). Its QoI is 1, 0 or 1/n;
* the QoI of a record is the mean QoI of the attributes the record needs;
* DoC follows the form DoC = sqrt(1 - dl**2), where dl is the length of the
  interval left open by missing information, here dl = 1 - QoI;
* Phi2 (no trust amplification) is a monotonicity rule: a derived record's DoC
  and tau never exceed the lowest of its inputs. The transformation (an AI model
  included) can only keep or lower them;
* contradictory information (two independent sources asserting different payload
  digests for the same observation) sets the contested attribute to unknown.

The exact normalisation is to be checked against Neves et al. (2015) and agreed
with the supervisors before J2 is written. Where this file and the work plan
disagree, the work plan wins.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Mapping, Sequence

from .evidence import Record, Trust, gateway_verdict, Status

KNOWN = "known"
UNKNOWN = "unknown"


@dataclass(frozen=True)
class Attribute:
    """One provenance attribute: known, unknown, or one of n admissible values."""

    name: str
    state: str = KNOWN          # "known", "unknown" or "disjunctive"
    options: int = 1            # number of admissible values when disjunctive

    @property
    def qoi(self) -> float:
        if self.state == KNOWN:
            return 1.0
        if self.state == UNKNOWN:
            return 0.0
        return 1.0 / max(self.options, 1)


@dataclass
class Annotation:
    """QoI, DoC and the rule trace for one record."""

    record_id: str
    qoi: float
    doc: float
    tau: Trust
    trace: list[str] = field(default_factory=list)

    def as_kappa(self) -> dict:
        return {
            "record": self.record_id,
            "qoi": round(self.qoi, 4),
            "doc": round(self.doc, 4),
            "tau": self.tau.name.lower(),
            "trace": list(self.trace),
        }


def doc_from_qoi(qoi: float) -> float:
    """DoC = sqrt(1 - dl^2), with dl = 1 - QoI the interval left open."""
    qoi = min(max(qoi, 0.0), 1.0)
    dl = 1.0 - qoi
    return math.sqrt(1.0 - dl * dl)


def record_attributes(r: Record) -> list[Attribute]:
    """The provenance attributes a record needs, with their state."""
    attrs = [
        Attribute("source", KNOWN if r.source_id else UNKNOWN),
        Attribute("captured_at", KNOWN if r.captured_at else UNKNOWN),
        Attribute("payload_digest", KNOWN if r.payload_digest else UNKNOWN),
        Attribute("capture_signature", KNOWN if r.signature_valid else UNKNOWN),
    ]
    if r.derived_from:
        attrs.append(Attribute("transformation", KNOWN if r.transformation else UNKNOWN))
    else:
        a = r.attestation
        attrs.append(Attribute("attestation", KNOWN if a is not None and a.attested else UNKNOWN))
        attrs.append(Attribute("calibration", KNOWN if a is not None and a.calibrated_until else UNKNOWN))
    return attrs


def contradictions(r: Record, graph: Mapping[str, Record], claims: Mapping[str, Sequence[str]]) -> list[str]:
    """Attributes contested by independent sources.

    ``claims`` maps a record id to the payload digests other sources assert for the
    same observation. Any digest that differs from the record's makes the digest
    contested, so it counts as unknown.
    """
    other = {d for d in claims.get(r.record_id, ()) if d}
    return ["payload_digest"] if other and other != {r.payload_digest} else []


def annotate(
    r: Record,
    graph: Mapping[str, Record],
    claims: Mapping[str, Sequence[str]] | None = None,
    _cache: dict[str, Annotation] | None = None,
) -> Annotation:
    """Derive QoI, DoC and tau for a record, applying Phi2 as a monotonicity rule."""
    cache = {} if _cache is None else _cache
    if r.record_id in cache:
        return cache[r.record_id]
    claims = claims or {}

    attrs = record_attributes(r)
    contested = set(contradictions(r, graph, claims))
    attrs = [Attribute(a.name, UNKNOWN) if a.name in contested else a for a in attrs]
    qoi = sum(a.qoi for a in attrs) / len(attrs)
    doc = doc_from_qoi(qoi)
    trace = [f"qoi({a.name})={a.qoi:.2f}" for a in attrs]
    if contested:
        trace.append(f"contradiction: {', '.join(sorted(contested))} set to unknown")

    tau = gateway_verdict(r, graph).tau
    if contested and tau > Trust.SIGNED_AT_CAPTURE:
        tau = Trust.SIGNED_AT_CAPTURE
        trace.append("tau lowered to signed_at_capture by contradiction")

    if r.derived_from:
        known = [i for i in r.derived_from if i in graph]
        if len(known) < len(r.derived_from):
            doc, tau = 0.0, Trust.UNVERIFIED
            trace.append("phi2: input missing from provenance graph, doc=0")
        else:
            inputs = [annotate(graph[i], graph, claims, cache) for i in known]
            doc_cap = min(a.doc for a in inputs)
            tau_cap = min(a.tau for a in inputs)
            if doc > doc_cap:
                trace.append(f"phi2: doc {doc:.3f} capped at {doc_cap:.3f} by inputs")
                doc = doc_cap
            if tau > tau_cap:
                trace.append(f"phi2: tau capped at {tau_cap.name.lower()} by inputs")
                tau = tau_cap
            trace.append(f"phi2: through {r.transformation}, no amplification")

    ann = Annotation(r.record_id, qoi, doc, tau, trace)
    cache[r.record_id] = ann
    return ann


def amplification_violations(
    claimed: Mapping[str, int], inputs: Mapping[str, Sequence[str]]
) -> set[str]:
    """Records whose *claimed* trust rank exceeds that of one of their inputs.

    This is the plain Phi2 check used to compare the logic-rule engine with the
    SHACL-SPARQL baseline (ontology/shapes.ttl, oem:Phi2BaselineShape): both must
    flag exactly the same records.
    """
    flagged = set()
    for rid, ins in inputs.items():
        for i in ins:
            if i in claimed and rid in claimed and claimed[rid] > claimed[i]:
                flagged.add(rid)
    return flagged


def is_evidence(r: Record, graph: Mapping[str, Record]) -> bool:
    return gateway_verdict(r, graph).status == Status.EVIDENCE
