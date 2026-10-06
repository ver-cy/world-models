# WM-ACT-013 source review

Reviewed 2026-10-06 by Codex using browser search and document access. These are
selected source readings, not independent verification. The seven sources are
primary publications from five organizations. Source publishers are not model
owners. The proposed hierarchy, identifiers, candidate fields and local
operations are design inferences; none is claimed as a mandated source schema.

| Source | Evidence read | Supported use and limits |
|---|---|---|
| SRC-001 | [ISO 55000:2024 public catalogue](https://www.iso.org/standard/83053.html), overview, edition and lifecycle information | Asset lifecycle framing and separation from a whole management system. Public summary only; paid text and conformance requirements not read. |
| SRC-002 | [ISO 14224:2016 public abstract](https://www.iso.org/standard/64076.html), data categories, scope and exclusions | Equipment, failure, maintenance action, resource and downtime concepts. Petroleum-sector source; direct costs excluded. Exact tables, code lists and paid clauses not admitted. |
| SRC-003 | [Department of Energy guide](https://www.energy.gov/sites/default/files/2020/04/f74/omguide_complete_w-eo-disclaimer.pdf), Release 3.0, chapters 4 and 5, PDF pages 45-46 and 49-52 | Work history, work orders, resource references and contrasting programme approaches. Historical guidance supports questions, not current obligations or promised savings. Numerical performance claims are not adopted. |
| SRC-004 | [HSE maintenance guidance](https://www.hse.gov.uk/work-equipment-machinery/maintenance.htm), planning, competence and risk sections | Policy-level readiness and accountable work evidence. Great Britain example; no hazardous procedure or global legal rule is reproduced. |
| SRC-005 | [HSE inspection guidance](https://www.hse.gov.uk/work-equipment-machinery/inspection.htm), need, records, extent, intervals and competence | Inspection questions and qualified evidence retention. Not every quick check requires a formal record. No universal interval or retention duration is imposed. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 | Conceptual separation of evidence, activity and responsible actor; attribution and revision. These concepts do not prove physical truth, authority or fitness for use. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6 timestamp grammar | Seconds and offset representation for known instants; observed redirect to the RFC information page containing the text. Complete update and errata review deferred. |

The browser retrieved the guide text and official pages. Reading was restricted
to the sections above, not every page or linked document. Browser access is not
a measured direct HTTP check and does not establish a complete current version
chain, legal applicability, licensing clearance or independent factual review.

Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero attempts, zero measured HTTP 200 responses, all seven statuses unmeasured.
The sources must not be described as seven failed URLs. `check_sources.py` uses
the WM-POL-017 implementation with only the model ID changed. The coordinator
can run it outside the sandbox. Preserve the frozen unmeasured report before
overwriting `source-http-checks.json`. A successful response or matching digest
alone does not verify claim support, currency or applicability.

EN 13306 appears in the unreviewed legacy and supplement. No authoritative full
text was admitted for this run, so its terminology and conformance mapping are
deferred. No supplemental or historical provider claims were admitted as source
evidence.
