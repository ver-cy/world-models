# Frozen boundary design

Exactly WM-OBJ-021, sequence 340, is authorized. Only this run folder and its
publication folder may be written. The model is a handling-unit load entity,
with physical aggregation and record identity distinguished. A reusable
container or pallet master survives outside the load record. Empty equipment
belongs to WM-OBJ-009; an empty asset carried as cargo can be referenced as
content of a separately identified handling unit.

Item instances are referenced contents, not owned records. Shipment membership
is not physical aggregation. Local unit assertions point to externally owned
event, party, place, safety and evidence records. Operational control, legal
release, inventory adjustment and hazardous procedures remain outside scope.

The generated candidate has six concerns: identity, contents, physical
properties, location/custody, condition, and continuity. Each finding uses an
evidence artifact with stable identity. Functions are proposed local record
operations with authority, evidence, revision and refusal requirements.

All registry relationships were checked against every structural node and
function during design. The equipment parent requires qualification rather
than automatic inheritance; the synthesis plan must preserve that decision.
