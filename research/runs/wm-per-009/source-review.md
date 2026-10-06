# WM-PER-009 source review

Reviewed by Codex on 2026-10-06 using browser retrieval of primary publications.
This is selected-section support review, not independent verification or a
complete standards conformance assessment. No source bodies are copied here.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
Zero HTTP 200 responses were measured; this is not evidence of broken URLs.
The coordinator can run check_sources.py outside the sandbox. It is identical
to the WM-POL-017 checker except for the model identifier.

| Source | Retrieved evidence and limitation |
|---|---|
| SRC-001 | [ESCO](https://esco.ec.europa.eu/en/classification/skills), descriptive paragraphs: types, languages, profile metadata and relationships. Page identifies v1.2.1 but its dynamic browser reports a temporary issue. No complete dataset or live concept record verified. |
| SRC-002 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), sections 3-10, including direct versus transitive hierarchy, cycle permissiveness and mapping semantics. Recommendation dated 2009-08-18. Selected semantics reviewed; no RDF fixtures executed. |
| SRC-003 | [CASE 1.1](https://www.imsglobal.org/spec/case/v1p1/), introduction and sections 1.3, 1.5-1.7. Final release 2025-01-24, issuer/provider/consumer and exchange scope. Initial uppercase URL failed in browser retrieval; lowercase admitted URL was readable. |
| SRC-004 | [CASE information model](https://www.imsglobal.org/sites/default/files/spec/case/v1p1/information_model/caseservicev1p1_infomodelv1p0.html), CFItem, association vocabulary and rubric criterion level sections. Source distinguishes item/grouping and typed links. Exact schema binding and errata still require implementation review. |
| SRC-005 | [O*NET Content Model](https://www.onetcenter.org/content.html), overview and worker requirements/characteristics sections. Skills, knowledge, abilities and job context are separate categories. Living page, no release pin or data snapshot admitted. |
| SRC-006 | [O*NET scales help](https://www.onetonline.org/help/online/scales), overview, scale definitions and anchor discussion. Occupational importance and level differ; common score ranges do not make semantics interchangeable. No personal scoring method admitted. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), entity, attribution and revision sections including wasRevisionOf. Recommendation dated 2013-04-30. Conceptual provenance alignment, no truth or authority certification. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002 timestamp profile. Browser resolves to the information page containing RFC text. Syntax only, with no inferred definition-effective-date rules. |

The authored hierarchy, local operation refusal rules, licensing/access controls,
revision pins and deletion safeguards are proposed profile design. Sources
support the underlying distinctions; they do not mandate this exact hierarchy
or every local control. Independent source review, release pinning, licenses,
translations, regional applicability and executable mappings remain holds.

## Reconciliation

The registry name is Skill / Competency Definition. The queue's shorter title
does not expand the subject to personal competence. Its three candidate
REFERENCE edges preserve assessment, position and credential ownership.
Legacy models/activity-work/K1-function-and-capability.md was read as input:
definition/taxonomy concerns are relevant; agent attribution, performance
evidence, capacity, availability and capability-profile contracts are excluded.
Legacy conformance labels and wildcard imports are not inherited.

The 2026-10-06 supplement was unreviewed and supplied no freshly read sources.
Its definition boundary, multilingual metadata and qualified mapping leads
were checked against the primary sources above. Its no-properties claim was
rejected: the entry has nonphysical properties. A pair of mapped endpoints is
insufficient identity for competing attributed mappings. Personal skill
matching is outside the functions here. IEEE and e-Competence references were
not admitted because their substantive texts were not reviewed. Supplement
neighbor proposals do not override the registry's three reference contracts.
