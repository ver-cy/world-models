# Separate local no-tools adversarial audit

- Model: WM-DAT-011, sequence 294
- Auditor: Codex, local self-audit; not independent external review
- Input: the frozen evidence already present in context and audit-evidence-pack.json
- Result SHA-256: 9ef9589aa9be156ffdf8856a753293db718de53e59abe4d395539fb899abb9a1
- Evidence pack SHA-256: 6a9dbe47a78bb88782e347e8b1b4d492eed25ecbf7633d3cef11054257fedeb7
- Mode: semantic assessment after freeze, with no browsing, commands, file reads or other tools during assessment; no new facts added
- Outcome: accepted as a reviewable draft, zero critical conflicts

The assessment covered all 12 findings, 48 questions, 48 candidate answer
fields, 12 artifact records, six functions, composition links, eight service
sections and declared omissions. Tools used afterward only serialize the
assessment, verify hashes and apply repository schema and synthesis gates.

The strongest boundary challenge was whether a knowledge graph should inherit
ontology semantics or own every entity described by its assertions. The frozen
result rejects both. It retains one persistent logical dataset identity and
separately pinned snapshots. Dataset alignment must avoid duplicate masters.
The registry parent does not establish subject-kind inheritance, and there is
no registered legacy source to reconcile.

The RDF evidence baseline supports graph context but cannot certify every
non-RDF profile. The result exposes this gap. Identity questions distinguish
term identity, local blank-node scope and reviewed entity links. Repeated
source attestations use separate evidence records. Named graphs alone do not
confer provenance, time validity, truth or access controls.

Validation, inference and query questions preserve their input scopes and
failure states. Shape success cannot establish factual accuracy; empty or
filtered results cannot establish absence. Corrections and withdrawn support
must make affected derivations visibly stale. Semantic equality is not inferred
from byte hashes, and none of the six functions executes a referenced engine.

The access-control source was reviewed only at abstract level. Stronger graph
privacy and retention provisions are honestly framed as local design controls
requiring adoption review. Retained revision history cannot override authorized
payload disposal. Source licenses and sensitive identity decisions remain
explicit responsibilities, not implied technical permissions.

All candidate answer fields being optional is acceptable for research elicitation
but insufficient for executable instance validation. This and absent mappings,
fixtures and independent review are holds rather than contradictory claims.
The source record correctly distinguishes browser content from direct HTTP:
no requests attempted and no HTTP status measured in this run. It must not be
rewritten as eight failures or eight verified endpoints.

The synthesis plan records 14 dispositions, four substantive publication holds
and four deferred research items. No nodes are added from waived providers.
