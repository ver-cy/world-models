# Source review - WM-LIV-002

Selected primary-source passages were read through the web retrieval tool on
2026-10-07. Seven admitted URLs returned readable documents. This is content
access evidence, not a measured direct HTTP response or independent verification.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
The coordinator can run check_sources.py outside the sandbox. Zero measured
HTTP 200 responses means no measurements, not seven failed source servers.

| Source | Selected evidence and limit |
| --- | --- |
| SRC-001 [Darwin Core](https://dwc.tdwg.org/terms/) | Organism is broader than an individual; Identification, Occurrence and MaterialEntity are distinct. Sections on behavior, vitality and determination were inspected. Living quick guide mixes normative definitions and informative examples; exact release is unpinned. |
| SRC-002 [Individual](https://phenopacket-schema.readthedocs.io/en/2.0.0/individual.html) | Version 2.0.0 gives individual and alternate identifiers, taxonomy, birth and vital status, and sample/pedigree identifier consistency. Human examples are selectively aligned, with no universal clinical schema claim. |
| SRC-003 [SSN/SOSA](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Observation, feature of interest, sample, procedure and result distinctions; phenomenon time differs from result time. Dated Recommendation selected; conformance and later updates unassessed. |
| SRC-004 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Attribution, derivation and revision support evidence traceability. They do not establish scientific truth, biological identity or authorization. Dated Recommendation selected. |
| SRC-005 [Sensitive species guidance](https://docs.gbif.org/sensitive-species-best-practices/master/en/) | Document control says version 1.0 November 2020, page build 2023-05-01. Generalization, documentation and duplicate-link risks inform local access proposals. No universal legal restriction is inferred. |
| SRC-006 [BioSample FAQ](https://www.ncbi.nlm.nih.gov/biosample/docs/submission/faq/) | Describes source material and basic validation. Accession validity does not establish donor identity or biological singularity. Living page is unpinned. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | July 2002 timestamp syntax informs known instants. This model's partial-date and interval rules are separate local design. Redirect observed to /info/rfc3339/; direct redirect/status and subsequent updates remain unchecked. |

The hierarchy, questions, candidate data groups, local functions and service
rules are design proposals informed by these distinctions. They are not a
transcription of requirements or an implementation certified by any source.
Exact versions, licensing/application fit and claim-level independent review
remain open. An attempted Phenopacket biosample page returned a retrieval error
and was not admitted; the successfully read Individual and BioSample FAQ pages
support the limited sample bindings used here.

The 2026-10-06 supplement was read as an untrusted lead. Identity, determination,
life history and samples were checked against the above sources. Its automatic
microbial-isolate example is narrowed because a culture can represent a group.
Its ISO radio-tag and trade-permit claims were not independently verified and
are not admitted as normative requirements. Generic external authorization
references remain policy-level proposed fields. No supplement content was edited.
