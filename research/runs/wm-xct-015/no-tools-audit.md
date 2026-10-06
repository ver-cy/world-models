# Separate local no-tools adversarial audit

- Model: WM-XCT-015, Event Register, sequence 224
- Auditor: Codex, local self-audit; not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen Codex result SHA-256: cc70f5614a05fc032f7c955c88245bafea946e668cc710764e51af4644188998
- Frozen evidence pack SHA-256: 569bdd0db9fdac24664d89d3148707d6236571e4533b4b4011f3d046c167fac5
- Method: separate semantic assessment after freeze, using the frozen content already in context; no browsing, commands, file reads or other tools during assessment; no new facts added
- Outcome: accepted as reviewable-draft, zero critical conflicts

The audit examined the complete authored boundary, six bundles, twelve layers,
all eighteen findings and fifty-four questions, candidate elements, eighteen
artifacts, six operations, composition, eight service sections and coverage.
The following conclusions were formed before tool-based serialization resumed.

The strongest boundary challenge is whether a log with identity and lifecycle
must be an entity. The frozen registry and draft consistently describe a
reusable pattern whose instances are logical registers. This is coherent. The
inbound registry composition preserves the producer's domain state and leaves
admission, ordering, replay, integrity evidence and retention here. Optional
reference bindings do not silently reintroduce legacy federation composition
or audit inheritance as requirements.

Identity and admission questions separate event keys, local receipts and
positions. Collision, lost acknowledgement and producer handoff cases have
explicit uncertainty or refusal outcomes. Ordering scope and epochs prevent
positions from becoming universal event identity. Neither temporal fields nor
sequence continuity establish causal order or complete capture.

Correction and provenance fields preserve attributed claims. The operations
cannot establish event truth, execute domain transitions or manufacture a
durability guarantee. All six are proposed and unimplemented. Sealing and
verification depend on tested bindings and input evidence. Missing proof is
indeterminate; optional no-proof profiles do not justify a positive assessment.

Checkpoint identity, signature evidence and recipient disclosure remain
separate. Re-encoding and redaction require revised assurance. Inclusion and
consistency are bounded claims, not universal defenses against divergent
histories. Historical source terminology is not used as current algorithm
guidance, and the cited experimental and draft statuses remain visible.

Replay receipts distinguish delivery, acknowledgement and external effects.
Filtered views and expired cursors cannot establish full reconstruction.
Metadata, proofs and counts receive their own disclosure scrutiny. The draft
consumes external policy decisions without taking over identity, access-audit
or federation lifecycle.

Retention is the strongest apparent contradiction with append-only history.
The draft resolves it explicitly: retained admitted records cannot be silently
rewritten, while separately authorized disposition changes availability and
assurance. Residual hashes, tombstones and encrypted payloads are not presumed
anonymous or automatically lawful. Operational execution remains external.

Candidate required flags and object groups are not conditional instance
schemas. Applicability rules, domain-specific legality, runtime atomicity,
security profiles and fixtures remain adoption holds, not completed work.
The direct HTTP record says not attempted, not failed retrieval. Browser
access is not converted into HTTP success or independent source verification.

Sixteen concrete dispositions, four explicit holds and four deferred research
items are recorded in synthesis-plan.json. No finding or function is added
from a waived provider. Confidence remains medium.
