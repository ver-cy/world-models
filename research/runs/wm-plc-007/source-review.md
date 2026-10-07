# Source review - WM-PLC-007

Reviewed 2026-10-07 by Codex. Seven primary sources from five organizations.
Five documents or register pages were retrievable through the web tool; two
official collection pages were accessible only through indexed excerpts.
This is selected claim review, not independent review, exhaustive legal research,
verification of current national instruments or a completed source gate.

Direct HTTP requests from this workspace were not attempted because the owner
reports a sandbox block. Zero HTTP responses were measured. The count of zero
HTTP 200 responses is therefore not an observed failure rate. Browser retrieval
is a separate channel and does not establish the coordinator's HTTP status.
`check_sources.py` copies the completed example byte for byte except for the
model ID. The coordinator can run it outside the sandbox; HTTP success alone
will not close substantive source or applicability holds.

## Admitted evidence and limits

| ID | Evidence inspected | Support and limit |
| --- | --- | --- |
| SRC-001 | [UNCLOS, UNTS volume 1833](https://treaties.un.org/doc/Publication/UNTS/Volume%201833/volume-1833-A-31363-English.pdf), browser PDF text; selected articles 1-17, 33, 46-58, 60, 74-84 and 121 | Supports distinctions among zone regimes, legal domains, source baselines, publicity and delimitation. Shelf rights and superjacent regimes are distinct; proclamation cannot be a universal prerequisite. The English Treaty Series publication has imperfect OCR. Current party status, national application, later instruments and disputed interpretations were not established. Original UN department HTML and PDF URLs returned browser retrieval errors; the Treaty Series URL was readable. |
| SRC-002 | [UN maritime claims collection](https://www.un.org/depts/los/LEGISLATIONANDTREATIES/claims.htm), official indexed disclaimer | Supports retaining attribution and avoiding recognition or validity inference from publication or registration. Full page open failed; no individual claim or current completeness was verified. |
| SRC-003 | [IHO S-121 register](https://registry.iho.int/productspec/view.do?category=product_ID&domainS=ALL&idx=177&product_ID=S-121&searchValue=&statusS=5), product and version information | Edition 1.0.0, version date 2019-10-29, S-100 Edition 4.0.0 dependency, exchange scope and implementation/testing qualification were visible. No portrayal is listed for that edition. Product ZIP, feature catalogue and executable mappings were not inspected. Source type is registry, not a claim that the full standard was reviewed. |
| SRC-004 | [National maritime limits guidance](https://www.nauticalcharts.noaa.gov/data/us-maritime-limits-and-boundaries.html), general information and update FAQ | National example supporting separate source chart revisions, baseline updates and qualified statutory terminology. Its coastline-change practice and differing uses of EEZ are not generalized. No current dataset was downloaded or legally certified. |
| SRC-005 | [GeoSPARQL 1.1](https://docs.ogc.org/is/22-047r1/22-047r1.html), document metadata, sections 4, 8-10 | Supports separation of features and geometry, explicit CRS, topology and serialized spatial representations. These concepts do not resolve maritime jurisdiction. No binding, geographic algorithm or conformance implementation is delivered. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation metadata, starting-point terms and revision/derivation definitions | Supports attribution, derivation and revision lineage. Provenance is not evidence of truth or legal validity. Local access, retention and review policies are proposed governance requirements, not requirements attributed to this ontology. |
| SRC-007 | [UN legislation and treaties collection introduction](https://www.un.org/depts/los/LEGISLATIONANDTREATIES/), official indexed introductory text | Supports indexing charts, coordinate lists, datum and publicity evidence. Full page open failed. Deposit applicability and actual completion must be reviewed per instance, not assumed universally. |

## Design inference

Bundles, layer allocation, candidate fields, questions, identity policy, local
operations and governance controls are proposed modeling choices inferred from
the cited distinctions and the repository contract. No source prescribes this
hierarchy. Citations indicate evidence for a concept, not external endorsement
of every local field, policy or operation. Unknown, not applicable and disputed
must remain distinguishable in downstream schemas.

## Untrusted supplement reconciliation

The 2026-10-06 supplement was read but is not an admitted source or a provider
result. Its identity, limits, datum, claim and revision leads were checked
against the sources above. The following changes are material:

- Type, state and legal instrument do not form a safe unique identifier.
- An instrument that creates the zone is not universally required; the basis
  field permits inherent-entitlement and other attributed legal assertions.
- Excluding the Airspace master does not exclude legal links to airspace.
- A point-in-zone operation is only a proposed, qualified spatial diagnostic.
- Publication and deposit do not establish recognition or legal correctness.
- No mandatory national claimant is imposed on neutral descriptive records.
- Detailed fisheries, conservation and other overlay regimes require separate
  profiles; the core model does not silently absorb their operational scope.
- S-121 alignment is versioned and qualified; S-57/S-101 conformance and a
  gazetteer binding were not admitted without further review.

## Holds

Independent external review, source/version verification, jurisdiction-specific
legal and reuse review, and executable schema/mapping/geometry conformance remain
open. Do not equate schema-valid research with legally valid boundaries.
