# Separate local no-tools adversarial audit

- Model: WM-MEM-010, sequence 208
- Auditor: Codex, local self-audit, not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: 4535fd5b1a0d41a72b98ccb2f01f35761984cf9dc721ed1f743a42562e5cbece
- Frozen evidence pack SHA-256: 6ee1c8ed4bdd014146831f9944c2e322bc167ca79fb54362210af2c34ceb1d03
- Method: separate semantic assessment after freeze, using the evidence already
  in context; no browsing, commands, file reads or other tools during assessment.
  Subsequent tool use only serializes and validates the resulting decisions.
- Outcome: reviewable draft, medium confidence, zero critical conflicts

The audit considered all 6 bundles, 12 layers, 12 findings, 48 questions,
36 candidate data elements, 12 artifacts, 6 proposed functions, 7 optional
composition links, all 8 service sections and the stated omissions.

The strongest boundary challenge was whether a policy is a pattern or a stable
entity. Its governed identity, effective revisions and owner approval support an
entity. Reusable rule content does not make a deletion event or an executor its
root. The registry standalone-mm value describes the record plane. The generic
retention parent is only candidate alignment, with no inherited implementation
or parent compatibility asserted. No legacy source or supplement was available.

Time decay is the least directly standardized area. It is explicitly marked as
a memory-specific design extension; the HTTP analogy supports separation of
freshness and storage, not a decay law. Parameter, evidence and unknown-state
questions prevent an arbitrary score from silently overriding hard expiry or
access constraints. Recall cannot automatically restart a capped lifetime.

Conflict handling does not establish a universal precedence of preservation
over erasure. Unknown authority stops automated destructive action, separately
restricts recall and requires bounded review and overdue escalation. This is a
research policy requirement, not proof that an unresolved deployment can retain
forever. Hold release requires schedule reassessment and does not grant access.

Suppression, retirement, redaction, deletion intent and sanitization assurance
remain distinct. PROV invalidation and a successful receipt cannot establish
all-copy deletion. Lineage identifies candidate impact, not deletion authority.
Shared derivatives and recipients have scoped obligations and unresolved states.
Restoration gates and revision checks address stale snapshots; partial results
and irreversible effects remain reportable when a later hold arrives.

Audit evidence has a separate purpose and retention schedule. Stable identifiers,
digests and preserved revision history cannot justify keeping erased payloads
or reversible sensitive hashes indefinitely. Policy retirement must not orphan
memory targets. Learned-weight unlearning and retroactive answer retraction are
expressly excluded, so the document cannot certify those outcomes.

All functions are unimplemented local interfaces with explicit preconditions
and limited effects. Optional candidate field groups are insufficient for
instance validation; runtime schemas, mappings and acceptance fixtures remain
adoption holds. Neighbor identity references are not validated runtime bindings.

Selected official text was available for all eight admitted sources, but direct
HTTP checks were unattempted and remain unmeasured. DPV 2.0 is an older community
report, and the later NIST 800-53 release was not assessed. Neither source currency
nor independent external review may be claimed. No new facts, findings or
functions are introduced by this audit.
