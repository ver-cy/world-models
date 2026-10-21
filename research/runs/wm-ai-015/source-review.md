# Source review for WM-AI-015

Research date: 2026-10-21. Codex reviewed selected text returned by the web
service from eight official URLs. This is not a complete reading of every
document, an independent source review, a current-errata check or a direct HTTP
status measurement. All eight sources are primary; publishers are IETF, W3C
and NIST. No commercial owner or product is part of the proposed model.

| Source | Official evidence and selected reading | Admission and limits |
| --- | --- | --- |
| SRC-001 | [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), January 2020, sections 1.1, 4.1 and 4.4 | Supports separate subject and actor identities. Nested actor history is informational for access decisions; it is not a list of additional permissions. Token exchange is not the mandate lifecycle. |
| SRC-002 | [RFC 9396](https://www.rfc-editor.org/rfc/rfc9396.html), May 2023, sections 2.1-2.2, 12-13 | Typed details and action/resource combinations inform the scope matrix. Separate objects can preserve finer permission pairs. Requests do not establish grants. A local mapping needs its own interpretation and privacy review. |
| SRC-003 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), 2018-02-15, sections 2, 2.6, 2.10 and 3 | Policy terms, duties, constraints and profile-specific vocabulary inform the questions. ODRL has multiple conflict strategies; the proposed draft's unknown/reliance rule is not asserted as a universal ODRL rule. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/), 2013-04-30, actedOnBehalfOf and qualifiedDelegation | Supports delegation attribution and retained responsibility. The model uses evidence references without treating provenance as proof of legal authority, truth or present permission. |
| SRC-005 | [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html), August 2013, sections 2.1-2.2 | Revocation propagation and related-token policy motivate separate withdrawal and acknowledgement evidence. HTTP 200 can also acknowledge an invalid token; it does not prove termination of all effects. |
| SRC-006 | [RFC 7662](https://www.rfc-editor.org/rfc/rfc7662.html), October 2015, sections 2.2 and 4 | Token active-state observations and cache staleness inform freshness questions. A token status response is not an assessment of all mandate conditions. |
| SRC-007 | [NIST SP 800-162 publication page](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), January 2014, updated 2019-08-02 | Only the official publication abstract and metadata were reviewed. Subject, object, operation and environment attributes support contextual authorization questions. No claim depends on unreviewed implementation chapters. |
| SRC-008 | [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/), AI RMF 1.0, 2023, GOVERN 1-3 and MAP 1-3 | Role accountability, purpose, review and human oversight inform proposed questions. The online page is mutable. This voluntary framework is not an agent mandate schema or a legal obligation. |

All hierarchy, candidate data groups, artifact forms, local functions, state
labels and adoption rules are proposed design inferences from these concepts.
The sources do not specify this hierarchy or certify its completeness. Source
references explain the concepts behind a node, not a claim that every field is
normative in every referenced standard. Exact nested instance schemas and
mapping tests are deferred.

The registry row has no legacy_alias or existing_spec_ref. There is no matching
card supplement. The relationship ledger has no row for WM-AI-015. The parent
WM-AI-002 is reconciled as a contextual delegate reference: the mandate is not
an AI Agent subtype. Newly proposed neighbor references are explicitly
candidate bindings, not ratified registry edges or installed dependencies.

No direct HTTP calls were attempted because the owner reports they are blocked
in the sandbox. All direct statuses are unmeasured; zero measured HTTP 200
responses does not mean the sources are unavailable. check_sources.py is the
WM-POL-017 checker with only the model identifier changed, prepared for the
coordinator to run outside the sandbox. A successful request would still not
close substantive claim, version, errata or applicability verification.
