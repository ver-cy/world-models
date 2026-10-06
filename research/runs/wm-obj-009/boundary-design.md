# WM-OBJ-009 boundary and reconciliation

Queue sequence 332. Registry purpose: packaging by type and returnable transport
assets tracked individually through their cycles. Registry record kind
standalone-mm is distinct from the research subject-kind enum. Entity is the
selected subject kind, with two explicitly discriminated entity record profiles.

- Packaging type: a stable definition with revisions, classifications, declared
  properties and intended-use limits. It does not acquire custody or rotations.
- Returnable asset instance: one persistent physical carrier linked to a type
  revision. Changing tag, load, custodian or owner does not itself create a new
  physical identity. Unknown type references remain unresolved.

These are separate records, not one mixed type-and-instance object or a pool
aggregate. Non-serialized inventory lots are outside this model. No claim is
made that packaging can only be single-use or that all reusable types already
have serialized instances. Proposed nested instance constraints remain a hold.

No matching relation-ledger row, parent, containment or alignment is declared
in the frozen registry. The candidate physical-item alignment and optional
handling-unit and logistics references were checked against the registry names.
They are local research proposals, not edits to the registry. External pool,
party, location, contract, maintenance and waste masters retain their authority.

No legacy_alias or existing_spec_ref exists, so no legacy world specification
is a successor input for this model. The 2026-10-06 supplement is unreviewed and
states that no new sources were read. It is never an admitted primary source.
The result corrects these leads:

- GRAI is an optional scheme alignment with an optional serial component; it
  cannot be required for every tracked asset or treated as always serialized.
- The packed goods identifier is not automatically the packaging type key.
- Custody, ownership, pool membership and record stewardship are distinct;
  title need not remain with one pool operator throughout an open-loop system.
- Scan counts, rotation counts, cleanliness and release decisions are distinct.
- Return, repair, retirement, physical disposal and record erasure are distinct.
- Material, load, food-contact and reuse claims require scoped evidence; no
  unverified ISO conformance or dangerous-goods operating procedure is added.

The six proposed local functions only change or derive model evidence. They
do not carry out logistics, maintenance, title transfer, charges, release or
disposal. Policy-only handling applies to hazardous or controlled contexts.
