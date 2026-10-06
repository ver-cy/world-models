# WM-ACT-018 source review

Reviewed by Codex on 2026-10-06 through the web reading tool. Eight admitted
primary sources from four organizations. Review was limited to the sections
listed below; availability of extracted document text is not a complete reading,
independent review, direct HTTP measurement or proof of the latest version.
The hierarchy and local operational rules are design inferences from these
sources and the reconciled boundary, not verbatim requirements of a standard.

| Source | Evidence inspected | Support and limits |
|---|---|---|
| SRC-001 | [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545), sections 3.2.12, 3.2.16, 3.6.1 and 3.8 | Calendar event, attendee role, participation response, UID and recurrence concepts. An accepted invitation is not actual attendance. The official page lists updates; no complete update or errata review was performed. |
| SRC-002 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and delegation definitions | Separates activity, entity and agent; supports attributed records, qualified roles, delegation and derivation. It does not decide truth, consent, ownership or legally sufficient authority. |
| SRC-003 | [FHIR R5 Encounter](https://hl7.org/fhir/R5/encounter.html), sections 8.11.1, 8.11.2, element table and 8.11.6 | Clinical scope, actual versus planned encounter, variable granularity, participants, virtual service, timing and nested encounter references. This is a pinned trial-use clinical example. The published page's release language is not treated as verification that R5 is the latest release. |
| SRC-004 | [Activity Vocabulary](https://www.w3.org/TR/activitystreams-vocabulary/), Core Types, Actor Types, inReplyTo and relationship properties | Supports activity, actor, object, result, instrument and reply references. Does not define reciprocal interaction or make every addressed message an encounter. |
| SRC-005 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), sections 4-5 and examples | Offset-qualified timestamps. This model separately proposes precision, uncertainty and event-versus-recorded-time distinctions. No claim of implementing duration or calendar semantics. |
| SRC-006 | [XML Signature 1.1](https://www.w3.org/TR/xmldsig-core1/), validation and section 8 | Exact signed content, transformations and application trust boundaries support scoped acknowledgement evidence. The format-neutral proposal does not mandate XML, implement verification or establish legal signature effect. |
| SRC-007 | [Data protection basics](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en), personal data, key principles and practice checklist | Supports policy questions about minimal collection, sensitive content, protection and retention. Guidance is regional, undated and not a substitute for applicable consolidated law. |
| SRC-008 | [Process personal data lawfully](https://www.edpb.europa.eu/sme/be-compliant/process-personal-data-lawfully_en), legal bases and consent | Supports rejecting universal consent-only disclosure and separating operation purpose and basis. Acknowledgement is not automatically freely given consent; sensitive data has additional conditions. National recording rules remain unverified. |

The two RFC URLs redirected in the web reader to their /info/ pages, which
included the RFC texts. No direct HTTP code, TLS result or response-body digest
was measured. The owner reports that direct HTTP is blocked in this sandbox,
so zero direct requests were attempted. `source-http-checks.json` records this
distinction and `check_sources.py` is the wm-pol-017 checker with only the model
identifier changed. The coordinator can run it outside the sandbox. An HTTP
success would still not close claim, version, legal-applicability or licensing
verification.

The GDPR ELI and CELEX pages were tried through the web reader but returned
only a three-line response without usable substantive text. They were not
admitted as sources. The EDPB guidance was retrieved and used instead, with its
regional and non-normative limits preserved. No failed page was counted as a
fully verified statute.

## Legacy and supplement reconciliation

The registry names X5 and points to
`models/events-phenomena/X5-encounter-and-interaction.md`. Its 0.2.0 model is an
input, not authority. The unreviewed
`card-supplements/world-x5-encounter-and-interaction.json` states that it used no
new sources. Neither was counted among the eight sources or edited.

- Retain the bounded event, party perspectives, channels, exchange references
  and follow-up themes as local design proposals supported by the sources.
- Qualify the two-party interaction criterion as an adopted generic boundary.
  Engagement does not require conscious assent or an acknowledged record.
  Planned, attempted and disputed records must remain distinguishable from
  proven occurrence; duplicate roles cannot establish distinct parties.
- Replace one-channel and one-mutual-record restrictions with optional channel
  segments and multiple versioned, scoped accounts. An encounter can have no
  agreed outcome, no recording and no countersignature.
- Reject blanket consent of every named party as a universal disclosure rule.
  Use applicable authority, purpose, recipient scope and separate assessments
  for recording, transcription, disclosure and legal commitments.
- Do not carry forward legacy conformance labels or wildcard imports as
  verified conformance. Bind external versions and test mappings before use.
- Accept WM-ACT-015 as conceptual EXTEND only. Each structural node and local
  function concerns the encounter facet; generic occurrence identity, history,
  authority and conflict machinery remain external.
- Qualify incoming WM-ACT-014 containment to clinical profiles. Narrow outgoing
  WM-ACT-046 containment to optional clinical record references; neither care
  delivery nor clinical observation or diagnosis lifecycle is owned here.

## Pending verification

Independent provider review; direct source checks and hashes; version, errata
and licensing review; jurisdiction and sector applicability; executable nested
schemas, pinned bindings and adversarial mapping fixtures. No current-law,
signature-validity, clinical-compliance or runtime certification is claimed.
