# WM-SPC-001 source review

Reviewed on 2026-10-07 by Codex. These are selected source readings, not an
independent review or current-version certification. Source IDs resolve to exact
URLs in codex.result.json. The hierarchy, questions, candidate fields, local
functions and service policies are proposed modelling choices inferred from
domain evidence and the repository contract, not verbatim normative schemas.

| Source | Access and evidence | Admission limit |
|---|---|---|
| SRC-001 | [Orbit Data Messages](https://ccsds.org/Pubs/502x0b3e1.pdf), 221-page PDF accessible. Selected sections 3-7 and tables for TIME_SYSTEM, MEAN_ELEMENT_THEORY and COV_REF_FRAME reviewed. | Supports representation and interpretation requirements, not implemented mapping or dynamics. PDF identifies April 2023 while catalogue metadata says May 2023; use document issue, do not claim latest edition. |
| SRC-002 | [Conjunction Data Message](https://ccsds.org/Pubs/508x0b1e2c2.pdf), 72-page PDF accessible. Selected paired-object, maneuverability, covariance and probability-method fields reviewed. | Advisory evidence does not establish a universal action threshold or permission to maneuver. Issue 1 with corrections is the selected evidence, not a claim no later issue exists. |
| SRC-003 | [Tracking Data Message](https://ccsds.org/Pubs/503x0b2c1.pdf), 113-page PDF accessible. Selected sections 2-3, participant/path and measurement-context examples reviewed. | Measurements and object correlations remain separate; no observation ingestion or estimator implemented. |
| SRC-004 | [DISCOS 3 primary author abstract](https://conference.sdo.esoc.esa.int/proceedings/sdc7/paper/151), 2017 proceedings page accessible. | Catalogue-independent identity, alias history, physical attributes, changing attachment and parentage support design choices. Full paper was not reviewed; historical population numbers and current service implementation are not adopted. |
| SRC-005 | [Toolkit on Good Registration Practices](https://www.unoosa.org/res/oosadoc/data/documents/2025/stspace/stspace95_0_html/st_space_095E.pdf), 2025 ST/SPACE/95 chapter 1 selected official indexed excerpts reviewed. Full web retrieval returned a tool-level 404 report. | Supports national/UN register distinction, launching-state roles and treaty/resolution basis only. Full text, latest status, national applicability and legal effects remain unverified. Related official presentation excerpts supplied filing fields but full retrieval also failed. No direct HTTP status was measured locally. |
| SRC-006 | [Debris Mitigation](https://orbitaldebris.jsc.nasa.gov/mitigation/index.html), public-authority overview accessible, including scoped requirements and end-of-mission planning. | Policy-level support only. Underlying standards and assessment methods not fully reviewed. No universal disposal period, numerical risk threshold or compliance certificate inferred. |
| SRC-007 | [Satellite Drag](https://www.spaceweather.gov/impacts/satellite-drag), explanatory content accessible after an original swpc.noaa.gov URL redirected. | Supports object-specific environmental dependencies and uncertainty. Excludes live dashboard, inconsistent page clock, historical population totals and operational recommendations. No claim about current conditions. |

The seven sources represent five publishing organizations. Six documents were
opened through the web tool, with review restricted to the sections stated;
one admitted source has indexed-excerpt support only. No source body is copied
into this run. Bibliographic source names are not model owners.

Direct HTTP GETs are unattempted because the owner reports the sandbox blocks
them. There are zero attempts and zero measured 200 responses; all statuses are
unmeasured. Web-tool content access is a separate evidence channel and is not
reported as a local HTTP test. check_sources.py is the WM-POL-017 implementation
with only the model ID changed. The coordinator can run it outside the sandbox.
HTTP success alone will not close substantive, version or applicability review.

The Registration Convention HTML and an older resolution PDF could not be
retrieved through the web tool and were not admitted as separate sources. No
ISO conformance claim or unavailable standard text is used.
