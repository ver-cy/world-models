# WM-MEM-002 source review

Reviewed on 2026-10-21 by Codex through the web browsing tool. Six admitted
primary documents cover four organizations: W3C, IETF, DCMI and NIST. Selected
sections were inspected; complete line-by-line review, live HTTP measurements,
all errata and comprehensive current-version checks were not performed.

The Bundle/Layer/Finding design, local fields and operation contracts are
research proposals. Sources support the listed conceptual alignments; they do
not prescribe this memory ontology, lifecycle, function set or neighbor IDs.
Registry metadata supplies candidate model identities, not primary evidence.

| Source | Document and inspected material | Admitted support and limit |
| --- | --- | --- |
| SRC-001 | [PROV-O, Recommendation 2013-04-30](https://www.w3.org/TR/2013/REC-prov-o-20130430/), sections 3 and 4; Entity, attribution, derivation, revision and invalidation terms | Provenance and revision relations. No inference from provenance to truth, trust, authority or a mandatory memory lifecycle. |
| SRC-002 | [Web Annotation Data Model, Recommendation 2017-02-23](https://www.w3.org/TR/2017/REC-annotation-model-20170223/), sections 3-4; bodies, targets, agents, selectors and states | Content anchoring and representation metadata. Position selectors can become stale when source content changes. This proposal does not require memory items to be annotations or claim annotation conformance. |
| SRC-003 | [Time Ontology in OWL, Recommendation 2017-10-19](https://www.w3.org/TR/2017/REC-owl-time-20171019/), sections 3-4; instants, intervals and temporal reference systems | Temporal vocabulary alignment only. Applicability, expiry, endpoint inclusion and unknown-bound rules are local profile choices. The dated recommendation is used instead of the mutable latest-version page. |
| SRC-004 | [RFC 3339, July 2002](https://www.rfc-editor.org/rfc/rfc3339), timestamp profile and section 5 | Timestamp syntax. Browser navigation redirected to the RFC information page containing the full text and noting RFC 9557. That update is acknowledged but not adopted here; no latest-version completeness claim is made. |
| SRC-005 | [DCMI Metadata Terms, 2020-01-20](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/2020-01-20/), identifier, subject, type, language, rightsHolder, valid and version terms | Descriptive metadata alignment. Rights holder differs from operator and data subject. These terms do not decide assertion truth, record identity equivalence, tenant permissions or memory policy. |
| SRC-006 | [NIST Privacy Framework 1.0, 2020-01-16](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf), data lifecycle discussion and Appendix A, especially CT.DM-P1 through P9 | Review, alteration, deletion, policy-governed destruction, standardized exchange, permission transmission and minimized audit records inform questions. This is a voluntary pinned baseline; local legal applicability and newer versions remain unassessed. |

The publication URLs are the admitted document URLs. Source `accessed_at` records
the local research serialization timestamp after browsing, not an HTTP probe
time or a claim that all document versions were verified then.

## Verification hold

Direct HTTP is blocked in this sandbox per the owner instruction. No direct
requests were attempted in this run: attempt count 0, measured HTTP 200 count 0,
and six HTTP statuses unknown. This does not mean that six requests failed or
that any source is unavailable. Browser content retrieval is separate evidence.

`check_sources.py` is copied from the completed reference run with only the
model ID changed. The coordinator can execute it outside the sandbox. Its
results will replace `source-http-checks.json`; HTTP success and a body digest
alone will not close claim-support, version, errata or applicability review.

## Local input reconciliation

The registry row was frozen with sequence 95 confirmed from the existing queue
projection. It defines an atomic agent-held record and names WM-KNW-007 as its
parent. That link is qualified as conceptual alignment: a memory may retain a
claim without proving it, and may instead hold quoted or qualified content.
The subject kind is entity; standalone-mm is the registry classification axis.

No incoming or outgoing WM-MEM-002 relation exists in the relation ledger.
The 20 neighbor bindings are proposed from frozen registry purposes, not
fabricated ledger obligations. Parent labels on formation, recall and other
memory records are not treated as ontological inheritance or item-owned events.
No legacy alias or legacy specification is registered. No card supplement was
found for `wm-mem-002-memory-item`; none was used or edited.

Every finding and function was compared with those neighbor purposes. The item
owns its envelope and revision references. It does not own policy evaluation,
retrieval, ranking, formation, consolidation, incident response or erasure
execution. Dangerous subjects are limited to policy and restriction metadata.
