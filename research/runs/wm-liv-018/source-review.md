# WM-LIV-018 source review

Research date: 2026-10-07. Codex reviewed selected official text through the web
tool. Retrieval through that tool is not a direct HTTP measurement from this
sandbox. No direct requests were attempted under the owner-reported block.
All eight HTTP statuses remain unmeasured; zero measured HTTP 200 responses is
not a claim that the sources are unavailable. The coordinator can execute
check_sources.py outside the sandbox. It matches the precedent with only the
model ID changed. HTTP success will not prove currency or claim support.

## Admitted sources and limits

- SRC-001: [UPOV 1991 Act](https://www.upov.int/documents/d/upov/docs-en-publications-upov_pub_221.pdf).
  Official PDF text retrieved, 24 pages. Selected Articles 1, 5-9, 14-20 and 22
  support separating identity, protection qualifications, names and commerce.
  The old edocs URL returned a web-tool 404; the replacement was followed from
  the official FAQ. National implementation and current register status were
  not checked. No universal rights duration or permission rule is implemented.
- SRC-002: [TG/1/3](https://www.upov.int/export/sites/upov/publications/en/tg_rom/pdf/tg_1_3.pdf).
  Official PDF text retrieved, 26 pages, dated 2002-04-19. Selected Chapters 2,
  4-7 support descriptor, comparison, environment and propagation context.
  Another official path failed retrieval. Individual crop guidelines, revised
  companion documents and executable assessment thresholds remain unverified.
- SRC-003: [EU catalogue overview](https://food.ec.europa.eu/plants/plant-reproductive-material/plant-variety-catalogues-databases-information-systems_en).
  Official HTML retrieved. Agricultural and vegetable catalogue explanation
  and criteria reviewed. The page links 2023 consolidations and later updates;
  neither all updates nor individual entries were checked. VCU and listing
  requirements are scoped regional examples, not universal cultivar properties.
- SRC-004: [OECD Seeds](https://www.oecd.org/en/topics/seeds.html).
  Official HTML retrieved; Seeds and Key messages sections reviewed. Supports
  varietal certification as a distinct controlled-material concern. Current
  detailed scheme rules, classes and certification thresholds were not read.
- SRC-005: [FAO GLIS FAQ](https://www.fao.org/plant-treaty/areas-of-work/global-information-system/faq/en/).
  Official HTML retrieved; DOI assignment, genetic change, provenance and
  cultivar-holder examples reviewed. Material DOI scope does not establish a
  universal cultivar identifier. Holding relationships remain evidenced claims.
- SRC-006: [FAO SMTA overview](https://www.fao.org/plant-treaty/areas-of-work/the-multilateral-system/smta/en/).
  Official HTML retrieved; agreement scope and terms reviewed. It supports
  recording agreement references for covered material. Full contract text,
  current policy changes, national access law and transaction applicability
  were not verified. No blanket assertion of Treaty or other regime coverage.
- SRC-007: [MCPD V.2.1 official catalogue entry](https://glis.fao.org/glis/csures/755?page=131).
  Official metadata retrieved, identifying the 2015 passport exchange resource.
  The linked repository document failed retrieval. Only conceptual alignment
  is admitted; no exact MCPD field names or conformance mapping are asserted.
- SRC-008: [PROV-O](https://www.w3.org/TR/prov-o/).
  Official Recommendation text retrieved. Entity, activity, agent, attribution
  and derivation provide conceptual provenance alignment. Local revisions,
  disclosure rules, concurrency checks and retention are proposed design
  requirements, not claims of obligations imposed by PROV-O.

The UPOV FAQ was a discovery and cross-check aid, not a ninth admitted source.
No scientific performance claim, numerical threshold, individual legal status
or cultivar entry was inferred from the broad source pages. Source accessed_at
records research access, not a publisher update date or HTTP validation time.

## Supplement reconciliation

The 2026-10-06 unreviewed supplement was inspected and left unchanged. Its broad
three-concern outline was not copied as evidence. The following decisions are
grounded in the admitted sources or explicitly marked as design limitations:

- Reject registration as a prerequisite for every cultivar record. A provisional
  identity can exist without a grant or listing; formal nomenclature needs its
  own verified profile (SRC-001; unresolved nomenclatural coverage).
- Qualify denomination plus species plus register as external matching data,
  not a universally unique key. Preserve territorial name differences and
  separate trade designations (SRC-001).
- Separate breeder, maintainer, custodian, rights holder and data steward.
  None is inferred solely from another role (SRC-001, SRC-004, SRC-005).
- Delegate germination, purity and physical lot measurements to the material
  master; permit only contextual trait or performance summaries at this root
  (SRC-002, SRC-004, SRC-005).
- Reject uniform recognition by label, assay or genetic match alone. Store
  method and comparator limitations; no automated identity decision follows
  from this research (SRC-002).
- Qualify multiplication and use in breeding as contextual descriptions, not
  executable actions or legal permissions. Crop-specific protocols are outside
  scope (SRC-001, SRC-004).
- Reject universal rights, certification and market-admission equivalence.
  Do not infer absence of permission from a missing record either; preserve
  unknowns and seek qualified review (SRC-001, SRC-003, SRC-004).
- Keep material access and benefit-sharing applicability open. The supplement's
  broad international-regime claim is not admitted as a universal rule
  (SRC-006). Unreviewed regimes require separate research.

## Registry and relation reconciliation

The exact registry row and relation ledger subset are frozen locally.
WM-LIV-018 has no legacy_alias or existing_spec_ref, so no legacy specification
is a successor input. The relation ledger has no matching row. The registry
parent WM-LIV-009 describes managed crop stands and farm animals. That is a
candidate ALIGN link, not inheritance of physical-organism lifecycle into a
cultivar identity. This boundary adjustment is local research only; the shared
registry remains unchanged. Optional external bindings are conceptual until
their namespaces and versions are pinned.

## Coverage and adoption limits

Formal cultivated-plant nomenclature, landrace and heterogeneous-population
profiles, crop-specific examination rules, current legal exceptions and
executable instance mappings remain gaps. The eight service sections and six
functions are original design proposals informed by these boundaries. Primary
source citations support the domain rationale, not a claim that sources
prescribe this exact hierarchy or software behavior.
