# Source review for WM-AI-017

Selected primary-source sections were read through the web service on 2026-10-21.
Eight URLs returned readable document content. This is content-access evidence,
not a measurement of direct HTTP status, current-version completeness, source
availability from the target environment, or independent verification. No source
bodies were downloaded locally. Access timestamps in the result mark this review
session. Direct HTTP was not attempted under the owner-reported sandbox block;
statuses and response hashes are unmeasured. The coordinator checker matches the
completed example except for the model ID.

All bundles, layers, questions, candidate answer groups, local functions and
service rules are proposed research design. Citations identify relevant concepts;
they do not assert that any one standard prescribes this hierarchy. Review below
is limited to the named sections, not an exhaustive reading of each document.

| Source | Selected sections and admitted support | Limits |
| --- | --- | --- |
| SRC-001 [MCP Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) | Tool data type, listing, list changes, output schema, error handling and security considerations support separating declaration, discovery, result structure and trust. | The selected protocol date is intentional. No latest-version or implementation conformance claim. |
| SRC-002 [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html) | Sections 4.3.3, 4.8.10 and 4.8.20 distinguish scoped operation identifiers, reference context and links. Operation descriptions and schema/security references motivate explicit binding review. | Not every API operation is an agent tool. Later versions are visibly listed, but not researched here. |
| SRC-003 [WoT Thing Description 1.1](https://www.w3.org/TR/wot-thing-description11/) | Sections 5.3.1.4 and 5.3.1.6 describe action input/output, forms, behavioral declarations and version metadata. | Action semantics are profile-specific. This model does not own the Thing or its physical state. |
| SRC-004 [JSON Schema Core](https://json-schema.org/draft/2020-12/json-schema-core) | Sections 8.1, 8.2 and 13 support explicit dialect/vocabulary, resource identity and bounded schema processing. | Draft 2020-12 is a selected schema dialect, not an IETF standard or a universal binding requirement. |
| SRC-005 [JSON Schema Validation](https://json-schema.org/draft/2020-12/json-schema-validation) | Sections 6.5.3, 7 and 9 distinguish structural assertions, configurable format handling and metadata annotations. | Validation cannot establish factual correctness or actual execution behavior; nested instance schemas are still absent. |
| SRC-006 [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) | Sections 9.1 and 9.2 distinguish HTTP method intent, safety and idempotence. | HTTP semantics do not prove an arbitrary implementation's effects or a business workflow's reversibility. |
| SRC-007 [PROV-O](https://www.w3.org/TR/prov-o/) | Entity, attribution, qualified revision and generation/invalidation concepts support lineage references. | Provenance is not a permission, truth guarantee or independent review. Only conceptual alignment is proposed. |
| SRC-008 [MCP Authorization](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) | Scope, token usage and security considerations distinguish HTTP transport authorization and audience validation. | Not a universal authorization profile for other transports. No grants or credential values are admitted into the description. |

The live URL, version, errata, licensing and independent claim-support gates
remain open. Source-host success, if later measured by the coordinator, will not
by itself close those substantive gates.
