# WM-ACT-010 boundary and legacy reconciliation

Sequence 232, Production Run, registry vr.wm-act-010. Registry kind
standalone-mm describes the catalogue plane. The proposed semantic kind is
event: one execution occurrence, whose description can survive its end.
Representing future intent does not assert that an occurrence exists or started.

The registry row carries legacy_alias K8 and references
models/activity-work/K8-production-and-manufacturing.md. No exact WM-ACT-010
edge was found in the relationship ledger. Composition links are therefore
explicit, optional candidate bindings. They do not silently establish inherited
contracts or mandatory runtime dependencies. The broad Work Order neighbour
has a maintenance-focused registry purpose and is not forced into a production
order binding.

Legacy definition-side product specification, bill of materials and routing
masters are replaced by selected, versioned references. Execution-side run
actuals, consumption and output evidence are retained within the run boundary.
Lot identity, lot status and recall remain externally mastered. Yield becomes
a metric with an explicit denominator, unit basis and scope. Quality is linked
evidence and disposition, not a run-owned release mechanism. Legacy wildcard
imports and the conformance claim are not inherited. Recipe licensing,
statistical submission and a whole-factory dashboard are outside local run
functions. Generic act alignment is a proposal; a run can have several steps.

The 2026-10-06 card supplement was read as an untrusted lead and not edited.
Its provider attribution does not count as a research pass. Key dispositions:

- A mandatory one-order, one-specification, one-routing cardinality is rejected.
  SRC-001 permits work-master alternatives. Actual selected revisions and
  effective segments must be explicit without enforcing universal singularity.
- Mandatory output for recognition is rejected. SRC-002 and SRC-003 distinguish
  ongoing reporting and results; this draft permits aborted or unknown output.
- Exact lot allocation and a universal genealogy tree are rejected. SRC-004
  supports possible contribution, including multiple linked transformation
  reports. A quantitative allocation needs additional evidence.
- Yield as a universal good-output/input ratio is rejected. SRC-003 and SRC-008
  support reporting and measurement distinctions; the adopter supplies a valid
  metric definition, compatible units and a meaningful denominator.
- Silent changes to evidence are disallowed, but an absolute prohibition on
  correction is rejected. Attributable supersession preserves both correction
  and source history under the retention policy.
- Release, quarantine and recall are policy-governed external decisions.
  Neither a passing result nor production completion grants action authority.
- All model operations are proposed local record operations. No machine
  control, industrial process parameters or hazardous operational recipe is
  specified. Specialist restrictions remain policy-level references.

OPC UA Machinery uses run for a completed execution or subset. The broader
local event boundary is deliberate and visible: ongoing or failed occurrences
need a qualified mapping, while planned-only records remain intent. Structural
validation does not establish that this extension conforms to that standard.
