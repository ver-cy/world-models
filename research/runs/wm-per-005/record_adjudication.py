"""Serialize and validate the completed local no-tools assessment."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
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

decisions=[
 ('Persistent collective boundary','accepted','The group is a persistent profile-qualified entity, distinct from its members, defining predicate, classification concept and snapshots. Multiple profile kinds do not require an aggregate root.'),
 ('Community and statistical profiles','qualified','A cohort need not have a roster, representative, shared purpose or channel. Statistical inclusion cannot establish voluntary affiliation or collective agency.'),
 ('Counting units and overlap','accepted','Household context remains a qualified unit reference. Person counts require their own basis; subgroup, overlapping and multiple-response totals cannot be assumed additive.'),
 ('Classification and identity','separated','Labels and scheme concepts cannot merge group identities. Changes in criteria and geography create explicit revisions and comparability questions.'),
 ('Membership and self-identification','qualified','Assertion type, evidence, valid time, authority, disclosure preference and dissent remain separate. Sensitive affiliations cannot be inferred from aggregates or missing responses.'),
 ('Continuity and formalization','qualified','Formation, cessation, correction and organizational continuity are evidenced claims. Retiring a local record does not dissolve a real collective or create legal personality.'),
 ('Cohort definition and snapshot identity','accepted','The definition revision and processing evidence bind each independently identified snapshot. Generation date is metadata, not the sole identity or proof of correctness.'),
 ('Statistical interpretation and disclosure','accepted with profile hold','Measures retain units, denominators, uncertainty and value status. Aggregation and minimum cell size do not establish release safety; accountable recipient-specific review is still required.'),
 ('Representation and channels','separated','Stewardship, membership and channel administration do not grant authority to speak for everyone. Mandates and channels can be absent, disputed, expired or limited.'),
 ('Sibling and standards mappings','qualified','The ledger has no model-specific edges. Proposed registry-confirmed neighbor references remain optional and need pinned boundary review. ORG is only applicable where organization semantics fit.'),
 ('Local functions and external action','accepted as proposed only','The six functions record or resolve local evidence and prepare authorized views. They do not perform selection queries, appoint representatives, contact groups or disclose data externally.'),
 ('Service rules and record disposal','accepted with policy dependency','Namespace, revision, role and field-level access rules preserve traceability. Retention qualifiers allow lawful payload erasure and minimal tombstones without deleting external masters.'),
 ('Source and legacy assurance','limited','Selected browser support is available for eight sources, but direct HTTP and byte checks were not run. Source-version, license and profile verification remain open; legacy conformance claims are not evidence.'),
 ('Instance validation and independent review','deferred','Candidate object groups and conceptual mappings do not implement nested schemas or acceptance fixtures. This separate local self-audit supplies no independent second-provider review.'),
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one human population group with community, membership-group or statistical-cohort profiles. Separate frozen local no-tools self-audit completed. Source/version verification, applicable operational profiles, executable conformance and independent external review remain holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='The root identifies one persistent population-group description with an explicit profile. Members, classification concepts, defining predicate revisions and snapshots retain separate identities. The registry standalone-mm value is a record-plane classification, not the research subject-kind enum.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; this separate local Codex self-audit is not an independent provider review.',
 'Source verification is incomplete. Eight primary browser documents were accessed for selected claims; direct HTTP requests were not attempted because of the declared sandbox restriction. Zero direct responses and zero HTTP 200 responses were measured. The coordinator must run check_sources.py outside the sandbox and review versions, content, licenses and exact census edition.',
 'Operational use requires qualified local review of statistical units and methods, privacy and lawful authority, sensitive cohort definitions, affected-group participation, representation mandates, retention and recipient-specific disclosure controls. No universal consent basis or safe cell-size threshold is asserted.',
 'Nested instance schemas, cohort predicate bindings, pinned neighbor versions, complete GSIM/ORG/SKOS/Data Cube/PROV mappings and adversarial acceptance fixtures are incomplete. No runtime, disclosure-safety or standards-conformance certification is claimed.'
 ],deferred_research=[
 'Verify source byte identity, current editions, licenses and source-to-claim support externally, and restore independent provider review before canonical promotion.',
 'Develop profile-specific nested schemas and fixtures for empty populations, overlapping membership, household units, changing definitions, suppressed values, contested mandates and lawful erasure.',
 'Review local legal and community-governance applicability and test statistical comparability, disclosure assessments and target mappings with qualified accountable reviewers.'
 ])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
manifest=dict(contract_version='1.0.0',model_id='WM-PER-005',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local no-tools semantic assessment followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py helpers. Its external-provider CLI was not invoked under the owner override.')
write('adjudication-run.manifest.json',manifest)
print('Frozen evidence intact. Plan valid against repository adjudication schema. Zero critical conflicts.')
