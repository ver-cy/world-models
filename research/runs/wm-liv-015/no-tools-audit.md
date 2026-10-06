# Separate local no-tools adversarial audit

- Model: WM-LIV-015, queue sequence 311
- Auditor: Codex local self-audit, not an independent provider
- Frozen result SHA-256: 2889c57e163c0ba7462e03b295cfcff4d090de4b4a197732436283fa8d868af3
- Frozen evidence pack SHA-256: ee2f519314bf05f2b65b85db77f4f28a3e782302431fc685ef8cc15e6e4f5c8b
- Input: audit-evidence-pack.json, with source review and registry context
- Method: separate semantic assessment after freeze, with no browsing,
  commands, file reads or other tools during that assessment; no new facts
- Outcome: acceptable as a reviewable draft; zero critical conflicts

The assessment examined the 12 findings, all 36 questions, six proposed
functions, nine composition links and all eight service sections against the
frozen scope. The central challenge was whether the model silently combines a
trait dictionary, organism and observation event. Its chosen entity is instead
the revisable assertion record. Concept, subject, event, result and revision
identities are separated. The registry parent does not justify inheritance,
and the empty relation ledger supplies no stricter composition requirement.

The conditional composition links do not make subject identity optional.
Subject binding is a core requirement; the relevant neighbor depends on the
subject kind. Sample, plot and population results retain their level. Pure
environmental observations are excluded even though the plant source can
represent them. This is a deliberate narrower adoption boundary.

The strongest semantic risks are absence inferred from missing data, prediction
disguised as measurement, false comparability after unit conversion, and a
correction mistaken for a repeated observation. The draft explicitly guards
each case. Onset and resolution require evidence and do not follow merely from
first or last recorded appearance. Partial dates and ages are not fabricated as
exact timestamps to satisfy artifact metadata conventions.

Questions about derived values, limitations and mappings elicit actual evidence
rather than asserting that a valid scientific conclusion already exists.
Genomic and disease links remain external interpretations. The six proposed
operations have local record effects and refusal conditions; they confer no
authority to diagnose, intervene, select, transmit or broaden access.

The data elements are candidate groups, not fully nested executable instance
schemas. The research validator cannot certify them for production. Specific
state constraints, adapters, vocabulary pins and round-trip fixtures are
therefore conformance holds. The evidence is weighted toward human clinical
and plant domains, so broader biological coverage is also a hold.

Privacy and disposition rules are explicitly local design safeguards with
external policy dependencies. Provenance history does not authorize indefinite
retention. Limited tombstones must themselves be lawful. Artifact identity is
stable across representations, but its digest does not establish scientific
adequacy or truth.

The source report says direct checks were not attempted. It would be false to
call them nine failed HTTP requests or nine measured successes. Browser content
review cannot remove the live-source and version hold. This is a local
self-audit only; skipped providers supplied no findings or agreement.

The synthesis plan records 14 concrete dispositions, four substantive holds
and four deferred research tasks. Confidence remains medium.
