# WM-POL-019 source review

Research date: 2026-10-06. Codex read selected official source sections using
the web browser retrieval tool. All eight source URLs returned document text
through that tool. This is not direct HTTP measurement, full-document legal
review, independent source verification or a certification of current law.
No source bodies have been copied into this run.

Direct HTTP requests were not attempted because the owner identified them as
blocked in this sandbox. `source-http-checks.json` therefore records zero
attempts and zero measured HTTP 200 responses, with all statuses unmeasured.
The coordinator can run `check_sources.py` outside the sandbox. It uses the
WM-POL-017 implementation unchanged except for the model identifier. Even a
successful request must still be checked for challenges, version and claims.

## Admitted sources and supported concepts

| ID | Official source and selected locator | Review and limit |
| --- | --- | --- |
| SRC-001 | [Federal Rules of Civil Procedure](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf), cover and Rules 5, 5.2, 6, 7, 8, 10, 11 | The browser exposed a 142-page PDF with a December 1, 2025 cover. Selected text distinguishes papers, pleadings and motions; filing and service; form and signer responsibility; protected identifiers; and time computation. These support profile questions, not universal legal conclusions. Local rules and all exceptions were not exhaustively reviewed. |
| SRC-002 | [CPR Part 16](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part16), 16.2-16.5 | Content and relief requirements distinguish claims and responses. Proposed position records preserve attribution, requested amount and uncertainty. No merits assessment or pleading generator is supplied. The effective consolidation and relevant practice directions remain held. |
| SRC-003 | [CPR Part 22](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part22), 22.1-22.2 | Verification and signer capacity depend on document and context. A separate verification must identify its document; amendment verification has qualifications. A signed statement is not proof that asserted facts are true. Technology-specific signature implementation is deferred. |
| SRC-004 | [CPR Part 17](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part17), 17.1-17.3 | Amendment authority varies with service, consent, rule and court permission. Proposed revision links retain these distinctions. No automatic permission or substantive withdrawal rule is derived; withdrawal and striking are recorded only as sourced assertions. |
| SRC-005 | [CPR Part 6](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part06), selected II-IV and 6.21-6.29 | Service responsibility, recipient/address, method and deemed-service rules motivate recipient-specific evidence and time assertions. Initial process, later documents and foreign service need separate profiles. This review does not implement international service or deadline calculations. |
| SRC-006 | [CPR Part 5](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part05), 5.2-5.4D | Document preparation and court-record access distinguish party and non-party access and attached material. Proposed local access policies are conservative design decisions, not a statement of universal confidentiality law. No retention schedule was verified from this source. |
| SRC-007 | [Electronic Court Filing 5.0 CS01](https://docs.oasis-open.org/legalxml-courtfiling/ecf/v5.0/cs01/ecf-v5.0-cs01.pdf), cover, 6.1.1-6.1.6 and 6.2 | Browser text identifies Committee Specification 01, 18 April 2019. Court policy, fees, review and service are separate concerns. Case, transaction, message and document identifiers have different scopes. These distinctions inform proposed local records. They do not establish court-specific filing validity, an implemented adapter, or ECF conformance. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point terms and wasRevisionOf | Attribution, derivation and revision support proposed lineage. They do not establish factual truth, legal authority, authenticity, retention periods or erasure rights. The publication identifies a 2013 recommendation; latest-version status and executable mapping require recheck before adoption. |

Four source organizations are represented: the federal judiciary's publishing
office, the Ministry of Justice, OASIS Open and the World Wide Web Consortium.
These are source publishers, not commercial owners of the proposed model.
Five CPR parts share one organization; they are not five independent opinions.

## Evidence versus proposed design

The hierarchy, opaque local identifiers, optional candidate answer groups,
local operation contracts, conflict retention and access defaults are authored
model proposals informed by those sources. The sources do not prescribe this
hierarchy or certify it. Each structural source reference identifies relevant
supporting concepts, not verbatim normative requirements for every field.
All candidate answer groups need nested schemas and profile-specific required
fields before instance validation can become executable.

The registry has no legacy_alias or existing_spec_ref. Its single relationship
is incoming candidate containment from WM-POL-009. The root is a document
entity; the case and filing transaction retain separate identities and
lifecycles. The standalone-mm registry label belongs to a different axis.

## Supplement disposition

The 2026-10-06 unreviewed supplement was read as a lead and left unchanged.
Its own basis says no new sources were read. The following changes are based
on the official readings and conservative model design:

- Retain document, case, parties, deadlines, service, content and relief leads.
- Split received, reviewed, accepted, rejected and docketed observations.
- Reject case-number and docket-number prerequisites for every draft record.
- Reject contested proceedings as a universal inclusion requirement.
- Reject lawyer-only or professional-representation assumptions.
- Reject the broad no-properties claim; only physical properties are inapplicable.
- Qualify the document immutability lead: preserve submitted renditions while
  permitting explicitly authorized linked amendments.
- Treat the suggested service convention as a deferred lead. No convention
  workflow or claim is admitted without a separate source review.
- Retain model operations as proposed local evidence maintenance, not filing,
  service, signing, legal strategy or binding legal advice.

## Open verification work

Recheck all exact URLs, response hashes and source versions; confirm applicable
local rules, orders, effective dates and exceptions; review licensing and
translations; implement and test nested schemas and exchange mappings; obtain
independent external review. None of these gates is closed by this local draft.
