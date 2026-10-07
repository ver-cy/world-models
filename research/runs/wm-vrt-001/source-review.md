# Source review for WM-VRT-001

Reviewed on 2026-10-07 using the web research service. No direct HTTP requests
were attempted, following the owner-reported sandbox block. Zero HTTP 200
responses were measured locally; this does not mean the source sites failed.
The coordinator checker was copied from WM-POL-017 with only the model id
changed. HTTP success alone cannot close claim, edition or applicability gates.

The following are selected-section readings, not exhaustive clause audits.
Source URLs in codex.result.json are the exact admitted URLs. The proposed
questions, local record fields and local functions are original design choices
motivated by these sources, not claims that a standard prescribes this schema.

| Source | Access and reviewed locator | Admitted support and limitation |
| --- | --- | --- |
| SRC-001 | Readable 30-page PDF; sections 2.1 and 3.1-3.5, printed pages 5-11 | Manufacturing examples separate purpose, representation, observable referent and synchronization at an application-dependent rate. Multiple twins can have different scopes. The report discusses the draft ISO/DIS framework; it is not proof of current final ISO requirements. |
| SRC-002 | Readable official HTML; Overview, Full definition and Necessary requirements | The selected UK definition includes prediction, two-way information flow, validation limits and connection states. This stricter profile is recorded as a difference, not generalized to all twin definitions. Its assurance language does not certify this package. |
| SRC-003 | Readable specification HTML; section 8.2, especially Observation table 18 and Thing/Location distinctions | Separate feature, property, datastream and observation references. The service can assign a server time when phenomenon time is omitted, and result time may be null. The local model records timestamp origin to avoid mistaking ingestion time for known physical event time. No tasking or protocol conformance is claimed. |
| SRC-004 | Readable Recommendation HTML; observations, features, procedures, actuations and system-capability terms | Observation and actuation have different semantics. A sensor may include software or simulation, making explicit output provenance necessary. The 2017 edition is selected; later edition status and exact implementation mappings remain unverified. |
| SRC-005 | Readable Recommendation HTML; entity/activity/agent and qualified revision terms | Derivation and revision provide conceptual provenance alignments. They do not prove correctness, licensing or authority. The proposed local record identity and retention rules come from the repository contract and adoption design. |
| SRC-006 | Readable Recommendation HTML; Thing interaction affordances, forms, securityDefinitions and security | Describes interfaces and security schemes without granting invocation authority. No endpoint was contacted and no credentials were collected. The package is not a Thing Description implementation. |
| SRC-007 | Readable 31-page PDF; sections 7 and 8, printed pages 14-19 | Security governance and privacy review, time-dependent divergence and composition motivate scoped risk questions. These are policy-level concerns; no attack procedure, control instruction or safety certification is imported. |
| SRC-008 | Readable official publication page; Abstract only | Supports lifecycle verification, validation, uncertainty and fitness for intended use. Paper body and detailed methods were not reviewed. Publication-page date is retained rather than claiming a journal-edition audit. |
| SRC-009 | Readable official catalogue page; Abstract and General information | Confirms the 2023 first edition and the standard's terminology, lifecycle, functional-view and stakeholder scope. Paid normative text was not accessed. No exact ISO definition or requirement is inferred. |

Nine primary documents represent five organization labels: the national
measurement authority, the UK Government, OGC, W3C and ISO. Seven yielded
readable document bodies; two are limited to official abstract/catalogue
evidence. This is source diversity, not independent provider review.

The consortium glossary was a discovery lead; its direct web-service open
timed out. It was not admitted or counted. The supplement's Asset
Administration Shell and IEC leads were not investigated sufficiently for
admission, so no conformance or mandatory interface claim uses them.

Remaining gate: outside-sandbox URL and response checks, edition pinning,
independent claim review, applicable domain profiles, licensing assessment and
tested semantic mappings. Neither browser retrieval nor this research review
establishes remote package availability.
