# WM-EAR-001 source review

Reviewed 2026-10-07 by Codex. Seven primary pages were accessible through the
browser research tool. Review was of selected text, not an exhaustive reading
of every linked document or every normative requirement. Direct HTTP requests
were not attempted because the owner reports that they are blocked in this
sandbox. HTTP statuses are unmeasured; zero HTTP 200 responses were measured.
The coordinator can run check_sources.py outside the sandbox. It matches the
WM-POL-017 checker except for the model identifier. HTTP success will still not
prove claim support, currency, licensing or conformance.

| Source | Selected evidence and permitted use | Remaining limit |
|---|---|---|
| SRC-001 | [NWS Climate versus Weather](https://www.weather.gov/climateservices/CvW), definition paragraphs distinguish a time/place atmospheric state from climatic distributions and normals. Supports separation of Weather and Climate. | Undated educational page; not a formal forecast-horizon or adoption rule. |
| SRC-002 | [WMO-No. 8 chapter index](https://community.wmo.int/site/knowledge-hub/programmes-and-initiatives/instruments-and-methods-of-observation-programme-imop/guide-instruments-and-methods-of-observation-wmo-no-8), volumes I, III, IV and V list variables, platforms, remote sensing, sampling and quality topics. | Index still labels 2021/2018. Search also surfaced newer edition notices. No normative chapter or current edition was verified; no engineering tolerance is admitted. |
| SRC-003 | [SensorThings 1.1](https://docs.ogc.org/is/18-088/18-088.html), section 8.2, particularly 8.2.7 and tables 18-19, distinguish observation, result, feature, procedure context and multiple times. | Server-assigned time defaults must be labeled if encountered; no transport timestamp is presumed to be a measured phenomenon time. Full API conformance untested. |
| SRC-004 | [CF 1.12](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html), sections 3.4-3.5, coordinate chapters, example 5.14 and section 7.3 support quality metadata, native calendars, reference/valid time and sampling statistics. | Deliberate version pin, not latest-version claim. No complete codec, units library or calendar conversion implemented. |
| SRC-005 | [Basic ensemble products](https://confluence.ecmwf.int/spaces/FUG/pages/673551037/Section%2B8.1.1%2BBasic%2Bensemble%2Bproducts), ensemble mean, median, spread and probability subsections explain interpretation and threshold/time support. | Living guide has no immutable revision pin in this run. No fixed model resolution, member count, calibrated probability or verification metric is asserted. |
| SRC-006 | [CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html), section 3.2 and 3.3.2 support message identity, references, status, applicability fields and time syntax. | CAP is an exchange standard, not evidence of issuer remit or a universal risk scale. Local adoption, geocodes, absent expiry and out-of-order messages require profile tests. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/), sections 3-4 identify derivation, attribution, revision and invalidation relationships. | Supports evidence linkage only; it does not certify truth, science quality or authorization. |

The Bundle/Layer hierarchy, local artifact form, role assignments, functions and
conservative acceptance rules are proposed design, informed by these concepts.
They are not presented as requirements mandated verbatim by the sources.
No secondary result was admitted. A WIGOS repository fetch returned a browser
503 error; it is excluded from the admitted source list. Direct HTTP status for
the seven admitted URLs remains entirely unmeasured.

The source-verification queue must retain live and version holds. Browser text
access is evidence of selected content access, not a direct network check or
independent review.
