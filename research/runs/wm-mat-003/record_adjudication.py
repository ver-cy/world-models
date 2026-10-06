"""Serialize completed no-tools assessment and validate the repository plan schema."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,sha in freeze['sha256'].items():
    assert digest(HERE/name)==sha, 'Frozen evidence changed: '+name

decisions=[
('Definition root','accepted','The root is a governed definition entity across revisions, not the physical portion described by chemical terminology. The scope explicitly declares this design choice; standalone-mm is a registry-plane category.'),
('Mixture and substance distinction','qualified','Counting constituent records alone cannot determine formulation identity. The classification questions retain convention, rationale and unresolved status, including the multi-constituent substance counterexample.'),
('Legacy and relationship authority','qualified','No registered legacy successor or ledger relations exist. The unreviewed supplement parent suggestion is not admitted as inheritance. Every added neighbor relationship is an optional proposed reference or alignment.'),
('Identity aliases and UFI','accepted','Master and revision identity remain separate from trade name, product code and regulatory aliases. UFI is scoped to cited EU guidance and is not required for every instance or treated as market authorization.'),
('Component and nested-mixture scope','accepted','Input roles and constituent claims remain distinct. Partial disclosure and unknown composition are preserved. Expansion requires pinned references and explicit cycle and double-count checks, with no claim that those checks are implemented.'),
('Quantity and closure semantics','accepted','The questions distinguish mass, amount and volume bases and target, declared, measured and estimated values. Feasibility, rounding and unknown remainders are diagnostics; automatic normalization and unsupported conversion are explicitly refused.'),
('Property targets and recognition','accepted','A target is not an observation or proof of batch conformity. Sample and method references, uncertainty, representativeness and conflicting identity evidence constrain recognition claims.'),
('Purpose and material behaviour','qualified','Intended capability, demonstrated performance and permission remain distinct. Stability claims are conditional and do not assign batch expiry. Pharmaceutical examples are not universal formulation requirements.'),
('Hazard and external authority','accepted','The record links assessments and reassessment triggers without owning classification algorithms, submission, enforcement or batch release. Missing or stale safety evidence is not interpreted as non-hazardous.'),
('Disclosure and retention','accepted','Projection omissions remain visible and withheld values are not zero. Role and purpose govern access; authorized records services own disposal, balancing retention holds against indefinite sensitive-payload preservation.'),
('Functions and physical effects','accepted as proposed only','The six local functions have authority and revision preconditions, refusal outputs and limited local effects. None manufactures material, executes tests, submits notifications or creates permission to use a formulation.'),
('Evidence strength and source verification','limited','Two full documents were retrieved and selected passages read; seven sources are supported only by official indexed excerpts. No direct HTTP request was attempted or status measured. Historical and undated sources cannot establish current version or legal applicability.'),
('Candidate schema and conformance','deferred','Optional object answer groups are research candidates, not executable instance schemas. Neighbor bindings, quantity algorithms, lossless exports and acceptance fixtures remain unimplemented and must not be marketed as certified conformance.'),
('Independent review and completeness','waived and held','This is a separate local Codex semantic self-audit without tools or new facts during assessment, not a second provider. Claude and Grok are skipped and no external consensus or canonical completeness is claimed.'),
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed context for one governed mixture or formulation definition, with immutable revisions and separately mastered physical realizations and assessments. A separate frozen no-tools Codex self-audit found no critical semantic conflict. Indexed source limits, independent review, specialist adoption profiles and executable conformance remain explicit holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale=decisions[0][2]),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent second-provider review.',
'Source and version verification remains incomplete: two full documents retrieved with selected passages reviewed and seven sources reviewed only through official indexed excerpts. Direct HTTP was not attempted under the owner-reported sandbox restriction; zero response statuses were measured. The coordinator must run check_sources.py and separately verify substantive support and edition pins.',
'Chemical identity conventions, sector-specific quality criteria, hazard and UFI applicability, confidentiality, retention and lawful use require qualified adoption-profile review. EU chemical and pharmaceutical examples do not establish universal requirements or authorize operational use.',
'Nested instance schemas, mandatory conditional fields, pinned neighbor bindings, composition-feasibility algorithms, current PCN mappings, PROV-O mappings and executable acceptance fixtures remain incomplete. No regulatory or runtime conformance is certified.'
],deferred_research=[
'Retrieve full authoritative texts, verify current editions and applicability, and independently review every admitted claim and mapping.',
'Define specialist profiles for omitted material classes and sectors, including reactive and variable-composition boundaries, without operational dangerous-mixture content.',
'Build instance schemas and adversarial fixtures for incompatible bases, infeasible ranges, unknown remainders, nesting cycles, dual-count expansion, stale safety evidence and redacted exports.',
'Restore independent second-provider review before canonical or publishable-draft promotion.'
])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-MAT-003, queue sequence 318
- Auditor: Codex local self-audit, not an independent provider
- Mode: separate semantic assessment after the evidence freeze; no browsing, commands, file reads or other tools during that assessment; no new facts added
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment considered all 14 findings, 42 questions, 6 proposed local functions, 10 candidate composition links and all eight service layers. It challenged the root against the physical meaning of mixture. A persistent definition entity is defensible because the scope expressly separates physical realizations, samples, test execution and hazard masters. Descriptive unknown mixtures remain possible without fabricated ingredient identity or purpose.

The strongest numerical challenge is that a plausible list of ingredient ranges need not define a feasible composition. The draft asks for common bases, interval feasibility and remainders and forbids silent normalization; it does not pretend that these algorithms already exist. Nested expansion must not count both a supplier mixture and its constituents, and withheld information must not become zero. No revision may silently acquire a new substance identity or unreviewed substitution.

Targets, measurements, predictions and observed behaviour remain distinct. The referenced sample and method evidence does not prove every batch or justify a timeless material property. Intended capability and local review status do not confer use permission. Hazard reassessment and notification remain external, with stale or absent evidence exposed.

Confidential views retain loss reports and scope. Retention and minimal tombstones do not justify indefinite sensitive payload storage. Artifact hashes preserve byte integrity only, and identity priority starts with the authoritative master system. All functions have local effects and refusal conditions and remain unimplemented proposals.

Source adequacy is limited. Seven sources are official indexed excerpts and two complete documents were retrieved with selected passages reviewed. This does not satisfy full current-source verification. No direct HTTP request was attempted; zero measured statuses is not a claim that any source returned a failure response. Historical PCN and undated guidance do not establish current law or conformity. These are explicit review holds, not hidden assurances.

The optional candidate object fields, unpinned neighbor bindings and unimplemented mappings are insufficient for operational instance validation. They are admitted as research questions and deferred implementation work. The plan records 14 concrete dispositions, four substantive hold categories and four deferred research items. No additions from waived providers are permitted.
'''
memo+='\nFrozen result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-MAT-003',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Local no-tools semantic assessment followed by serialization and PLAN_SCHEMA validation with tools/adjudicate_model_research.py. Its Claude-launching CLI was not invoked.'))
print('Frozen evidence intact; local plan valid against repository adjudication schema.')
