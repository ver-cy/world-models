# Source review for WM-PLC-005

Reviewed by Codex on 2026-10-07. This is a selected-concept review, not an
independent source audit or a full conformance assessment. Sources support
concepts; the hierarchy, candidate questions, service rules and operations are
authored proposals. No numeric urban threshold or jurisdictional legal rule is
made executable. All six source records carry explicit access limitations.

| ID | Primary evidence and selected support | Access and limits |
| --- | --- | --- |
| SRC-001 | [OECD publication](https://www.oecd.org/en/publications/applying-the-degree-of-urbanisation_4bc1c502-en.html), 28 April 2021, abstract: international urban-rural classification complements national definitions. Supports identity/classification separation. | Browser page readable; abstract and bibliographic metadata reviewed. Full manual algorithms and thresholds not reviewed or admitted as executable rules. |
| SRC-002 | [OGC CityGML 3.0 conceptual model](https://docs.ogc.org/is/20-010/20-010.html), OGC 20-010, overview clause 6 and structural overview 7.1: city objects, semantic and spatial representations and levels of detail. Supports separate asset references and representation context. | Official indexed excerpts available; HTML and PDF open attempts returned tool internal errors. No complete document access, encoding conformance or detailed normative requirement claim. |
| SRC-003 | [SDG 11.3.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-11-03-01.pdf), updated 2025-04-23, definitions on pages 1-2 and limitations on page 6: analysis geography, land/population components and zero or negative growth interpretation. | Browser exposed 14-page PDF text; selected definitions and limitations reviewed. No indicator implementation or certification. |
| SRC-004 | [GHSL Data Package 2023](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC133256/JRC133256_01.pdf), JRC133256, DOI 10.2760/098587, sections 1.3 and 2.1: release, epoch and spatial support; intermediate and future values can use interpolation/extrapolation. | Browser exposed 95-page PDF text; selected versioning and built-up-surface passages reviewed. Dataset bytes, all quality annexes and current release status not verified. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, starting-point terms and qualified derivation: source entities, generating activities and attribution. | Browser text readable; selected terms reviewed. Proposed lineage records do not constitute an implemented ontology binding or proof of truth. |
| SRC-006 | [UNSD Principle 6 explanation](https://unstats.un.org/unsd/goodprac/bpaboutpr.asp?RecId=6), confidentiality section: statistical input confidentiality, secure handling and avoidance of identifiable outputs. | Browser text readable; page publication date unspecified. No jurisdiction-specific confidentiality, retention or disclosure threshold inferred. |

Five admitted source documents were browser-readable, with review limited to
the sections above. One admitted source is supported only by selected official
indexed excerpts. Browser content availability is not a measured direct HTTP
status, a completeness claim or confirmation that a version remains current.
The GHSL release landing page was also used as a navigation cross-check; it is
not counted as an additional independent source.

Direct HTTP was not attempted under the explicit owner-reported sandbox block.
There are zero attempts and zero measured HTTP 200 responses, not six measured
failures. The status is unmeasured. check_sources.py preserves the WM-POL-017
checker implementation with only the model ID changed for coordinator use.
HTTP success, if obtained later, still needs content, version and claim review.

Before operational use, the coordinator or qualified reviewer must verify full
documents, current versions, licenses, adopting profiles, source-level method
coverage and mapping fidelity. Independent external review is a separate hold.
