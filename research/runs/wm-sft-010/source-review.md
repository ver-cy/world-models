# Source review for WM-SFT-010

Reviewed by Codex on 2026-10-06 through the web tool. This is claim-level
source reading, not independent review or direct HTTP verification. No source
body was downloaded into the local run. No direct HTTP requests were attempted:
the owner states that sandbox checks are blocked. `source-http-checks.json`
records zero attempts and unmeasured status, not ten observed network failures.
Run `check_sources.py` outside the sandbox to obtain actual responses and hashes.
The checker matches WM-POL-017 except for the model identifier.

The citations below identify what was actually inspected. Rolling documentation
is not pinned to an immutable commit and must not establish the deployed
platform version. Displayed current version and development-feature labels were
not admitted as release or support-status evidence. The research hierarchy,
candidate fields and proposed operations are local design inferences motivated
by these sources, not source-prescribed requirements.

| ID | Primary source and inspected material | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final), official abstract and September 2011 metadata | Configurable pooled resources and cloud classification. Full document was not read. No requirement that every environment be a cloud service. |
| SRC-002 | [OCI Runtime and Lifecycle v1.2.0](https://github.com/opencontainers/runtime-spec/blob/v1.2.0/runtime.md), State, Lifecycle and Operations sections | Host-scoped container IDs, reuse after deletion, profile-specific states and effects. Environment and container state remain distinct. This is a selected tagged version, not a claim that it is latest or deployed. |
| SRC-003 | [Nodes](https://kubernetes.io/docs/concepts/architecture/nodes/), Management, Node name uniqueness, Node status and Node heartbeats | Physical or virtual hosting, representation versus resource, capacity, allocatable and heartbeat evidence. Node-name reuse can hide replacement. Rolling source and exact cluster-version applicability remain unresolved. |
| SRC-004 | [Resource SDK](https://opentelemetry.io/docs/specs/otel/resource/sdk/), creation, merge without entities, detectors and immutable resources | Attributes and schema references qualify telemetry snapshots. Schema conflict must not be silently merged. Development entity-aware behavior excluded. SDK resource immutability is not immutability of a real environment. |
| SRC-005 | [Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/), lifecycle overview, Pod lifetime, conditions and probe headings | UID-bound ephemeral Pods, one-time node binding, possible container restart, desired specification versus actual status. Specific Pod behavior is illustrative, not imposed on every platform. Detailed version-sensitive restart and resize features excluded. |
| SRC-006 | [Resource Management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), requests and limits, resource types and units | Resource requests, limits and actual use differ; CPU and memory have explicit units. No complete scheduler, headroom formula, feature-gate matrix or resize implementation is claimed. |
| SRC-007 | [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf), extracted text at sections 2.3 and 3.2-3.4 | CI designation, baseline, change and monitoring evidence. [Official metadata](https://csrc.nist.gov/pubs/sp/800/128/upd1/final) confirms 2019-10-10 updates to the 2011 publication. Relevant extracted sections were read, not every page. No visual/PDF layout review or universal legal applicability claim. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point entity/activity/agent relationships, derivation, attribution, revision and time references | Conceptual provenance alignment. Does not prove the factual truth of an assertion or transfer authority. No complete ontology mapping or reasoner conformance. |
| SRC-009 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002 document and section 5.6 | Timestamp syntax. Web access redirected to the RFC information page with document text. Local interval conventions, multiple observation times and precision handling are proposed design, not a claim about RFC-defined interval semantics. |
| SRC-010 | [Multi-tenancy](https://kubernetes.io/docs/concepts/security/multi-tenancy/), tenant terminology, control/data-plane isolation and node isolation | Tenant meanings vary and sharing requires explicit isolation analysis. No namespace, dedicated node or configuration flag proves total isolation. No platform penetration test or security certification. |

At least three independent authority groups are represented even if all cloud
native projects are conservatively counted together: the national standards
authority, the web standards consortium and the Internet standards community
provide additional independent evidence. Organization names identify source
publishers only; owner assignments in the proposed model use generic roles.

## Verification gate

All ten sources yielded web-tool text during this run. That observation does not
measure a sandbox HTTP status, preserve an immutable body hash, check licenses,
establish source currency for a deployed platform, or constitute independent
verification. Coordinator checks should record redirects, challenges, status,
body hashes, applicable versions and source-to-claim dispositions. A successful
HTTP response alone does not close the substantive source-verification hold.
