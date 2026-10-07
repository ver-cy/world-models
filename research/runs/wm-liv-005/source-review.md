# Source review for WM-LIV-005

Research date: 2026-10-07. Codex reviewed selected primary-source material through
the web tool. This is claim support review, not independent review or a measured
HTTP check. Six documents were browser-readable; two were available only through
indexed evidence. No claim of complete document review is made. The hierarchy,
questions, proposed functions and service rules are local design inferences.

| Source | Evidence examined | Admission and limits |
|---|---|---|
| SRC-001 | [Darwin Core quick reference](https://dwc.tdwg.org/terms/), record metadata and taxonConceptID, with occurrence, organism, identification and measurement vocabulary context | Supports distinguishing a concept from its name and maintaining separate record identities. Quick reference mixes normative definitions with informative examples. Living page version remains unpinned. |
| SRC-002 | [Humboldt dated term list](https://eco.tdwg.org/list/2024-03-26.html), target and excluded scope, protocol, effort, absence and abundance reporting declarations | Supports recording sampling context and qualification. Later vocabulary changes are outside this dated alignment. Completeness declarations do not establish perfect detection. |
| SRC-003 | [Survey publishing guide](https://docs.gbif.org/guide-publishing-survey-data/en/), v1.0.2 header, sections 3, 5.5.2-5.5.7 and occurrence mapping context | Supports survey hierarchy and the separation of observations from sampling declarations. Section 5.5.3 treats absence as lack of detection within a stated scope. It is not a population-estimation method or diagnosis reference. |
| SRC-004 | [Tracking data model](https://www.movebank.org/cms/movebank-content/mb-data-model), core entities and reference-data paragraphs | Animal, tag, deployment and event are separate concepts. Deployment periods associate events with animals. Proposed quality/refusal rules are local design; no operational integration or capture method is supplied. |
| SRC-005 | [Categories and Criteria PDF](https://portals.iucn.org/library/sites/library/files/documents/RL-2001-001-2nd.pdf), official indexed bibliographic result, plus official categories-resource indexed description of Version 3.1 second edition | PDF and categories landing page returned web retrieval errors. Used only as a framework reference for externally attributed assessments. No thresholds, present status, assessment algorithm or full-text verification admitted. Coordinator must confirm bibliographic version and content. |
| SRC-006 | [Convention text PDF](https://cites.org/sites/default/files/eng/disc/CITES-Convention-EN.pdf), official indexed Article II and III excerpts | Supports policy-level distinction among listing categories and regulated trade. Browser PDF and HTML full retrieval failed. Current appendices, annotations, amendments, reservations and domestic law were not checked. No species-specific legal claim is made. |
| SRC-007 | [Sensitive occurrence guidance](https://docs.gbif.org/sensitive-species-best-practices/master/en/), version block, scope and principles 1-10, spatial/generalization documentation headings | Supports purpose-aware distribution copies, sensitivity reasons and review dates. Its scope excludes comprehensive personal privacy and licensing law; these remain profile holds. Local join-risk and least-privilege rules are design choices. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation metadata, starting-point provenance and wasDerivedFrom | Supports qualified attribution and derivation. Does not certify truth, legal authority, scientific adequacy or access. Local revision and disposition controls require implementation. |

## Direct source gate

No direct HTTP requests were attempted in this run, following the owner's
statement that sandbox checks are blocked. The measured HTTP 200 count is zero,
with zero attempts, not eight measured failures. `source-http-checks.json`
records this distinction. `check_sources.py` copies the WM-POL-017 checker with
only its model ID changed, ready for the coordinator outside the sandbox.
An HTTP success alone cannot close substantive claim, version or license review.

## Legacy and supplement reconciliation

Inputs: `models/planet-nature/P7-fauna-and-wildlife.md` and unreviewed
`card-supplements/world-p7-fauna-and-wildlife.json`. Neither is admitted as a
primary source. Their hashes and registry context are in boundary-context.json.

- Preserve wildlife observations, taxon references, movement evidence, habitat
  associations and protection context after the primary-source checks above.
- Separate masters now identified in the registry: Taxon, Organism Individual,
  Population, Habitat and Conservation Status Assessment. Their creation,
  lifecycle, estimation and assessment operations are not owned here.
- Reject the categorical claim that populations are estimated rather than
  counted. The proposed view distinguishes counts, indices and estimates.
- Reject a mark or tag as sufficient animal identity. Preserve uncertain
  matches and time-bounded deployment associations.
- Qualify kept-versus-wild boundaries using explicit status and time. Feral,
  introduced, rehabilitated or released animals require profile review.
- Replace the phrase critical habitat as a generic ecological label with
  habitat association; statutory designation needs separate legal evidence.
- Do not inherit legacy conformance labels, wildcard import versions, a right
  to publish precise data, or a steward's power to accredit tagging programs.
- Capture, tagging, mortality response and regulated trade remain referenced
  evidence or authority matters. Functions only propose local record changes.
- Legacy water-body, hazard and infrastructure links are optional future
  profiles, not mandatory dependencies. Health and husbandry remain external.

## Boundary decision before audit

Registry standalone-mm describes its registry placement, not a research-schema
entry kind. Proposed kind is aggregate: a scoped wildlife evidence dossier can
span multiple taxa, individuals and populations. It has explicit membership and
its own evidence-view lifecycle. It is neither one animal nor a universal taxon
registry. The relation ledger contains no WM-LIV-005 rows; all proposed neighbor
links are explicitly candidates and require pinned bindings before deployment.
