# Source review - WM-SPC-004

Research date: 2026-10-07. Sources are primary publisher documents. Source titles,
organizations and URLs in codex.result.json identify evidence publishers, not
model owners. The structure, questions and local service rules are proposed
modelling decisions derived from selected evidence, not text prescribed by a
standard. No source bodies were copied into this dossier.

Six source documents were browser-readable; two were available only through
indexed excerpts. A readable browser result is not a direct HTTP measurement or
proof of currency. Direct requests were not attempted because the owner reports
that the sandbox blocks them. No HTTP status was measured. check_sources.py is
the reference checker with only its model identifier changed, for coordinator
execution outside the sandbox. HTTP success alone will not close claim-support,
edition, legal-applicability or independent-review holds.

| Source | Evidence reviewed | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [Programme/project lifecycle chapter](https://www.nasa.gov/reference/3-0-nasa-program-project-life-cycle/), selected opening, lifecycle and closeout sections | Supports distinct programme/project context, decision gates and retained closeout evidence. Historical phase vocabulary is an example profile, not a universal or current mandatory rule. |
| SRC-002 | [Technical management chapter](https://www.nasa.gov/reference/6-0-crosscutting-technical-management/), selected technical planning, requirements, risk and data-management sections | Supports linked requirements and baselines, attributed risk decisions and controlled technical data. Local identity, patch, concurrency and access rules are proposed design. |
| SRC-003 | [ECSS-E-ST-70C PDF](https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-70C31July2008.pdf), 128 pages browser-parsed; selected sections 4, 5, 6.7 and Annex C | Supports ground/operations distinctions, responsibilities, operations concept, validation evidence and post-operational data access. The 2008 edition is not claimed as the latest. No operational procedure or spacecraft command extracted. |
| SRC-004 | [Registration toolkit](https://www.unoosa.org/res/oosadoc/data/documents/2025/stspace/stspace95_0_html/st_space_095E.pdf), ST/SPACE/95, indexed excerpt; repeated opens returned tool internal errors | Only the narrow State-registry/object submission link under Article IV is admitted. Full text, legal applicability and all responsibility/ownership claims remain unverified. Neither an internal tool error nor an excerpt is an HTTP status. |
| SRC-005 | [Satellite regulation and coordination](https://www.itu.int/en/mediacentre/backgrounders/Pages/Regulation-of-Satellite-Systems.aspx), selected framework and coordination sections | Supports separate administration, coordination, notification and MIFR assignment-status references. It is an undated explanatory page, not the complete Radio Regulations or a national licence. |
| SRC-006 | [Orbit Data Messages PDF](https://ccsds.org/Pubs/502x0b3e1.pdf), 221 pages browser-parsed; metadata and selected frame/time-system material | Supports a limited exchange-metadata alignment. The title page reports April 2023, while the indexed active catalogue reports May 2023 and an e2 file. The catalogue open returned a generic listing. This run uses the readable e1 URL and holds exact edition/errata reconciliation open. |
| SRC-007 | [COPUOS debris guideline summary](https://www.unoosa.org/documents/pdf/spacelaw/sd/COPUOS_space_debris_mitigation_guidelines.pdf), indexed excerpt; repeated opens returned internal errors | Supports voluntary guidance at policy level, including accident prevention and post-mission persistence. Summary issue date, full text and current national adoption remain unverified. No universal disposal deadline, technique or legal-compliance assertion is admitted. |
| SRC-008 | [Product realization chapter](https://www.nasa.gov/reference/5-0-product-realization/), selected overview and assurance distinctions | Supports different verification and validation purposes and configuration-scoped transition evidence. Proposed questions do not certify readiness or prescribe tests. |

The six readable documents come from four publisher organizations. Across all
eight admitted sources there are five publisher organizations. Several sources
belong to the same handbook and are not independent corroborations.

## Boundary and supplement reconciliation

The exact registry row and candidate relation are frozen in boundary-context.json.
No legacy_alias or previous specification is registered for this model. The
neighbor's legacy alias does not turn this model into a legacy successor.

The candidate outgoing CONTAINS relation to WM-SPC-001 is reconciled as conditional
COMPOSE membership references. The registry also lists that object model as a
parent, but no supplied rationale supports subtype inheritance. The undertaking
aggregate owns membership assertions and mission governance evidence; spacecraft
identity, physics and operations remain in external masters. One spacecraft may
participate in more than one undertaking over time.

The supplement is an untrusted lead and remains unchanged. Its programme,
space/ground and end-of-life themes were independently checked. Its universal
registration/designator assumptions were rejected: planned, cancelled and
unresolved records must remain representable. Its physical measurement fields
were delegated to participant assertions, with frame, time-system, uncertainty
and provenance qualifications. Its manoeuvrability claim was rejected as a
universal capability. Its statement collapsing responsibility into launching or
registering States was not admitted; roles and applicability require qualified
evidence. Disposal intent never demonstrates completed disposal. Its provider
attribution is not a provider result for this run.

## Adoption gates

Pin current versions and licences, inspect the two full UNOOSA texts, reconcile
CCSDS errata, and identify mission/jurisdiction applicability before operational
use. Build nested schemas and fixtures for cancelled missions, shared spacecraft,
mixed programme phases, stale orbits, configuration changes and continuing
closeout obligations. Restore independent external review before canonical
promotion. Browser evidence does not close any of these gates.
