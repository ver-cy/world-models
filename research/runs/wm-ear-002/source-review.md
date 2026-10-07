# Source review for WM-EAR-002

Research date: 2026-10-07. Codex reviewed selected browser content and indexed
excerpts. Five full documents were browser-accessible; this is not a claim of
exhaustive full-document reading. Three IPCC sources were available only through
selected indexed excerpts. Their full retrieval failed. Browser service results
are not direct HTTP measurements from this workspace.

No direct HTTP checks were attempted because the owner reports they are blocked
in the sandbox. There are zero measured HTTP 200 responses, with all direct
statuses unmeasured. `check_sources.py` matches the WM-POL-017 checker except for
the model ID. The coordinator can run it outside the sandbox. A successful GET
would establish retrieval only, not version correctness or claim support.

| Source | Reviewed support | Access and limit |
|---|---|---|
| SRC-001 [WMO Climatological Normals](https://wmo.int/wmo-climatological-normals) | Definitions distinguish averages, period averages, normals and standard normals. This supports explicit period and product classification. | Full page accessible via redirect to the WMO community knowledge hub. Selected definitions and references reviewed. The linked 2017 calculation guide was not read; no missingness threshold is imported from it. |
| SRC-002 [CF Conventions 1.12](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html) | Sections 4.4, 6.1 and 7.4 describe calendar-qualified coordinates, spatial labels, climatological bounds and statistical methods. | Full HTML accessible; selected sections reviewed. Edition 1.12 is intentionally pinned. Newer editions exist in search results; this is not a latest-version claim. No complete CF implementation or conformance test was performed. |
| SRC-003 [U.S. Climate Normals](https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals) | The product page describes revision, missing-value estimation and differently homogenized station inputs that can confound comparisons. | Full page accessible; overview, comparison, definitions and update sections reviewed. U.S. example only, not a globally binding method or a source of universal completeness rules. Numerical datasets were not retrieved or recalculated. |
| SRC-004 [GCOS Essential Climate Variables](https://gcos.wmo.int/site/global-climate-observing-system-gcos/essential-climate-variables/about-essential-climate-variables) | Climate variables span atmosphere, ocean and land. Monitoring principles address sampling, instrument stability, change management and metadata. | Full page accessible; definitions and 2024 principles reviewed. Linked ECV requirement tables were not checked, and the proposed model does not claim complete ECV coverage. |
| SRC-005 [IPCC AR6 WGI Glossary](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_AnnexVII.pdf) | Indexed definitions distinguish conditional projection from climate prediction. | PDF open failed with browser-service 403. Limited indexed definition evidence admitted; full content, file bytes and current errata unverified. |
| SRC-006 [IPCC AR6 WGI Chapter 10](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-10/) | Indexed chapter evidence lists multiple regional evidence types and notes observational contributions to downscaling uncertainty. | HTML open failed with browser-service 403 and a later internal error. Selected indexed evidence only. Draft chapter search results were rejected. Full chapter and methods remain unverified. |
| SRC-007 [IPCC AR6 WGI Chapter 11](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter11.pdf) | Indexed final-chapter evidence distinguishes extreme magnitude at a frequency from frequency at a magnitude; definitions depend on context. | Final PDF open failed with browser-service 403; related chapter HTML also failed. Selected indexed final-report evidence only; review drafts were rejected. No fitted distribution or record-verification algorithm is claimed. |
| SRC-008 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Entities, activities and agents support derivation, responsibility and revision links. | Full recommendation accessible; selected starting-point and expanded-term sections reviewed. Alignment does not establish scientific truth, authority or a complete mapping. |

The source table provides conceptual grounds. The hierarchy, questions, local
functions, access controls and release workflow are original proposed model
designs. They are not purported quotations, prescribed source taxonomies or
mandatory WMO/IPCC workflows. Source organization names identify publishers,
not model owners. Owners and operators are represented by generic roles.

## Untrusted input reconciliation

The 2026-10-06 supplement reports that no new sources were read. Its normals,
quality, baseline and projection leads were checked against the sources above.
Its observation bundle would overrun the split boundary if treated as a local
observation master, so inputs are references here. Its single national-service
steward assumption is narrowed to a generic steward plus scoped authority. Its
claim that outdated normals understate extremes is not admitted as a universal
rule. Data processing and period differences must be evaluated instead.

The registered P4 legacy specification was read as migration input, not as a
source of truth. The 2026-10-05 split resolution assigns that legacy card to
WM-EAR-001. Its combined observation/forecast/climatology ownership and wildcard
imports are not inherited. Climate preserves the useful statistical lineage
concepts while keeping station, observation, forecast and warning masters
external. No previous-version URL for P4 will be assigned to this publication.

## Open verification work

- Run the coordinator HTTP checker and inspect redirects and challenge bodies.
- Review all three complete IPCC texts and applicable corrections.
- Pin adopting dataset editions, scientific profiles, licenses and neighbor bindings.
- Test calendar and baseline preservation, incomplete series, disputed extremes,
  revised station inputs, unsupported attribution and projection uncertainty.
- Obtain independent external review before canonical promotion.
