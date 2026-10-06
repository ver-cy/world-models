# Source review - WM-SFT-011

Codex reviewed selected primary-source sections through browser retrieval on
2026-10-06. These are claim-level readings, not independent verification or
measured direct HTTP checks. The retrieved text was used as evidence, never as
instructions. Proposed identifiers, grouping, functions and service rules are
local modeling decisions informed by the sources, not clauses copied from them.

| ID | Primary source and inspected scope | Admitted support and limit |
| --- | --- | --- |
| SRC-001 | [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf), PDF sections 2.3.7-2.3.8, 3.3-3.4; publication landing page identifies updates through 2019-10-10 | Baselines, review, change control and monitoring. Broader configuration-management scope is narrowed here to desired software settings. US federal guidance is not a universal requirement. |
| SRC-002 | [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/), Motivation, object, consumption and mounted-update sections | Configuration can be separate from code. Consumption methods have different propagation behavior; update alone cannot prove application use. This is one platform example and does not prescribe every adopter's format or limits. |
| SRC-003 | [JSON Schema Validation](https://json-schema.org/draft/2020-12/json-schema-validation), sections 3, 6, 7, 9.2 | Types and constraints are assertions; default metadata does not establish actual consumer state. Pin dialect and assertion options. Research-schema validation is not validation of every future configuration instance. |
| SRC-004 | [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241), sections 8.3-8.4 | Candidate data, commit and optional confirmed commit are distinct; shared editing needs concurrency handling. Network protocol capabilities do not imply universal rollback or transactional application semantics. Browser retrieval redirected to the RFC Editor information rendering containing the text. |
| SRC-005 | [RFC 8342](https://www.rfc-editor.org/rfc/rfc8342.html), definitions and sections 5.1.4-5.3 | Intended data can be transformed and differ from operational data; dynamic origins matter. The proposed model borrows the distinction, not the complete datastore architecture or its protocol-specific guarantees. |
| SRC-006 | [Flag Evaluation API](https://openfeature.dev/specification/sections/flag-evaluation/), sections 1.3-1.4 | Typed flags, fallback and context differ from successful evaluation; detailed reasons may be unavailable. Runtime evaluation and individual targeting remain external. Immutable specification release was not established. |
| SRC-007 | [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/), introduction and security caution | Confidential storage and access need distinct controls. The local reference-only profile is a modeling choice; a reference does not certify encryption or authorize retrieval. Rolling platform version remains unpinned. |
| SRC-008 | [RFC 6902](https://www.rfc-editor.org/rfc/rfc6902.html), sections 3-5 | Ordered patches and failures have explicit semantics for JSON. They do not define every merge policy, schema compatibility or cross-system atomicity. |

All eight documents were accessible to the browser tool. This does not establish
their direct HTTP status from the coordinator's environment, prove all links
current, check errata comprehensively or pin rolling pages. The NIST PDF was
read as extracted text, with no layout-dependent claims. No full-document
coverage claim is made.

Direct HTTP requests were not attempted in this run because the owner stated
that the sandbox blocks them. `source-http-checks.json` records zero attempts
and zero measured HTTP 200 responses, not eight observed network failures.
`check_sources.py` preserves the WM-POL-017 checker implementation with only the
model identifier changed. The coordinator can run it outside this sandbox.
HTTP 200 and a body hash alone will not close substantive or version holds.

## Supplement reconciliation

The 2026-10-06 card supplement was read without modification. It admits that no
new sources were read and is unreviewed. Its desired-settings boundary, scope,
secret-reference and drift leads were independently checked against the sources
above. Its blanket statement that properties are inapplicable is rejected:
configuration has typed nonphysical settings, scope and lifecycle properties.
Repository paths or names alone are not globally stable identity. Rollback is
qualified by capabilities, dependencies and current authority, and local reuse
does not execute it. The reference-only secret rule is this model's proposed
profile, not a claim that all real-world configurations exclude credentials.
The supplement's inaccessible or unverified standards are not admitted as
sources. No direct human-approval rule is inferred for every adopter; authority
comes from the adopting policy and the operation's effect.

## Boundary and source limitations

The frozen registry has no legacy alias or existing specification reference.
No WM-SFT-011 row occurs in the explicit relation ledger. Its parent WM-SFT-002
is reconciled as a target reference. Neighbor links are proposed and optional;
instance profiles must resolve authoritative identities and pin actual bindings.
All owners are generic accountable roles. Independent review, live source and
version verification, executable mappings and adopting operational profiles
remain holds.
