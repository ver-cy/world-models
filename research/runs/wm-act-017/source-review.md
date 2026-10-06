# Source review for WM-ACT-017

Reviewed 2026-10-06 by Codex through browser text retrieval. The seven admitted
URLs returned readable source content. Review was restricted to the concepts
and sections below, not an independent full-document or current-version audit.
Direct HTTP was not attempted because the owner reports it blocked in this
sandbox. Zero HTTP 200 responses were measured; no source was proved offline.
The coordinator can run check_sources.py outside the sandbox. It is the
WM-POL-017 checker with only the model identifier changed. A successful GET
would not by itself verify claim support, version currency or applicability.

| Source | Reviewed support | Limit |
|---|---|---|
| SRC-001 [OWL-Time](https://www.w3.org/TR/2017/REC-owl-time-20171019/) | Sections 4.1 and 4.2: instant, interval, proper interval, bounds and temporal relations. | Supports temporal vocabulary. Situation identity, recurrence rules, uncertain-bound representation and endpoint inclusion are proposed local design, not prescribed by this ontology. |
| SRC-002 [SSN/SOSA](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Sections 4.3 and 4.4: observation, feature, procedure, phenomenon time, result time and actuation. | Supports separation of evidence activity from interpretation. A situation thread is not asserted to be equivalent to a SOSA class. |
| SRC-003 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Sections 3 and 4: attribution, derivation, revision, entities and activities. | Supports lineage references. Neither truth, permission nor a legal retention period follows from provenance terms. |
| SRC-004 [CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html) | Sections 3.2.1-3.2.4 and 3.3.2: message identifiers, handling status, references, update/cancel, audience/area and information timing. | Alert messages are a bounded example, not a generic state ontology. Information expiry does not establish condition cessation. CAP's UTC lexical convention differs from generic RFC 3339 offset semantics; a tested binding is required. |
| SRC-005 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | Sections 4.3 and 5: timestamp syntax, offsets, fractional seconds and leap-second considerations. Browser resolved to the RFC information page with readable RFC text. | Timestamp profile only. Does not define interval semantics, authority or knowledge-time selection. Later updates and adopter support remain to be checked. |
| SRC-006 [SKOS Reference](https://www.w3.org/TR/2009/REC-skos-reference-20090818/) | Sections 4-6 and 10: schemes, labels, notation and mapping. | A SKOS scheme is not a closed enumeration by itself; state exclusivity, ordering and transitions require an adopter profile. |
| SRC-007 [DQV](https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/) | Document status, sections 4 and 6: quality measurement, metric, annotation, policy and provenance. | Working Group Note, not a Recommendation or certification. Freshness thresholds and conflict selection remain local design choices. |

The hierarchy, mandatory fields, local functions and governance rules are
proposed research design informed by these concepts. Source references do not
claim that any external standard mandates this particular model structure.
Normative domain rules require separate adoption review. All seven sources are
primary publications from three organizations; six are standards or
Recommendations and one is an explicitly qualified Working Group Note.

## Input reconciliation

The registry names Situation and states its purpose as states of affairs holding
over time. Its standalone-mm value describes the registry plane. The subject
kind is entity: a stable situation thread persists across assertion revisions.
This is an operational model boundary, not a metaphysical classification.

The relation ledger has no edge involving WM-ACT-017. The Risk / Opportunity
registry row carries WM-ACT-017 as parent; this is preserved as an unratified
candidate hierarchy. It does not turn Situation into an objective model or
make every situation a risk record. All proposed composition links are optional.

The legacy X4 source and unreviewed supplement are inputs, not admitted primary
evidence. Their state, interval and subject concerns are retained. The following
claims are rejected or qualified:

- A subject owner need not be the official declaring authority or sole observer.
- Begin time is mutable evidence, never part of the stable identity requirement.
- An event need not be instantaneous; a known trigger is optional.
- A latest-transition badge cannot establish current validity, truth or freshness.
- Exactly one primary subject is a local modeling convention; collective subjects
  require explicit external identity and membership context.
- Governed codes are useful, but free description, unknowns and quantitative
  evidence must not be erased merely because a code is unavailable.
- Notifications and legally effective declarations remain external operations.
- Legacy conformance declarations and wildcard imports are not inherited.

## Remaining source gate

Independent source review, direct HTTP responses, response hashes, current
errata, license/application suitability and executable mapping tests remain
unverified. The result is reviewable-draft only. Browser access does not close
this gate or substitute for the waived provider review.
