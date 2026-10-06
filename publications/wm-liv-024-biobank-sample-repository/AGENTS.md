# Biobank / Sample Repository

- Name: Biobank / Sample Repository
- Catalogue ID: WM-LIV-024
- Registry ID: vr.wm-liv-024
- Type: Published Vercy entity
- Version: 0.1.0-reviewable-draft
- Specification: https://ver.cy/models/wm-liv-024-biobank-sample-repository/spec.yaml
- Storage type: format-independent; select a binding in the page constructor
- Interface: https://ver.cy/models/wm-liv-024-biobank-sample-repository/#template-builder
- Processes: https://ver.cy/processes/
- Model agent protocol: https://ver.cy/model-agent-protocol.md
- Research evidence: https://github.com/ver-cy/world-models/tree/feat/mega-model-registry/research/runs/wm-liv-024

Read this file first, then `spec.yaml`. Traverse Bundle to Layer to Finding to
Questions and Artifacts. The specification is published, while its research
assurance remains `reviewable-draft`. Do not claim canonical completeness
while `researchAdjudication.publicationHolds` is non-empty. Preserve source
references, master-system identity and access rules.

## Five-facet gate

Before creating or changing an instance, inspect the specification for explicit
coverage of: identity and class; direct properties; recognition and observation;
capabilities, behaviour and possible actions; context and evidence. Treat each
facet as required, optional, not applicable with a reason, or delegated through
a pinned model reference. Do not invent physical properties for abstract
objects. For physical measurements preserve units, tolerances, method,
conditions, observation time, uncertainty and provenance.

Keep capability, behaviour, state, transition, affordance, operation,
precondition, effect, reversibility, permission, constraint, hazard and failure
mode distinct. Resolve delegated child models and master systems instead of
copying their domains into this model.

## Agent lifecycle route

1. **Fill:** read the nearest owner and Dimension policies, resolve master
   identities, ask only for missing facts or authority, then record facts,
   hypotheses and unknowns distinctly with evidence and observation time.
2. **Extend:** propose a versioned extension when the published bundles and
   layers cannot express a required concept. Preserve stable IDs and namespace
   ownership; do not silently widen the model boundary.
3. **Edit:** validate authority, purpose, current version and concurrency before
   mutation. Preserve history and provenance. Treat access expansion, external
   writes and material side effects as confirmation-gated actions.
4. **Validate:** run schema, semantic, reference, permission, evidence and
   five-facet checks before and after a write. Report unresolved references,
   lossy projections, stale observations and publication holds.
5. **Retire:** deprecate and supersede through the declared lifecycle. Preserve
   immutable history and resolvable references. Require confirmation before
   deletion, destructive migration or irreversible external action.

Autonomous work is limited to policy-authorized reading, local population of
confirmed facts, validation, indexing and non-destructive maintenance. Propose
schema changes and new imports. Require confirmation for publication, broader
access, external writes, deletion and irreversible effects. Follow the model
agent protocol and the nearest local `AGENTS.md` whenever their rules are more
restrictive.

## Local package assurance

Generated locally as a noncanonical reviewable draft. The publication lifecycle
field records package generation; remote availability is not established.
Codex is the sole active provider. Claude and Grok were skipped with zero
attempts. The separate no-tools self-audit is not independent external review.

- Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not a second-provider review.
- Live source and version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox restriction: statuses and response hashes are unmeasured, with zero measured HTTP 200 responses. Selected web-tool content was reviewed for all eight admitted URLs. The coordinator checker is prepared; full ISO clauses, edition changes, licensing and current legal applicability remain unverified.
- Specialist adoption review must establish material, jurisdiction, consent, ethics, tissue/data rights, resource-access, transfer, safety and retention profiles. Community engagement, return of results and non-human subdomains need further coverage before operational use. No clinical, legal or biobanking compliance certification is claimed.
- Nested candidate answer schemas, conditional requirements, pinned external master bindings, MIABIS mappings, permissions enforcement and adversarial instance fixtures remain unimplemented. No function in this research package is an executable release, transport, handling or destruction operation.
- Independent external review was explicitly waived by the repository owner; this codex-only result remains a reviewable draft.
