# WM-MEM-004 source review

Reviewed on 2026-10-21 through the web research service. The proposed hierarchy,
questions, fields and functions are local design work informed by the sources.
They are not a published entity-memory standard or an implemented runtime.
Selected passages were read, not every paragraph of every source.

| Source | Admitted reading and design use | Limits |
| --- | --- | --- |
| SRC-001 | [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/), sections 3.1-3.3. Entity, activity and agent distinctions plus derivation, attribution and revision support evidence references. | Lineage does not establish truth, authority or a universal memory lifecycle. |
| SRC-002 | [RDF 1.1 Concepts](https://www.w3.org/TR/2014/REC-rdf11-concepts-20140225/), abstract, sections 1.6-1.7, 3-5. Statements, identifiers, datatypes and language qualifiers inform the proposed assertion representation. | Graph names do not automatically denote graphs. No RDF storage or inference engine is required; profile context is a local design choice. |
| SRC-003 | [RFC 7643](https://www.rfc-editor.org/rfc/rfc7643), sections 2.2-2.5 and 3.1, especially stable resource IDs and metadata. | Account/resource identity is not identity proofing or an ontology for every entity. The official page lists RFC 9865 and RFC 9967 updates, which were not reviewed or incorporated. Pinned 2015 alignment only. |
| SRC-004 | [DQV](https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/), introduction, quality measurements and examples in section 6. Quality assessments retain metrics and context. | This is a Working Group Note about dataset quality. Assertion-level use and confidence policy are explicitly proposed adaptations. |
| SRC-005 | [NIST Privacy Framework 1.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf), cover, lifecycle discussion, CT.PO-P, CT.DM-P and CM.AW-P entries. Supports policy-level review, alteration, deletion, permission and provenance concerns. | Voluntary guidance, not law. The current landing page links version 1.1; this run deliberately uses the dated 1.0 baseline and does not claim latest-version coverage. |
| SRC-006 | [SHACL](https://www.w3.org/TR/2017/REC-shacl-20170720/), abstract and section 3.6, validation reports and shape conformance. | No shapes or executable instance implementation delivered. Structural validity does not prove factual truth or authorized use. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6, seconds and numeric offset or Z syntax. | The official page lists RFC 9557 as an update. Extensions were not reviewed. Effective interval conventions, freshness and uncertain dates are local profile decisions. |
| SRC-008 | [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), agent-specific defenses, structured data/instruction separation and least privilege. | Living revision is not pinned. Used at policy level only; no attack instructions, commercial implementation examples or claim of complete prevention are admitted. |

All eight admitted URLs provided readable content through the research service.
This is not a measurement of direct HTTP status. Direct requests were not
attempted because the owner reports sandbox blocking; measured HTTP 200 count
is zero, attempted request count is zero. No source failure is inferred.
`check_sources.py` follows the completed example exactly except for model ID.
The coordinator can run it outside the sandbox. HTTP success alone will not
close substantive support, revision, licensing or applicability review.

## Boundary reconciliation

The selected row has no legacy alias or existing specification reference. No
matching model-id or entity-profile supplement was found. No prior research or
registry provider attribution is admitted as independent evidence. The relation
ledger has no matching WM-MEM-004 rows; `parent_ids` names WM-MEM-002, whose
registry purpose is an atomic memory record. The local profile has multiple
assertion references, so the parent is preserved as a candidate ALIGN, with
inheritance and runtime dependency deferred. Generic memory-store operations,
identity resolution, authorization enforcement and deletion remain external.

The root is an information entity with persistent profile identity. A group of
assertion references does not make it the master of all referenced assertions,
episodes or subject records. Its direct properties include purpose, membership
and qualified status. It does not have physical properties, though assertions
about physical subjects can require units and observation evidence.

## Outstanding gates

Independent external review, complete live source and version verification,
qualified purpose/privacy/jurisdiction profiles, pinned neighbor bindings and
executable schemas, mappings and conformance fixtures remain open. No current-law,
runtime security, universal completeness or external-erasure guarantee is made.
