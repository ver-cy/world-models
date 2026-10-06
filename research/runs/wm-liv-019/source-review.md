# WM-LIV-019 source review

Date: 2026-10-07. Codex reviewed selected official content through the web tool.
Eight source URLs returned readable text or PDF text. This is not a direct HTTP
status measurement, complete document audit, current-law check or independent
review. Direct HTTP was not attempted under the owner-reported sandbox block.
No response status, body digest or measured successful response is claimed.
The coordinator can run check_sources.py outside the sandbox. Its implementation
matches WM-POL-017 with only the model ID changed. HTTP success alone cannot
close version, applicability, licensing or substantive claim-support holds.

The structure, questions, field groups, local operations and service policies
are authored design proposals. Sources support underlying concepts, not a
mandatory implementation hierarchy. Source organizations are evidence issuers,
not named owners of the proposed model. Owner and maintainer roles are generic.

| Source | Selected evidence reviewed | Admitted use and limitation |
| --- | --- | --- |
| SRC-001 | [DAD-IS portal](https://www.fao.org/dad-is/en/), tools and breed diversity sections | Breed information, national population reporting, local and transboundary scope. No inventory count, breed record or API schema imported. Living page has no immutable revision pin. |
| SRC-002 | [Phenotypic characterization](https://www.fao.org/4/i2686e/i2686e.pdf), 2012, printed pages 10-16; table of contents and selected environment descriptors | Broad breed concept, community context, exploratory versus confirmatory characterization and contextual observations. No universal herd-book requirement. Full PDF text was accessible; only selected sections were reviewed. Species annex implementation and study quality require later review. |
| SRC-003 | [Breed Associations guidelines](https://www.icar.org/Guidelines/18-Breed-Associations.pdf), Section 18, February 2019, sections 5-6 | Governance, registration, cross-book references, supplementary records, ownership and parentage context. Voluntary guidance is not worldwide law or a guarantee of current practice. |
| SRC-004 | [Regulation (EU) 2016/1012](https://eur-lex.europa.eu/eli/reg/2016/1012/oj/eng), original act, articles 1-2, 4 and 7 | Distinguish breed, book, society recognition and program approval in the act's stated scope. The original text was readable; consolidated amendments, national implementation and current applicability were not verified. No legal decision engine is implemented. |
| SRC-005 | [SDG 2.5.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-02-05-02.pdf), displayed update 2025-03-28, sections 2-4 | Population source and period, scale-specific risk, unknown status, cryoconserved-only distinctions. National and transboundary scopes cannot be conflated. Thresholds and calculations are delegated; current numerical rates are not imported. FAO is the authoring organization despite the UN Statistics hosting domain. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), 2013-04-30, entity/activity/agent and qualified attribution | Conceptual provenance support. Neither authority, truth, legal ownership nor executable conformance follows from attribution. Local storage, access and retention rules are design choices. |
| SRC-007 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), 2009-08-18, labels and section 10 mappings | Label and mapping vocabulary alignment. Exact or close matches do not automatically merge master identities; mappings require review and do not decide animal membership. No RDF conformance claim. |
| SRC-008 | [Parentage recording methods](https://wiki.icar.org/index.php/General_Rules:_Parentage_recording_methods), living guideline | Recording and verification sections distinguish genetic and recipient roles, methods, evidence and visual limitations. Used only for evidence-convention design; technical procedures and numeric rules were not imported. Exact revision and species-specific applicability remain open. |

All eight are primary issuer publications from four organizations. Multiple
FAO or ICAR documents are not independent reviews. Browser retrieval does not
close the separate source-verification queue; its statuses remain unverified.

## Boundary reconciliation

The registry row is vr.wm-liv-019, purpose: governed breed identity and pedigree
conventions. Its standalone-mm value is a registry classification, not a
research entry-kind enum. The root is an entity representing one continuing
abstract breed identity. A classifier would describe an entire breed scheme;
an aggregate would risk absorbing the independent animals and books.

There are no matching relation-ledger rows and no legacy alias or existing
specification reference. WM-LIV-009 is the registry parent but physical
organism inheritance is rejected in favor of candidate conceptual alignment.
Species and individual references, books, programs, populations, studies and
collections retain external identity and operational ownership. All proposed
composition links are optional and require pinned adopting bindings.

The supplement was read without modification. Identity, scoped recognition,
pedigree conventions and dated population evidence were independently grounded.
Its universal formal herd-book framing and phenotype-based membership language
were rejected. Its adult weight and performance suggestions became contextual
cohort summaries rather than properties guaranteed for every animal. Purity is
not used as a universal biological or welfare objective. No RFID specification
was admitted because device semantics belong to external animal identification.

## Acceptance cases to implement

Later instance conformance should cover homonyms across countries; a recognized
local population without a herd book; two books with different rules for one
breed; parentage support without admission; genetic and recipient dams; a dated
trait mean mistaken for an individual guarantee; unknown versus zero counts;
national risk versus global risk; cryoconserved-only status; a changed standard;
conflicting recognition; and an export that would expose restricted evidence.
These are research acceptance scenarios, not tests already executed.
