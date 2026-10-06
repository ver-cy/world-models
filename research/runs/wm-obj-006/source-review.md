# WM-OBJ-006 source review

Research date: 2026-10-07. Codex read selected official browser content.
The hierarchy, questions, fields, service rules and local operations are original
model-design proposals informed by these readings. Sources do not prescribe this
hierarchy or certify its completeness. No source text is copied into the package.

| Source | Browser reading and admitted support | Remaining limit |
| --- | --- | --- |
| SRC-001 | [OPC UA for Machinery](https://reference.opcfoundation.org/specs/OPC-40001-1/full), displayed release 1.04.1 dated 2026-01-01. Sections 3.2, 8-17 and Annex C informed the distinction between unit identity, components, temporary equipment, mode, state and counters. Section 8 scopes serial identity; section 12 separates lost communication from known machine state. Section 14 distinguishes powered time and operating time. | The attempted older-version URL redirected to the current release. The admitted URL is rolling. No downloaded NodeSet or runtime conformance test. The standard intentionally leaves domain structure open. Our broad equipment root is not identical to its narrower MachineryEquipment term. Counter resets are modeled as anomalies or meter events, not endorsed as compliant lifetime-counter behavior. |
| SRC-002 | [Inspection guidance](https://www.hse.gov.uk/work-equipment-machinery/inspection.htm), sections on need, records, installation, intervals and competence. Supports applicability and evidence questions. | Great Britain work-equipment example. Not every item needs formal inspection. No universal interval, certificate or retention schedule is inferred. |
| SRC-003 | [Maintenance guidance](https://www.hse.gov.uk/work-equipment-machinery/maintenance.htm), page updated 2024-11-19, sections on planned work, breakdowns, logs, competent personnel and reporting faults. | Context is work equipment. The model references maintenance evidence and policies without reproducing physical procedures. Marking and legal transition details were not generalized from this page. |
| SRC-004 | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147), scope and energy-control program provisions. Supports authority, competence and policy references. | Exclusions matter. No universal isolation rule, procedural checklist or autonomous release is admitted. Current amendment pin and applicability need qualified review. |
| SRC-005 | [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/), observation, observed property, feature of interest, sensor, procedure, result, phenomenon time and result time. | Version-specific binding remains unverified. Unit, uncertainty and calibration fields are proposed quality requirements, not claims that every SOSA observation requires them. No ontology conformance implementation. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), recommendation 2013-04-30, entity/activity/agent and attribution/derivation concepts. | Provenance can describe a claim without proving truth, authenticity, legal ownership or competence. Retention and access rules are adopting-policy proposals rather than PROV-O mandates. |
| SRC-007 | [Regulation 2023/1230, consolidated 2026-07-27](https://eur-lex.europa.eu/eli/reg/2023/1230/2026-07-27/eng), selected scope, conformity, transition and instructions provisions, especially Articles 21-25 and 51-54 and Annex III 1.7.4.2. Supports document kinds, applicability and intended-use context. | Original OJ text showed an obsolete 14 January application date. The consolidated text and official corrigendum support 20 January 2027 with earlier provision-specific dates. No comprehensive legal review, present universal applicability, certification or safety assessment is claimed. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 timestamp grammar. | Syntax does not establish accurate clocks, event ordering, expiry, deadlines or retention. Date-only values preserve their precision. |

Supplementary source-discovery checks, not additional admitted source IDs:

- [Original OJ text](https://eur-lex.europa.eu/eli/reg/2023/1230/oj/eng) was read and superseded by the consolidated source for date-sensitive claims.
- [Official corrigendum](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32023R1230R%2801%29) was available in official indexed text and resolves the date discrepancy. The consolidated source was opened directly through the browser tool.
- [OPC release metadata](https://reference.opcfoundation.org/specs/OPC-40001-1) identifies 1.04.1, 2026-01-01.
- [Operation counter detail](https://reference.opcfoundation.org/specs/OPC-40001-1/14.2) was inspected to distinguish lifetime monotonic semantics from real-world anomalous readings.

All eight admitted URLs returned readable document content through the browser
tool. That is selected-content evidence, not a measured direct HTTP response,
independent claim review, current-version certification or full-document audit.
Direct HTTP requests were not attempted because the owner reported them blocked
in this sandbox. `source-http-checks.json` records zero attempts and no measured
statuses. `check_sources.py` is the example implementation with only the model ID
changed; the coordinator can run it outside the sandbox. A later HTTP 200 alone
would still not close version, applicability or substantive claim-support holds.

The supplement's references to ISO and classification dictionaries were leads
only. Their full texts and licensed dictionaries were not read or admitted.
