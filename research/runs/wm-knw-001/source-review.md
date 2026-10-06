# Source review for WM-KNW-001

Review date: 2026-10-06. Codex reviewed selected primary-source sections through
the web tool. This is not independent verification. Direct HTTP checks were
not attempted because the owner reports that sandbox requests are blocked.
There are zero measured HTTP 200 responses, not eight failed source URLs.
`check_sources.py` reproduces the WM-POL-017 checker with only the model ID
changed, for coordinator execution outside the sandbox.

| Source | Primary evidence examined | Admission and limits |
| --- | --- | --- |
| SRC-001 | [OWL 2 structural specification](https://www.w3.org/TR/owl2-syntax/), sections 2.1 and 3, especially 3.1-3.4 | Browser text retrieved. Abstract ontology, document, versions and imports support the distinctions. Anonymous ontologies are allowed. Local identity and release governance are proposed, not mandated by OWL. |
| SRC-002 | [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/), introduction and sections 3-4 | Browser text retrieved. Resource, representation, graph and dataset distinctions support format neutrality. This does not force every model into RDF. |
| SRC-003 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), concept schemes, labels and section 10 | Browser text retrieved, including mapping conditions and section 10.6.8. Matching concepts is distinct from identity and class equivalence. |
| SRC-004 | [SHACL](https://www.w3.org/TR/shacl/), section 3, including failures, recursion and reports | Browser text retrieved. Assessment inputs and results remain scoped. A processing failure is distinct from a successful conformance check. No processor was run. |
| SRC-005 | [RDF Dataset Canonicalization](https://www.w3.org/TR/rdf-canon/), sections 1 and 4 | Browser text retrieved. RDFC-1.0 concerns dataset isomorphism; it does not provide a general semantic fingerprint. Errata exist and their full implications were not reviewed. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), entity/activity/agent and revision terms | Browser text retrieved. Provenance and revision links are conceptual support, not proof of ownership, authority or truth. |
| SRC-007 | [MOF 2.5.1 PDF](https://www.omg.org/spec/MOF/2.5.1/PDF), clauses 1-3, PDF page 7 | Browser PDF text retrieved. Supports metamodel scope and distinct compliance points. The [official catalog](https://www.omg.org/spec/MOF/2.5.1) lists October 2016 adoption and formal/19-10-01; these are preserved as separate metadata. The /About variant failed to fetch and is not an admitted source URL. Remaining clauses and implementation conformance were not assessed. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 | Browser text retrieved. Supports timestamp syntax. Effective versus recorded time is an authored local distinction. |

The eight admitted sources come from three standards organizations. Source
organizations are not assigned ownership roles. The GO FAIR landing page was
consulted during discovery but contributes no admitted claims or source count.
No secondary or supplement assertion serves as sole structural support.

Every hierarchy grouping, field spelling and local operation is a design
proposal derived from the distinctions above. Neither the source base nor a
passing research validator certifies instances or universal coverage. Current
versions, errata, durable retrieval, licensing and profile applicability remain
open for coordinator and qualified adopter review.
