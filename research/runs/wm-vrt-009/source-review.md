# WM-VRT-009 source review

Codex reviewed selected primary-source passages through the browser research tool
on 2026-10-07. All eight admitted URLs returned readable document text through
that tool. This is not a direct HTTP status measurement or a full-document,
current-law, licensing or independent claim-support audit. The source registry
records exact URLs and version limitations. The structure and questions are
proposed model design, inferred from the evidence, not a published standard.

| Source | Reviewed scope and admitted support | Limitation |
| --- | --- | --- |
| SRC-001 | [ECB virtual currency schemes](https://www.ecb.europa.eu/pub/pdf/other/virtualcurrencyschemes201210en.pdf), section 2.1, printed pages 13-14. Historical scheme classification distinguishes exchange directions and closed economies. | The report's old regulatory language and market estimates are not current facts. No present ownership rights are inferred from historical examples. |
| SRC-002 | [CPC key principles](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en), principles 1-7. Price context, conversion complexity, unwanted residual currency, pre-contract information, withdrawal, terms and vulnerable consumers motivate separate offer and remedy questions. | EU enforcement guidance is not a worldwide rule. Exceptions, national implementation and current applicability need qualified review. No fixed universal withdrawal period is encoded. |
| SRC-003 | [FATF guidance](https://www.fatf-gafi.org/content/dam/fatf-gafi/guidance/Updated-Guidance-VA-VASP.pdf.coredownload.inline.pdf), paragraph 48 and closed-loop scope discussion on printed page 32. Activity and transfer characteristics matter to scope. | No automatic classification of a game economy as a financial service, and no blanket closed-loop exemption. Only selected scope passages were examined. |
| SRC-004 | [Economy resources](https://docs.unity.com/en-us/economy/item-types), Currency, Inventory item, Virtual purchase and Real money purchase sections. Configuration distinguishes resource definitions, costs, rewards and receipt-backed purchase integration. | One implementation example. Numeric limits, supported APIs and service availability are not adopted as model requirements or recommendations. An older manual URL failed in the browser; the admitted current URL was readable. |
| SRC-005 | [Player data](https://docs.unity.com/en-us/economy/player-data), Currency balance and Inventory instances sections. Account-keyed balances, occurrence IDs, type references and instance data are distinct. | Stored possession does not establish legal title. This source does not define every reservation, restriction or ledger behavior proposed for profiles. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), entity/activity and attribution/association concepts. Evidence can identify source entities, responsible roles and derivations. | Conceptual alignment only. Provenance is neither a truth test nor proof of ownership or execution authority. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6. Timestamp syntax provides seconds and explicit offset. The source page identifies a later RFC 9557 extension. | The base timestamp profile is intentional. Separating economic effective time from ingestion time is this model's design, not an RFC accounting rule. |
| SRC-008 | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), sections 8.8 and 13.1.1. Strong validators and conditional writes support avoiding stale local updates in an HTTP binding. | No claim of atomic economic execution, payment finality, request deduplication or exactly-once posting. |

## Claim and design trace

| Finding | Evidence role | Proposed extension requiring adopting validation |
| --- | --- | --- |
| Economy perimeter | SRC-001 scheme boundary; SRC-003 scope; SRC-006 attribution | Economy aggregate and shard/federation identity criteria |
| Rule governance | SRC-002 terms; SRC-004 configuration; SRC-006 provenance; SRC-007 time | Separate proposal, approval and runtime activation mandates |
| Asset definitions and rights | SRC-001 taxonomy; SRC-002 terms; SRC-004 types; SRC-005 instances | Exact numeric representation and qualified rights assertions |
| Holding observations | SRC-005 position and occurrence structure; SRC-006 origin; SRC-007 time | Restriction partitions, freshness and audience controls |
| Sources and sinks | SRC-001 scheme context; SRC-004 absent cost/reward; SRC-006 evidence | Typed production rules and perimeter-aware supply effects |
| Exchange observations | SRC-004 resource exchange; SRC-006 provenance; SRC-007 time; SRC-008 concurrency | Per-leg states, correlation and explicit retry uncertainty |
| Offer and price disclosure | SRC-001 conversion direction; SRC-002 consumer principles; SRC-004 purchases | Snapshot schema, region/cohort qualifiers and rounding trace |
| Payment and redemption boundary | SRC-001 direction; SRC-003 activity scope; SRC-004 receipt integration; SRC-006 evidence | Independent payment, delivery and obligation assertions |
| Supply and market observations | SRC-001 scheme scope; SRC-004 resource changes; SRC-005 positions; SRC-006 and SRC-007 evidence | Proposed accounting identity and optional indicators with sampling limitations |
| Disputes and remedies | SRC-002 terms and withdrawal; SRC-006 and SRC-007 evidence | External case and outcome linkage; no dispute adjudication engine |
| Safeguard profile | SRC-002 vulnerabilities; SRC-003 scope; SRC-006 attribution | Purpose-bound data policy and human review routes |
| Migration and retirement | SRC-002 consumer terms; SRC-006 history; SRC-007 time; SRC-008 revision control | Continuity and local disposition design; jurisdiction profiles remain open |

The analytical supply bridge is a proposed consistency check for quantities,
not a valuation standard, accounting certification or solvency test. Market
indicators are deliberately optional. No formula infers causal inflation or
real-money redeemability from a virtual balance.

## Reconciliation of untrusted inputs

The registry names WM-VRT-002 as parent and has no relation-ledger rows for this
model. The parent is represented as contextual hosting rather than automatic
inheritance. Additional neighbor references are proposed, optional and unpinned.
There is no legacy alias or registered previous specification to reconcile.

The 2026-10-06 supplement was read as a lead, not admitted as a source. Its asset,
supply, holdings and trade themes were checked against SRC-001, SRC-004 and
SRC-005. Its consumer concerns were checked against SRC-002. Its broad financial
scope claim was qualified using SRC-003. Its unverified legal citation was not
admitted. Claims that all assets exist under one operator, that there are no
properties, and that operators can reverse all transactions were rejected as
universal assumptions. The model has nonphysical properties and can describe a
governed federation; reversal depends on separate masters and authority.

## Direct verification hold

Direct HTTP requests were not attempted because the owner reports they are
blocked in the sandbox. There are zero attempts and zero measured HTTP 200
responses, with all response statuses unmeasured. No source is declared failed
merely because direct checks are pending. `check_sources.py` is copied from the
completed WM-POL-017 implementation with only the model ID substituted, for the
coordinator to run outside the sandbox. HTTP success alone will not close the
version, applicability, independent-review or claim-support holds.
