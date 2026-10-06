# WM-ACT-009 source review

Reviewed on 2026-10-06 by Codex using the browser research tool. Seven primary
sources from five issuing organizations were opened. Selected passages were
inspected; opening a document does not mean every clause was reviewed.
The source organization field identifies the issuer of evidence, not a model
owner. All model owners are generic roles resolved by an adopter.

The structure, questions, candidate fields and local governance controls are
original proposed design. Source references support the underlying concerns;
they do not assert that a source mandates this hierarchy or every proposed field.

| ID | Source and inspected sections | Support and limit |
| --- | --- | --- |
| SRC-001 | [EPA QA/G-6](https://www.epa.gov/sites/default/files/2015-06/documents/g6-final.pdf), April 2007, foreword and sections 1-4, PDF pages 3 and 6-16 | Supports documenting purpose, scope, steps, qualifications, checks, references, review and version control. Environmental quality-system guidance is an example, not universal authority. The foreword specifies a five-year review/reissue horizon. Its present availability and listing do not establish that the original authority remains current. No technical example procedure from the appendices is reproduced. |
| SRC-002 | [SPEM 2.0](https://www.omg.org/spec/SPEM/2.0/PDF), April 2008, sections 6.3.1, 12.6-12.10, 13.7 and 14 | Separates reusable method descriptions from their use within a development process. Qualifications, steps and work-product types inform prerequisite and dependency questions. Process use can have contextual variation. The proposed domain-neutral extension and immutable adoption pins are local design, not a claim of full SPEM conformance. |
| SRC-003 | [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/), Recommendation 2013-04-30, Plan, Entity, Activity, Association, hadPlan and derivation/attribution terms | Supports the distinction between an intended plan and an activity with agent association. Provenance can attribute an assertion or content derivation; it does not establish truth, actual adherence, competence or legal authority. Only conceptual alignment is proposed. |
| SRC-004 | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), issue 2020-01-20 displayed by the page, identifier, hasVersion, isFormatOf, references, conformsTo, language and rights | Supports distinguishing identity, content version and format relationships. A conformity predicate describes a claim and cannot provide its evidentiary basis. The educational instructionalMethod term is not used as a universal synonym for this model. The mutable landing page was inspected; future changes require comparison to the recorded issue. |
| SRC-005 | [Data on the Web Best Practices](https://www.w3.org/TR/2017/REC-dwbp-20170131/), Recommendation 2017-01-31, Best Practices 7-11 | Version indicators, history and persistent series/version identifiers inform the proposed edition design. The work applies those data-publication concerns to instruction resources by analogy. It does not claim that this source defines instruction approval, adoption or withdrawal semantics. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002, sections 4-5, especially 5.6 | Browser retrieval redirected to the RFC Editor information page and exposed the RFC body. Timestamp grammar includes seconds and an offset. It does not define adoption intervals, duration arithmetic or calendars. Later updates and errata were not assessed; source date-only precision must not be fabricated into an instant. |
| SRC-007 | [ODRL Information Model 2.2](https://www.w3.org/TR/2018/REC-odrl-model-20180215/), Recommendation 2018-02-15, Policy, Asset, Party, rule classes and profiles | Supports keeping rights, target assets, parties, conditions and duties explicit. An offer does not itself grant rights. This model stores policy and decision references and does not implement a policy evaluator, prove license validity or infer a grant from access to a URL. |

## Retrieval and verification hold

Direct HTTP checks were not attempted because the owner reports that sandbox
requests are blocked. No HTTP status or body hash was measured here. The zero
HTTP 200 count in source-http-checks.json means zero measurements, not seven
failed requests and not seven unavailable sources. Browser content access is
separate evidence and does not close the current-version or authority gate.

check_sources.py is copied from wm-pol-017 with only the model ID changed. The
coordinator can run it outside the sandbox. Its redirects, status and body hashes
will establish retrieval observations only. Even successful HTTP responses need
content, version, errata, licensing, applicability and claim-support review.
source-verification.csv retains that open gate for every source.

## Inputs that were not admitted as evidence

The legacy K6 specification and the 2026-10-06 unreviewed card supplement were
read as leads. Neither is counted among sources. Legacy certification language,
wildcard standard imports and the supplement's unsupported comparative claims
were not admitted. See boundary-design.md for the explicit reconciliation.
