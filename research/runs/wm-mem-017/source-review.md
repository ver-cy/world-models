# WM-MEM-017 source review

Reviewed 2026-10-21 by the sole active researcher. Six primary sources from
five organizations were admitted. Review means selected browser-returned
content was inspected, not every line of each document or its current errata.
No direct HTTP request was attempted: the owner reports that direct HTTP is
blocked in this sandbox. HTTP status is unmeasured, not a tested source failure.
The coordinator can run check_sources.py outside the sandbox. That file follows
the completed example exactly except for this model's identifier.

| Source | Evidence inspected | Support and limit |
| --- | --- | --- |
| SRC-001 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), abstract, sections 1.3, 2.1, 2.10 and 3 | Policy identity, rule expressions, constraints and profiles support the proposed declarations. ODRL has its own conflict options; this model does not equate them with a universal deny-overrides rule or implement an ODRL evaluator. |
| SRC-002 | [XACML 3.0](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html), sections 7.10-7.19 and Appendix C excerpts | Distinct decision outcomes, combining algorithms, reference failures and obligation semantics inform external runtime contracts. The proposed conservative recall fallback is a local design choice, not a claim that every XACML result means denial. |
| SRC-003 | [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), official publication metadata and abstract | Supports attributes of subjects, objects, operations and environment. The full PDF was not read. Specific tenant selectors, consent inputs and retention fields are proposed profile requirements, not quotations from this abstract. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/), abstract, derivation and wasRevisionOf entries | Supports attribution and revision references. Neither provenance nor a digest proves that an issuer had authority, that a statement is true or that a runtime applied it. |
| SRC-005 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), sections 5.6-5.8 and publication metadata | Timestamp representation only. Browser retrieval redirected to the RFC information page with document text. RFC 9557 is listed as an update but is not profiled here. Validity, freshness and clock uncertainty are separate local requirements. |
| SRC-006 | [OWASP LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), Agent-Specific Attacks and Structured Prompts with Clear Separation | Supports separation of trusted instructions from retrieved content and external permission enforcement. It explicitly limits what prompt formatting establishes. No attack payload or operational exploitation instruction is retained. This living page lacks an immutable revision pin. |

The complete 6/12/18 hierarchy, every-recall checkpoint contract, conservative
failure choices, cache invalidation requirements, lifecycle states and proposed
local functions are original design synthesis. They are not a standard defined
by any cited source. Source refs indicate conceptual support, not proof of
runtime behavior or endorsement of this model by a standards body.

The registry parent is WM-KNW-012. The relation ledger has no entries for this
model, so neighbor bindings are explicit design candidates with no tested
inheritance or runtime dependency claim. No legacy alias, previous specification
or matching card supplement was found. The registry's historical provenance
label does not establish independent review of this run.

An additional NIST Privacy Framework page was inspected for orientation but not
admitted as a source. Its page metadata alone was insufficient for a detailed
retention crosswalk. An earlier guessed page returned 404; no structure relies
on that failed URL. Privacy and retention rules in this draft remain local
adoption requirements rather than jurisdiction-specific legal conclusions.

Open gates: direct response status and challenge checks; immutable source pins,
errata and current versions; claim review by a second provider; mapping and
profile licensing; nested instance schemas; operational acceptance fixtures.
No source is marked fully verified and no runtime or legal conformance is claimed.
