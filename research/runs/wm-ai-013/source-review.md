# WM-AI-013 source review

Reviewed on 2026-10-21 using the web retrieval service. All eight admitted URLs
returned readable text through that service. This is selected-section evidence,
not direct HTTP measurement or a full normative conformance review. The paper
source was reviewed only through its primary author abstract. No experiment,
statistical calculation or source availability test was executed locally.

| Source | Selected evidence and permitted use | Limits |
| --- | --- | --- |
| SRC-001 | [NIST, One variable at a time](https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm), discussion of main effects and interactions. Supports limiting claims from one background setting. | No AI-specific schema or universal causal guarantee. Undated section. |
| SRC-002 | [NIST, Two-Sample t-Test](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm), opening paired/unpaired distinction and threshold discussion. Supports explicit pair keys, signed differences and method assumptions. | No mandated t-test for arbitrary metrics; ordinary failure to reject is not an equivalence result. |
| SRC-003 | [NIST, Design selection](https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm), objectives, factor counts and resource constraints. Supports explicit comparison objectives and design choices. | A design-selection guide, not an ablation ontology. |
| SRC-004 | [NIST, Randomized blocks](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm), nuisance-factor and blocking discussion. Supports recording controls and allocation. | Blocking or common seed labels alone do not establish causal isolation. |
| SRC-005 | [W3C PROV-O](https://www.w3.org/TR/prov-o/), sections 2 and 3.1 and revision terms. Supports entity/activity/agent separation and evidence derivation links. | Conceptual alignment only; provenance is not evidence of experimental correctness. Recommendation date observed as 2013-04-30; errata not exhaustively checked. |
| SRC-006 | [RO-Crate 1.2 introduction](https://www.researchobject.org/ro-crate/specification/1.2/introduction.html), introduction and initial metadata example. Supports evidence packaging and contextual metadata. | The page navigation advertises a newer release; this draft deliberately selects 1.2 and makes no latest-version claim. Detailed mapping and conformance are deferred. |
| SRC-007 | [Demsar 2006 primary research abstract](https://www.jmlr.org/papers/v7/demsar06a.html), scope and recommended multiple-dataset comparisons. Supports a scope guard against transferring dataset-level tests to within-corpus items. | Full paper not read in this run. No specific test implementation or blanket recommendation admitted. |
| SRC-008 | [NeurIPS Paper Checklist Guidelines](https://neurips.cc/public/guides/PaperChecklist), claims, limitations and sections 4-8 plus rights guidance. Supports explicit experimental detail, variability and reproducibility limitations. | Living guidance, no immutable version or compliance claim. AI-specific field names and lifecycle rules are original local design proposals. |

The Bundle/Layer/Finding hierarchy, fields, operations, role grants, retention
rules and adoption gates are proposed local design. Source references identify
their methodological or provenance basis; they do not assert that an external
source standardizes this model. No source text is copied into the specification.
The registry purpose determines the common-corpus and common-scorer boundary.

Direct HTTP checks were not attempted because the owner reports they are
blocked in this sandbox. Therefore zero HTTP 200 responses were measured, not
eight failed requests. source-http-checks.json records null statuses and zero
attempts. check_sources.py duplicates the WM-POL-017 checker with only the model
ID changed, ready for the coordinator outside the sandbox. HTTP success alone
will not close version, content, applicability or independent-review holds.

The registry has an empty legacy_alias and existing_spec_ref. No relation row
mentions WM-AI-013; parent_ids identifies WM-AI-003. Candidate neighbor links are
research proposals requiring pinned contracts, not verified runtime bindings.
The expected card supplement file is absent. Registry provenance is historical
metadata and is not counted as an external provider review of this result.
