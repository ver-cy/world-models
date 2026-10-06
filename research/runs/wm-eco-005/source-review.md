# Source review for WM-ECO-005

Reviewed 2026-10-06 by Codex. All structural wording, questions, functions and
service rules are proposed local design, informed by the limited source claims
below. They are not asserted requirements of the cited authorities. Sources are
not model owners. No independent reviewer or external provider result exists.

Direct HTTP was not attempted because the owner states it is sandbox-blocked.
No response status or body digest was measured. Zero measured HTTP 200 responses
does not mean eight failed requests. The coordinator can run check_sources.py
outside the sandbox; it is the WM-POL-017 checker with only the model ID changed.
An HTTP success alone will not close substantive, version or applicability holds.

| ID | Official source and access | Claim admitted and limitation |
|---|---|---|
| SRC-001 | [IMF manual](https://www.imf.org/-/media/files/data/guides/mfsmcg-final.pdf), browser PDF text available; selected chapter 4 and 5 passages read | Paragraphs 4.69, 4.116 and 4.117 distinguish loans, debt securities and equity. Equity has a residual-claim character. Paragraph 5.16 addresses interest. These are statistical concepts, not an instrument's binding legal terms. Chapter HTML fetch returned 403; the PDF supplied the evidence. Current edition status is not certified. |
| SRC-002 | [BIS handbook overview](https://www.bis.org/publications/201505-handbook-securities-statistics), browser HTML and indexed text | The 2015 handbook treats debt and equity securities, issuers and holders, and recording rules. The PDF fetch failed, so no detailed handbook rule is claimed. Distinct instrument and position references are a design inference. |
| SRC-003 | [UNCITRAL official model-law overview](https://uncitral.un.org/en/texts/securityinterests/modellaw/secured_transactions), official indexed content; direct browser opens of overview and PDF failed | The 2016 model law concerns security rights in movable assets with exclusions, including intermediated securities. It separates security rights from assets and describes notice registration, third-party effectiveness and priority. It is a model law, not evidence of enactment. No specific country's priority rule or land-mortgage rule is admitted. |
| SRC-004 | [LEI overview](https://www.gleif.org/en/organizational-identity/lei-vlei/the-legal-entity-identifier-lei), browser HTML | LEI is a legal-entity identifier connected to reference information. The original older path redirected to this path. Legal-entity identity is not instrument identity, financial entitlement or authority. Full ISO 17442 was not read. |
| SRC-005 | [ISO 20022 catalogue](https://www.iso20022.org/iso-20022-message-definitions), browser HTML | Securities events, management, settlement and trade are separate catalogue areas; message identifiers are versioned. No XSD, usage guide or executable mapping was admitted or tested. Latest catalogue contents do not pin an application version. |
| SRC-006 | [FIGI 1.0](https://www.omg.org/spec/FIGI/1.0), browser landing page | A governed financial-instrument identifier specification exists. Only the versioned landing page was reviewed; identifier hierarchy details and full normative conformance are deferred. No claim that every instrument must have a FIGI or ISIN. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), browser document; starting-point and derivation sections | The 2013 recommendation offers entities, activities, attribution and derivation/revision relationships. Local evidence links are a conceptual use, not a conformance implementation. Provenance does not certify the truth of a financial assertion. |
| SRC-008 | [ICO principles guide](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/), browser HTML | Guidance names minimisation, accuracy, storage limitation, security and accountability. The page records a 2026-03-23 purpose-limitation update. Used as a UK design example only; current statutory and sector-specific obligations remain for legal review. |

Failed GDPR full-text retrievals were discovery attempts only. They are not
admitted sources or evidence of current EU law. No secondary result was admitted.

## Claim-to-design mapping

- SRC-001 and SRC-002 inform subject routing and separation of instrument terms,
  obligations and position observations. The pattern choice is a local inference
  also grounded in the registry's category-split-required state and two candidate
  incoming EXTEND relations.
- SRC-003 informs qualified collateral links and the refusal to infer legal
  priority or ownership from a local record. Valuation questions elicit external
  methods; no haircut formula or legally sufficient coverage threshold is stated.
- SRC-004 and SRC-006 inform distinct party and instrument identifier bindings.
- SRC-005 informs delegated event and settlement references and versioned
  exchange questions. The pattern does not execute these financial processes.
- SRC-007 and SRC-008 inform evidence continuity and controlled projections.
  Retention periods and disclosure authority are elicited, not fabricated.

## Untrusted legacy and supplement reconciliation

Read models/flows-resources/F8-credit-debt-and-financial-instruments.md and
card-supplements/world-f8-credit-debt-and-financial-instruments.json. The
supplement declares itself unreviewed and says no new sources were read. Its
source titles and provider attribution do not establish evidence for this run.

Retain only qualified leads: instrument identifiers, position observations,
external obligation and event links, collateral references, evidence and access
questions. Replace the universal bilateral-position claim with typed roles;
an equity holding is not a scheduled debt payment. Reject one universal schedule
per obligation and maturity-implies-all-positions-closed. Do not assume all
collateral arrangements preserve title, or that a local pledge check proves
absence of competing rights. Remove legacy conformance claims and wildcard
imports. Agreement references are conditional; financial records may have
different constitutive evidence. Generic party or land models are not imported
as mandatory children. Public aggregation requires a disclosure review.

## Open verification gate

Coordinator HTTP measurements; exact source versions and errata; source licenses;
full FIGI and message-binding review; jurisdiction and asset-specific financial
profiles; enacted security law; privacy and retention rules; executable schemas
and fixtures; pinned successor models; independent second-provider review.
