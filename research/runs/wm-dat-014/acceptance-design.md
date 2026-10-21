# WM-DAT-014 acceptance design

These are proposed instance acceptance cases, not executed instance tests.
Repository research validation checks the research structure separately.

| Case | Required profile outcome |
| --- | --- |
| Same label in two schemes | Preserve qualified identities; do not merge. |
| Reused code in a later scheme revision | Require version-aware resolution and an explicit mapping decision. |
| Flat typed domain with no hierarchy | Allow when the profile declares flat mode. |
| Multi-root hierarchy | Preserve all permitted roots without manufacturing a total member. |
| Diamond graph with two paths to a leaf | Preserve topology and withhold additive roll-up until the metric contract resolves duplication. |
| Cycle valid under bare SKOS semantics | Report failure only against an explicit acyclic analytical profile; do not misstate SKOS. |
| Missing parent or ambiguous occurrence | Return unresolved topology; never silently attach to a default root. |
| Ragged hierarchy with skipped level | Distinguish formal level from graph depth and retain path context. |
| Unknown, suppressed and not-applicable values | Preserve different states; do not turn them into zero. |
| Partial domain extract | Mark scoped incompleteness; absence is not global non-membership. |
| Historical correction ingested later | Separate effective applicability and recorded time; use the requested as-of policy. |
| Overlapping validity intervals | Resolve by an explicit qualified policy or return ambiguity. |
| Fiscal period or date-only member | Preserve calendar and precision; do not invent an instant. |
| Non-additive measure or overlapping groups | Return forbidden or unknown without adequate metric contract evidence. |
| Lossy crosswalk | Preserve direction, split/merge and unmapped cases; no identity collapse. |
| Stale patch base | Refuse mutation and preserve current revision. |
| Sensitive filtered path | Mark partial view without revealing hidden member identity or counts. |
| Retired referenced revision under a hold | Block destructive disposition until authorized dependencies and holds are resolved. |

Required future evidence includes nested schemas, deterministic topology and
temporal checks, pinned evaluator reports, exchange round trips and disclosure
profile review. No aggregation, deletion or query engine is supplied here.
