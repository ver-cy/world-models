# Acceptance design

Structural checks use the repository validator and adjudication plan schema.
Package checks bind the frozen evidence, synthesis digest, counts, complete
structure, service rules, review state and holds. These are artifact checks,
not instance-level runtime tests.

Deferred behavioral fixtures must include:

1. Minutes without recording, approval not required by profile, and no outcome.
2. Partial transcript with two overlapping speakers and unknown identity.
3. Generated fluent but unsupported text rejected as verified speech.
4. Media offsets lacking a wall-clock origin, retaining unknown absolute time.
5. Approval referencing an older revision, refusing promotion of corrected text.
6. Later factual correction linked without rewriting what was originally said.
7. Redacted translation with metadata, indexes and source links checked for leaks.
8. A retired record whose original payload was lawfully erased, with only
   permitted minimal lineage retained and no fabricated recoverability claim.
9. A task mentioned in minutes without authority to create or execute that task.
10. Lossy timed-text export that cannot round-trip approval and correction fields.

These fixtures are not implemented or reported as passed. Implementation and
qualified profile review remain holds.
