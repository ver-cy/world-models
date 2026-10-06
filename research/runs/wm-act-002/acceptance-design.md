# Proposed acceptance cases

These are review scenarios, not implemented runtime tests or conformance claims.

| Case | Required interpretation |
| --- | --- |
| Performer unknown, agency evidenced | Keep a qualified act assertion without inventing a person. |
| Actorless natural occurrence | Keep the generic occurrence; do not fabricate an Act specialization. |
| Multiple co-performers | Preserve separate role assertions and capacity references. |
| Intransitive action | Permit no direct object under its declared action profile. |
| Scheduled action cancelled before start | Keep the plan/request state outside occurred Act records. |
| Failed attempt | Preserve the actual attempt and distinguish completion from success. |
| Retransmitted envelope | Do not create another act solely because a message was delivered again. |
| Independent retry | Give the actual retry its own occurrence identity and relation evidence. |
| Successful upload | Do not infer successful performance or valid authority. |
| Later outcome and contrary evidence | Preserve observation time and qualified causal claims. |
| Entity derivation used between acts | Reject that direct PROV mapping; require correctly typed evidence. |
| One act cited by multiple steps | Preserve Act ownership and all qualified step references. |
| Restricted participant evidence | Deny dereference and prevent disclosure through metadata or graph links. |
| Corrected attribution with disposal duty | Use parent correction and retention services, preserving only lawful evidence. |

Nested schemas, pinned parent and neighbor bindings, role code sets, test fixtures
and loss-aware round trips are deferred. Research-schema validity does not prove
instance validity, legal compliance or runtime support.
