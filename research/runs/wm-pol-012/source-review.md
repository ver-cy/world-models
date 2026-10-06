# WM-POL-012 source review

Reviewed on 2026-10-06 using web search and browser text retrieval. Eight primary
sources from five organizations are admitted. Full pages or a complete extracted
document were available for all eight, but review was limited to the sections
below. No direct HTTP check was attempted: the owner reports sandbox blocking.
No HTTP status, response digest or independent current-law verification is claimed.

| ID | Read locator and support | Limits |
|---|---|---|
| SRC-001 | [ILO official compilation](https://www.ilo.org/sites/default/files/wcmsp5/groups/public/%40ed_protect/%40soc_sec/documents/publication/wcms_538987.pdf), annex R202, printed pages 177-186; paragraphs 3, 7-11 and 19-24. Supports guarantees, governance, financing, review and monitoring concerns. | NORMLEX routes failed in browser retrieval. The official reproduced recommendation was read instead. Domestic implementation is unverified. |
| SRC-002 | [Eurostat overview](https://ec.europa.eu/eurostat/web/social-protection/information-data), Concepts and definitions: Unit, Receipts, Expenditure, Benefits. Supports scheme identity and statistical alignment. | The 2026 manual landing page was discovered, but the full current manual was not reviewed or admitted. Statistical classifications do not grant individual rights. |
| SRC-003 | [Eligibility guidance](https://www.gov.uk/universal-credit/eligibility), Eligibility, partner/household and exception sections. Supports assessment-unit and exception questions. | Selected UK illustration. No numeric thresholds copied into executable rules. |
| SRC-004 | [Payment guidance](https://www.gov.uk/universal-credit/how-youre-paid), assessment periods, alternative payments and territorial variations. Supports schedule and channel distinctions. | Does not provide a general payment protocol or proof-of-receipt schema. Those are proposed interface safeguards. |
| SRC-005 | [Change guidance](https://www.gov.uk/universal-credit/changes-of-circumstances), change reporting, assessment-period effects and overpayment section. Supports qualified triggers and review references. | No universal reporting period or recovery power inferred. |
| SRC-006 | [Reconsideration guidance](https://www.gov.uk/mandatory-reconsideration), Eligibility and exceptions. Supports decision-specific routes and challenge evidence. | Some decisions follow different routes. No universal deadline, hearing rule or suspensive effect inferred. |
| SRC-007 | [ICO guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-are-the-rules-on-special-category-data/), combined rules, necessity, lawful basis, impact assessment and documentation. Supports qualified data safeguards. | The page explicitly warns it is under review after Data (Use and Access) Act changes. No current automated-decision rule is certified. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and revision/attribution terms. Supports conceptual evidence bindings. | No RDF implementation or PROV conformance test is claimed. |

The EUR-Lex GDPR route returned no useful legal text and is not an admitted
source. Search snippets were discovery aids. They do not establish full legal
consolidation, source licensing, territorial applicability or current versions.

Bundle and finding source references identify supporting concerns, not a claim
that an authority mandates the proposed data structure. Proposed local functions,
idempotency, concurrency and reference checks are engineering design choices.
Direct checks are deferred to check_sources.py, copied from WM-POL-017 with only
the model ID changed. HTTP success would still require substantive verification.
