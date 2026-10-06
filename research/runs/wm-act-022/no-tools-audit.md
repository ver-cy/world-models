# Separate local no-tools adversarial audit

- Model: WM-ACT-022, sequence 240
- Auditor: Codex local self-audit, not an independent provider
- Frozen result SHA-256: db1e4fa85c6ee9ba7537a3b029c420632b9b300f74978f821d8a7d97880af3d5
- Frozen pack SHA-256: b1fe4ae6f44440f134845fd109ab482499ffb44e5044116b6547fef3bd772f42
- Input: complete result, source review, boundary review, comparison, registry
  relations and provider/source limitations in audit-evidence-pack.json
- Method: separate semantic assessment after freeze, using no browsing,
  commands, file reads or other tools during that assessment. Subsequent
  serialization and schema checks use tools. No new facts were added.
- Verdict: reviewable draft, medium confidence, zero critical conflicts

All 12 findings, 48 questions, candidate field groups, 12 artifacts, six
functions, six composition links and eight service sections were considered.
The event boundary is defensible for a bounded run. Record persistence does
not extend execution indefinitely. A planned or cancelled reservation is an
identity reservation, not proof that a PROV Activity occurred. An adapter must
preserve this distinction; no implemented adapter is claimed.

The current registry name and narrow execution purpose control the boundary.
The older Trial label cannot turn the model into a full clinical study.
The six relation rationales remain respected: the result links study design,
hypotheses, observations, datasets, processing and evidence without owning
their revisions, measurements, inference or operational execution.

The strongest amendment challenge is whether a mid-run change silently
replaces the one immutable design release. The proposal expressly keeps the
baseline, appends the observed departure and separately binds an authorized
study amendment's effective scope. A different baseline execution requires a
different run. A future output cannot be pinned before it exists: the baseline
pins inputs and intended context; later output-index revisions pin results.

Readiness and scientific acceptance have distinct owners and meanings.
Missing authority blocks a governed ready assertion but does not suppress
evidence of an unauthorized occurrence. Safety actions occur externally and
must not wait for this record. The supplement's blanket no-properties rule,
universal consent implication and unqualified human stop gate are not admitted.

Attempt lineage distinguishes a repair repeat from a planned replicate,
repeated observation and external processing retry. Failure does not imply no
outputs. Completion does not imply usable evidence or scientific success.
The exchange profile's default success is not silently adopted. The embedded
profile example's older version identifiers are an explicit conformance hold.

Record corrections retain attribution and original assertions. That is not a
mandate for indefinite personal-data storage: scoped retention, lawful
redaction, restricted views and minimal tombstones qualify continuity.
Digests and external source attribution do not certify truth or permission.

Candidate nested fields and proposed functions are insufficient for runtime
validation. They remain clearly labeled proposals. Current law, sector safety,
animal-research protections and legal applicability are not established by
the limited source base. These are operational adoption holds, not unresolved
contradictions that prevent review of the proposed record structure.

No direct HTTP test was performed. Zero measured HTTP 200 responses means
unmeasured status, not eight failed URLs. Browser readings supply selected
claim support only. Claude and Grok were skipped with zero attempts, and this
local audit cannot restore independent second-provider assurance.
