# Separate local no-tools adversarial audit

- Model: WM-EAR-007, Air Quality, sequence 380
- Auditor: Codex, local self-audit; not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: ac9173da3a5a3dd22cbbe477ca21cdfd69331a8ac340d925ddee416b2a10f7c6
- Frozen evidence pack SHA-256: b2f0e4beb5c27aa6a5dd3fac69dd1f7a0aab39af8c90d5eeeaff64a76316dfd5
- Method: separate semantic assessment after the freeze; no tools, browsing,
  commands, file reads or new facts during that assessment. Subsequent tools
  serialize and validate its plan only.
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

All 12 findings, 48 questions, six functions, five composition links and eight
service sections were considered together. The strongest boundary objection is
that air quality is a physical condition rather than a record aggregate. The
frozen scope resolves this by representing one governed assessment of that
condition for a fixed support and interval. It does not turn a monitoring
station, region or atmosphere into an owned child. A new interval is a new
assessment in a series; revisions and alternative derivations remain explicit.

Station-pollutant-date identity can collide across methods and sources. The
result already demotes that tuple to a matching key and retains master identity,
namespace and revision. Optional station bindings also permit gridded results.
No legacy alias or strict relation-ledger edge needs reconciliation.

The audit challenged unit conversions, rolling versus calendar windows,
missing-as-zero, unknown timestamps, partial pollutant sets, estimated values
presented as measurements and a station result presented as personal exposure.
The existing questions and refusal rules preserve the needed distinctions.
Uncertainty and representativeness are elicited, but propagation algorithms and
acceptance criteria are not implemented and cannot be implied by validation.

Legal limits, health guidelines, index categories and official determinations
remain distinct. The frozen evidence supports a transition concern but does
not establish current national law. No numeric thresholds are embedded. A
recorded comparison remains analytical, while official decisions, warnings,
forecast execution and medical actions have external owners.

Local corrections preserve attribution without rewriting external masters.
Retention and lawful disposal qualify historical continuity. Access rules are
proposed adopting-policy controls, not alleged requirements of the cited
observation or provenance standards.

The object-valued candidate answer groups are not an executable instance
schema. Unpinned references and untested mappings are visible implementation
holds. Seven readable browser sources and one indexed legal source are not
eight live HTTP checks; no direct status has been measured. These limits do
not contradict the bounded reviewable research claim.

The plan records 12 concrete dispositions, four substantive publication holds
and four deferred research items. No waived-provider additions are admitted.
