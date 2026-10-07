# WM-LIV-004 source review

Research date: 2026-10-07. Codex reviewed the browser-rendered evidence below.
The access timestamp in codex.result.json records this research session, not
a direct HTTP measurement. Seven sources had browser document or landing-page
content available; the BLM source was limited to official indexed excerpts.
This is selected-section review, not exhaustive review of every source.

Direct HTTP checks were not attempted because the owner states that the sandbox
blocks them. There are zero measured HTTP responses and zero measured HTTP 200
responses, not eight observed failures. The coordinator can run check_sources.py
outside the sandbox. It is the WM-POL-017 checker with only model_id changed.
HTTP success alone cannot establish claim support, current applicability,
license, authenticity or a verified edition. No response bytes were retained.

| Source | Evidence accessed | Admitted support and limits |
|---|---|---|
| SRC-001 | [FAO LCCS manual](https://www.fao.org/4/y7220e/y7220e06.htm), browser text, Chapters 2 and 3 | Distinguishes observed cover from land use; diagnostic criteria, scale and geographic context matter. Used for conceptual boundaries and questions, not universal thresholds or a local conformance claim. |
| SRC-002 | [FGDC standard](https://www.fgdc.gov/standards/projects/vegetation/NVCS_V2_FINAL_2008-02.pdf), browser PDF text, 126 pages available; selected contents, Appendix D pp. 68-75 and Appendix K p. 118 | Supports separate plot and observation identifiers, strata, assignment evidence and method metadata. Appendix K cautions about an overlap assumption in a stratum estimate. February 2008 edition; United States scope. No current national implementation or class catalogue was verified. |
| SRC-003 | [300 m product manual](https://land.copernicus.eu/en/technical-library/product-user-manual-fraction-of-green-vegetation-cover-300m-version-2/@@download/file), browser PDF text, 53 pages available; variable definitions, encoding and quality sections | Defines green cover viewed from nadir separately from LAI and FAPAR; describes scaling, missing codes and flags. The actual browser PDF says I1.20, 2026-07-16. An indexed search excerpt said I1.10, 2026-03-30; the draft uses the retrieved issue. URL is mutable and a content hash is still required. Product-specific numbers are not imposed globally. |
| SRC-004 | [BLM monitoring manual](https://www.blm.gov/sites/default/files/docs/2022-04/TR_1734_8_vol1_508.pdf), official indexed line-point intercept excerpt | Supports only distinctions between foliar and basal cover, and recording species hits with method context. Browser opening failed with Internal Error; an alternate official mirror also failed. Full edition and complete protocol remain unverified. No operational field procedure is reproduced. |
| SRC-005 | [SOSA/SSN pinned recommendation](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), browser text, observation classes and properties | Separates subject, property, procedure, result and phenomenon time. Used for conceptual alignment with a historical edition. Does not provide cover-unit identity or governance rules; those are local design proposals. |
| SRC-006 | [PROV-O pinned recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), browser text, overview and entity/activity/attribution examples | Supports derivation and accountable attribution. Local revision authority, retention, identity priority and concurrency are design choices, not normative PROV requirements. Attribution does not prove accuracy. |
| SRC-007 | [GBIF sensitive-data guidance](https://docs.gbif.org/sensitive-species-best-practices/master/en/), browser text, objectives and release decision sections | Supports risk-based generalization and checking disclosure through combined data. Adapted to vegetation products that expose linked localities; does not establish a universal release rule or legal authority. Living documentation URL needs a byte/version pin. |
| SRC-008 | [USGS publication record](https://www.usgs.gov/publications/rangeland-fractional-components-across-western-united-states-1985-2018), browser landing-page abstract | Supports a regional example of component cover time series and interpretation of change. The full scientific article and dataset were not reviewed. No reported trend, global conclusion, accuracy metric or causal claim is imported. |

The Bundle/Layer/Finding/Question hierarchy, candidate fields, service layers
and six functions are a proposed local design inferred from this evidence and
the repository contract. Sources motivate the distinctions; they do not attest
to the completed hierarchy. No external provider result is admitted.

The unreviewed supplement and legacy card are not included in the primary source
count. They have no authority to establish external facts or conformance.

Source-verification hold: verify all eight URLs outside the sandbox, check final
destinations and challenge pages, identify and retain allowed version/digest
evidence, read the complete field protocol, review license and regional
applicability, and independently confirm each mapping before promotion.
