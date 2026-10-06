# WM-ECO-029 source review

Reviewed by Codex on 2026-10-06 through the web browsing tool. No Claude or Grok
result was requested or admitted. Source IDs below match codex.result.json.
Browser document access is distinct from a direct HTTP check or a release pin.
Direct HTTP was not attempted under the owner's sandbox instruction; no status
was measured. check_sources.py uses the completed WM-POL-017 implementation,
changing only its model ID, for coordinator execution outside the sandbox.

All structures, questions, local invariants and operations are authored model
designs. The cited material supports the concerns, not this exact hierarchy,
field schema or a claim of implemented conformance. Full source text is not
copied into the research package.

| Source | Selected evidence and admission | Limits |
| --- | --- | --- |
| SRC-001 | [MemberProgram](https://schema.org/MemberProgram), description and properties: shared program, hosting organization, tiers and multiple kinds of benefit. | Development page displays V30.1 dated 2026-09-16; immutable release pin pending. Not a membership transaction schema. |
| SRC-002 | [ProgramMembership](https://schema.org/ProgramMembership), membershipNumber, member, program and membershipPointsEarned: relationship identity and explicit point units. | A displayed quantity does not define available balance, event ordering or financial value. No public disclosure permission follows from vocabulary use. |
| SRC-003 | [MemberProgramTier](https://schema.org/MemberProgramTier), hasTierRequirement, hasTierBenefit and isTierOf: membership ranks, benefits and possible paid eligibility. | No universal rank names or qualification algorithm admitted. Distinguish membership rank from vendor reward-price tiers. |
| SRC-004 | [Customer loyalty schemes](https://www.accc.gov.au/business/advertising-and-promotions/customer-loyalty-schemes), costs/value, program changes, recommendations and next steps: expiry, fees, notices, profiling and complaints. | Australian guidance summarizing a 2019 report. Historical proposed legal reforms are not treated as current law. Notice periods and compensation are not universally prescribed here. |
| SRC-005 | [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), selected Articles 5, 6, 13, 17 and 21: purpose, basis, minimization, retention, qualified erasure and marketing objections. | Original act retrieved; current consolidation, local applicability and sector exceptions remain held. Enrollment is not blanket consent, and consent is not the only possible basis. |
| SRC-006 | [Loyalty Program](https://developer.squareup.com/docs/loyalty/overview), accrual rules, reward tiers and feature names: earn conditions, reward-price brackets and separate issued reward objects. | First-party implementation example, not universal semantics. Program administration remains external. |
| SRC-007 | [Loyalty API](https://developer.squareup.com/docs/loyalty-api/overview), supported account, point, reward and event operations: separates customer references, adjustments, reservation and redemption. | Provider-specific states, OAuth scopes, phone mapping and integration automation are not imported as general rules. No live API was called. Local retry/concurrency safeguards are proposed design. |
| SRC-008 | [IFRIC 13 status and history](https://www.ifrs.org/issued-standards/list-of-standards/ifric-13-customer-loyalty-programmes/), About and Standard history: loyalty accounting is a distinct concern; IFRIC 13 was superseded by IFRS 15. | Historical status source only. The indexed 2021 IFRS 15 PDF opened a subscription page; its full text was not retrieved or admitted. Current classification, material-right assessment, valuation and breakage require separate research. |
| SRC-009 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and selected attribution/derivation/revision definitions: reference evidence lineage. | No authenticity, rights, completeness or implemented ontology mapping follows from a provenance link. |

Nine admitted primary source pages from six named source organizations were
accessible through browser text. The three schema pages have one publisher;
the two vendor pages have one publisher. This is not nine independent reviews.
Browser access does not establish current HTTP 200 counts, source licensing,
legal applicability or operational validity. Sources are credited only as
publishers, never as owners of this model or an adopting membership record.

## Untrusted supplement reconciliation

The existing 2026-10-06 card supplement was read and not modified. No source
claim or provider attribution was inherited from it.

- Membership, earning, expiry and redemption concerns are supported by
  SRC-001 through SRC-007; the new structure is independently authored.
- Reject its broad properties-not-applicable conclusion. The relationship has
  nonphysical properties: status, units, eligibility, quantities and time.
- Qualify the separation from subscription: SRC-003 permits paid eligibility;
  billing remains external, but fees do not exclude a loyalty membership.
- Qualify deferred-obligation language. SRC-008 confirms a historical accounting
  topic, not universal current liability recognition or cash equivalence.
- Replace blanket consent framing with purpose-specific basis and preferences
  supported by SRC-005. Membership and marketing authorization are distinct.
- Restrict all proposed operations to local evidence. Supplement suggestions to
  credit points or send reminders are not authority for live writes or messages.
- Transfers and pooling require a profile; the reviewed pages do not establish
  general portability, transfer rights or coalition settlement rules.

The registry has no legacy_alias or existing_spec_ref. No legacy world file is
applicable. WM-ORG-014 is a parent candidate; no explicit relation-ledger edge
for WM-ECO-029 was found. The parent is retained as a customer relationship
reference, with separate lifecycle ownership and a future version-pin hold.

## Discovery exclusions

The financial regulator's 2024 rewards circular and complaint spotlight were
discovery leads only. Archived or uncertain current status and an anomalous
search title made them unnecessary to admission. No current legal claims depend
on them. Search results for amended UK privacy law were not substituted for
the EU original act. The inaccessible full IFRS 15 text is likewise excluded.
