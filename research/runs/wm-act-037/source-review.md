# WM-ACT-037 source review

Reviewed 2026-10-06 by Codex. Eight admitted primary pages from five organizations
were accessible through the browsing tool. Selected relevant sections were read;
this is not a claim that every linked document or provision was reviewed.
No direct HTTP request was attempted because the owner reports that the sandbox
blocks them. HTTP statuses, response hashes and current-version verification are
unmeasured. The source accessed_at values record this research session, not a
successful direct HTTP probe. Run check_sources.py outside the sandbox to measure
the URLs. HTTP success alone will not close claim, version or applicability review.

| Source | Selected evidence and admitted use | Limits |
| --- | --- | --- |
| SRC-001 | [DDI DataCollection](https://ddialliance.github.io/ddimodel-web/DDI-L-3.3/item-types/DataCollection/) describes separate methodology, instrument, sampling and collection-event references, with agency, ID and version fields. Supports the external questionnaire boundary. | DDI 3.3 conceptual alignment; no XML instance mapping or conformance test. |
| SRC-002 | [Process quality guidelines](https://www150.statcan.gc.ca/n1/pub/12-539-x/2019001/process-concernant-eng.htm), selected design, acquisition and processing sections, distinguish frame and sample context, preparation, capture and later processing. Supports sampling evidence and handoff boundaries. | Canadian institutional guidance; not a universal mandate. No claim of full handbook review. |
| SRC-003 | [Collection Standard B1](https://www.census.gov/about/policies/quality/standards/standardb1.html), B1-2 and B1-3, supports response criteria, testing, training, monitoring and burden-aware collection planning. | Its institutional scope is preserved. No universal contact frequency, staff threshold or consent rule inferred. |
| SRC-004 | [Nonsampling Error Standard D3](https://www.census.gov/about/policies/quality/standards/standardd3.html), selected D3-2 and D3-3 provisions, supports documented quality indicators, rate weighting choices and repeated-wave attrition context. | Numeric institutional thresholds are not adopted. Appendix formulas were not reviewed or implemented. Nonprobability rates need an applicable definition. |
| SRC-005 | [Standard Definitions overview](https://aapor.org/standards-and-ethics/standard-definitions/) identifies the 10th edition (2023), final dispositions and outcome-rate interpretation. It warns that response rate alone is insufficient to determine nonresponse error. | Only the official overview was reviewed. Full code tables and formula text are deferred; no claim of a verified AAPOR calculator. |
| SRC-006 | [Professional ethics code](https://aapor.org/standards-and-ethics/), labeled revised June 2026, definitions and participant/privacy provisions support participation decisions, protection of identifiers and distinguishing generated data from human responses. | Professional code, not legal advice. Statutory exceptions, proxy authority, retention and jurisdictional rules require profile review. |
| SRC-007 | [Collection planning and management](https://www150.statcan.gc.ca/n1/pub/11-634-x/2016001/section3/chap4-eng.htm), sections 1 to 4, supports governance, resources, schedules, collection modes, burden and monitoring. | 2016 publication path; institutional organization and practices are not asserted current or transplanted as mandatory roles. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, starting-point attribution, association and derivation terms support evidence lineage. | Provenance cannot certify consent, eligibility, truth or authorization. No ontology conformance claim. |

The schema hierarchy, stable local identifiers, candidate answer fields,
role-scoped operations and conservative refusal rules are authored design
proposals informed by these concepts. They are not quoted source requirements.

Discovery also returned a GSBPM overview that failed to open and an obsolete
ethics URL that failed. Neither URL is an admitted source. The working ethics
page above was reviewed instead. No source content was inferred from failed
retrieval. No secondary source is admitted.

## Reconciliation of local leads

The registry has no legacy_alias and no existing specification reference for
this model. No matching former research run was found. The candidate registry
parent WM-DAT-009 is reconciled as an external instrument reference rather than
inheritance. There are no explicit WM-ACT-037 rows in the relation ledger.

The 2026-10-06 supplement is unreviewed and says it used no new sources. It is
not an admitted provider pass. Frame, wave, outcome and quality concerns have
independent support above. Its universal consent wording is replaced by an
applicable participation-basis question. Its physical-property rationale does
not justify omitting nonphysical mode, status, design and period properties.
Its automatic scheduling suggestion is not an implemented capability here.
ISO 20252 is not admitted: no normative text was reviewed. DDI and AAPOR are
limited conceptual alignments with explicit conformance holds.
