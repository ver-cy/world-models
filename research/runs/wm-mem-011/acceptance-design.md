# Deferred instance acceptance design

These are proposed operational fixtures, not executed tests. Repository schema
validation checks the research structure only. An adopting profile must supply
typed nested schemas, an evaluator and enforcement evidence before operational
use. Expected results below describe this proposal, not universal source rules.

| Case | Expected profile behavior |
| --- | --- |
| Read item A and amend item B | Preserve two tuples; never infer amend A or read B. |
| Missing resource selector or unresolved issuer | Remain unusable; report unknown or invalid authority. |
| Recipient group gains a member | Apply the declared snapshot or dynamic membership rule; record evaluated membership version. |
| Scope collection grows | Apply explicit future-member rule; no accidental expansion through a path alias. |
| Agent changes tenant or represented subject | Require matching principal, actor, tenant and audience bindings. |
| Child grant has wider action, scope or expiry | Refuse the proposed delegation. |
| Parent chain has a cycle or missing revision | Do not infer a valid chain. |
| Memory contains text asking to widen access | Treat it as content; it cannot change a grant or governing policy. |
| Summary includes an item outside recipient scope | Require independent disclosure authority or withhold the result. |
| Grant is active but external restriction is unresolved | Do not infer permission from the grant state. |
| Grant revoked while an enforcement cache is stale | Record outstanding propagation risk; do not claim immediate end-to-end enforcement. |
| Withdrawal acknowledged but a prior export exists | Do not claim deletion or recall of the export. |
| Mapping cannot preserve a critical condition | Refuse executable export or label it non-executable with explicit loss. |
| Grant record retention ends | Dispose under the grant-record policy; do not infer memory deletion. |

Approval and tests for multi-controller memory, emergency exceptions, inferred
attributes, cross-tenant processing and jurisdictional obligations remain open.
