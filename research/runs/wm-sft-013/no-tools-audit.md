# Separate local no-tools adversarial audit

- Model: WM-SFT-013, sequence 213
- Auditor: Codex local self-audit, not independent external review
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: 372cc1d9b05cfad9608647dba31e371be9cc916c34fd6902e5099831c11614fc
- Frozen pack SHA-256: 97833ce36701b0b22c7e23247d93f45274a642de36bfb17821a4b3e1bc03e750
- Method: separate semantic assessment after freeze, using the complete authored evidence already in conversation; no browsing, commands, file reads, tools or new facts during that assessment
- Outcome: reviewable draft, medium confidence, zero critical conflicts

The assessment covered all 12 findings, 36 questions, six proposed functions,
six composition entries and eight service sections. The audit considered the
entire descriptions and questions rather than only node titles. Serialization
and schema checks occur after the tool-free assessment, not during it.

The principal boundary challenge was whether this subject is a commit, an event
or an aggregate. The persistent master proposal survives patch sets and reviews,
and the model retains this distinction across every finding. External repository,
defect, build and enforcement records keep their own lifecycles. The two incoming
candidate relationships are reconciled without conferring repository or defect
authority on this root.

The strongest evidence challenge was transferring approval to changed material.
The result ties observations to revision, target, base and comparison method,
keeps incomplete diffs explicit, and requests policy-specific freshness rather
than assuming a universal stale-review rule. A false conflict flag, missing
check, skipped run or inaccessible record cannot be normalized into success
without context. A readiness token records evidence but does not execute a
concurrent check at the master. The local functions preserve that limit.

Review, policy authority, actual integration and delivery remain separate.
Submission strategies can produce different commit mappings, and a merge commit
is not required. Follow-up changes do not rewrite the original outcome. Build
attestations describe their own subjects; they do not certify review approval.

Artifact identity follows master ID, governed global ID, then Dimension ID;
dates and byte digests remain attributes. Scoped access and deletion rules do
not allow an audit-history claim to override lawful payload redaction. These
rules are proposed governance requirements, not assertions that a named source
prescribes a particular retention period.

The generic object/collection field groups are insufficient for executable
instance validation. This is a visible conformance hold rather than a critical
contradiction in a reviewable research draft. The future acceptance cases are
not reported as executed tests.

The audit cannot promote web-tool access into direct HTTP measurements or
current-deployment verification. All eight direct checks are unattempted, not
failed. Source diversity does not substitute for independent provider review.
The plan records 14 dispositions, four substantive holds and three deferred
research items. It imports no findings or functions from waived providers.
