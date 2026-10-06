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
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
decisions=[
('Retained aggregate boundary','accepted','Explicit membership over retained entries and spans supports aggregate. The subject is neither a single observed event nor the executing operation.'),
('Registry parent and candidate neighbors','qualified','No relation-ledger entries or legacy specification exist. Parent alignment and optional references do not establish inherited implementation or required dependencies.'),
('Identity and time','accepted','Master record identity, source epochs and artifact revisions are separate. Unknown time and partial ordering cannot be replaced by fabricated chronological certainty.'),
('Assertions and span outcomes','separated','Producer statements and instrumented span status are recorded evidence. They do not establish business success, factual truth or legal admissibility.'),
('Trace links and completeness','qualified','Parent links, other links and trace membership remain distinct. Partial graphs, collisions, sampling and access filtering prevent universal completeness claims.'),
('Integrity and trust','qualified','Digest coverage, key trust, representation and verification outcome must be explicit. A digest is not origin authentication and signatures do not prove truthful content.'),
('Access and instruction authority','accepted','Purpose and tenant checks cover payload, metadata and correlation identifiers. Logged strings do not become executable agent instructions.'),
('Retention and append-oriented history','reconciled','Authorized erasure and invalidation can remove payload while preserving only lawful minimal continuity metadata. An append-oriented design does not imply indefinite retention.'),
('Functions and execution','accepted as proposed','Six local operations have authority and refusal limits. They do not enable producer logging, execute business operations, release records externally, lift holds or erase storage.'),
('Supplement and properties','corrected','Arrival order is not event-time order, and informational records have nonphysical properties. Supplement statements are leads only; no inherited source authority is admitted.'),
('Source assurance and profile compatibility','limited','Eight selected primary documents were read through the web tool. Direct HTTP was not attempted; current errata, immutable living-document pins and compatible API/SDK/propagation versions remain unresolved.'),
('Executable instance coverage and independent review','deferred','Optional object groups are candidate answer designs, not executable nested schemas. Local self-audit cannot replace an independent provider; both limitations remain visible.')]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one retained operational log or trace aggregate. Separate frozen local no-tools self-audit completed with no critical conflict. External review, direct source/version checks, qualified policy profiles and executable conformance remain open; this is a reviewable draft.',boundary_decision=dict(entry_kind='aggregate',status='accepted',rationale='The retained subject has governed membership over entries, spans and segments and its own record lifecycle. A single event, producer system, operation master and live telemetry remain outside the root. The registry standalone-mm category is not the subject-kind enum.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped; the separate local Codex self-audit is not an independent provider review.',
'Direct HTTP source verification was not run because the owner identified sandbox blocking. Zero HTTP 200 responses were measured and no direct requests were attempted. Selected web-tool readings are documented in source-review.md. The coordinator must run check_sources.py outside the sandbox; immutable living-document pins, errata and version compatibility remain open.',
'Qualified adopting profiles must resolve collection authority, privacy, sector and jurisdiction applicability, retention, preservation, disclosure and current integrity trust requirements. Historical sources do not supply current algorithm advice or legal compliance certification.',
'Executable nested instance schemas, required field rules, measurement profiles, neighbor version bindings, exchange adapters and adversarial round-trip fixtures remain incomplete. No runtime conformance or completeness certification is claimed.'
],deferred_research=['Pin source revisions and compatible log, trace and propagation profiles; review errata and current integrity requirements.','Develop nested schemas and fixtures for delayed entries, missing parents, duplicate IDs, sampled spans, redaction, partial export and disposition across copies.','Obtain independent external review and qualified sector policy review before promotion beyond reviewable-draft.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-REC-013',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local no-tools semantic assessment followed by serialization and repository PLAN_SCHEMA validation. Claude-launching CLI was not invoked.'))
print('Frozen evidence intact; local audit plan valid against repository PLAN_SCHEMA.')
