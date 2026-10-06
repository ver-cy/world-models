# Frozen boundary proposal

WM-MAT-004, queue sequence 319, denotes one persistent material lot entity.
The registry value standalone-mm classifies the record plane, not the semantic
entry kind. There is no legacy alias, existing specification or matching known
relation in the inspected registry and relation ledger. Proposed neighbor links
are optional profile bindings and do not alter those shared inputs.

Lot identity survives record correction, shipment and ordinary container change.
New material identity after transformation needs an evidenced profile decision.
Original supplier lots, receiving lots and production lots can differ. The model
must not infer equivalence from a shared code, location or production interval.
Physical uniformity and safe use remain assessed claims, not identity axioms.

Material definition, samples, laboratory tests, observations, containers,
production events, custody and decisions retain independent masters. This lot
model owns its evidence links and qualified assertions only. The hierarchy is
format-neutral; proposed functions are local record operations, not physical
operations, laboratory procedures or release/recall execution.

Adversarial fixture requirements for future implementation: colliding lot codes;
continuous-production cutover; partial consumption; mixed-lot pallet; repacking
without relotting; new lot after blend; return with custody gap; quantity basis
mismatch; invalid sample; corrected result after release; concurrent hold and
release; date-only expiry; retest without expiry extension; incomplete trace;
lawful payload deletion under retained minimal tombstone. These are acceptance
requirements, not a claim that an instance engine has been implemented or tested.
