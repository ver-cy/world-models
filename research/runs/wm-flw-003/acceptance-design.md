# Adoption acceptance cases

These are proposed acceptance cases, not executed runtime tests. The package
contains a research schema and candidate fields, not a traceability engine.

| Case | Required outcome before adoption |
| --- | --- |
| Two suppliers reuse the same lot code | Separate issuer-scoped identities; no silent merge. |
| Mixed ingredients produce several lots | Possible contribution and quantity uncertainty stay explicit. |
| Cases join or leave a pallet | Time-bounded containment; no invented material transformation. |
| A regulatory profile calls repacking a transformation | Keep its classification separate from physical/event-schema semantics. |
| Sensor outage with one passing sample | Unknown exposure remains; no automatic release. |
| An early event arrives after a later event | Preserve event time and record time separately and revise derived views. |
| Partner denies access to a trace segment | Return a restricted gap, not a complete trace. |
| Recall affects shared conditions outside known genealogy | Permit separately evidenced scope expansion by authorized assessment. |
| Notice sent but recipient unconfirmed | Dispatch, receipt and implementation remain separate states. |
| Quantity inputs mix net mass and unit counts | Refuse unqualified balancing until a reviewed conversion basis exists. |
| Record retention expires during a legal hold | Preserve required evidence; no premature deletion. |
| Personal payload can lawfully be disposed after hold closure | Delete through the records service and retain only lawful minimal continuity. |

Operational adoption also requires source/version verification, food safety and
legal profile review, identity fixtures, signed-off nested schemas and tested
exchange mappings. Structural research validation alone does not satisfy them.
