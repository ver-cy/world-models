# WM-ECO-013 source review

Reviewed 2026-10-06 using browser retrieval of primary pages and selected PDF text.
These are claim-support readings by Codex, not independent source certification.
No direct HTTP request was attempted because the owner reports a sandbox block.
Zero measured HTTP statuses does not mean that sources failed or were unavailable.
The checker is identical to the WM-POL-017 checker apart from the model ID.

| Source | Primary URL | Evidence read and admitted | Limit |
| --- | --- | --- | --- |
| SRC-001 | https://standards.chainagnostic.org/CAIPs/caip-19 | Asset Type and Asset ID syntax, semantics, canonicalization and changelog. Supports chain-qualified identity and optional unit discriminator. | Review status. Header updated date and later changelog differ; no immutable revision pin. Namespace-specific profiles not implemented. |
| SRC-002 | https://eips.ethereum.org/EIPS/eip-20 | Methods and events, especially optional metadata, supply, balance, approval and failure handling. | Interface text only; no contract was tested. |
| SRC-003 | https://eips.ethereum.org/EIPS/eip-721 | Identifier rationale, owner/operator queries, transfer and receiver conditions, optional metadata/enumeration and mint/burn caveat. | Does not establish legal ownership, mint implementation or deployed conformance. |
| SRC-004 | https://eips.ethereum.org/EIPS/eip-1155 | Token-type semantics, balance/batch interface, mint/burn event rules and enumeration from events. | No complete event history or implementation supplied. Per-ID quantity is not necessarily one NFT. |
| SRC-005 | https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf | Browser exposed 68-page PDF text. Selected ledger, transaction, conflict/fork and application considerations support state qualification. | Historical 2018 overview; no contemporary network finality policy verified. |
| SRC-006 | https://www.fsb.org/uploads/P170723-3.pdf | Browser exposed 24-page report. Recommendations 4-9 and reserve discussion on printed pages 10-11 support scoped governance, rights and backing questions. | Policy recommendations for global stablecoin arrangements; not binding universal token law or evidence about actual reserves. |
| SRC-007 | https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-2-scope | Article 2 scope and exclusions read on the authority rulebook. | Original EUR-Lex ELI, HTML and PDF retrievals returned robot challenges. Current consolidation and related guidance unverified. |
| SRC-008 | https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-3-definitions | Selected Article 3 definitions for token, issuer, offeror, services and reserves read on the authority rulebook. | Definition page is not a complete legal assessment or proof of rights; same consolidation limitation. |
| SRC-009 | https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Guidance-rba-virtual-assets-2021.html | Official landing-page overview of 2021 guidance and explicit warning that later changes, including 2025 Recommendation 1 revisions, are not reflected. | Full guidance PDF not reviewed; no current operational travel-rule or licensing conclusion admitted. |
| SRC-010 | https://www.w3.org/TR/prov-o/ | Recommendation status, starting-point entity/activity/agent concepts, attribution, derivation and revision text. | Conceptual alignment only; no RDF mapping or conformance test. |

All 10 admitted sources are primary publications from 7 organizations, counting
all three ERCs as one contributor community and both ESMA pages as one authority.
Source organizations are attribution, never owners of this model or its instances.
The proposed grouping, questions, local operations and service policies are model
design judgments informed by these sources; no cited body mandates this hierarchy.

The supplement's ISO 24165 claim was not verified and is deferred. No ISO content
or digital-token identifier registry claim is admitted. EUR-Lex challenge pages
are retrieval limitations, not evidence for substantive legal assertions.

Coordinator follow-up: run check_sources.py outside this sandbox; inspect content
and redirects, then pin versions and review applicability. HTTP 200 alone does not
close claim-support, consolidation, legal-profile or independent-review holds.
