"""Validate the local no-tools plan without launching the external CLI."""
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

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

freeze=json.loads((HERE/'audit-freeze.json').read_text(encoding='utf-8'))
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
plan=json.loads((HERE/'synthesis-plan.json').read_text(encoding='utf-8'))
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert plan['base_provider']=='codex' and plan['confidence']!='high'
assert not plan['add_findings'] and not plan['add_functions']
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
manifest=dict(contract_version='1.0.0',model_id='WM-KNW-002',provider='codex',provider_model='Local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Local semantic self-audit after evidence freeze, followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py helpers. Its default external-provider CLI was not invoked under the owner override.')
(HERE/'adjudication-run.manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
attempts=json.loads((HERE/'provider-attempts.json').read_text(encoding='utf-8'))
attempts['codex']['mode']='Source-grounded local research and separate frozen no-tools self-audit complete; not independent external review'
(HERE/'provider-attempts.json').write_text(json.dumps(attempts,indent=2)+'\n',encoding='utf-8')
print('Frozen evidence intact; local plan conforms to repository adjudication schema.')
