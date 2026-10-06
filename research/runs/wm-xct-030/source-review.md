# Source review for WM-XCT-030

Reviewed on 2026-10-06 through the web research tool. Primary documents were
retrievable as browser text; the review covered the sections identified below,
not every clause of every standard. No source bodies were copied into the run.
Source accessed_at means browser research access, not a direct HTTP measurement.

Direct HTTP checks were not attempted: the owner states that the sandbox blocks
them. The prepared check_sources.py uses the completed example's implementation,
with only its model identifier changed. source-http-checks.json currently records
zero attempts and zero measured HTTP 200 responses. This does not establish that
any source is offline. The coordinator can run the script outside the sandbox.
Even a successful GET would not establish claim support or conformance.

| Source | Reviewed primary evidence and admitted use | Limit |
| --- | --- | --- |
| SRC-001 | [WebSub Recommendation 2026-06-02](https://www.w3.org/TR/2026/REC-websub-20260602/), sections 1, 5, 7 and 8. Topic/callback identity, verification of intent and accepted leases motivate distinct binding, request and observed-state fields. | Protocol-specific; not general legal consent. The latest alias and pinned edition were both opened. |
| SRC-002 | [RFC 8030](https://www.rfc-editor.org/rfc/rfc8030), sections 4-8. Push resources, message lifetime, urgency and scoped receipt evidence motivate channel and assurance questions. | No human-reading or safety guarantee; direct HTTP status and errata disposition unverified. |
| SRC-003 | [MQTT 5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html), sections 3.8, 4.6 and 4.7. Topic filters and subscription options motivate dialect, overlap and mapping questions. | Wildcards, QoS and ordered topics stay within this protocol's scope. No global exactly-once claim. |
| SRC-004 | [RFC 8639](https://www.rfc-editor.org/rfc/rfc8639), sections 2-4 and 7. Configured/dynamic subscriptions, replay limits and scoped authorization motivate lifecycle and evidence boundaries. | Network-management example; replay can be partial and is not required in every profile. |
| SRC-005 | [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058), sections 1 and 3. One-click email withdrawal uses an explicit method and signed header context, avoiding accidental action by link fetching. | This is one optional channel profile, not a universal unsubscribe mechanism or legal deadline. |
| SRC-006 | [Push API Working Draft 2026-10-05](https://www.w3.org/TR/2026/WD-push-api-20261005/), sections 3.4-4 and 7. Permission and subscription changes motivate endpoint and state evidence. | Working Draft, not a Recommendation; current runtime support is unverified. Alias and pinned document opened. |
| SRC-007 | [WCAG 2.2 Recommendation 2024-12-12](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), criterion 2.2.4. Level AAA interruption controls motivate proposed optional quiet-window and interruption preferences. | No WCAG certification or requirement for every adopting profile. It does not specify batching. |
| SRC-008 | [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545), sections 3.2.19 and 3.3.5. Timezone references distinguish recurring civil-time intent from a single offset-bearing instant. | Scheduling policy, timezone database version and ambiguity resolution remain profile choices. |
| SRC-009 | [CloudEvents v1.0.2](https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/spec.md), context attributes. Source/id correlation, type, subject, schema and time motivate event references. | Envelope semantics do not prove event truth, authorize content access or ensure delivery. Repository page and raw pinned text opened. |

Nine primary documents represent four source organizations: W3C, IETF, OASIS
and CNCF. Multiple documents from one body are not independent provider reviews.
Source organizations are attribution, not owners of adopting-Dimension records.

The hierarchy, candidate fields, local functions and service rules are original
design proposals informed by these sources. In particular, local record identity,
role governance, digest limits, preview policies, precedence and disposal are
proposed adoption controls, not claims that each source mandates the whole design.
No jurisdiction-specific legal rule was admitted. Exact source versions, errata,
licensing, operational applicability and independent claim review remain holds.
