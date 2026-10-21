# WM-AI-016 source review

Reviewed 2026-10-21 by Codex. Eight primary documents provided readable selected
sections through the web research service. This is selected claim review, not
full-document, latest-version, legal-applicability or independent verification.
Direct HTTP requests were not attempted under the owner-reported sandbox block.
No direct status, response hash or HTTP 200 was measured. The coordinator can
run check_sources.py outside the sandbox. It is the WM-POL-017 checker with only
the model identifier changed. HTTP success alone cannot close claim review.

The hierarchy, questions, fields, local functions, retention rules and handoff
acceptance vocabulary are proposed modeling choices. The cited specifications
support the distinctions below; none mandates this entire proposed hierarchy.

| Source | Selected evidence and application | Limit |
| --- | --- | --- |
| SRC-001 [A2A 1.0.0](https://a2a-protocol.org/v1.0.0/specification/) | Sections 3.3.1 and 4.1: communication identity differs from task identity; context/task references and typed parts are available. Send idempotency is optional. | Local handoff intent, partial acceptance, assignment effects and retry policy need an application profile. No implemented A2A binding or universal handshake is claimed. |
| SRC-002 [MCP security guidance](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) | Token Passthrough and mitigation sections support audience separation and exclusion of credential forwarding. | URL redirected to a versioned tutorial path. Guidance is an adjacent security alignment; current release and exact content revision need verification. |
| SRC-003 [PROV-O](https://www.w3.org/TR/prov-o/) | Entity/activity distinction, derivation and revision terms, and actedOnBehalfOf support lineage and accountability references. | Provenance statements do not establish truth, a permission grant or the extent of legal responsibility. |
| SRC-004 [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693) | Introduction and section 1.1 distinguish actor/subject and delegation/impersonation; trust details are profile-dependent. | Token issuance, exchange, validation and revocation stay external. The message does not implement this protocol. |
| SRC-005 [Trace Context](https://www.w3.org/TR/trace-context/) | Recommendation dated 2021-11-23; sections 6-7 identify correlation privacy and security concerns. | Telemetry is optional. Trace identity is neither message identity nor authentication evidence. Errata not reviewed. |
| SRC-006 [OWASP prompt injection guidance](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Structured instruction/data separation, least privilege and review controls support treating transferred context as untrusted. | Living revision unpinned. Only policy-level principles admitted; no attack procedures or guarantee of prevention. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | Section 5.6 includes seconds and an explicit offset or Z. | Clock uncertainty, observation time, expiry policy and ordering are local design decisions; the timestamp grammar alone does not resolve them. |
| SRC-008 [CloudEvents v1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) | Required id/source attributes scope occurrence identity; a resent duplicate may keep its ID. | Optional event envelope only. A message, its delivery occurrences and task effects have distinct identities. No exactly-once guarantee. |

The A2A source uses both prose and binding-specific field spellings. This draft
does not choose an executable wire schema. Its field names are candidate local
data elements, not asserted verbatim protocol fields. All interoperability
claims remain conceptual until fixtures demonstrate a versioned mapping.

The source base spans A2A, MCP, W3C, IETF, OWASP and CNCF CloudEvents. These are
primary project/specification authorities, not independent research providers.
No secondary source was admitted. The review does not claim an exhaustive survey
of emerging handoff standards.
