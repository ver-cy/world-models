# Source review for WM-MED-006

Review date: 2026-10-07. Codex inspected selected first-party web content through
the browsing tool. This is claim-level reading, not an independent review,
exhaustive standards reading or direct HTTP measurement. Access timestamps in
the result record the research serialization time on this review date.

All eight admitted URLs returned readable browser content. Direct HTTP requests
were not attempted because the owner reports they are blocked in this sandbox.
No HTTP status, redirect chain or response-body hash was measured locally.
`check_sources.py` uses the completed example's implementation with only the
model ID changed. The coordinator can run it outside the sandbox. A successful
HTTP response would still not verify substantive claims, versions or licenses.

| Source | Inspected location and support | Limit |
| --- | --- | --- |
| SRC-001 | [glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), sections 2.5-2.8, 3.2-3.12 and selected property entries. Asset versions, nonunique display names, coordinate convention, resource links, appearance, animation and extensions motivate descriptor questions. | The displayed document is 2.0.1 dated 2021-10-11 with commit 8e798b02d254cea97659a333cfcb20875b62bdd4. This does not establish the latest edition or support for every extension. |
| SRC-002 | [USD introduction](https://openusd.org/release/intro.html), introduction, composition overview and What can USD do. Supports authored properties, assembly, layer opinions and referenced assets. | Browser title shows 26.08; release URL is mutable. Neither the composition algorithm nor a runtime implementation was tested. |
| SRC-003 | [Stage linear units](https://openusd.org/release/api/group___usd_geom_linear_units__group.html), Detailed Description and API notes. Metric interpretation depends on transformed coordinates and explicit/default stage metadata; mixed metrics need correction. | API page generated 2026-07-17. No source snapshot or executable release pin is archived. |
| SRC-004 | [X3D concepts](https://www.web3d.org/documents/specifications/19775-1/V4.0/Part01/concepts.html), object model, profiles, authored nodes, events and external prototypes. Supports separation of content description from runtime behavior and a recursive-loading concern. | X3D 4.0 / ISO/IEC 19775-1:2023 web text. Selected concepts only, not a complete mapping or implementation assessment. |
| SRC-005 | [X3D lighting](https://www.web3d.org/documents/specifications/19775-1/V4.0/Part01/components/lighting.html), 17.2 and 17.4. Light type, scope and intensity interpretation require the lighting model. | No equation implementation or cross-renderer equivalence claim. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point terms, derivation, revision, attribution and invalidation. Motivates production and conversion evidence references. | Recommendation dated 2013-04-30. Vocabulary alignment does not authenticate an origin, claimant or depicted reality. |
| SRC-007 | [ODRL 2.2](https://www.w3.org/TR/odrl-model/), policies, assets, parties, rules and profiles. Supports component-targeted terms, duties and constraints. | Recommendation dated 2018-02-15. No policy evaluator or legal applicability assessment is supplied. Privacy and disposal choices are local governance proposals. |
| SRC-008 | [glTF-Validator](https://github.com/KhronosGroup/glTF-Validator), README Implemented features and Usage. Supports recording report scope, references, binary checks, options and feature coverage. | Mutable README; executable commit unpinned. The validator itself was not run on a 3D asset. |

The eight sources represent four first-party groups. Sources motivate the
research dimensions, not this exact hierarchy, identifiers, candidate fields or
governance workflow. Those are explicit local modelling proposals. No benchmark
asset, conformance certificate, legal opinion or production runtime was produced.

An OGC 3D Tiles URL was explored but browser retrieval returned an internal error.
It was not admitted as evidence; geospatial tiling and CRS-specific semantics
remain out of the implemented scope. No source body was copied into this run.

## Untrusted supplement reconciliation

The supplement was read as a lead and not edited. Geometry, surfaces, scene
composition, packaging, origin and component rights are supported by the sources
above. Several claims require correction:

- Digital content does have direct properties; dimensions need a coordinate and
  unit context. Actual physical-object accuracy needs separate evidence.
- Node display names and filenames are not stable master identities. An instance
  placement differs from its reusable geometry and its asset master.
- A scene need not include every camera, light, mesh or animation category.
- Interchange formats have different feature, graph and timing semantics.
  Common encoding does not ensure consumer support or visual equivalence.
- Conversion, preview creation and dependency loading are not unconditional
  agent permissions. This draft records evidence for externally authorized work.
- Consent, ownership and publication clearance depend on governing policy and
  jurisdiction. No universal consent rule or legal conclusion is imported.
- The supplement's ISO designation for glTF was not independently established
  in this run and is not asserted. The admitted evidence names the read glTF
  specification directly.

## Boundary and relation reconciliation

The frozen registry lists WM-MED-002 as parent and no legacy alias or existing
specification. The relation ledger returns no rows for WM-MED-006. The proposed
EXTEND relation preserves that parent intent while leaving its generic identity,
rendition lifecycle and storage functions externally mastered. Exact parent
version and schema compatibility remain adoption holds. A same-model REFERENCE
allows a scene to refer to other asset descriptors; it does not mandate recursive
containment. Format and vocabulary ALIGN links are conceptual only.
