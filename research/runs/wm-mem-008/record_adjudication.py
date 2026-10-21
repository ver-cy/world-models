"""Serialize the completed no-tools assessment and validate the local plan."""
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

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=json.loads((HERE/'audit-freeze.json').read_text(encoding='utf-8'))
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']

decisions=[
 ('Activity boundary and registry parent','accepted','One occurrence with duration, prospective declaration and observed outcomes is defensibly classified as event. The memory item parent is a reference candidate, not inheritance. Biological memory and training are explicitly excluded.'),
 ('run-identity','accepted','Run, request, retry and artifact identities remain distinct. A declaration does not assert that execution happened; absent times and no-op outcomes remain possible.'),
 ('input-snapshot','accepted','Exact item revisions, selection scope, exclusions and unavailable inputs are explicit. Representation digests support integrity without replacing item identity or current authorization.'),
 ('duplicate-basis','accepted with profile hold','Similarity, canonical-byte equality and reviewed equivalence are separated. Subject, time and permissions can defeat a merge. Numeric thresholds and false-merge evaluation must be supplied by an adopting profile.'),
 ('conflict-routing','accepted','Contrary assertions and external ruling references survive the proposal. The draft does not create a precedence engine or assume that recency or repetition establishes truth.'),
 ('summary-fidelity','accepted with evidence limit','Support mapping, omissions, qualifications and unsupported assertions are explicit. An unverified claim label is not approval as established fact. The profile must determine when any such proposal is usable.'),
 ('lineage-map','accepted','Input and output revisions, activity and agent attribution are distinct. Aliases require authority. A valid provenance graph or digest cannot certify factual correctness, and metadata remains restricted.'),
 ('approval-gate','accepted','Processing authority and output audience are separate decisions. Reading all inputs cannot silently widen output access; unknown permission blocks release. Embedded instructions remain untrusted data.'),
 ('application-receipts','accepted','External receipts, expected revisions and per-item outcomes ground observed effects. The result explicitly avoids claiming atomic transactions or safe retries solely from HTTP conditional semantics.'),
 ('retirement-disposition','accepted','Retirement, payload erasure and expiry of local evidence remain separate. External policy and store owners execute disposition; preservation of history cannot require indefinite personal-data retention.'),
 ('downstream-effects','accepted with residual-risk reporting','Dependent visibility and missing acknowledgments stay visible. An inaccessible dependency cannot be counted as globally forgotten or reconciled merely because the local record is complete.'),
 ('correction-recovery','accepted','Correction links a new authorized activity, preserves the earlier record only within retention rules, and refuses to promise recovery of erased payloads or unrestricted rollback.'),
 ('evaluation-evidence','deferred implementation','Purpose-specific metrics, denominators and edge cases are elicited. These are proposed requirements, not executed benchmarks. Optional candidate object fields do not establish an executable instance schema.'),
 ('Functions and service ownership','accepted as proposed only','All six functions record local declarations, proposals or evidence. They do not execute merges, create grants, adjudicate conflicts, delete source records or update indexes. All eight service sections preserve those boundaries.'),
 ('Source and provider assurance','limited','The frozen evidence contains selected readings of eight official sources and no measured direct HTTP status. General provenance and governance sources ground an authored proposal, not an existing consolidation standard. No waived-provider result exists.'),
]
plan=dict(
 base_provider='codex',confidence='medium',
 coverage_claim='Source-grounded proposed structure for one memory consolidation activity, reviewed in a separate local no-tools self-audit. Independent review, source verification, adoption profiles and executable conformance remain holds. This is a noncanonical reviewable draft, not an implemented memory engine.',
 boundary_decision=dict(entry_kind='event',status='accepted',rationale='The subject is one bounded consolidation activity occurrence, including its prospective declaration and observed outcomes. It may have duration. The local record does not own memory items, grants, policy, store execution or index lifecycle; the registry parent is reconciled as a reference candidate.'),
 add_findings=[],add_functions=[],merge_service_layers=True,
 decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],
 publication_holds=[
  'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not an independent second-provider review.',
  'Live source, version, errata and reuse-term verification remains incomplete. Selected text from eight official sources was read through the web service. Direct HTTP checks were not attempted under the owner-reported sandbox restriction: zero measured HTTP 200 responses, with statuses unmeasured. The DQV dated publication pin remains unresolved; NIST Privacy Framework 1.0 is a historical pinned edition, not a latest-version claim.',
  'Adopting profiles must pin neighbor versions, processing purpose, grants, retention and erasure authority, release review, atomicity and retry contracts. No universal duplicate threshold, precedence rule, summary acceptance score or jurisdiction-specific legal basis is established.',
  'Executable nested instance schemas, PROV-O and DQV mappings, store and index adapters, empirical quality evaluation and adversarial acceptance fixtures remain unimplemented. Research schema validation does not certify operational behavior, factual accuracy or compliance.'
 ],
 deferred_research=[
  'Run the prepared source checker outside the sandbox and verify cited editions, dated DQV pin, errata, applicability and reuse terms independently.',
  'Build nested schemas and pinned bindings with acceptance cases for context-sensitive duplicates, contradictory evidence, missing qualifications, permission conflicts, stale revisions, partial receipts and erased inputs.',
  'Evaluate false merges, unsupported summary claims, information loss and dependency reconciliation against purpose-specific datasets before operational use.',
  'Restore independent external review before considering any canonical or publishable-draft promotion.'
 ])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert plan['confidence']!='high' and not plan['add_findings'] and not plan['add_functions']
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-MEM-008, queue sequence 207
- Auditor: Codex local self-audit, not an independent provider
- Input: frozen audit-evidence-pack.json and the evidence already in context
- Mode: separate semantic assessment after freeze, with no browsing, commands, file reads or other tools during assessment; no new facts added
- Scope: all 12 findings, all 48 questions, 6 functions, candidate compositions, 8 service sections and declared omissions
- Outcome: accepted as a reviewable draft, zero critical conflicts

