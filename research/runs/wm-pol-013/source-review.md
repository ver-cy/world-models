# WM-POL-013 source review

Codex inspected official browser content and indexed official excerpts on
2026-10-06. These are primary publishers, not independent provider reviews.
The hierarchy, questions and local operations are proposed design inferences;
the sources do not prescribe this model or certify its completeness.
The accessed_at field records this inspection, not successful direct HTTP.

| Source | Inspected evidence and use | Retrieval and version limit |
|---|---|---|
| SRC-001 | [Official UNCITRAL overview](https://uncitral.un.org/en/texts/msmes/legislativeguides/business_registry): guide identity, register functions, unique identifiers, confidentiality exceptions, user access and fee considerations. | Indexed overview readable; opening overview and linked guide PDF returned 403 in the browser tool. No full-guide or current-law claim. |
| SRC-002 | [Official Land Registration Act contents](https://www.legislation.gov.uk/ukpga/2002/9/contents): register scope, legal effects, inspection, alteration, authority and transition headings. Indexed official PDF excerpts show correction conditions and historical-information provisions. | HTML opens failed with unsupported content type; alternate section endpoints failed. PDF text extraction was unusable. Screenshot requests yielded no readable image in this session. No provision-level current-law rule admitted; use is structural and qualified. |
| SRC-003 | [UN Statistics Division 2023 guidelines](https://desapublications.un.org/file/1154/download): selected III.D delegation, III.H correction and review, IV.C corrections and IV.G confidentiality/preservation. Text accessible from the 192-page PDF. | Selected sections inspected, not an exhaustive reading. Nonbinding sector guidance; no national-law verification. |
| SRC-004 | [Official GDPR record](https://eur-lex.europa.eu/eli/reg/2016/679): indexed Articles 5, 23 and 86 support purpose limitation, qualified restrictions and reconciliation of document access with personal-data protection. | Browser opens returned a robot/JavaScript challenge, including alternate official formats. Full text, consolidated version and applicability unverified. |
| SRC-005 | [Official ELI Council conclusions](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52017XG1222(02)): indexed paragraphs 19-23 support optional identifier and metadata adoption; official publication metadata confirms date and author. | Direct browser document opens returned a challenge. Selected indexed English content only; no implemented mapping tested. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/): readable Recommendation, selected sections 3.1-3.3 on entity/activity/agent, attribution and revision. | Conceptual alignment only. No RDF instance or constraint validation; provenance is not legal authority. |
| SRC-007 | [Akoma Ntoso vocabulary](https://docs.oasis-open.org/legaldocml/akn-core/v1.0/os/part1-vocabulary/akn-core-v1.0-os-part1-vocabulary.html): readable dated standard, selected sections 3.5, 5.9 and 5.10 distinguish legal text, metadata, lifecycle and interpretation. | No XML binding, schema conformance or legal interpretation certified. |

UNCITRAL and the Statistics Division are both within the United Nations; they
are not counted as independent institutional evidence families. Even treating
them as one and treating EU institutions as one, the seven sources span five
families: United Nations, UK legislature, EU institutions, W3C and OASIS.
Official publisher status does not eliminate incomplete retrieval or establish
that an indexed text is the applicable version.

Direct HTTP checks were not attempted because the owner reported the sandbox
restriction. There are zero attempts and zero measured HTTP 200 responses, not
seven measured failures. Browser-tool retrieval failures are separate evidence.
check_sources.py uses the reference checker unchanged except for the model ID.
The coordinator can run it outside the sandbox. An HTTP 200 response alone will
not close claim-support, version, jurisdiction or licensing holds.

The admitted legal sources support questions and bounded examples. Numeric
deadlines, automatic public faith, worldwide statutory duties, unconditional
openness, permanent retention of all data and authority inferred from metadata
are not asserted. Source verification remains open for every source.
