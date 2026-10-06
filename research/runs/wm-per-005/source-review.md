# Source review and limitations

Model: WM-PER-005. Review date: 2026-10-06. Reviewer: Codex.
Eight admitted primary-source documents were accessible through the web tool.
Review covered selected relevant passages, not an exhaustive reading of every
document. Direct HTTP checks were not attempted because the owner identified
the sandbox restriction. There are zero measured direct HTTP responses, not
eight failed source URLs. Browser access is not a direct HTTP status or byte
digest measurement. The coordinator can run check_sources.py outside the sandbox.

| Source | Selected support | Qualification |
|---|---|---|
| SRC-001 | [GSIM 2.0](https://unece.github.io/GSIM-2.0/), Population, Unit, Unit Type, Universe and Represented Variable entries. Population scope includes characteristics, geography and reference period. | GSIM also covers objects and events. Restricting this model to human collectives and defining local revision records are authored choices. Version 2.0 identified; deployment content digest not measured. |
| SRC-002 | [ORG](https://www.w3.org/TR/vocab-org/), sections 2.1, 2.2, 5.2 and 5.3. Organization is broader than formal legal organization; membership can carry a role and interval. | Does not establish universal cohort agency, representation authority or legal personality. Alignment requires an applicable organization profile. |
| SRC-003 | [Census recommendations chapter 21](https://w3.unece.org/recs2030census/webpage24.html), paragraphs 1334-1346 and 1362-1366. Selected evidence addresses sensitivity, self-identification, withheld answers, dynamic categories and multiple responses. | Census context and local applicability matter. No universal legal rule inferred. Exact release date and immutable edition pin remain unresolved. |
| SRC-004 | [Data Cube](https://www.w3.org/TR/vocab-data-cube/), sections 5 and 6. Dataset, observation, dimensions, units, status attributes and slices have distinct meanings. | A slice is a data organization construct, not collective identity. Candidate mappings are not tested conformance. |
| SRC-005 | [NIST SP 800-188](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-188.pdf), September 2023 cover, abstract, selected risk and disclosure-review passages in section 3, and small-count treatment passages in section 4. The document discusses recipient/sharing models, review governance, group harm and varied controls. | Proposed assessment questions do not implement or certify a privacy algorithm. No universal safe threshold or legal applicability is claimed. Repeated-release risks require a profile-specific assessment. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point and expanded terms, including the revision examples. Entity, activity, agent, derivation and attribution distinguish an assertion from its generation. | Provenance does not prove truth or grant permission. Local record rules are authored governance. |
| SRC-007 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), concepts, schemes, labels and mapping properties, especially sections 4 and 10. | A category concept is distinct from its instances. Concept alignment does not prove two populations have identical membership. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 timestamp grammar. | Syntax does not determine reference periods, precision, lifecycle or event validity. The model carries those separately. |

Failed discovery leads were not admitted as additional evidence: the UNECE
GSIM landing page, its User Guide PDF and the earlier Statswiki population page
could not be retrieved in full through the web tool. The accessible official
GSIM 2.0 specification supplies the admitted support. Two OHCHR PDF leads had
indexed excerpts but full retrieval failed; neither is an admitted source.
The accessible census chapter supplies the selected sensitive-data guidance.

The hierarchy, questions, candidate fields and local functions are proposed
model design informed by these concepts, not quotations or normative source
requirements. Direct source hashes, licenses, current revisions and operational
profile applicability remain verification tasks. No external reviewer has
independently confirmed this source-to-claim mapping.

# Legacy and supplement reconciliation

Inputs read: models/people-groups/H3-population-group-and-community.md and
card-supplements/world-h3-population-group-and-community.json. The latter is
dated 2026-10-06, explicitly unreviewed, and says no new sources were read.
Neither input was edited or admitted as primary evidence.

- Retain H3's group, membership, cohort and optional addressability concerns,
  with stable root identity and separately versioned definitions and snapshots.
- Qualify the claim that a group is outside Organization: ORG includes informal
  organization. Keep organizational operations and legal status external.
- Replace universal voluntary membership/visibility language with assertion
  types, applicable authority, individual preferences and restricted views.
- Replace guaranteed-safe aggregate output and minimum-size-only release
  language with recipient-specific disclosure assessment and visible limits.
- Reject snapshot identity by date alone; multiple revisions can share a date.
- Make spokesperson and channel optional. Stewardship alone grants neither
  representative authority nor member consent. No contact action is proposed.
- Replace automatic formalization into an organization with a qualified
  continuity reference and no automatic identity merge.
- Treat norm links as optional attributed claims, not unanimous endorsement.
- Do not carry legacy conformance labels or wildcard imports into assurance.
- The relation ledger contains no WM-PER-005 edges. Proposed sibling references
  use registry-confirmed IDs but still need pinned boundary/version review.

The five facets are covered as follows: identity/profile; descriptive properties
and measures; recognition through attributed evidence; proposed record operations
with preconditions and refusal outcomes; context, governance and provenance.
Physical mass and shape are not intrinsic group properties. Geographic boundary
references and measured aggregate quantities are separately qualified.
