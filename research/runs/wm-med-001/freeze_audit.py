"""Freeze the complete local evidence using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
context=frozen_context(HERE/'codex.prompt.md')
assert set(context)=={'registry-record','relationship-contract','legacy-source'}
payload={
    'model_id':'WM-MED-001',
    'provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    'providers':{'codex':compact_result(read('codex.result.json'))},
    'full_result':read('codex.result.json'),
    'comparison':read('comparison.json'),
    'frozen_context':context,
    'input_context':read('input-context.json'),
    'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
    'boundary_reconciliation':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
    'http_checks':read('source-http-checks.json'),
    'audit_contract':'Separate local Codex self-audit after freeze. No tools, commands, browsing, file reads or new facts during semantic assessment. Review all questions, data groups, artifacts, functions and service layers against the frozen evidence and boundary. Not an independent external provider review.'
}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{
    'model_id':'WM-MED-001',
    'frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'sha256':{n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','input-context.json','source-review.md','boundary-design.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},
    'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
    'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()
})
# Same schema-binding helper used by the example; it launches no provider.
helper=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MED-001')
(HERE/'record_adjudication.py').write_text(helper,encoding='utf-8')
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. The separate local no-tools semantic assessment begins after this call.')
