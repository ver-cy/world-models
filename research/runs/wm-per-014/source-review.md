# Source review for WM-PER-014

Reviewed on 2026-10-07 through the browser research tool. This is Codex claim
review, not independent verification. Six source documents were readable;
SRC-007 was available only through selected official indexed excerpts.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
No HTTP status, response hash or current-version completeness is claimed.
`check_sources.py` copies the WM-POL-017 checker with only the model ID changed.
The coordinator can run it outside the sandbox. A successful response would
still require content, applicability, version and licensing review.

All hierarchy, questions, candidate data fields and operations are local design
proposals. Citations support the underlying concepts, not the exact hierarchy
or an assertion that any source mandates this model.

| Source | Browser evidence and supported concepts | Limits and local use |
| --- | --- | --- |
| SRC-001 | [RFC 7643](https://www.rfc-editor.org/rfc/rfc7643), sections 3.1, 4.1.1 and 9.3. Common identifiers; distinct preferredLanguage, locale and timezone attributes; privacy considerations. | Readable RFC. The landing page lists later updates RFC 9865 and RFC 9967, not assessed. Base concepts only. This mixin is not a SCIM User resource or a complete mapping. |
| SRC-002 | [RFC 6350](https://www.rfc-editor.org/rfc/rfc6350), sections 5.3 and 6.4. PREF ranks like properties within one vCard, with lower numbers more preferred; LANG expresses contact language. | Readable RFC. No global rank scale inferred. Contact purpose, availability intent and loss records are local additions; binding and errata review remain pending. |
| SRC-003 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30. Attribution, derivation and revision/invalidation vocabulary. | Readable ontology. Local origin classes, review gates and retention policy are proposed governance, not proof supplied by PROV. |
| SRC-004 | [Media Queries Level 5](https://www.w3.org/TR/2026/WD-mediaqueries-5-20260219/), section 12. Examples include reduced motion, contrast and color scheme preferences. | Readable dated Working Draft, not a Recommendation or implementation guarantee. Section 13 APIs are not adopted. Session signals are not persistent person identity. |
| SRC-005 | [Access for All PNP 3.0](https://www.imsglobal.org/sites/default/files/spec/afa/3p0/information_model/imsafa3p0pnp_v1p0_InfoModel.html), Candidate Final version 2.0, 2021-01-18. Functional needs in digital learning and contextual alternatives. | Readable information model. Functional adaptation differs from medical classification. No complete field catalog, universal accessibility coverage, licensing clearance or certification claimed. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6. Timestamp syntax with seconds and time offsets. | Readable RFC. Valid/observed/recorded time separation is local design. Future recurring quiet periods need a separate time-zone rules binding. |
| SRC-007 | [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679), selected official indexed excerpts on controller definition, purpose limitation, minimisation, withdrawal and qualified erasure. | Direct browser opens returned no usable full legal text. Official search excerpts from the ELI page and CELEX:32016R0679 pages supported the limited concepts. Complete current text, territorial applicability, exceptions and legal implementation remain unverified. |

Search evidence for SRC-007 included official CELEX:32016R0679 pages with qid
1680253036157 (controller definition), qid 1756737742704 (Article 5), and
EN/ALL/?tid=+111267408&uri=celex%3A32016R0679 (Article 7). These are alternate
views of the same source, not additional independent sources. No secondary
search result was admitted as evidence. Source access timestamps record this
research session, not a server response or source publication date.

## Supplement and registry reconciliation

The unreviewed 2026-10-06 supplement was read only as a lead. Declared choices,
attributed inference and functional accessibility were checked against the
sources above and bounded as local design. The claim that every service holding
a copy is a controller acting on the person's behalf was rejected: subject,
steward and legal controller roles are separate. Deletion is qualified by the
applicable policy; privacy intent does not itself create legal consent.

The supplement marks properties not applicable because the profile is not
physical. Only physical properties are inapplicable: value, rank, scope, origin
and state are direct nonphysical properties. Its named consent-record and
privacy-signal interfaces were not verified and are not admitted as implemented
alignments. No sensitive inference operation is included.

Registry kind `mixin` is retained. WM-PER-001 is the host, not an inheritance
claim that preferences are persons. No relationship-ledger rows match this
model; additional references are proposed alignments, not ratified registry
edges. No legacy alias or previous specification is registered.

## Coverage limits

Independent provider review, direct HTTP and version checks, qualified legal
and domain applicability, nested instance schemas, neighbor version pins and
executable mapping/conformance tests remain holds. No source establishes a
universal preference precedence rule; ties remain visible for review.
