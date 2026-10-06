# WM-PER-006 local publication handoff

Sequence 261, Life Event / Civil Status, is complete through local publication
on 2026-10-06. Validation is valid with zero critical conflicts: 9 primary
sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6
proposed local functions. See `local-package.validation.json`.

Package: `publications/wm-per-006-life-event-civil-status/`, version 0.3.0.
It contains `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Research state is `reviewable-draft`, noncanonical. Local generation is complete;
the publication lifecycle field does not claim remote availability.

The adopted aggregate is one subject/profile-scoped civil-status dossier.
Occurrences, registration entries, status assertions and certificates retain
distinct identities and authority. The legacy B12 specification and unreviewed
supplement were read and reconciled, not treated as sources of truth. Rejected
assumptions include registration creating personhood, registration-only civil
effect, universal status computation, one-to-one entry links and automatic
identity retirement or public notification. See `source-review.md` and the 15
adjudication decisions.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research followed by a separately frozen no-tools semantic self-audit. This is
not an independent provider review. The repository adjudication plan schema and
helpers were used locally; its external-provider CLI was not invoked.

Open holds: independent review, live source/version verification, qualified
jurisdiction/legal profiles and executable conformance. Seven sources supplied
substantive browser content; two EUR-Lex references supplied indexed evidence
only. No direct HTTP requests were attempted under the owner-reported sandbox
restriction, and no HTTP statuses were measured. `check_sources.py` matches the
WM-POL-017 checker except for the model ID. The coordinator can run it outside
the sandbox; successful HTTP alone will not close substantive/version review.
If the coordinator overwrites `source-http-checks.json`, the historical audit
freeze will correctly continue to identify the original not-attempted report.
Do not describe that later check as evidence available to this audit.

All writes were confined to this run and its publication folder. Shared queue,
state, log, registry and supplements were not edited. No Git command or remote
operation was run. `LOG-ROW.md` is ready for coordinator bookkeeping. Exactly
this model was processed; no next-model work was started.

Repository tools used: `validate_model_research.py`, `compare_model_research.py`,
`adjudicate_model_research.py` helpers and PLAN_SCHEMA,
`synthesize_model_research.py`, `build_source_verification_queue.py` and
`publish_model_research.py`. Python bytecode writes were disabled.

Validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with the same existing dependency directory as WM-POL-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was changed.
