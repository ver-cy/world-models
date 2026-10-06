# WM-SFT-003 source review

Reviewed by Codex on 2026-10-06. Selected official browser text was inspected;
this is neither independent review nor complete conformance verification.
All admitted URLs returned document text through the research browser. Direct
HTTP was not attempted under the owner-reported sandbox restriction, so there
are zero measured HTTP 200 responses and no measured HTTP failures. The local
report preserves null status for each URL. The coordinator can run
`check_sources.py`, copied from WM-POL-017 with only the model ID changed.

## Admitted primary sources and bounded support

| ID | Source and selected sections | Support and limit |
| --- | --- | --- |
| SRC-001 | [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html), introduction, description structure, Info, Operations, Servers, Security Requirements and security considerations | HTTP description alignment. Interface declarations, endpoint references and access expressions are separable. Description validation is not runtime enforcement. This version is deliberately selected, not asserted to be latest. |
| SRC-002 | [AsyncAPI 3.0.0](https://www.asyncapi.com/docs/reference/specification/v3.0.0), definitions, Operations, Operation and Reply Objects | Application-relative direction, channel and message-type references. Delivery and ordering promises need explicit protocol profiles; they are not inferred from a document. |
| SRC-003 | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), method properties, especially section 9.2.2, and document structure for representations, conditions and responses | Intended effect distinguishes idempotence from identical responses. Local questions elicit application-specific limits rather than inventing normative rate or timeout values. |
| SRC-004 | [JSON Schema Core, Draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-core), sections 8.1, 8.2 and 9 | Dialect, resource identity, reference resolution and recursion limits. The requested .html URL redirected to this path. Immutable revision pins and dependency manifests are local design choices, not properties automatically provided by a schema URI. |
| SRC-005 | [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html), rules 1-11 and dependency discussion | Optional version policy and released-content immutability. Directional assessment records, consumer attestation intervals and evidence acceptance are proposed governance extensions. |
| SRC-006 | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), sections 3.1, 3.2 and security considerations | Type, occurrence and transport status distinctions inform error contracts. The model's disclosure review and correction records are proposed local controls. |
| SRC-007 | [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html), sections 2-5 and 7 | Qualified deprecation scope, migration documentation and distinction from behavior change. Internal normalized timestamps must not be confused with header encoding. |
| SRC-008 | [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html), sections 4-6 | Informational RFC for expected withdrawal, scope and migration links. A hint does not guarantee availability; caching and withdrawal are different concerns. Local artifact retention is an adoption policy, not a rule derived from this RFC. |

The hierarchy, record identity strategy, authority roles, consumer pins,
assessment records, retention controls and six local functions are proposed
model design. Citations identify their technical context, not a claim that
these sources prescribe the hierarchy. No standard text was copied into the
result. Registry relations and owner instructions constrain the design but are
not counted as primary technical sources.

## Untrusted supplement reconciliation

The supplement was read without modification. Its logical-contract boundary
agrees with the frozen registry and selected interface standards. Its revision
immutability is adopted explicitly as local governance, informed by the optional
SemVer alignment. Compatibility evidence remains scoped and can be unknown.
The claim that data contracts govern only datasets is too narrow: payload
meaning, constraints and obligations stay with WM-DAT-004 in all applicable
contexts. The broad no-properties label is rejected: version, dialect,
interaction family and lifecycle are direct nonphysical properties.

Supplement permissions to publish, generate code and test endpoints are not
admitted as blanket authority. Proposed functions only mutate local records
with authority and evidence preconditions; they cannot deploy, send notices,
invoke production operations or operate referenced master systems. Withdrawal
with remaining consumers requires explicit policy and impact review; no universal
notice period or absolute ban on emergency retirement is asserted.

## Verification still open

Direct response status, redirect chain, exact source bytes and response hashes
are unmeasured. Browser content access does not close these checks. Latest
versions, errata, licensing for adoption and protocol-specific mappings still
need review. All sources remain on the verification queue. HTTP success alone
will not close substantive claim support or runtime conformance holds.
