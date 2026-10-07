# Frozen boundary and predecessor reconciliation

Queue sequence 349, WM-PLC-006, Point of Interest. The registry `standalone-mm` value denotes its record plane. The subject kind is `entity`: one identifiable POI, independent of its source listings and represented feature.

The registry has legacy alias U7 and references `models/built-environment/U7-address-and-location-referencing.md`. The matching supplement is `card-supplements/world-u7-address-and-location-referencing.json`; it is explicitly unreviewed and based on no newly read sources. Its filename is a legacy slug, not the new publication slug. Both files were read only and are hashed in `input-context.json`.

No relation-ledger rows were found for this model. Proposed neighbor references are candidates requiring pinned boundary review, not newly approved registry edges.

| Predecessor concern | Disposition |
| --- | --- |
| Civic address assignment, thoroughfare naming, postal delivery and registrar mandate | External to WM-PLC-006; reference WM-XCT-010 without inheriting registrar powers. |
| Geocode, precision and reference system | Admit only POI-specific geometry role, observation quality and reference bindings after RFC 7946 and OGC review; generic CRS definitions and transformations remain external. |
| POI category, status and names | Admit as attributed, versioned assertions with explicit unknowns and distinct listing/feature states. |
| Mandatory address link | Reject as universal requirement; a POI can lack a civic address. |
| Indefinite preservation of retired records | Qualify with purpose, retention, sensitive data disposal and minimal permitted tombstones. |
| Subject owner can list or update | Require role-specific mandate, revision control and evidence; ownership assertions alone grant no catalogue write authority. |
| Legacy conformance labels | Do not carry forward. Research validation is not standards or runtime conformance. |

The model separates named place, building or premises, address, organization and event masters. It can describe a line, area, indoor location or historical point of interest. A moving object's continuous trajectory stays outside the boundary. A relocation assertion triggers identity review instead of automatic continuity or automatic replacement.

Six bundles contain 12 layers and findings with 36 distinct questions. These are authored design groups, not copied standard classes. Candidate field groups require nested schemas before executable instance validation.
