"""Record the completed local no-tools assessment and validate its plan."""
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
def write(name,data): (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,sha in freeze['sha256'].items():
    assert digest(HERE/name)==sha, 'Frozen evidence changed: '+name

decisions=[
('Item boundary','accepted','One physical item persists across observations. Type and batch masters are references; splits create successor identities rather than reusing batch identifiers.'),
('Conditional facets','accepted','Textile, apparel and PPE facets can overlap without being equivalent. Rigid worn protection is permitted at interface level, and ordinary clothing is not presumed protective.'),
('Supplement authority','rejected as evidence','The supplement is an untrusted lead. Its universal certification and automatic selection implications were not admitted; independent primary-source checks support the retained topics.'),
('Legacy and relations','qualified','No legacy alias or registered relationship rows exist. Proposed neighbor references are candidates and do not create registry edges or duplicate external master lifecycles.'),
('Composition and size','accepted with provenance','Declared fibre shares, analytical observations, dimensions and nominal size carry distinct contexts. None is an automatic proof of fit or protective suitability.'),
('Conformity route','qualified','Declarations, certificates, test reports and markings remain distinct. Route, jurisdiction, date and exact configuration need review; exceptional authorizations are not generalized.'),
('Care vocabulary','limited','Public catalogue scope does not establish a complete licensed ISO mapping. Historical guidance proposals are not treated as enacted law or cross-market equivalence.'),
('Document validity and serviceability','separated','Certificate expiry does not itself determine physical end-of-life. Item condition, missing care history and use restrictions retain separate evidence and effect assessments.'),
('Custody and personal records','accepted with access limits','Ownership, custody and wearer references are distinct; assessments and personal payloads remain external and subject to purpose-limited access and retention.'),
('Function authority','accepted as proposed only','All six functions are unimplemented local evidence operations with role, provenance and revision preconditions. They do not select PPE, authorize use or execute recalls or disposal.'),
('Retention and artifact identity','accepted','Stable master identity and revisions preserve traceability while scoped erasure and minimal lawful tombstones avoid indefinite personal-data retention.'),
('Source assurance','held','Browser access and selected passages do not measure direct HTTP status or close current-law checks. The prepared checker has not been run under the owner-reported sandbox restriction.'),
('Instance conformance and independent review','deferred','Optional answer groups, conceptual alignments and local self-audit do not supply executable product profiles or independent provider review. Promotion remains blocked by visible holds.')]
holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts. The separate local Codex no-tools self-audit is not independent second-provider review.',
'Live source and version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox block; zero HTTP statuses were measured. Selected official browser content was reviewed; the coordinator must run check_sources.py and verify content, versions and claim support.',
'Product-specific, jurisdictional and safety profiles require qualified review, including textile-law consolidation, PPE crisis provisions, specialized protection, chemical restrictions, care vocabulary rights and disposal policy. No operational suitability, certification or legal compliance is claimed.',
'Nested instance schemas, conditional requirements, pinned neighbor bindings, licensed symbol mappings, executable conformance and adversarial instance fixtures remain incomplete.'
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one physical textile, apparel or PPE item, with conditional facets and external type, batch and assessment masters. A separate frozen local no-tools self-audit found no critical conflicts. Source/version checks, independent review and executable safety profiles remain holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='The root denotes one physical item, including an identified roll, with stable identity across observations. Catalogue type, batch and certificate are external references. Conditional facets support both ordinary apparel and PPE without conflating certification with use authority.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before canonical or publishable-draft promotion.','Verify current legal texts and product-specific exceptions, source content and licensed standards before adoption.','Implement nested schemas and pinned bindings; test split rolls, ambiguous batch identity, conflicting labels, unknown care cycles, revoked evidence and restricted wearer links.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-OBJ-010',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local semantic self-audit followed by serialization and validation against PLAN_SCHEMA from tools/adjudicate_model_research.py. Its Claude-launching CLI was not invoked.'))
print('Frozen evidence intact; local adjudication plan valid.')
