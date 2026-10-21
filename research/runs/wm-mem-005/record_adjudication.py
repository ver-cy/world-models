"""Serialize completed local semantic audit and validate repository plan schema."""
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
def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
decisions=[
 ('Learned versus supplied','accepted','Acquisition evidence and restricted unknown states distinguish learned behavior from a supplied instruction or literal episode replay.'),
 ('Entity boundary','accepted','A persistent agent-scoped information record has stable identity across representation revisions; neither training event nor executable process is the root.'),
 ('Registry parent','qualified','Agent Skill / Instruction is candidate alignment, not automatic inheritance. The current registry purpose requires preserving acquired versus supplied behavior.'),
 ('Opaque behavior','accepted','The record permits opaque representations without inventing symbolic steps. P-PLAN is only an optional projection and no explanation completeness is claimed.'),
 ('Performance and transfer','qualified','Metrics, uncertainty, adverse evidence and context bind assessment claims. Training success, copying or structural validity cannot establish transferable competence.'),
 ('Authority and eligibility','separated','Local eligibility records external decisions. Unknown, revoked or contradictory authority blocks eligible status and runtime must check current policy again.'),
 ('External memory ownership','accepted','Formation, recall, consolidation, conflict, retention, access, trust, quarantine and context assembly remain referenced masters; candidate links need profile pins.'),
 ('Local functions','accepted as proposed','All six unimplemented functions mutate only local records or projections and return refusal on failed preconditions. None trains, evaluates or executes learned behavior.'),
 ('Deletion and history','qualified','Revision provenance remains subject to retention. Record deletion, copy disposal, influence removal and reversal of external effects are distinct claims.'),
 ('Source scope and licenses','limited','Selected readable source content supports bounded concepts. One learning example does not prove universal coverage; SHACL release, direct HTTP, version and licensing checks remain open.'),
 ('Instance and mapping conformance','deferred','Candidate object groups, concept links and local research validation are not nested instance schemas, runnable operations, behavior fixtures or conformance certification.'),
 ('Independent review','waived and held','Claude and Grok were skipped with zero attempts under the owner override. This separate local self-audit cannot be represented as independent provider agreement.')
]
plan={
 'base_provider':'codex','confidence':'medium',
 'coverage_claim':'Bounded source-grounded research for an agent-scoped acquired way of acting, reviewed in a separate local no-tools self-audit. This noncanonical reviewable draft does not establish executable conformance, universal learning coverage or operational safety.',
 'boundary_decision':{'entry_kind':'entity','status':'accepted','rationale':'One persistent agent-scoped learned-behavior information record survives changes in its representation and assessment. Learned origin is separately evidenced; supplied instruction, acquisition activity, runtime execution and generic memory masters remain outside the root boundary. Registry standalone-mm is a record-plane classification.'},
 'add_findings':[],'add_functions':[],'merge_service_layers':True,
 'decisions':[dict(concept=a,disposition=b,rationale=c) for a,b,c in decisions],
 'critical_conflicts':[],
 'publication_holds':[
  'Independent external review is absent. Claude and Grok were skipped with zero attempts under the owner-authorized single-provider waiver; the separate Codex self-audit is not independent review.',
  'Direct HTTP checks are pending outside the sandbox: zero attempts and zero measured HTTP 200 responses. Seven sources yielded selected readable web-service content, but exact versions, errata and full claim verification remain incomplete, including the SHACL release pin.',
  'Broader evidence across learning paradigms and agent types is incomplete. The primary learning example does not establish universal procedural-memory coverage, human neurological mechanisms or general transfer of competence.',
  'Adopting profiles must resolve policy authority, risk thresholds, privacy, retention, learning-evidence rights, source and representation licensing, including P-PLAN reuse terms, and any influence-removal claims.',
  'Nested instance schemas, pinned neighbor and representation bindings, executable operations, mappings and adversarial behavior fixtures remain incomplete. No runtime, policy enforcement or conformance certification is claimed.'
 ],
 'deferred_research':[
  'Run the coordinator HTTP checker and verify exact releases, errata, substantive claims and source licensing before lifting the source hold.',
  'Seek independent primary evidence across additional acquisition paradigms and test instruction-only, opaque, transferred, poisoned, stale and revoked cases.',
  'Develop nested instance schemas and loss-aware mappings, pin external authorities and test behavior-dependent acceptance without duplicating runtime engines.',
  'Restore independent external review before canonical or publishable-draft promotion.'
 ]}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
manifest={'contract_version':'1.0.0','model_id':'WM-MEM-005','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,'method':'Separate no-tools semantic self-audit followed by serialization and PLAN_SCHEMA validation from tools/adjudicate_model_research.py. Its external-provider CLI was not invoked.'}
write('adjudication-run.manifest.json',manifest)
print('Frozen evidence intact; completed local audit plan valid against repository adjudication schema.')
