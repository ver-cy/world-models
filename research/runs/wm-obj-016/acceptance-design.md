# Adversarial instance acceptance design

These are review scenarios for a future executable instance profile. They are not implemented runtime tests and do not claim conformance. The repository validator tests the research structure separately.

| Scenario | Required model behavior |
|---|---|
| Two institutions use the same accession number | Keep issuer namespaces and evidence; do not merge object identities automatically. |
| Replica shares the title and visual appearance of an original | Maintain distinct identities; recognition is a reviewed match proposal, not authentication. |
| Object is unaccessioned with a disputed significance claim | Permit a stable identifier and under-review classification without invented ownership or designation. |
| Loaned object has lender title and borrower physical custody | Preserve independent title, custody and loan evidence with intended and actual times. |
| Object is missing and its current holder is unknown | Preserve last observation with freshness and unknown current custody; no fabricated sole custodian. |
| Component separates from a functional set | Record a reviewed identity/membership event and continuing member references. |
| New attribution contradicts the preferred catalogue label | Preserve both claims and evidence; change the selected view through a versioned decision. |
| Production is dated approximately to a historical interval | Keep original calendar, precision and uncertainty, not an invented exact timestamp. |
| A current condition report assessed only one side | Display extent and limitations; do not infer unobserved condition or fitness. |
| A return request exists without a decision or handover | Distinguish claim, decision, title and actual custody events. |
| Image has a reuse licence but community protocol restricts display | Resolve applicable constraints for the proposed audience; licence alone does not authorize all use. |
| A restricted location leaks through exported metadata | Suppress affected fields and report the denied projection; review identifiers and logs as well as payload. |
| Legal erasure affects a research source with an active retention hold | Refer to the authorized disposition process; retain only lawful references and prevent public payload leakage. |
| Export mapping drops a contested-claim flag | Emit a loss report; do not present the export as semantically equivalent. |

Proposed functions must refuse unresolved authority, stale expected revision, prohibited disclosure or fabricated affirmative legal conclusions. Their effects are local records only. Nested cardinalities, referential constraints, mapping fixtures, concurrency and policy enforcement require implementation before operational deployment.
