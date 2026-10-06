# WM-LIV-011 source review

Research session: 2026-10-06 UTC, crossing into 2026-10-07 in the owner's timezone.
Reviewer: Codex. These are selected claim readings through the web tool, not an
independent review, direct HTTP measurement or exhaustive standards audit.
Access timestamps in the result record this research session, not origin fetch times.

| Source | Browser evidence and admitted support | Limit |
| --- | --- | --- |
| SRC-001 | [Assembly versioning](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/policies-annotation/genome-processing/version-status/) was available after following the revised documentation path. It supports accession/version identity, separate versioning of paired archive records and observed release status. | Living page revision not pinned. An earlier path returned no body. No universal archive lifecycle is inferred. |
| SRC-002 | [AGP v2.1](https://www.ncbi.nlm.nih.gov/genbank/genome_agp_specification/) was read for component/object coordinates, orientation, gap evidence and validation constraints. | Projection-specific semantics, including one-based closed intervals, do not become the universal internal coordinate convention. Current archive acceptance is not established. |
| SRC-003 | [ENA assembly guidance](https://ena-docs.readthedocs.io/en/latest/submit/assembly/genome.html) was read for study/sample links, assembly information, representation classes and unplaced/unlocalized sequence. | The page displays AGP submission options while search surfaced a later report saying acceptance ended. This discrepancy is unresolved. No operational submission instructions or promise of current AGP acceptance are admitted. |
| SRC-004 | [refget Sequences](https://www.ga4gh.org/product/refget/) was read for checksum-based sequence identity and reference ambiguity. | Product overview only. No implemented protocol, sequence collection digest, normalization algorithm or service conformance is claimed. |
| SRC-005 | [BUSCO guide](https://busco.ezlab.org/busco_userguide.html) was read for assessment modes, lineage inputs and complete/single/duplicated/fragmented/missing categories. | Marker content assessment is distinct from base accuracy. No universal thresholds, software execution or complete quality assessment are claimed. |
| SRC-006 | [GRC terminology](https://www.ncbi.nlm.nih.gov/grc/help/definitions/) was read for units, alternate loci, mixed-source representations, patch roles and placement classes. | Historical terminology includes dated predictions. Only scoped representation concepts are used; this is not a current census or universal model of ploidy. |
| SRC-007 | [DUO overview](https://www.ga4gh.org/product/data-use-ontology-duo/) was read for permitted-use tags and their role in access review. | No legal interpretation, consent inference or automatic authorization is admitted. Detailed vocabulary/version bindings remain an adoption task. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/) was read for entities, activities, attribution, derivation and revision links. | Conceptual alignment only; no ontology implementation or proof of evidence truth. |

Eight primary documents support the research. Multiple documents within the
same institution are not counted as independent provider reviews. Structural
groupings, discriminating questions, local functions and service rules are
proposed design choices informed by these documents, not quoted requirements.
All locally proposed functions are explicitly unimplemented and bounded.

No direct HTTP requests were attempted because the owner reports the sandbox
block. There is no measured HTTP status and the HTTP 200 count is null, not a
claim that all sources failed. check_sources.py is the WM-POL-017 checker with
only the model ID changed. The coordinator can execute it outside the sandbox;
successful transport alone will not close version or claim-support holds.

An attempted quality-document URL was unavailable through the browser and was
not admitted as a source. Search results were used as leads only; the eight
admitted source URLs above are primary documents with browser content available.

## Supplement and registry reconciliation

The 2026-10-06 supplement was read as unreviewed preparation and not edited.
Its source titles without URLs do not count as evidence. The independently
checked concepts of release identity, quality context and source references are
retained. The broader property-inapplicability claim is rejected: a digital
assembly has length, topology, representation and quality properties. Physical
sample measurements remain external. Coordinate conversion is narrowed to
recording external mapping evidence; its implementation is outside the model.
No general privacy exemption for a species reference is accepted.

The registry row is vr.wm-liv-011, queue sequence 308. The relationship ledger
contains no rows for WM-LIV-011. The parent WM-LIV-002 is treated as a candidate
source relationship because assembly and organism identities differ. Candidate
sequence and feature links use the verified registry IDs WM-LIV-012 and
WM-LIV-013; version-pinned operational bindings remain open. No legacy_alias or
existing_spec_ref is present, so there is no legacy specification to reconcile.

## Acceptance cases for later implementation

- An unversioned alias must not silently select the latest release.
- Paired archive accessions with different versions need an explicit mapping.
- A composite assembly must not require one donor or organism reference.
- An unknown orientation must remain unknown; AGP defaults do not establish fact.
- Ambiguous mapping and changed coordinates must block unconditional reuse.
- A high marker completeness score must not establish clinical fitness.
- A restricted artifact must remain restricted despite a public metadata record.
- Local withdrawal must not claim deletion of remote archive copies.

These are design acceptance cases, not executed instance tests.
