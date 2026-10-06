# WM-ECO-010 source review

Reviewed by Codex on 2026-10-06 through the web research tool. This is a
claim-oriented reading of selected official material, not independent review,
a legal opinion, a full standards assessment or a measured direct HTTP check.
The candidate structure, questions, operations and local service rules are
original modeling proposals informed by the references below. They are not
purported extracts from a normative data model.

| Source | Evidence read and admitted use | Limits and next verification |
|---|---|---|
| SRC-001 [PFMI](https://www.bis.org/publications/principles-financial-market-infrastructures.pdf) | April 2012 PDF accessible as parsed text. Selected institution definitions, legal basis discussion, finality, linked obligations, default, customer segregation and operational/communication principles. Motivates separate clearing, settlement, rule and evidence questions. | Original legacy URL redirected to a publication page; its official PDF link yielded this URL. No implementation assessment, operational assurance or universally applicable legal mandate inferred. Check subsequent guidance and profile applicability. |
| SRC-002 [T2S explainer](https://www.ecb.europa.eu/paym/target/t2s/html/index.en.html) | Sections on operation and participation support cash/securities account references, delivery versus payment, partial settlement and message-based communication as a European example. | No technical specification, account contract or release version was pinned. Fees, participant counts, current currencies and holiday lists are not admitted claims. |
| SRC-003 [Fedwire Funds Services](https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm) | The Board's description supplies a gross-payment example and a qualified finality statement after processing. | Page says last updated June 25, 2024 and contains older statistics that are not used. A separate financial-services URL returned a web-tool internal error; it is not an admitted source. No current operating circular or applicable regulation was reviewed. |
| SRC-004 [Directive 98/26/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31998L0026) | Original act text, especially articles 3 and 5-9, distinguishes system entry, revocation, netting and insolvency context. Used as a historical European legal example. | Page links a 2024-04-08 consolidated version, but that linked retrieval returned only a short non-substantive page. Full consolidation, later amendments, designated-system status and national transposition are unverified. Original text is not represented as current law. |
| SRC-005 [ISO 20022 catalogue](https://www.iso20022.org/iso-20022-message-definitions) | Official catalogue exposes business areas, message versions and schema download links. Supports keeping message family and profile versions explicit. | No downloaded XSD or message-level semantic mapping is admitted. Catalogue presence alone proves neither runtime conformance nor settlement finality. |
| SRC-006 [PROV-O](https://www.w3.org/TR/prov-o/) | Starting-point classes, attribution, derivation and revision examples inform lineage and supersession design. | Candidate alignment only; no RDF shapes, inference validation or truth certification is provided. Local access/retention proposals are design rules, not legal duties derived from this ontology. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) | Sections 4 and 5 explain offsets and timestamp syntax. Supports the service timestamp convention. | Business calendars and source precision are separate concerns. No fabricated time component or current calendar rule is permitted. |

All seven admitted URLs had substantive content available through the web
research tool, with reading limited as described above. No source response body
was downloaded or hashed locally. Access timestamps in the result record this
research session, not verified origin-server freshness.

Direct HTTP was not attempted because the owner states it is blocked in the
sandbox. The measured HTTP 200 count is zero, with zero attempts; this is not
seven failed requests or evidence that the sources are unavailable.
`check_sources.py` uses the WM-POL-017 implementation unchanged except for the
model ID. The coordinator can run it outside the sandbox. A later HTTP 200 is
not enough to close claim-support, version or applicability verification.

The glossary landing page was inspected as a lead but did not expose individual
definitions in the retrieved text; it is not counted as an admitted source.

Before operational adoption, review exact operating rules, jurisdiction,
netting enforceability, finality interpretation, customer protection, records
retention, message versions, licenses and current source editions. Restore an
independent second-provider review before canonical promotion.
