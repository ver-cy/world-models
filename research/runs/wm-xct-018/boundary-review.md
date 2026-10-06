# Boundary and legacy reconciliation

The registry row identifies WM-XCT-018, Registry Federation, as a pattern with
legacy alias R6 and source models/registries-ledgers/R6-registry-federation-and-mirroring.md.
Queue sequence is 225. The row and relationship ledger were read without changes.
The full legacy specification and unreviewed 2026-10-06 supplement
card-supplements/world-r6-registry-federation-and-mirroring.json were read as leads.
Their assertions and provider attributions were not admitted as research evidence.

Pattern is retained: instances bind a graph of independently mastered registries,
not a new universal register. Federation topology, authority allocations, route
policy, mirror discipline, freshness and drift are its distinct responsibility.
The only ledger relation is a candidate incoming REFERENCE from WM-XCT-013,
whose rationale explicitly leaves those concerns here. Every finding and function
was checked against that split. No source entry administration is modeled here.

| Legacy or supplement lead | Disposition in this proposal |
|---|---|
| Authority, linkage and mirroring structure | Retained and extended with explicit completeness, mapping, lineage, trust and withdrawal questions. Source references support concepts, not the old structure as normative. |
| Each fact has one authoritative register | Qualified as an adopting agreement's scoped selection. Competing claims, jurisdiction, field and effective time are explicit; unresolved overlap stays unresolved. |
| Reference rather than uncontrolled copy | Retained as local policy with authorized derived views. Metadata federation standards do not prohibit all copying. |
| A mirror has one source | Applied per source partition. A derived aggregate can have several identified partitions; it never gains authority merely by combining them. |
| Never write changes into a mirror | Qualified: arbitrary source-like edits are prohibited, while controlled refresh and reviewed derived-view revisions are allowed. Source masters are never overwritten locally. |
| Events establish or suspend federation | Retained as evidence-backed link state transitions. A recorded decision is distinct from external activation, delivery or actual removal. |
| Mandatory event-log replay and sealed checkpoints | Rejected as universal requirements. OAI-PMH, snapshot and query bindings are alternatives. Event Register is an optional reference, not mandatory composition. |
| Identity Register R4 | Candidate WM-XCT-016 reference, with the shared legacy alias ambiguity recorded. No account or identity enrollment operations are imported. |
| Mandate A12 | Candidate WM-POL-013 reference for registrar capacity, without issuing or revoking mandates. |
| Audit facet and access references | Use optional evidence bindings to access, audit, provenance and disposition neighbors. Their lifecycle and enforcement operations remain external. |
| Wildcard imports and old conformance labels | Not inherited. Architecture imports lack verified versioned bindings; all executable conformance is held. |
| Reconcile in favor of the source | Qualify by authority scope, comparable revisions, mapping loss and approved disposition. Disputed source authority cannot be resolved by a timestamp or digest. |
| Freshness service contract | Retained as proposed local policy. Observation age, source lag and protocol cache freshness remain distinct. |

All composition links are optional candidate bindings or conceptual alignments;
none pretends to be a pinned runtime dependency. Actual member registry references
are mandatory at adoption even though no particular neighbor package is imposed.
No brand or company is assigned ownership: roles belong to participating registrars.

Required adoption fixtures include authority overlap, cyclic routes, namespace
collisions, concurrent configuration changes, partial harvest, expired cursors,
unknown deletion support, restricted cached views, lossy mappings, stale-use denial,
clock uncertainty, source correction and withdrawal with outstanding downstream copies.
These are acceptance design requirements, not tests claimed to have run.
