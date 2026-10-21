# Source review

Selected primary-source text was read through the web tool on 2026-10-21. This is local Codex review, not independent review. No direct HTTP request was attempted because the owner reports sandbox blocking. HTTP statuses and response hashes are unmeasured. The checker is the WM-POL-017 implementation with only the model identifier changed.

- SRC-001: [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/). Recommendation 2018-02-15. Sections 2.1-2.6, 2.10 and 3: parties, assets, actions, conditions and conflict strategy. Conceptual alignment only; local memory rules are proposed.
- SRC-002: [OAuth 2.0 Rich Authorization Requests](https://www.rfc-editor.org/rfc/rfc9396.html). RFC 9396, May 2023. Sections 2 and 2.2: typed resource and action descriptions, including combination semantics. No memory authorization type is standardized here.
- SRC-003: [Guide to Attribute Based Access Control (ABAC) Definition and Considerations](https://csrc.nist.gov/pubs/sp/800/162/upd2/final). SP 800-162, January 2014; updates 2019-08-02. Official abstract only: subject, object, operation and environmental attributes support a contextual authorization boundary. Full publication not reviewed.
- SRC-004: [OAuth 2.0 Token Revocation](https://www.rfc-editor.org/rfc/rfc7009.html). RFC 7009, August 2013. Sections 2 and 3: revocation and propagation limits. This model records grant withdrawal and linked evidence, not token endpoint execution.
- SRC-005: [OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html). RFC 8693, January 2020. Sections 1.1 and 2: distinguish acting subject from delegate and resource audience. Deployment trust and attenuation rules require a separate profile.
- SRC-006: [OAuth 2.0 Token Introspection](https://www.rfc-editor.org/rfc/rfc7662.html). RFC 7662, October 2015. Sections 2.2, 4 and 5: token status, caching and privacy. A status response is not proof of end-to-end memory enforcement.
- SRC-007: [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/). Recommendation 2013-04-30. Section 3.1: entity, activity, attribution and derivation links support evidence references. Provenance does not confer permission or establish truth.

All seven URLs provided readable selected web evidence; SRC-003 was limited to the official abstract and publication metadata. Other documents were available as web text, but review was restricted to the listed sections. No claim of exhaustive full-text review, current errata review, HTTP success, implementation conformance or source-body integrity is made.

The hierarchy, memory-specific action vocabulary, grant states, deny-on-unknown behavior, attenuation and derived-disclosure controls are local proposals inferred from the cited conceptual models. References do not imply that those specifications standardize agent-memory grants. ODRL conflict strategies are profile-dependent; this proposal does not attribute its deny rule to a universal ODRL default.
