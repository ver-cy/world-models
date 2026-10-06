# WM-ACT-013 boundary and legacy reconciliation

Sequence 235, Maintenance, registry ID vr.wm-act-013, legacy alias K11. The
subject kind is entity: one persistent asset-scoped maintenance record. The
registry value standalone-mm classifies the registry plane, not subject kind.
The root survives changes of plan, maintainer, order and individual intervention.
It can be incomplete or dormant and is not an entire portfolio programme.

The incoming candidate WM-OBJ-022 COMPOSE edge is retained as a possible
maintenance-history projection. It does not duplicate the asset master or
force maintenance-record containment for every asset. A system may be the
maintained asset only when its boundary is explicit; component links do not
silently turn the root into a portfolio.

The registered legacy specification and the 2026-10-06 unreviewed supplement
were both read. Hashes and exact input paths are in registry-context.json.
They suggest useful questions but are not evidence for any admitted claim.

| Input concept | Disposition |
|---|---|
| Standing upkeep history | Retain as a proposed asset-scoped record, informed by the lifecycle and work-history source context. |
| Root EXTEND of a generic act | Reject as root inheritance. A maintenance intervention can align with an activity; the continuing record is not that event. |
| Asset owner owns every record and controls all access | Qualify. Record custody, asset rights, delegation and applicable disclosure duties need distinct evidence. |
| Every order is planned by a programme | Reject mandatory cardinality. Unplanned and emergency work remains representable without invented prior authorization. |
| One condition delta per act | Reject mandatory one-to-one mapping and implied causality. Evidence can be absent, incomparable, unchanged, adverse or associated with several acts. |
| Every used item has a supplier lot | Qualify by part and sector profile. Missing or inapplicable traceability must be visible. |
| Latest condition is the current truth | Reject. Preserve observation time, uncertainty and contradictory evidence. |
| Work completion and asset return to service | Separate actual-work claims, inspection evidence, authorized use decisions and actual use events. |
| Existing conformance label and wildcard imports | Do not inherit. Public abstracts and conceptual alignment do not establish executable conformance. |
| EN 13306 terminology | Deferred until an authoritative version can be reviewed and mapped. |

The resulting proposal has seven bundles, fourteen layers and findings, and
forty-two questions. Candidate object groups are intentionally not executable
instance schemas. All seven functions are proposed local record operations,
not implemented physical controls or external write authority.
