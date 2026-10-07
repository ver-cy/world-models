# Separate local no-tools adversarial audit

- Model: WM-EAR-001, sequence 374
- Auditor: Codex, local self-audit; not an independent external provider
- Frozen result SHA-256: 97616e8264c5b05f8e9006d09b384cd05f977cc0ceafc92e1eeba50ed161eae3
- Frozen evidence pack SHA-256: 845e8c2c30734084ac069d0fc8a0bea142743ccb6f70ba7fb1a3472edd9a8771
- Input: frozen full result, comparison, registry/legacy context, boundary review, source review and unmeasured HTTP report
- Method: separate semantic assessment after freeze, using the evidence already in conversation; no tools, browsing, commands, file reads or new facts during assessment
- Outcome: acceptable as a noncanonical reviewable draft; zero critical conflicts

The assessment covered all 12 findings, 48 questions, six proposed local
functions, ten candidate links and all eight service sections. The plan and this
memo are serialized after the no-tools assessment; serialization and validation
are separate tool-enabled steps.

The strongest root challenge is whether Weather denotes a physical process,
an event or a product catalogue. The proposal explicitly selects an information
aggregate with bounded membership, not one atmospheric object. Independent
member identity and optional information kinds support that choice. There is no
fixed requirement that a collection contain every type or that a missing feed
means clear weather. The registry standalone-mm value does not determine the
subject-kind enum.

The registry's inherited climate phrase and the broad P4 material are reconciled
by the split ledger. No climate-normal calculation, homogenization or trend
operation survives in the local functions. A weather extreme can remain an
observation without becoming a certified climate record. Neighbor bindings are
explicitly proposed and unpinned, not ratified registry edges.

Measurement and source context preserve missing/trace states, sampling interval,
height, method and source location. Station lifecycle and calibration execution
remain external. Field support separates spatial resolution metadata from a
claim of resolving power. Derivation categories avoid conflating assimilation,
retrieval and direct observations. Unknown lineage remains visible rather than
being reconstructed as fact.

Forecast issue time, reference time and validity differ. Numerical runs are
optional for nowcasts and human methods. Probabilities retain event support and
their reported sample basis; no spread-to-confidence or mean-to-realized-weather
conversion is authorized. Evaluation evidence is referenced rather than a
locally implemented scoring service.

Warning identity, actual/test status and issuer remit have distinct questions.
The source message chain is not replaced by latest-arrival ordering. Missing
expiry and predecessors remain unresolved; cancellation does not establish
safety. A warning can have unavailable or multiple evidentiary inputs, which
repairs the legacy single-forecast cardinality without asserting new facts.
None of the six functions issues, dispatches or cancels a warning.

Correction and exchange rules preserve as-issued evidence, source rights and
qualified freshness. Retention is policy-scoped, not perpetual. Native
scientific calendars are explicitly exempted from fabricated RFC 3339
conversion, while actual civil metadata timestamps retain seconds and offset.
Artifact identity begins with the master namespace and identifier; a hash or
timestamp alone cannot replace it.

The principal unresolved implementation weakness is that candidate object
fields are optional elicitation slots. They do not provide required-by-kind
schemas, nested field validation, numeric tolerances or operational acceptance.
This is already disclosed and is a conformance hold, not a hidden contradiction.
Role, authority and use policies also require adopting-profile review.

Source strength is uneven: WMO supplies chapter-topic evidence only, the ensemble
guide is mutable, and direct HTTP statuses are unmeasured. Those limitations
prevent a current normative or live-source certification but do not defeat a
bounded proposal whose numerical practices remain outside scope. The audit
does not add an external provider, new source or new structural node.
