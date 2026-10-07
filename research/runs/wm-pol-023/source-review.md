# Source review - WM-POL-023

Reviewed 2026-10-07 by Codex. These are selected claim readings, not independent
verification, certified legal advice or current-law consolidation checks.
All structure, questions and candidate fields are authored design proposals.
Source support motivates the distinction or question; it does not mandate this
hierarchy, field schema or proposed function.

| ID | Primary source and selected support | Access and limits |
| --- | --- | --- |
| SRC-001 | [Regulation (EU) No 1215/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32012R1215), articles 39, 43 and 44: enforceability, recipient documents and scoped suspension. | Official indexed excerpts reviewed. Direct browser page failed; ELI, HTML and PDF routes returned a robot challenge. Full retrieval, current consolidation and applicability remain unverified. No claimed HTTP 200. |
| SRC-002 | [German Code of Civil Procedure, English translation](https://www.gesetze-im-internet.de/englisch_zpo/englisch_zpo.html), sections 704, 705 and 717: provisional enforceability differs from finality, and later modification can affect it. | Official indexed excerpt reviewed. Full browser fetch failed. Translation version, German current text and applicability require verification. |
| SRC-003 | [Civil Procedure Rules Part 85](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part-85-claims-on-controlled-goods-and-executed-goods), rules 85.4, 85.5 and 85.8: third-party and exempt-goods claims can be disputed. | Browser document readable. Limited to claim, scope and review references. No operational procedure, numeric deadline or universal exemption is encoded. Current amendment pin remains open. |
| SRC-004 | [Taking Control of Goods: National Standards](https://assets.publishing.service.gov.uk/media/5a7d635aed915d269ba8a5a7/taking-control-of-goods-national-standards.pdf), 2014, selected paragraphs 11, 19-22, 31, 34-35, 43-45 and 70-78. Authority, confidentiality, accounting, complaints and vulnerability motivate local questions. | Nine-page PDF text readable. Guidance for England and Wales, not replacement legislation. The official landing page confirms that limitation. Historical guidance must be checked against current rules before adoption. |
| SRC-005 | [Basic Information on Enforcement](https://www.epa.gov/enforcement/basic-information-enforcement), updated 2026-04-10. Administrative actions, judicial proceedings and results demonstrate broader terminology. | Browser document readable. Used primarily as a boundary counterexample. The registry execution purpose remains narrower than this source's whole enforcement program. No liability standard or criminal procedure is imported. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, starting-point classes, attribution, derivation and revision. | Browser document readable. Conceptual provenance alignment only; no executable mapping or legal evidentiary certification. |
| SRC-007 | [Data protection principles](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/), update noted 2026-03-23. Minimization, accuracy, storage limits and accountability motivate record controls. | Browser document readable. Page explicitly says guidance is under review after legislative change. Regime selection and lawful exceptions remain unresolved for each adopting authority. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), July 2002, section 5.6. | Browser document readable. Syntax supports recorded instants only. The authored date-only and precision policy does not derive legal deadline rules from RFC syntax. |

The primary-source set spans the European Union, German federal justice
institutions, the Ministry of Justice, a United States public authority, a
standards consortium, a privacy authority and an Internet standards body.
Multiple Ministry of Justice sources are not counted as independent bodies.

Searches also surfaced a 2026 amendment to taking-control-of-goods regulations
and the 2025 consultation outcome. Neither was admitted as a substantive source
or used to set notice periods. They reinforce the need to verify current rules.
Council of Europe instrument links were explored, but the recommendation body
was not retrieved and is not admitted as source evidence. An inaccessible
international rights page is also not admitted.

Direct HTTP was not attempted because the owner reports it is blocked in this
sandbox. Zero attempts and zero measured successes are not evidence of remote
failure. Browser document access and search indexing do not measure direct HTTP
status. `check_sources.py` matches the WM-POL-017 checker apart from model ID and
is ready for the coordinator to run outside the sandbox. Hashes, redirects and
challenge detection from that checker still will not prove substantive legal
currency or applicability. No external provider independently reviewed sources.
