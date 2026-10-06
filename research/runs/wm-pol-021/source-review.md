# WM-POL-021 source review

Codex reviewed selected official source content on 2026-10-06 through the web
tool. This is claim-level desk research, not independent legal review. Direct
HTTP requests were not attempted because the owner reports they are blocked in
this sandbox. The measured HTTP 200 count is zero, not a claim that the sources
failed. The coordinator can run check_sources.py outside the sandbox. It is
identical to the WM-POL-017 checker except for the model ID.

The selected propositions below inform an authored data model. Its local IDs,
questions, functions and service policies are design proposals, not provisions
purportedly mandated by the cited sources. Sources are cited by every structural
node; instance evidence must later identify the actual legal authority and text.

| ID | Official evidence and selected reading | Access and limits |
| --- | --- | --- |
| SRC-001 | [ECLI portal](https://e-justice.europa.eu/topics/legislation-and-case-law/european-case-law-identifier-ecli_en?init=true): identifier format, metadata and participating jurisdictions; page reports 2021-11-17 update. | Official indexed text available; direct web open returned Internal Error. ECLI allocation is optional and does not establish authenticity or legal status. Current national implementation not verified. |
| SRC-002 | [Akoma Ntoso 1.0 Part 1](https://docs.oasis-open.org/legaldocml/akn-core/v1.0/os/part1-vocabulary/akn-core-v1.0-os-part1-vocabulary.html): 2018-08-29 standard, section 6.6 judgment structure, judicial metadata, citation and opinion elements. | Full document available to web tool; selected sections inspected. Representation vocabulary supports alignment, not mandatory legal content or tested conformance. |
| SRC-003 | [CPR Part 40](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part40): rules 40.1-40.7, 40.8A, 40.12, 40.13 and 40.20. Maker/form, service, effect, corrections and non-sanction dispositions support separate fields. | Full online text available. England and Wales civil scope, exceptions and court directions apply. No universal deadline or automatic effect evaluator admitted; amendment currency not independently established. |
| SRC-004 | [CPR Part 52](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part52): rules 52.1 and 52.16. Appeal generally does not operate as a stay, subject to the listed exceptions. | Full text available; selected provisions inspected. Refutes a blanket pending-appeal/no-effect rule. Does not establish finality for any individual decision. |
| SRC-005 | [Federal Rules of Civil Procedure](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf): title identifies December 1, 2025 edition. Rule 58 at PDF pages 101-102 separates entry from document requirements; Rule 62 at page 104 gives qualified stay rules. Rule 5.2 at pages 29-30 concerns filing privacy. | Official judiciary landing page links this PDF. Text retrieved and selected provisions inspected. Federal civil scope only; filing privacy is not imported as a universal judgment-publication rule. Full procedural or amendment audit not performed. |
| SRC-006 | [Convention](https://www.echr.coe.int/documents/d/echr/convention_eng): title and amendment note; Article 6 at PDF page 5; Articles 40-46 at pages 13-14. Court-specific finality, reasons, separate opinions and binding-force provisions support qualified status and attribution questions. | Full English PDF text available; selected provisions inspected. Court-specific provisions are not generalized. Article 6 does not confer unrestricted internet publication or reuse rights. National application, ratifications and privacy rules remain profile work. |
| SRC-007 | [UNCITRAL Model Law](https://uncitral.un.org/sites/uncitral.un.org/files/media-documents/uncitral/en/07-86998_ebook.pdf): official indexed Article 31 excerpt covers award form, date/seat, delivery and reasons exceptions. Article 33 heading identifies correction, interpretation and additional awards. Indexed explanatory note distinguishes recourse under Article 34 from recognition/enforcement under Articles 35-36. | PDF web opening returned Internal Error; selected official indexed content only. Full retrieval and enacted local versions remain open. No article-specific deadline or exhaustive setting-aside grounds admitted. |
| SRC-008 | [CPR Part 5](https://www.justice.gov.uk/courts/procedure-rules/civil/rules/part05): rules 5.4B-5.4D distinguish party and non-party document access. | Full text available; selected access provisions inspected. Rule 5.4C(4) restrictions concern statements of case; they are not claimed as a general judgment-redaction provision. |
| SRC-009 | [PROV-O](https://www.w3.org/TR/prov-o/): 2013-04-30 Recommendation, Entity, Activity, Agent, attribution, derivation and revision relations. | Full text available; selected definitions inspected. Local provenance patterns are proposals. Provenance does not certify truth, authority or legal effect. |
| SRC-010 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html): July 2002, section 5.6 timestamp grammar. | Full text available; timestamp grammar inspected. Seconds and offset syntax do not supply legal date interpretation, calendars or deadline rules. |

Eight documents were available as full web-tool text, with review restricted to
the sections identified above. Two sources were reviewed through official
indexed text only. No claim is made to have read every page of any source or to
have measured a direct HTTP response, current-law consolidation or source-body
digest. All versions, legal applicability, licensing and instance conformance
need further verification before operational use. Research schema validity is
compatible with this explicitly held reviewable-draft status.

# Supplement and registry reconciliation

The unreviewed supplement was a lead only. It supplied no admitted evidence.
Identity, operative content, reasoning and publication concerns were independently
grounded above. The statement that legal effect depends on finality, and the
blanket prohibition on treating a pending-appeal decision as binding, were
rejected. Finality, effect, review and stay are separate scoped assertions. A
decision need not contain sanctions or remedies; declaratory and negative
outcomes are included. Nonphysical properties exist even though physical
measurements do not apply to the root. Court-officer and reasons exceptions
prevent a universal mandatory judge/signature/reasons template.

The registry has no legacy_alias and no existing_spec_ref. No legacy successor
reconciliation is required. Its standalone-mm value describes a registry plane;
the subject kind is entity. The incoming WM-POL-009 CONTAINS relation stays with
the case, represented here by case references. Outgoing WM-POL-022 CONTAINS is
optional COMPOSE, with sanction administration outside this boundary. The
WM-POL-023 REFERENCE edge never imports enforcement operations. Arbitral awards
fit the Court / Arbitration Case parent but remain subject to enacted-law
verification and the limited Article 31 evidence.

# Verification work remaining

Run the prepared direct checker; verify redirects, challenges, body hashes and
versions rather than accepting an HTTP 200 alone. Retrieve the two limited
sources, pin jurisdiction-specific legal texts and mappings, then independently
review the admitted claims. source-verification.csv retains these open gates.
