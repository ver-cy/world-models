# Source review for WM-LIV-014

Reviewed 2026-10-07 by Codex. These are selected primary-source readings and
indexed official excerpts, not independent scientific review. The hierarchy,
local operations and governance rules are proposals inferred from the cited
distinctions. No source mandates the proposed Vercy structure.

Direct HTTP requests were not attempted under the owner-reported sandbox block.
No response status, payload hash or current repository release was measured by
the checker. Zero measured HTTP 200 responses means unmeasured, not eleven
failed requests. The coordinator can run check_sources.py outside the sandbox.
HTTP success alone will not close substantive source or version verification.

| Source | Evidence accessed | Support and limit |
| --- | --- | --- |
| SRC-001 | [UniProt accession help](https://www.uniprot.org/help/accession_numbers), official indexed text; direct browser open showed JavaScript fallback | Primary accessions identify entries; secondary identifiers and split history need careful mapping. Indexed page says modified 2026-06-12. Full current text and release behavior remain unverified. |
| SRC-002 | [UniProt canonical nucleotide help](https://www.uniprot.org/help/canonical_nucleotide), official indexed text; direct browser open showed fallback | Curated protein sequence need not have a unique nucleotide counterpart. Used to reject protein/gene identity collapse; not a universal encoding cardinality. Indexed modification date 2023-08-21. |
| SRC-003 | [About ChEBI](https://www.ebi.ac.uk/chebi/about), browser content read, introduction and data sections | Chemical entities include different identity granularities; chemical properties and structure representations support a bounded nonprotein profile. ChEBI generally excludes genome-encoded macromolecules. It is not a universal biomolecule master. |
| SRC-004 | [ProForma 2.0 standards-author paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612572/), indexed abstract and introduction; full open returned a challenge | Forms combine sequence and modifications, potentially with ambiguous localization. Only these concepts are admitted; syntax conformance and full paper retrieval remain open. |
| SRC-005 | [PDBx/mmCIF guide](https://mmcif.wwpdb.org/docs/user-guide/guide.html), browser content, introduction, macromolecules, source, method and assembly sections | Entry, entity and representation distinctions; sequence/source roles, assembly membership and transformations. Dictionary Version 5 is visible, but example patch numbers are not adopted as the current dictionary pin. |
| SRC-006 | [wwPDB validation service](https://www.wwpdb.org/validation/validation-servers), browser content | Method-scoped validation reports and stated limitations support retaining warnings and validated inputs. No validation service was invoked and no structure was uploaded. |
| SRC-007 | [ModelCIF documentation](https://github.com/ihmwg/ModelCIF/blob/master/dictionary_documentation/documentation.md), browser content, model quality section | Global and local confidence estimates describe predicted accuracy and can be imperfect. Metric definition and scope must survive import. Moving master commit remains unpinned. |
| SRC-008 | [GO annotation introduction](https://geneontology.org/docs/go-annotations/), browser content, standard annotations, NOT and quality control | Evidence-qualified relations, biological context and open-world interpretation. Explicit negation, disagreement and missing annotations differ. No full GO ontology release or inference implementation was verified. |
| SRC-009 | [MITAB 2.8](https://psicquic.github.io/MITAB28Format.html), browser content, column definitions | Participant identities, roles, evidence, interaction types, scores and complex expansion support qualified relations. Binary exports must retain original complex provenance. No causal inference engine is supplied. |
| SRC-010 | [PROV-O](https://www.w3.org/TR/prov-o/), browser content, starting terms and derivation/revision definitions | Attribution and derivation support traceability. Access, rights, retention and truth do not follow from provenance; those remain explicit local policies. Recommendation date 2013-04-30 observed. |
| SRC-011 | [ProForma status](https://www.psidev.info/proforma), browser content, version table | Official page lists 2.0 final 2022-02-03 and 2.1 final 2026-06-09. The conceptual use of SRC-004 does not imply 2.0 is latest. Full 2.1 specification and parser behavior were not reviewed. |

Eight sources supplied browser document content and three supplied indexed
primary-source excerpts with full retrieval limitations (SRC-001, SRC-002,
SRC-004). Browser extraction is not a direct HTTP measurement. None of the
source-verification rows is promoted to fully verified by this review.

The independent authority base includes the protein knowledge consortium,
chemical ontology maintainers, structure archive, ontology consortium,
proteomics standards initiative and web standards consortium. These names are
source attributions, not assigned owners of this model or its instances.

## Supplement reconciliation

The 2026-10-06 card supplement was read as an untrusted lead and was not edited
or admitted as a source or provider result. Its molecular-kind versus specimen
and gene distinctions are supported by the selected primary sources. Its
natural-production-only wording is too narrow: the selected chemical and
structure sources also represent synthetic contexts. Universal properties are
rejected: isoelectric point, sequence length and experimental resolution are
not mandatory for every biomolecule or every evidence method. The draft uses
applicability-qualified property assertions instead. Repository names remain
source/system references; stewardship and ownership are generic roles.

## Coverage limits

This is deepest for proteins and peptides. Nucleic acids, glycans, lipids,
heterogeneous polymers and complexes need specialist identity profiles. The
draft does not claim complete support for all molecules implied by its title.
No medical, regulatory or jurisdiction-specific legal guidance is admitted.
Sensitive biological topics are limited to policy review and use boundaries.
