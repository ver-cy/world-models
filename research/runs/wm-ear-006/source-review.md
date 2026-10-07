# WM-EAR-006 source review

Research date: 2026-10-07. Codex reviewed selected content through the browser
research tool. The ten admitted URLs returned readable document text. This is
not a direct HTTP measurement, archived-body verification, exhaustive reading
or independent scientific review. Access timestamps record the research session,
not a guaranteed fresh origin response. No data files were downloaded.

| Source | Reviewed support | Limits |
| --- | --- | --- |
| SRC-001 | [WMO Cryosphere](https://wmo.int/themes/cryosphere): component list and hydrological/climate service context. | Broad scope authority, not a component measurement manual or warning mandate. |
| SRC-002 | [RGI glacier product](https://rgidata.org/user_guide/products/glacier_product.html): glacier identifiers, analysis identifiers, submission provenance and cross-version outline links. | RGI IDs can change between releases; GLIMS glacier IDs are not unique outline IDs. Original glims.org guide URL redirected to the new site landing page; the admitted URL is the readable specific guide page. No inventory payload checked. |
| SRC-003 | [NSIDC area versus extent](https://nsidc.org/learn/ask-scientist/what-difference-between-sea-ice-area-and-extent): concentration-weighted area versus threshold extent, 15 percent in the described products, coarse retrieval and melt-pond limits. | Threshold semantics are product-specific; no local ice safety or current operational product version is established. |
| SRC-004 | [GCOS Snow](https://gcos.wmo.int/site/global-climate-observing-system-gcos/essential-climate-variables/snow): area, depth, water equivalent and requirement dimensions. | Page points to 2022 requirements; its tabulated goals are not adopted as universal validation thresholds. |
| SRC-005 | [NSIDC frozen ground](https://nsidc.org/learn/parts-cryosphere/frozen-ground-permafrost): temperature-duration definition, ground materials and seasonal thaw. | Educational source; no site classification or ground-ice quantity is established. The draft uses at least two consecutive years and distinguishes ice content from temperature. |
| SRC-006 | [GCOS Permafrost](https://gcos.wmo.int/site/global-climate-observing-system-gcos/essential-climate-variables/permafrost): ground temperature, active layer and rock glacier velocity; depth and sampling support. | No field protocol or regional completeness claim. |
| SRC-007 | [GCOS Ice Sheets and Ice Shelves](https://gcos.wmo.int/site/global-climate-observing-system-gcos/essential-climate-variables/ice-sheets-and-ice-shelves): elevation, motion, mass/volume and grounding-line properties. | Page uses mass in the product list and volume in its table; draft keeps mass and volume distinct and requires conversion assumptions. |
| SRC-008 | [WGMS database versions](https://wgms.ch/data_databaseversions/): versioned state/change data, citation requirements and listed 2026-02-10 release. | Metadata page only. No dataset checksum, contents, license detail or completeness verified. |
| SRC-009 | [Glacier mass-change ATBD](https://confluence.ecmwf.int/spaces/CKB/pages/400511821/Glacier+Mass-Change+Product+Version+WGMS-FOG-2023-09+Algorithm+Theoretical+Basis+Document+ATBD): definitions and executive summary, issue 1.1 dated 2024-03-06, page update 2024-10-29. | Supports method, component and conversion distinctions, not a claim to implement its algorithm. The related WMO instrument-guide PDF failed browser retrieval and was not admitted. |
| SRC-010 | [CF 1.12](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html): selected coordinate/time metadata, calendar and conformance context. | Selected sections only, not a full standards audit. Source-calendar preservation is separate from administrative RFC 3339 instants. No tested mapping or CF conformance. |

WMO and its GCOS pages are counted as one organization. Other first-party
evidence comes from the RGI Consortium, NSIDC, WGMS, ECMWF and the CF community.
Scientific sources support domain distinctions. The proposed hierarchy,
questions, functions and service rules are local design inferences and are not
presented as normative instructions from those sources.

Direct HTTP checks were not attempted because the owner reports sandbox network
blocking. No response status is measured: zero attempts and zero measured 200
responses. This does not mean any source failed an actual HTTP check. Run
`check_sources.py` outside the sandbox for the direct GET report. It matches the
WM-POL-017 checker with only the model identifier changed. Origin reachability,
response challenges, exact source versions and claim support still require
coordinator review; an HTTP 200 alone does not close the source hold.

## Supplement and registry reconciliation

The 2026-10-06 supplement declares that no new sources were read. It is not
evidence and was not edited. Its useful component and measurement leads were
checked against the admitted sources. The all-frozen-water characterization is
qualified by thermally defined permafrost. The glacier identifier shorthand is
qualified by inventory versions and non-unique outline relationships. Hydrology
is not reduced to liquid water alone. Universal carbon-release implications,
unqualified multi-source combination and operational advisory relay are not
admitted as local capabilities. Hazard operations remain external references.

The registry contains no legacy alias or specification reference for this row,
and the relation ledger contains no incoming or outgoing rows for WM-EAR-006.
The four neighbor links are explicitly proposed optional references. The
registry standalone-mm classification is a record-plane value; the subject
entry kind is entity. No shared registry change is made.
