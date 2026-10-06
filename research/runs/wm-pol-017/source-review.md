# WM-POL-017 source review, 2026-10-06

The model hierarchy, questions, candidate fields and local operations are authored
proposals informed by the following sources. They are not quotations, mandatory
legal rules or claims of implemented conformance. Earlier preparation was treated
as untrusted. The card supplement was read but remains unchanged and unreviewed.

| Source | Reading and admitted scope | Remaining limitation |
| --- | --- | --- |
| SRC-001 | [CMMN 1.1](https://www.omg.org/spec/CMMN/1.1/PDF), cover and sections 5.2, 5.3, 8. Case model, case instance, role, logical file and plan are distinct. | Browser title metadata incorrectly labels the PDF; cover identifies CMMN 1.1, December 2016. No complete mapping or runtime conformance. |
| SRC-002 | [VwVfG](https://www.gesetze-im-internet.de/vwvfg/BJNR012530976.html). Official individual sections 28, 41, 43 and 51 were read. Official indexed sections 9, 13, 14, 22, 29, 31 and 39 were inspected. Scope allows administrative acts and public-law contracts; initiation, hearing, access, reasons, notification and reopening have qualifications. | Complete consolidated page timed out. Current amendment pin and full exception review are unresolved. German federal example only; no operational legal calculation. |
| SRC-003 | [European Code of Good Administrative Behaviour](https://www.ombudsman.europa.eu/en/publication/en/3510), official page dated 2002-03-01, articles 2-4 and 8-24. Institutional scope, impartiality, correspondence, hearing, time, reasons, remedy information, notification and recordkeeping informed case fields. | This is an EU institutional code. Article 21's historical data-protection citation is not admitted as current law. |
| SRC-004 | [Charter Article 41](https://fra.europa.eu/en/eu-charter/charter/article/41-right-good-administration), article text and explanations. Hearing, reasonable time, confidentiality-qualified file access and reasons. | Addressed to Union institutions, bodies, offices and agencies in the cited text; no universal national-law assertion. |
| SRC-005 | [CPSV-AP 3.2.0](https://semiceu.github.io/CPSV-AP/releases/3.2.0/), Public Service, Evidence, Evidence Type, Requirement and Legal Resource sections. | Service description and evidence classification are not case identity or proof of legal satisfaction. Crosswalk unimplemented. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), recommendation date and qualified attribution, entity, activity, agent and derivation concepts. | Attribution and integrity do not establish authority, truth or admissibility. |
| SRC-007 | [GDPR original act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679), official indexed selected provisions of articles 5 and 17. Data minimization, storage limitation and erasure exceptions informed an explicitly qualified regional profile. | Direct page returned a browser challenge. Full current text, amendments, applicability and other public-sector regimes remain unverified. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6. Seconds and offset syntax support recorded instants. | Date-only legal values and deadline semantics require separate profile rules. |

Supporting official section URLs for SRC-002:

- https://www.gesetze-im-internet.de/vwvfg/__9.html
- https://www.gesetze-im-internet.de/vwvfg/__13.html
- https://www.gesetze-im-internet.de/vwvfg/__14.html
- https://www.gesetze-im-internet.de/vwvfg/__22.html
- https://www.gesetze-im-internet.de/vwvfg/__28.html
- https://www.gesetze-im-internet.de/vwvfg/__29.html
- https://www.gesetze-im-internet.de/vwvfg/__31.html
- https://www.gesetze-im-internet.de/vwvfg/__39.html
- https://www.gesetze-im-internet.de/vwvfg/__41.html
- https://www.gesetze-im-internet.de/vwvfg/__43.html
- https://www.gesetze-im-internet.de/vwvfg/__51.html

## Availability evidence

`source-http-checks.json` records direct HTTPS GET attempts for all eight admitted
URLs. Every request was blocked locally by WinError 10013 before a response:
zero measured HTTP 200 responses, not eight remote failures. The web research
tool provided six complete documents and the selected German and GDPR evidence
described above, but did not expose raw response status codes. Content access is
not counted as a measured HTTP 200. No source bodies or private case data are
redistributed here.

## Supplement disposition

- Retain topics such as initiation, hearing, reasons and review only because the
  primary-source readings support their qualified inclusion.
- Reject a universal mandatory decision endpoint: active and withdrawn cases and
  public-law contract outcomes need representation.
- Reject the claim that an abstract case has no properties: jurisdiction,
  procedural status, matter and qualified time assertions are direct properties.
- Reject universal human-only legal rules inferred from the supplement. This
  draft deliberately provides local record operations only; any future automated
  legal action requires its own legal profile and authorization research.
- Keep administrative review links and court litigation identity distinct.

## Assurance

Source retrieval and version verification, jurisdiction and sector profiles,
nested schemas, runtime mappings, instance fixtures and independent external
review remain holds. No claim is made about current law beyond the selected
source scope, legal compliance, universal coverage or operational readiness.
