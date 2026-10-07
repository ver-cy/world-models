# Source review for WM-EAR-003

Reviewed 2026-10-07 by Codex. These are selected primary-source readings through
the web tool, not independent review, direct HTTP status measurements or proof
that an entire standard was checked. The proposed hierarchy, questions,
candidate fields, functions and service rules are local design decisions.
References support their subject concepts, not every governance requirement.

| Source | Browser evidence and admitted use | Remaining limitation |
|---|---|---|
| SRC-001 | [WRB corrected fourth edition](https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf) opened as a 236-page parsed PDF. Title, errata date, contents and field/analytical annex structure were inspected. The official documents page identifies the 2024 correction and says the field and horizon annexes replace the 2006 description guide. Used for versioned classification and diagnostic/profile concerns. | Individual classification keys and laboratory procedures were not comprehensively reviewed or implemented. |
| SRC-002 | [INSPIRE Soil](https://inspire-mif.github.io/technical-guidelines/data/so/dataspecification_so.html) opened as full HTML. Header states 3.2.0, 2024-01-31; section 5 defines observed and derived profiles and distinguishes layers from horizons. Sections on mapping and lineage support conceptual exchange concerns. | Internal older version language remains. No conformance suite, legal applicability or executable mapping was verified. |
| SRC-003 | [Soil Survey Manual landing page](https://www.nrcs.usda.gov/resources/guides-and-instructions/soil-survey-manual) opened. Its 2017 edition and chapter list support survey, mapping, interpretation, change, subaqueous and human-altered soil concerns. | Full PDF fetch failed because its 18 MB size exceeded the browser retrieval limit. No claim of full manual review or procedure verification. |
| SRC-004 | [Soil Health Assessment](https://www.nrcs.usda.gov/conservation-basics/soil/soil-health/soil-health-assessment) opened. It describes physical, chemical and biological indicators and comparison context. | Undated page, limited indicator guidance. No universal score or claim that larger values are always better. |
| SRC-005 | [SoilGrids layers](https://docs.isric.org/globaldata/soilgrids/SoilGrids_faqs_01.html) opened. Depth intervals, units/scaling, mean and quantiles, and carbon quantity distinctions inform prediction metadata. | Live documentation is not a pinned data release. No raster downloaded, no model or local accuracy validation, and no universal soil depth grid imposed. |
| SRC-006 | [FAO land evaluation Chapter 1](https://www.fao.org/4/x5310e/x5310e02.htm) opened. Sections 1.3-1.4 support use-specific evaluation and wider land/management context. | Historical framework, not a current national capability algorithm or site-specific agronomic assessment. |
| SRC-007 | [EPA RSL FAQ](https://www.epa.gov/risk/regional-screening-levels-rsls-frequent-questions) opened. Questions 1-3 separate screening, further evaluation and cleanup standards. | US example only. No numeric tables, current jurisdictional limits or legal disclosure rules admitted. |
| SRC-008 | [SOSA/SSN 2017 Recommendation](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) opened as HTML. Observation, sample, procedure and time concepts support evidence lineage. | Deliberately pinned 2017 edition. Newer working drafts were found but not imported. No RDF adapter or conformance implementation. |

All eight URLs had browser content access at the stated level. Direct HTTP
requests were not attempted under the owner's sandbox constraint. The count of
measured HTTP 200 responses is zero, not eight failures. `source-http-checks.json`
records not-attempted status. `check_sources.py` uses the exact WM-POL-017 checker
logic with only the model ID changed; the coordinator can run it outside the
sandbox. Success there will verify transport and hash bytes, not claim validity.

# Legacy and supplement reconciliation

The registry has legacy alias P10 and no relation-ledger rows for this model.
The legacy specification and 2026-10-06 unreviewed supplement were inspected as
leads. Neither contributes an admitted primary source or independent review.

- Retain soil description, classification, mapped support, property observations,
  capability, suitability and condition concerns where the sources above support them.
- Replace a single universal soil object with a scoped evidence aggregate and
  separately identified observed profiles, derived profiles, map units and samples.
- Reject mandatory sample-to-one-horizon and profile-to-one-map-unit assumptions;
  preserve composite support and qualified references. A field is not necessarily
  contained in one parcel. Fields and farm operations are external context.
- Reject automatic confirmation on threshold exceedance and clearance on work
  completion. Interpretations require applicable criteria and reviewer evidence.
- Reject blanket holder ownership and steward laboratory accreditation claims.
  Custody, rights, licences and competent authority are separate dependencies.
- Add biological indicators, prediction uncertainty, carbon quantity distinctions,
  censored results and precision-aware times as locally designed context questions.
- Legacy M1, K9 and F6 each map to more than one successor. Use Chemical Substance
  for analytes, Agriculture Operation for practices, Cultivated Organism for crops,
  Emission for flux and Sustainability Claim / PCF for claims. These and the other
  neighbor links are optional proposals, not ratified registry edges.
- Do not inherit the legacy conformance labels, wildcard imports, ISO 28258
  composition or a claim that the 2006 guide is the current WRB description basis.

No supplement or legacy source file was edited. Source/version, independent
review, jurisdiction/use profiles and executable conformance remain open holds.
