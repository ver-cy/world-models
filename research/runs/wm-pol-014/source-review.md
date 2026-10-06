# Source review for WM-POL-014

Reviewed by Codex on 2026-10-06 using web retrieval and selected official indexed
text. Source IDs and canonical URLs are in codex.result.json. None was reviewed
by a second provider. The structure, questions and local operations are proposed
model design, not requirements imposed by the cited publications.

| Source | Evidence inspected | Admission and limits |
|---|---|---|
| SRC-001 | [ODRL 2.2 dated Recommendation](https://www.w3.org/TR/2018/REC-odrl-model-20180215/), full HTML available; selected sections 2.1-2.6, 2.9-2.10 and 3 | Parties, assets, action constraints and profile mapping. Policy inheritance is not legal delegation. No executable conformance claim. |
| SRC-002 | [FAO tenure guidelines](https://www.fao.org/4/i2801e/i2801e.pdf), full PDF text available; selected sections 3.1, 9, 11, 17 and 21 | Recognition of unrecorded and collective tenure, transactions, records and disputes. Sector-specific voluntary guidance; generalization is expressly proposed. |
| SRC-003 | [CRPD Article 12](https://www.un.org/development/desa/disabilities/convention-on-the-rights-of-persons-with-disabilities/article-12-equal-recognition-before-the-law.html), official indexed excerpts on support, safeguards and property | Browser open returned 403; alternative convention PDF retrieval failed. No full treaty reading, ratification check or domestic implementation verification. Historical negotiating texts found in search were not admitted. |
| SRC-004 | [Official General Comment No. 1 overview](https://ukraine.ohchr.org/en/general-comment-no-1-article-12-equal-recognition-law-EN), English overview and publication date available | Supports separating supported exercise from substitute control. Overview dated 2021 describes an earlier commentary; full commentary and translation were not used. |
| SRC-005 | [NIST SP 800-162 overview](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), official abstract and version history available | Logical access evaluation boundary only. Full technical report not read; no ABAC implementation certification. |
| SRC-006 | [PROV-O dated Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), full HTML available; selected attribution, revision, invalidation and qualified delegation definitions | Evidence lineage only. Attribution and delegation edges cannot establish legal title, truth or authority. |
| SRC-007 | [GDPR official indexed text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679), Article 5 storage limitation | Browser text and ELI entry returned a JavaScript challenge. No full consolidated-law verification; only narrow retention support admitted. Other search results about erasure were not used as a complete EU legal test. |
| SRC-008 | [UDHR official page](https://www.un.org/en/about-us/universal-declaration-of-human-rights), indexed official text including Articles 2, 17 and 22 | Browser fetch returned 403; alternate PDF retrieval failed. Declaration-level context, not an individual grant or a universally enforceable program rule. |
| SRC-009 | [ILO R202](https://normlex.ilo.org/dyn/nrmlx_en/f?p=NORMLEXPUB%3A12100%3A0%3A%3ANO%3A%3AP12100_ILO_CODE%3AR202), substantive official indexed text, paragraphs 2, 3 and 7 and adoption date | Browser open returned a redirect loop. National program conditions and remedy routes motivate questions; no complete current domestic scheme or benefit calculation is admitted. |

There are nine primary sources from at least three independent organizations.
Five pages/documents yielded browser content, including two official overview
pages; four sources were usable only through selected official indexed text.
Access timestamps indicate the research evidence access, not an HTTP test or a
complete reading of each document. Legal currentness, licenses, applicability,
translation and pinned production versions remain open.

Direct HTTP was not attempted because the owner reports that sandbox traffic
is blocked. source-http-checks.json records zero attempts and zero measured
HTTP 200 responses, with null statuses. This is not a report of nine failed
requests. check_sources.py uses exactly the WM-POL-017 checker logic, with only
the model ID changed, for the coordinator to run outside this sandbox. An HTTP
200 result would not by itself establish substantive support or current law.
