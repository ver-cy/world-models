"""Serialize the completed no-tools assessment and validate repository plan schema."""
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

def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name

decisions=[
 ('Aggregate boundary','accepted','A bounded sport context groups distinct sporting records while preserving child master identities. The registry standalone-mm value describes its record plane, not a subject kind. A single event or global sport entity would lose the stated recreation and programme scope.'),
 ('Legacy and supplement authority','rejected as normative','Both inputs are reconciled explicitly and hashed. Their inherited conformance, wildcard imports, season requirement and single-result cardinality are not admitted.'),
 ('Competition and informal participation','accepted','Optional parent relationships permit standalone meets and recreation-only contexts. Informal activity requires no federation identifier, sanctioned season or competitive outcome.'),
 ('Person, team and organization boundaries','accepted','Entries and roster intervals are sport-specific links. A bib cannot merge persons, and a team entry need not be a legal organization. External person and organization masters remain separate.'),
 ('Eligibility and classification','qualified','The finding asks for competent decisions, applicability and minimum disclosure. It cannot infer diagnosis, determine a sport class or admit a participant. Full classification rules remain a profile dependency.'),
 ('Time and fixture state','accepted','Planned, actual and observed time are distinct. Unknown time precision is preserved. Completion, abandonment and cancellation do not manufacture a numerical score or final result.'),
 ('Observed performance and official outcome','separated','Observation questions retain value, scale, method, conditions and uncertainty. Result questions additionally require authority, review state and revision evidence. A measurement or ingestion event is not certification.'),
 ('Standings and record recognition','qualified','Snapshot lineage and record recognition require separate inputs and authorities. No universal tie-break, record threshold or result-to-record automation is asserted; athletics is an explicitly limited example.'),
 ('Integrity and appeal effects','accepted with scope','Reports, external decisions, appeals and stays have different meanings. Only scoped effect references are stored; no local investigation, misconduct adjudication or automatic sanction is authorized.'),
 ('Recreation and provision evidence','accepted with limits','The model permits aggregate participation and distinguishes attendance from enrollment or health benefit. Inclusion, safeguarding and sustainability are assurance references, not certification or hazardous procedures.'),
 ('Disclosure and retention','accepted with profile dependency','Publication authority, rights and field scope remain explicit. Identifiable history is subject to lawful disposal, while minimum tombstones require justification. The frozen text does not universalize elite disclosure or consent-only rules.'),
 ('Local functions and service layers','accepted as proposed','All six functions have explicit evidence, authority and concurrency preconditions and refusal outputs. They produce local drafts or reports. All eight service sections preserve boundaries, scoped access and external deletion execution.'),
 ('Source quality and current versions','limited','Seven admitted URLs had substantive browser text, one had indexed official excerpts only. No direct HTTP check was attempted. Selected source support does not establish full document review, latest rule consolidation or current legal applicability.'),
 ('Candidate schemas and independent review','deferred','Optional candidate object groups are not executable instance schemas, and conceptual mappings are not conformance. The separate Codex self-audit cannot replace absent independent external review. These are visible holds, not internal contradictions.')
]
plan={
 'base_provider':'codex','confidence':'medium',
 'coverage_claim':'Source-grounded, bounded reviewable draft for a sport context encompassing organized competition and informal recreation. The structure and local operations are proposed design inferences. Independent review, source/version applicability and executable profile conformance remain incomplete; no universal or canonical completeness is claimed.',
 'boundary_decision':{'entry_kind':'aggregate','status':'accepted','rationale':'The root is an accountable bounded sport context grouping separately identified disciplines, competition programmes, participation assertions and sporting outcomes. It can include recreation without a season or federation. External person, organization, venue and case masters remain separate. The registry standalone-mm value is a record-plane label, not a subject-kind enum.'},
 'add_findings':[],'add_functions':[],'merge_service_layers':True,
 'decisions':[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],
 'critical_conflicts':[],
 'publication_holds':[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; this separate local Codex no-tools self-audit is not a second-provider review.',
 'Source and live version verification remains incomplete. Direct HTTP requests were not attempted under the owner-reported sandbox restriction, so no response status was measured. Seven admitted URLs yielded substantive browser text; athletics relied on indexed official excerpts and full PDF retrieval failed. Applicable amendments and source licenses require verification.',
 'Sport, jurisdiction, participant-category, safeguarding, classification, integrity, privacy, retention and disclosure profiles require qualified review before operational use. Regional policy and federation examples are not universal rules.',
 'Nested instance schemas, current registry dependency pins, executable scoring/profile constraints, SportsML and public vocabulary mappings, and adversarial conformance fixtures remain incomplete. No runtime, medical, legal or sporting certification is claimed.'
 ],
 'deferred_research':[
 'Retrieve and pin complete applicable rules, amendments and source rights, including athletics and classification texts; run the coordinator HTTP checker and assess content separately from status.',
 'Resolve legacy neighbor references to current registry versions and implement nested instance schemas with sport-specific scoring, status, eligibility-reference and disclosure constraints.',
 'Test informal recreation, standalone meets, postponed fixtures, substituted rosters, revised results, stayed decisions, stale standings, unratified records and lawful disposal across profiles.',
 'Restore independent external review before any canonical or publishable-draft promotion; separately review nonphysical games, animal participation and specialized equipment extensions.'
 ]
}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert plan['confidence']!='high' and not plan['add_findings'] and not plan['add_functions']
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-CIV-001, sequence 367
- Auditor: Codex, local self-audit; not an independent provider
- Input: the frozen result, registry context, boundary reconciliation, source review and comparison in audit-evidence-pack.json
- Frozen result SHA-256: {result_hash}
- Frozen evidence-pack SHA-256: {pack_hash}
- Mode: separate semantic assessment after freeze; no browsing, commands, file reads or other tools during that assessment; no new facts added
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment examined the six bundles, twelve layers, sixteen findings, all
forty-eight questions, sixteen artifact identity strategies, six functions,
eight composition candidates, all eight service sections and declared omissions.

