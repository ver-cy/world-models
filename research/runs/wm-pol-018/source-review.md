# Source review and limits

Model WM-POL-018, queue sequence 199. Review date: 2026-10-06.
This is local Codex claim review, not independent external review. Source IDs
refer to codex.result.json. The hierarchy, questions, field groups and functions
are authored proposals informed by the sources, not quoted normative schemas.

| Source | Evidence actually available | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [CPSV-AP 3.2.0](https://semiceu.github.io/CPSV-AP/releases/3.2.0/) browser-readable document, 646 extracted lines; Public Service table and Requirement usage inspected | Service identifier, authority versus participant, optional channels/cost/input/output links, estimated processing time, abstract requirements and relationships. Requirement description is explicitly different from an assessment for a specific agent. Proposed grouping and questions are not a CPSV-AP conformance claim. |
| SRC-002 | [Service Standard](https://www.gov.uk/service-manual/service-standard) overview read, 183 extracted lines | Points 1-5, 8-10, 13-14 support needs, channels, inclusion, iteration, privacy, performance and reliability. Linked detailed guidance was not reviewed. UK practice is not universal law. |
| SRC-003 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) browser-readable document; displayed Recommendation 2024-12-12; abstract and section 5 inspected | Bounded web-content assessment, version/level/scope and complete processes. Does not certify this draft, service premises or every user need. Current errata and operational conformance are unverified. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/) browser-readable Recommendation; entity/activity/agent and qualified attribution inspected | Attribution and derivation inform assertion provenance. No inference from attribution to legal competence, truth or evidentiary admissibility. No implemented RDF mapping. |
| SRC-005 | [GDPR original act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679) official indexed excerpts, including Article 5; alternate full-text browser URLs returned only a short challenge response | Selected purpose, minimization and storage principles within applicable scope. Full-text retrieval, current consolidation and adoption-specific legal basis are unverified. No claim of universal applicability or complete erasure rules. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) browser-readable document, 970 extracted lines; sections 4 and 5.6 | Timestamp syntax only. Date-only effectivity, business calendars and time-limit computation are authored profile concerns outside RFC 3339. |
| SRC-007 | [Administrative Behaviour Code](https://www.ombudsman.europa.eu/en/publication/en/3510) browser-readable page, 238 extracted lines; scope and selected provisions inspected | EU institutional scope, lawful responsibility, reasons, remedy information and adequate records. No universal appeal rule or numeric time limit is adopted. Historic Article 21 law citation is not used as current privacy law. |
| SRC-008 | [Single Digital Gateway original act](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=celex%3A32018R1724) official indexed excerpts plus indexed consolidated Article 10 time information | Procedure information, qualified time assertions and redress. Original, 2025-01-19 and 2026-05-20 full-text retrievals were unavailable through the browser. A 2026-05-20 consolidation surfaced in official search; its content and currentness were not verified. No completeness claim for cross-border duties or technical exchange requirements. |

Browser access is different from local HTTP measurement. Direct HTTP is blocked
in this sandbox under the owner instruction. This run attempted zero direct
requests and measured zero HTTP 200 responses. Null status means not measured,
not a failed source. check_sources.py follows WM-POL-017 exactly except for the
model identifier and is supplied for the coordinator to run outside the sandbox.
HTTP success alone will not close version, claim-support or legal-profile holds.

## Boundary and supplement reconciliation

The frozen registry has no legacy alias and no existing specification reference.
Its standalone-mm value is a record-plane classification, not the subject kind.
The selected subject is an entity: one identifiable public service offering.
The registry purpose is retained at service-design level with explicit external
case links. WM-ACT-004 is a candidate generic service alignment. There are no
explicit WM-POL-018 rows in the relationship CSV at freeze time.

The unreviewed supplement was read as a lead. Authority, channels, requirements,
fees and output concepts were checked against SRC-001. Accessibility and
inclusive delivery were checked against SRC-002 and SRC-003. Its application
status and individual decision material belongs to external case/record models.
Its ownership statement is too broad: cataloguing stewardship does not establish
ownership of all applications and decisions. Its physical-properties rationale
does not eliminate direct nonphysical properties. Universal entitlement, appeal,
human-only decisions, national-ID requirements and national catalogue membership
were not adopted. Electronic identification and cross-border technical protocols
remain profile work rather than unsupported implemented interfaces.

## Adoption limits

No personal transaction examples were imported. No brand or company is assigned
ownership. Regulated or dangerous service subjects remain at policy level.
Nested schemas, profile bindings, adversarial instance fixtures, legal review,
accessibility conformance and independent review are still needed. Sources were
paraphrased; no substantial copied source text is included.
