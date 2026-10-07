# WM-EAR-010 boundary and acceptance design

Queue sequence 394. Entry kind: aggregate. The instance is a bounded,
versioned marine state assessment. Its membership consists of marine
assertions and their evidence references; the water body, observation master,
station, organism occurrence and source product retain separate identities.

Required candidate answer groups apply when a finding is instantiated.
Hydrographic, chemical, biological, wave and other variable families are
profile-selectable. No universal set of measured variables is implied.
Model-estimate fields are required only when imported model estimates exist;
summary and baseline groups apply to corresponding derived assertions.
Operational schemas must encode these conditions before production use.

The six proposed operations create or qualify local records. They do not
control sensors, run QC engines, solve ocean physics, issue warnings or
grant navigation authority. All candidate relationships preserve target-owned
lifecycles. No legacy reconciliation is needed because legacy_alias is empty.

## Acceptance cases for future instance schemas

These are design cases, not executed scientific or conformance tests:

| Case | Required behavior |
| --- | --- |
| Two instruments at equal coordinates and time | Keep source identities separate; any merge requires explicit evidence and a rule. |
| Pressure supplied where depth is expected | Preserve original quantity; refuse silent relabelling or unverified conversion. |
| Practical versus Absolute Salinity | Distinguish quantity definitions and retain derivation inputs and algorithm release. |
| Native 360-day model calendar | Retain native axis; refuse invented RFC 3339 instants. |
| QC pass without numerical error | Preserve quality status and unknown uncertainty independently. |
| Same flag code from different schemes | Keep scheme/version and meanings; no numeric-only translation. |
| Delayed correction to a raw observation | Preserve source revisions, adjusted field selection and dependent product impact. |
| Two forecast runs for the same valid time | Keep run, issue/initialization and valid time identities separate. |
| Forecast fills an observation gap | Label model origin; do not increase measured observation coverage. |
| Unmeasured chemistry or no occurrence record | Record absent evidence rather than zero concentration or organism absence. |
| Biological proxy with no calibration evidence | Keep proxy label and uncertainty; do not infer biomass or ecological status. |
| Restricted source in public summary | Apply recipient policy and declare loss from redaction or aggregation. |
| Source payload disposal | Apply retention/hold policy and preserve only lawful minimal continuity metadata. |

The research validator checks the research contract. It does not execute these
cases or prove that a production schema enforces them. Nested schemas,
conditional requiredness, mapping fixtures and scientific calibration remain
publication holds.
