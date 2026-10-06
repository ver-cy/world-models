# WM-DAT-011 source review

Codex reviewed the following official web-rendered sections on 2026-10-06.
These are selected claim checks, not an independent review, full-document audit,
latest-version certification or direct HTTP measurement. URLs and baseline
versions are recorded in codex.result.json. No source text is copied wholesale.

| Source | Reviewed support | Limit and local interpretation |
| --- | --- | --- |
| SRC-001 [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) | Sections 1.5, 3 and 4 distinguish a mutable source, graph snapshots, RDF terms and dataset partitions. | Persistent graph stewardship is a local model decision. Blank-node labels are not portable entity IDs; graph membership is not automatic provenance. |
| SRC-002 [RDF 1.1 Semantics](https://www.w3.org/TR/rdf11-mt/) | Abstract and sections 3-5 distinguish entailment regimes, interpretations and merge behavior. | No universal closed-world assumption, unique-name rule or truth guarantee is admitted. Local inconsistency handling is a profile decision. |
| SRC-003 [SHACL](https://www.w3.org/TR/shacl/) | Abstract and section 3.6 distinguish data/shapes graphs and validation reports. | Engine failure is not successful validation. Release-blocking criteria and factual review are local governance decisions. No implementation conformance is tested. |
| SRC-004 [PROV-O](https://www.w3.org/TR/prov-o/) | Sections 3.1-3.3 cover entity/activity/agent relationships, derivation, attribution and qualification. | Assertion-group scope and evidence review fields are proposed here; provenance does not certify accuracy. |
| SRC-005 [SPARQL 1.1 Query](https://www.w3.org/TR/sparql11-query/) | Abstract and section 13 cover query dataset selection and named/default graphs. | Default graph union is not assumed. Access filtering, receipt retention and safe partial-result reporting are local requirements. Engine and endpoint execution are external. |
| SRC-006 [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) | Recommendation header dated 2024-08-22; sections 6.4 and 11 support resource versions, version notes and workflow status. | The page identifies errata; errata closure is unverified. Local immutable revision and release gates are not requirements imposed by DCAT. |
| SRC-007 [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986) | Sections 5-6 address URI resolution and comparison. Browser tool reports a redirect to the RFC information route while providing the RFC text. | URI comparison is not proof of real-world identity and cannot override RDF IRI equality. Current errata not reviewed. |
| SRC-008 [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) | Official landing-page abstract defines ABAC inputs; header gives January 2014 and update 2019-08-02. | Only the abstract and metadata were reviewed, not the PDF. Graph join/inference disclosure controls are proposed risk controls, not quoted NIST requirements or legal advice. |

The primary evidence comes from three organizations. W3C supplies most graph
semantics; IETF identity syntax and NIST policy context have narrower roles.
This diversity does not constitute three independent reviews of this model.
The RDF 1.1 baseline is deliberate, not a claim that it is the newest standard.
Property graphs, GQL, RDF 1.2 and complete executable mappings remain gaps.

Direct HTTP was not attempted under the owner's sandbox restriction. Zero
measured HTTP 200 responses means no measurement, not eight failures. The
coordinator checker is copied from WM-POL-017 with only the model ID changed.
It must be run outside the sandbox; HTTP success alone will not close semantic,
version, applicability or licensing checks.

## Untrusted supplement disposition

The 2026-10-06 supplement was read as a lead and left unchanged. Dataset versus
ontology versus storage-engine separation, scoped provenance and validation
were independently checked against the sources above. The claim that all
properties are inapplicable is rejected: logical properties apply, physical
properties do not. Typed links do not prove superiority over relational data.
Automatic duplicate merging, mandatory interfaces and universal conformance
are not admitted. The secondary survey and GQL were not admitted as evidence.
Privacy and licensing are adoption-profile holds, not asserted legal rules.

## Boundary and relations

The frozen registry row has no legacy alias or specification reference. The
relationship ledger returned no rows for this model. WM-KNW-001 is a registry
parent; it does not establish ontology inheritance. Proposed outgoing links
are optional references or alignments, with ownership retained by their masters.
The graph is treated as a persistent entity, with revision-pinned content.
Assertions about people or other subjects do not transfer their master authority.

## Proposed acceptance cases

These are review scenarios, not executed runtime tests: reused blank-node labels
across imports; a reversed sensitive identity link; SHACL execution failure;
filtered or truncated query results; a stale derivation after withdrawal;
concurrent revision edits; loss of datatype or provenance during projection;
and authorized payload disposal despite retained minimal continuity records.
