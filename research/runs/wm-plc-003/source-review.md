# Source review for WM-PLC-003

Research date: 2026-10-07. Codex performed browser-based source research. This
is neither an independent review nor a direct HTTP verification report. Exact
URLs and version labels are in codex.result.json. The source references below
refer to those records. Proposed local questions, groupings and record policies
are design inferences, not text prescribed by the cited standards.

| Source | Evidence inspected | Admitted use and limit |
|---|---|---|
| SRC-001 | [HY_Features 1.0](https://docs.ogc.org/is/14-111r6/14-111r6.html), selected conceptual model and water-body sections, including Table 20 | Identity separate from geometric realization, catchment and network links, water bodies, sections and strata. No complete UML conformance evaluation. The flexible local connectivity model is a design choice; no claim that the standard defines every tidal case. |
| SRC-002 | [GWML2 2.2](https://docs.ogc.org/is/16-032r2/16-032r2.html), fluid-body, property, surface and association sections | Water volume distinct from hydrogeological unit and management area; body shape, volume, surfaces and property evidence. No hydraulic solver or complete hydrogeological implementation. |
| SRC-003 | [WaterML catalogue](https://www.ogc.org/standards/waterml/), overview and version listing | Part 1 observation/time-series exchange role and published 2.0.1 identifier. Full Part 1 was not inspected and compliance is not claimed. |
| SRC-004 | [WaterML Part 2 1.0](https://docs.ogc.org/is/15-018r2/15-018r2.html), scope, definitions and conformance framing | Ratings, gaugings, sections, stage and discharge. Local applicability questions require actual rating evidence and do not supply a conversion algorithm. |
| SRC-005 | [NOAA CO-OPS API](https://api.tidesandcurrents.noaa.gov/api/dev), products, datum, units, time zone and bin sections | Datum-qualified levels; observed, preliminary, verified, prediction and model products; depth support. US service example only, with an unversioned documentation page. No service calls or live observations were retrieved. |
| SRC-006 | [USGS Water-budget methods](https://www.usgs.gov/publications/water-budget-methods), official indexed abstract | Control-volume accounting and residual-estimation concept. Direct browser open returned only a short page shell; full chapter and algorithms were not accessed. The broader Circular 1308 was discovered but not admitted. |
| SRC-007 | [Water Quality Portal guide](https://www.waterqualitydata.us/portal_userguide/), activity/result and detection-limit metadata tables | Activity and result identifiers, medium, time, depth, methods and multiple typed detection or quantitation limits. No threshold or drinking-water safety conclusion. |
| SRC-008 | [Water Framework Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32000L0060), Article 2 and selected Annex V text | Definitions and distinct status/potential concepts. Original-act text only. The alternate ELI URL returned a short shell; the CELEX URL exposed text. Some tables appeared as TABLE placeholders. Current consolidation, amendments, complete tables and local application remain open. |
| SRC-009 | [PROV-O](https://www.w3.org/TR/prov-o/), entity/activity/agent and lineage concepts | Evidence attribution and derivation vocabulary alignment. Does not establish truth, water ownership, access authority, retention schedules or the local service rules. |
| SRC-010 | [USGS Floods and Recurrence Intervals](https://www.usgs.gov/water-science-school/science/floods-and-recurrence-intervals), probability and accuracy explanations | Probability and uncertainty framing for extreme estimates, not scheduling or warning authority. The old special-topics URL redirected to the admitted URL. Detailed estimation methods remain out of scope. |

No source is admitted because it appeared in the supplement alone. The source
collection spans six organizational groupings and ten primary documents/pages.
Browser access establishes only the content available in the research tool.
It does not measure direct HTTP status, response hashes, current legal force,
all amendments, source licensing or every normative provision.

Direct HTTP was not attempted because the owner states it is sandbox-blocked.
source-http-checks.json records zero attempts, zero measured HTTP 200 responses
and null statuses. check_sources.py has the same implementation as the completed
wm-pol-017 checker with only its model ID changed. The coordinator can run it
outside the sandbox. A successful HTTP check would still need substantive
claim/version review; it cannot close the source hold by itself.
