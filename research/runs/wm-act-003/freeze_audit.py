"""Freeze evidence using repository no-tools adjudication helpers, without its CLI."""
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
payload=dict(model_id='WM-ACT-003',full_result=read('codex.result.json'),providers={'codex':compact_result(read('codex.result.json'))},comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),reconciliation=(HERE/'boundary-reconciliation.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence, with no tools and no new facts during semantic assessment. Not independent external review. Challenge all findings, questions, functions, ownership, boundary, identity, privacy, retention, source limits and mapping claims.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','input-context.json','codex.prompt.md','source-review.md','boundary-reconciliation.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-ACT-003',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('The separate semantic no-tools assessment begins after this call.')
