# WM-AI-014 source review

Reviewed 2026-10-21 by Codex using the web research service. Access timestamps
in the result record this research session, not successful direct HTTP checks.
The eight admitted URLs supplied readable selected content. Reading scope is
limited to the sections below; no complete-document, current-version, license
or independent verification claim is made. Direct HTTP requests were not
attempted because the owner states they are blocked. No response status was
measured. `check_sources.py` reproduces the completed example's checker with
only the model identifier changed, for coordinator execution outside sandbox.

| ID | Primary source and reviewed locator | Admitted support and limitation |
| --- | --- | --- |
| SRC-001 | [W3C Web Annotation Data Model](https://www.w3.org/TR/annotation-model/), principles and sections 3-5, especially SpecificResource, selectors, State and collections | Separates annotation, body and target identities; supports fragment and representation binding. Does not define benchmark truth or release policy. |
| SRC-002 | [W3C PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and revision/invalidation terms | Supports links among entities, activities, agents and revisions. Traceability is not correctness. Generic provenance terms motivate local record design; they do not supply operational audit infrastructure. |
| SRC-003 | [W3C SKOS Reference](https://www.w3.org/TR/skos-reference/), sections 3-6 and 10, particularly 4.6.1 | Concept identity, labels, scheme membership and mappings. SKOS cannot close a scheme's membership; a permitted-value constraint profile is a local addition. |
| SRC-004 | [W3C Data Quality Vocabulary](https://www.w3.org/TR/vocab-dqv/), introduction, status, sections 4.1-4.3 and examples | Distinguishes a quality observation, metric and resource measured. Working Group Note, not a normative Recommendation or universal quality definition. |
| SRC-005 | [NIST AI RMF Playbook - Measure](https://airc.nist.gov/airmf-resources/playbook/measure/), MEASURE 2.1 | Supports documenting test sets and measurement materials. Local answer-key governance is a design specialization, not a NIST schema. The Playbook landing page states that guidance is voluntary and is being updated after the framework revision. Pinning and current-version review remain open. |
| SRC-006 | [IETF RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), sections 4 and 5.6 | Supports timestamp syntax with seconds and offsets. The web service redirected to the RFC information page with readable RFC text. Event/recording-time separation is a local provenance choice. |
| SRC-007 | [Data Statements for Natural Language Processing](https://aclanthology.org/Q18-1041/), author abstract and metadata | Supports population-context documentation and caution about generalization. Full paper and detailed form were not reviewed; no quantitative claim or universal population schema is imported. |
| SRC-008 | [Sources of Disagreement in Data for LLM Instruction Tuning](https://aclanthology.org/2025.comedi-1.3/), author abstract and metadata | Reports disagreement depending on task formulation and annotators. Motivates preserving alternatives and context; supplies no universal acceptance rule. Full paper and replication evidence were not reviewed. |

The hierarchy, field cardinalities, states, roles, release rules and operations
are an original local design synthesis. Citations identify conceptual support,
not standard-mandated implementation. No company is a model owner. Owners are
accountable roles in an adopting Dimension. External specification names are
alignments; formal conformance and executable mappings remain untested.

Unadmitted discovery: a NISO page could not be retrieved; a NIST AI RMF PDF
timed out; an initially guessed ACL identifier resolved to an unrelated paper
and was rejected. None contributes claims or source count. Selected NIST
landing-page evidence was used only to qualify the admitted living guidance.

The registry supplies no legacy alias or existing specification path. No
matching card supplement or relation-ledger row was found. The WM-AI-009
parent field is reconciled as a proposed benchmark reference; neither the
absence of ledger rows nor registry provenance proves external review.
