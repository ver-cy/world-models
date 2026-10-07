# Source review for WM-EAR-004

Reviewed 2026-10-07 by Codex. This is source-grounded local authoring, not independent provider review. Claude and Grok were skipped under the explicit owner override and existing provider policy. The supplement is not admitted as a Claude research pass.

The eight-source catalogue has seven distinct documents plus a separate official UNFC publication description. Primary origin does not establish complete access, current applicability or conformance. All structural nodes cite supporting concepts; the hierarchy, questions, candidate field groups and local operations are authored design proposals. Sources do not prescribe this entire model or its governance policies.

| ID | Evidence accessed | Admitted support and limit |
|---|---|---|
| SRC-001 | [GeoSciML 4.1 document](https://docs.ogc.org/is/16-008/16-008.html), indexed sections 5 and 8; [official overview](https://www.ogc.org/standards/geosciml/) opened | Feature versus representation, units, structures, boreholes, intervals and specimens. Full HTML fetches for both 16-008 and 16-008r1 failed. Indexed content supports selected concepts only; the exact normative revision and encoding tests remain held. |
| SRC-002 | [EarthResourceML MineralOccurrence package](https://earthresourceml.org/earthresourceml/2.0/doc/ERML_HTML_Documentation/EARoot/EA4.htm) and [release overview](https://earthresourceml.org/) opened | Mineral occurrences can be represented separately from mining; commodity and host context are supported. Release overview identifies 2.0, October 2013, and GeoSciML 3.2 dependency. No detailed class cardinality or 4.1 compatibility claim is admitted. |
| SRC-003 | [Official UNFC training](https://unece.org/sites/default/files/2024-07/SP%20Trainings%202%20July%202024.pdf), indexed slide 26 | Project context and distinct E, F and G criteria. Full fetch returned 403 through the browsing tool. This training is explanatory, not an independently verified normative category table. |
| SRC-004 | [CRIRSCO June 2024 template](https://crirsco.com/wp-content/uploads/woocommerce_uploads/2024/06/CRIRSCO_International_Reporting_Template_June2024_Update_Approved_for_Release_20240627-dl8515.pdf), 79-page PDF text opened | Selected sections 4-8 and Table 1: distinguish targets/results, resources and reserves; qualify quantities, assessments and conversion conditions. Sections 4.5-4.7 and 7.17 were specifically located. Full text was available but this is a selected-section review, not a line-by-line compliance audit. |
| SRC-005 | [USGS GeMS publication](https://pubs.usgs.gov/publication/tm11B10), official indexed abstract | A geologic-map publication schema exists in the 2020 Techniques and Methods 11-B10 publication. Full publication/PDF fetches failed; the standards landing page returned 403. Used only as a candidate export profile. No field-level GeMS assertion or implementation admitted. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/) opened; selected derivation and revision sections located | Attribution and lineage concepts. They do not prove scientific truth, professional qualifications, legal ownership or perpetual retention obligations. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) opened; section 5.6 located | Timestamp syntax. Geological age ranges and reporting dates remain separately typed. |
| SRC-008 | [UNFC 2019 publication description](https://unece.org/sustainable-energy/publications/united-nations-framework-classification-resources-update-2019-ece), official indexed excerpt | General multi-resource framework scope only. Direct browser page and linked UNFC 2019 PDF retrieval failed. No complete category definitions or versioned bridge is claimed. |

Browsing tool access or indexed excerpts are not direct HTTP measurements from this sandbox. No direct HTTP attempts were made because the owner explicitly states this route is blocked. The measured HTTP 200 count is zero; eight URLs remain unchecked by the local HTTP script. `check_sources.py` is the WM-POL-017 checker with only its model identifier changed. The coordinator may run it outside the sandbox; it records status, redirects and hashes without saving source bodies. HTTP success alone cannot close the substantive/version review hold.

No source bodies or long quotations are reproduced. The sources support limited concepts. Specific answer shapes, uncertainty checks, access refusals, retention controls and function preconditions are proposed implementation requirements, not assertions that a source mandates them.

## Boundary and legacy reconciliation

The registry row at sequence 377 has legacy alias P5 and no matching rows in the relation file. Its `standalone-mm` value is a registry record-plane classification, not a valid subject-kind enum. This draft uses `aggregate` for a bounded, versioned evidence dossier containing independently identified features and estimates. It is not one physical deposit, a mine, a reserve declaration or the whole planet.

The P5 file and `card-supplements/world-p5-subsurface-and-mineral-resource.json` were read as non-authoritative inputs and their digests are in `input-context.json`. The supplement declares itself unreviewed and says it read no new sources. Its provider attribution is not transferred to this run.

- Keep the legacy distinction between geological evidence and a method-qualified estimate, supported by the reviewed feature and reporting concepts.
- Retain geology, structure, borehole and sample concepts but allow non-borehole sampling origins, plural or uncertain hosts, multiple mapped representations and explicit analytical qualifiers.
- Reject a universal `reserveEstimate` label. Preserve occurrence, exploration target, resource and reserve distinctions under a named profile.
- Do not carry forward blanket conformance claims, wildcard imports or implied interchangeability of UNFC and CRIRSCO.
- Legacy wells, workings, tenements, voids and storage remain referenced context. Petroleum, geothermal, groundwater-resource, anthropogenic-resource and storage assessment profiles are explicitly deferred, not declared migrated or complete.
- Legacy aliases can map to multiple current models. Candidate neighbor links distinguish stewardship, rights, permits, substance and valuation rather than resolving by alias alone. All links remain optional and need version/interface review.
- Summary creation cannot add resources to reserves or assume unlike domains, dates or categories are additive. Recording an estimate does not sign it off.

## Acceptance design

Repository research validation checks shape, reference resolution, identifier uniqueness and coverage. It does not test physical instance semantics. Future profile fixtures must cover a deviated borehole, outcrop sample, censored assay, multiple hosts, conflicting age interpretations, unknown coordinate frame, revised estimate, incompatible categories, overlapping domains, expired-but-restricted embargo, mapping loss and retention hold. Functions are proposed local operations and not executable implementations.

Independent review, complete source/version review, adopting jurisdiction/profile review, broader legacy profile coverage and executable conformance remain visible holds.
