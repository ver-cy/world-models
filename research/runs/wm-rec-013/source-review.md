# WM-REC-013 source review

Reviewed 2026-10-06 by Codex. Eight primary documents from four organizations
were accessible through the web reading tool. This is selected-section review,
not independent verification, an exhaustive clause review or measured HTTP
status. Direct HTTP requests were not attempted because the owner identified
the sandbox block. There are zero measured HTTP 200 responses, not eight failed
requests. The coordinator can run check_sources.py outside the sandbox.

| Source | Selected support | Limits |
| --- | --- | --- |
| SRC-001 [Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) | Log and Event Record Definition; Timestamp, ObservedTimestamp, trace fields, severity, body and resource sections. | Optional fields must stay optional until a profile requires them. Living page displayed 1.61.0; immutable commit not captured. |
| SRC-002 [Tracing API](https://opentelemetry.io/docs/specs/otel/trace/api/) | Span fields, links, Set Status and span operations. | Recorded status is instrumentation evidence. Living page is not a pinned implementation contract. |
| SRC-003 [Trace Context](https://www.w3.org/TR/trace-context/) | Header identity and sections 6-7 on privacy and security. Page displayed Recommendation 2021-11-23. | Correlation keys grant no authority. Alias, errata and later-level compatibility need profile review. |
| SRC-004 [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424) | Message format, structured data and section 7.1 timeQuality. Web reader redirected to the RFC information route and returned full RFC text. | No claim of transport guarantees, current errata review or a tested parser. |
| SRC-005 [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf) | PDF text: sections 3.1, 4.2, 5.4 and archival/disposal discussion at printed page 5-9; confidentiality and sensitive disclosure considerations. Publication landing page confirms September 2006. | Historical management guidance only. No legacy algorithm or old legal reference is promoted into current advice. Sector obligations remain unverified. |
| SRC-006 [RFC 5848](https://www.rfc-editor.org/rfc/rfc5848) | Abstract and signed-message overview cover authentication, sequence and missing-message evidence; verification requires key material. Reader returned full RFC text via redirected information route. | No current cryptographic suitability or implemented signing claim. |
| SRC-007 [PROV-O](https://www.w3.org/TR/prov-o/) | Starting-point terms and derivation/revision/attribution descriptions. | Vocabulary alignment does not certify the truth of attributed records or provide an executable lineage adapter. |
| SRC-008 [Tracing SDK](https://opentelemetry.io/docs/specs/otel/trace/sdk/) | Sampler, Span Limits and processing/export context. | Development-marked sampling mechanisms are not prescribed. Pin a compatible API, SDK and propagation profile before conformance claims. |

The hierarchy, question wording, candidate answer groups and six functions are
local design proposals informed by these sources. Sources do not prescribe this
Bundle/Layer structure or the local role names. All composition edges are
optional candidates; no published neighbor implementation was inspected.

The unreviewed supplement supplied leads only. Reconciled claims: entries may
arrive out of event-time order; a file name or time range is not durable identity;
hashing alone is not authentication; logs have nonphysical properties; original
payload retention is conditional on authority and erasure policy. Its suggested
standards were independently opened above. No supplement text was adopted as
normative evidence. The registry has no legacy alias or specification path and
the relationship ledger returned no entries for this model.

Open gates: direct HTTP/body-hash checks, immutable living-document versions,
errata, current security profile, sector and jurisdiction applicability,
independent external review, executable instance schemas and adapter fixtures.
