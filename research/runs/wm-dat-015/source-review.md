# Source review for WM-DAT-015

Review date: 2026-10-21. Codex reviewed selected primary-source text through the
web research service. All nine admitted URLs returned readable document text.
This is selected-section evidence, not a full-text audit, a direct HTTP status
measurement, an errata search, or certification that a cited revision is latest.
No secondary source was admitted. Source organization labels represent W3C,
IETF and the SDMX initiative; multiple W3C specifications are not independent
organizations. No independent provider checked these interpretations.

The structure, questions, access rules and proposed local operations are design
inferences from these foundations and the repository contract. They are not
quoted normative requirements of the referenced standards. In particular,
double-counting safeguards, semantic readiness, component pinning and review
decisions are proposed adoption requirements. No executable implementation or
standard conformance is claimed.

| Source | Selected evidence and locator | Admission and limitation |
| --- | --- | --- |
| SRC-001 | [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/), Sections 1 and 3, especially 3.1-3.2 | Resource references, literals and graph representation support distinct identity fields. Storage-neutral design is local. No formal inference profile is selected. |
| SRC-002 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), concept, label and scheme sections; Section 10.6.8 | Concept mappings have different consequences from unrestricted resource identity. The draft retains contextual terms and mapping strength; no hierarchy proves analytical additivity. |
| SRC-003 | [RDF Data Cube](https://www.w3.org/TR/vocab-data-cube/), Sections 5.2 and 6.1 | Structure definitions distinguish component roles and support reuse. Local analytical admission questions are extensions; no formula language or universal metric execution model is supplied by this source. |
| SRC-004 | [SHACL](https://www.w3.org/TR/shacl/), Sections 3.4-3.6 | Validation uses selected inputs and produces scoped reports. The draft asks about target coverage, revisions and inactive constraints; business truth and universal coverage are not inferred from conformance. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Sections 3-4, revision and qualified derivation terms | Attribution and revision links support definition provenance. A linked report is evidence with scope, not a truth certificate; runtime lineage remains external. |
| SRC-006 | [R2RML](https://www.w3.org/TR/r2rml/), mapping overview and Section 8 | Logical-table and join-condition mappings ground source binding. A mapping declaration supplies neither cardinality evidence nor permission to execute an analytical query. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), Sections 4-5, especially 5.6 | Timestamp grammar supports seconds and explicit offsets. The web service redirected to an RFC information page containing the text. Calendar and period semantics remain separately specified; update applicability remains open. |
| SRC-008 | [SDMX Information Model 3.1](https://sdmx.org/wp-content/uploads/SDMX_3-1-0_SECTION_2_FINAL.pdf), Sections 3.2 and 5.2-5.3, selected prose at printed pages 32 and 74-75 | Maintained versions and component semantics support versioned analytical bindings. The cover states May 2025 but the revision table includes a December 2025 draft entry before that release; no chronology correction is invented. Diagrams and full normative coverage were not evaluated. |
| SRC-009 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), Sections 1-3 | Policies can express usage terms and profile constraints. Policy expression and actual evaluation/enforcement remain distinct. No implementation of policy enforcement is included. |

The SDMX standards index was inspected as a discovery and version lead. Its
Information Model link initially failed through the web service. A direct open
of the official PDF succeeded; only the PDF is counted as an admitted source.
No claim relies on a third-party copy. Older W3C Recommendation baselines are
deliberately identified as selected versions, without claiming latest status.

Direct HTTP checks were not attempted under the owner-reported sandbox
restriction. There are zero measured responses and zero measured HTTP 200s;
this does not mean any source failed. `source-http-checks.json` records null
statuses. `check_sources.py` uses the completed example's implementation with
only its model identifier changed. The coordinator can run it outside the
sandbox. Even successful checks cannot close claim-support, version, errata,
rights or conformance holds by themselves.
