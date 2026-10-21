# Separate local no-tools adversarial audit

- Model: WM-MEM-014, sequence 210
- Auditor: Codex, local self-audit; not an independent provider
- Frozen result SHA-256: 96232ae8fe2e44c487ed3dabb6bbad8c041fa7f49d519100f550bdfae31d53de
- Frozen evidence-pack SHA-256: 0582361fd2a9cb06e1a975b0ba5563c1c2e6aa305f6da34d874798ada26d1546
- Input: audit-evidence-pack.json, including full result and frozen context
- Method: separate semantic assessment of the frozen material already in context;
  no browsing, commands, file reads or other tools during that assessment.
  Subsequent tools only serialize and validate the assessment.
- Outcome: accept as a reviewable draft with zero critical conflicts.

The assessment covered all 12 findings, all 48 questions, candidate data groups,
12 artifacts, six functions, nine proposed composition links and eight service
sections. It added no facts or nodes from outside the frozen evidence.
The policy projection was re-frozen to summarize historical failure reasons
without product labels. The research hash did not change. Reassessment of
that administrative-only change preserved every disposition below.

| Finding | Adversarial challenge and disposition |
|---|---|
| Identity | A physical index file or rebuild job cannot be the persistent root. The definition separates logical identity, generation and backend bindings; entity is coherent. |
| Corpus | An empty corpus or excluded member must not be misrepresented as failure or completeness. Explicit membership and reconciliation questions preserve these states. Source masters remain external. |
| Passages | Overlap and offsets could collapse separate sources or silently point to edited text. Revision and coordinate bindings preserve the distinction; whole-document use does not force chunking. Passage lifecycle is not imported. |
| Lexical | A vector-first interpretation could exclude ordinary lexical indexes. The profile explicitly allows lexical-only operation and requires analysis compatibility instead of an embedding. |
| Vectors | Matching dimensions are insufficient to identify compatible encoders. The profile asks for document and query space evidence and immutable revisions. Encoder training and vector computation stay outside the boundary. |
| Query | Similarity could be mistaken for truth or actual context use. Capability declarations and result handoff references are separated from recall, context and grounding. Hybrid behavior is a profile question, not a source-backed universal algorithm. |
| Refresh | Completed ingestion could conceal lag or partial failure. Watermarks, failed changes and separate visibility times qualify freshness. No transactional promise is inferred from one implementation example. |
| Release | An old generation could restore withdrawn access or stale content. Current denial evidence constrains recovery and recorded transitions require external receipts. Shard and replica consistency remains binding-specific. |
| Authorization | A filter, cached label or tenant field could be mistaken for a grant. The rules require current external authority and deny missing or stale evidence, including for metadata and counts. |
| Disposition | A tombstone could be mistaken for erasure, or immutable history could retain restricted payloads forever. Suppression, holds, unresolved copies and external physical-removal evidence remain distinct. Minimal lawful record retention is qualified. |
| Evaluation | One successful task could be generalized to every tenant or language. External reports bind exact generation, task, judgments, metrics and gaps. No quality measurements or thresholds are fabricated. |
| Exchange | Portable metadata could be mistaken for portable physical index bytes or executable conformance. Compatibility and reconstruction are qualified; actual mappings and fixtures remain a hold. |

The Dataset parent is a qualified alignment rather than an unverified inherited
implementation. The relation ledger is empty, so the neighbor links remain
proposals. No legacy or supplement evidence was available to reconcile.

All six functions write local metadata or evidence records. None performs
embedding, search, source deletion, live activation or authorization. Actor
scope, expected revision, evidence references and refusal results bound their
proposed behavior. These are unimplemented contracts, not tested APIs.

The service sections preserve role-based ownership, stable identifiers,
generation separation, explicit timestamps, revision checks, limited retention
and the required bootstrap fields. The optional object groups cannot validate
runtime instances. This is an explicit adoption limitation, not a reason to
present schema validity as operational readiness.

Nine sources from three organizations provide selected primary support. API
examples and broad vocabularies do not mandate this proposed hierarchy. The
NIST access-control evidence is abstract-only; the Web Annotation edition is
not pinned independently. Direct HTTP checks were unattempted, so the audit
cannot claim measured success, failed sources, current editions or body hashes.

Claude and Grok contributed no result. The separate self-audit satisfies the
local waiver workflow but cannot close the independent-review hold. The plan
retains four substantive publication holds and deferred profile and fixture
work. No critical contradiction prevents local reviewable-draft packaging.
