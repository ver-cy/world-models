# Separate local no-tools adversarial audit

- Model: WM-DAT-013, sequence 165
- Auditor: Codex, local self-audit; not an independent provider
- Frozen input: audit-evidence-pack.json and audit-freeze.json
- Codex result SHA-256: 758574252ecbcc0ecb7037258231c3fcc8f04b2826e5bb7ae6ba0abc92f67614
- Evidence pack SHA-256: 3e6bc7547e5b2781b1d3ec544ef00265209e91a2be64078c318aae26cca9a22e
- Method: separate semantic assessment after freeze, using the already supplied
  evidence; no browsing, commands, file reads or other tools during assessment.
  This memo and the plan were serialized after the assessment. No new facts added.
- Outcome: accepted as a reviewable draft; zero critical conflicts.

The audit considered all 18 findings and 54 questions, six proposed operations,
12 composition links, eight service sections and the declared omissions.

The strongest boundary challenge is the Dataset parent. A definition with
formula, grain and interpretation is not a dataset merely because the registry
groups it there. Entity is defensible for a governed definition with enduring
identity and immutable revisions. The registry standalone-mm value describes
the record plane. The result explicitly retains the Dataset relation only as a
candidate reference/classification lead. No relation-ledger edge was omitted.

The DQV analogy is carefully bounded to its data-quality scope. It cannot
establish a universal business-metric taxonomy. Data Cube supports dimensional
structure but explicitly omits aggregation operations. The aggregation rules
are therefore proposed local contracts, not attributed normative requirements.
The formula and grain questions require sufficient information to distinguish
weighted ratios, distinct-count overlap, duplicate contributions, join fan-out
and disallowed snapshot summation. The design examples are not claimed as
executed tests.

Formula metadata is inert. The six local operations register, inspect, bind,
assess change, record approval or retire definition records. They do not execute
queries, move datasets, run a quality assessment or implement authorization.
Binding optionality permits unbound drafts; approval still requires applicable
dependencies and required semantics to be resolved. The distinction is adequate
for a research draft but needs executable instance rules before operational use.

Unit one, display percentage and business quantity are kept distinct. Monetary
and accounting conventions are deferred. RFC 3339 does not supply calendar or
window rules; the model asks for them explicitly. Restatements retain separate
definition and snapshot references. A change in observed values cannot silently
rewrite the definition revision that gave the earlier values their meaning.

Attribution does not imply approval authority. Metadata publication grants no
source-data access. Restricted populations and suppression must be disclosed
to avoid false comparisons. Local access and disposition rules reference
external policies, and retirement does not cascade to observations. Minimal
tombstones are policy-qualified; retention is not an excuse for perpetual
storage of sensitive examples.

The artifact identity order and timestamps are explicit. Digests are not
identity, authenticity or correctness evidence. Candidate object fields and
natural-language questions do not form nested instance schemas. Conceptual
alignments do not establish runtime interoperability or round-trip fidelity.

Selected source text was available through web retrieval, but direct HTTP
checks were not run. Zero measured HTTP 200 responses means zero measurements,
not nine failed responses. Living documentation, errata, license and profile
applicability checks remain open. Independent review is absent. These are
visible holds, not unresolved contradictions that bar a reviewable draft.

The plan records 14 dispositions, five publication holds and four deferred
research items. No finding or function is imported from a waived provider.
