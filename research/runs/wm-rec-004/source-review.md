# WM-REC-004 source review

Research date: 2026-10-06. Codex reviewed the selected official pages using the
web browsing service. This is source-grounded local research, not independent
provider corroboration. No direct HTTP request was attempted in the sandbox.
The owner reports that direct checks are blocked. Every direct status is null;
zero measured HTTP 200 responses does not mean that any source is unavailable.
The coordinator can run check_sources.py outside the sandbox. It is the
WM-POL-017 checker with only the model identifier changed. Successful HTTP
retrieval will not by itself close substantive source/version verification.

| Source | Evidence inspected | Admitted use and limitation |
| --- | --- | --- |
| SRC-001 | [JATS 1.4 article-meta](https://jats.nlm.nih.gov/publishing/tag-library/1.4/element/article-meta.html), definition, usage and content model | Article metadata, contributor, issue, history and related-object fields. Optional article-id disproves a universal mandatory-DOI assumption. No full JATS implementation audited. |
| SRC-002 | [DataCite 4.6 properties](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/), field inventory | Descriptive, date, type and identifier candidates. Deliberately pinned to 4.6; not claimed latest, and not applied as universal cardinalities. |
| SRC-003 | [CRediT implementation](https://credit.niso.org/implementing-credit/), researcher/publisher guidance | Contribution roles may be multiple or shared and do not determine authorship. Standard publication year 2022 is identified; full normative text not independently audited. |
| SRC-004 | [JAV RP-8-2026](https://www.niso.org/publications/rp-8-2026-jav), official abstract and publication details | Landing page identifies publication on 2026-10-05 and independently citable versions. The linked PDF rendered no text in the browsing service. New vocabulary definitions and migration mappings are deferred. Earlier indexed committee text described a draft; the opened official page supersedes that stale snippet. |
| SRC-005 | [Peer review metadata](https://www.crossref.org/documentation/principles-practices/peer-review/), registration guidance | Separate review record, reviewed-item relation, stage, recommendation and anonymity. Profile-specific metadata guidance; no universal review gate. |
| SRC-006 | [Versioning and notices](https://www.crossref.org/documentation/principles-practices/best-practices/versioning), publication stages and updates | Optional stages and separate significant-update notices. Its DOI practice is not generalized to every scholarly output or every registry. |
| SRC-007 | [RelatedIdentifier](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/relatedidentifier/), relationship vocabulary | Directional version, citation, translation, part and review links. Conceptual alignment only; concrete mapping and referent tests remain open. |
| SRC-008 | [JATS Permissions](https://jats.nlm.nih.gov/publishing/tag-library/1.4/element/permissions.html), usage and related elements | Article/component scope and distinction between free-to-read and reuse permission. No jurisdiction-specific rights opinion or license compliance certification. |
| SRC-009 | [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html), sections 2.2-2.7 | Resource, item and metadata record distinction; deletion support and datestamps. Harvest deletion is not scholarly retraction. No repository endpoint or full protocol conformance tested. |
| SRC-010 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point attribution and derivation | Evidence lineage and responsible agents. This does not prove truth, legal authority or rights ownership. |
| SRC-011 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 | Precise timestamp syntax only. Partial bibliographic dates retain their precision in this authored model. |
| SRC-012 | [Posted content](https://www.crossref.org/documentation/research-nexus/posted-content-includes-preprints/), identity, relations and removal guidance | Preprint and later publication links, review of potential matches, host-qualified removal records. Not a rule that preprints can never receive review. |
| SRC-013 | [JATS ref-list](https://jats.nlm.nih.gov/publishing/tag-library/1.4/element/ref-list.html), definition and usage | Shared markup for bibliography and suggested reading; list membership alone does not evidence an in-text citation. Bibliometric calculations are an adoption gap. |
| SRC-014 | [FundingReference](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/fundingreference/), definition and subproperties | Optional funder and award references. Compliance and mandate applicability are questions for external review. |

All 14 admitted URLs yielded selected official page content through browsing.
That does not imply full normative-document review: SRC-004 is expressly only
the landing abstract, and the other readings are limited to the listed topics.
They represent seven organizations. No full source bodies are reproduced here.

Additional leads not admitted as sources: publication-ethics guidance page,
2019 PDF and DOI resolver attempts returned 403 through the browsing service.
An initial incorrect status-metadata documentation path returned an error;
the source set instead uses the successful versioning page. These browsing
failures are separate from the unattempted direct HTTP checks. Detailed ethics
guideline conformance remains an omission; this draft only records declared
evidence and qualified notice references.

The hierarchy, questions, field groups and local governance rules are original
design proposals informed by those source concepts. They are not quotations,
normative requirements, executable schemas or claims of full source coverage.

## Supplement and legacy reconciliation

The 2026-10-06 supplement was read as an unreviewed lead and was not edited.
Its universal identifier assertion is rejected: the work can lack a DOI.
Its recognized-venue/review gate is rejected; venue and review are independent
assertions. Its single-version-of-record claim is not admitted: record labels
are authority- and context-scoped. No detailed JAV 2026 definition is invented.
Its no-properties statement is narrowed to physical measurements; the work has
titles, language, type and other descriptive properties. Its proposed document
inheritance is replaced with an optional reference pending binding review.
No source organization or company is designated as model owner.

The registry points to models/knowledge-information/N5-media-and-creative-work.md.
The full legacy file was read. Its work/expression/manifestation distinction is
reconciled into work/version/external-copy identity, while performance,
exhibition, rights execution and historical conformance declarations are not
inherited. The registry's 2026-10-05 split note leaves N5 with WM-MED-001.
WM-REC-004 is a separate scholarly entity, not a replacement edition of N5.
The incoming WM-ACT-036 PRODUCES candidate is preserved as an optional study
reference without imposing one study per work or importing study operations.
