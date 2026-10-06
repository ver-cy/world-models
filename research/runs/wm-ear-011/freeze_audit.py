"""Freeze source evidence and the full candidate using repository audit helpers."""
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
payload=dict(model_id='WM-EAR-011',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=context,registry_context=read('registry-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex no-tools self-audit of frozen evidence. No browsing, commands, reads or added facts during semantic assessment. Challenge entry kind, parent candidate, all findings/questions/functions, support and method comparability, source limits, authority, access, retention and artifact identity. This is not independent external review.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-EAR-011',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen evidence intact. Separate no-tools semantic assessment begins after this call.')
