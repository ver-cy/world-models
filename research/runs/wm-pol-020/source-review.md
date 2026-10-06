# WM-POL-020 source review

Research date: 2026-10-06. Codex reviewed selected official browser content.
These readings support concepts and distinctions, not the exact authored
hierarchy, question wording or field schema. All questions and operations are
local design proposals. No external provider content was admitted.

Direct HTTP was not attempted because the owner reports that the sandbox blocks
it. Therefore no direct status, redirect result, response digest or source-body
archive is measured. `source-http-checks.json` records zero attempts, not failed
requests. The coordinator can run `check_sources.py`, copied from WM-POL-017
with only the model identifier changed. Browser access is not a direct HTTP
measurement, an exhaustive reading, or a legal currency certification.

| Source | Browser reading and supported distinction | Limit |
| --- | --- | --- |
| SRC-001 | [NISTIR 7928](https://nvlpubs.nist.gov/nistpubs/ir/2013/NIST.IR.7928.pdf), sections IV-V, especially printed page 25: custody records associate items, holders, locations and events; derivatives need their own continuity. | Biological evidence guidance from 2013; no handling protocols or universal legal rules imported. |
| SRC-002 | [NIST IR 8387](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf), sections 3.1-3.2: physical devices and digital contents can be tracked separately; protected baselines and scoped comparisons matter. | Preservation guidance from 2022. Algorithm acceptance is left to a current profile. Acquisition and cryptographic implementations are not supplied. |
| SRC-003 | [Federal Rules of Evidence](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-evidence.pdf), rules 103-107, 901-902 and 1001: decisions and limited uses are contextual; illustrative aids are distinct; authentication and legal original classifications have their own rules. | Official [landing page](https://www.uscourts.gov/forms-rules/current-rules-practice-procedure/federal-rules-evidence) reports last amendment 2024. Mutable URL and selected readings do not certify applicable current law. No universal court policy inferred. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point classes and qualified derivation: attribution and derivation can be represented separately. | Recommendation 2013-04-30. Conceptual alignment, without an RDF binding or legal provenance certification. |
| SRC-005 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 and examples: timestamp syntax includes seconds and offsets. | Clock reliability, event uncertainty and precision handling are authored requirements, not consequences of syntax. |
| SRC-006 | [Regulator declaration guidance](https://www.gov.uk/government/publications/declaring-compliance-with-the-code-of-practice/declarations-of-compliance-and-non-compliance-with-the-code-of-practice-accessible), sections 2-4: scope-specific requirements and compliance declarations distinguish activities with and without accreditation requirements. | Issue 3.0, March 2026; England and Wales scope. Page says it is not under the Open Government Licence. No prescribed declaration language reproduced or certification asserted. |
| SRC-007 | [CPIA Code of Practice](https://assets.publishing.service.gov.uk/media/5f9af5e6d3bf7f1e3a29321b/Criminal-procedure-and-investigations-act-1996.pdf), sections 3-7: relevant material can support or undermine a case; retention and disclosure have distinct roles and qualifications. | Official [landing page](https://www.gov.uk/government/publications/criminal-procedure-and-investigations-act-1996-section-231-code-of-practice) identifies the 2020 revision. England and Wales criminal investigation example, not an international disclosure or retention rule. |

An older forensic code landing page encountered during discovery was marked
withdrawn. It was not admitted. The current declaration guidance was admitted
for its limited stated scope; no full code conformance claim is made.

## Boundary and supplement reconciliation

The registry has no legacy alias or existing specification reference. Its
`standalone-mm` value is a record-plane classification; this research selects
`entity` for a persistently identified item. The incoming candidate
WM-POL-009 CONTAINS WM-POL-020 link does not require case ownership of the item.
All bundles and functions were checked against that rationale: case lifecycle,
legal decisions, scientific reports and property rights remain external.

The 2026-10-06 supplement was read as an untrusted lead and remains unedited.
Its custody, origin and ruling concerns survive in qualified form. Reject or
qualify the following proposed implications:

- A hash is a scoped comparison value, not authoritative item identity.
- A custody gap is a review issue, not automatic exclusion or permission to
  invent continuity.
- Physical dimensions and temperature are conditional on material and purpose.
- Examinations do not universally require an accredited laboratory; record the
  actual applicable requirement and evidence.
- An original item can undergo an authorized examination or consumption event;
  preserve that event and derivative lineage instead of an absolute prohibition
  on every alteration.
- Custody, record stewardship and property ownership are separate. Court
  supervision or case participation is not presumed for all investigations.
- ISO/IEC 27037 and ISO 21043 were leads only; their texts were not reviewed and
  they are not admitted sources or claimed conformance targets here.

## Remaining source gate

The seven official URLs yielded browser-readable text for selected sections.
Source version and applicability checks remain incomplete. Retain independent
review, direct HTTP/body/version verification, jurisdiction/licensing/privacy
profile review and executable schema/mapping holds. Do not transform the local
publication lifecycle flag into a remote-availability or canonicality claim.
