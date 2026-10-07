# WM-EAR-010 source review, 2026-10-07

The hierarchy, questions, answer groups, ownership choices and operations are
authored design proposals informed by these selected primary-source readings.
They are not quoted standards clauses or implemented scientific algorithms.
All ten admitted URLs yielded document content through the web research tool.
Only the sections described below were assessed; complete conformance and
immutable copies of living documentation were not verified.

| Source | Reading and admitted support | Limit |
| --- | --- | --- |
| SRC-001 | [GOOS Essential Ocean Variables](https://goosocean.org/what-we-do/framework/essential-ocean-variables/), physical, biogeochemical, biological and cross-disciplinary lists. Supports the breadth of variable families. | Overview only. Does not establish analytical protocols, thresholds or complete ecosystem coverage. |
| SRC-002 | [CF 1.12](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html), variable metadata, coordinates, calendars and cell-method sections. Supports preserving native axes and aggregation context. | Deliberately pinned edition, not claimed latest. No standard-name release pin or executable round-trip mapping. |
| SRC-003 | [TEOS-10 overview](https://www.teos-10.org/), salinity and thermodynamic framework. Supports separating measured and derived quantities. | Overview is not a tested software release or conversion procedure; no equations implemented. |
| SRC-004 | [Argo Data FAQ](https://argo.ucsd.edu/data/data-faq/), real-time/delayed-mode records, adjusted data and error fields, trajectory and optical-proxy notes. | Source-specific examples; no universal sensor accuracy or fixed correction factor admitted. Living revisions remain unpinned. |
| SRC-005 | [QARTOD flags manual](https://cdn.ioos.noaa.gov/media/2020/07/QARTOD-Data-Flags-Manual_version1.2final.pdf), version 1.2, definitions and tables 1-3. Supports preserving evaluation meaning and test history. | U.S. program example; numeric codes are not silently transferred to another scheme. No variable-specific QC algorithm adopted. |
| SRC-006 | [SensorThings Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html), observation and feature-of-interest sections, particularly table 18. Supports source bindings and distinct time roles. | API defaults, including assigned times, do not establish actual observation time. No server or conformance tests provided. |
| SRC-007 | [OBIS eMoF](https://manual.obis.org/format_emof.html), measurement type, unit, event and occurrence linkage, sampling facts. | Conceptual biological evidence linkage; no occurrence master, taxonomy or full ecology protocol. |
| SRC-008 | [Marine product definitions](https://help.marine.copernicus.eu/en/articles/4575382-definition-of-the-model-data-types-available-in-the-copernicus-marine-service), forecast, hindcast, analysis and reanalysis sections. | Service-specific help. Its forecast wording is ambiguous about NRT analysis, so only the distinction of future estimates, past estimates and assimilation is admitted. Product classes remain explicitly separate in this proposal. |
| SRC-009 | [PROV-O](https://www.w3.org/TR/prov-o/), derivation, attribution and revision concepts. | Traceability does not establish scientific validity, licensing or legal authority. No general provenance runtime. |
| SRC-010 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6. Supports explicit seconds and offsets for actual instants. | Native scientific calendars, precision and unknown clocks are preserved separately; no fabricated civil timestamps. |

## Availability and version hold

Direct HTTP requests were not attempted in this run because the owner explicitly
reported that they are blocked in the sandbox. There are zero attempts and zero
measured HTTP 200 responses. This is not evidence of ten remote failures.
Web research content access does not expose direct response status or a local
body digest and must not be promoted into an HTTP-status claim.

source-http-checks.json records the honest unmeasured state. check_sources.py
uses the WM-POL-017 implementation verbatim except for the model identifier.
The coordinator can run it outside the sandbox. Even successful HTTP checks
will not close claim-support, licensing, current-version or independent-review
holds by themselves. No source bodies are redistributed.

## Untrusted supplement disposition

- The 2026-10-06 supplement was read as a lead and left unchanged.
- Retain variable, quality, platform-reference and model-product themes only
  where the readings above support their qualified inclusion.
- Reject location, depth and time as sole observation identity. Different
  sensors and revisions can describe the same support; preserve master IDs.
- Accept quantity/scale awareness, but do not implement or authorize automatic
  conversion from a prose claim.
- Do not turn unreviewed suggestions for human review into universal law.
  Accountable roles and an adopting profile govern local record changes.
- No legal claim about marine scientific research consent was admitted.
  Permissions remain a profile-review dependency.

## Boundary and source-to-proposal distinction

The registry has no legacy alias or existing specification reference. There
are no WM-EAR-010 rows in the relationship ledger. The registry parent is
WM-PLC-003 Water Body. The proposal reconciles it as a candidate REFERENCE:
an assessment is an aggregate of assertions concerning water, not the water
body. Other registry links are explicit optional candidates, not ratified edges.

Metadata questions for chemistry, ecological limitations and distribution are
requirements proposed by this research. The cited overviews motivate those
questions but do not supply complete analytical protocols or legal rules.
Scientific profile review remains a hold. No brand or company is assigned
an owner role; source organizations identify evidence only.
