"""Serialize the completed local no-tools assessment and validate its plan."""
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

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read('audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']

decisions=[
    ('Root kind','accepted','The subject is an identified, versioned entrustment connecting a principal, delegate and work context. Relationship is defensible even though its evidence has entity identifiers; it is neither the agent nor one execution event.'),
    ('Registry parent','qualified','The registry standalone-mm value is a record-plane classification. Parent WM-AI-002 supplies context, not subtype inheritance. The draft explicitly references the delegate master and retains agent lifecycle outside the boundary.'),
    ('Principal, issuer and delegate','accepted','Identity, issuing authority, acceptance and accountability are separate assertions. Missing or disputed authority remains visible and blocks reliance under the proposed adoption policy.'),
    ('Objective and permissions','separated','An entrusted goal does not authorize every means of achieving it. Explicit action-resource pairs, exclusions and audience limits constrain the objective; unknown scope is not unrestricted.'),
    ('Cartesian permission widening','rejected','The scope finding preserves pairs and asks for mapping loss evidence. An array projection cannot silently create new combinations of actions, resources and recipients.'),
    ('Budget and oversight','accepted as proposed profile rules','Units, aggregation windows, shared ceilings, prerequisite duties and review bindings are questions for adoption. Reservation, enforcement and reviewer decisions remain external. Silence is not approval.'),
    ('Subdelegation','qualified','Child mandates are separate relationships with explicit permission and externally reviewed attenuation. The model does not infer child rights from copied task context, actor history or an unverified parent reference.'),
    ('Credentials and history','separated','Current actor, principal, grant reference and historical actors are distinguished. A technical token or handoff cannot substitute for mandate evidence or widen the mandate. No bearer secrets belong in these records.'),
    ('Validity and withdrawal','accepted with propagation uncertainty','Asserted state and effective times are distinct from observation time and downstream enforcement. Recording a withdrawal cannot cancel runs, revoke tokens or reverse effects; missing acknowledgements remain unknown.'),
    ('Local functions','accepted as proposed only','All six functions manage or inspect local records with role and revision conditions. They issue no operational authority and implement no runtime evaluator, budget engine, revocation service or execution control.'),
    ('Evidence, privacy and retention','accepted with profile dependency','Attribution and integrity do not prove truth. Recipient restrictions, scoped erasure, retention holds and minimal lawful tombstones govern evidence without requiring indefinite personal-data preservation.'),
    ('Candidate bindings and instance schema','deferred','Optional composition flags describe research-level candidate bindings, not optional identity for an operational mandate. Required instance bindings must be resolved by an adopting profile. Candidate object groups and illustrative states are not executable schemas.'),
    ('Source strength and design inference','limited','The evidence covers selected official web-service text, with only the NIST SP 800-162 abstract reviewed. The hierarchy and local rules are declared design inferences. Full text, current errata and profile mappings are not certified.'),
    ('External review','waived and held','No Claude or Grok result was attempted or admitted. This separate frozen semantic phase is local Codex self-audit, not independent external review; confidence cannot be high.'),
]
plan={
    'base_provider':'codex','confidence':'medium',
    'coverage_claim':'Source-grounded proposed structure for one bounded, versioned agent delegation relationship. A separate frozen no-tools local self-audit found no critical conflicts. Independent review, source/version verification, qualified adoption profiles and executable conformance remain open; this is a noncanonical reviewable draft, not an authorization engine or legal instrument.',
    'boundary_decision':{'entry_kind':'relationship','status':'accepted','rationale':'The root is an identified entrustment between principal and delegate for a bounded work context, with revisions and authority evidence. The registry standalone-mm value describes the record plane. Parent WM-AI-002 is reconciled as a contextual reference, not inheritance; agents, credentials, runs, handoffs and enforcement remain separately mastered.'},
    'add_findings':[],'add_functions':[],'merge_service_layers':True,
    'decisions':[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],
    'critical_conflicts':[],
    'publication_holds':[
        'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent second-provider review.',
        'Live source, version and errata verification remains incomplete. Selected web-service text was reviewed for eight official URLs, including only the SP 800-162 abstract. Direct HTTP checks were not attempted under the owner-reported sandbox restriction; all statuses are unmeasured, with zero measured HTTP 200 responses. The coordinator checker is prepared.',
        'Qualified adoption-profile review is required for authority, consent, jurisdiction, sector, safety, privacy, retention, budget semantics, oversight and exception handling before operational use. No legal effect or universal authorization semantics is certified.',
        'Nested instance schemas, pinned neighbor and trust bindings, vocabulary and unit profiles, loss-tested mappings and executable adversarial conformance fixtures remain incomplete. Runtime evaluation, enforcement, shared-budget control and revocation propagation require external implementations.'
    ],
    'deferred_research':[
        'Restore independent external review and verify official versions, errata and claim support before canonical promotion.',
        'Develop an adopting profile with qualified authority and sector review, concrete instance schemas and pinned trust and neighbor bindings.',
        'Test ambiguous scope, unintended permission combinations, stale status, conflicting revisions, shared ceilings, child widening, parent withdrawal and delayed enforcement with external implementations.'
    ]
}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo=f'''# Separate local no-tools adversarial audit

- Model: WM-AI-015, queue sequence 92
- Auditor: Codex local self-audit; not independent external review
- Frozen result SHA-256: {freeze['sha256']['codex.result.json']}
- Frozen evidence pack SHA-256: {freeze['sha256']['audit-evidence-pack.json']}
- Mode: separate semantic assessment after freeze; no tools, browsing, commands,
  file reads or new facts during assessment. Serialization and schema checks
  occurred after the assessment.
- Outcome: reviewable draft accepted, zero critical conflicts, medium confidence

The assessment considered all 12 findings, 48 questions, six proposed functions,
nine candidate composition or alignment links and eight service sections.
The root is the delegation relationship, not its document, the agent, a token
or a task execution. Stable identity and revisions do not require entity as
the subject kind. The registry parent is context and cannot establish subtype
inheritance. No legacy specification or supplement was available for admission.

The main authority challenge was an authentic actor or valid credential being
mistaken for permission to achieve an objective by any means. The draft retains
separate identity, issuer basis, acceptance, action-resource pairs, conditions
and review evidence. Prohibitions and unknowns cannot disappear in projection.
Historical actors cannot become additional authority. A task handoff or prompt
cannot amend mandate scope or grant permission to subdelegate.

The strongest lifecycle challenge was withdrawal during ongoing work. Local
recording cannot prove that child mandates, credentials, cached decisions or
running actions have stopped. The draft explicitly preserves propagation
unknowns, external stopping responsibility and the distinction between prior
effects and future reliance. No function performs operational revocation.

The audit also challenged shared budgets, missing units, conflicting revisions,
unavailable reviewers, lost mapping semantics and unjustified retention. These
are represented by proposed policy questions and external evidence references.
The record operations have authority and revision preconditions; they do not
silently become policy evaluators or legal decisions. Personal payload erasure
and limited lawful continuity qualify historical preservation.

Candidate data groups, illustrative states and reference flags are not an
executable instance contract. Required adoption bindings, profiles and tests
remain a hold. The NIST abstract has a narrower evidence surface than a full
publication reading. All eight direct HTTP statuses remain unmeasured, not
failed or verified. No source access or independent provider agreement is
invented. The plan records 14 dispositions, four substantive holds and three
deferred research items; synthesis may append the standard waiver reminder.
'''
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',{
    'contract_version':'1.0.0','model_id':'WM-AI-015','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],
    'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,
    'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,
    'method':'Local no-tools semantic assessment followed by serialization and validation with PLAN_SCHEMA from tools/adjudicate_model_research.py. The external-provider-launching CLI was not invoked under the owner override.'
})
print('Frozen evidence intact; local audit plan valid against repository PLAN_SCHEMA.')
