"""Serialize the completed no-tools assessment and validate repository PLAN_SCHEMA."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, f'Frozen evidence changed: {name}'
decisions=[
('Pattern boundary','accepted','The root describes a reusable evaluation arrangement. An attempt is a recorded occurrence within it; request, result and enforcement stages do not require reclassifying the model as a single event.'),
('Policy parent','qualified','The registry parent identifies the policy subject. Referencing pinned rules is necessary, but neither conceptual parentage nor required composition imports rule authoring or approval authority.'),
('Incoming disclosure relationship','reconciled','The ledger assigns concrete evaluation and enforcement execution semantics here. The execution finding and recording function preserve this ownership while the bound executor supplies resource-specific implementation. The supplement exclusion is not admitted.'),
('Request and attribute trust','accepted','The draft distinguishes master attempt identity, retry correlation, typed assertions, observed times and issuer evidence. Untrusted or missing values stay visible rather than becoming defaults that authorize action.'),
('Native decision mappings','accepted with loss reporting','Four-valued XACML results, AuthZEN booleans, evaluation failure and transport status are distinct. The draft does not infer a missing native result from a boolean or claim an invertible mapping.'),
('Combining and explanation','qualified','The binding records profile-specific combining configuration, while explanation records only evidenced steps and labels unavailable, inferred or redacted traces. Short-circuiting cannot silently become a complete explanation.'),
('Obligations and enforcement','accepted','Returned obligations, optional advice and ODRL duties are classified by profile. Fulfillment and action success require their own evidence. The local deny-on-unknown gate is an adopting rule, not universal XACML semantics.'),
('Enforcement races and failures','accepted with deployment hold','The readiness check binds decision, executor, current context and obligations. Lost receipts remain unknown and repeated dispatch is correlated. Transactional guarantees and actual actuator safety are not delivered by these proposed fields.'),
('Replay and current authority','qualified','Replay creates a separate non-enforcing attempt and cannot turn historical permission into current authority. Missing or disposed evidence and nondeterminism explicitly limit reproducibility.'),
('Evidence retention and correction','accepted','Versioned correction preserves historical meaning while lawful payload disposal can remove replay inputs. Neither indefinite personal-data retention nor deletion of a record is treated as permission to erase legal effects or reverse actions.'),
('Properties and recognition','accepted','Nonphysical mode, state, versions, validity and latency remain meaningful properties. Physical dimensions are inapplicable; response correlation does not itself prove that the policy or execution was correct.'),
('Operation authority','limited to design proposals','All seven functions state preconditions and effects and are marked unimplemented. Readiness assessment and execution recording do not dispatch actions, issue human approvals or grant override authority.'),
('Source scope and profile acceptance','held','The evidence includes official source text and two NIST overview readings. No direct HTTP status was measured. Nested schemas, runtime mappings, latest versions, sector rules and independent external review remain explicit holds.'),
('Waived providers','not admitted','No Claude or Grok pass was attempted or admitted. This separate local self-audit uses the frozen Codex material only and must not be described as independent external review.')]
holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent second-provider review.',
'Live source and version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox block; no HTTP status was measured. Web-tool readings are documented in source-review.md. Latest revisions, errata and licenses remain to be checked; NIST support is limited to official overviews.',
'Qualified adoption review must establish jurisdiction, sector, high-impact decision safeguards, exception authority, retention, disclosure and enforcement failure profiles before operational use. No universal legal or security compliance is claimed.',
'Executable nested instance schemas, pinned neighbor bindings, XACML/AuthZEN/ODRL mappings, distributed execution guarantees and adversarial acceptance fixtures remain incomplete. Seven proposed functions are not a delivered runtime or conformance certification.'
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Reviewable source-grounded pattern for machine-policy evaluation and distinct enforcement evidence. Structural validation does not establish runtime conformance, universal coverage or independent external review; source, adoption and implementation holds remain visible.',boundary_decision=dict(entry_kind='pattern',status='accepted',rationale='The registry pattern kind is consistent with a repeatable arrangement of request, policy, evaluator, result and enforcement roles. Individual attempts are recorded occurrences within that pattern. The incoming disclosure relation keeps concrete evaluation and enforcement semantics here without importing policy authoring or resource-specific actuator implementation.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before any canonical or publishable-draft promotion.','Verify source revisions, errata, licenses and qualified jurisdiction/sector applicability for the adopting profile.','Develop executable nested schemas and loss-aware adapters with fixtures for missing context, batch failures, unfulfilled duties, stale permits, tenant crossing, replay isolation and duplicate enforcement.','Specify continuous authorization, revocation and distributed execution guarantees in dedicated adoption profiles.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write(HERE/'synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-XCT-038, sequence 219
- Auditor: Codex local self-audit, not an independent provider
- Input: frozen complete research result, comparison, registry/relations and source review
- Result SHA-256: RESULT_HASH
- Evidence pack SHA-256: PACK_HASH
- Mode: separate semantic assessment after freeze, with no tool calls, browsing,
  file reads or new facts during that assessment; subsequent serialization is separate
- Outcome: reviewable draft, zero critical conflicts

The assessment examined all 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts, 7 proposed functions, composition links and all eight service
sections. It challenged pattern versus event identity, policy parentage and the
incoming disclosure relation before considering functional completeness.

The strongest boundary issue is the supplement's exclusion of enforcement.
The admitted draft resolves it explicitly: this pattern owns the concrete
enforcement attempt and state/receipt semantics, while a bound executor supplies
resource-specific implementation. This neither copies disclosure definitions
nor promotes a Permit response into executed action.

Native decisions and mapping losses remain visible. Missing results, transport
failure, unevaluated batch items, obligations and advice are not conflated.
Unknown execution and stale permits block the proposed local gate; external
profiles are not falsely described as uniformly deny-biased. Explanations and
replay claims remain limited to available evidence.

Record history is compatible with qualified lawful deletion, with replay marked
unavailable if inputs are disposed. Authority and retention rules use adopting
roles. Physical measurements are unnecessary, but duration, status and version
properties remain relevant. All proposed operations have bounded effects and do
not grant human approval or exception authority.

The research fields are not complete instance schemas. No runtime conformance,
transactional enforcement guarantee or independent source verification is proved.
Two sources were reviewed only at official overview level. Direct HTTP was not
attempted; zero measured successes is not eight failed responses. These limits
are holds, not unresolved contradictions preventing a reviewable local draft.

The plan records 14 concrete dispositions, four substantive holds and four
deferred research items. No additions from waived providers are permitted.
'''.replace('RESULT_HASH',freeze['sha256']['codex.result.json']).replace('PACK_HASH',freeze['sha256']['audit-evidence-pack.json'])
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write(HERE/'adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-XCT-038',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local no-tools semantic assessment, then serialization and PLAN_SCHEMA validation with tools/adjudicate_model_research.py helpers. The Claude-launching CLI was not invoked.'))
print('Frozen evidence unchanged; local audit plan conforms to repository PLAN_SCHEMA.')
