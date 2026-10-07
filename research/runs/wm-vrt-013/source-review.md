# Source review for WM-VRT-013

Reviewed 2026-10-07 by Codex through the web browsing tool. The source list
contains eight official sources from four organizations. Six substantive web
documents were accessible for selected-section review; two ISO sources were
reviewed only through their official catalog abstracts. This is not an
independent source audit or a claim that every clause was read.

Direct HTTP checks were not attempted because the owner reports that they are
blocked in this sandbox. No HTTP response status was measured. The zero in
source-http-checks.json is a measured-success count with zero attempts, not a
claim that the sources failed. check_sources.py reproduces the WM-POL-017
checker with only the model ID changed. The coordinator can run it externally.
HTTP success alone would not close claim, version, licensing or applicability
review. accessed_at records this research session, not a direct GET timestamp.

| ID | Official source and reviewed location | Admitted support | Limit |
| --- | --- | --- | --- |
| SRC-001 | [Digital Thread for Manufacturing](https://www.nist.gov/programs-projects/digital-thread-manufacturing), Summary, Description, standards testing and securing the thread | Lifecycle exchange and feedback; product-data security and testing motivation | Research program, not a normative universal thread specification; benefits not asserted as measured outcomes here |
| SRC-002 | [OSLC Core 3.0 overview](https://docs.oasis-open-projects.org/oslc-op/core/v3.0/os/oslc-core.html), sections 1, 2, 3 and resource-constraint discussion | Loosely coupled lifecycle resource integration and linked data architecture | Conceptual alignment only; no protocol implementation or conformance claim |
| SRC-003 | [OSLC versioned resources](https://docs.oasis-open-projects.org/oslc-op/config/v1.0/ps01/versioned-resources.html), sections 2, 3, 4 and operation constraints | Concept versus version resource; version references can identify a state while servers need not retain all states and may permit mutation | Do not infer permanent retention or immutable bytes from a version URI |
| SRC-004 | [OSLC configuration specification](https://docs.oasis-open-projects.org/oslc-op/config/v1.0/ps01/config-resources.html), baseline shape, selections, context and baseline creation | Explicit selection contexts and contributed configurations support version-aware views | Local snapshot and conflict rules are proposed design; not engineering acceptance or proof of cross-system atomicity |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1, 3.2 and qualified derivation references | Attribution and lineage using entities, activities and agents | Local authority, access and truth tests are additional design requirements |
| SRC-006 | [SHACL](https://www.w3.org/TR/shacl/), graph-validation concepts and section 3.6 | Validation outcomes belong to a supplied data graph and shape set | Historical Recommendation baseline used; no executable shapes or latest-version claim; graph validity does not establish physical truth |
| SRC-007 | [ISO 10303-242:2025 catalog](https://www.iso.org/standard/84300.html), edition metadata, abstract and lifecycle status | Product definition, configuration and realization are relevant external domains | Edition 4, 2025-08; catalog shows a revision under development. Full normative text unavailable; no clause-level implementation or latest-edition guarantee |
| SRC-008 | [ISO 23247-1:2021 catalog](https://www.iso.org/standard/75066.html), abstract and edition metadata | Manufacturing digital twin framework is a separate alignment subject | Edition 1, 2021-10; full normative text unavailable. Detailed twin definitions and requirements are not imported |

The Bundle, Layer, Finding, Question and candidate-field design is a local
synthesis informed by these sources. It is not an extract from, or a claim of
conformance to, any cited standard. Citations on operational proposals indicate
conceptual support, not that the cited documents mandate the proposed behavior.
Questions about privacy, controlled information and retention request an
adopting policy; no legal entitlement or jurisdiction-specific rule is inferred.

The selected web readings verify the supplement's lifecycle-linking lead and
the relevance of OSLC and STEP. They do not verify its automatic-authority,
single-subject identifier or universal twin assumptions. Those were qualified
in boundary-design.md. No full source bodies were copied into the package.

Outstanding verification: direct status and redirects, exact version and errata
pins, normative ISO access, licensing for implementations, supported claims
under a real sector profile, and independent review.
