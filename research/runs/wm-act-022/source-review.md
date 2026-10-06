# WM-ACT-022 source review

Codex reviewed selected official browser-accessible sections on 2026-10-06.
This is source-grounded local research, not independent external review.
All eight URLs returned readable text through the research browser. No direct
HTTP request was attempted under the owner-reported sandbox restriction, and
no HTTP status or response-body digest was measured. Browser access is not
proof of current versions, legal applicability, licensing or conformance.
The accessed_at fields record the research session, not an HTTP check.

| Source | Reviewed location and supported distinction | Limit |
| --- | --- | --- |
| SRC-001 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and 4, Activity, Plan, Association, used, wasGeneratedBy and hadPlan. Distinguishes occurrence, plan, records and responsibility. | Recommendation dated 2013-04-30. Local event classification and one-study rule are modeling choices. A never-started reservation must not export as an actual Activity. |
| SRC-002 | [Completely randomized designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri331.htm), section 5.3.3.1. Run ordering, experimental units and replication support assigned design context. | This specific design does not impose randomization on all studies. Statistics and allocation remain external. |
| SRC-003 | [GLP compilation](https://www.oecd.org/content/dam/oecd/en/publications/reports/2005/12/good-laboratory-practice_g1gh5db5/9789264012837-en.pdf), Part I 2.3, 8.1-8.3, 9.1 and 10, printed pages 10, 20-23. Plan amendments, deviations, attributed corrections and records support traceable execution assertions. | 2005 compilation, not a new 2026 rule. Study-level provisions motivate a run projection; they do not prescribe this hierarchy or universal run granularity. |
| SRC-004 | [ICH E6(R3)](https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106_ErrorCorrections_2025_1024.pdf), document history, 2.5, 2.6, 2.12.6 and 4.2.3-4.2.8. Supports scoped deviation review, immediate-hazard exceptions, corrections and protected retention. | Step 4 dated 2025-01-06 with 2025-10-24 corrections. Regional adoption and clinical compliance unverified. No care or safety procedure is reproduced. |
| SRC-005 | [Process Run Crate 0.5](https://www.researchobject.org/workflow-run-crate/profiles/0.5/process_run_crate/), overview and action property table. Describes computational provenance, inputs, results, tool, agent, status and errors. | Table defaults missing status to success; this model preserves unknown. Embedded example uses 0.4 and 0.1 identifiers despite 0.5 heading. Mapping and executable conformance are held. |
| SRC-006 | [2018 Requirements text](https://www.hhs.gov/ohrp/sites/default/files/revised-common-rule-reg-text-unofficial-2018-requirements.pdf), 46.111(a)(7) and 46.116(e)-(f). Supports questions about privacy and documented consent exceptions. | Explicitly unofficial agency-hosted text. No claim of current consolidated law or global applicability. Consent payloads and decisions stay external. |
| SRC-007 | [PROV constraints](https://www.w3.org/TR/prov-constraints/), section 6.2.1, constraints 30, 33 and 34. Supports start/end and usage/generation ordering. | Recommendation dated 2013-04-30. Missing or uncertain time is not a license to fabricate precision. No validator for PROV instances was implemented. |
| SRC-008 | [Design selection](https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm), objectives and reserved resources for redos after mishaps. Supports separating repeat purpose from scientific interpretation. | No detailed design engine or inference method is admitted. Post-hoc hypothesis labeling is a local transparency rule, not a quoted requirement from this page. |

The hierarchy, candidate fields, local functions and strict ownership bindings
are original modeling proposals informed by the cited distinctions. Sources
do not endorse repository model IDs or certify these operations. No secondary
source or supplement claim serves as sole structural evidence.

The coordinator may run check_sources.py outside the sandbox. It is identical
to the WM-POL-017 checker except for the model ID. Preserve the distinction
between successful HTTP retrieval, version verification and substantive review.

Source/version hold remains open for all eight entries. Qualified profile
review must resolve the unofficial legal text, exchange example versions,
applicable updates and deployment-specific licensing before operational use.
