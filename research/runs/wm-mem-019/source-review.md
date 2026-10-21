# Source review for WM-MEM-019

Reviewed 2026-10-21 through the web retrieval service. Seven official documents
returned readable content. Review was limited to the sections below; full-text
availability is not a claim of exhaustive review. Direct HTTP was not attempted
under the owner-reported sandbox restriction. HTTP status, redirect chains and
body hashes are unmeasured. Zero measured HTTP 200 responses does not mean the
sources failed. `check_sources.py` is prepared for the coordinator.

The Bundle/Layer/Finding hierarchy, field groups, case states and operations are
local design proposals, not a normative schema taken from these sources. The
source references identify conceptual support. No operational security efficacy,
regulatory compliance or interoperability certification is claimed.

| ID | Official source and selected evidence | Qualification |
| --- | --- | --- |
| SRC-001 | [OWASP Agentic Applications 2026](https://genai.owasp.org/download/52117/?tmstv=1765059207), ASI06, printed pages 24-26: retained or reused context, persistence, segmentation and recovery controls. | The query-bearing official URL returned a 57-page PDF through web retrieval. The URL without its query returned a web-service 429 error. Neither is a direct local HTTP measurement. December 2025/version 2026 is visible; immutable body/version verification remains open. No product examples or exploit material admitted. |
| SRC-002 | [NIST SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), April 2025: RS.AN-06/07 and RC.RP-03/05. | Selected evidence supports investigation record integrity and recovery verification. It is risk-management guidance, not a universal incident workflow or regulatory reporting rule. The 48-page PDF was readable. |
| SRC-003 | [NIST AI 100-2e2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), March 2025: taxonomy and sections 3.2-3.4. | Classification-level use only. The [official publication page](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) reports an April corrected PDF and June potential errata. Errata reconciliation and a body hash remain open. The 127-page PDF was readable; no attack procedures admitted. |
| SRC-004 | [W3C PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 30 April 2013, starting-point and qualified derivation concepts. | Supports lineage and attribution references only. The proposed model does not infer malicious intent, truth or causal effect from a provenance edge. No RDF binding was implemented. |
| SRC-005 | [IETF RFC 7970](https://www.rfc-editor.org/rfc/rfc7970.html), November 2016, sections 3.2-3.5 and 3.3.1. | Incident identity, related activity and disclosure restrictions inform the case and exchange boundary. Full field mapping, extensions and current errata are unverified. |
| SRC-006 | [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), sections 1-4. | Living guidance supports scoped authorization, memory isolation and untrusted-content treatment. Revision is unpinned. Code examples, numerical limits and detector efficacy are not adopted. |
| SRC-007 | [FIRST TLP 2.0](https://www.first.org/tlp/), sections 1-3; authoritative from August 2022. | Sharing boundary guidance only. TLP is not an access-control implementation, legal authority, encryption or licensing scheme. A mapping to IODEF restriction values requires a separate loss review. |

All source organizations are public authorities, standards communities or open
security guidance bodies. No company is assigned ownership of this model.
Current authoritative status, licensing, revisions, errata and adopting-profile
applicability remain source-verification holds.

## Boundary reconciliation

The registry describes a case of poisoned agent memory or context. Its
`standalone-mm` value describes the registry plane, not the subject-kind enum.
This draft selects `entity` for a persistent incident case rather than a single
event. The registry has no legacy alias or existing specification reference;
no matching supplement was found. There are no model-specific relation ledger
rows. The registry parent candidate WM-AI-010 is reconciled to an optional
external incident-report reference. It does not confer regulatory reportability
or require a separate report for every suspected case.

WM-MEM-001, WM-MEM-018 and WM-MEM-020 names and purposes were checked in the
registry. Their bindings are candidates pending version and contract review.
All twelve findings and six functions retain case-record semantics; none owns
the store, trust evaluator, quarantine engine or reporting system lifecycle.

The scope includes suspected and prevented retained-context incidents, including
reuse across reasoning cycles within a session. It excludes isolated one-time
prompts with no retained-context connection and model-weight poisoning with no
memory connection. Malicious attribution may remain unknown. A false positive
can be refuted while preserving minimal authorized case continuity.
