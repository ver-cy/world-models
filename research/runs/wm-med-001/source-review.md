# Source review - WM-MED-001

Reviewed 2026-10-06 by Codex. Eight primary sources from seven distinct named
organizations are admitted (the two W3C documents share one organization).
Selected browser content and official indexed text support conceptual design
choices. They do not certify current versions, legal applicability, conformance
or independent review. Source organizations are evidence publishers, not model
owners. All operational rules and proposed questions are local design proposals.

| ID | Source and selected evidence | Access and limitation |
|---|---|---|
| SRC-001 | [IFLA LRM](https://www.ifla.org/wp-content/uploads/2019/05/assets/cataloguing/frbr-lrm/ifla-lrm-august-2017_rev201712.pdf), 2017-12, sections 4.1/4.2 and 5.7. Distinct conceptual levels, recognition and aggregation motivate explicit entity levels. | Official PDF text retrieved, 101 pages. Selected passages reviewed, not a complete line-by-line audit. Repository landing page returned 403 through the browser service. Search surfaced a later 2024-07 revision; it was not admitted or reviewed. Latest-version compatibility remains open. |
| SRC-002 | [CreativeWork](https://schema.org/CreativeWork), especially encoding, exampleOfWork, workExample, creator, creativeWorkStatus, dates, credit, rights and accessibility properties. | Full page available to browser; selected properties reviewed. Page explicitly labels itself development version. No stable release pinned. Its broad type can span abstraction levels; exact LRM equivalence is rejected. |
| SRC-003 | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), identifier, title, creator, contributor, subject, relation, rights, language and provenance. | Browser document retrieved; displayed identifier and issue date 2020-01-20. Used as descriptive vocabulary, not a required universal field set or instance validator. |
| SRC-004 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and term index. Entities, activities, agents, attribution, derivation and revisions motivate evidence links. | Browser document retrieved. Recommendation dated 2013-04-30. No credential verification, truth guarantee or complete provenance implementation is inferred. |
| SRC-005 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), policies, target assets, parties, rules, constraints, Offer and Agreement distinctions. | Browser document retrieved; Recommendation 2018-02-15. Local links do not evaluate legal effect, policy satisfiability or runtime authorization. |
| SRC-006 | [BIBFRAME 2.0 overview](https://www.loc.gov/bibframe/docs/bibframe2-model.html), 2016-04-21. Work, Instance and Item plus translation Work-to-Work example. | Direct browser open failed with internal error. Official search index returned the overview text; only those indexed claims are admitted. Full current page and operational BIBFRAME mappings remain unverified. |
| SRC-007 | [WIPO copyright FAQ](https://www.wipo.int/en/web/copyright/faq-copyright), basics and registration. Economic and moral rights are distinguished; registration is not a universal prerequisite. | Browser page retrieved. Undated general guidance; no national statute, term, public-domain status or machine-generated authorship determination verified. |
| SRC-008 | [International ISRC Registration Authority](https://isrc.ifpi.org/), homepage identifier scope. Recording identification is separated from compositions, products and performers. | Browser homepage retrieved. An initial /en/faq URL failed; it is not an admitted source. No identifier assignment service was called and no complete identifier crosswalk was verified. |

Direct HTTP requests were not attempted because the owner reports a sandbox
block. No HTTP status or response hash was measured locally. The eight null
statuses in source-http-checks.json are pending checks, not failed requests or
proof of unavailability. check_sources.py is identical to the WM-POL-017 checker
except for the model ID. The coordinator can run it outside this sandbox.
An HTTP 200 response will establish neither claim correctness nor currentness.

All structure-level references resolve to the source catalogue. Artifacts,
candidate answer groups, boundaries and local functions are proposed design
consequences of selected evidence, not quotations or normative requirements
from those sources. Exact nested schemas, domain profiles and crosswalks need
separate review and adversarial instance fixtures.
