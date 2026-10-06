# WM-OBJ-022 boundary and supplement review

Sequence 341, Asset Lifecycle Record. The registry is view-candidate with a
VIEW relation to WM-OBJ-001 and COMPOSE relation to WM-ACT-013. The VIEW rationale
explicitly prohibits a second master identity. The research schema has neither
a view entry kind nor a VIEW relation. Use aggregate for the derived record,
and a required REFERENCE to the physical item, explicitly retaining the frozen
VIEW meaning. This is a schema representation decision, not a registry edit.
The local record key identifies a view definition or snapshot only.

Maintenance history is optionally composed through links. A view can exist
before any maintenance occurs. COMPOSE does not make this record the owner of
maintenance execution, status transitions, schedules or work-order identity.
Every finding and function retains that limit. Events, condition observations,
ownership claims and configuration changes retain external master ownership.

No legacy_alias or existing_spec_ref is present. There is no legacy successor
specification to reconcile for this row.

The card supplement dated 2026-10-06 says it is unreviewed and had no new source
readings. It was inspected as a lead, not admitted as a source. Dispositions:

- Accept a consolidated projection of one item as a modeling proposal consistent
  with the frozen relation and lifecycle integration evidence in SRC-007.
- Accept selected maintenance and failure history leads against the SRC-002
  abstract, preserving its sector limitation and source-work authority.
- Qualify asset tag and serial number: issuer namespace, validity interval and
  authoritative item binding are needed; neither label is universally unique.
- Qualify current condition and usage: SRC-006 supports observation context,
  while reset handling, freshness and uncertainty are proposed view controls.
- Qualify ownership chain: SRC-004 separates owning and possessing roles;
  neither a location nor a transaction label proves legal title.
- Reject an implied complete lifecycle from acquisition to disposal when data
  are missing, inaccessible or outside the selected interval.
- Reject automated maintenance or replacement recommendations as a function
  of this model. It prepares evidence; a competent external process decides.
- Qualify append-only history: correction lineage is preserved, but lawful
  retention and payload erasure remain policy-dependent, not perpetual storage.
- Do not infer universal statutory inspection obligations, sector requirements,
  a behavioral definition of every digital twin or financial rules from the card.
- ISO 55000 and ISO 14224 catalogue claims were checked independently. EN 13306
  was not researched or admitted and is not represented as verified evidence.

The five-facet review covers identity/class, view properties, source-backed
recognition and observation, proposed local operations, and context/evidence.
Physical properties are delegated to linked item and observation masters.
Record lifecycle, asset lifecycle and authority to operate remain separate.
