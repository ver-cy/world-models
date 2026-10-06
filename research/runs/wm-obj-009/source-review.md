# WM-OBJ-009 source review

Reviewed 2026-10-07 by Codex. Source IDs correspond to codex.result.json.
Browser retrieval and indexed excerpts are evidence access, not direct HTTP
status measurements or proof of current normative applicability. No direct
HTTP requests were attempted under the owner-reported sandbox restriction.
The coordinator can run check_sources.py outside the sandbox. Its method is
the WM-POL-017 checker with only the model ID changed.

| Source | Access and selected support | Limits |
| --- | --- | --- |
| SRC-001 | [GS1 GRAI glossary](https://ref.gs1.org/glossary/grai) opened as HTML. The definition identifies a returnable asset key with an optional serial number. | Undated, mutable glossary. Supports identifier scope, not allocation certification or a universal mandate to use GRAI. |
| SRC-002 | [EPCIS](https://ref.gs1.org/standards/epcis/2.0.1/) opened as a 229-page PDF. Selected sections 7.3.6.4 and 7.4, aggregation semantics and error declaration fields were reviewed. | URL says 2.0.1; document cover and summary say Release 2.0, June 2022. Exact patch provenance unresolved. Event mapping is conceptual and does not establish custody truth or title. |
| SRC-003 | [UNECE Recommendation 21](https://unece.org/fileadmin/DAM/cefact/recommendations/rec21/rec21rev1_ecetrd195e.pdf) was available through an official indexed excerpt containing definitions and scope. | Direct browser open returned an internal retrieval error. The full document and current code list were not inspected. Only the distinction between packaging, package and package type is admitted; no individual codes. |
| SRC-004 | [Regulation (EU) 2025/40](https://eur-lex.europa.eu/eli/reg/2025/40/oj/eng) opened as HTML. Selected Article 11 and Annex VI governance, loop definitions and reconditioning sections were reviewed. | Original act only. Consolidated amendments, application dates, exceptions, delegated acts and sector/national implementation remain unverified. EU example only. |
| SRC-005 | [Package and Product Measurement Standard](https://ref.gs1.org/standards/ppm/) opened as a 78-page PDF labeled Release 3.3, August 2026. Selected sections 1 and 3 and tolerance section headings were reviewed. | Current URL is mutable; immutable version pin needed. Does not certify load or stacking limits. The older website current-standard page failed to open and is not the admitted URL. |
| SRC-006 | [Food-contact framework](https://eur-lex.europa.eu/eli/reg/2004/1935/2021-03-27/eng/pdf) opened as an 18-page consolidated PDF dated 27 March 2021. Articles 16-17 reviewed for conditional declarations and traceability. | No claim that this is the latest consolidation or that a declaration alone approves any material or intended use. Specific measures remain separate. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/) opened as HTML. Section 3.1 and attribution/derivation terms reviewed. | Conceptual evidence alignment only. It does not supply access-control, retention, legal validity or artifact identity policy. Those are explicit local design proposals. |

Seven primary references from four issuing organizations are admitted, with
six successful browser document openings and one indexed-excerpt-only source.
Selected sections were inspected, not every page of each standard or act.
The sources motivate concepts; the question hierarchy, candidate fields,
functions and service rules are original proposed modeling decisions.
No source text is copied into the research result. No source is credited to a
waived provider. Independent source/version verification remains a hold.

Supplement reconciliation: its broad packaging scope was retained as a lead
and checked against SRC-001 through SRC-006. Its universal GRAI statement was
qualified; its fixed pool-ownership implication was rejected because open-loop
ownership changes are representable under SRC-004. Packed-product GTIN cannot
automatically stand for the packaging type. ISO pallet and dangerous-goods
operational specifications were not verified or admitted. Claims about lower
environmental impact were not accepted without a separate assessment method.
