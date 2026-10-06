# Source review for WM-FLW-014

Reviewed 2026-10-06 by Codex. Eight primary documents from three publishing
organizations were opened through the web retrieval tool. This is selected
section review, not exhaustive reading, independent review or a measured direct
HTTP check. The SSN document is joint W3C/OGC work; PROV-O supplies separate W3C
provenance evidence. No standard mandates the authored Bundle/Layer hierarchy,
local function names, stewardship rules or candidate nested field groups.

| Source | Selected evidence | Admitted use and limit |
| --- | --- | --- |
| SRC-001 | [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011), sections 2-5, 8-11 | Flow and observation scope, export context, templates, timing and privacy. Sequence evidence concerns exported data records, not proof of network packet loss. Packet profile only. |
| SRC-002 | [RFC 7012](https://www.rfc-editor.org/rfc/rfc7012.html), sections 2-4 | Information-element properties, namespaces, units and counter types. The initial extensionless URL returned a retrieval error; the .html document opened successfully. No live field-registry snapshot was inspected. |
| SRC-003 | [RFC 5475](https://www.rfc-editor.org/rfc/rfc5475), sections 3-5 | Selection population, sampling and filtering differ. Physical cadence is an authored separate profile, not a PSAMP claim. No estimator performance or universal scaling factor is claimed. |
| SRC-004 | [SensorThings Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html), sections 8.2.4-8.2.8 | Datastream, sensor, observed-property and observation relations. Table 18 distinguishes phenomenon and result time and permits quality information. A server can assign missing phenomenon time; the proposed binding must retain its origin. Sensor replacement may require a new target Datastream. |
| SRC-005 | [SSN/SOSA 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), sections 4.3, 4.6-4.9, 5.1 | Observation, sensor, feature, procedure and conditional capabilities. Supports physical observation vocabulary, not sector-specific metrology or physical-flow laws. Calibration, uncertainty and fitness questions are authored requirements for adopting profiles. |
| SRC-006 | [PROV-O 2013](https://www.w3.org/TR/2013/REC-prov-o-20130430/), sections 3-4 | Attribution and derivation of versioned evidence. Does not establish truth, authorization or a retention period. |
| SRC-007 | [RFC 8428](https://www.rfc-editor.org/rfc/rfc8428), sections 4, 5.7 | Names, base values, time, units and integrated sums. The sum field is not a generic event or byte counter; reset, wrap and unknown accumulation start require care. Exact mappings are deferred. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), sections 4-5 | Absolute timestamp syntax and offsets. Precision, synchronization, interval closure and ordering require additional evidence and an adoption profile. |

The RFC retrieval service redirected several extensionless RFC URLs to their
information pages with full rendered text. No response codes or body hashes
were measured by a direct request. Pinned editions support conceptual research;
current errata, updates, field registries, licensing and applicability remain
open. Browser access is not a claim that all eight URLs returned HTTP 200.

## Registry and supplement reconciliation

The registry title and purpose include flow through physical and logical
networks. Restricting the model to IP packet flows would omit its declared
boundary. A persistent logical stream with alternative typed profiles is the
chosen entity. Registry entry_kind standalone-mm is a catalogue plane label,
not a valid subject-kind enum. WM-BLT-003 remains the network master; its parent
relationship does not make a stream an infrastructure network.

No relation-ledger row names WM-FLW-014. The registry has no legacy_alias and
no existing_spec_ref, so no legacy specification is an input for this model.
The unreviewed supplement was read as a lead and remains unchanged:

- Admit the separation of stream, network and meter using SensorThings/SOSA.
- Qualify continuous-only wording: irregular and event-triggered observations
  and bounded flow intervals remain possible.
- Reject point-plus-quantity and timestamp-only identity as sufficient. Source
  namespaces, profiles, epochs, record identities and revisions are necessary
  in the proposed design.
- Retain measurement and quality questions, but do not infer uncertainty from
  calibration date alone. Pressure and voltage are context quantities, not
  automatically flow rates.
- Limit automatic anomaly analysis to qualified local quality assessments;
  causality, physical balance, billing and intervention need separate evidence.
- Defer uninspected industrial and energy-sector standards and product-specific
  bindings; their names in the supplement are not admitted source evidence.

## Verification hold

Direct HTTP requests were not attempted because the owner reports that they
are blocked in this sandbox. source-http-checks.json records zero attempts and
no measured status. check_sources.py is copied from wm-pol-017 with only the
model ID changed so the coordinator can run it outside the sandbox. Even an
HTTP 200 result would not close semantic, version, profile or review holds.
