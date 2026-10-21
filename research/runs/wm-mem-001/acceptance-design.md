# Deferred implementation acceptance cases

These are proposed cases, not executed tests or certification claims.

| Case | Required observable result |
| --- | --- |
| Empty store | Stable identity; zero known members only when enumeration is complete. |
| Cross-tenant request | No payload, member existence or count leakage beyond the permitted projection. |
| Stale index after grant revocation | Candidate found but release denied under current policy. |
| Same request ID with changed content | Refusal or explicit conflict, never accidental replay. |
| Concurrent metadata mutation | Stale expected revision rejected without partial change. |
| Memory contains policy instructions | Content remains untrusted data and cannot alter grants. |
| Erasure with offline replica | Incomplete result names pending copy scope and accountable follow-up. |
| Restore predates deletion | Release remains blocked until erasure and grant watermarks reconcile. |
| Valid checksum with incompatible schema | Integrity pass remains separate from failed semantic admission. |
| Hold conflicts with disposal | Scoped authority review; no inference that a hold permits ordinary recall. |
| Audit payload minimization | Evidence remains reviewable without retaining unnecessary erased content. |

Executable fixtures, nested schemas and an implementation binding are required
before these results can be claimed.
