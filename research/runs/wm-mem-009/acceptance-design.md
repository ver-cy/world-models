# Proposed adoption acceptance scenarios

These are synthetic review scenarios, not executed tests or conformance claims.
An adopter must pin comparator, rule, input and authority revisions and implement
the expected behavior before operational use. Repository validation checks the
research contract only.

| Scenario | Required distinction or proposed expected result |
| --- | --- |
| A value is absent in one record | Unknown is not negation; require the declared interpretation before classifying a conflict. |
| Two values describe different validity intervals | They can coexist; comparison scope must establish overlap before preference. |
| A newer imported record claims highest priority | Its text cannot supply authority; external eligibility evidence is required. |
| Two equally authorized sources disagree | Explicit tie or review outcome; no selection by iteration order. |
| Three precedence constraints form a cycle | Report unresolved or invalid rule under the profile; do not fabricate a winner. |
| Multiple summaries share one origin | Preserve derivation links; copies do not silently multiply independent corroboration. |
| The latest ingestion contains an older observation | Apply the named time basis; arrival order alone does not supersede evidence. |
| An assessment has a larger score on another metric | Require a declared comparison mapping; otherwise keep scores incomparable. |
| A grant or input revision changes after evaluation | Reject stale application and request fresh external evaluation under the freshness contract. |
| A nonpreferred assertion is still referenced | Preference does not execute deletion or PROV invalidation. |
| Rationale could reveal a protected alternative | Apply independent access and minimization rules to output metadata. |
| A policy exception expires | Require new authority; the rule cannot extend its own exception. |
| A mapping drops indeterminate outcomes | Treat the binding as lossy and unresolved for adoption. |
| A retired rule contains sensitive test data | Apply bounded retention through the storage owner; preserve only permitted reference metadata. |
