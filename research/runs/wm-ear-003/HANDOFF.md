# WM-EAR-003 local publication handoff

Queue sequence 376 only. Local package generation is complete at
`publications/wm-ear-003-soil/`, version `0.1.0-reviewable-draft`.
Repository schema and semantic validation are valid with zero critical conflicts.
Counts: 8 sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts
and 6 proposed local functions. See `local-package.validation.json` for checks.

Claude and Grok were skipped with zero attempts under the explicit owner override
and existing single-provider waiver. Codex performed source-grounded research,
then a separate no-tools self-audit of frozen evidence. The local audit is not
independent external review. The adjudication CLI that launches Claude was not
run; its PLAN_SCHEMA and compact_result helper were used locally, following the
completed WM-POL-017 example. Fifteen dispositions and no critical conflicts
are recorded. All four substantive holds remain visible; synthesis also adds
its standard waiver reminder.

The Soil root is a scoped evidence aggregate, with separate profiles, maps,
samples and observations. Legacy P10 and the unreviewed supplement were
reconciled as leads. The result rejects their universal sample/cardinality,
ownership, accreditation, threshold-confirmation and inherited conformance
assumptions. No current relation-ledger edges exist for WM-EAR-003; proposed
neighbor links are optional and require pinned implementation bindings.

Browser evidence and reading limits appear in `source-review.md`. Eight source
URLs were opened through the web tool at the documented level. The Soil Survey
Manual full PDF could not be retrieved because of the browser size limit;
its official landing page was inspected. Direct HTTP requests were not attempted
under the owner-reported sandbox block. Zero HTTP 200 responses were measured,
and no HTTP failure count is asserted. `check_sources.py` matches the example
checker exactly except for the model ID. The coordinator can run it outside the
sandbox; an HTTP success alone will not close substantive source verification.

Holds: independent review; source/version verification; jurisdiction and
scientific use-profile review; nested schemas, mappings and conformance.
The package is noncanonical. No runtime, legal or scientific certification is
claimed. `publication.json` uses the repository's local distribution lifecycle
label `published`; it does not establish deployment or remote availability.

Writes were limited to this run and its publication folder. No Git command,
shared-state update, registry/supplement edit, server access or deployment was
performed. `LOG-ROW.md` is the proposed single row for coordinator integration;
the coordinator owns shared status updates and commits.

Validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with `-B` to avoid bytecode writes, and the same read-only jsonschema dependency
copy used by WM-POL-017 via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency or repository tool was modified. Stop after this model.
