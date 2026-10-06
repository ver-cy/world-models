# WM-ECO-014 source review

Reviewed by Codex on 2026-10-06 through the web research tool. Access means
selected browser-rendered or indexed content was examined. It does not mean a
direct HTTP response, full normative review or source currency was verified.
The structural design, questions, roles and operations are proposed local
modeling decisions; references support their concepts, not a claim that the
sources prescribe this hierarchy.

| Source | Reviewed location and retrieval | Admitted support | Limits |
|---|---|---|---|
| SRC-001 | [ISO 14067 page](https://www.iso.org/standard/71206.html), Abstract and publication metadata | Climate quantification is distinct from communication, offsets and other sustainability dimensions. | Public abstract only. Licensed text and amendment requirements not read. Page confirmation metadata does not close currency review. |
| SRC-002 | [ISO 14021 page](https://www.iso.org/standard/66652.html), Abstract | Environmental assertions include textual and visual expression and need evaluation. | Public abstract only. No clause-level conformance or amendment claim. |
| SRC-003 | [Product Standard PDF](https://ghgprotocol.org/sites/default/files/ghgp/standards/Product-Life-Cycle-Accounting-Reporting-Standard_041613.pdf), sections 1.2, 1.5-1.7; chapter 3 table on printed pages 13-17; selected chapter 6 and 7 text | Method-dependent units, boundaries, inputs, allocation, uncertainty, result components, assurance and reporting. | PDF text available through browser; selected sections reviewed, not all 148 pages. Version, corrections and future harmonization must be pinned for implementation. No claim of latest complete methodology. |
| SRC-004 | [PACT 3.0.3 dated specification](https://wbcsd.github.io/tr/2025/data-exchange-protocol-20251118/), sections 4.6, 4.7, 4.12 and 7; error/access context in section 5 | Product and PCF IDs, period semantics, data quality, verification coverage, schema projection and replacement-ID lifecycle. | The live documentation path was followed to this dated URL. No OpenAPI execution, network conformance or independent calculation verification. Methodology itself was not fully reviewed. |
| SRC-005 | [16 CFR Part 260](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-260), sections 260.1-260.6 | Claim context, substantiation, scope, qualifications, comparative and offset-related review. | Agency guidance, not a self-executing worldwide code. Current browser view is not a pinned historical consolidation or a finding about a particular claim. |
| SRC-006 | [Directive 2024/825](https://eur-lex.europa.eu/eli/dir/2024/825/oj/eng), official search-index excerpts for Article 1 and Annex; indexed official result with query parameter also reviewed | Generic and overstated claims, future commitments, label basis and offset-related wording need qualified review. | Canonical ELI, TXT and PDF attempts through the browser tool returned a three-line challenge instead of full text. Indexed text was substantive but full current instrument and national implementation were not verified. No member-state compliance conclusion. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.2 and wasRevisionOf definition | Attribution, used/generated evidence and revision relationships. | Conceptual mapping only; no RDF profile or validation implementation. |

Direct HTTP checks were not attempted because the owner explicitly identified
the sandbox restriction. All seven HTTP status fields are unmeasured. The
reported zero HTTP 200 count means zero measured successes, not seven failures.
`check_sources.py` uses the WM-POL-017 implementation unchanged except for the
model ID and is ready for the coordinator to run outside the sandbox. It may
replace the pending `source-http-checks.json`; it must not automatically close
claim-support, licensing, version or jurisdiction holds.

The official indexed EU text is sufficient here to motivate questions and a
legal-profile hold. It is not used to claim that a particular national regime
has implemented a prohibition or that any proposed claim is lawful.

Source-specific acceptance gates:

- SRC-001 and SRC-002: obtain authorized full text and confirm applicable editions and amendments before claiming conformance.
- SRC-003: verify PDF identity, amendments and category-rule applicability; do not replace a pinned basis with a future draft silently.
- SRC-004: verify the dated document and implement exact schema, lifecycle and validity semantics with fixtures.
- SRC-005: pin the applicable temporal view and qualified US use context.
- SRC-006: retrieve the full official instrument and verify the relevant national implementation and dates.
- SRC-007: pin and test any actual provenance serialization; attribution alone never proves truth.

No external provider supplied research for admission. This is Codex evidence
review under the existing waiver and remains non-independent.
