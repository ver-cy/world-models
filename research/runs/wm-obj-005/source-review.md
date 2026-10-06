# WM-OBJ-005 source review

Reviewed 2026-10-07 by Codex using web search and page retrieval. Ten admitted
primary source pages were retrieved. Review is limited to the sections below;
no full normative implementation or independent claim verification is claimed.
Each source ID resolves to its exact URL in codex.result.json and spec.yaml.

| Source | Sections reviewed and admitted support | Remaining verification |
|---|---|---|
| SRC-001 | [EMA IDMP overview](https://www.ema.europa.eu/en/human-regulatory-overview/research-development/data-medicines-iso-idmp-standards-overview), scope and lifecycle. Distinct substance/product data and declared presentation properties. | ISO normative text, licensed editions and implementation details not inspected. |
| SRC-002 | [FHIR R5 product definition](https://hl7.org/fhir/R5/medicinalproductdefinition.html), scope and usage. Product definition separated from physical manifestations and direct patient care; normal formulation granularity. | Trial Use resource; no implemented mapping or conformance fixtures. |
| SRC-003 | [Directive consolidation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02001L0083-20250101), Article 11, Articles 70-71 and Annex I identification material. Product-information, prescription-classification and responsible-role context. | Dated 2025-01-01. National transposition, later amendments, exceptions and application to individual products not verified. Original-act landing page used only to navigate to this consolidation. |
| SRC-004 | [NDC Directory explanation](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory), directory contents, limitations and reported dates. Listing is not approval. | No current product dataset or approval case reviewed. |
| SRC-005 | [WHO ATC toolkit](https://www.who.int/tools/atc-ddd-toolkit/atc-classification), structure and classification principles. Class codes do not uniquely identify a regulated product. | Annual code release and product mappings not imported. |
| SRC-006 | [WHO DDD toolkit](https://www.who.int/tools/atc-ddd-toolkit/about-ddd), definition and limitations. Utilization measure, not individual dose advice. | Assignments and patient applicability not assessed. |
| SRC-007 | [RxNorm overview](https://www.nlm.nih.gov/research/umls/rxnorm/overview.html), normalized naming, identifiers and history. Concept granularity and version qualification. | Release files, exact mappings and reuse terms require profile review. |
| SRC-008 | [Safety-features regulation](https://eur-lex.europa.eu/eli/reg_del/2016/161/oj/eng), Article 4 and identifier state context. Product, serial, batch and expiry are distinct. | Original act only; amendments, exemptions and external verification service behavior unverified. No current-law assertion or authentication guarantee. |
| SRC-009 | [EMA signal management](https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management), opening explanation and assessment context. Signal versus causality distinction. | Linked guidance and changed legal duties not exhaustively reviewed; no individual signal evaluated. |
| SRC-010 | [EMA shortage information](https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/medicine-shortages-availability-issues/public-information-medicine-shortages), catalogue scope and national registers. Market-specific coverage needs explicit qualification. | No individual notice, current inventory or therapeutic alternative assessed. |

The first attempted shortage URL under availability-medicines/shortages-catalogue
returned a web-tool internal error. It was excluded and replaced with SRC-010.
Search results were discovery leads; only the admitted official pages ground
the model. Sources propose a semantic basis, not the exact local hierarchy,
questions, function implementations or service policies. Those are original
design proposals and must be validated in an adopting profile.

Direct HTTP checks were not attempted because the owner reports that sandbox
requests are blocked. There are zero measured HTTP statuses, not ten measured
failures. check_sources.py matches the WM-POL-017 checker with only the model ID
changed. The coordinator can run it outside the sandbox. A future HTTP 200 or
hash alone cannot close claim support, current-version or applicability holds.

The structural research gate passes independently of the unfinished source
verification gate. Web retrieval is not a measured direct HTTP check, legal
currency certification or independent external review.
