# WM-LIV-003 source review

Reviewed by Codex on 2026-10-07. This is a source-grounded design, not an
implementation or an independent scientific review. Field groups, identity
rules and local operations are proposed model design informed by the sources.
They are not represented as externally mandated requirements.

| Source | Evidence accessed | Admitted support and limits |
|---|---|---|
| SRC-001 | [Darwin Core guide](https://dwc.tdwg.org/terms/), browser text and selected term definitions | Taxon, occurrence, event and quantity evidence; quantity type is essential. The living guide mixes normative definitions with non-normative examples. No release-pinned mapping or conformance claim. |
| SRC-002 | [Humboldt guide](https://eco.tdwg.org/terms/), browser text, Survey, Site, Taxonomic Scope, Methodology Description and Sampling Effort | Survey extent and sampled area, target scope, reporting completeness and effort. Unknown effort must not be manufactured for compilations. Vocabulary does not itself establish detection probability or a population estimate. |
| SRC-003 | [Population assessments](https://www.fisheries.noaa.gov/insight/understanding-population-assessments), browser text, population definition and data sections | Marine assessment example; biological stock and managed multispecies complex differ. The latter is excluded from this model. The source's interbreeding and legal definitions are not generalized across all taxa. |
| SRC-004 | [Assessment models](https://www.fisheries.noaa.gov/feature-story/more-about-fish-stock-assessment-models), browser text and selected population/observation model passages | Population processes differ from predicted observations. The authored profile asks for method, diagnostics and uncertainty rather than asserting a calibrated model. No population estimator is implemented. |
| SRC-005 | [Supporting information](https://nrl.iucnredlist.org/assessment/supporting-information), official indexed excerpts only; direct browser open failed | Assessment scope, mature-individual quantity, population trend, structure and range context. Full supporting guidance and current criteria were not read. No numerical threshold, extinction finding, clonal counting formula or conservation classification is admitted. |
| SRC-006 | [Sensitive species guidance](https://docs.gbif.org/sensitive-species-best-practices/master/en/), browser text, principles and sensitivity documentation | Qualified information release and documentation of withholding/generalization. Review direct and indirect locality exposure. No universal masking resolution or legal entitlement is derived. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), browser text, starting-point terms and derivation | Trace assertion inputs, analysis and responsible roles. This is conceptual alignment; provenance neither proves biological truth nor grants authority. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), browser text, section 5.6 | Timestamp syntax with seconds and offset. The model separately retains coarse dates, seasons and interval precision without fabricated timestamps. |

Seven source pages were available as browser text; review was restricted to the
stated passages, not a full-document audit. The eighth was supported by selected
official indexed text. Browser retrieval is not a measured direct HTTP status,
current-version certification or license verification. All eight direct HTTP
checks are unrun here because the owner states that sandbox HTTP is blocked.
The measured HTTP 200 count is zero; that is not eight failed requests.
`check_sources.py` is the example checker with only its model ID changed. The
coordinator can run it outside this sandbox. Its response hashes and status
codes still require a separate content and claim review.

Failed discovery fetches, not admitted as sources: the IUCN Categories and
Criteria PDF at the library sites/library/files and efiles locations, and the
RedListGuidelines.pdf endpoint. Search excerpts mentioning clonal organisms
were insufficient to establish a counting method. Taxon-specific counting,
effective population size and environmental-DNA calibration remain deferred.

The source dates are bibliographic or access labels, not claims of current
regulatory force. In particular, the living TDWG references and IUCN guidance
need version pins. US marine examples do not establish universal law. No
factual population counts or actual management decisions are manufactured.
