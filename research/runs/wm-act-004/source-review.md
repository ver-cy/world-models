# Source review for WM-ACT-004

Reviewed 2026-10-06 by Codex. Nine primary documents from six issuing bodies
were accessible through the browser research tool. Selected relevant sections
were read; this is not a claim of exhaustive full-document review. Source URLs
and publication metadata are in codex.result.json. No provider other than Codex
contributed research. No large source text copies are retained.

Direct HTTP checks were not attempted because the owner reports that direct
HTTP is blocked in this sandbox. The measured HTTP 200 count is zero, not a
claim that any source failed. Browser retrieval is separate evidence and does
not measure the coordinator's network path, response hashes or version currency.
check_sources.py matches the WM-POL-017 checker except for this model ID. The
coordinator can run it outside the sandbox; HTTP success alone does not close
claim, applicability, licensing or version review.

| Source | Selected evidence and use | Limits |
| --- | --- | --- |
| SRC-001 [Service](https://schema.org/Service) | Service properties distinguish provider, audience, output, channels and linked offers. Informs identity, outcome and access concerns. | The page labels itself a development vocabulary. Provider can be a person or organization; this model adds an explicit accountability role as a local design choice. |
| SRC-002 [Offer](https://schema.org/Offer) | Definition and itemOffered show a separate offer for a service; availability and commercial conditions belong to that offer. | Does not establish legal validity or require every service to have an offer. |
| SRC-003 [SOA Reference Model](https://docs.oasis-open.org/soa-rm/v1.0/soa-rm.pdf) | Sections 3.2.3 and 3.3 distinguish expected effects, description, interaction and policy. Section 3.3.1 permits linked description details. | A technical reference model, generalized here by explicit proposal; not a universal industry ontology or a runtime implementation. |
| SRC-004 [CPSV-AP 3.2.0](https://semiceu.github.io/CPSV-AP/releases/3.2.0/) | Public Service, Participation and Channel sections inform role and context bindings. State, rule, requirement and related-service properties support description concerns. | Public-sector scope only. Public authority requirements and profile cardinalities must not be imported into generic internal or commercial services. |
| SRC-005 [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) | Sections 6.4 and 6.9 provide versioned resource and data-service concepts, including endpoint-description links. | Only a data-service specialization; latest URL displayed the 22 August 2024 Recommendation. Errata and later revisions need review. |
| SRC-006 [Service Standard](https://www.gov.uk/service-manual/service-standard) | Points 1-5, 9-10 and 14 motivate questions on needs, channels, inclusion, privacy, success and reliability. | UK public-service guidance. It does not specify this proposed hierarchy or demonstrate accessibility conformance. |
| SRC-007 [PROV-O](https://www.w3.org/TR/prov-o/) | Attribution, derivation and revision terms support evidence and revision bindings. | Does not prove truth, permission, authenticity or legal authority. Local retention and access rules are adopting-policy proposals. |
| SRC-008 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | Section 5.6 supplies the full timestamp grammar, including seconds and offset. | Browser redirected to the RFC information page with text. This is not a recurrence, timezone or legal-calendar engine; later updates were not exhaustively reviewed. |
| SRC-009 [SSN/SOSA](https://www.w3.org/TR/vocab-ssn/) | Observation subject, result, procedure and phenomenon/result times inform external observation bindings. | This model neither measures performance nor certifies observation quality. Only selected observation terms were reviewed. |

All hierarchy labels, questions, candidate fields, local function contracts and
service-layer rules are proposed design choices informed by these concerns and
the repository contract. Sources do not prescribe this exact hierarchy.

The unreviewed supplement and legacy specification are reconciliation inputs,
not primary evidence. No claim of ISO service-management compliance or of
legacy conformance is admitted. No classifier code is assigned without a pinned
scheme. Citation does not ratify an external model binding or migration.
