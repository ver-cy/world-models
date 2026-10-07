# Separate local no-tools adversarial audit

- Model: WM-VRT-003, sequence 366
- Auditor: Codex, local self-audit; not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: f571db6d590e1d8ccd44878d6c625bcc4745123445a8a38ecaa10bf6cd7bd2b0
- Frozen evidence-pack SHA-256: 1fcdcc52eff5dd10dd1326a479d4c06cee436657f2db5ebff190e42027b5afb6
- Mode: separate semantic assessment after freeze, using evidence already in context; no tools, browsing, file reads or new facts during that assessment
- Outcome: accepted for a noncanonical reviewable draft, zero critical conflicts

The audit inspected all 12 findings and 48 questions, six proposed functions,
six composition links, eight service sections and declared omissions. It
challenged whether a planned or cancelled run could be misrepresented as an
actual execution. The result explicitly requires evidence of execution and
maps only an actual run to a provenance Activity. Event is the local kind for
a bounded computational occurrence, not an assertion of an instantaneous event.

Identity and use questions distinguish the occurrence, intended purpose and
acceptance authority. Model/setup questions preserve the actual configuration,
inputs, restrictions and provenance without taking ownership of reusable model
or scenario definitions. Registry neighbor bindings are optional and proposed;
this does not imply that a computational run can lack a model. The registry has
no pre-existing relation contract or legacy alias to reconcile.

Execution questions separate simulated time from wall-clock time and allow a
steady-state task. Status, checkpoint and coupling evidence cannot authorize a
runtime action. New executions and continuation segments retain distinct
lineage under a declared profile. Numerical settings and resource bounds are
run properties, correcting the supplement's overly broad no-properties claim.

Results and repeatability questions preserve simulated origin, units, incomplete
regions and raw-to-derived lineage. A seed or interface version is insufficient
to establish equality across environments. Failed and excluded ensemble members
are visible. Credibility questions distinguish verification, validation and use
acceptance, including calibration independence, extrapolation, unknown uncertainty
and unmodeled effects. They do not turn precise output into accepted evidence.

Review and custody questions preserve reviewer authority, dissent, recipient
scope and retention decisions. Local operations are proposed and unimplemented;
they neither execute a solver nor certify, disclose externally or dispose of
referenced payloads. Immutable revisions coexist with authorized payload disposal
and only permitted minimal tombstones. Digests prove byte consistency, not truth.

Source references anchor design concerns; they are not normative support for
every proposed field. Agency and CFD evidence stays scoped. Six admitted sources
from six organizations satisfy the structural evidence gate, while independent
review, latest versions and direct HTTP remain unverified. The checker has not
been run; zero measured successes is not a claim that requests failed.

Optional answer groups do not yet constitute executable instance schemas. Runtime
adapters, neighbor pins, restart/concurrency semantics and broad application
profiles remain explicit holds. No unresolved contradiction prevents review of
this candidate structure. The plan records 14 dispositions and four substantive
publication holds; no facts or nodes from a waived provider are added.
