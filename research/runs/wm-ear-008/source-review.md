# WM-EAR-008 source review

Reviewed by Codex on 2026-10-07 through the web research tool. Nine admitted
primary documents were retrieved as readable browser text. Review was restricted
to the sections listed below; this is not an exhaustive document review or an
independent verification. No direct HTTP request was attempted because the owner
reports sandbox blocking. HTTP status, redirect chain and response-body digest
are unmeasured. The zero HTTP 200 counter means zero measurements, not nine failures.

| Source | Selected evidence and disposition |
| --- | --- |
| SRC-001 [Darwin Core terms](https://dwc.tdwg.org/terms/) | Occurrence, occurrenceID, Identification, eventDate and record-level terms. Current wording separates occurrence from organism and material entity. The event kind is adopted with separate digital-record identity. Partial dates and intervals remain representable. Living vocabulary release pin remains unresolved. |
| SRC-002 [Survey guide](https://docs.gbif.org/guide-publishing-survey-data/en/) | Sections on event structure, survey scope and reporting absences. Version v1.0.2, 2025-09-24 displayed. Scope and completeness qualify non-detection interpretation; missing records alone cannot support absence. Local inference provenance is a proposed design safeguard. |
| SRC-003 [Sensitive species guide](https://docs.gbif.org/sensitive-species-best-practices/master/en/) | Generalization and sections 5-5.1 on record-level documentation and access constraints. Document control says 1.0, November 2020; build says HEAD detached, 2023-05-01. A generalized view must state its limitations. Local role, expiry and indirect-leakage checks are proposed policy rules. |
| SRC-004 [Georeferencing guide](https://docs.gbif.org/georeferencing-best-practices/1.0/en/) | Sections 3.4 and coordinate precision, uncertainty and datum discussion. The URL says 1.0, but displayed header says v1.1.2 with an unresolved date placeholder. Content supports separating precision from uncertainty; a stable release and body hash are still required. |
| SRC-005 [DNA-derived data guide](https://docs.gbif.org/publishing-dna-derived-data/en/) | Version 1.4.0, 2026-09-16 displayed. Selected material-sample mappings, replicate/control discussion, read quantities and occurrence-core tables. Preserve derivation and inference limits. Recommendations for possible vocabulary additions are not treated as ratified term values. No legal interpretation of digital sequence obligations is admitted. |
| SRC-006 [Darwin Core text guide](https://dwc.tdwg.org/text/) | Version 2023-09-13 displayed. Introduction and core-extension relationship rules support explicit key and cardinality mappings. The research hierarchy is format-neutral; no working archive or conformance claim is supplied. |
| SRC-007 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Dated Recommendation; selected entity/activity attribution and revision relationship sections. Supports lineage alignment, not the proposed retention duration, role policy or scientific acceptance decision. |
| SRC-008 [OBIS Darwin Core manual](https://manual.obis.org/darwin_core.html) | Marine profile required fields, identification qualifiers, occurrence identifiers, basis categories and measurement guidance. Living page has no pinned release. Its record-oriented occurrenceID wording differs from current term-guide subject wording; local model explicitly separates subject and record identity and requires mapping review. |
| SRC-009 [Occurrence clustering](https://techdocs.gbif.org/en/data-processing/clustering-occurrences) | Candidate generation, assertion comparisons and linkage limitations. Similarity and linkage are review evidence, not authority to merge. Current implementation details are not copied as a required local algorithm. |

The obsolete or guessed DNA guide paths ending in `/1.3/en/` and `/latest/en/`
returned browser errors. Search located the readable `/en/` document. The initial
`obis.org/manual/darwincore/` path also failed; the admitted manual.obis.org URL
was readable. Failed discovery URLs are not admitted sources.

Source references ground domain distinctions. Hierarchy, candidate field groups,
questions, local CRUD, roles and functions are original proposed model design,
not requirements claimed to be mandated by these sources. Four organizations
are represented: TDWG, GBIF Secretariat, W3C and OBIS/IOC-UNESCO. Normative
status is not assigned to implementation guidance.

The coordinator checker uses the WM-POL-017 implementation with only model ID
substitution. A later successful HTTP response will establish transport access,
not substantive correctness, version currency or permission to use data.
