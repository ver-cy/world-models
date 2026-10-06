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
def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
decisions=[
('Persistent item boundary','accepted','The root is one physical instance or bounded quantity across control assessments. Legal assertions and stock positions retain separate identity and scope.'),
('Tracked quantity lineage','qualified','Explicit split and combination references avoid silently reusing item identity. Conservation checks and nested schemas remain an executable-conformance hold.'),
('Digital control subjects','excluded','The physical registry boundary does not cover software, technology or services independently. The draft does not claim to exhaust export-control subjects.'),
('List and permission assertions','separated','List absence, ownership, uploaded permits and customs clearance cannot establish unrestricted status. Control and authorization are qualified by jurisdiction, activity and time.'),
('Supplement holder and custody invariants','rejected','Universal authorization and unbroken chains would exclude the very gaps and unauthorized situations the model must represent. The admitted proposal preserves those states.'),
('Generic and neighboring model links','qualified','No registry relations exist for this row. Proposed item, stock, permit and customs links are optional mappings; no executable inheritance or master duplication is ratified.'),
('Recognition and observation','accepted','Identity and extent questions preserve uncertainty, observation time and conflicting markings. A serial match or digest does not establish legal identity.'),
('Inventory and custody discrepancies','accepted','The proposal links external event and inventory records and records unexplained differences without inferring misconduct or fabricating chain completeness.'),
('Disposition and incident status','separated','Disuse, recovery, destruction evidence and record retirement do not themselves release legal control. Incident response and physical disposition remain external.'),
('Local function authority','accepted as proposed','All six operations are unimplemented local record functions with evidence, role and revision preconditions and refusal outputs. No operation arranges transfer or makes a legally effective decision.'),
('Access and retention','accepted with policy dependency','Nested evidence and precise locations require purpose-specific authorization. Approved payload erasure can coexist with minimal lawful tombstones and separately retained external records.'),
('Evidence and source limits','held','Official excerpts and selected text support a research proposal only. No direct HTTP status was measured, current legal versions are not certified, and conceptual provenance does not prove truth.'),
('Independent review and executable adoption','deferred','The separate local audit is a self-audit, not a second provider. Candidate data groups and conceptual mappings need profile requirements, schemas, pins and fixtures before operational use.')]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded policy-level proposal for one controlled physical item or bounded tracked quantity. Separate frozen local no-tools self-audit completed with no critical conflicts. Independent review, source/version verification, qualified legal profiles and executable conformance remain holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='The subject persists as one physical item or bounded quantity across scoped control assessments, events and revisions. Legal-control relationships, permits, inventory positions and digital controlled technology retain separate boundaries; standalone-mm is a registry-plane value.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts. The separate local Codex self-audit is not independent second-provider review.',
'Source and version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox restriction; no status was measured. SRC-001 was reviewed through official indexed excerpts after full retrieval timed out. SRC-004 is an official overview. Coordinator checks and current-version review remain open.',
'Qualified jurisdiction and sector profiles must establish applicable control bases, legal authority, national implementation, exceptions, reporting, privacy, retention and source reuse rights before operational adoption. No current-law or legal-compliance certification is claimed.',
'Nested instance schemas, required-field profiles, pinned neighbor bindings, quantity lineage invariants, mappings and adversarial conformance fixtures are incomplete. Proposed functions are not implemented and cannot authorize physical or legally effective actions.'
],deferred_research=['Restore an independent provider review before any canonical or publishable-draft promotion.','Complete source body and version checks and qualified national and sector legal profiles, including precursor-specific coverage.','Develop nested schemas and tests for disputed identity, non-list controls, expired permits, missing custody, split quantities, disuse, restricted views and lawful erasure.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-OBJ-013',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate no-tools semantic self-audit followed by serialization and repository PLAN_SCHEMA validation. The external-provider adjudication CLI was not invoked.'))
print('Frozen evidence intact; local no-tools plan valid against repository adjudication schema.')
