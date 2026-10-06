# WM-XCT-015 acceptance design

Research gates: schema and semantic validation, waiver-aware comparison,
frozen-evidence local no-tools audit, valid adjudication plan, synthesis with
zero critical conflicts, and package identity/count/hash/hold consistency.
These gates validate a research package, not a production event register.

Operational adoption requires fixtures for same-key/different-content retries,
lost commit acknowledgements, producer handoff gaps, repartitioned epochs,
late and uncertain times, absent source subjects, conflicting corrections,
stale checkpoints, bad signatures, missing proof inputs, divergent histories,
expired cursors, revoked grants, redaction, compaction, preservation holds,
partial disposal across replicas and register succession. Expected outcomes
must distinguish refusal, failure and indeterminate evidence from success.

No such runtime fixture suite is claimed to have executed in this research run.
