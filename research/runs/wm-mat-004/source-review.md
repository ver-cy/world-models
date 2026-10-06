# WM-MAT-004 source review

Reviewed 2026-10-07 using browser search and document text retrieval. This is
Codex claim-support review, not independent review, a direct HTTP test, or a
complete standards-conformance assessment. Seven admitted source documents were
available as browser text. Only selected sections were assessed. No source
body is copied into the package. The proposed hierarchy, questions, candidate
fields and service rules are authored design inferences, not source mandates.

| Source | Selected evidence and link | Limits |
| --- | --- | --- |
| SRC-001 | [EPCIS](https://ref.gs1.org/standards/epcis/2.0.1/), sections 7.3-7.4, especially 7.4.5: qualified event and quantity links, aggregation distinct from transformation, possible input contribution, correction references. | URL contains 2.0.1; retrieved 229-page PDF labels itself Release 2.0, June 2022. Version reconciliation required. No exact allocation or mapping conformance inferred. |
| SRC-002 | [EPCIS/CBV guideline](https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/), March 2023, sections 3.2 and 5.5: product-plus-lot versus serial identity and logistics unit identity, transformation examples. | Examples support distinctions, not mandatory identifier adoption or exhaustive supply-chain coverage. |
| SRC-003 | [Q7 guidance](https://www.fda.gov/media/71518/download), September 2016 Revision 1; glossary and sections 5.4, 6, 7, 11, 15: expected uniformity, continuous-production boundaries, controlled corrections, testing, certificates, expiry/retest and decision records. | API-sector nonbinding recommendations only. Current status, jurisdictional applicability and operational quality review remain open. No numerical sampling, retention or processing recipe is adopted. |
| SRC-004 | [SSN ontology](https://www.w3.org/TR/vocab-ssn/), 2017 Recommendation text with December 2017 editorial note; sections 4.3, 4.5, 4.7: sample, sampling, observation, result and feature distinctions. | Intended representation does not prove statistical representativeness. No executable ontology mapping provided. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30; starting-point terms and qualified derivation/revision: evidence attribution and lineage. | Provenance does not prove truth, physical conservation or actor authority. |
| SRC-006 | [NIST SP 811 Chapter 7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values), page updated 2025-08-18; sections 7.1-7.5: values, units and measurement conditions. | Used for quantity representation only. Material-specific conversions and acceptance tolerances are authored profile requirements, not supplied by this source. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), July 2002 section 5.6: timestamp components, seconds and offsets. | Date-only labels and uncertain intervals remain distinct. Syntax gives no shelf-life or legal-effect rule. |

Seven sources represent five organizations. Documents from the same organization
are not counted as independent reviewers. The source access timestamps record
this research session, not a successful direct request or a guarantee of current
versions. Broader discovery included the official Q7 HTML page and a BIPM unit
page. The BIPM open and the GS1 AI 10 open returned internal errors; neither is
admitted evidence. No AI 10 encoding assertion is carried into the draft.

## Supplement reconciliation

The 2026-10-06 supplement was read and hashed, without alteration. Retain its
identity, quantity, genealogy and quality topics only where independently
supported above. Qualify uniform conditions as expected uniformity within an
explicit boundary and limits. Include continuous production and receipt lots.
Do not admit an immutable-after-release rule: evidenced corrections must preserve
history. Do not require new lot IDs for every package split. Do not equate a
retest with expiry extension. Do not assume every lot requires a laboratory test,
certificate, expiry date or universal human-role pattern. The broad legal claim
and ISA-88/ISA-95 alignments are deferred because their normative texts were not
reviewed. Owners remain accountable roles rather than named commercial entities.

## Source verification hold

The owner states direct HTTP is blocked in this sandbox. Accordingly no direct
requests were attempted, no response bodies or response hashes were obtained,
and zero measured HTTP 200 responses are recorded. This differs from eight
blocked attempts in the example run. `check_sources.py` reproduces that example's
checker with only the model ID changed. The coordinator can run it outside the
sandbox. HTTP success alone will not resolve claim support, licensing, effective
version, applicability or the EPCIS URL/PDF discrepancy.
