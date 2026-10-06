# Frozen boundary and legacy reconciliation

WM-OBJ-006, sequence 330: one equipment or machinery unit, including industrial,
household, manually operated and disconnected units. The root is an entity with
identity continuity. The registry's standalone-mm is a record-plane category,
not the subject-kind enum. Assemblies may reference other units without making
every root a fleet or installation aggregate.

Registry legacy alias: M6. Input: models/matter-artifacts/M6-equipment-and-machinery.md.
Supplement: card-supplements/world-m6-equipment-and-machinery.json, authored
2026-10-06 and explicitly unreviewed. Both were read as leads and left unchanged.
The relationship ledger contains no row for this model. The following links are
proposed reconciliations, not claims of newly registered relations.

| Legacy or supplement claim | Disposition |
| --- | --- |
| Working unit with identity, configuration, rating, use and assurance | Retain as broad design, grounded by selected machinery, observation and work-equipment sources. |
| Machine model object inside the unit model | Reference WM-OBJ-002 product type; do not own its catalog lifecycle. |
| EXTEND M2 physical item | Conceptual specialization of WM-OBJ-001 using the same master identity. Executable inheritance and pinned release remain held. |
| M8 device and M7 vehicle links | Keep references/alignment to WM-OBJ-008 and WM-OBJ-007. One physical identity can support several subject roles. |
| Broad M1 material and P1 place aliases | Use explicit adopting-profile locators. Do not equate a broad old alias with one narrower present registry successor. |
| Exactly one current maintenance state | Reject as a complete truth claim. Distinguish reported operating state, maintenance due status, restrictions, evidence freshness and authorized release. Allow unknown and disputed assertions. |
| One or more capability ratings | Qualify. Unknown or absent ratings can be represented; operational suitability cannot be inferred. |
| Parent machine has maximum cardinality one | Do not universalize. Physical containment must be acyclic, but functional and temporary associations can follow other hierarchies. |
| Certificates represent current safety | Reject. Document kind, subject scope, configuration match and applicable regime matter. No universal certificate or expiry is required. |
| Unit recognized by maker, model and serial | Qualify by issuing scope and evidence. Similar appearance and unscoped serial cannot merge units; provisional identity is possible. |
| Owner automatically stewards every record | Qualify by adopting-Dimension authority. Legal owner, custodian, operator, maintainer and record steward differ. |
| Agent can report fit-to-run or certificate validity | Limit to attributed, scoped review evidence with freshness and unresolved restrictions. No autonomous certification or physical release. |
| Named events automatically happen when local records change | Reject. Store attested external event references; local mutation never operates equipment or changes legal rights. |
| Legacy conformance label and wildcard imports | Not admitted. No current conformance proof, full ISO text, dictionary license or implemented binding was reviewed. |

The five facets are explicit: identity/class, direct physical properties,
recognition/observation, capability/state/actions, and context/evidence.
Equipment hazards and controlled-use subjects remain at policy level.
All functions are proposed local record operations with refusal conditions.
No owner is represented by a fixed brand or company name.
