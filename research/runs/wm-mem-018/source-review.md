# Source review

Codex reviewed the following primary-source passages through the web tool on
2026-10-21. Browser extraction establishes access to selected text, not measured
direct HTTP status, full-document review, latest-version verification or
operational conformance. All model structure, questions, fields, outcome codes
and operations are proposed local design. The sources support concepts, not the
specific hierarchy or repository model identifiers.

| Source | Read material and admitted support | Limits |
| --- | --- | --- |
| SRC-001 [PROV-O](https://www.w3.org/TR/prov-o/) | Recommendation header, introduction, derivation and revision definitions. Supports attribution and revision links. | Does not certify truth or mandate a memory assessment lifecycle. |
| SRC-002 [DQV](https://www.w3.org/TR/vocab-dqv/) | Introduction, sections 4.1-4.2 and provenance examples. Supports contextual quality metadata, metric, value, assessed resource and measurement provenance. | Working Group Note, not a Recommendation. Memory-record adaptation and aggregation rules are local proposals. |
| SRC-003 [RFC 9334](https://www.rfc-editor.org/rfc/rfc9334) | Introduction, verifier/appraisal distinction and section 10 freshness. Supports separating evidence appraisal from reliance decisions and checking temporal limits. | Informational architecture about attestation, used by analogy only. No memory trust protocol is claimed. Browser redirected to the RFC information page containing the document text. |
| SRC-004 [AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) | Measure 1.3, 2.1-2.13, 3 and 4. Supports documentation of measurement context, limitations, review and feedback. | Voluntary framework; no memory scoring formula. The framework landing page says an update is in progress. The cited 1.0 content is not claimed to be the latest future version. |
| SRC-005 [VC Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/) | Recommendation header, verification definition, trust-model discussion, authorization and privacy sections surfaced in extraction. Supports separating verification from claim truth and permission. | Optional credential evidence only. No proof suite, status protocol or complete authorization framework is implemented here. |
| SRC-006 [OWASP guidance](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Persistent attacks, retrieval poisoning, agent context contamination and defense headings. Supports policy-level treatment of untrusted memory and oversight. | Living guidance without immutable revision pin. No attack examples, commercial recommendations or detector code are incorporated. |

All six sources were accessible as browser text. Only selected passages were
reviewed. No direct HTTP requests were attempted: the owner reports that the
sandbox blocks them. `check_sources.py` reproduces the completed example's
checker with only its model ID changed. The coordinator can run it outside the
sandbox; HTTP 200 alone still does not close substantive or version checks.

Source dates are declared publication/version metadata, not claims of complete
errata review. The DQV dated version and living OWASP/NIST revisions remain in
the version-verification queue. Evidence authenticity, calibrated assessment
quality and instance conformance must be tested separately before operational
use. This review was not an independent second-provider review.
