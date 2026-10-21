# WM-MEM-014 source review

Selected primary source content was read through the web service on 2026-10-21.
This is a Codex claim-support review, not independent source verification.
Nine URLs returned readable content through that service. Direct HTTP requests
were not attempted under the owner-reported sandbox restriction. No HTTP status,
redirect chain, response digest or current-version certification was measured.
The coordinator can run check_sources.py outside the sandbox; successful HTTP
retrieval alone cannot close substantive, licensing or version checks.

All bundles, findings, questions, data groups and functions are proposed local
design choices. The sources inform these choices; they do not specify this
world model or mandate its field names. Software API documentation is an
implementation example, not a normative interchange specification.

| Source | Selected evidence read | Admitted support and limits |
|---|---|---|
| SRC-001 | Apache Lucene 10.3.1 IndexWriter introduction, changes, reader snapshots and commit policy | An index has updates, readers and retained commit states. This motivates separating logical identity, generation and visibility. No universal distributed consistency, immediate physical erasure or latest-release claim. |
| SRC-002 | Apache Lucene 10.3.1 KnnFloatVectorField introduction and constructor contract | Vector dimension, similarity and normalization constraints are explicit. Encoder provenance and same-space checks are proposed requirements inferred from compatibility needs. Experimental status is preserved; the documented size limit is not generalized. |
| SRC-003 | PROV-O title/status and section 3.1 | Entities, activities, derivation and attribution support lineage references. A provenance chain neither proves truth nor implements a receipt or audit system. |
| SRC-004 | DCAT 3 title/status, introduction and section 11 | Catalogued resources, distributions and version relations inform identity and exchange boundaries. Section 11 is non-normative and leaves release rules to adopters. No forced dataset-series interpretation. |
| SRC-005 | Web Annotation Data Model sections 4.2.4, 4.2.5, 4.2.6 and state guidance | Character and byte selectors differ; representation edits can invalidate locations. Passage bindings need source revision and coordinate conventions. Chunking recipes are proposed, not defined by this standard. Full specification conformance was not assessed. |
| SRC-006 | NIST TREC Overview, evaluation description | Test documents, queries, ranked results and relevance judgments support evaluation evidence references. Specific metrics, thresholds and uncertainty methods are proposed questions; no benchmark or present-day TREC task coverage is claimed. |
| SRC-007 | NIST SP 800-162 landing page, date and abstract | Subject, object, operation and environment attributes inform policy binding. Full publication was not read. Fail-closed disclosure, cache invalidation and disposal evidence are proposed local safeguards, not quoted requirements of this abstract. |
| SRC-008 | Apache Lucene 10.3.1 Analyzer introduction and normalization methods | Field analysis, token streams and query normalization inform lexical profiles. No preferred tokenizer, language coverage or universal analyzer equivalence is asserted. |
| SRC-009 | Apache Lucene 10.3.1 KnnFloatVectorQuery introduction and filtered-search strategy | Query capabilities can distinguish exact and approximate search with filtering. A search filter is not authorization evidence. Hybrid fusion and timeout handling are profile questions, not claims that this API specifies a complete hybrid engine. |

## Boundary reconciliation

The registry row is vr.wm-mem-014, Retrieval Index, queue sequence 210.
The registry entry_kind standalone-mm denotes a registry plane; entity is the
proposed subject kind because logical index identity can persist across builds.
Dataset (WM-DAT-001) is the registered parent. It is represented as a qualified
ALIGN rather than unverified mandatory inheritance. The relationship ledger
contains no rows involving this model. The other neighbor links are candidate
references based on the inspected neighbor purposes and the primary concepts.
They do not claim that the registry already ratifies those edges.

There is no registered legacy alias or specification and no matching card
supplement. No former preparation dossier was admitted as evidence. Source
datasets, passage masters, recall events, context assembly, grants, retention,
quarantine decisions and answer grounding remain outside this index boundary.

## Verification still required

- Coordinator HTTP checks, redirects and body integrity for all nine URLs.
- Source edition and errata checks, including a pinned Web Annotation edition.
- Full access-control guidance and corpus-specific rights and retention review.
- Nested instance schemas, endpoint bindings, generation fixtures and external review.

Public source links are recorded in codex.result.json and source-verification.csv.
No full external source body has been copied into this dossier.
