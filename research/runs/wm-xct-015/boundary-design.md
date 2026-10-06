# WM-XCT-015 boundary and legacy reconciliation

Sequence 224. Retain registry entry kind `pattern`: this is a reusable contract
for domain event registers. Each adoption has a logical register identity and
may have several streams, partitions or successor epochs. It is neither a
single occurrence nor an assertion that the register contains all reality.

The only frozen relation is an inbound candidate COMPOSE edge from WM-XCT-013.
That producer retains registry state and change meaning. Event admission,
ordering, replay, integrity evidence and retention remain here. The proposed
backlink in composition is a reference, not a reversal of ownership. No atomic
producer-state-plus-event handoff is assumed.

The registered legacy input is `models/registries-ledgers/R3-event-register.md`
version 0.2.0. Its navigation successor `world-r3-event-register` supplement is
dated 2026-10-06, unreviewed and explicitly says that no new sources were read.
Both are untrusted migration leads. Neither is an admitted primary source or
an external provider result. Original input hashes are in input-provenance.json.

| Legacy or supplement claim | Disposition |
|---|---|
| Capture, ordering, integrity and consumption are coherent concerns. | Retain as concepts with new primary support; add explicit mandate, disposition and continuity questions. |
| Exactly one log per domain. | Reject as a universal constraint. A logical register can use scoped partitions and several domain logs. |
| Event identity is log plus sequence. | Separate producer assertion identity, local admission identity and position. Preserve copies and retries without inventing new occurrences. |
| Events have one or more subject links. | Qualify. An adopted domain profile may require them; the envelope example does not require a subject for every event. |
| Sequence is globally continuous and means event order. | Qualify by stream, partition, epoch, visibility and retention. Do not infer occurrence time, causality or complete capture. |
| Every checkpoint has exactly one public proof. | Reject. A profile may have no proof yet or several evidence objects; disclosure has its own authorization. |
| Hash chain and Merkle proofs are interchangeable. | Separate representations, algorithms, commitments and proof types. The old RFC reference is superseded as a source lead by RFC 9162, whose experimental and certificate-specific scope remains explicit. |
| Immutable history permits no deletion. | Reject as an absolute rule. No silent rewriting of retained history; separate approved disposition can remove content and reduce replay or verification capability. |
| Compaction always retains useful hashes and proofs. | Reject as a guarantee. Record component inventory and the exact capabilities lost. Residual metadata is not presumed anonymous. |
| Federation composition and audit inheritance are universally required. | Defer. Preserve optional references to separately owned identity, audit and federation capabilities; only the frozen registry relation is recorded as an existing candidate. |
| Existing conformance labels are established. | Not admitted. No executable instance schema, proof verifier or runtime conformance test is supplied. |

The hierarchy is an authored research proposal. Source IDs on local questions
and contracts indicate their conceptual grounding, not an external mandate for
the proposed field names, cardinalities or six operations. Owners are roles.
Physical dimensions are inapplicable to the pattern; logical state, time, range,
observations and capability limitations remain direct properties.
