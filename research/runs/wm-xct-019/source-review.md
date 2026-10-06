# Source review for WM-XCT-019

Reviewed 2026-10-06 by Codex. Eight primary documents from four organizations
were accessible through the web research tool. The selected sections below
support conceptual distinctions, not a claim that every provision was reviewed.
The hierarchy, record rules, questions and local functions are proposed modeling
choices. External documents do not prescribe this hierarchy or validate it.

Direct HTTP was not attempted under the owner-reported sandbox restriction.
No direct status code, response hash, redirect chain or HTTP 200 was measured.
`source-http-checks.json` records zero attempts, not eight failed requests.
`check_sources.py` uses the exact WM-POL-017 checker implementation with only
the model ID changed. The coordinator can run it outside the sandbox. An HTTP
success would establish reachability only, not substantive source verification.

| Source | Selected evidence and local use | Limit |
|---|---|---|
| SRC-001 | [CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), sections 2-3 and Appendix A, particularly ID.AM and ID.RA. Supports host scope, responsibilities, current/target context and risk-response references. | An outcome framework does not prescribe this implementation or certify a host. |
| SRC-002 | [CSAF 2.0](https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html), product_status and sections 6.1.27.7-9. Supports distinguishing product assertions, unknown applicability and a reason for not-affected claims. | The official standards landing page identifies Errata 01 of 2024-01-26. It was not integrated or exhaustively checked; an adopting exchange profile must pin it. Supplier assertions do not establish installed host state. |
| SRC-003 | [CVSS 4.0](https://www.first.org/cvss/v4.0/specification-document), introduction, nomenclature, vector and version history. Supports versioned score/vector context and separation from organizational prioritization. | No score calculation, calibration or probability interpretation is admitted. Document 1.2 was visible; future revision monitoring remains open. |
| SRC-004 | [STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html), common properties, Indicator 4.7 and Sighting 5.2. Supports attributed revisions, confidence, indicator validity and separate observation/interpretation references. | An omitted confidence is unspecified. Omitted valid_until is not an implicit source expiry; a local freshness rule is additional policy. No STIX parser or lossless mapping exists here. |
| SRC-005 | [TLP 2.0](https://www.first.org/tlp/), introduction and recipient label definitions. Supports disclosure constraints on projected security information. | Source markings supplement access and other applicable rules. TLP:CLEAR cannot erase unrelated disclosure restrictions. No source permission is inferred. |
| SRC-006 | [SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), response/recovery profile including RS.MA and RC.RP. Supports separate incident/response references, qualified recovery evidence and authorized communication. | April 2025 revision replaces the old unversioned lead. No universal reporting deadline, operational playbook or legal rule is adopted. |
| SRC-007 | [SP 800-40 Rev. 4](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r4.pdf), patch-management lifecycle and section 2.3.3. Supports recording deployment and verification as separate evidence. | Success is limited to assessed scope and revision; local records cannot install or verify patches merely by changing a status. |
| SRC-008 | [RFC 9334](https://www.rfc-editor.org/rfc/rfc9334.html), sections 4, 7-12. Supports evidence/result/policy distinctions, freshness and privacy qualification. | Informational architecture, not an Internet Standards Track protocol. The local model records references; it implements no attester, verifier or relying-party authorization engine. |

Source accessed_at values record this research session's serialization time after
the browser readings, not a direct GET timestamp. Web access was sufficient to
inspect the cited distinctions. Latest-version, errata, licensing, adopting-profile
applicability and independent claim verification remain open.

The card supplement explicitly reports that no new sources were read. Its CVE,
control, threat, patch and incident leads were checked against the sources above.
Its implication that every vulnerability has a CVE and that operational events
belong here was not admitted. ISO/IEC 27001, CVE and CWE remain possible later
alignment work, not additional admitted sources or a conformance claim.
