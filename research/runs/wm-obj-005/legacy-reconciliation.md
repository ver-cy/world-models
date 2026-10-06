# Legacy M5 and unreviewed supplement reconciliation

Inputs: models/matter-artifacts/M5-medicine-and-health-substance.md and
card-supplements/world-m5-medicine-and-health-substance.json, read in place.
The latter explicitly states that no new sources were read. Its provider label
is not evidence of an external research pass for this run. Input hashes are in
input-manifest.json. Neither input was edited.

| Lead or legacy claim | Disposition in this draft |
|---|---|
| Product and controlled substance combined root | Narrowed to one human medicinal product definition; non-product substances are excluded. Policy restrictions may be referenced. SRC-001/002/003. |
| Identity, composition, form and strength | Retained as product context, with substance references, basis of strength, presentation state and scoped identity. SRC-001/002/007. |
| Multiple forms/strengths under one undifferentiated medicine | Qualified by the adopting identity profile. Different formulations or strengths cannot be merged merely by name. SRC-002/007. |
| Every medicine must have at least one fully declared active ingredient | Not imposed as a universal research schema constraint. Unknown declarations and specialized product profiles remain explicit gaps. |
| At most one active authorization per jurisdiction | Rejected as an unsupported universal maximum. Decisions carry pathway, scope and territory; conflict review remains possible. SRC-003. |
| Producer and authorization holder are the same owner | Rejected. Manufacturer, applicant, holder, regulator and local steward are separate effective-dated roles. SRC-001/003. |
| ATC or IDMP identifies products and substances interchangeably | Rejected. Classification and identifiers retain their own granularity and versions. SRC-001/005/007. |
| Batch verification confirms genuine, released and non-recalled pack | Rejected as a blanket guarantee. Observation, external verification, batch release and recall evidence are separate. SRC-008. |
| Shortage alternative permits substitution | Rejected. Notice indexing does not authorize a clinical decision. SRC-010 and the clinical boundary. |
| Safety signal describes a proven adverse effect | Rejected. Preserve attributed assessment and uncertainty. SRC-009. |
| EXTEND world.tradableGood / M3 | Not inherited. Registry successor WM-OBJ-003 is a Tradable Offer / Commodity view. Use optional reference; product-type alignment is a separate candidate. |
| M1 material reference | Resolve medicinal ingredient identity toward candidate WM-MAT-001 Chemical Substance; no raw-material lifecycle imported. |
| M2 physical item and health cluster references | Preserve pack and clinical separation with WM-OBJ-001 and candidate WM-ACT-048 references; exact runtime versions remain unpinned. |
| Wildcard imports and legacy conformance claim | Rejected as evidence of conformance. All mappings are conceptual and require pinned profiles and fixtures. |

No direct incoming or outgoing WM-OBJ-005 row was found in the relationship
ledger at capture. Candidate composition links above are design proposals.
The registry field standalone-mm classifies a record plane; entity describes
the persistent product-definition subject. A collection of linked documents
does not by itself change that subject into a batch, event or clinical record.
