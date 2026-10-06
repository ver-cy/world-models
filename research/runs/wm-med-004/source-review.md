# Source review for WM-MED-004

Reviewed 2026-10-07 by Codex. These are selected primary-source readings through
the browser retrieval tool, not an independent review, complete-document audit,
direct HTTP measurement or certification of the latest applicable versions.
No source body is redistributed. The structure and questions are proposed local
design choices informed by the concepts below, not requirements copied from the
standards. Source references indicate conceptual support, not implementation
conformance or endorsement.

| ID | Primary source and sections reviewed | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [EBUCore Tech 3293 v1.8](https://tech.ebu.ch/docs/tech/tech3293v1_8.pdf), introduction, scope, section 3.3 and section index for parts, versions, rights and track mappings | Timeline and audiovisual descriptive structure support the proposed decomposition. PDF available through browser text extraction. Cover says October 2017; revision table says November 2017. No newer-version or mapping-conformance claim. |
| SRC-002 | [PBCore instantiationEssenceTrack](https://pbcore.org/elements/instantiationessencetrack.html), element definition and subelements | Tracks describe individual streams within physical or digital instantiations. Technical values are track-type dependent. Avoid adopting the page's informal quality implications as certification. The description-document URL failed retrieval and was not admitted. Exact schema release remains unpinned. |
| SRC-003 | [Media Fragments URI 1.0 basic](https://www.w3.org/TR/media-frags/), sections 2, 3, 4.2.1 and 6.1.1 | Temporal references and half-open intervals inform segment questions. Track addressing is not silently claimed as a basic-conformance feature. Actual media-type support, seeking and precision require implementation tests. |
| SRC-004 | [PREMIS 3.0](https://www.loc.gov/standards/premis/v3/premis-3-0-final.pdf), fixity semantic units and special topics on fixity and digital signatures | Separate object-level digest evidence and preservation events. Byte continuity does not establish the truth of the recorded scene. Browser PDF text available; no preservation certification. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point entities, activities and agents, wasDerivedFrom | Attribution and derivation support linked origin and transformation assertions. The proposed model does not claim full RDF mapping or inference conformance. |
| SRC-006 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), guideline 1.2, especially 1.2.2, 1.2.3 and 1.2.5 | Captions and description are distinct alternatives with scope-specific requirements. A file's presence is insufficient to establish usability. Exact dated Recommendation edition, delivery profile and conformance assessment remain open. |
| SRC-007 | [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html), introduction, manifest definition, assertion metadata and validation result descriptions | Credentials bind provenance assertions to assets and expose validation outcomes. They do not supply a judgment about depicted truth. Credential trust and verification remain externally implemented and separately scoped. |
| SRC-008 | [GDPR original Official Journal text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), articles 5 and 6 and indexed article 17 material | EU example for purpose, lawful bases, storage limitation and erasure with exceptions. No universal consent requirement or current consolidated legal conclusion is admitted. Local recording, copyright and accessibility law needs qualified review. |

All eight admitted URLs returned document text through the browser retrieval
tool. This does not expose direct response status, certificate verification or
response-body hashes. Direct HTTP requests were not attempted because the owner
reported the sandbox restriction. The zero measured HTTP 200 count is not eight
failed requests. `source-http-checks.json` records null statuses and zero
attempts. `check_sources.py` copies the completed example's implementation with
only the model ID changed, for coordinator execution outside the sandbox.

Every live-status and current-version gate stays open. The resumable source
queue must preserve that distinction even after a coordinator HTTP success;
HTTP availability alone does not verify claim support, edition or applicability.
