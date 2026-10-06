# WM-XCT-004 source review

Reviewed by Codex on 2026-10-06 using browser-provided text and targeted section
retrieval. Eight primary documents from four organizations were admitted.
The hierarchy, field names and proposed operations are local design choices
informed by these sources, not structures mandated by them. No source body is
copied into this run. This is selected-claim review, not independent verification
of every provision, current version, erratum or implementation.

Direct HTTP checks were not attempted because the owner reports sandbox blocking.
No HTTP status was measured. Zero measured HTTP 200 responses does not mean eight
failed requests. `check_sources.py` is the WM-POL-017 checker with only its model
ID changed, ready for the coordinator outside the sandbox.

| Source | Evidence reviewed and use | Limits |
|---|---|---|
| SRC-001 | [NIST SP 800-53 Revision 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), AU-2/3/5/7/8/9/11/12, printed pages 66-78. Supports selected capture, event content, failures, protected review, time and retention. | PDF says December 10, 2020 updates. The [official landing page](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) announces Release 5.2.0 in August 2025. That newer release was not audited. The older PDF is explicitly pinned, not presented as the latest catalog. |
| SRC-002 | [NIST SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), sections 2-3 and 5.1.2 selected text. Supports collection architecture, review and disposal concerns. | Historical 2006 guidance. It does not establish modern product capabilities, legal periods or current deployment compliance. |
| SRC-003 | [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424), sections 4, 6.2.3, 7.1, 7.3 and 8. Supports source envelope, time quality and scoped sequencing; selected security text describes control-character and truncation risks. | A message protocol does not define this model's storage, guarantee delivery or establish complete capture. Full errata and transport profiles remain unverified. |
| SRC-004 | [RFC 5848](https://www.rfc-editor.org/rfc/rfc5848), introduction, section 7 and selected section 8. Supports signed-message origin, ordering and missing-message concerns. | The model records external verifier results. It supplies no signature implementation, algorithm recommendation or present-day security certification. |
| SRC-005 | [RFC 9162](https://www.rfc-editor.org/rfc/rfc9162), status and section 2.1.3/2.1.4. Distinguishes inclusion and append-only consistency proofs. | Explicitly Experimental and certificate-specific. Used as an optional proof pattern. No universal Merkle requirement, public anchor obligation or inference from membership to event truth. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and attribution/delegation terms. Supports links among agents, observations, activities and derived evidence. | Vocabulary alignment is not an authentication method or a legal allocation of responsibility. No full ontology mapping has been implemented. |
| SRC-007 | [FHIR R4 AuditEvent](https://hl7.org/fhir/R4/auditevent.html), sections 6.4.1-6.4.3. Supports stage-aware events, multiple observer records, activity versus recording time and restricted raw audit access. | Version 4.0.1, Trial Use resource. Healthcare example, not latest-version or universal conformance claim. Useful reports do not entail unrestricted patient or owner access to raw records. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), sections 4-5 and 5.6 format. Supports explicit timestamp offsets and syntax. | Does not establish clock accuracy, temporal identity or causal order. Binding profiles still need leap-second, precision and unknown-time tests. |

The RFC Editor redirected the RFC requests to its `/info/` pages and supplied
the document text. Browser access is recorded separately from the coordinator's
future direct HTTP report. The NIST PDFs were text-accessible; only selected
relevant sections were assessed, not all pages. The W3C and HL7 pages provided
their selected definitions and scope text.

EUR-Lex GDPR HTML and PDF endpoints were also attempted as a lead. The browser
returned only a three-line response, so GDPR was not admitted as a source and
no Article 15 or Article 30 interpretation is claimed. The supplement's ISO
reference was not admitted because its normative contents were not reviewed.

The unreviewed supplement and legacy S4 specification are local reconciliation
inputs only. No external provider research is attributed to them. See
`boundary-design.md` for dispositions. Jurisdiction-specific rights, retention,
lawful erasure, employee monitoring, transfers and admissibility remain adoption
holds, not conclusions drawn from the technical evidence above.
