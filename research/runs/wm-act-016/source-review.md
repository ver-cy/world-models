# WM-ACT-016 source review

Reviewed 2026-10-06 by Codex through the web browsing tool. All eight admitted
source documents returned browser-readable text. Review covered the cited
sections and selected claims, not a full standards conformance assessment.
Browser access is not a measured direct HTTP status or a downloaded body hash.
Direct HTTP checks were not attempted under the owner-reported sandbox block.
The accessed_at fields record the research serialization time for this review
session, not an exact network transaction time. No latest-version claim is made.

The hierarchy, questions, local functions, identity policy, access restrictions
and retention policy are proposed design decisions. Citations establish the
underlying distinctions; they do not imply that a standards body mandates this
hierarchy or every local governance rule.

| Source | Reviewed support | Limits and design use |
|---|---|---|
| SRC-001 [SSN/SOSA](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Sections 4.3, 4.5-4.8 and 7 separate observations, properties, features, procedures, results, samples and time. | Pattern root is a local interpretation, not a SOSA class equivalence. Human and software observations are possible. A pattern is not required to have a numerical unit or geographic geometry. |
| SRC-002 [SensorThings](https://docs.ogc.org/is/15-078r6/15-078r6.html) | Section 8.2 supplies sensing entities, result quality, phenomenon time and result time. An observation has exclusive membership in one datastream in this binding. | Do not export that cardinality to all analytical evidence selections. A missing resultTime can be null in the cited interface; do not invent it. No implementation or endpoint is tested. |
| SRC-003 [Data Cube](https://www.w3.org/TR/2014/REC-vocab-data-cube-20140116/) | Dimensions, measures and attributes separate value meaning from observation metadata. Status and series-break metadata qualify interpretation; slices group observations. | Supports metadata questions and optional exchange alignment. Does not prove official status, impose a single method forever or implement an SDMX profile. |
| SRC-004 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Sections 3-4 distinguish entities, activities, agents, derivation and revision. | Supports lineage and continuity links. It neither certifies an analytical claim nor supplies release authority, privacy rules or a generic audit executor. |
| SRC-005 [NIST time series introduction](https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc4.htm) | The overview identifies dependence, trend and seasonal structure as analytical concerns. | Motivates recurrence and assumption questions. The overview is not sufficient to choose an estimator, a minimum sample size, a causal model or a universal recognition threshold. |
| SRC-006 [NIST outliers](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm) | Potential outliers need investigation and may reflect error, variation or interesting evidence. Distribution assumptions matter. | Motivates qualified local anomaly review. Do not automatically remove a value, declare danger or generalize the page's univariate normal assumptions to every domain. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | Sections 4-5 define interoperable timestamp syntax and offset handling. Browser redirected to the RFC information URL with readable text. | Timestamp syntax does not define periods or recurrence. Coarse dates and unknown times require distinct types in an adopting schema. |
| SRC-008 [NIST uncertainty definitions](https://physics.nist.gov/cuu/Uncertainty/basic.html) | Measurement-model inputs and uncertainty components include Type A and Type B evaluation. | Motivates asking for quantitative uncertainty metadata. Pattern confidence, qualitative ambiguity and measurement uncertainty remain distinct; full calculation and domain applicability are unimplemented. |

The OGC Observations, Measurements and Samples document at
https://docs.ogc.org/as/20-082r4/20-082r4.html could not be retrieved because the
browsing tool reported a content-length limit. It is not an admitted source.
A malformed exploratory uncertainty URL also failed and was discarded.
No claim of direct ISO 19156 or SDMX conformance is carried forward.

## Legacy and supplement reconciliation

Read models/events-phenomena/X2-observed-phenomenon.md and the unreviewed
card-supplements/world-x2-observed-phenomenon.json. Their definitions are inputs,
not primary evidence. Retain the recurring-pattern boundary and steward role.
Reject universal single-unit and territory requirements. Qualify exclusive
series membership and method continuity by profile. An anomaly can use a
baseline other than a trend. Open release requires rights and disclosure review;
past records remain subject to lawful retention and redaction. A station ID
alone is not a universal series identity. Legacy conformance badges and wildcard
imports are not inherited. No input file was edited.

There are no inbound or outbound rows for WM-ACT-016 in the inspected relation
ledger. Proposed neighbor references are optional candidate bindings, not
silently registered relations. The original registry row and input digests are
in boundary-inputs.json. The registry's legacy alias is X2 and entry kind pattern.

## Remaining source gate

The coordinator can run check_sources.py outside the sandbox. It is copied from
WM-POL-017 with only the model ID changed. HTTP 200 would establish retrieval
only, not claim support, revision suitability, applicability or licensing.
Current versions, immutable body hashes, specialist domain profiles and
independent review remain open. No scientific, legal or runtime certification
is claimed.
