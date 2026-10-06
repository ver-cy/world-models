"""Serialize the completed local no-tools audit and validate the repository plan schema."""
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
('Persistent administration identity','accepted','The root is an operational record with stable identity through planning, waves and corrections. Contacts and transitions are events; the hierarchy is not a universal process ontology.'),
('Questionnaire parent relationship','qualified as reference','The registry parent candidate is reconciled as an external instrument reference. Optional availability of a particular neighbor model does not remove required actual instrument evidence in an active wave.'),
('Population and unit identity','accepted','Population, frame, sampled unit, reporting unit, case and respondent are distinguished. Restricted links preserve master ownership instead of equating a response with a person.'),
('Sampling and repeated waves','accepted with method limits','Selection and panel continuity are evidence references. Nonprobability recruitment and enumeration do not receive invented probabilities; executable selection and inferential estimation are outside scope.'),
('Wave configuration and readiness','accepted','Historical actual instrument versions survive amendments. Readiness, transitions and contingency records do not deploy instruments or operate fieldwork systems.'),
('Contact and participation','qualified by profile','Contact plans differ from observed attempts. Consent or another applicable participation basis requires evidence, and proxy, vulnerable-person and statutory cases need qualified profile review.'),
('Observed response integrity','accepted','Missingness, correction, duplicate and generated-source states preserve observed data provenance. Generated values cannot become human responses through reconciliation.'),
('Case dispositions and rates','accepted with calculation hold','Attempt outcomes, final dispositions and eligibility assessment are distinct. Denominators, weights, definitions and undefined states must be explicit; full formulas and a verified calculator are not supplied.'),
('Quality review and misconduct','accepted','Anomaly flags are evidence for review, not findings of misconduct. Rate records do not certify representativeness or absence of nonresponse bias.'),
('Function authority','limited to proposed local operations','All six functions require scoped authority and version checks. They record evidence or prepare local projections and do not contact respondents, draw samples, publish statistics or transmit payload.'),
('Closure retention and handoff','accepted','Wave closure, dataset acceptance and statistical publication are distinct. Local payload disposition follows schedules and holds; external custodians retain master execution responsibility.'),
('Source support and supplement','qualified','Eight primary pages support selected concepts, not every implementation detail. The unreviewed supplement is not provider evidence. Full rate tables, direct HTTP status and current-version verification remain unclosed.'),
('Instance validation and mappings','deferred','Optional candidate object groups are research field proposals, not an executable nested instance schema. DDI and provenance alignments require pinned mappings and adversarial fixtures.'),
('Independent review','waived and held','This completed no-tools assessment is a local Codex self-audit. Claude and Grok were skipped with zero attempts and cannot be represented as agreement or independent external review.'),
]
holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex self-audit is not independent second-provider review.',
'Source and version verification is incomplete. Eight primary pages were accessible through browsing for selected review, but direct HTTP was not attempted under the owner-reported sandbox restriction. HTTP status and response hashes are unmeasured. The full AAPOR definitions report and source-currentness checks remain pending; the coordinator must run check_sources.py outside the sandbox.',
'Adopting profiles require qualified review of jurisdiction, participation authority, proxy and vulnerable-person safeguards, contact rules, retention, licensing, nonprobability measures and institutional quality criteria before operational use.',
'Nested instance schemas, full disposition code tables and rate formulas, pinned neighbor bindings, DDI/PROV mappings, implemented functions and adversarial conformance fixtures remain incomplete. No operational or legal-compliance certification is claimed.',
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for a persistent survey administration with explicit waves, sample references, responses and quality evidence. Separate local no-tools self-audit completed; independent review, source verification, adopting profiles and executable conformance remain holds. This is a bounded reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='Stable administration identity persists across planning, repeated waves, amendments and handoff. Local events remain subordinate. The questionnaire candidate parent is a referenced instrument master rather than inherited subject identity; the registry standalone-mm value is a record-plane classification.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before canonical or publishable-draft promotion.','Measure source URLs outside the sandbox, verify versions and licensing, and review full disposition and outcome-rate definitions.','Develop adopting legal and methodological profiles and test nested schemas, mappings and fixtures for unknown eligibility, panel attrition, changed instruments, duplicate responses, withdrawal and late corrections.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-ACT-037',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate no-tools semantic assessment followed by serialization and PLAN_SCHEMA validation from tools/adjudicate_model_research.py. Its external-provider CLI was not invoked.'))
print('Frozen evidence unchanged; local adjudication plan valid; zero critical conflicts.')
