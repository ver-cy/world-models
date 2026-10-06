# Source review for WM-MAT-005

Reviewed 2026-10-07 by Codex. Eight primary source entries from six named
organizations; the two NCI entries are one institutional evidence family and
the W3C sources are another. SSN is a joint standards effort. Source diversity
does not imply independent research-provider review.

All admitted URLs yielded browser-readable content. This is selected passage
review, not whole-document verification. Direct HTTP was not attempted under
the owner-reported sandbox restriction. No HTTP status was measured. The
coordinator checker is copied from WM-POL-017 with only the model ID changed.
The source/version hold remains open until an external check and substantive
version/applicability review. HTTP 200 alone cannot close that hold.

| Source | Selected evidence and application | Limits |
| --- | --- | --- |
| SRC-001 [FHIR R5 Specimen](https://hl7.org/fhir/R5/specimen.html) | Resource structure: specimen, accession, subject, parent, combined, collection, processing, container, condition and quantities. Supports typed bindings and the separation of physical material from analytical requests. | R5 alignment only. No clinical workflow or universal field cardinality is imported. |
| SRC-002 [SSN/SOSA 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Sections 4.5-4.7 and 5.2 distinguish sampled feature, sample, sampling, observation and typed sample relationships. | Physical subset only. A sample's intended representativeness is not proven representativeness. Ontology constraints and multi-parent pooling need an explicit mapping profile. |
| SRC-003 [OGC OMS overview](https://www.ogc.org/standards/om/) | Official overview distinguishes material, spatial and statistical samples and the observation model. | Full 20-082r4 HTML fetch failed with a content-size limit. Only the overview is admitted, not unseen normative clauses. |
| SRC-004 [IGSN registration guidance](https://support.datacite.org/docs/igsn-id-registration-guide) | Optional physical sample identifiers use DOI infrastructure and associated metadata. | Undated live guidance; revision not pinned. No registration was attempted. Identifier resolution does not certify sample existence. |
| SRC-005 [BioSample FAQ](https://www.ncbi.nlm.nih.gov/biosample/docs/submission/faq/) | Descriptive sample records, package attributes, explicit missing values, replicate distinctions and links to derived data. | Live revision unpinned. Submission rules are repository-specific; no accuracy or fitness guarantee follows from validation. |
| SRC-006 [NCI fourth edition](https://dctd.cancer.gov/data-tools-biospecimens/biospecimens-biobanks/resources/best-practices/biospecimen-resources/appendices/2026-4th-edition-best-practices.pdf) | January 2026. Selected text: A scope; B.12 disposition; C.2.8 condition deviations; C.2.10 custody handoffs; C.6.2 distinct derivatives, identifiers, quantities, location and record changes. | Voluntary human research guidance. Used as scoped evidence for generic design proposals, without adopting operational parameters or universal legal rules. PDF text extraction was read; no visual or full-document completeness claim. |
| SRC-007 [PROV-O](https://www.w3.org/TR/prov-o/) | Sections 3.1-3.3 distinguish entities, activities, agents, derivation and record revisions. | Provenance vocabularies do not prove authenticity, truth, authorization or byte-level integrity. |
| SRC-008 [NCI governance overview](https://dctd.cancer.gov/data-tools-biospecimens/biospecimens-biobanks/resources/best-practices/biospecimen-resources/ethical-legal) | Roles, permitted use, privacy, access and externally governed restrictions. | US human research scope; applicability elsewhere requires qualified review. Not an independent family from SRC-006. |

## Evidence versus proposed design

The sources support subject distinctions and coverage concerns. Bundle names,
question groups, candidate answer objects, artifact design, revision safeguards
and the six proposed local operations are this draft's design choices. Source
references do not mean that a standard prescribes this hierarchy or implements
these functions. No source endorses this model.

## Supplement reconciliation

The 2026-10-06 supplement was read as an unreviewed lead and was not edited.
Its physical-material boundary, derivative identity, container distinction,
condition, use restrictions and disposal concerns are independently supported
by the admitted evidence above. Its proposed identifiers and hierarchy were
not imported as a reviewed provider result.

The claim that custody decides whether results can be trusted or used as
evidence is rejected as too strong. The model retains gaps and qualifications.
Fixed units, universal time limits and automatic acceptance rules are not
admitted. ISO 17025, ISO 15189 and ISO 20387 are unverified leads, with no
clause-level conformance assertion. Clinical linkage remains externally owned.

## Registry and relationship reconciliation

The registry's standalone-mm value is a record-plane classification; the
subject kind is entity. There is no legacy_alias or existing_spec_ref.
The only ledger edge is incoming WM-ACT-036 REFERENCE WM-MAT-005. It neither
requires a study for every sample nor gives this model study responsibilities.
All 12 findings and six functions preserve that distinction. The lot, analysis
and clinical neighbors were checked against their registry names and purposes.
Additional composition links are optional proposed bindings, not registry edits.

Direct checks, live revision pins, industrial/environmental/forensic profiles,
licensed standards and executable mappings remain deferred. The public draft
contains only model instructions and no actual specimen or participant data.
