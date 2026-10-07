# Separate local no-tools adversarial audit

- Model: WM-VRT-013, Digital Thread, sequence 364
- Auditor: Codex local self-audit, not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: 87d1dab31d591888b3edaa884c230d4873a14c2af00560ca162bc81872ca482f
- Frozen evidence pack SHA-256: 7c61ee4377d110a1d9473fcab37f3d876a81d673facfa38c9df402e31c74cbdd
- Mode: separate semantic assessment after freeze; no browsing, commands,
  file reads or other tools during that assessment; no new facts added
- Outcome: accepted as reviewable-draft; zero critical conflicts

The assessment considered all twelve findings, forty-eight questions, six
functions, three composition links and all eight service sections. The strongest
root challenge was whether stable application identity required an entity
classification. It does not: this specification describes a reusable federation
pattern whose applications and assertions require IDs. The registry's pattern
kind is preserved. Its twin parent remains a candidate alignment rather than
an invented subtype or required runtime dependency. No legacy successor applies.

Scope and authority questions separate a product definition, item, lot and
population, including membership revisions. They also allow multiple threads
for one subject. Authority claims are relation-specific and contestable; a
source designation or a stored trace edge cannot authorize a fact by itself.

Endpoint and assertion questions preserve concepts, versions, selection context,
representation evidence and local claim identity. This addresses two traps in
the unreviewed supplement: endpoint pairs are insufficient claim identifiers,
and version references do not necessarily preserve immutable representations.
Baseline and effectivity questions keep local snapshots separate from external
engineering approval, physical realization and maintenance evidence. The draft
does not promise an atomic distributed snapshot or complete lifecycle history.

Provenance questions identify inputs and transformations without equating them
with correctness. Freshness questions distinguish event, observed and ingested
time; unknown source timing remains unknown. The timestamp policy requests
seconds and offsets for usable timestamps while retaining original precision
and refusing to invent missing precision.

Impact analysis is bounded and recipient-specific. Cycles, hidden dependencies,
stale data and unresolvable endpoints limit conclusions. The validation finding
asks for the graph, profile, engine and coverage denominator, so a conformant
graph cannot become a universal completeness or product-safety claim.

Access rules protect graph topology and metadata as well as payload. Source
permission is separate from local stewardship. Retention rules reconcile
historical claims with authorized payload erasure and minimal tombstones; they
do not require perpetual retention or deletion of external masters. Physical
measurements are inapplicable to the pattern itself while nonphysical
properties and source-owned observations remain meaningful.

All six functions are proposed local operations with authority, evidence,
concurrency and refusal conditions. The retirement operation has an authorized
disposition input; it is not automatic remote disposal. Optional candidate
fields cannot enforce these rules on instances, so executable schemas, mappings
and adversarial fixtures remain a visible hold.

Evidence is limited to selected sections of six web documents and two official
ISO catalog abstracts. The audit cannot turn that evidence into a full-text ISO
review, a current-edition guarantee, a live HTTP status or an implemented
standard. The eight direct requests were not attempted; zero success count
does not indicate eight failed requests. The coordinator checker is pending.

This same-provider assessment cannot substitute for independent external
review. Confidence remains medium; there are no waived-provider additions.
Fourteen concrete dispositions and four hold areas are serialized in the plan.
