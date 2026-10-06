# Source review - WM-OBJ-014

Reviewed 2026-10-07 by Codex. All eight admitted URLs returned readable content
through the web tool. Review was limited to the selected sections below, not
every linked standard or the entire legal corpus. No direct HTTP request was
attempted under the owner-reported sandbox restriction. No HTTP status was
measured locally; zero measured HTTP 200 responses is not evidence of failure.
Run check_sources.py outside the sandbox to record response status and hashes.
HTTP success will still not close substantive version or applicability review.

The hierarchy, questions, candidate fields, roles and operations are proposed
model design informed by the sources. They are not verbatim standard provisions
or a claim that the sources prescribe this hierarchy. Organization names below
attribute evidence; no organization is assigned ownership of this model.

| ID | Primary source and selected evidence | Limits |
| --- | --- | --- |
| SRC-001 | [IFC IfcFurniture](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcFurniture.htm), IFC 4.3.2.0: semantic definition, occurrence/type distinction, placement, attachment and linked property concepts. Furniture can be permanently attached. | Conceptual alignment only. Linked property schemas and runtime mappings not exhaustively validated. |
| SRC-002 | [IFC IfcSystemFurnitureElement](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcSystemFurnitureElement.htm), IFC 4.3.2.0: modular components aggregated within furniture, constituent materials, nominal dimensions and condition references. | Does not make every part an independent complete furnishing; no implemented import/export. |
| SRC-003 | [CPSC clothing storage guidance](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Clothing-Storage-Units): product scope, exclusions, stability evidence, supplied restraint and warnings. | Guidance read at this admitted URL. Earlier alternate URL retrieval failed and FAQ retrieval returned a web-tool 403. Incorporated ASTM text and current CFR consolidation not read. A supplied kit is not proof of installation. No numeric test procedure is implemented. |
| SRC-004 | [CPSC upholstery FAQ](https://www.cpsc.gov/Business--Manufacturing/Business-Education/FAQ?p=3019&tid%5B3038%5D=3038): scope/exclusions, smolder-resistance evidence, labels and reupholstery. It distinguishes labeling from a universal certificate requirement. | Staff guidance, not a substitute for the rule. Current CFR and full incorporated test standard not verified. Smolder resistance does not mean fireproof. An earlier guessed guidance URL failed; the admitted FAQ was readable. |
| SRC-005 | [ADA Standards](https://www.access-board.gov/ada/): sections 226, 305, 306, 902 and 903 as context for scoped approach space and usable surfaces. | United States scoping and exceptions apply. No universal numeric dimensions, room approval or accessibility certification is encoded. |
| SRC-006 | [Decision 2016/1332](https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX:32016D1332): original act, criterion 1, criterion 9 and consumer information for materials, fitness, spare parts, disassembly and disposition information. | Historical voluntary ecolabel example. The original act has dated validity language; amendments, current consolidation and present eligibility were not verified. Do not infer a present universal warranty, spare-parts or disposal mandate. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/): Recommendation 2013-04-30, entity/activity/agent attribution and derivation concepts. | Conceptual evidence design only; attribution and a digest do not prove identity, authority or truth. |
| SRC-008 | [Regulation 2023/988](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988): original act, product identification context and Articles 35-37 on recall information and remedies. | Current consolidation and case-specific applicability remain open. An alternate ELI retrieval failed; the admitted CELEX page was readable. No automatic legal determination, outreach or remedy execution. |

Eight sources represent six issuing organizations as recorded, with the two EU
institutions treated as one regional evidence family for diversity assessment.
Evidence families are IFC, United States product safety, United States access
standards, EU legislation and Web provenance. None is an independent provider
review. Retrieval timestamps in the result record the research session, not a
claim that dynamic pages were substantively current at that instant.

Open source gate: independently verify each URL, pinned versions, current
consolidations, incorporated standards, licensing, applicability and translations
before operational use or promotion. Full source bodies were not retained.
