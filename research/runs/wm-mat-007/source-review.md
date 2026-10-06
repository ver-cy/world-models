# WM-MAT-007 source review

Reviewed by Codex on 2026-10-07 through the web tool. This is selected-content
review, not independent review or completed source verification. No direct HTTP
request was attempted because the owner reports those requests are blocked in
the sandbox. No direct response status or response-body digest was measured.
The coordinator can run check_sources.py outside the sandbox. It is the
WM-POL-017 checker with only the model ID changed.

| ID | Selected evidence and exact URL | Review limit |
| --- | --- | --- |
| SRC-001 | [ISO/IEC 17025 catalogue](https://www.iso.org/standard/66912.html): public scope, edition and competence context. | Catalogue accessible. Full normative text not read; no clause-level compliance claim. |
| SRC-002 | [NIST traceability policy](https://www.nist.gov/calibrations/traceability): policy items 1, 3 and 5 and note on competing meanings of traceability. | Page accessible, displays update 2024-06-17. Supports result-specific evidence and fitness limits, not certification of this design. |
| SRC-003 | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.html): boundaries, resource fields and obs-6. | R4 4.0.1 selected fields inspected. Clinical alignment only; no latest-version or executable conformance claim. |
| SRC-004 | [FHIR R4 Specimen](https://hl7.org/fhir/R4/specimen.html): identity, accession, parent, subject, collection, received time and processing fields. | Selected fields inspected. Does not establish a complete custody or consent system. |
| SRC-005 | [FHIR R4 DiagnosticReport](https://hl7.org/fhir/R4/diagnosticreport.html): report identifier, status, result links, performer, effective time, issue time and presented form. | Selected fields inspected. Status code details and sector-specific mappings need profile review. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/): entity/activity/agent relationships and wasRevisionOf. | 2013-04-30 recommendation; conceptual attribution and revision support only. |
| SRC-007 | [Eurachem method guide](https://eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf): third edition 2025; foreword and selected sections 3, 4.7, 5, 7 and 9. | Parsed PDF accessible at the non-www URL; www PDF request returned a web-tool 429. Guide explicitly focuses on quantitative methods. Body numbering for field testing and receipt differs from the contents listing; cite headings and page context. No exhaustive guide review. |
| SRC-008 | [WHO training toolkit](https://extranet.who.int/hslp/content/LQMS-training-toolkit): summaries of modules 5, 6, 14, 16, 17 and 18. | Landing page accessible. Module files and full handbook not read. Module revision dates unpinned; this is not current medical laboratory accreditation guidance. |

The eight admitted URLs returned readable content through the web tool, with
review limited as above. That is not eight measured direct HTTP 200 responses.
The source-verification queue remains unverified until coordinator checks and
substantive version/applicability review occur.

The WHO handbook landing page was accessible but its download returned a
web-tool 403 and an alternate URL timed out. BIPM VIM pages/PDF were explored
but returned tool errors. Neither the handbook nor VIM is an admitted source.
The Eurachem landing page confirmed the guide edition; the PDF itself supplies
the admitted evidence. No secondary search result is used as sole support.

The hierarchy, local operations and service rules are design proposals inferred
from these sources and the repository contract. Sources support the underlying
distinctions; they do not mandate the proposed bundle names, cardinalities,
authorization model or storage. Candidate data elements are not nested instance
schemas. Operational thresholds and scientific methods must be provided by
qualified adopting profiles.

## Supplement reconciliation

The 2026-10-06 supplement was explicitly unreviewed and said no new sources
were read. Its method/run/result split was used only as an initial lead.
Admitted distinctions were checked against the sources above. Its unconditional
numeric value, unit and uncertainty framing is narrowed for qualitative and
missing results. Method validation, accreditation and result authorization are
separated. Accession plus test code is not guaranteed to identify a test
instance. Field location alone does not exclude laboratory-governed testing.
Human authority is an adoption policy, not a universal ban on qualified
automation inferred from a source. No supplement author is attributed as a
research provider and the supplement is unchanged.

## Boundary reconciliation

The registry has no legacy alias. Its standalone-mm value is a registry-plane
classification, not an allowed research subject kind. Entity is proposed for
the persistent test instance. A test is not a subtype of its WM-MAT-005 sample
parent: that parent is interpreted as contextual placement. The incoming
WM-LIV-023 candidate REFERENCE is preserved. Proposed reciprocal bindings do
not change the registry. Every finding and function was checked against these
boundaries: custody, specimen disposal, method studies, instrument operations,
shared run management and downstream decisions remain external.
