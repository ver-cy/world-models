# Future implementation acceptance cases

These are review scenarios, not executed runtime tests. Only research schema,
semantic structure, audit binding and package consistency are validated here.

| Scenario | Required outcome |
| --- | --- |
| Rival overlapping claims | Retain both identities, sources and qualifications; select neither by default. |
| Shelf and water-column regimes share a footprint | Keep legal domains and rights separate. |
| Missing or incompatible coordinate reference system | Refuse usable geometry or return an indeterminate diagnostic. |
| Point on an uncertain limit or antimeridian seam | Preserve boundary uncertainty; do not issue permission. |
| Incomplete boundary made to look like a polygon | Identify artificial closure; do not present it as a legal limit. |
| Coastal observation changes | Refer the legal change rule; do not automatically move legal boundaries. |
| Corrected chart with unchanged legal regime | Create a depiction revision without creating a new zone. |
| Partial delimitation and provisional arrangement | Apply status by segment and domain, retaining unresolved scope. |
| Source publication or deposit | Record evidence without inferring recognition. |
| Date-only legal source | Preserve date precision; do not invent an exact instant. |
| Artificial installation or disputed island classification | Require qualified external feature evidence; do not infer entitlement. |
| Missing national dataset coverage | Do not infer high seas or the Area by subtraction. |
| Lossy exchange drops objections or effective time | Report loss and refuse unqualified equivalence. |
| Source payload subject to lawful deletion | Follow retention and holds; preserve only lawful minimal lineage. |
