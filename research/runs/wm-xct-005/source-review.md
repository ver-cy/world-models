# Source review - WM-XCT-005

Selected primary-source readings were performed through the web browser tool on
2026-10-06. The source records' accessed_at values record the local research
serialization time on that date, not direct HTTP response timestamps. Browser
content retrieval is separate from the coordinator's direct source checks.

Seven sources from five organizations are admitted. Each supports a limited
conceptual basis. The hierarchy, field groups, lifecycle and local functions are
authored design proposals. Citation does not mean that a source mandates this
schema, any threshold or a particular implementation.

| Source | Content inspected and support | Limits |
|---|---|---|
| SRC-001 | [NIST SP 800-188](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-188.pdf), September 2023. Official landing page and PDF text; selected governance, k-anonymity and disclosure-control passages, including PDF pages 30, 66 and 121. Equivalence classes differ from cohort counts; complementary suppression and joint review are relevant. | Selected passages only. Not a proof of any concrete implementation or complete source audit. |
| SRC-002 | [NIST SP 800-226](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), March 2025. Official final landing page and PDF text. Sections 2, 3.4 and 4 cover privacy units, parameters, bounds, composition, query models, tuning and side channels. | No particular epsilon, delta, adjacency, accountant or runtime is endorsed. The no-reset and evidence-binding rules are conservative design consequences, not a supplied executable theorem. |
| SRC-003 | [ICO anonymisation effectiveness](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/how-do-we-ensure-anonymisation-is-effective/). Selected audience, identifiability, singling-out, linkability, inference and reassessment passages. | The page explicitly says guidance is under review following the Data (Use and Access) Act. Treat as UK guidance with current-law applicability unresolved. |
| SRC-004 | [ONS Census 2021 protection](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/methodologies/protectingpersonaldataincensus2021results), revised 9 March 2023. Method summary covers perturbation, differencing and sparse tables. | A census application example; its choices are not universal floors and are not evidence of a DP guarantee. |
| SRC-005 | [ONS post-tabular comparison](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/methodologies/comparisonofposttabularstatisticaldisclosurecontrolmethods), 3 May 2024. Sections 5-7 compare noise, utility and threshold tradeoffs. | Context-dependent experiment. No blanket no-small-count theorem or universal 10-5 rule is adopted. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 30 April 2013. Entity, activity, agent, derivation and revision vocabulary. | Conceptual alignment only; no RDF mapping or conformance test is supplied. Provenance does not certify truth or privacy. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), July 2002, section 5.6. Timestamp syntax with seconds and explicit UTC indication or numeric offset. | Does not establish effective windows, accounting periods, clock accuracy or legal deadlines. |

A GDPR original-act URL returned only a browser challenge page. It is not in
the admitted source list and no specific GDPR article is asserted from it.
The legacy SDMX and unspecified differential-privacy-practice imports are leads,
not admitted version-pinned sources. SDMX binding remains deferred.

No direct HTTP checks were attempted, following the owner's explicit sandbox
restriction. All seven direct statuses remain unmeasured. Zero measured HTTP
200 responses means zero observations, not seven failures. check_sources.py
matches the completed example with only the model identifier changed and is
ready for coordinator execution outside the sandbox. HTTP success alone will
not close claim-support, version, applicability or independent-review holds.

No source body is redistributed. Browser access, selected claim review and
unverified current-version checks are recorded separately in the source queue.
