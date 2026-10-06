"""Record an already-completed local no-tools assessment using repository schema."""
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
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']

decisions=[
 ('Stream root and alternative profiles','accepted','Persistent telemetry identity is coherent across explicit physical and packet profiles. The root is neither a physical network nor one exported record; standalone-mm is not a subject-kind enum.'),
 ('Network and downstream masters','qualified','The registry parent is reconciled as a contextual reference. Topology, sensor lifecycle, material balance and consumption assessments remain outside this model; candidate bindings require version pins.'),
 ('Supplement identity and continuity claims','rejected in part','Point plus quantity and a timestamp alone cannot distinguish stream profiles, simultaneous records or replay. Irregular and event-triggered observations are admitted, so continuity is not mandatory.'),
 ('Sensor replacement and profile identity','accepted with mapping qualification','Local continuity requires a compatibility decision. External SensorThings Datastream identity must still respect its sensor and property relations; old observations cannot be rewritten as produced by a replacement.'),
 ('Quantity and counter semantics','accepted','The draft separates rates, amounts, gauges, total counters, delta counters and time integrals. Reset or wrap uncertainty prevents unsupported derivation and SenML sum is not used as a generic packet counter.'),
 ('Sampling and selection scope','accepted','Physical acquisition cadence and packet selection are distinct questions. Population estimates require a declared method and limitations instead of an assumed universal expansion factor.'),
 ('Time and observation provenance','accepted','Phenomenon, result, export and ingestion time remain distinct. Server-assigned time stays qualified and wall-time syntax does not prove clock alignment or observation order.'),
 ('Record decoding and delivery','accepted','Template identity retains source session and domain context. Unknown templates cause quarantine and export loss does not prove network packet loss, zero flow or a physical fault.'),
 ('Uncertainty and derived views','accepted with evidence dependency','Calibration date does not supply result uncertainty. Quality assessments preserve original and substituted states, while changed inputs create explicit derived revisions with no causal or billing conclusion.'),
 ('Functions and operational authority','accepted as proposed only','All six functions are unimplemented local record operations with role and evidence preconditions. They cannot actuate equipment, configure collection, send telemetry or authorize enforcement.'),
 ('Access and record disposal','accepted with policy dependency','Purpose-bound access covers raw and derived views. Raw, aggregate and replay retention depends on approved schedules and holds; preservation of history does not defeat lawful payload erasure.'),
 ('Sources and single-provider assurance','limited','Eight primary documents support selected concepts but no direct HTTP request was attempted. Local self-audit is not external independent review; the source/version and waiver holds remain visible.'),
 ('Operational conformance and physical scope','deferred','Candidate nested groups and conceptual mappings are not executable schemas or certified profiles. Metrology, safety, security, legal applicability and adversarial fixtures require adoption work.'),
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one persistent telemetry stream with explicit physical-measurement and packet-flow profiles. Separate local no-tools self-audit completed. Independent review, source/version checks, adoption profiles and executable conformance remain holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='The subject retains governed stream identity across observation and delivery sessions, with versioned membership and typed profiles. It is distinct from the network, sensor, single observation and transported flow. The registry standalone-mm label is not a subject-kind enum; the network parent is a contextual reference.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not an independent second-provider review.',
 'Source and version verification remains incomplete. Eight primary documents were available through browser retrieval for selected-section review, but direct HTTP checks were unattempted under the owner-reported sandbox block; no HTTP status was measured. Coordinator checks, errata and applicable registry/version review remain open.',
 'Physical metrology, domain quantities and reference conditions, uncertainty, legal applicability, privacy, retention, safety, current transport security and intended-use authority require qualified adoption-profile review. No billing, control, causality or regulatory certification is claimed.',
 'Nested instance schemas, pinned neighbor and field-registry bindings, IPFIX/SensorThings/SenML mappings, performance guarantees and executable adversarial fixtures remain incomplete. Structural research validation is not protocol or runtime conformance.'
 ],deferred_research=[
 'Run the prepared source checker outside the sandbox and review document errata, exact versions, field registries and source applicability; restore independent external review before canonical promotion.',
 'Develop physical-domain and packet-flow adoption profiles with competent metrology, access, records, security and operational authorities.',
 'Implement and test nested schemas and mappings using repeated timestamps, sensor replacement, clock uncertainty, missing templates, reset versus wrap, replay, overlapping scopes and late corrections.'
 ])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
manifest=dict(contract_version='1.0.0',model_id='WM-FLW-014',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate semantic self-audit after freeze, then serialization and PLAN_SCHEMA validation via repository adjudication helpers. The external-provider CLI was not invoked.')
write('adjudication-run.manifest.json',manifest)
print('Frozen evidence intact; local no-tools plan valid; zero critical conflicts.')
