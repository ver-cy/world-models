# WM-FLW-003 source review

Reviewed 2026-10-06 by Codex. All eight admitted primary sources were available
through the research browser. Review covered the selected concepts below, not
every provision or normative requirement. URLs and edition descriptions are in
codex.result.json. No source bodies are redistributed in this package.

Direct HTTP requests were not attempted under the owner-reported sandbox
restriction. No HTTP status was measured; zero measured HTTP 200 responses does
not mean the sources failed. check_sources.py reproduces the WM-POL-017 checker
with only the model ID changed. The coordinator may run it outside the sandbox.
An HTTP success would not itself verify version currency, applicability or claims.

| Source | Selected evidence and use | Limits |
| --- | --- | --- |
| SRC-001 | [EU General Food Law](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02002R0178-20260101), consolidated 2026-01-01. Articles 17-19 support operator responsibility, upstream/downstream business traceability and withdrawal/recall context. | The model does not convert business-recipient traceability into mandatory individual consumer identification. No complete current-law or Cyprus applicability assessment. |
| SRC-002 | [EU food hygiene regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02004R0852-20210324), consolidated 2021-03-24. Articles 4-6 and Annex II inform stage-specific control evidence, registrations and handling conditions. | Primary-production distinctions, exceptions and sector rules require review. A registration or HACCP reference is not proof that a particular lot is safe. |
| SRC-003 | [General Principles of Food Hygiene](https://www.fao.org/4/cc6125en/cc6125en.pdf), CXC 1-1969, revised 2022, published 2023. Sections 13-15 and 17-19 support records, identification, recall preparedness, transport and hazard-control evidence. | Guidance supplies no universal threshold for this model. Only conceptual references and original local design are included; no figures or standards text reproduced. A test sample cannot establish every unit's safety. |
| SRC-004 | [Global Traceability Standard](https://ref.gs1.org/standards/global-traceability/2.0.0/), Release 2.0, August 2017. Sections 4-5 and appendix B support traceable-object identification, data sharing and distributed responsibility; section 6 distinguishes custody and ownership. | This package does not mandate a particular identifier supplier, certify standard conformance or take ownership of trading-partner records. |
| SRC-005 | [EPCIS Standard](https://ref.gs1.org/standards/epcis/), browser returned Release 2.0, June 2022. Sections 7.3-7.4 support event, sensor, aggregation, transformation and correction concepts. | The URL is not edition-pinned. Aggregation and transformation are not interchangeable; local and regulatory event classifications need separate mappings. Bindings, event validation and runtime traversal remain unimplemented. |
| SRC-006 | [FDA traceability rule overview](https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods), living page. Key Features identifies covered-food/event-dependent records, lot-code context and traceability plans. | The page discusses a proposed extension and statutory non-enforcement before July 20, 2028 while also retaining an older January 20, 2026 sentence. This draft asserts no operative deadline; legal effect, exemptions and current implementation require review. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30. Sections 3-4 support attribution, derivation and revision links for assertions. | Provenance is not authenticity, legal authority, food safety or a complete audit system. Exact mappings require implementation and testing. |
| SRC-008 | [FAO food loss measurement](https://www.fao.org/platform-food-loss-waste/food-loss/food-loss-measurement/en), living technical platform. The Food Loss Index and case study sections support declaring measurement boundaries, stages, methods and uncertainty. | The local quantity balance is a proposed evidence view, not an implementation of the Food Loss Index or a generic inventory/waste engine. |

The primary evidence spans five institutional groupings if the joint Codex
commission and FAO are conservatively counted together: EU institutions, the
joint food standards/FAO grouping, GS1, FDA and W3C. Organization names identify
sources, not package owners. Stewardship roles are generic.

Retrieval notes: initial FAO openknowledge and GS1 current-standard landing
paths returned browser errors. The admitted FAO /4 PDF and versioned GS1 PDF
were then available. The final source list does not claim those failed paths
were verified. Discovery-only sources and the older hygiene compilation were
not admitted. The browser is a retrieval channel, not independent peer review.

Every bundle, layer, finding, function and composition link has primary source
references. Those references support concepts; the exact hierarchy, candidate
answer fields, service policy and local operation contracts are explicit design
proposals. The card supplement and legacy specification are not research sources.

Open gates: source currency, direct HTTP evidence, licensing for implementation
reuse, selected-claim independent review, local legal applicability and executable
conformance. No source gate is silently closed by structural validation.
