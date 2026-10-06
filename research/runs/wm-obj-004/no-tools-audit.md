# Separate local no-tools adversarial audit

- Model: WM-OBJ-004, Food Product, sequence 328
- Auditor: Codex, local self-audit; not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: 95a8c60b0ddca11abfb86c277910afc98f3e987f66d58c18d07017efa6ce2105
- Frozen evidence pack SHA-256: 428c839529ef532bfcf1f07f5f64987d116b0adb66f48c966e70a610362e4b55
- Mode: separate semantic assessment after freeze, with no browsing, commands,
  file reads or other tools during that assessment; no facts added
- Outcome: accepted as a reviewable draft, zero critical conflicts

The assessment considered all 7 bundles, 14 layers/findings, 42 questions,
14 artifacts, 6 functions, 9 composition candidates and 8 service sections,
plus every acceptance scenario and legacy reconciliation decision. The following
serialization and schema validation are outside the no-tools assessment phase.

The strongest challenge is root identity: a product class can appear to be a
classifier or an aggregate of batches. This draft instead maintains an entity
that denotes one governed product definition. It does not classify the whole
food domain. Lots and packs remain references with independent identities;
coexisting market revisions do not automatically merge or rebind old lots.

The other principal challenge is false safety certainty. A label, barcode,
date, negative notice search or notice closure is insufficient to establish a
particular item's safety. The allergen, storage, observation and notice findings
consistently retain uncertainty, scope and evidence. Missing ingredient or
durability data does not establish a regulatory exemption. Best-before and
use-by are not a universal single expiry transition. Personal suitability is
outside the model's authority.

Nutrient and quantity findings preserve unit, reference basis, method and
measurement scope. Conversion requires adequate evidence; the proposed function
cannot silently invent density, yield or analytical measurement status. Label
recognition is fallible evidence and not authenticity. Instructions are declared
conditions of use and are not executable preparation or actuation authority.

Composition and lifecycle boundaries are consistent. Legacy M3 inheritance,
embedded batch management and recall broadcasting were not admitted. Optional
neighbor references are candidates because the ledger contains no selected
model edges. Functions record local assertions or prepare local outputs, with
authority and concurrency preconditions; they do not exercise external powers.
Recipient projections may not discard necessary safety context. Restricted
evidence retention remains policy governed, without demanding perpetual
retention of personal data or suppressing required safety disclosures.

Source limitations remain significant. Eight sources have selected browser
content evidence; this is not an exhaustive review. The General Food Law source
is an original act; FoodOn and INFOODS releases are not pinned; the Codex PDF
was not retrieved or admitted. Direct HTTP is unattempted, not measured as eight
failures. UTC execution timestamps can be dated 2026-10-06 while the local
Asia/Nicosia research date is 2026-10-07.

The candidate optional object fields are insufficient to validate operational
instances. That limit, profile applicability, source checks and absent external
review are explicit holds. They do not contradict the bounded research claims.
The synthesis plan records 14 dispositions, 4 substantive publication holds
and 3 deferred items; no new provider findings or functions are added.
