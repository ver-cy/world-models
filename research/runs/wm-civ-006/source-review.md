# WM-CIV-006 source review

Research date: 2026-10-07. Eight admitted primary sources from seven organizations.
Browser retrieval exposed content for all eight admitted URLs. Selected relevant
passages were inspected; no claim of exhaustive document reading is made.
No direct HTTP requests were attempted, in accordance with the owner-reported
sandbox restriction. Zero responses were measured, so no status codes, response
hashes, redirect validation or current availability are certified.

The coordinator checker is copied from WM-POL-017 with only the model ID changed.
It is ready to run outside the sandbox. HTTP success alone will not discharge
claim support, version, licence or applicability review.

| ID | Primary source and inspected location | Admitted support and limitation |
| --- | --- | --- |
| SRC-001 | [Frascati Manual 2015](https://www.oecd.org/content/dam/oecd/en/publications/reports/2015/10/frascati-manual-2015_g1g57dcb/9789264239012-en.pdf), selected chapters 3-5; printed pp. 112-137 and 166-172; paras. 4.119, 4.123, 5.46, 5.49 | Statistical population, expenditure and personnel bases. Transfer double counting and distinct headcount/FTE motivate validation questions. Full manual and each national reporting implementation remain unverified. |
| SRC-002 | [Recommendation on Science and Scientific Researchers](https://www.unesco.org/en/legal-affairs/recommendation-science-and-scientific-researchers), 2017-11-13, sections I-III, paras. 1-14 | Broad actor scope, mandates, researcher conditions, training and accountable advice. No universal legal effect or single system controller is inferred. |
| SRC-003 | [Recommendation on Open Science](https://www.unesco.org/en/legal-affairs/recommendation-open-science), 2021-11-23, definition paras. 6-10 and infrastructure para. 18 | Shared services, output access, participation and justified restrictions. Access rights and reuse licences require separate profile evidence. |
| SRC-004 | [Main features of CERIF](https://eurocris.org/services/main-features-cerif/), unversioned overview | Supports research-information interchange as an alignment. Overview mentions refactoring; no concrete implementation version, complete vocabulary or mapping is verified. |
| SRC-005 | [DataCite Metadata Schema 4.6](https://schema.datacite.org/meta/kernel-4.6/), released 2024-12-05 | Selected release supports typed output, award and version links. It is deliberately pinned to 4.6 and is not claimed to be latest. Linked property pages listed below were inspected. No XSD conformance test was run. |
| SRC-006 | [San Francisco Declaration on Research Assessment](https://sfdora.org/read/), English declaration, general recommendation and funder/institution recommendations | Supports explicit assessment purposes and limits on journal metrics as proxies. Voluntary framework does not confer assessment or funding authority. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, qualified association and core entities/activities/agents | Supports conceptual evidence lineage. It does not certify truth, rights or a particular retention duration. Local revision rules are design choices. |
| SRC-008 | [European Code of Conduct for Research Integrity](https://allea.org/wp-content/uploads/2023/06/European-Code-of-Conduct-Revised-Edition-2023.pdf), 2023 revised edition, principles, research environment and section 3.2 | Supports integrity responsibilities and separation of allegations from findings. Local escalation questions do not implement investigations. European scope remains explicit. |

Supplementary navigation inspected for SRC-005:
- [Version 4.6 documentation](https://datacite-metadata-schema.readthedocs.io/en/4.6/).
- [FundingReference](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/fundingreference/).
- [RelatedIdentifier](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/relatedidentifier/).

The [integrity code landing page](https://allea.org/code-of-conduct/) confirmed the
2023 English edition link. The OECD publication landing page confirmed the 2015
edition. A research-organization identifier documentation URL returned a browser
error and was not admitted. Search-only secondary results were not used as
structural evidence. No source bodies were copied into the run.

Source-to-finding coverage is explicit in codex.result.json. Proposed data fields,
questions and functions are local model design, not quotations or normative
source requirements. Independent external review, live verification, adopting
profiles and executable conformance remain open.
