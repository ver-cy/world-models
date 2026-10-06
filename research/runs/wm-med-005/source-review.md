# WM-MED-005 source review

Research date: 2026-10-07. Codex reviewed selected official browser-mediated
content for eight admitted primary documents from five organizations. This is
claim-oriented research, not a full-document, independent or current-version
certification. No source payload was downloaded to the repository.

Direct HTTP checks were not attempted: the owner explicitly reports that this
sandbox blocks them. Consequently attempted_count is 0, measured HTTP 200 count
is 0 and every direct HTTP status is unmeasured. This differs from an attempted
request returning an error. Browser text retrieval is separate evidence and
does not establish direct HTTP status, response hashes or absence of challenges.
The coordinator can run check_sources.py outside the sandbox. Its code matches
the WM-POL-017 checker except for the model ID. HTTP success alone will not
close claim support, version, legal applicability or conformance holds.

## Admitted evidence and limits

- SRC-001: [PNG third edition](https://www.w3.org/TR/png-3/), retrieved as the
  2025-06-24 Recommendation. Abstract, static/animated image definitions, raster
  terms and sections 11-13 support sample/color/alpha and safe decoder context.
  The model uses these as raster examples; it does not impose PNG's supported
  sample depths or channel formats on all images. Inspection and security
  implementation, errata and adoption-version review remain open.
- SRC-002: [SVG 2 historical baseline](https://www.w3.org/TR/2018/CR-SVG2-20181004/),
  a Candidate Recommendation, not a final Recommendation. The
  [coordinate chapter](https://www.w3.org/TR/2018/CR-SVG2-20181004/coords.html)
  supports viewport, viewBox, units and transforms; the
  [conformance chapter](https://www.w3.org/TR/2018/CR-SVG2-20181004/conform.html)
  distinguishes processing modes, including secure static mode. The unpinned
  SVG2 URL served a newer 2026-10-06 Candidate Recommendation snapshot; this
  research deliberately uses the inspected historical baseline and does not
  claim currency. Implementation behavior and newer changes need review.
- SRC-003: [IPTC 2025.1](https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html),
  selected identity, descriptive, rights, location, source-type and region
  definitions. The unversioned entry redirected to this version. Relevant
  locators include Digital Image GUID, Digital Source Type, Image Region,
  Location Created, Location Shown, release fields and region structures.
  These support metadata assertions; they do not establish permission or
  identification truth. Exact field mappings, embedded/sidecar consistency,
  controlled vocabulary versions and newer revisions remain unverified.
- SRC-004: [IIIF Image API 3.0.0](https://iiif.io/api/image/3.0/), release dated
  2020-06-03 in its change log. Sections 1-4 separate image retrieval from
  repository management and define image requests and capability information.
  The delivery finding records parameters and observations, not an implemented
  service or color-management algorithm. Endpoint behavior was not exercised.
- SRC-005: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), served as the 2024-12-12
  Recommendation. Criteria 1.1.1, 1.4.1, 1.4.5 and 1.4.11 inform use-specific
  alternatives and presentation checks. Decorative treatment differs from
  informative and functional uses. No complete site or image conformance test
  was performed; this model records evidence and applicable exceptions.
- SRC-006: [PROV-O](https://www.w3.org/TR/prov-o/), 2013-04-30 Recommendation.
  Starting-point entities, activities, agents and derivation/revision properties
  support lineage references and attributable assertions. A conceptual mapping
  does not entail a complete RDF implementation or factual verification.
- SRC-007: [PREMIS 3.0](https://www.loc.gov/standards/premis/v3/premis-3-0-final.pdf),
  June 2015, revised November 2015 on the title page. PDF text extraction was
  available; selected model/identifier material, semantic unit 1.5.2 and the
  fixity discussion on printed page 258 were reviewed. These support logical
  object/file distinctions, digest scope and preservation-event evidence.
  Retention durations, tombstones and repository actions here are proposed
  governance rules, not universal PREMIS mandates. Visual PDF QA was unnecessary
  because only extracted prose, not layout, tables or figures, was used.
- SRC-008: [C2PA 2.2](https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html),
  a deliberately pinned baseline. Sections 2.2 and 14 distinguish assets,
  renditions, editorial change, signers and trust. Consumers assess assertion
  truth using other signals. The research records externally produced verifier
  reports with scope and trust-policy version. It runs no validator, asserts no
  latest-version status and does not certify implementations or credentials.

## Synthesis versus source mandates

The six-bundle hierarchy, questions, roles, identity precedence, local operation
contracts and access/retention defaults are proposed modeling decisions informed
by these sources and the repository protocol. They are not quoted normative
requirements. Each source reference means conceptual support for a proposed
node, not proof that every field is required by that source. Legal profiles,
specialist imaging domains, nested schemas and executable conformance remain
deferred. No secondary source is admitted. The supplement is not a source.
