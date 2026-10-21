# WM-DAT-014 source review

Research date: 2026-10-21. Codex reviewed selected primary-source content through
the web research service. This records content access, not direct HTTP status,
complete document review, current-version certification or independent review.
All eight admitted URLs supplied readable selected content. No direct HTTP
requests were attempted under the owner-reported sandbox restriction. Zero
HTTP 200 responses were measured; the success rate is unknown, not zero percent.
Run check_sources.py outside the sandbox to obtain status, redirect and body
hash evidence. Its implementation matches WM-POL-017 with only the model ID
changed. HTTP success alone does not close a claim or version gate.

| ID | Primary source and selected support | Limits and disposition |
| --- | --- | --- |
| SRC-001 | [RDF Data Cube](https://www.w3.org/TR/vocab-data-cube/), sections 5-8 and 11. Dimensions distinguish observations; component values can be typed or coded. Hierarchy structures support grouped data. Section 8.4 leaves aggregation operations outside the vocabulary. | Admitted for concept, grain and domain boundaries. Eligibility, overlap and duplicate-path questions are local design requirements, not claims that the vocabulary specifies an aggregation engine. |
| SRC-002 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), sections 3-10, especially 8.6.8 and 10.6.8. Concepts, labels, schemes and mapping relations have distinct roles. Hierarchical cycles can be consistent with SKOS. | Admitted. The proposed analytical profile can prohibit cycles; this is an extra application rule. Mapping strength does not prove member identity or preservation of totals. |
| SRC-003 | [SDMX 3.0 Information Model](https://sdmx.org/wp-content/uploads/SDMX_3-0-0_SECTION_2_FINAL-1_0.pdf), October 2021 public release 1.0, sections 3-5 and 8, printed pages 106-110 for hierarchy. Maintained metadata has identity and versioning. A hierarchy references externally maintained codes and can have multiple parents, roots and optional levels. | Selected PDF text was readable. Diagram geometry was not used as evidence. Pin conceptual alignment to 3.0; do not claim exhaustive schema or 3.1 support. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/), starting and expanded terms, including revision, attribution and invalidation. | Admitted for provenance bindings. These terms do not establish truth, retention periods, access rights or an executable audit system. Governance rules are explicitly proposed local requirements. |
| SRC-005 | [SHACL](https://www.w3.org/TR/shacl/), shapes/data graph distinction and validation-report framework. | Admitted for profile and report design. No instance shapes, evaluator implementation or exchange conformance fixtures were run in this research. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6. Seconds and timezone offsets describe instant syntax. The page notes update RFC 9557. | Admitted for base instant serialization only. Business dates, fiscal periods, interval closure and as-of rules remain explicit adoption choices. Update/errata review remains held. |
| SRC-007 | [RFC 6902](https://www.rfc-editor.org/rfc/rfc6902), operations, test and error handling. | Admitted as an optional projection for guarded metadata changes. Authorization, domain validation and atomic storage require separate local policies and implementation. |
| SRC-008 | [SDMX Technical Specifications](https://sdmx.org/standards-2/), release index. It lists a 3.1 release in May 2025. | Admitted only as version-discovery evidence. Opening the linked 3.1 Information Model returned a web-service error. The readable 3.0 document is the substantive version pin. |

Supplemental exploration reached older non-normative SDMX documentation; it
was not admitted as a separate source or used to silently replace the pinned
3.0 model. An unrelated aggregation-vocabulary candidate was inaccessible and
was excluded. No secondary search snippet is the sole support for a node.

The model-specific hierarchy, question wording, governance rules and proposed
operations are design inferences from the admitted evidence, not copied clauses.
References to neighboring model IDs come from the local registry and are
candidate bindings, not evidence that a runtime or compatible version exists.
There are no WM-DAT-014 rows in the relationship ledger. The registry parent
WM-DAT-001 is reconciled as a consumer/reference boundary, not mandatory
containment. The registry's historical provider provenance is not carried
forward as an external review of this run.

Before operational promotion: check direct URLs and hashes, complete relevant
errata/version review, review source licensing and domain applicability, pin
neighbor versions, test concrete schemas and mappings, and obtain independent
external review. These remain visible holds.
