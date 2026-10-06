# Boundary and legacy reconciliation

WM-ACT-004, queue sequence 230. Registry name: Service Definition; Service is an
alternate name. Root kind: entity, meaning a persistent definition with identity
across revisions. The registry standalone-mm value describes the catalogue
plane, not the research entry-kind enum. The package slug follows the registry:
wm-act-004-service-definition.

The service definition owns its outcome, intended consumer scope, accountable
provider binding and contextual description. A definition can exist before it
has offers, channels, requests, subscriptions or deployments. Required candidate
fields describe a usable profile, not evidence that any instance is complete.
Provider transfer can preserve identity only after an explicit continuity
decision. Physical output or equipment properties belong to referenced objects.

The six outgoing ledger references remain strict ownership boundaries:

| Target | Local surface | Excluded ownership |
| --- | --- | --- |
| WM-ORG-001 | Qualified provider-role binding | Organization identity and lifecycle |
| WM-ACT-003 | Workflow definition reference | Workflow execution and state |
| WM-ECO-022 | Subscription reference | Entitlement period, renewal, consumption and billing |
| WM-ACT-021 | Request/case reference | Intake, handling, acceptance, resolution and closure |
| WM-SFT-016 | Quality objective or evaluation reference | Target evaluation, breach and error-budget lifecycle |
| WM-MAT-008 | Claim-to-observation binding | Observation identity, value, method, time and uncertainty |

The inbound WM-SFT-016 relation is compatible: the definition retains service
identity, expected outcome and consumer scope. Additional composition links are
proposals, not ratified runtime dependencies. None requires a particular party
kind, commerce, software deployment or operational process.

Legacy input: models/activity-work/K4-service.md, version 0.2.0.
Supplement: card-supplements/world-k4-service.json, dated 2026-10-06 and expressly
unreviewed with no new sources read. Both input digests are recorded.

| Legacy or supplement concept | Disposition and reason |
| --- | --- |
| Service definition and scope | Retain as outcome, consumer scope and accountability, supported conceptually by SRC-001 and SRC-003. |
| Offer terms and price | Replace with external references. SRC-002 supports the service/offer distinction. No local pricing or sale lifecycle. |
| Eligibility rule and checker | Retain only a condition and route reference. No local screening or refusal decision; sector rules require a profile. |
| Quality commitment and remedy | Bind external objectives and contracts. No promise, breach evaluation, credit calculation or remedy execution here. |
| Service request | Reference WM-ACT-021. No local request intake or case state. |
| Delivery episode | External execution or case evidence only. Reject a universal one-to-one request/delivery relation. |
| Quality observation | Reference WM-MAT-008 with provenance. No local observation master or performance comparison. |
| serviceListed | A definition catalogue projection may be prepared locally. Publication and runtime activation are separate actions. |
| offerPublished and offerWithdrawn | Offering-master events, not service-definition transitions. |
| requestReceived and deliveryCompleted | Case or execution events, not definition states. |
| serviceLevelBreached | External evaluation outcome, never inferred from a local link. |
| Provider dashboard | Not a new request/delivery aggregate here. Only authorized projections of definition fields are proposed. |
| Requester ownership assertion | Replace with explicit master, access, purpose and rights policies; no universal personal-data ownership claim. |
| Recognition requires an offer or channel | Reject as universal: a draft or internal service definition may lack both. |
| Service cannot have tangible output | Reject that overly narrow reading. A service outcome can include an external tangible output reference. |
| Wildcard imports and legacy conformance labels | Not inherited. Pin and validate mappings before making conformance claims. |

Dangerous or regulated services remain at policy level. No operational procedure
for such a domain is supplied. Model owners and stewards are generic roles.
