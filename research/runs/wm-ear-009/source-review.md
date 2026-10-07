# WM-EAR-009 source review

Reviewed 2026-10-07 by Codex. All six admitted sources supplied readable official
document content through the browser tool. Review was limited to the sections
listed below, not an exhaustive standards or errata audit. Source access times
in the JSON record describe this research session, not direct HTTP measurement.

| Source | Official document and reviewed support | Limits |
| --- | --- | --- |
| SRC-001 | [STAC 1.1, OGC 25-004](https://docs.ogc.org/cs/25-004/25-004.html): item, collection and asset distinctions; geometry and bounding boxes; datetime and interval rules; common metadata and extension mechanism. | Fixed community standard published 2025-10-14. The proposed hierarchy is local design. No API implementation or extension conformance was tested. |
| SRC-002 | [Processing Level](https://wiki.earthdata.nasa.gov/spaces/CMR/pages/109871916/Processing%2BLevel): identifier and optional description, named processing scheme, consistency and dialect guidance. | Page reports update 2026-06-02. This is collection-level guidance; individual product applicability needs evidence. No universal cross-mission level equivalence inferred. |
| SRC-003 | [Collection 2 QA bands](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands): pixel flags, sensor-specific saturation/occlusion definitions, fill, aerosol interpolation and temperature uncertainty. | Living page without a pinned edition. Used as an example of versioned quality semantics; no bit table copied into generic EO requirements. |
| SRC-004 | [CF 1.12](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html): sections 2.5, 3, 4, 5, 7 and 8.1 support variables, coordinates, units, cell methods, calendars, missing values and packing. | Version 1.12 dated 2024-12-04. Applicable encoding profile only; no universal CF requirement or physical-accuracy claim. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/): entities, generation, attribution and qualified derivation; revisions can be distinguished from other derivations. | Recommendation 2013-04-30. Provenance references do not prove truth, completeness or reproducibility. |
| SRC-006 | [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/): dataset/distribution distinctions, version relations, status, rights and checksum concepts. | Recommendation 2024-08-22. Generic vocabulary supplies alignments, not this model's local access or retention policy. |

Additional leads were not admitted: the EO GeoJSON standard open exceeded the
browser size limit; the general processing-level overview returned a browser
403; the scale-factor FAQ presented a robot challenge; CEOS overview URLs
returned browser errors. None of those retrieval outcomes is represented as a
direct sandbox HTTP test or as evidence that the source no longer exists.
ISO imagery metadata and CEOS analysis-ready criteria remain future profile
research. The six admitted sources alone ground the current structure.

The questions, candidate fields, hierarchy, local functions and governance
controls are original proposed model design inferred from these concepts. They
are not quotations or assertions that a cited standard requires the design.
No company or brand is designated as the model owner. Source issuers are named
only for evidence attribution.

Direct HTTP: zero attempts and zero measured HTTP 200 responses. The owner
reported sandbox blocking and requested a coordinator checker. All six URLs
remain pending outside-sandbox checks of redirects, status, challenge bodies,
hashes, version pins and claim support. Browser readability is documented here
but is not promoted to independent source verification.
