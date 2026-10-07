# Separate local no-tools adversarial audit

- Model: WM-OBJ-021
- Sequence: 340
- Auditor: Codex local self-audit, not an independent provider
- Input: audit-evidence-pack.json, bound by audit-freeze.json
- Frozen result SHA-256: 4bbee42770c6accca001e93f450f5b074fce9aa7ee860ed722eb9d989dc910b8
- Frozen pack SHA-256: 7b2686f77b096fc0406d870dbc2cf9885f7530e06a9805094ccd76ed9a4f242e
- Mode: separate semantic assessment after freeze; no browsing, commands,
  file reads or other tools during assessment; no new facts added
- Outcome: accepted as a reviewable draft, zero critical conflicts

The assessment examined all 12 findings, 48 questions, 6 proposed functions,
composition links, 8 service sections and declared omissions. Recording this
memo and validating the plan are subsequent tool-assisted serialization steps.

The main boundary challenge is whether the combined title denotes the reusable
container or the load. The frozen model explicitly chooses one load entity and
binds equipment independently. This is defensible because the current registry
purpose concerns nested logistics identity and custody, and the equipment
parent is visibly qualified rather than silently inherited. The limitation
must remain explicit: empty equipment, maintenance, leasing and asset disposal
are outside this root. Physical aggregation does not require an aggregate-kind
root that owns all child records. The registry standalone-mm classification
is a separate axis from subject entry kind.

The incoming shipment relation cannot imply physical co-location. The outgoing
item relation cannot own inventory corrections or goods lifecycles. The
candidate consistently limits these to typed references and content claims.
Recursive reference to the same model is not an instance cycle; accepted
physical membership rejects cycles and conflicting immediate serial parents.
Quantity lines and incomplete scans prevent a false assumption that every
child is serialized or observed. Direct and derived totals are distinguished.

The custody finding permits unconfirmed reports while keeping acceptance
separate. This avoids the supplement's unsupported requirement to suppress a
handover record without receiver confirmation. Scan evidence, a check digit
and a party role cannot establish legal title or possession by themselves.
Late observations retain effective time and uncertainty rather than becoming
an unquestioned current location.

Mass, dimensional and environmental questions preserve measurement basis,
units, method and evidence. Maritime mass requirements remain conditional on
the adopting profile. Sensor gaps and intact seals cannot certify all cargo.
Handling capabilities and hold-release records are qualified assertions, not
permission to actuate equipment or release a shipment. Dangerous subjects stay
at policy level. All six functions are local proposals with refusal paths;
they do not execute transport, alter goods inventory or mutate external masters.

Unit dissolution, reusable-equipment retirement and local record disposition
are separate. Corrections and historical views do not authorize perpetual
retention of personal data; the adopting records authority governs holds and
lawful disposition. Redaction must remain visible as incomplete coverage.
Artifact identifiers follow master identity, governed IRI, then local stable
ID; date labels and digests are not substitutes for record identity or truth.

Source confidence remains limited. Six documents returned full text, with
selected sections reviewed; two sources have only indexed official excerpts.
No direct HTTP status was measured. The EPCIS URL/document version discrepancy
and CTU revision lead are unresolved. A successful coordinator HTTP check will
not close substantive version or conformance review. Candidate fields and
conceptual mappings are not executable nested instance schemas.

The local assessment adds no source facts or nodes and cannot stand in for an
independent second provider. The plan records 15 dispositions, four substantive
holds and three deferred research items. Medium confidence is retained.
