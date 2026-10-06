# WM-XCT-014 source review

Reviewed by Codex on 2026-10-06 using browser retrieval and selected sections.
This is claim support review, not independent verification. Seven admitted
primary sources represent six organizations. No direct HTTP check was run:
the owner reports sandbox blocking. HTTP status, redirects and body digests
are unmeasured. Zero measured HTTP 200 responses does not mean source failure.
The coordinator can run check_sources.py outside the sandbox. A successful
request would still not prove claim support, applicability or currentness.

| Source | Retrieved evidence and use | Limits |
| --- | --- | --- |
| SRC-001 | [XBRL GL 2015](https://www.xbrl.org/int/gl/2015-03-25/gl-framework-REC-2015-03-25.html), full summary document accessible; Summary Taxonomy Information distinguishes accounting/operational data, core, business, multicurrency and reporting modules. | Individual XSDs and conformance suites were not checked. Does not specify ledger commit, reversal or replay algorithms. |
| SRC-002 | [Amazing Account](https://www.xbrl.org/GLWGNotes/XBRL-GL-WGN-Amazing_Account-2007-07-08.htm), sections 4-6 reviewed, including chart accounts, statistical accounts, segments, account identity and account-active fields. | Nonnormative 2007 working group note. Its examples are not universal account requirements. |
| SRC-003 | [ENTREC D.18A](https://service.unece.org/trade/untdid/d18a/trmd/entrec_c.htm), sections 1.3 and 4.1 reviewed: entry groups, account lines, value dates, debit/credit amounts, references, quantities, currencies and journal/period totals. | This is an exchange message. It does not implement accounting policy, balancing by arbitrary asset class, durable writes, reconciliation matching or legal settlement. |
| SRC-004 | [SI Brochure](https://www.bipm.org/documents/d/guest/si-brochure-9-en-pdf), browser PDF identifies version 4.01 EN; sections 5.4.1-5.4.2 reviewed for numerical value, unit and quantity distinction. | The search index returned older version labels; the retrieved PDF label was used. Mutable URL needs a pinned copy and version check. SI does not govern currency or entitlement codes. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation available; entity/activity/agent, attribution, derivation and revision properties reviewed. | Conceptual lineage alignment only. Revision is not itself an accounting reversal and provenance is not truth. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.txt), section 5.6 syntax and restrictions reviewed. | Timestamp syntax does not determine fiscal calendars, accounting dates, clock trust or commit order. |
| SRC-007 | [NIST SP 800-53 Rev. 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), control catalogue available; access-control/separation-of-duty families and AU-9/AU-11 retention and integrity provisions used as design inputs. | Pinned historical PDF; latest catalogue release and adopting legal requirements not certified. These are system controls, not ledger-specific requirements. |

## Design inferences and nonclaims

The hierarchy, at-least-two-leg balanced profile, exact decimal representation,
atomic append receipt, idempotency key, closed-period controls, linked correction
rules and reconciliation workflow are proposed local design decisions. Sources
support their constituent concepts; no source is claimed to mandate this entire
pattern. All functions are unimplemented contracts with explicit preconditions,
refusal paths and limited effects. Nested schemas and runtime proofs are holds.

Internal registry links are repository design decisions supported by semantic
boundaries, not claims that the external sources name these model identifiers.
Account and transaction bindings avoid competing domain masters. Ledger records
do not alone establish rights, completeness, physical conservation or finality.

## Excluded leads

The legacy R2 specification and 2026-10-06 unreviewed supplement were read as
leads and reconciled in boundary-design.md. Neither is an admitted source.
An official Accounting Ledger BRS PDF returned a browser retrieval error, and
the OECD SAF-T archive URL exposed only a viewer shell. Neither was admitted.
Legacy ISO 20022 and ISO 4217 alignment suggestions were not promoted into
verified mappings; relevant adopting profiles must verify their actual versions.

## Open source gate

All seven live_status and version_status fields remain unverified until the
coordinator checks actual URLs and qualified reviewers confirm version and
applicability. Browser access timestamps in the result describe this review
session, not measured direct HTTP responses. Copyright, licensing, full schema
validation and current domain/legal applicability remain adoption checks.
