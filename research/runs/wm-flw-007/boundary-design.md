# Boundary and legacy reconciliation

Sequence 304 is WM-FLW-007 Passenger Mobility, registry vr.wm-flw-007, legacy F7.
The chosen subject kind is aggregate: one governed passenger service context
with independently versioned network, availability, operation, fare and evidence
components. The registry standalone-mm classification is a record-plane value,
not a permitted subject-kind enum. A stable service scope does not make the
aggregate owner of referenced persons, vehicles, facilities or journeys.

The relation ledger has no exact row for WM-FLW-007. The registry identifies
WM-FLW-009 Journey / Trip with WM-FLW-007 as a parent. This classification is
preserved as context, without interpreting it as mandatory containment. Generic
journey and itinerary identities and lifecycle remain in WM-FLW-009 and
WM-FLW-010. Passenger service occurrences carry date-qualified selectors and
assertions with optional external journey bindings, not a second journey master.

The legacy F7 specification and the 2026-10-06 unreviewed supplement were read
as leads, with their digests recorded in boundary-inputs.json. They were not
edited and are not admitted as primary sources.

| Legacy or supplement concept | Disposition |
|---|---|
| Network, service, fares and ridership | Retained as independently evidenced transit concerns. |
| Route as one ordered sequence | Qualified: marketed line, route/path and stop-pattern variant are distinct; repeated stops need occurrence-aware order. |
| Each actual journey realizes one scheduled service | Qualified: unscheduled, frequency, added, cancelled and unknown assertions must remain representable; source selector and schedule relationship are explicit. |
| Passenger trips and legs as local objects | Replaced with optional purpose-limited references to externally mastered journeys; no duplicate traveller lifecycle. |
| Anonymous by default because identity is absent | Rejected as an anonymity claim. Minimize identity by design, but assess linkage and inference risk. |
| Disclosure floor prevents re-identification | Rejected as a sufficient test; recipient context, repeated releases and linked information require review. |
| A linked trip belongs to the passenger | Not admitted as universal ownership law. Record applicable rights, purpose, lawful authority and component custody. |
| Explicit agreement is the only basis for identity linking | Replaced with profile-qualified authority, purpose and access review; agreement alone is not sufficient. |
| Legacy person alias M1 | Reconciled to current registry WM-PER-001, legacy H1, without renaming shared data. |
| Money F2, goods F3 and emission F6 | Optional narrow bindings to WM-ECO-004, WM-FLW-004 and WM-FLW-006; no monetary instrument lifecycle, freight control or emissions engine. |
| Wildcard GTFS/Transmodel/NeTEx imports and old conformance labels | Rejected as verified conformance. Selected conceptual alignments only, with pinning and executable mappings held. |
| Operator may change timetables, fares or suspensions | Captured as an authority dependency; all seven proposed functions are local evidence/draft operations without external effect. |

Scope emphasizes public/shared passenger service descriptions, including
scheduled, frequency and demand-responsive availability. Specialist aviation,
maritime, micromobility and informal-service profiles remain gaps. Workforce,
dispatch, settlement, compensation and eligibility decision engines are outside
this aggregate. These limits permit a reviewable research draft while blocking
any claim of universal coverage or runtime readiness.
