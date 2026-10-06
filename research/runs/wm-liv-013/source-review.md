# WM-LIV-013 source review

Research performed by Codex on 2026-10-06 UTC, with local completion continuing
on 2026-10-07 in Asia/Nicosia. This is selected-section review through the web
tool, not a complete standards audit or an independent review. Source access
timestamps record this research session, not an independently verified release.

| ID | Primary document and reviewed sections | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [GFF3 specification](https://github.com/The-Sequence-Ontology/Specifications/blob/master/gff3.md), summary, columns, attributes, Parent relationships and circular genomes | Supports controlled feature types, contextual coordinates and typed multipart graphs. File IDs have local scope. The displayed version is 1.26, 18 August 2020. The mutable branch is not commit-pinned. |
| SRC-002 | [HGNC Guidelines](https://www.genenames.org/about/guidelines/), current guidelines, pseudogenes, non-coding genes, alternate loci and cross-species naming | Supports authority-qualified naming and taxon disambiguation. Gene symbols do not generally identify individual isoforms. This is scope-limited nomenclature guidance, not a universal biological definition. |
| SRC-003 | [INSDC Feature Table Definition](https://www.insdc.org/submitting-standards/feature-table/), version header and sections 3.2-3.4 | Displayed version 11.4, April 2026. Supports keys, qualifiers, remote references and bounded or multipart location expressions. Join, order and complement semantics must remain distinguishable. Exhaustive feature-key and qualifier constraints were not reviewed. |
| SRC-004 | [NCBI GFF3 format](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/file-formats/annotation-files/about-ncbi-gff3/), directives, columns and attributes | Supports sequence and assembly accession versions, release context, product accessions and documented dialect exceptions. Generated feature IDs can change between exports. Generic GFF3 and this dialect are not assumed identical. |
| SRC-005 | [Introduction to GO annotations](https://geneontology.org/docs/go-annotations/), standard annotations, evidence, open-world assumption, NOT and quality control | Supports assertions with an explicit product subject, relation, term and evidence. Missing annotation does not mean absent function; negative and conflicting assertions need qualifiers. The model does not copy GO causal activity modeling or infer health effects. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and revision/derivation definitions | Supports conceptual attribution, generation, revision and derivation links. Proposed local CRUD, retention, access and role policies are design decisions, not PROV-O mandates. No RDF conformance implementation exists. |

All six admitted URLs returned substantive document content through the web
tool. Large documents were examined only in the sections above. None has a
locally measured HTTP response, archived body digest or independently verified
immutable content pin. Direct HTTP was not attempted under the owner's sandbox
restriction; `source-http-checks.json` records six unmeasured statuses and zero
attempts, not six failed requests. `check_sources.py` duplicates the completed
example's checker with only the model ID changed. The coordinator can run it
outside the sandbox. A successful HTTP result will not by itself close claim,
version, licensing or applicability review.

Discovery exclusions: the NCBI Gene Help HTML page returned a browser challenge.
An Ensembl stable-ID page returned an internal fetch error. Neither is admitted
as evidence. Search results and the supplement were leads only.

The proposed hierarchy, questions, artifacts and operations are model design
inferences from the cited concerns. They are not represented as standard-defined
fields or as an implemented application. All source-gate entries remain open
for independent support and version verification.
