# WM-VRT-003 source review

Reviewed on 2026-10-07 by Codex using the web tool. Official HTML or extracted
PDF text was available for all six admitted documents. Review was limited to
the sections and concepts below; full-document, current-version and independent
claim verification are not claimed. No direct HTTP requests were attempted in
the sandbox, and no response status or payload digest was measured locally.
The source accessed_at fields record this research session, not a direct GET.

| Source | Evidence reviewed and admission limit |
| --- | --- |
| SRC-001 | [FMI 3.0.2](https://fmi-standard.org/docs/3.0.2/), dated 2024-11-27. Overview and selected sections 2.2-2.5, 4 and 5 support component interfaces, variables, clock behavior, state/status and execution capability distinctions. FMI does not prescribe the complete co-simulation algorithm or establish result credibility. No latest-version or conformance claim. |
| SRC-002 | [SED-ML L1V4](https://sed-ml.org/documents/sed-ml-L1V4.pdf), title page dated 2021-09-28. Selected model, simulation, algorithm, task, repeated-task and output sections support separate experiment descriptions and executions. The steadyState construct is a counterexample to requiring an evolving simulated time axis. resetModel distinguishes reset and continuation across iterations. This is a chosen historical version, not a latest-version claim. |
| SRC-003 | [NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf), revision B, 2024-03-05. Selected sections 4.1-4.3 cover intended-use records, acceptance authority, verification/validation domain, input pedigree, failures, uncertainty, sensitivity and reporting limits. Agency requirements are scoped to their own context; local questions generalize the concerns, not their mandatory legal force. |
| SRC-004 | [NIST IR 8298](https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf), 2020. Sections 3-5 distinguish computational verification, empirical validation and uncertainty contributions, including numerical, input and experimental effects. CFD practices inform the candidate questions but do not prove coverage of every simulation class. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30. Sections 3.1-3.3 support activities using and generating entities, agent responsibility, derivation, revision and qualified attribution. The local event kind denotes an execution activity; record snapshots are separately identifiable entities. Provenance does not establish truth, legal ownership, permission or indefinite retention. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002. Retrieved through the official editor URL and its /info/rfc3339/ redirect. Section 5.6 supports wall-clock timestamp syntax with seconds and offset. Simulation coordinates and elapsed durations retain different semantics. |

The hierarchy, run/segment identity policy, data candidates, local functions and
service rules are original design proposals informed by these concepts. Source
references are evidence anchors, not claims that a standard mandates every field
or every question. In particular, access, retention, licensing and consequential
decision authority remain adopting-policy dependencies.

The unreviewed supplement was not admitted as evidence or as an external provider
pass. Model/input, reproducibility and credibility leads were independently
grounded above. Its categorical absence of properties was rejected: run status,
configuration, resource bounds and temporal properties apply. Its exclusion of
live synchronization was qualified: a run may be embedded in a twin. A scenario
binding is optional and need not be one-to-one. HLA and ASME leads remain deferred
because their normative specifications were not reviewed here.

The frozen registry has no legacy alias, no existing specification reference and
no relation-ledger entries for WM-VRT-003. Neighbor IDs were checked in the registry;
the proposed relationships remain candidate bindings, not ratified shared edges.

The coordinator can execute check_sources.py outside the sandbox. It is the
WM-POL-017 checker with only the model identifier substituted. HTTP success would
not close version, licensing, applicability or substantive claim-review holds.
