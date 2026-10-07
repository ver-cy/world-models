# WM-PLC-008 boundary decision

Queue sequence 351, Airspace, registry vr.wm-plc-008. The registry describes
defined volumes with limits, classification and access rules. Its
standalone-mm value is a registry-plane classification, not a research entity
kind. One persistently identified airspace feature is an entity even when its
geometry has several components and its properties vary over time.

The registry has no legacy_alias, existing specification or relationship-ledger
edges. There is no legacy specification to reconcile. Every composition link
in this draft is an optional candidate or external alignment, not a ratified
registry edge. Weather, surface jurisdictions, other airspaces, responsible
organizations and source publications retain separate masters. AIXM references
support these distinctions, not the proposed repository bindings themselves.

The 2026-10-06 card supplement was read as unreviewed preparation. Its useful
leads - volume definition, classification, activation, UAS conditions and
responsibility - were checked against the sources in source-review.md.
The following claims were qualified or excluded:

- No mandatory class or single controlling unit for every airspace feature.
- A published designator or notice identity is not necessarily a persistent
  feature key. Notice, feature and revision identity remain distinct.
- A fixed WGS 84 assumption is not imposed on every source or projection.
  Reference systems, axis order, units, accuracy and derivation must be stated.
- Pressure, terrain and mean-sea-level references cannot be converted by unit
  scaling alone. The draft records missing inputs and refuses unsupported
  conversion; it implements no conversion engine.
- Airspace rules are evidence about applicable use. They do not determine a
  particular flight's permission from a class, map colour or missing notice.
- No operational path checking, geofencing, activation command, clearance or
  aircraft control function is admitted. Local record operations are proposed.
- Airspace stewardship, regulatory authority, service responsibility and
  territorial rights are separate. Geometry does not prove sovereignty.
- The named ICAO annexes and ED-269 were not read and are not admitted sources.
  EASA references to ED-269 do not establish conformance with its full text.

Direct properties are geometry, reference systems, designation, scoped rules
and time assertions. A feature is recognized through authoritative records,
not visible atmospheric markings. Conditions inside the volume and physical
material properties belong elsewhere. Boundary, stale-status, mapping and
permission errors are modeled as refusal or unknown outcomes.

Source citations support domain concepts. The hierarchy, candidate fields,
record policies and six proposed functions are local design inferences. They
are not asserted to be prescribed by any cited authority.

All writes are confined to this run and publications/wm-plc-008-airspace/.
No shared queue, registry, supplement or checkpoint is updated. No Git command,
external provider invocation, server action or deployment is part of this run.
