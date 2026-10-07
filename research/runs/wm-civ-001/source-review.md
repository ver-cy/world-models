# WM-CIV-001 source review

Review date: 2026-10-07. Reviewer: Codex. Eight primary sources from eight
distinct issuing communities or institutions were admitted. This is selected
claim support review, not independent verification or full conformance review.
The proposed hierarchy, fields, roles and local operations are design inferences.
None of the sources prescribes this exact Vercy model.

Direct HTTP requests were not attempted because the owner states the sandbox
blocks them. HTTP success count is zero measured responses, not eight failed
requests. No source bytes were locally downloaded or hashed. `check_sources.py`
uses the WM-POL-017 implementation with only the model identifier changed; the
coordinator can run it outside this sandbox. Browser content access below is
distinct from direct HTTP status, current edition verification and applicability.

| Source | Evidence inspected | Bounded support and limitation |
|---|---|---|
| SRC-001 | [SportsML-G2 Guidelines](https://www.iptc.org/std/SportsML/guidelines/), guide 2.0 revised 2023-06-19, sections 4, 8-10; browser text available | Keys, team/player structures, tournaments, fixtures, result and standing representations. The exact local evidence design is inferred. No sport rules or global taxonomy authority is inferred from an interchange format. |
| SRC-002 | [SportsEvent](https://schema.org/SportsEvent), living reference, browser text available | Public event metadata including competitors, organizer, location, schedule, status and previous start dates. Losses and release controls require separate mapping review. Release pin unresolved. |
| SRC-003 | [International Charter overview](https://www.unesco.org/en/sport-and-anti-doping/international-charter-sport), 2015 revision, official overview read | Article summaries on inclusion, lifelong participation, evidence, qualified personnel, safe spaces, risk and integrity. The linked full Charter was not reviewed; no detailed legal duty inferred. |
| SRC-004 | [Revised European Sports Charter](https://rm.coe.int/revised-european-sports-charter-web-a6/1680a7534b), CM/Rec(2021)5, June 2022 booklet, browser PDF text available | Article 2 includes casual and organized physical activity. Policy headings and selected articles support rights, integrity, sustainability and participation. This regional recommendation is not universal law. |
| SRC-005 | [Classification Code overview](https://www.paralympic.org/classification-code), 2025 Code implementation page, browser text read | Covered-competition scope, implementation dates and classification data protection references. Full code and standards were not read. No medical inference, class algorithm or universal eligibility rule admitted. |
| SRC-006 | [World Anti-Doping Code](https://www.wada-ama.org/sites/default/files/resources/files/2021_wada_code.pdf), 2021 edition, browser PDF text available | Selected articles 8-14: decisions, sporting consequences, appeals and disclosure. Article 14.3.7 qualifies public disclosure for minors, protected persons and recreational athletes. No operational anti-doping workflow or current-law certification. |
| SRC-007 | [Competition and Technical Rules - 2026 Edition](https://worldathletics.org/download/download?filename=e7faf2e8-0385-4686-bbd0-acdb5d958e8f.pdf&urlslug=Competition+and+Technical+Rules+%E2%80%93+2026+Edition), indexed CR31 excerpt | Full browser opening failed. Indexed official CR31 excerpt supports separate submission and ratification of records. Related official edition URL with filename acdec6c6-1261-4c7f-96d2-92f712707e99.pdf supplied indexed TR8 protest/appeal evidence, also failed full opening. The official technical-information index lists later 2026 amendments. No consolidated edition claim. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, browser text available | Entity, activity, agent, derivation and revision terms support conceptual lineage. They neither authenticate a claim nor grant publication authority. |

Seven admitted URLs returned substantive text through the browsing service.
One admitted URL was supported only by indexed official evidence. Document
availability in the browser does not mean every section was reviewed.
The source-verification queue keeps live and version status unverified.

An attempted general data-protection legal text returned no substantive browser
content and was not admitted. General privacy and retention constraints in this
draft are proposed adopting-Dimension policy requirements with jurisdictional
review held open, not claims of compliance with a law that was not read.

Before operational use: obtain and pin applicable rules and amendments, resolve
source licenses, check the complete classification and safeguarding requirements,
review jurisdictional privacy and retention obligations, and test exchange loss.
