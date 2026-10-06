# Source review - WM-ACT-011

Reviewed by Codex on 2026-10-06 using the browser research tool. Browser content
retrieval is distinct from a direct HTTP measurement. No direct HTTP checks were
attempted under the owner-reported sandbox restriction. Zero HTTP 200 responses
were measured; that is not a claim that any source is unavailable. The coordinator
can run check_sources.py outside the sandbox. HTTP success alone will not close
the substantive version, applicability or claim-support gate.

All eight admitted sources returned document text through the browser. Review
was limited to the passages identified below, not a claim of exhaustive reading.
The hierarchy and candidate functions are local design inferences, not structures
mandated by the cited publications. No source text is reproduced in the result.

| Source | Reviewed evidence and permitted use | Remaining limits |
|---|---|---|
| SRC-001 | [FAO WCA 2020](https://www.fao.org/4/i4913e/i4913e.pdf), chapter 6 paragraphs 6.1-6.14, chapter 8 crop area and irrigation concepts. Supports distinguishing management scope, land use and statistical periods. | Historical 2016-2025 programme. The [FAO publications list](https://www.fao.org/world-census-agriculture/publications/en) lists WCA 2030 for 2026-2035, but its linked document was not retrieved. Changes are not reconciled. Statistical guidance is not an operational law or the proposed aggregate boundary. |
| SRC-002 | [AGROVOC](https://www.fao.org/agrovoc/), description of concept resources and linked vocabularies. Supports terminology alignment. | No release snapshot or individual crop concept mapping was validated. No taxonomy, safety or identity certification. |
| SRC-003 | [WOAH chapter 4.3](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/en_chapitre_ident_design.htm), identification, registration, programme scope, data confidentiality and information-system provisions. Supports individual/group alternatives and event references. | Current-path text includes historical terminology; edition unverified. Do not infer universal tagging, national registration or current legal force. |
| SRC-004 | [Regulation 852/2004 historical consolidation](https://www.legislation.gov.uk/eur/2004/852/pdfs/eur_20040852_2008-10-28_en.pdf), Annex I Part A, especially sections II and III. Supports a regional example of hygiene, treatment, feed and analysis evidence. | Document date is 2008-10-28. EUR-Lex current and 2021 consolidation attempts returned an anti-bot page. No current EU, UK or adopting-jurisdiction compliance conclusion. |
| SRC-005 | [EPCIS version URL](https://ref.gs1.org/standards/epcis/2.0.1/), event model and error declaration/corrective event terms. Supports proposed output lineage and correction mapping. | URL says 2.0.1 while browser PDF identifies Release 2.0, June 2022. Do not claim exact errata verification or executable conformance. |
| SRC-006 | [SensorThings API 1.1](https://docs.ogc.org/is/18-088/18-088.html), sections 8.2.4-8.2.8 and observation table. Supports separation of observation target, property, units, phenomenon/result times and quality. | No endpoint was tested. Ingestion time and local representativeness checks are model design. Preserve a server-assigned time flag rather than treating an assigned time as observed. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and 5, activity/entity/agent, attribution and revision. Supports evidence provenance and record revision distinctions. | No complete ontology mapping or reasoning validation. The dossier is a local aggregate, not a claim that PROV-O requires this root type. |
| SRC-008 | [2018 hygiene guidance](https://food.ec.europa.eu/system/files/2018-10/biosafety_fh_legis_guidance_reg-2004-852_en.pdf), opening disclaimer and section 3.1. Supports product-dependent handover examples and rejects treating every on-farm activity alike. | Information document expressly lacks formal legal status. Do not use it as current normative authority. |

Primary-source diversity: FAO, WOAH, European legislative institutions, GS1,
OGC and W3C, plus the Commission guidance. These are source publishers, not
model owners. Owners and stewards remain role-based persons or organizations.

No sources were obtained from Claude or Grok. Their names in the registry's
historical provenance are not evidence of participation in this run.
