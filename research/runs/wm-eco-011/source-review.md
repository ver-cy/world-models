# Source review for WM-ECO-011

Review date: 2026-10-06. Researcher: Codex. Primary-source browser search and
selected text readings informed this proposal. Sources support the distinctions
below; local IDs, aggregation structure, record shapes and functions are proposed
design decisions, not requirements copied from the sources. No full source text
is redistributed. No independent external review occurred.

| ID | Evidence accessed and admitted | Limit |
|---|---|---|
| SRC-001 | [OECD wealth guidelines](https://www.oecd.org/content/dam/oecd/en/publications/reports/2013/06/oecd-guidelines-for-micro-statistics-on-household-wealth_g1g2c4b7/9789264194878-en.pdf), PDF text available, revised July 2013. Selected sections 3.6 and 5.3 and pages 64-65 distinguish valuation/time conventions and person-level shares from household collection. | Statistical guidance, not title law. Most pages not reviewed. No present-edition certification. |
| SRC-002 | [ECB HFCS FAQ](https://www.ecb.europa.eu/pub/research-networks/html/researcher_hfcn-faq.en.html), browser text available. Coverage and valuation questions describe household scope and self-assessed values supported by documents, which may differ from market prices. | Undated page. No individual ownership inference from household answers; no survey implementation or data imported. |
| SRC-003 | [IFRS framework overview](https://www.ifrs.org/issued-standards/list-of-standards/conceptual-framework/), official page read. March 2018 revision overview distinguishes reporting boundary, recognition, derecognition and measurement. | Only overview admitted. Full normative text and standards are not reviewed or reproduced; no IFRS conformance claimed. |
| SRC-004 | [FAO land administration concept](https://www.fao.org/in-action/herramienta-administracion-tierras/introduction/the-concept-of-land-administration/en), concept section read. Ownership, value and use sit within legal and institutional systems. | Regional land-program context, not universal property law. Does not prove a register exists or is decisive for every holding. |
| SRC-005 | [PROV-O Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), browser text available. Sections 3.1-3.3 distinguish entities, activities, agents, attribution and revision. | Conceptual mapping only. Provenance does not establish the truth of a property claim. |
| SRC-006 | [GDPR official text locator](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). Official EUR-Lex search excerpts of Articles 5 and 6 inspected for purpose, minimisation, storage limitation and lawful basis. | Direct browser opens, including alternate EUR-Lex text routes, returned a JavaScript/robot challenge. Full text, current consolidation and applicability were not verified. This is excerpt-level support only. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), browser text available via redirect to the RFC information page; Section 5.6 format used for known instants. | No executable timestamp conformance tests. Date-only source assertions must preserve their original precision. |
| SRC-008 | [OECD household net worth indicator](https://www.oecd.org/en/data/indicators/household-net-worth.html), official indicator definition available. Assets less outstanding liabilities is the household measure. | No statistical data imported. The proposed partial person inventory is not automatically this indicator or a complete wealth measure. |

UNECE guideline PDFs were explored as leads, but browser opens failed; they are
not admitted sources. FAO's own concept page supplies narrower evidence instead.
The legacy B11 specification and its unreviewed supplement are reconciliation
inputs only. Neither counts toward the external source minimum.

Direct HTTP: zero attempts, zero measured HTTP 200 responses. The owner reported
that direct HTTP is blocked in this sandbox. No fictitious request failures,
status codes, body hashes or coordinator results are recorded. Browser access
and indexed excerpts are a different evidence channel from direct URL checks.
The coordinator can run check_sources.py outside the sandbox. Its implementation
matches wm-pol-017/check_sources.py except for this model's report ID. A successful
HTTP check would still not establish source currency, claim support or legal
applicability. All live/version verification gates remain open.

The selected sources justify a bounded research draft. Jurisdiction-specific
rights, succession, debt attribution and privacy rules require qualified review.
Nested schemas, version-pinned neighbor bindings and executable acceptance tests
are deferred. The separate audit cannot add facts or close these holds.
