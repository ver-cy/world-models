# Source review for WM-OBJ-011

Reviewed by Codex on 2026-10-07 using browser search/open/find results. This is
claim-scoped research, not independent source verification. No direct HTTP
requests were attempted: the owner states that direct checks are sandbox-blocked.
Zero measured HTTP 200 responses means no measurement, not source failure.
The coordinator can run check_sources.py outside the sandbox. It matches the
WM-POL-017 checker except for the model ID. HTTP success alone cannot close the
substantive support or current-version gates.

The hierarchy, data groups, local functions and neighbor mappings are proposed
model design. Sources motivate their distinctions and questions; they do not
prescribe this hierarchy, its identifiers or its software operations.

| Source | Browser evidence and support | Limits |
| --- | --- | --- |
| SRC-001 | [FAA AC 20-62E Change 1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-62E_CHG_1.pdf), 14-page PDF accessible. Sections 8-10 distinguish identification, origin, eligibility and records for used parts; section 9 says an authorization tag does not approve installation. Sections 10-12 address history and storage. Supports designation, classification, properties, applicability, alternatives, recognition, preservation and maintenance questions. | Selected sections reviewed, not an exhaustive legal assessment. US civil aviation scope only. No current-law or supersession certification. No technical repair procedures reproduced. |
| SRC-002 | [EPCIS](https://ref.gs1.org/standards/epcis/2.0.1/) opened as a 229-page PDF. Header says Release 2.0, June 2022 although URL says 2.0.1. Selected event identity, eventTime, recordTime, read point and business location passages support occurrence and work reference projections. | Version discrepancy remains unresolved. No implemented EPCIS interface, vocabulary binding or claim that this definition is an event repository. |
| SRC-003 | [NIST traceability policy](https://www.nist.gov/calibrations/traceability), policy introduction and statement accessible. Supports a calibration-chain basis for measurement traceability and responsibility for one's own measurement results. | Does not establish part-specific tolerances, acceptance criteria, instrument suitability or an executable conformity decision. Revision not pinned. |
| SRC-004 | [IEC 62402:2019](https://webstore.iec.ch/en/publication/59531), public catalogue abstract and edition metadata accessible. Abstract supports obsolescence policy, lifecycle planning and resolution references. Edition 2.0 published 2019-05-29. | Full normative text was not accessed. No clause-level conformance claim. Public abstract cannot establish exact notice deadlines or a purchasing optimization procedure. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), recommendation text accessible. Starting-point entity/activity/agent classes and attribution, derivation and revision terms support lineage and evidence references. | A provenance statement does not authenticate the object or authorize the attributed actor. No implemented ontology mapping or reasoning profile. |
| SRC-006 | [EU 2023/1670 consolidated text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02023R1670-20250620), 2025-06-20 consolidation accessible. Selected Annex II repair, availability and serialized-part pairing provisions reviewed. Supports scoped support/access and functional-prerequisite questions. | Consolidation is a documentary aid; later amendments and all product exclusions were not exhaustively checked. No general availability duration or approval monopoly is asserted. The act's paired-part meaning must not replace generic serial-number meaning. |

Discovery leads excluded from the admitted six-source set: the GS1 component
identifier guideline returned a browser 403; architecture pages failed to open;
the glossary opened as an empty dynamic shell; the general specifications and
BIPM page failed to yield usable content. Indexed snippets were not promoted to
full-document verification. No CPID, GTIN or other optional identifier mandate
was inferred. The source set contains six primary sources from six organizations.

Unverified supplement standards (ISO 55000, ISO 8000, S2000M, ECLASS and UNSPSC)
are not admitted evidence or claimed implemented alignments. Supplement advice
about stock optimization and operational quarantine/scrapping is delegated to
the respective external master and authority instead of adopted as local powers.
