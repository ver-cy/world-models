# Source review for WM-BLT-002

Reviewed 2026-10-06 by Codex. Sources support selected concepts; the hierarchy,
questions, governance rules and proposed functions are authored design choices.
No standard is claimed to mandate this model or certify its implementations.

| Source | Reading and support | Limits |
|---|---|---|
| SRC-001 [IfcSpace](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcSpace.htm) | Browser returned the official IFC 4.3.2.0 document. Reviewed semantic definition, identity, decomposition and placement attributes. Supports bounded spaces, partial spaces and qualified representations. | The interior-only scope and persistent identity policy are authored. IFC exchange identity is not automatically the authoritative operational master. |
| SRC-002 [IfcRelSpaceBoundary](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelSpaceBoundary.htm) | Browser returned the document. Reviewed physical/virtual delimiters, optional geometry, local placement and domain-dependent boundary levels. | No legal cadastral equivalence or mandatory wall enclosure; no thermal model implementation. |
| SRC-003 [Space quantities](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/Qto_SpaceBaseQuantities.htm) | Browser returned the complete short quantity page. Reviewed gross/net area and volume, perimeter and conditional height definitions. | No claim these definitions equal local taxable, rentable or property measurement standards. |
| SRC-004 [Space properties](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/Pset_SpaceCommon.htm) | Browser returned the complete short page. Reviewed planned quantities, classification references and design accessibility properties. | Design labels do not certify current accessibility, permission, safe passage or legal use. |
| SRC-005 [IndoorGML overview](https://www.ogc.org/standards/indoorgml/) | Browser returned official overview and version catalogue; selected overview and downloads reviewed. Navigation is a distinct modelling purpose. | 2.0 Part 1 detailed HTML retrieval failed with content-too-large error (24839369 bytes reported by browser); 1.1 detailed HTML retrieval returned an internal fetch error. Neither is admitted as a fully read normative source. Only overview-level alignment is claimed. |
| SRC-006 [SSN 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Browser returned the pinned Recommendation. Reviewed observation, feature, property, procedure and phenomenon/result time concepts. | The 2017 edition is deliberately pinned; no latest-edition claim and no sensor runtime implementation. |
| SRC-007 [PROV-O](https://www.w3.org/TR/prov-o/) | Browser returned the Recommendation. Reviewed attribution, derivation, revision and generation/invalidation concepts. | Provenance is neither proof nor legal authority. Spatial identity continuity and role/access policy are authored requirements. |
| SRC-008 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) | Browser returned the RFC. Reviewed timestamp grammar and examples with seconds and offsets. | Unknown endpoints and date-only precision are local profile choices; do not manufacture precise instants. |

Browser content retrieval and selected reading are separate from direct network
measurement. Under the owner-reported sandbox restriction, no direct HTTP
requests were attempted, no status codes measured and no response hashes
recorded. `source-http-checks.json` uses null for the HTTP 200 count rather than
pretending that zero successful responses were measured. `check_sources.py`
matches the WM-POL-017 checker byte for byte after model ID substitution and is
ready for the coordinator outside the sandbox. HTTP success alone will not
close version, licensing, applicability or claim-support review.

All eight entries are primary sources from four organizations. Four are pages
of one IFC release and two are from one standards organization; these are not
eight independent expert reviews. The minimum diversity gate is satisfied,
while model-specific spatial content remains concentrated in IFC.

## Legacy and supplement reconciliation

The registry has legacy alias U2. The legacy specification and the unreviewed
2026-10-06 supplement were read as leads and remain unchanged. Their attribution
does not count as an external provider pass for this run.

- Retain interior units, virtual/declared boundaries, shared spaces, qualified
  use, measurement context and succession as independently reasoned concepts.
- Replace building-plus-unit-number identity with issuer-qualified persistent
  identity. Address, label and geometry matching remain evidence only.
- Separate shared spatial use from scheme membership and legal shares. Keep
  quota calculations, tenancy, title and parcel legal-space masters external.
- Reject universal non-overlapping occupancy spells; simultaneous occupants
  and uncertain presence are representable through external assertions.
- Replace universal owner-plus-consent disclosure with a requirement to verify
  the applicable policy basis, purpose and recipient. No jurisdictional legal
  conclusion is asserted by this draft.
- Do not automatically publish plans or treat aggregates as anonymous. Assess
  layout sensitivity and inference risk in the adopting disclosure profile.
- Do not inherit wildcard imports or the legacy conformance claim. LADM and
  property measurement standards are deferred leads, not admitted evidence.
- The ledger's self-type CONTAINS becomes CHILD in the research schema, with
  distinct instance IDs and effective-dated acyclic decomposition. Building,
  place and physical-item masters retain the ownership stated in the ledger.

Open holds: independent external review, direct source/version verification,
qualified adopting legal/measurement/access profiles, and executable schemas,
mappings, geometry checks and adversarial instance fixtures.
