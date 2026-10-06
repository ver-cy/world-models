# Source review

Model WM-XCT-018, sequence 225. Codex read official browser-rendered documents
and the selected sections below on 2026-10-06. All nine URLs returned document
content through the browsing tool. This is selected claim review, not an
independent review, complete conformance assessment, or measured HTTP check.
Access timestamps in the result record the research session, not source updates.
No full source bodies are copied into this run.

Direct HTTP was not attempted because the owner reports it is blocked in this
sandbox. There are zero attempts and zero measured HTTP 200 responses, not nine
failed requests. Run check_sources.py outside the sandbox to measure availability,
redirects, body digests and possible challenges. Success will not close semantic,
errata, licensing or applicable-profile verification holds automatically.

| ID | Official source and reviewed locations | Admitted support and limit |
|---|---|---|
| SRC-001 | [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html), document 2015-01-08, sections 2.4-2.7, 3.5-3.5.1 | Item identifiers are repository-scoped; record selection also depends on format. Deletion reporting varies; cursors support resumed harvesting. Proposed federation checkpoints need an adapter-specific completeness contract. No general snapshot or replication guarantee is inferred. |
| SRC-002 | [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/), Recommendation 2024-08-22, introduction, sections 6.3 and 6.5 | Catalog aggregation and service descriptions support discovery bindings. Catalog record dates differ from resource dates. A catalog is not evidence of legal authority, and membership is not an access grant. |
| SRC-003 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, starting-point terms and derivation terms | Attribution, activity and revision references support lineage. The model proposes scoped evidence bindings; provenance does not certify factual truth, legal capacity or permission. |
| SRC-004 | [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html), January 2005, sections 1, 5-7 | URI identity, resolution and comparison support qualified reference handling. Subject equivalence and authority cannot follow from URI normalization alone. |
| SRC-005 | [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html), June 2022, sections 3-5 | Reuse restrictions, request variants, validation and stale-response rules inform optional HTTP adapters. A separate proposed business currency policy can be stricter; labels cannot override protocol restrictions. |
| SRC-006 | [RFC 8288](https://www.rfc-editor.org/rfc/rfc8288.html), October 2017, sections 2-3 | Context, relation and target support typed reference bindings. Link appearance or a canonical relation does not itself grant authority over facts. |
| SRC-007 | [SPARQL 1.1 Federated Query](https://www.w3.org/TR/sparql11-federated-query/), Recommendation 2013-03-21, sections 2.3, 2.4 and 6 | Remote failure, SILENT behavior, limits and dereferencing risks motivate explicit outcome qualifications. The proposed result envelope adds local assurance metadata; it is not part of the SPARQL standard. |
| SRC-008 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), Recommendation 2009-08-18, section 10, especially 10.6.3 and 10.6.8 | Mapping kinds differ in entailments. Concept correspondence must not be used as a subject identity merger. This source supports vocabulary alignment only. |
| SRC-009 | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), June 2022, sections 8.8, 13, 15.5.5 and 17 | Validators and conditional requests support representation checks. A not-found response can conceal existence and does not establish permanent subject absence. |

Nine primary sources represent three organizations: the Open Archives Initiative,
the World Wide Web Consortium and the Internet Engineering Task Force. These are
source authorities, not owners assigned to federation instances.

The hierarchy, questions, candidate data groups, local operations, approval rules
and withholding defaults are original design proposals grounded in these
concepts. None is represented as a verbatim standard or universal requirement.
Latest-version aliases, errata and deployment-specific applicability remain open.
ISO/IEC 11179 is a supplement lead only; no unread standard is admitted as evidence.