The strongest boundary challenge was whether consolidation is a reusable algorithm, a memory item or a bounded activity. The frozen result selects an occurrence and explicitly excludes algorithm implementation and source item lifecycle. Duration is compatible with this event interpretation. A planned declaration does not assert observed execution, and a retry keeps its own attempt identity. The registry standalone-mm field is not a subject-kind enum; its item parent is not silently ratified as inheritance.

For input and duplicate findings, identical bytes or high similarity can still describe different people, times or permissions. The draft already requires scoped equivalence evidence and preserves exclusions. It does not infer authority from a digest. Conflict routing keeps dissent and outside rulings without importing a generic precedence engine. Repeated derived claims cannot gain trust just through repetition.

For summaries and lineage, support links must preserve qualification and uncertainty. An explicitly unverified statement is not an established fact. The proposed profile still needs purpose-specific acceptance rules and empirical evaluation. New output identity, revision, alias authority and input contribution remain distinguishable; graph consistency is not truth certification.

For authorization and application, the questions separate input processing permission from release permission. A combined output cannot exceed contributing restrictions without an authorized release basis. Source instructions and quarantined content cannot become operational authority. Expected revisions and external receipts address stale and partial changes. A conditional HTTP request does not provide a multi-item transaction or idempotency guarantee, which the draft states explicitly.

For disposition, dependencies and correction, retirement does not imply payload erasure or disappearance from downstream surfaces. Offline dependencies remain unresolved. Retained lineage and tombstones are minimized and policy-bound; history preservation cannot justify indefinite personal-data retention. A correction is a new activity under current rights, and erased input cannot be promised recoverable.

All six proposed functions record local declarations, proposals or evidence and include refusal conditions. External masters retain store mutation, grants, conflict decisions, index updates and erasure. Candidate bindings are optional at the research level but must be pinned wherever an adopting operation uses them. No executable semantics or implemented engine is implied by research schema validity.

The proposed fields are deliberately incomplete instance-schema candidates. Exact DQV publication pinning, current source review, application profiles, mappings, runtime tests and independent external review remain holds. Eight web-service readings are not eight measured HTTP successes. Direct checks were unattempted, not observed to fail. No provider agreement or independent review can be claimed.

The plan records 15 dispositions, 4 hold areas and 4 deferred research items. The adversarial cases above are semantic thought experiments, not executed runtime tests. This script only serializes that completed assessment and checks its plan schema and input hashes.
'''
memo += '\nFrozen Codex result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-MEM-008',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='No-tools local semantic assessment followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py. Its external-provider CLI was not invoked under the owner override.'))
print('Frozen evidence intact; local audit plan valid against repository PLAN_SCHEMA.')
