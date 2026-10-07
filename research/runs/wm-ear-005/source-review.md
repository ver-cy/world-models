# Source review for WM-EAR-005

Research date: 2026-10-07. Codex reviewed primary web evidence through the browser research tool. This is not independent verification. Browser content access and indexed search excerpts do not establish direct HTTP success, content hashes, latest-version status, licensing clearance or runtime conformance.

Direct HTTP was not attempted because the owner reports that it is blocked in this sandbox. There are zero attempted direct requests and no measured response status. `check_sources.py` uses the completed example's checker with only the model identifier changed; the coordinator can execute it outside the sandbox. A successful response will still require content and claim review.

| ID | Primary source and observed access | Admitted support and limits |
|---|---|---|
| SRC-001 | [UNDRR Hazard](https://www.undrr.org/terminology/hazard), substantive terminology page | Natural, anthropogenic and mixed origins; hazard characteristics and interacting events. Does not prescribe this aggregate design or a complete spatial schema. |
| SRC-002 | [UNDRR Disaster risk](https://www.undrr.org/terminology/disaster-risk), full short entry | Distinct risk inputs, temporal basis, residual risk and contextual tolerance. No universal numerical risk equation is admitted. |
| SRC-003 | [UNDRR-ISC 2025 classification landing page](https://www.undrr.org/publication/documents-and-publications/hazard-definition-and-classification-review-technical-report), substantive landing page | The older 2025-update URL redirected here. Establishes the edition and catalogue grouping only. The 1129-page profile collection was not fully read and its individual definitions or codes are not certified. |
| SRC-004 | [USGS GeoJSON Summary Format](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php), substantive format page | Separate event identifiers, time, update time, magnitude type, intensity fields and point geometry. A linked term page redirected to the summary. Do not claim that all detailed field definitions were retrieved. Generalized uncertainty, geometry-role and preservation rules are proposed design constraints. |
| SRC-005 | [USGS General Information Product 106](https://pubs.usgs.gov/gip/106/), indexed official abstract only | Search evidence supports annual exceedance probability and recurrence distinction. Browser open returned 403; alternate educational pages produced a challenge or failed fetch. Full text not admitted. No measured sandbox HTTP status exists. |
| SRC-006 | [NOAA/NIDIS Drought Basics](https://www.drought.gov/what-is-drought/drought-basics), substantive page | Multiple drought types, regional interpretation and uncertain beginning/end. No index formula, global threshold or detailed wildfire/tsunami profile is inferred. |
| SRC-007 | [CAP 1.2 standard](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html), selected introduction, message table and schema sections | Message status, scope, update/cancel references, identity, information and area structure. This proposal stores references and original evidence; it is not a CAP implementation or a public transmission authority. |
| SRC-008 | [EM-DAT Human Impact Variables](https://doc.emdat.be/docs/data-structure-and-content/impact-variables/human/), substantive section | Source-specific categories and estimation conventions require explicit definitions. The local model does not adopt rough estimation multipliers, equate all missing people with confirmed deaths or mandate summing overlapping categories. |
| SRC-009 | [EM-DAT Economic Impact Variables](https://doc.emdat.be/docs/data-structure-and-content/impact-variables/economic/), substantive section | Separate damage and reconstruction measures, nominal/adjusted amounts and underreporting. Environmental effect links are a proposed extension supported also by the risk and drought sources, not an EM-DAT conformance claim. |
| SRC-010 | [W3C PROV-O](https://www.w3.org/TR/prov-o/), selected starting, expanded and revision terms | Attribution, derivation and revisions support evidence lineage. Authority, retention, access and hash rules are adopting-Dimension design proposals, not requirements claimed from PROV-O. |

Nine admitted URLs provided substantive pages or selected sections. One provided only indexed official source evidence. Titles with no published edition use the access date rather than an invented release version. The access timestamp in source records denotes this research session's evidence access, not a successful direct request or complete-document review.

## Structural support and inference

The six bundles are a local design derived from the distinctions above. Sources support subject concepts; they do not mandate this hierarchy, candidate object groups, functions or sibling bindings. All functions are unimplemented local record operations with refusal paths. Storage, access, retention and role rules are proposed safeguards requiring an adopting profile.

- Context and classification: SRC-001, SRC-003, SRC-010.
- Hazard characterization: SRC-001, SRC-002, SRC-004, SRC-005, SRC-006.
- Occurrence and evidence: SRC-001, SRC-004, SRC-006, SRC-007, SRC-010.
- Exposure and risk context: SRC-002, SRC-005, SRC-006, SRC-010.
- Attributed consequences: SRC-002, SRC-006, SRC-008, SRC-009, SRC-010.
- Warning evidence and continuity: SRC-007, SRC-010.

No relation-ledger rows match this model. Local candidate links were checked against their proposed ownership boundaries; no registry relationship was created or ratified. Authorities and standards bodies are source publishers, never assigned as model or instance owners.

## Legacy and supplement reconciliation

Inputs: `models/planet-nature/P9-natural-phenomenon-and-hazard.md` and `card-supplements/world-p9-natural-phenomenon-and-hazard.json`. Their source bytes are hashed in `input-context.json`; both remain unmodified. The latter declares itself unreviewed and based on no newly read sources.

- Retain the distinction among hazard characterization, occurrence and warning, and references to independently mastered exposed subjects.
- Replace the standing-property-only definition with a context that can describe a process, potential or observed occurrence without conflating them.
- Permit unclassified and mixed-origin mappings, uncertain source attribution and multiple cascading events.
- A susceptibility area or deterministic extent can lack a probability; do not force every zone to have a return period.
- Preserve magnitude, local intensity and warning severity as separate measure concepts.
- A gradual event need not have a known end or final footprint; later information can revise an apparently closed assessment.
- Warning cancellation, expiry and lost feed connectivity are different assertions. No all-clear is inferred.
- The supplement's permission to redistribute warnings is not adopted. Local research functions only link evidence; external communication requires its own authority and terms.
- Do not inherit legacy wildcard imports or conformance labels. No operational authority follows from the registry's maintainer label.

Source/version, full hazard-profile coverage, authority and licensing applicability, executable conformance and independent-review holds remain open.