The strongest boundary challenge was whether Sport should mean one discipline,
one competition or an unlimited industry aggregate. The frozen scope restricts
it to a governed sport context while preserving separate child identities and
allowing recreation-only instances. This supports aggregate without claiming
ownership of external people, organizations, venues, health or integrity cases.

The draft rejects legacy season, federation and single-result assumptions.
Unknown eligibility does not mean eligible. Enrollment is not attendance.
Observed performance is not a confirmed result, a confirmed result is revisable,
and neither establishes an officially recognized record. Standing snapshots
retain input versions and stale states. Integrity concerns do not cause an
automatic sanction; appeals and stays require explicit effect scope.

Candidate fields are optional design groups, so operational instance validation
is incomplete. Conceptual source alignments and hashes do not prove authority,
truth, legal compliance or conformance. All functions remain proposed local
operations with refusal paths; none executes an external sporting decision.

Public views require field authorization and rights. Classification and case
payloads remain external, and participant history is subject to lawful disposal.
The charter and federation evidence has bounded applicability. The source review
clearly distinguishes browser text, indexed excerpts and unmeasured direct HTTP
status. The audit cannot close those verification gaps or restore external review.

Fourteen dispositions, four substantive publication holds and four deferred
research items are serialized in synthesis-plan.json. Serialization and schema
validation occurred after completion of the no-tools semantic assessment.
'''.format(result_hash=freeze['sha256']['codex.result.json'],pack_hash=freeze['sha256']['audit-evidence-pack.json'])
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',{'contract_version':'1.0.0','model_id':'WM-CIV-001','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,'method':'Completed local no-tools semantic audit followed by serialization and PLAN_SCHEMA validation from tools/adjudicate_model_research.py. Its Claude-launching CLI was not invoked.'})
print('Frozen inputs intact; local no-tools audit plan validates against repository PLAN_SCHEMA.')
