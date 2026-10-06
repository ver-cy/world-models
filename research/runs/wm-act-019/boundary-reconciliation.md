# WM-ACT-019 boundary and migration reconciliation

Sequence 239. Root kind: entity. The registry's standalone-mm value is a
registry-plane category, not a research schema subject kind. The root is the
persistent authority-declared incident record, not the raw occurrence, a
warning message, or a response process. This is an authored boundary decision
grounded in the registry relationship contract and the selected sources.

The legacy input is models/events-phenomena/X3-incident-and-emergency.md,
version 0.2.0, alias X3 and namespace world.incidentEmergency. The legacy
supplement is card-supplements/world-x3-incident-and-emergency.json, authored
2026-10-06 and explicitly unreviewed. Both are leads, not admitted primary
sources. Their hashes are recorded in boundary-context.json. Neither was edited.
No claim of previous conformance or provider agreement is carried forward.

| Input assertion | Disposition | Rationale and evidence |
|---|---|---|
| An incident extends the generic occurrence | Replace with reference | The current outgoing WM-ACT-015 relation owns occurrence evidence separately. SRC-001 and SRC-003 distinguish management context from hazardous events. The persistent record has revisions across multiple occurrences. |
| Severity, impact, resolution and review matter | Retain with qualifications | SRC-001, SRC-003, SRC-004, SRC-005 and SRC-008 support the selected concepts. Grades need a pinned scheme; impact remains attributed and uncertain; review is not always complete at closure. |
| A discrete onset is mandatory | Reject | SRC-003 includes slow-onset disaster context. A declared incident can have uncertain or prolonged onset; a situation alone is not sufficient qualification. |
| Alert messages and response operations are locally owned objects | Delegate | WM-ACT-027 and WM-ACT-006 own communication interactions and tasks. Local findings contain references and incident-specific assessments, not transport, dispatch, assignments or execution. WM-ACT-042 is additional candidate process context. |
| Exactly one closure statement | Replace with revisioned decisions | The authored design admits partial progress, retraction, reopening and supersession. SRC-005 supplies a scoped recovery-criteria example; SRC-006 supports revision provenance. No universal mandatory transition graph is asserted. |
| Public alert feeds are open to everyone | Reject as a blanket rule | SRC-002 section 3.2.1 explicitly distinguishes public, restricted and private distribution scopes. A public warning does not expose its incident evidence file. |
| Agents may relay official alerts | Limit to local reference and projection | This draft grants no transmission authority. Message delivery and cancellation remain externally mastered; a local import cannot prove delivery. |
| Named operator has all ownership authority | Qualify | Generic competent authority and accountable custodian roles require a mandate and scope. Joint coordination and infrastructure custody do not erase participant mandates. No commercial owner is assigned. |
| CAP, ISO 22320 and EDXL imports imply conformance | Reject | CAP is a conceptual alignment only. ISO 22320 and EDXL full normative material were not reviewed in this run and are omitted from admitted evidence. No wildcard imports or conformance certification survives. |
| Impact is verified as a boolean | Expand | Separate reported, estimated, assessed, disputed and unknown claims; preserve method, units, measurement reference and counting basis. SRC-003 and SRC-006 support the underlying impact and provenance distinctions. |

Every outgoing registry reference has a matching composition entry and boundary
note: WM-ACT-015, WM-MAT-008, WM-KNW-014, WM-SFT-014, WM-ACT-006,
WM-ACT-027 and WM-ACT-020. Incoming WM-AI-010 and WM-SFT-014 links do not
grant ownership of AI reporting or software defect lifecycles. Bindings are
candidate references with required=false; no runtime import is silently ratified.
All 14 findings and six functions were checked against those ownership limits.
The three dimensions of response work remain separate: external task state,
incident assessment state, and an authorized decision about the incident.

The hierarchy and candidate field groups are proposed research design. Source
references support underlying concepts, not a claim that any source requires
these exact bundles or fields. Nested schemas and operational adoption remain
explicit holds.
