# Frozen boundary and legacy reconciliation

WM-OBJ-008, sequence 331, is an entity: one physical hardware unit. The registry
standalone-mm label classifies the record plane. M8 is the legacy alias; neither
the old conformance label nor the unreviewed supplement is authoritative.

| Legacy or supplement lead | Disposition |
|---|---|
| Hardware unit and device model | Keep unit identity; reference product classification rather than owning a catalogue of types. |
| Only physical thing defined by mutable software | Reject exclusivity. Neither mutability nor connectivity is a universal necessary property here. |
| Main output is data streams | Reject as universal; compute hardware need not expose sensing streams. |
| Exactly one current firmware | Replace with optional component and slot scoped active, staged, recovery or unknown assertions. |
| One current configuration | Keep independently pinned desired and observed profiles with component scope. |
| Serial and network address identification | Qualify aliases by issuer and time; neither alone authorizes a physical identity merge. |
| Hosted sensors and observed-property specs | Keep physical channel capabilities; observation and procedure masters remain referenced. |
| Telemetry bindings | Retain links only; payload, ingestion and collection retention remain external. |
| Host equipment and vehicles | Retain optional unit-side placement references, without host lifecycle duplication. |
| EXTEND physical item M2 | Proposed WM-OBJ-001 binding; reuse its master, ownership, custody and location. No second master is created. |
| Owner-granted maintenance and attestation | Separate local record authority from device command and verifier authority; no function executes maintenance. |
| Measuring instruments are a separate family | Qualify: physical instrument identity can fit this root; legal verification obligations require an additional reviewed profile. |
| Wildcard standards imports and inherited conformance | Reject. Use named edition alignments with explicit conformance holds. |

The relationship ledger currently contains no rows for this model. All 14
findings and seven functions were checked against legacy ownership boundaries
and the proposed outgoing links. They retain unit-side assertions only.
Recognition, direct properties, conditional capabilities, possible actions and
context evidence have explicit coverage. State, desired change, actual event,
reported observation and effective permission are separate.

All local functions are unimplemented proposals with revision and authority
preconditions and refusal outcomes. They cannot issue device commands, execute
firmware recovery, calibrate sensors, appraise attestations, grant permissions,
delete streams, sanitize media or dispose of hardware.
