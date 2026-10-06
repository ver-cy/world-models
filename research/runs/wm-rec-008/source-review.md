# Source review for WM-REC-008

Browser review date: 2026-10-06. Codex reviewed selected official sections,
not every clause or update. No external provider result was admitted.
The hierarchy, questions and service rules are authored design proposals
informed by these sources, not claims that each source prescribes this model.

| Source | Official evidence inspected | Admission and limits |
| --- | --- | --- |
| SRC-001 | [VC Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/), sections 1.1-1.2, 4.4-4.13, 5.1, 8-9 and Appendix A | Credential roles, optional identifier, time, verification and validation distinction. Holder is not necessarily subject. This technical profile does not establish legal truth or universal paper rules. |
| SRC-002 | [Data Integrity 1.0](https://www.w3.org/TR/vc-data-integrity/), section 2.1 and verification context | Proof purpose, domain and challenge inform report-binding questions. No cryptosuite was executed. |
| SRC-003 | [Bitstring Status List 1.0](https://www.w3.org/TR/vc-bitstring-status-list/), sections 2-3 and 6 | Purpose-specific status and privacy-sensitive retrieval. No status list was fetched, decoded or verified. |
| SRC-004 | [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280), sections 4.1, 4.2, 5 and 6 | PKI certificate fields, issuer-scoped serials, validity and path context. Browser redirected to the RFC information route with full text. Updates and errata not exhaustively checked. |
| SRC-005 | [RFC 6960](https://www.rfc-editor.org/rfc/rfc6960), sections 2.2-2.4 and 4.2 | Good, revoked and unknown response semantics; freshness and verification context. A good response does not prove issuance or broad acceptability. Browser redirect observed; update chain remains open. |
| SRC-006 | [NIST SP 800-63C-4](https://pages.nist.gov/800-63-4/sp800-63c.html), subscriber-controlled wallets, authentication and attribute disclosure, privacy and usability | Scoped federation guidance. It supports recipient and disclosure-basis questions but is not a universal rule for all documents or jurisdictions. |
| SRC-007 | [Open Badges 3.0](https://www.imsglobal.org/spec/ob/v3p0/), conceptual model and Criteria, Achievement, Evidence classes | Header displays document 1.4.5 issued 2026-06-29. This mutable route must be pinned before conformance claims. Educational evidence and criteria stay references. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), entity attribution, derivation and revision | Supports lineage vocabulary. Provenance alone does not establish authenticity, authority or a retention period. |

The three W3C credential documents displayed Recommendation date 2025-05-15;
PROV-O displays 2013-04-30. Eight primary documents represent four source
organizations. Publisher names are source attribution, not record owners.
All eight pages yielded browser-readable text. This is not a measured local
HTTP response or complete live-version verification.

Direct HTTP checks were not attempted because the owner identified the
sandbox block. source-http-checks.json records zero attempts and zero measured
200 responses, not eight failed network requests. check_sources.py reproduces
the WM-POL-017 checker with only the model ID changed, for coordinator execution
outside the sandbox. A later 200 response must not close claim or version gates
automatically. The frozen initial report remains evidence of this run's limits.

## Supplement disposition

The unreviewed 2026-10-06 supplement is only a lead. Issuer, subject, claims,
time and verification concepts were independently checked against the sources.
Rejected universal rules: holder-free verification, mandatory public serial,
mandatory digital signature for every document, and no direct record properties.
Physical measurements are inapplicable to the abstract record; language,
representation, class and temporal qualifiers remain properties. Consent and
human intervention depend on authority and profile, not a universal supplement
rule. Selective disclosure is mechanism-dependent. No eIDAS or licensed mobile
document clause was admitted; both are deferred profile research.

## Registry and parent reconciliation

The registry row has no legacy_alias or existing_spec_ref. There are no incident
WM-REC-008 relation-ledger rows. The WM-XCT-017 parent hint is recorded as a
candidate reference, not inheritance. Its current reviewable publication also
claims representation, reports and disclosure scope and exposes unresolved
presentation-ownership holds. This draft limits its ownership to the local
documentary record and evidence indexes. Attestation, issuer status, report and
presentation masters remain external. Coordinator review must agree the split
and pin neighbor versions before runtime binding; no shared relation was edited.

## Required later verification

Check source URLs, redirects, versions, errata and licensing; review legal and
paper profiles; agree parent boundaries; define nested schemas and execute
adversarial conformance fixtures; obtain independent external review.
