# Source review for WM-EAR-007

Reviewed by Codex on 2026-10-07. This is selected claim review, not independent
verification of every document, current legal version or implementation.
Source identifiers resolve to exact URLs in codex.result.json. Seven official
pages returned readable browser content. One legal source supplied indexed
official excerpts while direct browser openings returned a robot challenge.
No direct HTTP requests were attempted under the owner-reported sandbox block.
Zero measured HTTP 200 responses means zero measurements, not eight failures.
The coordinator can run check_sources.py outside the sandbox. Its logic matches
WM-POL-017 exactly except for the model identifier.

| Source | Read evidence and supported concept | Limitation |
| --- | --- | --- |
| SRC-001 | [WHO publication overview](https://www.who.int/publications/i/item/9789240034228), title, date, overview and ISBN. Pollutant-specific health guidance motivates a separate guideline reference. | Full 290-page guideline and numeric tables were not reviewed. No numeric thresholds are copied. |
| SRC-002 | [Official EU act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024L2881), official indexed Articles 30-32. The recast has staged transposition, repeal and application provisions. | Both TXT and ELI browser openings returned a robot challenge. Indexed text supports the transition issue only. No current consolidation or national implementation is verified. |
| SRC-003 | [AQS overview](https://www.epa.gov/aqs), overview and documentation links; page displays last update 2026-08-10. Observations, station metadata, meteorology and QA information are related but distinct. | Manuals, live datasets and API behavior were not tested. |
| SRC-004 | [SensorThings Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html), metadata and sections 8.2.4-8.2.8. Observation and feature identity, result units, phenomenon time and result time inform mapping questions. | Conceptual alignment only. The API can assign server time to an omitted phenomenonTime; an adopter must detect that provenance instead of claiming actual measurement time. Errata and conformance tests remain unverified. |
| SRC-005 | [European Air Quality Index](https://airindex.eea.europa.eu/AQI/), About and methodology sections. Pollutant availability, measured/modelled distinctions, gap filling, hourly context and forecast validity inform index questions. | Dynamic unversioned page, no archived methodology digest. No breakpoint table or specific scheme algorithm is implemented. |
| SRC-006 | [Air Sensor Collocation](https://www.epa.gov/air-sensor-toolbox/air-sensor-collocation), introductory explanation of periodic checks, side-by-side comparison and corrections. | No instrument-specific performance or calibration claim admitted. |
| SRC-007 | [PROV-O recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), sections 3.1-3.3 and revision/invalidation terms. Supports conceptual lineage and attribution. | Does not establish data truth, legal authority, privacy policy or tamper-proof logging. |
| SRC-008 | [Ambient data review guidance](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1013CPT.txt), title, disclaimer, sections 1 and 4 with completeness and certification passages. Review, qualification and certification have different purposes. | August 2021 guidance and extracted text, not a verified current regulation. No universal thresholds, deadlines or QA acceptance matrices imported. |

The hierarchy, candidate answer groups, artifact identities and service rules
are proposed design choices informed by these sources. Source references do
not mean an external authority prescribes this hierarchy or the local roles.
No external document or source body is reproduced in the evidence pack.

## Supplement reconciliation

The 2026-10-06 unreviewed supplement was read only. Its ambient-air boundary,
method flags, completeness and index concerns have independent support above.
Its station-pollutant-period identifier is qualified as a matching key: multiple
methods, revisions and competing derivations can otherwise collide. Its older
EU directive reference alone cannot establish current applicability; the recast
transition requires a dated jurisdiction profile. Its ban on changing validated
data is interpreted as a ban on silent destructive edits, not on attributable
correction and supersession. Its forecasting capability is limited to recording
external forecast evidence. The proposed station, emission and weather links
resolve to existing registry IDs but remain unpinned candidate bindings.

The registry has no legacy_alias, existing_spec_ref or outgoing/incoming
relation-ledger rows for WM-EAR-007. There is no legacy successor specification
to reconcile. The branch was read from .git/HEAD as feat/mega-model-registry;
no git command or clean-tree claim was made because parallel work is active.
