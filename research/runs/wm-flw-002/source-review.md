# Source review - WM-FLW-002

Reviewed by Codex on 2026-10-06 through the web research tool. This is selected
claim support, not independent verification or a direct HTTP measurement.
Source access times in the result identify this research session. Eight primary
sources represent six organizations. No numeric water-quality limits are copied.
The proposed hierarchy, questions and service rules are authored design choices.

| Source | Browser evidence and admitted support | Limit |
|---|---|---|
| SRC-001 | [WHO safety plan overview](https://www.who.int/publications/i/item/9789240067691), overview and module index: preventive planning and monitoring concerns. | Full manual and corrigendum not read; no claim to implement its templates. |
| SRC-002 | [WHO 2022 guideline overview](https://www.who.int/publications/i/item/9789240045064): health-based targets and surveillance context. | Historical edition explicitly pinned. Search also surfaced a 2026 third-addendum summary; later material not admitted or reconciled. |
| SRC-003 | [Original EU directive PDF](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32020L2184), selected Articles 5-9 and 14: profile and responsibility boundaries. | PDF text available; HTML version challenged browser access. Current consolidation, national transposition and applicability unresolved. |
| SRC-004 | [EPA distribution resource page](https://www.epa.gov/dwreginfo/drinking-water-distribution-system-tools-and-resources), topic headings and overview: distribution risks and maintenance context. | Linked papers not comprehensively read; no treatment settings or universal operating requirements inferred. |
| SRC-005 | [EPA EPANET overview](https://www.epa.gov/water-research/epanet), capabilities: network, storage and time-dependent simulation concepts. | No software execution, calibration or engineering validation performed. |
| SRC-006 | [SensorThings 1.1](https://docs.ogc.org/is/18-088/18-088.html), section 8.2 including Datastream and Sensor: observation semantics and units. | Selected conceptual mapping; no full conformance audit or errata reconciliation. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), core entities and derivation: attribution and correction lineage. | A vocabulary alignment supplies no legal competence or truth guarantee. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6: timestamp syntax. | Local interval, precision and clock uncertainty policies remain profile choices. |

Two guessed EPA overview URLs returned browser-tool 404 reports and were not
admitted: /dwreginfo/drinking-water-distribution-systems and
/dwreginfo/distribution-system-water-quality. The admitted resource URL above
was separately opened and read. These reports do not measure local HTTP status.

No direct HTTP checks were attempted in this run: the owner states that sandbox
checks are blocked. source-http-checks.json records attempted_count 0 and no
measured HTTP 200 responses. check_sources.py copies the WM-POL-017 checker
exactly except for the model ID. The coordinator can run it outside the sandbox.
Even HTTP 200 plus a digest would not close current-version or claim-support
review by itself. Full manuals, later amendments, licenses and regional
applicability remain open. No source body was saved in this run.

The legacy F4 specification and unreviewed card supplement were read as inputs,
not admitted sources or independent provider output. Food layers, cold chains,
universal batch identity, inherited conformance and wildcard imports were
rejected. The water-only split is consistent with the local split-resolution
ledger. There are no matching canonical relationship-ledger rows; all new
neighbor links are proposed optional bindings.
