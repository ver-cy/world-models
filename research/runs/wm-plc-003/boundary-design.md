# Frozen boundary and legacy reconciliation

Exactly WM-PLC-003 Water Body, sequence 347. Subject kind: entity. The registry
standalone-mm value is a record-plane classification, not a subject-kind enum.
The current relationship ledger has no rows involving WM-PLC-003. Proposed
neighbor links therefore remain optional candidates pending version binding.

The registry points to models/planet-nature/P3-water-body-and-hydrology.md with
legacy alias P3. That legacy input and the unreviewed 2026-10-06 supplement at
card-supplements/world-p3-water-body-and-hydrology.json were read, not modified.
They are design leads, not independent evidence or provider research.

| Legacy or supplement proposal | Resolution |
|---|---|
| Hydrography, regime and quality | Retained as concerns, reorganized into six proposed bundles with source references and qualified questions. |
| Aquifer treated as water body | Corrected: the root can represent a groundwater volume; geological host units and their rock properties remain external. SRC-002 and SRC-008 support this distinction. |
| Every body drains to one catchment and one downstream body | Rejected as a universal cardinality. Scale, realizations, multiple or absent links and changing directions require qualified evidence. SRC-001, SRC-002 and SRC-005 supply conceptual context. |
| All readings belong to one station | Rejected as a universal rule. Store actual sampling support and procedure; do not require a station for every result. |
| Identity always survives course changes | Qualified: ordinary states do not create new IDs, but splits, merges and redelineation require an attributed identity decision. |
| Aquifers recognized only through wells and springs | Not admitted. Recognition evidence and uncertainty are recorded without an exhaustive detection claim. |
| Omit all provisional values from public river views | Replaced with policy-qualified disclosure and visible quality/freshness labels; source product status must survive projection. |
| Wildcard standard imports and legacy conformance label | Not inherited. Conceptual mappings only; pinned implementations and conformance tests remain a hold. |
| Abstraction, supply, infrastructure, weather, soil, ecosystems and hazards | External masters, with body-specific references and reported terms only. F4 maps here to Water Supply, not food supply. F6 maps to Emission for discharge evidence, not a sustainability-claim model. |
| Flood warnings and official reclassification | External authority owns these actions. All six local functions are proposed record operations, not physical controls or regulatory decisions. |

Groundwater, sea and wetland coverage is deliberately qualified. The root is
not an entire catchment inventory, a geological model or an operational warning
system. Detailed marine, wetland, cryosphere, karst and low-flow profiles remain
research gaps. Stewardship is expressed as roles without a corporate owner.
