# WM-LIV-007 source review

Reviewed by Codex on 2026-10-07 through the web browsing tool. This is selected
claim review, not independent review, endpoint testing or complete document
verification. Source accessed_at values record the serialization session time;
the actual browser reads occurred earlier in the same session.

| Source | Read evidence | Admitted support and limit |
| --- | --- | --- |
| SRC-001 | [BioSample Documentation](https://www.ncbi.nlm.nih.gov/biosample/docs/), overview, lines 17-20 | Physical sample descriptions and reciprocal derived-data links. Supports specimen and subject separation as a model design inference; does not mandate our root. |
| SRC-002 | [BioSample Attributes](https://www.ncbi.nlm.nih.gov/biosample/docs/attributes/), introduction and selected entries: culture collection, isolate, alias, isolation source, strain, host disease, subclone | Supplies metadata concepts and distinguishes several identifier types. This is not adoption of all attributes or their operational biological content. No schema snapshot or package-specific validation was obtained. |
| SRC-003 | [Taxonomy overview](https://www.ncbi.nlm.nih.gov/taxonomy), lines 22-24 and navigation | Curated classification for organisms in public sequence databases. No individual classification was queried or treated as authoritative for a particular isolate. |
| SRC-004 | [ICTV taxonomy browser](https://ictv.global/taxonomy), explanatory text, lines 164-186 | Releases, historical views and name changes support qualified classification assertions. The dynamic current-release identifier was not available in the retrieved text; no release number is invented. |
| SRC-005 | [BacDive About](https://bacdive.dsmz.de/about), mission, topical scope and terms | Strain records cover characterization, origin, biosafety and sequence evidence. No strain record, numerical trait value or culture condition was copied. Terms mention possible sequence-information obligations; applicability and reuse require review. |
| SRC-006 | [WHO Laboratory biosafety manual, fourth edition](https://www.who.int/publications/i/item/9789240011311), official overview, lines 79-108 | Overview dated 21 December 2020 describes evidence-based case-specific risk assessment. Only the overview is admitted; no handling prescription or full-manual review is claimed. |
| SRC-007 | [Nagoya Protocol Article 6](https://www.cbd.int/abs/text/articles/default.shtml?sec=abs-06), paragraphs 1-3 | Conditional domestic access rules, consent and agreed terms support references to rights evidence. No domestic law, treaty applicability, exemption or sequence-information rule is decided here. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation date, abstract and introductory concepts | Provenance interchange and entity/activity/agent distinctions inform attribution and derivation. Our access policy, retention rules and proposed functions are authored safeguards, not PROV conformance requirements. |

The eight sources represent six primary-source organizations. Taxonomy,
metadata and characterization references inform original questions; they do
not prescribe the Bundle/Layer hierarchy or certify a real organism record.
No source supplies a universal risk-group value, taxonomic determination,
legal permission or clinical conclusion in this package.

## Retrieval limits

The WHO risk-assessment monograph landing page was seen during discovery, but
its download returned a browsing error. A guessed WHO news page and a genomic
standards landing page also failed retrieval and were not admitted as sources.
Only the WHO core manual's accessible official overview is admitted. Browser
access to a page is not a measured direct HTTP 200, a pinned edition download
or assurance that the text is current for an adopting jurisdiction.

The owner states direct HTTP is blocked in this sandbox. No direct requests
were attempted. source-http-checks.json records zero attempts, null HTTP
statuses and zero measured HTTP 200 responses. check_sources.py reproduces the
WM-POL-017 checker with only the model ID changed; the coordinator can run it
outside the sandbox. A successful GET will still require semantic/version review.

## Supplement reconciliation

The unreviewed supplement was read but not modified. Its strain/isolate scope,
taxon/disease/specimen separation and collection references are admitted only
after the source checks above. Its hierarchy is not copied.

- Reject a universal requirement that sequencing confirms identity. The draft
  asks for report, method category, resolution and uncertainty without deciding
  which technique suffices for every organism.
- Qualify collection accession identity with namespace, subject granularity and
  equivalence evidence. Sequence accessions are evidence references, not a
  replacement for subject identity.
- Reject the claim that every value must come from the holding collection.
  Authenticated reports may support assertions with explicit provenance.
- Treat viruses as an explicitly declared agent category without calling all
  viruses cellular organisms. Other acellular agents need boundary research.
- Keep risk group, activity assessment, facility containment, ownership and
  permission separate. Unknown classifications remain unknown.
- Keep access and benefit-sharing conditional on applicable law and context.
  A public database entry does not grant material access or reuse permission.

## Boundary and assurance

The registry purpose supports a persistent strain or isolate entity. The
registry standalone-mm value describes the record plane. There is no legacy
alias and no declared WM-LIV-007 relationship-ledger row. Proposed optional
neighbor links were checked against the registry names and remain unpinned.

All twelve findings and six proposed functions concern local records and
qualified references. Handling, propagation, engineering, acquisition, shipping,
material disposal, diagnosis and automated regulatory decisions are excluded.
No harmful operational data or specimen-specific values are supplied.

Independent review, source/version verification, jurisdiction and organism
profiles, and executable instance conformance remain publication holds.
