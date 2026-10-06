# Food Product boundary and reconciliation

One persistent food product-definition entity is the root. A revision has
market, formulation, packaging and effective scope. The source registry calls
this standalone-mm, which is a registry-plane value rather than the research
schema's subject-kind enum. Entity is appropriate even though its referent is a
product type rather than one physical pack. The model is not a food classifier.

No WM-OBJ-004 edge was found in the relationship ledger. Proposed neighbor links
are explicitly candidates, not new registry commitments. The M4 legacy input
and 2026-10-06 unreviewed supplement were inspected; hashes are captured in
input-context.json. Neither is admitted as primary evidence.

| Legacy or supplement proposal | Disposition |
|---|---|
| Product class with coupled composition, nutrition and safety context | Retained as the root, with evidence-backed declarations and scoped external safety links. |
| Embedded foodBatch | Replaced by external lot-to-revision bindings. Production, inventory, custody and actual item condition remain externally mastered. |
| EXTEND legacy M3 tradable good | Rejected as automatic inheritance. Current WM-OBJ-003 is a market view; generic product-definition alignment instead points provisionally to WM-OBJ-002. |
| Mandatory GTIN plus named commercial owner | Rejected. Master namespace identity permits loose food and local codes; operator and stewardship roles require evidence and do not prescribe a company. |
| Every food has an ingredient list and durability rule | Qualified by market, product category and evidenced exceptions. Missing is different from exempt. |
| Exclude raw agricultural crops before processing | Corrected: plants before harvest are outside this chosen boundary, but harvested unprocessed human food can be inside. |
| Food components always reference chemical substances | Qualified: complex food ingredients need appropriate food/material vocabulary references. |
| Expiry automatically makes food unsaleable | Rejected as a universal transition. Best-before and use-by differ; actual lot marking, conditions and applicable rules are required. |
| Safety status says whether food is currently safe | Replaced by attributed declaration and notice evidence; no computed safe-to-consume flag. |
| Consumer view omits all batch and supply data | Qualified: do not omit lot, date or notice qualifiers needed to interpret required safety information. |
| Recall broadcasting and production events | External processes only. Local functions record evidence and prepare projections without sending, issuing or closing anything. |
| FoodOn/INFOODS/Codex wildcard imports and conformance label | Rejected. Selected concepts support proposals; release pins, schemas and conformance require later review. Codex full text was not retrieved. |

Physical properties are relevant: food form, nominal net quantity, nutrient
basis and sample measurements are represented with units and evidence. A
product-level nominal value is not an observation about every pack. Recognition
uses label and barcode observations but permits ambiguity. Instructions express
intended use and conditions, not verified capability or permission to actuate.

Open profile areas include specialist food categories, current legal
consolidations, sector-specific safety criteria and operational conformance.
These are visible holds rather than universal claims hidden in optional data.
