# Separate local no-tools adversarial audit

- Model: WM-FLW-007, sequence 304
- Auditor: Codex local self-audit, not an independent provider
- Frozen result SHA-256: 2589790cfc3d728882f774de170fb977efdf7062c9e6dacb194877abb55ec7c8
- Frozen evidence pack SHA-256: 1c45a0b724a4f1fad130139cf9fd80d33ffb11a05c93f4c3ff32a14bb40c227e
- Assessment: separate reasoning phase after audit-freeze.json, with no browsing, commands, file reads, external provider calls or new facts during that phase
- Subsequent tool use: serialization, plan-schema verification and deterministic synthesis only
- Outcome: accepted as a noncanonical reviewable draft, zero critical conflicts

The audit assessed all 14 findings, 42 questions, seven proposed functions,
composition links, eight service sections and declared omissions against the
frozen context. Fifteen dispositions are recorded in synthesis-plan.json.

The strongest challenge was whether Passenger Mobility denotes an unbounded
field, a single trip or a governed service aggregate. The explicit scope key,
component mandates and independently versioned service concerns support the
aggregate choice. The frozen registry's standalone-mm value is a different
classification axis. WM-FLW-009 parentage does not authorize a duplicate generic
journey master: service occurrence assertions and optional journey-leg bindings
remain narrower than owning the journey lifecycle. WM-FLW-010 path references,
physical assets, persons and financial instruments also retain external masters.

The network findings correct the legacy conflation of line and ordered pattern.
Calendar questions retain service-day offsets and timezone ambiguity. Flexible
offers cannot imply bookings, and operational evidence cannot turn no data into
observed punctuality. Advisories have bounded approval scope and no dispatch
effect. Boarding accessibility, pathways, vehicle accommodation and disruption
evidence remain independently qualified.

Fare operations produce a local explanation only, with no eligibility decision,
payment, ticket or binding quote. Ridership questions require denominators and
methods, preserving boardings versus people. The supplement's anonymity and
disclosure-floor shortcuts are rejected. Recipient-specific risk assessment,
purpose and retention protect external journey references. Minimal lawful
tombstones do not require indefinite personal payload retention.

All seven operations are proposals with preconditions, refusal results and local
effects. The candidate object groups are not executable instance schemas, and
conceptual external alignments do not establish conformance. Coverage marked
covered describes the research questions, not proven deployment readiness.

Source access is limited to selected official web content. Direct HTTP was not
attempted under the owner-reported restriction, so no source status was measured.
Normative standard parts, immutable revisions and legal applicability are open
holds. The audit cannot supply missing source verification or impersonate waived
providers. These are transparent draft limitations, not unresolved contradictions
that prevent local reviewable publication.
