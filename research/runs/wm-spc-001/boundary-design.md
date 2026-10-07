# WM-SPC-001 boundary and legacy reconciliation

Sequence 392, entity subject kind. The registry value standalone-mm classifies
the record plane, not the research schema entry-kind enum. The root is one
artificial space object, not a catalogue, orbit, mission or space environment.
Legacy P11 version 0.2.0 and the unreviewed 2026-10-06 supplement were read as
leads. No legacy conformance or provider-review claim is inherited.

| Input assertion | Disposition |
|---|---|
| Identity survives fragmentation | Reject if interpreted as all fragments sharing one identity. Preserve the parent record and create distinct fragment identities with qualified parentage. SRC-004 supports this distinction. |
| International designator and satellite catalogue number are required | Qualify. Use catalogue-independent master identity, with provisional identity and optional issuer-qualified aliases. Missing registration or tracking does not exclude an object. |
| objectLaunched means reached orbit and entered catalogue | Reject conflation. Launch, successful insertion, detection and cataloguing require separate evidence. |
| Latest orbit replaces prior epoch | Qualify. Preserve competing attributed solutions; purpose, validity and evidence determine selection, not ingestion order. |
| Every object is owned by its operator | Reject. Owner, operator, custodian and state roles are separate assertions; none is a fixed brand or company owner. |
| Payloads and registrations universally have 1:n cardinality | Reject mandatory cardinality. A fragment can have no known payload, mission or filing. |
| Space weather and debris environment are owned here | Narrow to object-specific external context links. Population models and environmental products remain independently mastered. |
| Automatic screening, alerts and public risk briefs are allowed | Narrow to local evidence indexing and authorized view preparation. No computation, delivery, command or legal filing capability is implemented. |
| Wildcard source imports and prior conformance labels | Reject. Selected issues support conceptual alignment; pinned mappings and conformance tests remain holds. |
| WM-SPC-004 candidate CONTAINS WM-SPC-001 | Accept mission association, preserve distinct subject roots and unknown mission cases. The current model does not absorb mission planning or require a mission. |

The current publication has a new slug, wm-spc-001-space-object-orbit. The legacy
card, supplement and shared registry remain unchanged. Deep-space and specialist
profiles are explicitly incomplete.
