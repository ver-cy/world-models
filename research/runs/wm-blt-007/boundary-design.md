# Frozen boundary and legacy reconciliation

Model: WM-BLT-007 Construction Work. Queue sequence: 291.
Registry identity: vr.wm-blt-007. Legacy alias: U6.
Publication slug: wm-blt-007-construction-work.

The registry's standalone-mm is a catalogue classification. The proposed
subject kind is entity: one construction undertaking keeps its identity across
scope revisions, observations and outcomes. An event records a change to it;
the root is not a single event, a classifier, or the resulting physical asset.
The registry purpose includes construction projects and works in progress.
The project master remains external while this model owns work-specific scope
and evidence continuity. There were no matching explicit relation rows.
All added neighbor bindings are candidate optional references or alignments.

Read inputs: `models/built-environment/U6-construction-and-works.md` and
`card-supplements/world-u6-construction-and-works.json`. The supplement identifies
itself as unreviewed and based on no newly read sources. Neither input is an
admitted primary source. They were not edited.

| Legacy or supplement lead | Disposition |
|---|---|
| Undertaking, permits, stages, progress, inspections, acceptance and defects | Retained as topics after checking primary evidence; enriched with provenance, scope and exceptions. |
| Product graduates from work into a building or network | Rejected as an identity transition. Work and affected assets remain separate; demolition can finish without a new product. |
| Exactly one closing acceptance | Rejected. Zero or many scoped outcomes accommodate open work, partial acceptance and later evidence. |
| Acceptance admits the product into service | Qualified. Contract acceptance, occupancy, commissioning, payment and ownership transfer require separate references. No automatic cross-model event is emitted. |
| Every defect originates in an inspection | Rejected as a mandatory cardinality. A report may come from another attributed observation; formal inspection is optional evidence. |
| Permit or project number identifies the work | Qualified as an alias. Work uses a namespaced master identity independent of those references. |
| Maintenance belongs elsewhere unless permitted | Rejected as a universal test. Classification is scope and profile dependent; a maintenance context may commission a construction undertaking. |
| Do not record commencement without a required valid permit | Rejected as a data-integrity rule. Record the event and authority exception separately; recording cannot authorize continuation. |
| All public works status is disclosable | Qualified by purpose, role, field and artifact access policy. No blanket public access. |
| Wildcard IFC and ISO imports; inherited conformance claims | Rejected. IFC 4.3.2.0 is conceptual alignment only; ISO 19650 clauses and executable conformance remain unverified. |

The seven bundles cover definition, responsibilities, planning, execution,
materials, assurance and completion. Physical measurements are attached to
observations and referenced assets. The undertaking has direct kind, scope,
location and temporal properties but no invented intrinsic mass or dimensions.
Safety and hazardous subjects remain at policy and evidence-reference level.
