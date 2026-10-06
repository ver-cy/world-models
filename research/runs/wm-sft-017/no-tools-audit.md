# Separate local no-tools adversarial audit

- Model: WM-SFT-017, queue sequence 215
- Auditor: Codex, local self-audit; not an independent provider
- Frozen result SHA-256: 0923b86f40101a11daff533a521433618194acfd6f279a08b6e4865682ac6162
- Frozen evidence pack SHA-256: 195bdf09a90bcac97242191353dcc285ce6f3f3495c5aee38e0269e9208ad932
- Input: the frozen result, context, comparison, source review and source-check limitations already present in the research context
- Mode: separate semantic assessment after freeze; no browsing, commands, file reads or other tools during assessment; no new facts added
- Outcome: accept a reviewable draft, zero critical conflicts

All 12 findings, 36 questions, six proposed functions, nine composition links
and eight service sections were challenged against the declared boundary.

The strongest root challenge was whether metrics, logs and spans imply an
aggregate, event or stream. The proposal consistently defines an information
record for a single typed observation. It does not claim that one trace ID
identifies all records, that a metric name identifies a point, or that a whole
trace/stream shares the root lifecycle. Entity is therefore defensible. The
standalone-mm registry value is not a subject-kind enum.

Resource and consumer bindings preserve external masters. The endpoint ledger
edge remains inbound. Its proposed optional backlink neither reverses ownership
nor authorizes endpoint exposure changes. Runtime, deployment, commitment and
incident links are proposals, not verified executable bindings.

Metric and log findings preserve distinct payload interpretation. Span context
cannot authorize access. Source time may be missing; the time finding does not
silently substitute ingestion time or imply clock accuracy. Selection evidence
does not assume a universal probability or make silence proof of health.
Delivery qualifications distinguish receipt scope, partial outcomes and
per-record uncertainty without adding export or retry execution.

Derived views preserve input references and loss reports. Digest integrity is
not truth, and the access rules do not treat hashes as anonymous identifiers.
The retirement operation records an authorized decision; it does not claim to
delete every external copy. Historical continuity remains subject to retention
and minimal lawful tombstones, rather than perpetual payload storage.

The candidate nested objects are intentionally insufficient for executable
instance validation. Conditional metric/log/span fields, unknown-state
vocabularies and versioned neighbor bindings require profile schemas and
fixtures. This is a material operational-use hold, not a contradiction in a
research draft. No runtime or protocol conformance is established.

Ten selected primary documents do not constitute ten independent reviews.
Browser text supports selected distinctions; direct HTTP was not attempted.
Zero measured HTTP 200 responses cannot be reported as ten failed requests.
Living documentation versions and selected-retrieval limits remain visible.
The unreviewed supplement is neither a provider pass nor authoritative evidence.

The plan makes 12 dispositions, retains five substantive holds and adds no
findings or functions from a waived provider. Confidence remains medium.
