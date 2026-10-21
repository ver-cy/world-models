# WM-MEM-009 source review

Reviewed 2026-10-21 by Codex. All seven admitted URLs returned readable selected
content through the web research tool. This was not a full-document review or a
direct HTTP measurement. No direct HTTP request was attempted: the owner reports
that direct HTTP is blocked in the sandbox. The coordinator can run
`check_sources.py` outside the sandbox. It follows the WM-POL-017 checker exactly,
with the model identifier changed. HTTP success alone will not close substantive
claim, version, errata or adoption verification.

The following are concise paraphrases. All field names, hierarchy, local policy
requirements and functions are proposed design choices. The source references
support concepts and distinctions, not a claim that any specification defines
this memory model or prescribes a universal precedence order.

| Source | URL and selected evidence | Admission and limits |
| --- | --- | --- |
| SRC-001 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3 and 4, revision and invalidation properties | The page identifies the 30 April 2013 Recommendation. Provenance can relate entities, agents and revisions. Attribution is not proof of truth or authority. Proposed local rule history and input lineage use this distinction. |
| SRC-002 | [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/), introduction and open-world discussion | Second Edition is used as an explanatory alignment. Missing statements can remain unknown; absence does not itself establish negation. Logical inconsistency, identity assumptions and application constraints need a declared interpretation. No automatic memory conflict detector is derived from the Primer. |
| SRC-003 | [SHACL](https://www.w3.org/TR/shacl/), sections 2 and 3.6 | Shapes and validation reports provide a conceptual separation between constraints and validation results. This supports declared comparison profiles and external report references. Constraint violation is not a universal factual contradiction. Full edition and errata confirmation remains open. |
| SRC-004 | [XACML 3.0](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html), policy structure and Appendix C | The page identifies the 22 January 2013 OASIS Standard. Named combining algorithms distinguish outcomes including indeterminate and not applicable. This is an access-control specification, used only as an analogy for explicit rule combination and unresolved results. Permit and Deny are not memory truth values. |
| SRC-005 | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), sections 8.8 and 13.1.1 | The page identifies June 2022. Validators and If-Match can prevent lost updates in HTTP bindings. They do not establish semantic preference between assertions. The model remains transport-neutral and does not implement an HTTP adapter. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), sections 4.3, 5.1 and 5.6 | The page identifies July 2002. It defines timestamp representation and conditions for lexical time ordering. It does not establish causal order, clock accuracy or recency as authority. Rule applicability intervals and unknown-time handling are explicit proposed profile choices. |
| SRC-007 | [DQV](https://www.w3.org/TR/vocab-dqv/), overview and section 4.1 | The document describes itself as a Working Group Note, not a Recommendation. Quality measurements identify a metric, target and value. The model proposes qualified external assessment references, with no universal trust score. Full edition/version confirmation remains open. |

Evidence organizations: W3C, OASIS and IETF. All seven sources are primary
specification or vocabulary publications; DQV has weaker status and is tier 2.
No commercial product is used as an authority or owner. Selected readable
passages support the distinctions above; domain authority, security behavior,
privacy, retention and operational correctness require an adoption profile.

No source asserts the proposed six-bundle hierarchy. In particular, suppression
of a nonpreferred assertion is not invalidation under PROV-O; deletion or
revocation requires an independently authorized lifecycle action. The candidate
sibling composition links are local boundary choices, not mappings claimed by
the external specifications.

Source verification hold: direct HTTP status and response hashes are unmeasured;
full-text, exact edition, current errata, mapping completeness and independent
claim review remain incomplete. The checker report has zero attempted requests
and zero measured HTTP 200 responses, not seven failed HTTP responses.
