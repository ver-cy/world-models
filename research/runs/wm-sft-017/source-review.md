# Source review for WM-SFT-017

Selected primary browser text was reviewed on 2026-10-06 by Codex. This is
claim support review, not an independent review or direct HTTP status test.
The source list contains 10 documents from three organizations: the telemetry
project, the web standards consortium and the Internet standards body.
Multiple documents from one organization do not count as independent reviews.
The hierarchy, candidate fields, artifacts and local operations are proposed
model design, not requirements attributed verbatim to those documents.

| Source | Selected evidence and use | Remaining limitation |
| --- | --- | --- |
| SRC-001 | [Metrics Data Model](https://opentelemetry.io/docs/specs/otel/metrics/data-model/), Model Details and Metric Points: type, unit, temporality, resource/scope, point intervals and gauge limits inform metric-semantics. | Page displays 1.61.0; immutable revision, full adapter mapping and errata not verified. |
| SRC-002 | [Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/), field descriptions: event and observed times differ; trace fields are optional. Supports log-semantics and time-quality. | Selected fields only; no complete mapping fixture. |
| SRC-003 | [Trace Context](https://www.w3.org/TR/trace-context/), Recommendation 23 November 2021: propagation identifiers and privacy/security limits inform span-context and content-controls. | Not a universal record identity or authentication standard. No implementation conformance check. |
| SRC-004 | [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html), sections 4, 6, 7.1 and 8: message structure, clock qualification, replay and delivery limitations inform log-semantics and delivery-evidence. | Initial URL redirected in browser tooling; a later line retrieval failed, but the HTML alternative returned selected text. Current errata and transport profiles unverified. |
| SRC-005 | [Tracing API](https://opentelemetry.io/docs/specs/otel/trace/api/), span context, lifetime, links and time representation inform span-context. | Page displays 1.61.0; section-specific maturity and immutable release pin still need profile review. |
| SRC-006 | [OTLP](https://opentelemetry.io/docs/specs/otlp/), gRPC/HTTP response sections: partial acceptance, zero-rejection warnings and no retry of populated partial-success responses inform delivery-evidence. | Page displays 1.11.0; selected response semantics reviewed, not all transports or implementation behavior. Batch outcomes do not prove each signal persisted. |
| SRC-007 | [Resource SDK](https://opentelemetry.io/docs/specs/otel/resource/sdk/), creation/detection and immutable resource operations inform resource-binding. | Initial browser retrieval and targeted finds succeeded; later line retrieval failed and Markdown content type was unsupported. Selected evidence only; entity-related changes not admitted as stable conformance rules. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Starting Point terms distinguish record entity, activity and attribution; supports derivation-lineage and consumer-binding. | Conceptual alignment only; provenance does not certify truth or authorization. |
| SRC-009 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6: seconds, fraction and offset grammar inform local time projection rules. | Browser tooling redirected to an info URL containing text. Updates, errata and exact round-trip fixtures remain open. No clock accuracy claim. |
| SRC-010 | [Handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/), responsibility, minimization and hashing limits inform content-controls. | Living guidance, not a legal determination; region, retention and residency need owner profile review. |

No direct HTTP request was attempted in this run because the owner states
the sandbox blocks them. There are zero measured HTTP 200 responses, not ten
failed requests and not ten verified live endpoints. The coordinator can run
`check_sources.py` outside the sandbox. Its code matches the WM-POL-017 checker
with only the model identifier changed. Even HTTP 200 would not establish
current version, applicability, normative status or claim support.

# Untrusted supplement reconciliation

The existing card supplement was read as an unreviewed lead. No supplement
provider attribution is admitted as a research pass. Its role-based ownership
and metrics/logs/traces scope are supported as proposed boundary choices.
The following claims are qualified or rejected:

- Name plus resource attributes is not a universal occurrence key. Local
  record identity, metric identity, source keys and span context differ.
- Properties are applicable: signal type, units, severity, duration and
  quality matter. Intrinsic physical mass or size is not applicable.
- A source timestamp may be unknown; collection time is not fabricated event
  time. Every signal need not have trace context.
- Traces and spans do not make trace propagation a universal record model.
- Retention is policy-driven. Operational use is not necessarily near-real-time
  and does not automatically disqualify a log occurrence from evidential use.
- Alert routing and reliability evaluation are consumers outside this root.
- Profiles and an exposition-format adapter are deferred, not silently
  admitted from the supplement's interface list.

# Registry and relationship reconciliation

The registry has no legacy_alias and no existing_spec_ref. No legacy successor
specification is registered. The standalone-mm entry class is not the research
schema's subject-kind enum. Entity describes the information record, even
when its content observes an event or interval. The WM-MAT-008 parent remains
a candidate conceptual alignment.

The only relation-ledger edge is WM-SFT-018 REFERENCE WM-SFT-017. The current
model owns telemetry occurrence and signal identity; endpoint masters own
declared exposure and reachability policy. The optional consumer backlink is
explicitly a backlink, not a reversed required ledger edge or containment.
Every finding and local function preserves that boundary. Other composition
links are proposed optional bindings requiring versioned adopter resolution.
